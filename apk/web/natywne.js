// Mostek między stroną P.R.L. a telefonem. Dołączany tylko do aplikacji (zobacz zloz.mjs).
// Strona nic nie wie o telefonie: po każdym zapisie akt wysyła zdarzenie "prl-zapis", a tu z akt wyliczamy,
// co ma robić minutnik, które przypomnienia mają czekać i co pokazują widżety.
import { CapacitorHttp, registerPlugin } from '@capacitor/core';
import { App } from '@capacitor/app';
import { Filesystem, Directory, Encoding } from '@capacitor/filesystem';
import { LocalNotifications } from '@capacitor/local-notifications';
import { Share } from '@capacitor/share';
import { LiveUpdate } from '@capawesome/capacitor-live-update';

const Telefon = registerPlugin('Telefon');
const TA = window.PRL_NATYWNA;
const WYDANIA = () => window.PRL_WYDANIA || 'https://github.com/martkasobie/P.R.L-Planer-Robot-Lokalnych/releases/download/aplikacja/';
const cicho = p => p.catch(e => console.warn('telefon:', e && e.message || e));
const gotowe = new Promise(r => { const t = setInterval(() => { if (typeof stateLoaded !== 'undefined' && stateLoaded) { clearInterval(t); r(); } }, 50); });
window.PRL_TELEFON = { Telefon, LocalNotifications, LiveUpdate }; // podgląd przy szukaniu usterek

const ust = () => { const u = state.telefon = state.telefon || {}; return Object.assign(u, { syrena: true, godz: '17:00', nawyki: true, skupienie: false, tykaj: true, blokada: true, ...u, widzety: { meldunek: 'kwity', dyscyplina: 'n2', ...(u.widzety || {}) } }); };

// pieczątki mają dźwięk, ale poza tym strona nie trzyma otwartego głośnika; playSound sam go budzi
const cichaStrona = () => { try { if (audioCtx.state === 'running') audioCtx.suspend(); } catch (e) {} };
gotowe.then(() => setTimeout(cichaStrona, 1500)); document.addEventListener('visibilitychange', () => { if (document.hidden) cichaStrona(); });

// ---------- MINUTNIK, SKUPIENIE ----------
let minKlucz = null;
async function minutnik() {
    dKoniecCzasu();
    const s = state.dysc, t = s && s.timer, n = t && s.nawyki.find(x => x.id === t.id), u = ust();
    const cel = n ? dCel(t, n) : 0, k = n ? [t.id, t.start, cel, u.skupienie, u.tykaj, u.blokada].join('|') : '';
    if (k === minKlucz) return; minKlucz = k;
    if (n) await cicho(Telefon.minutnikStart({ id: String(t.id), tytul: n.robie, start: t.start, koniec: t.start + cel * 60000, skupienie: !!u.skupienie, tykanie: !!u.tykaj, blokada: !!u.blokada }));
    else await cicho(Telefon.minutnikStop());
}
// alarm milknie po dotknięciu aplikacji, nie trzeba szukać powiadomienia
document.addEventListener('pointerdown', () => { const s = typeof state !== 'undefined' && state && state.dysc; if (!s || !s.timer) cicho(Telefon.cisza()); }, { capture: true, passive: true });

