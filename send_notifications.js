const { initializeApp, cert } = require('firebase-admin/app');
const { getMessaging } = require('firebase-admin/messaging');
const { getDatabase } = require('firebase-admin/database');

// --- USTAWIENIA SYRENY ---
const GODZINA_SYRENY = 17;          // o której ma zawyć syrena (czas polski)
const STREFA = 'Europe/Warsaw';
const MAKS_SPOZNIENIE_MIN = 120;    // jeśli start spóźni się bardziej, nie budzimy ludzi wieczorem
const MAKS_CZEKANIE_MIN = 270;   // dłużej nie czekamy – limit zadania to 300 min
const WAZNOSC_DEPESZY_SEK = 2 * 60 * 60; // telefon offline dłużej niż 2h -> stara syrena przepada

const wyslijOdRazu = process.env.WYSLIJ_OD_RAZU === 'true';

// 1. Pobieramy tajny klucz z sejfu GitHuba
const serviceAccount = JSON.parse(process.env.FIREBASE_SERVICE_ACCOUNT);

// 2. Logujemy się do Centrali
const app = initializeApp({
  credential: cert(serviceAccount),
  databaseURL: "https://planer-robot-lokalnych-default-rtdb.europe-west1.firebasedatabase.app"
});

const db = getDatabase(app);
const messaging = getMessaging(app);

// Aktualny czas w Polsce (sam uwzględnia czas letni/zimowy)
function czasPolski(d = new Date()) {
  const parts = Object.fromEntries(
    new Intl.DateTimeFormat('en-GB', {
      timeZone: STREFA, hourCycle: 'h23',
      year: 'numeric', month: '2-digit', day: '2-digit',
      hour: '2-digit', minute: '2-digit', second: '2-digit'
    }).formatToParts(d).map(p => [p.type, p.value])
  );
  return {
    data: `${parts.year}-${parts.month}-${parts.day}`,
    sekundyOdPolnocy: (+parts.hour) * 3600 + (+parts.minute) * 60 + (+parts.second),
    opis: `${parts.hour}:${parts.minute}:${parts.second}`
  };
}

const spij = ms => new Promise(r => setTimeout(r, ms));

async function poczekajDoSyreny() {
  const teraz = czasPolski();
  const doSyrenyMs = (GODZINA_SYRENY * 3600 - teraz.sekundyOdPolnocy) * 1000;
  console.log(`Czas w Polsce: ${teraz.opis}.`);

  // Za wcześnie: nie czekamy (zadanie GitHuba może trwać najwyżej 5 h, a czekający przebieg
  // blokowałby kolejne). Któryś z następnych, cogodzinnych przebiegów przejmie dyżur.
  if (doSyrenyMs > MAKS_CZEKANIE_MIN * 60000) {
    console.log(`Za wcześnie (${Math.round(doSyrenyMs / 60000)} min do ${GODZINA_SYRENY}:00). Dyżur przejmie kolejny przebieg.`);
    return false;
  }
  if (doSyrenyMs > 0) {
    console.log(`Czekam ${Math.max(1, Math.round(doSyrenyMs / 60000))} min do ${GODZINA_SYRENY}:00...`);
    await spij(doSyrenyMs);
    return true;
  }
  if (-doSyrenyMs > MAKS_SPOZNIENIE_MIN * 60000) {
    console.log(`Za późno (ponad ${MAKS_SPOZNIENIE_MIN} min po ${GODZINA_SYRENY}:00). Dziś syrena milczy.`);
    return false;
  }
  console.log('Lekkie spóźnienie GitHuba - wysyłam natychmiast.');
  return true;
}

// Pilnuje, żeby syrena wyszła tylko raz dziennie (jest zapasowy start).
// Dzień jest "zaliczony" dopiero PO udanej wysyłce. Jeśli poprzedni przebieg padł
// w trakcie (stan 'w_toku' albo 'blad'), zapasowy przebieg spróbuje jeszcze raz.
// Przebiegi z harmonogramu nigdy nie działają równocześnie (grupa concurrency w syrena.yml).
const WPIS = 'syrena/ostatniaWysylka';

async function zarezerwujDzisiejszaSyrene() {
  const dzis = czasPolski().data;
  const wynik = await db.ref(WPIS).transaction(obecna => {
    const juzWyslano = obecna === dzis || // stary format zapisu (sama data)
      (obecna && typeof obecna === 'object' && obecna.data === dzis && obecna.stan === 'wyslano');
    if (juzWyslano) return; // przerywamy transakcję
    return { data: dzis, stan: 'w_toku', od: Date.now() };
  });
  return wynik.committed;
}

