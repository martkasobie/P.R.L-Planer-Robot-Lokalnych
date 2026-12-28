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

const ust = () => { const u = state.telefon = state.telefon || {}; return Object.assign(u, { syrena: true, godz: '17:00', nawyki: true, skupienie: false, tykanie: false, ...u, widzety: { meldunek: 'maszynopis', jadlospis: 'maszynopis', dyscyplina: 'maszynopis', ...(u.widzety || {}) } }); };

// ---------- MINUTNIK, SKUPIENIE ----------
let minKlucz = null;
async function minutnik() {
    const s = state.dysc, t = s && s.timer, n = t && s.nawyki.find(x => x.id === t.id);
    const norma = n ? dNorma(n) : 0, k = n ? [t.id, t.start, norma, ust().skupienie].join('|') : '';
    if (k === minKlucz) return; minKlucz = k;
    if (n) await cicho(Telefon.minutnikStart({ tytul: n.robie, start: t.start, koniec: t.start + norma * 60000, skupienie: !!ust().skupienie }));
    else await cicho(Telefon.minutnikStop());
}
// tykanie słychać tylko przy otwartej aplikacji
let tyk = 0;
setInterval(() => {
    if (document.hidden || typeof state === 'undefined' || !state.dysc || !state.dysc.timer || !ust().tykanie) return;
    try {
        if (audioCtx.state === 'suspended') audioCtx.resume();
        const o = audioCtx.createOscillator(), g = audioCtx.createGain(), c = audioCtx.currentTime; tyk ^= 1;
        o.type = 'square'; o.frequency.value = tyk ? 1900 : 1500; g.gain.setValueAtTime(0.05, c); g.gain.exponentialRampToValueAtTime(0.0001, c + 0.03);
        o.connect(g); g.connect(audioCtx.destination); o.start(c); o.stop(c + 0.04);
    } catch (e) {}
}, 1000);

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
async function widzety() {
    const obiady = {}, k = state.kuch;
    if (k && k.plan) Object.keys(k.plan).forEach(t => { if (t < ymd(mPoczatekTyg())) return; const p = parseYmd(t); Object.keys(k.plan[t]).forEach(i => { const d = new Date(p); d.setDate(d.getDate() + +i); obiady[ymd(d)] = k.plan[t][i]; }); });
    const s = state.dysc, log = {};
    if (s) for (let i = 0; i < 2; i++) { const d = new Date(); d.setDate(d.getDate() - i); log[ymd(d)] = Object.keys(s.log[ymd(d)] || {}); }
    const otwarte = (state.tasks || []).filter(t => !t.done);
    const dane = JSON.stringify({
        zadania: otwarte.slice(0, 8).map(t => String(t.text).slice(0, 80)), ile: otwarte.length, obiady, log,
        nawyki: s ? s.nawyki.map(n => ({ id: n.id, r: n.robie, g: n.godz || '', dni: n.dni, c: dNorma(n) })) : [],
        style: ust().widzety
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
    wbUstaw(['kuchnia', 'dyscyplina', 'gazeta', 'kalendarz'].includes(cel) ? cel : cel === 'stop' ? 'dyscyplina' : 'dzis');
    if (cel === 'zadanie') { const t = document.getElementById('task-input'); t.scrollIntoView({ block: 'center' }); t.focus(); }
    if (cel === 'stop' && state.dysc && state.dysc.timer) dStop();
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
let zgody = {};
const STYLE = [['maszynopis', 'Maszynopis z kalką'], ['kwity', 'Kwity i bilety'], ['szafa', 'Szafa kartotekowa'], ['szuflada', 'Drewniana szuflada']];
const WIDZETY = [['meldunek', 'Meldunek dnia'], ['jadlospis', 'Jadłospis'], ['dyscyplina', 'Dyscyplina']];
const przel = (k, wl, opis) => `<div class="d-zly${wl ? ' on' : ''}"><button class="d-przel" onclick="prlTelefon('${k}')" role="switch" aria-checked="${wl}" aria-label="${opis}"><i></i></button>`;
window.prlSkupienie = () => { const wl = !!ust().skupienie; return `<div class="t-skup">${przel('skupienie', wl, 'Skupienie')}<b>Skupienie</b><span>${wl ? '– minutnik wycisza telefon' : '– telefon bez wyciszania'}</span></div></div>`; };
function telRender() {
    const el = document.getElementById('tel-box'); if (!el || typeof state === 'undefined' || !stateLoaded) return;
    const u = ust(), zg = (ok, nazwa, po, k) => `<li class="${ok ? 'ok' : ''}"><span><b>${nazwa}</b>${po}</span>${ok ? '<em>jest</em>' : `<button class="d-btn r" onclick="prlTelefon('${k}')">Zezwól</button>`}</li>`;
    el.innerHTML = `<div class="d-druk t-kar"><div class="t">Zgody telefonu</div><ul class="t-zg">
            ${zg(zgody.powiadomienia, 'Powiadomienia', 'syrena, nawyki i minutnik', 'z-powiadomienia')}
            ${zg(zgody.skupienie, 'Nie przeszkadzać', 'potrzebne do Skupienia', 'z-skupienie')}
            ${zg(zgody.budziki !== false, 'Budziki', 'dzwonek i syrena równo o czasie', 'z-budziki')}
            ${zg(zgody.bateria, 'Praca bez oszczędzania', 'żeby telefon nie usypiał przypomnień', 'z-bateria')}</ul></div>
        <div class="d-druk t-kar"><div class="t">Syrena i przypomnienia</div>
            ${przel('syrena', u.syrena, 'Syrena')}<b>Syrena</b><span>codziennie o</span><input type="time" class="m-in t-godz" value="${u.godz}" onchange="prlTelefon('godz', this.value)" aria-label="Godzina syreny"></div>
            ${przel('nawyki', u.nawyki, 'Przypomnienia o nawykach')}<b>Nawyki</b><span>o godzinach z planu nawyków</span></div></div>
        <div class="d-druk t-kar"><div class="t">Minutnik</div>
            ${przel('skupienie', u.skupienie, 'Skupienie')}<b>Skupienie</b><span>minutnik włącza „Nie przeszkadzać” i sam je wyłącza na koniec</span></div>
            ${przel('tykanie', u.tykanie, 'Tykanie')}<b>Tykanie</b><span>słychać przy otwartej aplikacji</span></div></div>
        <div class="d-druk t-kar"><div class="t">Wygląd widżetów</div>
            <div class="t-styl">${STYLE.map(([k, n]) => `<button class="${WIDZETY.every(w => u.widzety[w[0]] === k) ? 'akt' : ''}" onclick="prlTelefon('styl-wszystkie', '${k}')"><img src="widzety/${k}.webp" alt=""><span>${n}</span></button>`).join('')}</div>
            <div class="t-pod">Albo każdy widżet inny</div>
            ${WIDZETY.map(([w, n]) => `<div class="t-wyb"><b>${n}</b><select class="m-in" aria-label="Styl: ${n}" onchange="prlTelefon('styl-${w}', this.value)">${STYLE.map(([k, s]) => `<option value="${k}"${u.widzety[w] === k ? ' selected' : ''}>${s}</option>`).join('')}</select><button class="d-btn" onclick="prlTelefon('w-${w}')" aria-label="Dodaj na ekran główny: ${n}">Dodaj</button></div>`).join('')}
            <p class="m-op">„Dodaj” przypina widżet do ekranu głównego. Style możesz mieszać, a zmiana od razu przechodzi na przypięte widżety.</p></div>
        <div class="d-druk t-kar"><div class="t">Wersja<small>wydanie ${TA.wydanie} • nr ${TA.numer} • aplikacja ${zgody.wersja || ''}</small></div><p class="m-op">${stanWersji || 'Nowe wersje pobierają się same, w tle.'}</p>
            <div class="t-wid">${nowa ? `<button class="d-btn r" onclick="prlTelefon('wlacz')">Włącz teraz</button>` : `<button class="d-btn j" onclick="prlTelefon('sprawdz')">Sprawdź aktualizacje</button>`}</div></div>`;
}
async function odswiezZgody() {
    const bylo = zgody.budziki;
    try { zgody = await Telefon.stan(); } catch (e) {}
    if (bylo === false && zgody.budziki) { minKlucz = null; sync(); } // świeża zgoda: budziki ustawiamy od nowa, już co do sekundy
    document.querySelectorAll('[onclick*="requestFCMToken"]').forEach(b => { b.style.display = zgody.powiadomienia ? 'none' : ''; });
    telRender();
}
window.prlTelefon = async (co, w) => {
    const u = ust(), zapisz = () => { saveState(); telRender(); if (typeof dPlanRender === 'function') dPlanRender(); };
    if (co === 'godz') { if (/^\d\d:\d\d$/.test(w)) { u.godz = w; saveState(); } return; }
    if (co === 'skupienie' && !u.skupienie) {
        await odswiezZgody();
        if (!zgody.skupienie) return showConfirm('Żeby minutnik mógł wyciszać telefon, włącz P.R.L. na liście „Nie przeszkadzać”, która się teraz otworzy, a potem wróć i włącz Skupienie jeszcze raz.', () => cicho(Telefon.ustawienia({ ktore: 'skupienie' })));
    }
    if (['syrena', 'nawyki', 'skupienie', 'tykanie'].includes(co)) { u[co] = !u[co]; return zapisz(); }
    if (co === 'z-powiadomienia') { await window.requestFCMToken(); return odswiezZgody(); }
    if (co.startsWith('z-')) return cicho(Telefon.ustawienia({ ktore: co.slice(2) }));
    if (co.startsWith('w-')) { const r = await Telefon.dodajWidzet({ ktory: co.slice(2) }).catch(() => ({})); if (!r.ok) showAlert('Przytrzymaj palec na pustym miejscu ekranu głównego, wybierz „Widżety”, a potem P.R.L.'); return; }
    if (co.startsWith('styl-') && STYLE.some(s => s[0] === w)) { WIDZETY.forEach(([k]) => { if (co === 'styl-wszystkie' || co === 'styl-' + k) u.widzety[k] = w; }); return zapisz(); }
    if (co === 'sprawdz') return nowosci(true);
    if (co === 'wlacz') { await saveState(); return LiveUpdate.reload(); }
};
WB_IKONY.telefon = '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>';
WB_MENU[WB_MENU.length - 1][1].unshift(['telefon', 'Telefon']); WB_POZ.push(['telefon', 'Telefon']); WB_NAZWY.telefon = 'Telefon';
{ const el = document.createElement('div'); el.dataset.w = 'telefon'; el.id = 'tel-box'; document.querySelector('[data-w="kopie"]').before(el); }
new MutationObserver(() => { if (document.body.dataset.widok === 'telefon') odswiezZgody(); }).observe(document.body, { attributes: true, attributeFilter: ['data-widok'] });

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