// ---------- SYRENA I PRZYPOMNIENIA ----------
const ID_SYRENA = 1, ID_NAWYK = 1000, DNI_NAPRZOD = 14;
function planPrzypomnien() {
    const u = ust(), lista = [], teraz = Date.now();
    if (u.syrena) {
        const [hour, minute] = u.godz.split(':').map(Number);
        lista.push({ id: ID_SYRENA, title: 'CO SIĘ GAPISZ? DO ROBOTY!', body: 'Otwieraj Planer, przybijaj pieczątki i zawstydź lenia w sobie.', channelId: 'syrena', schedule: { on: { hour, minute, second: 0 }, allowWhileIdle: true }, extra: { cel: 'dzis' }, isExactNotification: zgody.budziki !== false });
    }
    if (u.nawyki && state.dysc) {
        let id = ID_NAWYK;
        for (let i = 0; i < DNI_NAPRZOD; i++) {
            const d = new Date(); d.setDate(d.getDate() + i); const k = ymd(d);
            state.dysc.nawyki.forEach(n => {
                if (!n.przyp || !/^\d\d:\d\d$/.test(n.godz || '') || !n.dni.includes(mDzienTyg(d)) || dWpis(k, n.id) || id > ID_NAWYK + 250) return;
                const [g, m] = n.godz.split(':').map(Number), at = new Date(d.getFullYear(), d.getMonth(), d.getDate(), g, m);
                if (at.getTime() <= teraz) return;
                lista.push({ id: id++, title: 'DYSCYPLINA • ' + n.robie, body: `${n.gdy} – ${i === 0 ? dNorma(n) : n.czas} min.`, channelId: 'nawyki', schedule: { at, allowWhileIdle: true }, extra: { cel: 'dyscyplina' }, isExactNotification: zgody.budziki !== false });
            });
        }
    }
    return lista;
}
let przypKlucz = null, przypKolejka = Promise.resolve();
function przypomnienia() {
    przypKolejka = przypKolejka.then(async () => {
        if ((await LocalNotifications.checkPermissions()).display !== 'granted') return;
        const lista = planPrzypomnien(), k = JSON.stringify(lista); if (k === przypKlucz) return;
        const stare = (await LocalNotifications.getPending()).notifications; if (stare.length) await LocalNotifications.cancel({ notifications: stare.map(n => ({ id: n.id })) });
        if (lista.length) await LocalNotifications.schedule({ notifications: lista });
        przypKlucz = k;
    }).catch(e => console.warn('telefon: przypomnienia', e && e.message || e));
    return przypKolejka;
}
async function kanaly() {
    await LocalNotifications.createChannel({ id: 'syrena', name: 'Syrena', description: 'Codzienne wezwanie do czynu', importance: 5, visibility: 1, sound: 'syrena.wav', vibration: true });
    await LocalNotifications.createChannel({ id: 'nawyki', name: 'Przypomnienia o nawykach', importance: 4, visibility: 1, vibration: true });
}
// ten sam przycisk co w przeglądarce, ale zgodę daje telefon
window.requestFCMToken = async () => {
    const z = await LocalNotifications.requestPermissions();
    if (z.display !== 'granted') return showConfirm('Telefon nie zgadza się na powiadomienia. Otworzyć ustawienia i je włączyć?', () => cicho(Telefon.ustawienia({ ktore: 'powiadomienia' })));
    przypKlucz = null; await przypomnienia(); telRender();
    showAlert(`POWIADOMIENIA AKTYWNE!\n\nSyrena zawyje codziennie o ${ust().godz}, a nawyki przypomną się o swoich godzinach. Bez internetu i przy zamkniętej aplikacji.`);
};

