const { initializeApp, cert } = require('firebase-admin/app');
const { getMessaging } = require('firebase-admin/messaging');
const { getDatabase } = require('firebase-admin/database');

// --- USTAWIENIA SYRENY ---
const GODZINA_SYRENY = 17;          // o której ma zawyć syrena (czas polski)
const STREFA = 'Europe/Warsaw';
const MAKS_SPOZNIENIE_MIN = 120;    // jeśli GitHub spóźni się bardziej, nie budzimy ludzi wieczorem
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

  if (doSyrenyMs > 0) {
    console.log(`Czekam ${Math.round(doSyrenyMs / 60000)} min do ${GODZINA_SYRENY}:00...`);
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
async function zarezerwujDzisiejszaSyrene() {
  const dzis = czasPolski().data;
  const wynik = await db.ref('syrena/ostatniaWysylka').transaction(obecna => {
    if (obecna === dzis) return; // już wysłano - przerywamy
    return dzis;
  });
  return wynik.committed;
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

  // 3. Odczytujemy listę obecności (tokeny z bazy)
  const snapshot = await db.ref('tokens').once('value');
  const tokensData = snapshot.val();

  if (!tokensData) {
    console.log("Brak aktywnych tokenów w bazie. Robot wraca spać.");
    return;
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

  for (const klucz of doUsuniecia) {
    await db.ref('tokens/' + klucz).remove();
  }
  if (doUsuniecia.length) console.log(`Wykreślono ${doUsuniecia.length} martwych adresów.`);
}

sendNotifications()
  .then(() => process.exit(0))
  .catch(error => {
    console.error("Awaria maszyny:", error);
    process.exit(1); // błąd będzie widoczny na czerwono w zakładce Actions
  });