async function oznaczDzien(stan) {
  await db.ref(WPIS).set({ data: czasPolski().data, stan, od: Date.now() });
}

async function sendNotifications() {
  console.log("URUCHAMIAM ROBOTA WYSYŁKOWEGO...");

  if (!wyslijOdRazu) {
    if (!(await poczekajDoSyreny())) return;
    if (!(await zarezerwujDzisiejszaSyrene())) {
      console.log('Dzisiejsza syrena już wyszła. Robot wraca spać.');
      return;
    }
  }

  let wynik;
  try {
    wynik = await wyslijSyrene();
  } catch (error) {
    // Nic nie wyszło - zapasowy przebieg ma spróbować jeszcze raz
    if (!wyslijOdRazu) await oznaczDzien('blad').catch(() => {});
    throw error;
  }

  if (!wyslijOdRazu) {
    // Sukces = coś dotarło albo wszystkie błędy dotyczyły martwych adresów (ponawianie nic nie da)
    const udane = wynik.ok > 0 || wynik.bledy === wynik.martwe;
    await oznaczDzien(udane ? 'wyslano' : 'blad');
    if (!udane) throw new Error('Żadna syrena nie dotarła - zapasowy przebieg spróbuje ponownie.');
  }
}

async function wyslijSyrene() {
  // 3. Odczytujemy listę obecności (tokeny z bazy)
  const snapshot = await db.ref('tokens').once('value');
  const tokensData = snapshot.val();

  if (!tokensData) {
    console.log("Brak aktywnych tokenów w bazie. Robot wraca spać.");
    return { ok: 0, bledy: 0, martwe: 0 };
  }

  const wpisy = Object.entries(tokensData).filter(([, t]) => t && t.token);
  const tokens = wpisy.map(([, t]) => t.token);
  console.log(`Znaleziono ${tokens.length} obywateli. Przygotowuję depeszę...`);

  // 4. WIADOMOŚĆ CICHA (DATA-ONLY) Z NAJWYŻSZYM PRIORYTETEM
  // Bez priorytetu "high" Android po kilku zignorowanych powiadomieniach
  // odkłada je na później (tryb oszczędzania / uśpienia) i syrena przychodzi z opóźnieniem.
  const message = {
    data: {
      title: 'CO SIĘ GAPISZ? DO ROBOTY!',
      body: 'Otwieraj Planer, przybijaj pieczątki i zawstydź lenia w sobie.'
    },
    android: {
      priority: 'high',
      ttl: WAZNOSC_DEPESZY_SEK * 1000
    },
    webpush: {
      headers: {
        Urgency: 'high',
        TTL: String(WAZNOSC_DEPESZY_SEK)
      }
    },
    tokens
  };

  // 5. Strzał z syreny (max 500 adresów na raz)
  let ok = 0, bledy = 0;
  const doUsuniecia = [];
  for (let i = 0; i < tokens.length; i += 500) {
    const paczka = tokens.slice(i, i + 500);
    const response = await messaging.sendEachForMulticast({ ...message, tokens: paczka });
    ok += response.successCount;
    bledy += response.failureCount;
    response.responses.forEach((r, j) => {
      if (r.success) return;
      const kod = r.error && r.error.code;
      console.log(`Błąd dla tokenu #${i + j}: ${kod}`);
      // Martwe adresy (odinstalowana aplikacja, wygasły token) - wykreślamy z ewidencji
      if (kod === 'messaging/registration-token-not-registered' ||
          kod === 'messaging/invalid-registration-token') {
        doUsuniecia.push(wpisy[i + j][0]);
      }
    });
  }
  console.log(`Raport z frontu: Wysłano pomyślnie ${ok}, Błędów: ${bledy}`);

  // Sprzątanie nie może zepsuć raportu o udanej wysyłce
  try {
    for (const klucz of doUsuniecia) {
      await db.ref('tokens/' + klucz).remove();
    }
    if (doUsuniecia.length) console.log(`Wykreślono ${doUsuniecia.length} martwych adresów.`);
  } catch (e) {
    console.error('Nie udało się wykreślić martwych adresów:', e.message);
  }
  return { ok, bledy, martwe: doUsuniecia.length };
}

sendNotifications()
  .then(() => process.exit(0))
  .catch(error => {
    console.error("Awaria maszyny:", error);
    process.exit(1); // błąd będzie widoczny na czerwono w zakładce Actions
  });