// ---------- WIDŻETY ----------
let widKlucz = null;
// kalendarz na widżety: dwa miesiące wstecz (strzałki) i rok naprzód; święta jak na stronie, w krótkiej wersji
function kalendarz() {
    const wpisy = {}, swieta = {}, t = new Date(), od = new Date(t.getFullYear(), t.getMonth() - 2, 1), dod = new Date(t.getFullYear(), t.getMonth() + 13, 1);
    if (state.events && Object.keys(state.events).length) for (const d = new Date(od); d < dod; d.setDate(d.getDate() + 1)) {
        const e = getEventsForDate(d.getDate(), d.getMonth() + 1, d.getFullYear()); if (e.length) wpisy[ymd(d)] = e.slice(0, 6).map(x => String(x.text).slice(0, 40));
    }
    for (let r = od.getFullYear(); r <= dod.getFullYear(); r++) getHolidays(r).forEach(h => {
        const d = new Date(r, h.m - 1, h.d); if (d >= od && d < dod) (swieta[ymd(d)] = swieta[ymd(d)] || []).push([(SWIETA_KROTKO[h.name] || h.name).replaceAll('\u00ad', ''), h.isFree ? 1 : 0, /^Niedz/.test(h.name) ? 1 : 0]);
    });
    return { wpisy, swieta };
}
async function widzety() {
    const obiady = {}, k = state.kuch;
    if (k && k.plan) Object.keys(k.plan).forEach(t => { if (t < ymd(mPoczatekTyg())) return; const p = parseYmd(t); Object.keys(k.plan[t]).forEach(i => { const d = new Date(p); d.setDate(d.getDate() + +i); obiady[ymd(d)] = k.plan[t][i]; }); });
    const s = state.dysc, log = {};
    if (s) for (let i = 0; i < 2; i++) { const d = new Date(); d.setDate(d.getDate() - i); log[ymd(d)] = Object.keys(s.log[ymd(d)] || {}); }
    const otwarte = (state.tasks || []).filter(t => !t.done);
    const dane = JSON.stringify({
        zadania: otwarte.slice(0, 8).map(t => String(t.text).slice(0, 80)), ile: otwarte.length, obiady, log,
        nawyki: s ? s.nawyki.map(n => ({ id: n.id, r: n.robie, g: n.godz || '', dni: n.dni, c: dNorma(n) })) : [],
        ...kalendarz(), style: ust().widzety
    });
    if (dane === widKlucz) return; widKlucz = dane;
    await cicho(Telefon.widzety({ dane }));
}
let syncT = null;
function sync() { clearTimeout(syncT); syncT = setTimeout(() => { minutnik(); przypomnienia(); widzety(); }, 150); }
document.addEventListener('prl-zapis', sync);

// ---------- WEJŚCIA Z ZEWNĄTRZ: widżet, powiadomienie, udostępnianie ----------
async function otworz(cel) {
    await gotowe;
    const sp = document.getElementById('splash-screen');
    if (sp && sp.style.display !== 'none') { sp.style.display = 'none'; applyNightMode(); }
    while (modalStack.length) { const przed = modalStack.length; const id = modalStack[przed - 1]; if (id === 'archive-fullscreen') exitArchive(); else closeModalUI(id); if (modalStack.length >= przed) break; }
    if (cel === 'notatka') { openModalUI('archive-fullscreen'); createNewNoteMobile(); return; }
    wbUstaw(['kuchnia', 'dyscyplina', 'gazeta', 'kalendarz'].includes(cel) ? cel : cel === 'stop' || cel === 'start' ? 'dyscyplina' : /^dzien-/.test(cel) ? 'kalendarz' : 'dzis');
    if (cel === 'zadanie') { const t = document.getElementById('task-input'); let ile = 0;
        // cofanie historii po zmianie działu zdejmuje zaznaczenie z opóźnieniem, więc przez chwilę pilnujemy pola
        const pole = () => { if (wbWidok !== 'dzis' || modalStack.length) return; if (!ile || document.activeElement !== t) { t.scrollIntoView({ block: 'center' }); t.focus(); cicho(Telefon.klawiatura().then(() => { if (document.activeElement !== t) t.focus(); })); } if (++ile < 9) setTimeout(pole, 280); };
        t.addEventListener('pointerdown', () => { ile = 99; }, { once: true }); pole(); }
    if (cel === 'stop' && state.dysc && state.dysc.timer) dStop();
    if (cel === 'start' && !(state.dysc && state.dysc.timer)) { const n = dWybrany(); if (n) dStart(n.id); else showToast('Nie ma już nawyku na dziś.'); }
    const dz = /^dzien-(\d{4})-(\d\d)-(\d\d)$/.exec(cel || '');
    if (dz) { const [r, m, d] = dz.slice(1).map(Number); state.viewDate = new Date(r, m - 1, d); renderCalendar(); openEventModal(`${d}-${m}-${r}`); }
}
async function odbierz() {
    const o = await Telefon.odbierz();
    if (o.cel) return otworz(o.cel);
    if (o.tekst || o.tytul) { await gotowe; await saveState(); location.href = '/index.html?' + new URLSearchParams({ title: o.tytul || '', text: o.tekst || '' }); }
}
Telefon.addListener('przyszlo', () => cicho(odbierz()));
LocalNotifications.addListener('localNotificationActionPerformed', a => otworz((a.notification.extra || {}).cel));
App.addListener('backButton', () => { if (navGleb() > 0) history.back(); else App.minimizeApp(); });
App.addListener('resume', () => { widKlucz = null; sync(); odswiezZgody(); nowosci(); });

// ---------- PLIKI ----------
const naBase64 = blob => new Promise((r, x) => { const f = new FileReader(); f.onload = () => r(String(f.result).split(',')[1]); f.onerror = x; f.readAsDataURL(blob); });
async function podziel(nazwa, base64, tytul) {
    const { uri } = await Filesystem.writeFile({ path: nazwa, data: base64, directory: Directory.Cache });
    try { await Share.share({ title: tytul || nazwa, files: [uri] }); }
    catch (e) { throw new DOMException(e.message, /cancel/i.test(e.message) ? 'AbortError' : 'NotAllowedError'); } // rezygnacja to nie awaria
}
navigator.canShare = d => !!(d && d.files);
navigator.share = async d => {
    if (d.files) return podziel(d.files[0].name, await naBase64(d.files[0]), d.title);
    return Share.share({ title: d.title, text: d.text, url: d.url });
};
window.exportData = async () => {
    try {
        const f = backupFile();
        await Filesystem.writeFile({ path: 'P.R.L/' + f.name, data: await f.text(), directory: Directory.Documents, encoding: Encoding.UTF8, recursive: true });
        markExported(); showAlert(`Kopia akt zapisana w telefonie:\nDokumenty / P.R.L / ${f.name}\n\nNa wypadek zgubienia telefonu wyślij ją też na Dysk albo e-mailem przyciskiem WYŚLIJ KOPIĘ.`);
    } catch (e) { shareBackup(); }
};
// obrazki do pobrania (dyplom, sprawozdanie) otwierają okno udostępniania
const klik = HTMLAnchorElement.prototype.click;
HTMLAnchorElement.prototype.click = function () {
    if (this.download && this.href.startsWith('data:')) return void podziel(this.download, this.href.split(',')[1]).catch(() => {});
    return klik.call(this);
};

// ---------- AKTUALIZACJE W TLE ----------
let nowa = null, sprawdzono = 0, stanWersji = '';
async function nowosci(recznie) {
    if (!recznie && Date.now() - sprawdzono < 3 * 3600e3) return;
    sprawdzono = Date.now();
    const pisz = t => { stanWersji = t; telRender(); if (recznie) showToast(t); };
    try {
        const { status, data } = await CapacitorHttp.get({ url: WYDANIA() + 'wersja.json?t=' + Date.now(), responseType: 'json', connectTimeout: 15000, readTimeout: 15000 });
        if (status !== 200) throw new Error('HTTP ' + status);
        const w = typeof data === 'string' ? JSON.parse(data) : data;
        const { interfejs } = await Telefon.stan();
        if (!(w.numer > TA.numer)) return pisz('Masz najnowszą wersję.');
        if (w.interfejs > interfejs) return pisz('Jest nowa wersja, ale wymaga zainstalowania nowego pliku APK.');
        const id = 'wydanie-' + w.numer;
        if (!(await LiveUpdate.getDownloadedBundles()).bundleIds.includes(id)) await LiveUpdate.downloadBundle({ bundleId: id, url: WYDANIA() + w.plik, checksum: w.sha256 });
        await LiveUpdate.setNextBundle({ bundleId: id });
        nowa = w; pisz(`Wersja ${w.wydanie} pobrana. Włączy się przy następnym uruchomieniu.`);
    } catch (e) { console.warn('telefon: aktualizacja', e && e.message || e); if (recznie) pisz('Nie udało się sprawdzić aktualizacji. Spróbuj, gdy będzie internet.'); }
}

// ---------- STRONA "TELEFON" W USTAWIENIACH ----------
let zgody = {}, wlaczanie = null; // zgoda, po którą właśnie poszliśmy do ustawień
const ZGODY_SKUPIENIA = [['skupienie', 'Nie przeszkadzać', 'żeby w czasie Skupienia nie przychodziły powiadomienia'], ['wglad', 'Dostęp do danych o użyciu', 'żeby Skupienie wiedziało, że otwierasz inną aplikację'], ['nakladka', 'Wyświetlanie nad innymi aplikacjami', 'żeby Skupienie mogło ją zasłonić i wrócić do planera']];
const WIDZETY = [
    ['meldunek', 'Meldunek dnia', 'zadania, obiad i nawyki na dziś', [['kwity', 'Telegram'], ['d3', 'Tablica odjazdów'], ['d4b', 'Telewizor']]],
    ['dyscyplina', 'Dyscyplina', 'nawyki i minutnik', [['b2', 'Radiobudzik'], ['b5', 'Świecące cyfry'], ['k2', 'Minutnik jajko'], ['k4', 'Minutnik stołowy'], ['n2', 'Zegarek w etui']]]
];
// kalendarz ma jeden wygląd w trzech wielkościach, każda to osobny widżet
const KALENDARZE = [['kal1', 'Dzisiaj', 'mały, 2 na 2 pola'], ['kal2', 'Najbliższe dni', 'średni, 4 na 2 pola'], ['kal3', 'Cały miesiąc', 'duży, 4 na 4 pola, strzałki zmieniają miesiąc']];
const styleWid = w => (WIDZETY.find(x => x[0] === w) || [])[3] || [];
// wygląd, którego już nie ma, zamienia się na domyślny
gotowe.then(() => { const w = ust().widzety; for (const [k, d] of [['meldunek', 'kwity'], ['dyscyplina', 'n2']]) if (!styleWid(k).some(s => s[0] === w[k])) w[k] = d; });
const przel = (k, wl, opis) => `<div class="d-zly${wl ? ' on' : ''}"><button class="d-przel" onclick="prlTelefon('${k}')" role="switch" aria-checked="${wl}" aria-label="${opis}"><i></i></button>`;
// dźwięki idą za widżetem: jajko tyka i dzwoni jak jajko, zegarek jak zegarek
const tykanie = () => { const u = ust(); return `${przel('tykaj', u.tykaj, 'Tykanie')}<b>Tykanie</b><span>${u.tykaj ? '– jak ' + (styleWid('dyscyplina').find(s => s[0] === u.widzety.dyscyplina) || ['', 'zegarek'])[1].toLowerCase() : '– wyłączone, alarm i tak zadzwoni'}</span></div>`; };
window.prlSkupienie = () => { const wl = !!ust().skupienie; return `<div class="t-skup">${przel('skupienie', wl, 'Skupienie')}<b>Skupienie</b><span>${!wl ? '– teraz sam minutnik: odlicza, dzwoni i zalicza' : ust().blokada ? '– cisza i blokada innych aplikacji' : '– cisza, bez powiadomień'}</span></div>${tykanie()}</div>`; };
function telRender() {
    const el = document.getElementById('tel-box'); if (!el || typeof state === 'undefined' || !stateLoaded) return;
    const u = ust(), zg = (ok, nazwa, po, k) => `<li class="${ok ? 'ok' : ''}"><span><b>${nazwa}</b>${po}</span>${ok ? '<em>jest</em>' : `<button class="d-btn r" onclick="prlTelefon('${k}')">Zezwól</button>`}</li>`;
    el.innerHTML = `<div class="d-druk t-kar"><div class="t">Zgody telefonu<small>żadna nie jest obowiązkowa</small></div><ul class="t-zg">
            ${zg(zgody.powiadomienia, 'Powiadomienia', 'syrena i przypomnienia o nawykach', 'z-powiadomienia')}
            ${zg(zgody.skupienie, 'Nie przeszkadzać', 'cisza w czasie Skupienia', 'z-skupienie')}
            ${zg(zgody.wglad, 'Dostęp do użycia', 'tylko do blokady: widzi, że otwierasz inną aplikację', 'z-wglad')}
            ${zg(zgody.nakladka, 'Wyświetlanie nad innymi', 'tylko do blokady: zasłania inną aplikację', 'z-nakladka')}
            ${zg(zgody.budziki !== false, 'Budziki', 'dzwonek i syrena równo o czasie', 'z-budziki')}
            ${zg(zgody.bateria, 'Praca bez oszczędzania', 'żeby telefon nie usypiał przypomnień', 'z-bateria')}</ul><p class="m-op">Bez żadnej zgody minutnik też odlicza, dzwoni i zalicza nawyk.</p></div>
        <div class="d-druk t-kar"><div class="t">Syrena i przypomnienia</div>
            ${przel('syrena', u.syrena, 'Syrena')}<b>Syrena</b><span>codziennie o</span><input type="time" class="m-in t-godz" value="${u.godz}" onchange="prlTelefon('godz', this.value)" aria-label="Godzina syreny"></div>
            ${przel('nawyki', u.nawyki, 'Przypomnienia o nawykach')}<b>Nawyki</b><span>o godzinach z planu nawyków</span></div></div>
        <div class="d-druk t-kar"><div class="t">Dźwięki minutnika</div>
            ${tykanie()}
            <p class="m-op">Tykanie i alarm brzmią jak wybrany niżej widżet Dyscypliny. Alarm dzwoni zawsze.</p></div>
        <div class="d-druk t-kar"><div class="t">Pełne skupienie</div>
            ${przel('skupienie', u.skupienie, 'Skupienie')}<b>Skupienie</b><span>minutnik wycisza powiadomienia do końca czasu</span></div>
            ${przel('blokada', u.blokada, 'Blokada innych aplikacji')}<b>Blokada</b><span>w czasie Skupienia zawraca z innych aplikacji, wymaga dwóch zgód</span></div>
            <p class="m-op">Rozmowy telefoniczne i budzik działają zawsze. Skupienie kończy się samo z minutnikiem albo po naciśnięciu Stop.</p></div>
        <div class="d-druk t-kar"><div class="t">Widżety</div>
            ${WIDZETY.map(([w, n, op, style]) => `<div class="t-wid2"><div class="t-pod">${n}<small>${op}</small></div><div class="t-gal" data-wid="${w}">${style.map(([k, st]) => `<button class="${u.widzety[w] === k ? 'akt' : ''}" onclick="prlWidzet('${w}','${k}')" aria-label="${n}, ${st}: podgląd"><i><img data-pod="${w}|${k}" src="${podglady[w + '|' + k] || 'widzety/' + k + '.webp'}" alt=""></i><span>${st}</span></button>`).join('')}</div></div>`).join('')}
            <div class="t-wid2"><div class="t-pod">Kalendarz<small>obrazek zmienia się z porą roku</small></div><div class="t-gal">${KALENDARZE.map(([k, st]) => `<button onclick="prlWidzet('${k}','${k}')" aria-label="Kalendarz, ${st}: podgląd"><i><img data-pod="${k}|${k}" src="${podglady[k + '|' + k] || 'widzety/' + k + '.webp'}" alt=""></i><span>${st}</span></button>`).join('')}</div></div>
            <p class="m-op">Dotknij wyglądu, żeby zobaczyć go w dużym podglądzie i wybrać. Czerwona ramka to wygląd używany teraz.</p></div>
        <div class="d-druk t-kar"><div class="t">Wersja<small>wydanie ${TA.wydanie} • nr ${TA.numer} • aplikacja ${zgody.wersja || ''}</small></div><p class="m-op">${stanWersji || 'Nowe wersje pobierają się same, w tle.'}</p>
            <div class="t-wid">${nowa ? `<button class="d-btn r" onclick="prlTelefon('wlacz')">Włącz teraz</button>` : `<button class="d-btn j" onclick="prlTelefon('sprawdz')">Sprawdź aktualizacje</button>`}</div></div>`;
}
// podgląd rysuje ten sam kod, który maluje widżet na ekranie głównym, na prawdziwych danych
const podglady = {}; let podgladyKlucz = null;
async function wczytajPodglady() {
    if (podgladyKlucz === widKlucz && Object.keys(podglady).length) return; podgladyKlucz = widKlucz;
    for (const [w, k] of [...WIDZETY.flatMap(([w, , , st]) => st.map(([k]) => [w, k])), ...KALENDARZE.map(([k]) => [k, k])]) {
        try { podglady[w + '|' + k] = (await Telefon.podgladWidzetu({ ktory: w, styl: k })).obraz; } catch (e) { continue; }
        document.querySelectorAll(`img[data-pod="${w}|${k}"]`).forEach(i => { i.src = podglady[w + '|' + k]; });
    }
}
window.prlWidzet = (w, k) => {
    const kal = KALENDARZE.some(x => x[0] === w), lista = kal ? KALENDARZE : styleWid(w), i = lista.findIndex(s => s[0] === k), n = lista.length, uz = !kal && ust().widzety[w] === k;
    const obok = d => { const s = lista[(i + d + n) % n][0]; return `prlWidzet('${kal ? s : w}','${s}')`; };
    mOkno('t-podglad', `<h3 class="m-tyt">${kal ? 'Kalendarz' : WIDZETY.find(x => x[0] === w)[1]}</h3>
        <div class="t-duzy"><button onclick="${obok(-1)}" aria-label="Poprzedni wygląd">‹</button><i><img data-pod="${w}|${k}" src="${podglady[w + '|' + k] || 'widzety/' + k + '.webp'}" alt="Podgląd widżetu"></i><button onclick="${obok(1)}" aria-label="Następny wygląd">›</button></div>
        <p class="t-nazwa"><b>${lista[i][1]}</b><span>${kal ? lista[i][2] : `${i + 1} z ${n}`}${uz ? ' • używany teraz' : ''}</span></p>
        <div class="m-pr"><button class="d-btn j" onclick="mZamknij('t-podglad')">Zamknij</button><span class="t-2">${uz || kal ? '' : `<button class="d-btn" onclick="prlTelefon('styl-${w}','${k}'); prlWidzet('${w}','${k}')">Wybierz</button>`}<button class="d-btn r" onclick="${kal ? '' : `prlTelefon('styl-${w}','${k}'); `}mZamknij('t-podglad'); prlTelefon('w-${w}')">Na ekran</button></span></div>`).firstElementChild.classList.add('t-okno');
};
async function odswiezZgody() {
    const bylo = zgody.budziki;
    try { zgody = await Telefon.stan(); } catch (e) {}
    if (bylo === false && zgody.budziki) { minKlucz = null; sync(); } // świeża zgoda: budziki ustawiamy od nowa, już co do sekundy
    if (wlaczanie) { const w = wlaczanie; wlaczanie = null; if (zgody[w]) setTimeout(() => window.prlTelefon('skupienie'), 300); }
    document.querySelectorAll('[onclick*="requestFCMToken"]').forEach(b => { b.style.display = zgody.powiadomienia ? 'none' : ''; });
    telRender();
}
window.prlTelefon = async (co, w) => {
    const u = ust(), zapisz = () => { saveState(); telRender(); if (typeof dPlanRender === 'function') dPlanRender(); };
    if (co === 'godz') { if (/^\d\d:\d\d$/.test(w)) { u.godz = w; saveState(); } return; }
    if (co === 'skupienie' ? !u.skupienie : co === 'blokada' && !u.blokada && u.skupienie) {
        try { zgody = await Telefon.stan(); } catch (e) {}
        const brak = ZGODY_SKUPIENIA.filter(([k]) => !zgody[k] && (k === 'skupienie' || co === 'blokada' || u.blokada))[0];
        if (brak) {
            const idz = () => { wlaczanie = co === 'skupienie' ? brak[0] : null; if (co === 'blokada') { u.blokada = true; zapisz(); } cicho(Telefon.ustawienia({ ktore: brak[0] })); };
            // pierwsze pytanie: kto nie chce dawać zgód, zostaje przy samym minutniku
            if (co === 'skupienie' && brak[0] === 'skupienie') return showChoice(`Skupienie wycisza powiadomienia${u.blokada ? ' i nie wpuszcza do innych aplikacji' : ''}. Telefon poprosi o zgody.\n\nNie musisz ich dawać. Sam minutnik też odlicza, dzwoni i zalicza nawyk.`, 'Sam minutnik', () => {}, 'Daj zgody', idz);
            const tekst = `Skupienie potrzebuje zgody „${brak[1]}”, ${brak[2]}.\n\nNa liście, która się otworzy, włącz P.R.L. i wróć tutaj.`;
            if (co === 'blokada') return showConfirm(tekst, idz);
            return showChoice(tekst + '\n\nJeśli przełącznik jest szary: Ustawienia, Aplikacje, P.R.L., trzy kropki, „Zezwól na ustawienia z ograniczeniami”.', 'Bez blokady', () => { u.blokada = false; u.skupienie = true; zapisz(); }, 'Otwórz', idz);
        }
    }
    if (['syrena', 'nawyki', 'skupienie', 'tykaj', 'blokada'].includes(co)) { u[co] = !u[co]; return zapisz(); }
    if (co === 'z-powiadomienia') { await window.requestFCMToken(); return odswiezZgody(); }
    if (co.startsWith('z-')) return cicho(Telefon.ustawienia({ ktore: co.slice(2) }));
    if (co.startsWith('w-')) { const r = await Telefon.dodajWidzet({ ktory: co.slice(2) }).catch(() => ({})); if (!r.ok) showAlert('Przytrzymaj palec na pustym miejscu ekranu głównego, wybierz „Widżety”, a potem P.R.L.'); return; }
    if (co.startsWith('styl-')) { WIDZETY.forEach(([k]) => { if ((co === 'styl-wszystkie' || co === 'styl-' + k) && styleWid(k).some(s => s[0] === w)) u.widzety[k] = w; }); return zapisz(); }
    if (co === 'sprawdz') return nowosci(true);
    if (co === 'wlacz') { await saveState(); return LiveUpdate.reload(); }
};
WB_IKONY.telefon = '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>';
WB_MENU[WB_MENU.length - 1][1].unshift(['telefon', 'Ustawienia i widżety']); WB_POZ.push(['telefon', 'Ustawienia i widżety']); WB_NAZWY.telefon = 'Ustawienia i widżety';
{ const el = document.createElement('div'); el.dataset.w = 'telefon'; el.id = 'tel-box'; document.querySelector('[data-w="kopie"]').before(el); }
new MutationObserver(() => { if (document.body.dataset.widok === 'telefon') { odswiezZgody(); wczytajPodglady(); } }).observe(document.body, { attributes: true, attributeFilter: ['data-widok'] });

// ---------- START ----------
gotowe.then(async () => {
    cicho(LiveUpdate.ready()); // bez tego meldunku telefon wróci do poprzedniej wersji
    await cicho(odbierz()); // najpierw to, po co ktoś przyszedł (widżet, powiadomienie), dopiero potem reszta
    await cicho(kanaly()); await odswiezZgody(); sync();
    const pusto = !(state.tasks || []).length && !(state.notes || []).length && !(state.plans || []).length;
    if (pusto && !ust().powitanie) document.addEventListener('click', function pow() {
        if (document.getElementById('splash-screen').style.opacity !== '0') return;
        document.removeEventListener('click', pow); ust().powitanie = true; saveState();
        setTimeout(() => showChoice('Masz już akta w dotychczasowej aplikacji P.R.L.?\n\nPobierz tam kopię (Kopie zapasowe), a tutaj ją wgraj. Przejdą zadania, notatki, nawyki i kuchnia.', 'Zaczynam od zera', () => {}, 'Wgraj kopię', () => document.getElementById('import-upload').click()), 1500);
    });
    setTimeout(nowosci, 4000);
});
