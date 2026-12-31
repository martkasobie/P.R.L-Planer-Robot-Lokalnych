// ===== MODUŁY: DYSCYPLINA i KUCHNIA =====
// Dane trzymamy w state.dysc i state.kuch, więc wchodzą do kopii zapasowej razem z resztą akt.

const DNI_KR = ['PN', 'WT', 'ŚR', 'CZ', 'PT', 'SB', 'ND'];
const mDzienTyg = d => (d.getDay() + 6) % 7; // 0 = poniedziałek
function mPoczatekTyg(d = new Date()) { const x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() - mDzienTyg(x)); return x; }
function mNrTyg(d = new Date()) { const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())); const dz = t.getUTCDay() || 7; t.setUTCDate(t.getUTCDate() + 4 - dz); const r = new Date(Date.UTC(t.getUTCFullYear(), 0, 1)); return Math.ceil(((t - r) / 864e5 + 1) / 7); }
function mKluczTyg(d = new Date()) { return ymd(mPoczatekTyg(d)); }
const mEsc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const mId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
function mOkno(id, html) {
    let el = document.getElementById(id);
    if (!el) { el = document.createElement('div'); el.id = id; el.className = 'app-modal-overlay'; const al = document.getElementById('alert-modal'); al.parentNode.insertBefore(el, al); }
    el.innerHTML = `<div class="app-modal-window m-okno">${html}</div>`;
    openModalUI(id);
    return el;
}
const mZamknij = id => closeModalUI(id);
// pole tekstowe rośnie razem z treścią
function mRosnij(el) { if (!el) return; el.style.height = 'auto'; el.style.height = (el.scrollHeight + 2) + 'px'; }

// ---------- DYSCYPLINA ----------
// przykłady wpisywane przez wcześniejsze wersje
const D_PRZYKLADY = ['jezyk|Przy porannej kawie|Nauka|01234|15|5|07:30', 'ruch|Po pracy|Spacer lub ćwiczenia|024|30|10|17:30', 'hobby|Po kolacji|Hobby|13|30|10|19:00', 'porzadki|Po śniadaniu|Porządki|5|45|15|10:00',
    'jezyk|Przy kawie|Nauka|0123456|15|5|07:30', '3d|Po kolacji|Hobby|02|45|10|18:30', 'aplikacja|Po kolacji|Własny projekt|13|45|10|18:30', 'lista|Po obiedzie|Lista zakupów|5|10|5|14:00', 'gotowanie|W niedzielę|Gotowanie na tydzień|6|120|30|11:00'];
function dStan() {
    if (!state.dysc) {
        state.dysc = {
            // jeden nawyk na pokaz, resztę każdy dopisuje sam
            nawyki: [{ id: 'ruch', gdy: 'Po pracy', robie: 'Spacer lub ćwiczenia', dni: [0, 2, 4], czas: 30, min: 10, godz: '17:30', przyp: true }],
            log: {}, zly: null, cele: {}, timer: null, od: todayYmd(), ogolne: true, jeden: true
        };
    }
    const s = state.dysc; s.od = s.od || todayYmd(); s.log = s.log || {}; s.cele = s.cele || {}; s.nawyki = s.nawyki || [];
    // wcześniejsze nazwy startowe zamieniamy na ogólne; własnych nazw i wpisów nie ruszamy
    if (!s.ogolne) {
        const nowe = { jezyk: ['Język', 'Nauka'], '3d': ['3D', 'Hobby'], aplikacja: ['Aplikacja', 'Własny projekt'], gotowanie: ['Zakupy, gotowanie, pakowanie', 'Gotowanie na tydzień'] };
        s.nawyki.forEach(n => { const z = nowe[n.id]; if (z && n.robie === z[0]) n.robie = z[1]; });
        s.ogolne = true;
    }
    // z dawnych przykładów zostaje jeden; nawyki zmienione, wykonywane albo własne nie są ruszane
    if (!s.jeden) {
        const przyklad = n => D_PRZYKLADY.includes([n.id, n.gdy, n.robie, n.dni.join(''), n.czas, n.min, n.godz].join('|')) && !Object.values(s.log).some(l => l[n.id]) && !(s.timer && s.timer.id === n.id);
        const pr = s.nawyki.filter(przyklad), zostaje = pr.find(n => n.id === 'gotowanie') || pr[0];
        s.nawyki = s.nawyki.filter(n => n === zostaje || !pr.includes(n));
        s.jeden = true;
    }
    return s;
}
const dZly = () => dStan().zly === todayYmd();
const dNorma = n => dZly() ? n.min : n.czas;
function dWpis(dzien, id) { const l = dStan().log[dzien]; return l ? l[id] : null; }
function dDzisiejsze() {
    const t = mDzienTyg(new Date());
    return dStan().nawyki.filter(n => n.dni.includes(t)).sort((a, b) => (a.godz || '99').localeCompare(b.godz || '99'));
}
function dZapisz(id, minuty, kiedy = new Date()) {
    const s = dStan(), d = ymd(kiedy); s.log[d] = s.log[d] || {};
    const n = s.nawyki.find(x => x.id === id); if (!n) return;
    s.log[d][id] = { min: Math.max(1, Math.round(minuty)), godz: String(kiedy.getHours()).padStart(2, '0') + ':' + String(kiedy.getMinutes()).padStart(2, '0'), zly: s.zly === d };
    if (typeof dodajGrosze === 'function') dodajGrosze(20);
    saveState(); try { playSound('stamp'); } catch (e) {}
}
function dWykonano(id) {
    const s = dStan(), n = s.nawyki.find(x => x.id === id); if (!n) return;
    if (s.timer && s.timer.id === id) return dStop();
    dZapisz(id, dNorma(n)); dRender();
}
function dCofnij(id) {
    const s = dStan(), d = todayYmd();
    if (s.log[d] && s.log[d][id]) { delete s.log[d][id]; if (typeof dodajGrosze === 'function') dodajGrosze(-20); saveState(); }
    dRender();
}
function dStart(id) {
    const s = dStan(), inny = s.timer && s.timer.id !== id ? s.nawyki.find(x => x.id === s.timer.id) : null;
    if (inny) return showAlert(`Minutnik już liczy: ${inny.robie}. Najpierw naciśnij Stop.`);
    s.timer = { id, start: Date.now(), cel: dNorma(s.nawyki.find(x => x.id === id) || { min: 1, czas: 1 }) }; saveState(); dRender();
}
// minutnik liczy tylko do ustawionego czasu: wtedy sam się wyłącza, dzwoni i zalicza nawyk, także po powrocie do aplikacji
const dCel = (t, n) => t.cel || dNorma(n);
function dKoniecCzasu() {
    const s = state && state.dysc, t = s && s.timer; if (!t) return false;
    const n = s.nawyki.find(x => x.id === t.id); if (!n) { s.timer = null; saveState(); return false; }
    const koniec = t.start + dCel(t, n) * 60000; if (Date.now() < koniec) return false;
    s.timer = null; if (!dWpis(ymd(new Date(koniec)), n.id)) dZapisz(n.id, dCel(t, n), new Date(koniec)); else saveState();
    // w aplikacji dzwoni telefon, w przeglądarce sama strona
    if (typeof PRL_NATYWNA === 'undefined' && Date.now() - koniec < 60000) dAlarm();
    dRender(); return true;
}
function dAlarm() {
    try {
        if (audioCtx.state === 'suspended') audioCtx.resume();
        for (let i = 0; i < 24; i++) {
            const o = audioCtx.createOscillator(), g = audioCtx.createGain(), c = audioCtx.currentTime + Math.floor(i / 4) * 1.1 + (i % 4) * 0.16;
            o.type = 'triangle'; o.frequency.value = i % 2 ? 1760 : 2093; g.gain.setValueAtTime(0.0001, c); g.gain.exponentialRampToValueAtTime(0.35, c + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, c + 0.14);
            o.connect(g); g.connect(audioCtx.destination); o.start(c); o.stop(c + 0.15);
        }
    } catch (e) {}
}
function dStop() {
    if (dKoniecCzasu()) return;
    const s = dStan(), t = s.timer; if (!t) return;
    const n = s.nawyki.find(x => x.id === t.id); s.timer = null;
    const min = (Date.now() - t.start) / 60000;
    if (n && min >= Math.max(1, Math.min(n.min, dCel(t, n)))) dZapisz(n.id, min);
    else saveState();
    dRender();
}
function dZlyPrzelacz() { const s = dStan(); s.zly = dZly() ? null : todayYmd(); saveState(); dRender(); }

// tydzień: plan (zaplanowane dni do dziś), wykonane, minuty, procent normy
function dTydzien() {
    const s = dStan(), pocz = mPoczatekTyg(), dzis = mDzienTyg(new Date());
    const wiersze = s.nawyki.map(n => {
        let plan = 0, wyk = 0, min = 0, norma = 0;
        for (let i = 0; i <= dzis; i++) {
            const d = new Date(pocz); d.setDate(d.getDate() + i); const k = ymd(d), w = dWpis(k, n.id);
            if (!n.dni.includes(i)) { if (w) { wyk++; min += w.min; } continue; } // zrobione poza planem też się liczy
            if (k < (n.od || s.od) && !w) continue; // dni sprzed założenia nawyku się nie liczą
            const zly = s.zly === k || (w && w.zly);
            plan++; norma += zly ? n.min : n.czas;
            if (w) { wyk++; min += w.min; }
        }
        return { n, plan, wyk, min, proc: norma ? Math.min(100, Math.round(min / norma * 100)) : null };
    });
    const plan = wiersze.reduce((a, w) => a + w.plan, 0), wyk = wiersze.reduce((a, w) => a + w.wyk, 0), min = wiersze.reduce((a, w) => a + w.min, 0);
    // minuty dziennie (wszystkie zadania)
    const dni = [], normy = [], mins = [];
    for (let i = 0; i < 7; i++) {
        const d = new Date(pocz); d.setDate(d.getDate() + i); const k = ymd(d);
        const l = s.log[k] || {}; dni.push(i <= dzis && (k >= s.od || Object.keys(l).length) ? Object.values(l).reduce((a, w) => a + (w.min || 0), 0) : null);
        const zaplan = s.nawyki.filter(n => n.dni.includes(i));
        normy.push(zaplan.reduce((a, n) => a + n.czas, 0)); mins.push(zaplan.reduce((a, n) => a + n.min, 0));
    }
    const sr = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : 0;
    return { wiersze, plan, wyk, min, proc: plan ? Math.min(100, Math.round(wyk / plan * 100)) : 0, dni, norma: sr(normy), minimum: sr(mins), dzis };
}
function dWykres(t) {
    const W = 290, H = 112, x = i => 26 + i * 40, maxV = Math.max(60, t.norma * 1.25, ...t.dni.filter(v => v != null));
    const y = v => 92 - (v / maxV) * 80;
    let s = `<svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" class="d-wykres" role="img" aria-label="Minuty dziennie w tym tygodniu">`;
    s += `<g class="d-os">${[0, Math.round(maxV / 2), Math.round(maxV)].map(v => `<text x="2" y="${y(v) + 3}">${v}</text>`).join('')}${DNI_KR.map((d, i) => `<text x="${x(i) - 6}" y="108">${d}</text>`).join('')}</g>`;
    s += `<path d="M16 ${y(t.norma).toFixed(1)} H${W - 4}" class="d-norma"/><text x="${W - 34}" y="${(y(t.norma) - 3).toFixed(1)}" class="d-lab">norma</text>`;
    s += `<path d="M16 ${y(t.minimum).toFixed(1)} H${W - 4}" class="d-min"/><text x="${W - 44}" y="${(y(t.minimum) - 3).toFixed(1)}" class="d-lab">minimum</text>`;
    const pkt = t.dni.map((v, i) => v == null ? null : [x(i), y(v), v]).filter(Boolean);
    if (pkt.length > 1) s += `<path d="M${pkt.map(p => p[0] + ' ' + p[1].toFixed(1)).join(' L')}" class="d-linia"/>`;
    pkt.forEach((p, i) => { const dz = i === pkt.length - 1; s += `<circle cx="${p[0]}" cy="${p[1].toFixed(1)}" r="${dz ? 4.5 : 3}" class="${dz ? 'd-pkt dz' : 'd-pkt'}"/><text x="${p[0] - 6}" y="${(p[1] - 7).toFixed(1)}" class="d-war">${p[2]}</text>`; });
    return s + '</svg>';
}
let dForm = null; // null – formularz zamknięty, '' – nowy nawyk, id – edycja
function dRender() {
    const caly = document.getElementById('dysc-box'); if (!caly) return;
    if (!caly.firstElementChild) caly.innerHTML = '<div id="dysc-gora"></div><div id="dysc-cel"></div><div id="dysc-druk"></div><div id="dysc-plan"></div>';
    const box = document.getElementById('dysc-gora');
    const zly = dZly(), teraz = new Date(), hhmm = String(teraz.getHours()).padStart(2, '0') + ':' + String(teraz.getMinutes()).padStart(2, '0');
    let h = `<div class="d-zly${zly ? ' on' : ''}"><button class="d-przel" onclick="dZlyPrzelacz()" role="switch" aria-checked="${zly}" aria-label="Zły dzień"><i></i></button><b>Zły dzień</b><span>${zly ? '– dziś wystarczy minimum, liczy się jako 100% normy' : '– minimum = 100% normy'}</span></div>`;
    box.innerHTML = h;
    dCelRender();
    const t = dTydzien();
    h = `<div class="d-druk"><div class="t">Sprawozdanie tygodniowe<small>z wykonania planu • tydz. ${mNrTyg()} • stan na ${teraz.toLocaleDateString('pl-PL', { day: 'numeric', month: 'short' })}, ${hhmm}</small></div>
        <table><tr><th>ZADANIE</th><th>PLAN</th><th>WYK.</th><th>MIN.</th><th class="w">% NORMY</th></tr>
        ${t.wiersze.map(w => `<tr><td>${mEsc(w.n.robie)}</td><td>${w.plan}</td><td>${w.wyk}</td><td>${w.min}</td><td class="pc">${w.proc === null ? '<span>–</span>' : `<i style="width:${w.proc}%"></i><span>${w.proc}%</span>`}</td></tr>`).join('')}
        <tr class="suma"><td>Razem</td><td>${t.plan}</td><td>${t.wyk}</td><td>${t.min}</td><td class="pc"><i style="width:${t.proc}%"></i><span>${t.proc}%</span></td></tr></table>
        <div class="zal"><div class="h"><span>ZAŁ. 1 • MINUTY DZIENNIE</span><span>kółko = dziś</span></div><div class="mm">${dWykres(t)}</div></div>
        <div class="dol"><span>minimum = wykonanie</span><span>do dziś: ${t.wyk} z ${t.plan}</span></div></div>`;
    document.getElementById('dysc-druk').innerHTML = h;
    dPlanRender();
}
// cel tygodnia: pisze się od razu w ramce, zapisuje się sam
function dCelRender() {
    const el = document.getElementById('dysc-cel'), k = mKluczTyg(), pole = document.getElementById('d-cel-t');
    if (pole && pole.dataset.k === k) { if (document.activeElement !== pole) { pole.value = dStan().cele[k] || ''; } mRosnij(pole); return; }
    el.innerHTML = `<label class="d-cel"><span>Cel tygodnia</span><textarea id="d-cel-t" data-k="${k}" rows="1" maxlength="300" placeholder="Wpisz, co chcesz osiągnąć w tym tygodniu..." oninput="dCelZapisz(this)">${mEsc(dStan().cele[k] || '')}</textarea></label>`;
    mRosnij(document.getElementById('d-cel-t'));
}
function dCelZapisz(el) { const v = el.value.trim(), c = dStan().cele; if (v) c[el.dataset.k] = v; else delete c[el.dataset.k]; mRosnij(el); scheduleSave(); }
// plan nawyków: lista zawsze widoczna pod sprawozdaniem, wniosek wypełnia się na miejscu
const dDniTxt = n => n.dni.length === 7 ? 'codziennie' : n.dni.map(i => DNI_KR[i].toLowerCase()).join(', ');
// jeden wspólny minutnik nad listą; bez kratek, bo nawyk zalicza się sam, gdy minie czas
let dWyb = null, dRozw = null; // nawyk w minutniku, nawyk z rozwiniętymi przyciskami
function dWybrany() {
    const s = dStan(), jest = id => s.nawyki.find(n => n.id === id && !dWpis(todayYmd(), id));
    return (s.timer && s.nawyki.find(n => n.id === s.timer.id)) || jest(dWyb) || dDzisiejsze().find(n => jest(n.id)) || null;
}
function dDotknij(id) { const w = dWpis(todayYmd(), id); dRozw = dRozw === id ? null : id; if (!w && !dStan().timer) dWyb = id; dPlanRender(); }
function dPasek() {
    const s = dStan(), n = dWybrany(), t = !!(s.timer && n && s.timer.id === n.id), dz = dDzisiejsze();
    if (!n) return dz.length ? `<div class="pn-pas"><div class="pn-op"><b>Komplet na dziś</b><small>wszystkie nawyki wykonane</small></div></div>` : '';
    const cel = t ? dCel(s.timer, n) : dNorma(n), zost = t ? Math.max(0, cel * 60 - (Date.now() - s.timer.start) / 1000) : cel * 60;
    return `<div class="pn-pas" ${t ? 'id="d-licz"' : ''}>${dCyfry(zost)}<div class="pn-op"><b>${mEsc(n.robie)}</b><small>${t ? `trwa, z ${cel} min` : `gotowy, ${cel} min`}</small></div><button class="pn-gz${t ? ' stop' : ''}" onclick="${t ? 'dStop()' : `dStart('${n.id}')`}">${t ? '<i class="kw"></i>STOP' : '<i class="tr"></i>START'}</button></div>`;
}
function dCyfry(sek) {
    sek = Math.ceil(sek); const m = String(Math.min(999, Math.floor(sek / 60))).padStart(2, '0'), x = String(sek % 60).padStart(2, '0');
    return `<div class="pn-cy">${[...m].map(c => `<i>${c}</i>`).join('')}<u>:</u>${[...x].map(c => `<i class="s">${c}</i>`).join('')}</div>`;
}
function dWiersz(n, nowy) {
    const s = dStan(), w = dWpis(todayYmd(), n.id), t = s.timer && s.timer.id === n.id, wyb = dWybrany(), dzis = n.dni.includes(mDzienTyg(new Date())), norma = dNorma(n);
    return `<div class="pn-r${w ? ' ok' : ''}${wyb && wyb.id === n.id ? ' akt' : ''}${nowy ? ' nowy' : ''}${dzis || w ? '' : ' inny'}"><button class="pn-w" onclick="dDotknij('${n.id}')" aria-expanded="${dRozw === n.id}"><span>${mEsc(n.godz || '—')}</span><b>${mEsc(n.robie)}</b><small>${w ? 'wykonane ' + w.godz : t ? 'trwa' : dzis ? norma + ' min' : dDniTxt(n)}</small></button>
        ${dRozw === n.id ? `<div class="pn-roz"><p>${mEsc(n.gdy)} • ${dDniTxt(n)} • ${norma} min${dZly() ? '' : `, minimum ${n.min}`}${n.przyp && n.godz ? ' • budzik' : ''}${w ? ` • dziś ${w.min} min` : ''}</p><div>${w ? `<button onclick="dCofnij('${n.id}')">Cofnij wykonanie</button>` : t ? '' : `<button onclick="dWykonano('${n.id}')">Zaliczam bez minutnika</button>`}<button onclick="dEdytuj('${n.id}')">Zmień</button><button onclick="dUsun('${n.id}')">Usuń</button></div></div>` : ''}</div>`;
}
function dPlanRender(nowyId) {
    const el = document.getElementById('dysc-plan'); if (!el) return; const s = dStan(), dz = dDzisiejsze(), zr = dz.filter(n => dWpis(todayYmd(), n.id)).length;
    const lista = [...dz, ...s.nawyki.filter(n => !dz.includes(n))];
    const stary = document.getElementById('d-form'), fokus = stary && stary.contains(document.activeElement) ? document.activeElement : null;
    el.innerHTML = `<div class="d-plan pn"><div class="tyt">Plan nawyków <span>${dz.length ? `${zr} z ${dz.length} na dziś` : 'dziś wolne'}</span></div>${typeof prlSkupienie === 'function' ? prlSkupienie() : ''}
        ${dPasek()}<div class="pn-ls">${lista.map(n => dForm === n.id ? dFormHtml(n) : dWiersz(n, n.id === nowyId)).join('')}</div>
        ${lista.length ? '' : '<div class="d-pusto">Plan jest pusty. Dodaj pierwszy nawyk.</div>'}
        ${dForm === '' ? dFormHtml(null) : `<button class="d-btn" onclick="dEdytuj('')">+ Nowy nawyk</button>`}</div>`;
    // otwarty formularz wraca na miejsce razem z wpisanym tekstem
    const nowy = document.getElementById('d-form');
    if (stary && nowy && stary.dataset.id === nowy.dataset.id) { nowy.replaceWith(stary); if (fokus) fokus.focus({ preventScroll: true }); }
}
function dEdytuj(id) { dForm = id; dPlanRender(); const f = document.getElementById('d-form'); if (f) { f.scrollIntoView({ behavior: 'smooth', block: 'center' }); if (!id) document.getElementById('mn-gdy').focus({ preventScroll: true }); } }
function dFormHtml(x) {
    const n = x || { gdy: '', robie: '', dni: [0, 1, 2, 3, 4], czas: 30, min: 10, godz: '', przyp: true };
    return `<form id="d-form" data-id="${x ? x.id : ''}" class="d-form" oninput="document.getElementById('mn-blad').textContent=''" onsubmit="event.preventDefault(); dZapiszNawyk('${x ? x.id : ''}')"><div class="tyt">Wniosek o nawyk <small>wypełnić czytelnie</small></div>
        <label class="m-lab" for="mn-gdy">Gdy (sytuacja)</label><input id="mn-gdy" class="m-in" autocomplete="off" maxlength="60" value="${mEsc(n.gdy)}" placeholder="np. po obiedzie">
        <label class="m-lab" for="mn-rob">To robię (czynność)</label><input id="mn-rob" class="m-in" autocomplete="off" maxlength="60" value="${mEsc(n.robie)}" placeholder="np. czytam książkę">
        <div class="m-lab">W dni</div><div class="m-dni">${DNI_KR.map((d, i) => `<label><input type="checkbox" value="${i}" ${n.dni.includes(i) ? 'checked' : ''}><span>${d}</span></label>`).join('')}</div>
        <div class="m-2"><div><label class="m-lab" for="mn-czas">Czas zwykły (min)</label><input id="mn-czas" type="number" inputmode="numeric" min="1" class="m-in" value="${n.czas}"></div><div><label class="m-lab" for="mn-min">Minimum (min)</label><input id="mn-min" type="number" inputmode="numeric" min="1" class="m-in" value="${n.min}"></div></div>
        <div class="m-2"><div><label class="m-lab" for="mn-godz">Godzina</label><input id="mn-godz" type="time" class="m-in" value="${mEsc(n.godz || '')}"></div><div><div class="m-lab">Przypomnienie</div><label class="m-chk"><input id="mn-przyp" type="checkbox" ${n.przyp ? 'checked' : ''}> włączone</label></div></div>
        <p id="mn-blad" class="d-blad" role="alert"></p>
        <div class="m-pr"><span><button type="button" class="d-btn j" onclick="dForm=null; dPlanRender()">Anuluj</button>${x ? ` <button type="button" class="d-btn j" onclick="dUsun('${x.id}')">Usuń</button>` : ''}</span><button type="submit" class="d-btn r">Zatwierdź</button></div></form>`;
}
function dZapiszNawyk(id) {
    const v = k => document.getElementById(k).value.trim();
    const dni = [...document.querySelectorAll('#d-form .m-dni input:checked')].map(x => +x.value);
    const blad = !v('mn-rob') ? 'Wpisz, co chcesz robić.' : !dni.length ? 'Zaznacz co najmniej jeden dzień.' : '';
    if (blad) { document.getElementById('mn-blad').textContent = blad; return; }
    const czas = Math.max(1, +v('mn-czas') || 1), min = Math.max(1, Math.min(czas, +v('mn-min') || 1));
    const s = dStan(), dane = { gdy: v('mn-gdy') || 'W wolnej chwili', robie: v('mn-rob'), dni, czas, min, godz: v('mn-godz'), przyp: document.getElementById('mn-przyp').checked };
    const st = s.nawyki.find(x => x.id === id), nowy = st ? st.id : mId();
    if (st) Object.assign(st, dane); else s.nawyki.push({ id: nowy, ...dane, od: todayYmd() });
    dForm = null; dRozw = null; if (dane.dni.includes(mDzienTyg(new Date()))) dWyb = nowy; saveState(); try { playSound('stamp'); } catch (e) {}
    dRender(); dPlanRender(nowy);
    const kar = document.querySelector('#dysc-plan .nowy'); if (kar) kar.scrollIntoView({ behavior: 'smooth', block: 'center' });
    showToast(st ? 'Zmiany w nawyku zapisane.' : dni.includes(mDzienTyg(new Date())) ? 'Nawyk przyjęty do planu, także na dziś.' : `Nawyk przyjęty do planu: ${dDniTxt({ dni })}.`);
}
function dUsun(id) {
    showConfirm('Usunąć ten nawyk z planu?', () => { const s = dStan(); s.nawyki = s.nawyki.filter(x => x.id !== id); if (s.timer && s.timer.id === id) s.timer = null; dForm = null; saveState(); dRender(); dPlanRender(); });
}
// minutnik: odświeżanie bębenków co sekundę
setInterval(() => {
    const s = state && state.dysc; if (!s || !s.timer) return;
    if (dKoniecCzasu()) return;
    const box = document.getElementById('d-licz'); if (!box) return;
    const n = s.nawyki.find(x => x.id === s.timer.id); if (!n) return;
    box.querySelector('.pn-cy').outerHTML = dCyfry(Math.max(0, dCel(s.timer, n) * 60 - (Date.now() - s.timer.start) / 1000));
}, 1000);
// przypomnienia o godzinach nawyków, gdy aplikacja jest otwarta
let dOstatniBudzik = '';
setInterval(() => {
    if (!state || !state.dysc || typeof Notification === 'undefined' || Notification.permission !== 'granted') return;
    const t = new Date(), hhmm = String(t.getHours()).padStart(2, '0') + ':' + String(t.getMinutes()).padStart(2, '0'), d = todayYmd();
    dDzisiejsze().forEach(n => {
        const k = d + n.id + hhmm;
        if (!n.przyp || n.godz !== hhmm || dWpis(d, n.id) || dOstatniBudzik.includes(k)) return;
        dOstatniBudzik += k;
        navigator.serviceWorker && navigator.serviceWorker.ready.then(r => r.showNotification('DYSCYPLINA • ' + n.robie, { body: `${n.gdy} – ${dNorma(n)} minut${dZly() ? ' (zły dzień: samo minimum)' : ''}.`, icon: 'icon-512.png', tag: 'dysc-' + n.id })).catch(() => {});
    });
}, 30000);

// ---------- KUCHNIA ----------
const K_KOLORY = ['#7a4a2a', '#e8dcb8', '#a9a45a', '#b45a2a', '#8c6a3a', '#c9a86a', '#6b5a44'];
function kStan() {
    if (!state.kuch) state.kuch = { przepisy: [], plan: {}, sloiki: [], zakupy: [], niedziela: {} };
    const k = state.kuch; k.przepisy = k.przepisy || []; k.plan = k.plan || {}; k.sloiki = k.sloiki || []; k.zakupy = k.zakupy || []; k.niedziela = k.niedziela || {}; k.pominiete = k.pominiete || {};
    return k;
}
const K_SLOWA = [[/gulasz|bigos|wołow|goląb|gołąb|kotlet|mięs|sos/i, '#7a4a2a'], [/pierog|kopytk|knedl|naleśn|kluski|makaron|ryż|kasza|placki/i, '#e8dcb8'], [/ogórk|szczaw|groch|fasolk|zielon|szpinak/i, '#a9a45a'], [/pomidor|barszcz|chili|papryk|leczo/i, '#b45a2a'], [/żurek|grzyb|krupnik|rosół|kurczak/i, '#c9a86a']];
function kKolor(nazwa) { for (const [r, k] of K_SLOWA) if (r.test(nazwa)) return k; let h = 0; for (const c of String(nazwa).toLowerCase()) h = (h * 31 + c.charCodeAt(0)) >>> 0; return K_KOLORY[h % K_KOLORY.length]; }
// tablica pokazuje bieżący albo przyszły tydzień, zawsze od poniedziałku do niedzieli
let kNast = false;
function kKlucz(nast) { const d = mPoczatekTyg(); if (nast) d.setDate(d.getDate() + 7); return ymd(d); }
function kPlan(nast) { const k = kStan(), t = kKlucz(nast); k.plan[t] = k.plan[t] || {}; return k.plan[t]; }
function kPrzepis(nazwa) { return kStan().przepisy.find(p => p.nazwa.toLowerCase() === String(nazwa || '').toLowerCase()); }
// składniki z przepisów: od dziś do końca przyszłego tygodnia, bez pozycji usuniętych ręcznie
function kListaAuto() {
    const k = kStan(), dz = mDzienTyg(new Date()), sk = [];
    [false, true].forEach(nast => {
        const plan = kPlan(nast), pom = k.pominiete[kKlucz(nast)] || [];
        Object.keys(plan).forEach(i => {
            if (!nast && +i < dz) return;
            const p = kPrzepis(plan[i]); if (!p) return;
            p.skladniki.forEach(x => { const l = x.toLowerCase(); if (!pom.includes(l) && !sk.some(y => y.toLowerCase() === l)) sk.push(x); });
        });
    });
    return sk;
}
function kZakupy() {
    const k = kStan(), auto = kListaAuto();
    auto.forEach(s => { if (!k.zakupy.some(z => z.t.toLowerCase() === s.toLowerCase())) k.zakupy.push({ t: s, auto: true, kup: false }); });
    k.zakupy = k.zakupy.filter(z => !z.auto || auto.some(s => s.toLowerCase() === z.t.toLowerCase()));
    return k.zakupy;
}
let kUsuwanie = false, kNowy = false;
function kRender() {
    const box = document.getElementById('kuch-box'); if (!box) return;
    if (!box.firstElementChild) box.innerHTML = '<datalist id="k-dania"></datalist><div id="k-tablica"></div><div id="k-polka"></div><div id="k-lista"></div><div id="k-reszta"></div>';
    kDaniaRender(); kTablicaRender(); kPolkaRender(); kListaRender(); kResztaRender();
}
function kDaniaRender() {
    const k = kStan(), d = [...new Set([...k.przepisy.map(p => p.nazwa), ...Object.values(k.plan).flatMap(p => Object.values(p))])];
    document.getElementById('k-dania').innerHTML = d.slice(0, 60).map(n => `<option value="${mEsc(n)}">`).join('');
}
// ---- jadłospis: pisze się prosto po tablicy
function kTablicaRender() {
    const el = document.getElementById('k-tablica'), plan = kPlan(kNast), dz = kNast ? -1 : mDzienTyg(new Date());
    el.innerHTML = `<div class="k-tab"><div class="t">JADŁOSPIS</div>
        <div class="tyg"><button class="${kNast ? '' : 'akt'}" onclick="kNast=false; kTablicaRender()">ten tydzień</button><button class="${kNast ? 'akt' : ''}" onclick="kNast=true; kTablicaRender()">przyszły tydzień</button></div>
        ${DNI_KR.map((d, i) => `<label class="w${i < dz ? ' zj' : i === dz ? ' dz' : ' nx'}"><b>${d}</b><input data-i="${i}" list="k-dania" autocomplete="off" autocapitalize="sentences" enterkeyhint="next" maxlength="60" value="${mEsc(plan[i] || '')}" placeholder="wpisz obiad" aria-label="Obiad, ${d}" oninput="kDanie(this)" onchange="kDanieKoniec()" onkeydown="kDanieEnter(event, this)"></label>`).join('')}</div>`;
}
function kDanie(el) { const plan = kPlan(kNast), v = el.value.trim(); if (v) plan[el.dataset.i] = v; else delete plan[el.dataset.i]; scheduleSave(); }
function kDanieKoniec() { saveState(); kDaniaRender(); kListaRender(); kResztaRender(); }
function kDanieEnter(e, el) { if (e.key !== 'Enter') return; e.preventDefault(); const n = document.querySelector(`#k-tablica input[data-i="${+el.dataset.i + 1}"]`); if (n) n.focus(); else el.blur(); }
// ---- słoiki
function kPolkaRender() {
    const k = kStan(), zj = k.sloiki.filter(s => s.zj).length; if (!k.sloiki.length) kUsuwanie = false;
    document.getElementById('k-polka').innerHTML = `<div class="k-ob${kUsuwanie ? ' usuwanie' : ''}"><div class="k-rz">${k.sloiki.map(s => `<button class="k-dj${s.zj ? ' zj' : ''}" style="--z:${s.kolor}" onclick="kSloik('${s.id}')" aria-label="${mEsc(s.danie)}${s.zj ? ', zjedzone' : ''}${kUsuwanie ? ' – usuń' : ''}"><i class="s">${s.zj ? '' : '<em style="left:7px;top:16px"></em><em style="left:20px;top:26px"></em><em style="left:10px;top:32px"></em>'}</i><i class="z"></i><span class="et">${mEsc(s.danie.split(' ')[0].toLowerCase())}</span>${kUsuwanie ? '<span class="x">×</span>' : ''}</button>`).join('')}<button class="k-dj nowy" onclick="kDodajSloik()" aria-label="Dodaj ugotowany słoik">+</button></div>
        ${kNowy ? `<form class="k-nowy" onsubmit="event.preventDefault(); kNowySloik(this.d.value)"><input name="d" id="k-nowy-t" class="m-in" list="k-dania" autocomplete="off" maxlength="60" placeholder="co jest w słoiku?" aria-label="Danie w nowym słoiku" value="${mEsc(kPlan(false)[mDzienTyg(new Date())] || '')}"><button class="d-btn r" type="submit">Dodaj</button><button class="d-btn j" type="button" onclick="kNowy=false; kPolkaRender()">Zamknij</button></form>` : ''}
        <div class="k-cnt"><span><b>${k.sloiki.length}</b>UGOTOWANO</span><span><b>${zj}</b>ZJEDZONO</span><span><b>${k.sloiki.length - zj}</b>ZOSTAŁO</span></div></div>
        <div class="k-leg"><span>${kUsuwanie ? 'stuknij słoik = usuń go' : 'stuknij słoik = zjedzone'}</span><span class="k-akc">${zj ? `<button onclick="kUsunZjedzone()">usuń zjedzone (${zj})</button>` : ''}${k.sloiki.length ? `<button onclick="kUsuwanie=!kUsuwanie; kPolkaRender()">${kUsuwanie ? 'gotowe' : 'usuń wybrane'}</button>` : ''}</span></div>`;
}
function kSloik(id) {
    const k = kStan(), s = k.sloiki.find(x => x.id === id); if (!s) return;
    if (kUsuwanie) k.sloiki = k.sloiki.filter(x => x !== s); else { s.zj = !s.zj; s.kiedy = s.zj ? todayYmd() : null; }
    saveState(); kPolkaRender();
}
function kUsunZjedzone() { const k = kStan(); k.sloiki = k.sloiki.filter(s => !s.zj); saveState(); kPolkaRender(); }
function kDodajSloik() { kNowy = true; kUsuwanie = false; kPolkaRender(); const t = document.getElementById('k-nowy-t'); t.focus(); t.select(); }
function kNowySloik(n) { n = String(n || '').trim(); if (!n) return; kStan().sloiki.push({ id: mId(), danie: n, kolor: kKolor(n), zj: false, data: todayYmd() }); saveState(); kPolkaRender(); }
// ---- lista zakupów: wpisujesz i odhaczasz, jak w Czynie społecznym
function kListaRender() {
    const el = document.getElementById('k-lista'), zak = kZakupy(), kup = zak.filter(z => z.kup).length;
    const pole = document.getElementById('k-zak-t'), tekst = pole ? pole.value : '', fokus = pole && document.activeElement === pole;
    const poz = zak.map((z, i) => [z, i]).sort((a, b) => a[0].kup - b[0].kup);
    el.innerHTML = `<div class="k-zak"><div class="tyt">Lista zakupów <small>${zak.length ? `${kup} z ${zak.length} kupione` : ''}</small></div>
        <form onsubmit="event.preventDefault(); kDopisz()"><input id="k-zak-t" class="m-in" autocomplete="off" enterkeyhint="send" maxlength="80" placeholder="Co trzeba kupić?" aria-label="Co trzeba kupić"><button class="d-btn" type="submit">Dopisz</button></form>
        <ul>${poz.map(([z, i]) => `<li class="${z.kup ? 'kup' : ''}"><label><input type="checkbox" ${z.kup ? 'checked' : ''} onchange="kKupione(${i}, this.checked)"><span>${mEsc(z.t)}${z.auto ? ' <small>z przepisu</small>' : ''}</span></label><button onclick="kZakUsun([${i}])" aria-label="Usuń ${mEsc(z.t)}">×</button></li>`).join('')}</ul>
        ${zak.length ? '' : '<p class="pusto">Pusto. Wpisz coś powyżej albo dodaj przepis do obiadu na tablicy, a składniki dopiszą się same.</p>'}
        ${kup ? `<button class="d-btn j" onclick="kZakUsun()">Usuń kupione</button>` : ''}</div>`;
    const n = document.getElementById('k-zak-t'); n.value = tekst; if (fokus) n.focus({ preventScroll: true });
}
function kDopisz() {
    const p = document.getElementById('k-zak-t'), v = p.value.trim(); if (!v) return;
    kStan().zakupy.push({ t: v, kup: false }); p.value = ''; saveState(); kListaRender();
    document.getElementById('k-zak-t').focus({ preventScroll: true });
}
function kKupione(i, tak) { const z = kStan().zakupy[i]; if (!z) return; z.kup = tak; saveState(); kListaRender(); }
// bez argumentu usuwa kupione; pozycje z przepisów zapamiętujemy, żeby nie wróciły same
function kZakUsun(ktore) {
    const k = kStan(), idx = ktore || k.zakupy.map((z, i) => z.kup ? i : -1).filter(i => i >= 0);
    idx.forEach(i => { const z = k.zakupy[i]; if (z && z.auto) [false, true].forEach(n => { const t = kKlucz(n); (k.pominiete[t] = k.pominiete[t] || []).push(z.t.toLowerCase()); }); });
    Object.keys(k.pominiete).forEach(t => { if (t < kKlucz(false)) delete k.pominiete[t]; });
    k.zakupy = k.zakupy.filter((z, i) => !idx.includes(i)); saveState(); kListaRender();
}
// ---- zeszyt z przepisami: okładka w kuchni, w środku kartki do czytania i pisania
const K_KAT = ['Zupy', 'Obiady', 'Ciasta', 'Inne'];
function kKat(p) {
    if (K_KAT.includes(p.kat)) return p.kat; const n = p.nazwa || '';
    if (/zup|barszcz|rosół|rosol|żurek|krupnik|kapuśniak|ogórkow|pomidorow|chłodnik|flaki|krem z/i.test(n)) return 'Zupy';
    if (/ciast|sernik|tort|placek|piernik|szarlotk|bab[ak]|makowiec|drożdż|muffin|rogal|faworki|pączk|deser|keks|brownie|biszkopt/i.test(n)) return 'Ciasta';
    if (/sałat|surówk|sos\b|dżem|kompot|konfitur|pasta|napój|syrop|kiszon|chleb|bułk/i.test(n)) return 'Inne';
    return 'Obiady';
}
// sposób: zapisany osobno albo wyjęty z dawnego, wklejonego w całości przepisu (oryginał zostaje w aktach)
const K_KROTKIE = l => l.length <= 28 && !/[.!:]$/.test(l); // „kasza gryczana”: dawny zapis bez ilości to też składnik
const kSkl = p => Array.isArray(p.sposob) ? p.skladniki : [...(p.skladniki || []), ...kReszta(p).filter(K_KROTKIE)];
const kSposob = p => Array.isArray(p.sposob) ? p.sposob : kReszta(p).filter(l => !K_KROTKIE(l));
function kReszta(p) {
    const sk = (p.skladniki || []).map(x => x.toLowerCase());
    return String(p.opis || '').split(/\r?\n/).map(l => l.trim()).filter(l => l && !/^(sk[łl]adniki|przygotowanie|spos[óo]b(\s+\S+)?|wykonanie|instrukcj\S*)\s*:?$/i.test(l)).map(l => l.replace(/^[\s\-•*·–\d.)]+(?=\D)/, '').trim()).filter(l => l && !sk.includes(l.replace(/[.;,]$/, '').toLowerCase()));
}
const kSkladnik = x => { const m = x.match(/^(.*?)[\s,:–-]+((?:ok\.? ?)?[\d½¼¾][\d.,/½¼¾ -]*\s*[a-ząćęłńóśźż.]*(?:\s[a-ząćęłńóśźż]+)?)$/i); return m ? `${mEsc(m[1])} <b>${mEsc(m[2])}</b>` : mEsc(x); };
let kZ = null; // { kat, id, tryb: 'czytaj' | 'pisz', dzien: bool }
const kWKat = kat => kStan().przepisy.filter(p => kKat(p) === kat).sort((a, b) => a.nazwa.localeCompare(b.nazwa, 'pl'));
function kResztaRender() {
    const el = document.getElementById('k-reszta'), n = kStan().przepisy.length;
    el.innerHTML = `<button class="zs-okl" onclick="kPrzepisOkno()" aria-label="Zeszyt z przepisami, ${n} ${n === 1 ? 'przepis' : 'przepisów'}"><img src="grafika/zeszyt.webp" alt="" width="1146" height="552"></button><p class="zs-ile">${n ? `${n} ${n === 1 ? 'przepis' : n % 10 > 1 && n % 10 < 5 && (n % 100 < 12 || n % 100 > 14) ? 'przepisy' : 'przepisów'} w zeszycie` : 'Zeszyt jest pusty. Otwórz go i zapisz pierwszy przepis.'}</p>`;
}
function kPrzepisOkno(id, tryb = 'czytaj') {
    const k = kStan(), p = k.przepisy.find(x => x.id === id), kat = p ? kKat(p) : kZ && kWKat(kZ.kat).length ? kZ.kat : (K_KAT.find(x => x === 'Obiady' && kWKat(x).length) || K_KAT.find(x => kWKat(x).length) || 'Obiady');
    kZ = { kat, id: p ? p.id : (kWKat(kat)[0] || {}).id || null, tryb: k.przepisy.length ? tryb : 'pisz' };
    mOkno('m-przepis', '<div id="zs"></div>'); document.querySelector('#m-przepis .m-okno').classList.add('zs-okno', 'no-night'); kZeszyt();
}
function kZeszyt(kier) {
    const el = document.getElementById('zs'); if (!el || !kZ) return; const l = kWKat(kZ.kat), i = l.findIndex(p => p.id === kZ.id), p = l[i];
    const zak = `<div class="zs-zak">${K_KAT.map(t => `<button class="${t === kZ.kat ? 'on' : ''}" onclick="kZakladka('${t}')">${t}</button>`).join('')}</div>`;
    if (kZ.tryb === 'pisz') return kZeszytPisz(el, zak);
    el.innerHTML = `<div class="zs-ze">${zak}<div class="zs-ka${kier ? ' z-' + kier : ''}">${p ? `<h4>${mEsc(p.nazwa)}</h4><ul>${kSkl(p).map(x => `<li>${kSkladnik(x)}</li>`).join('')}</ul><ol>${kSposob(p).map(x => `<li>${mEsc(x)}</li>`).join('')}</ol>${kLinkHtml(p.link)}` : `<h4>${kZ.kat}</h4><p class="pus">Tu jeszcze nic nie ma.</p>`}
            ${l.length > 1 ? `<div class="zs-st"><button onclick="kKartka(-1)" ${i <= 0 ? 'disabled' : ''} aria-label="Poprzedni przepis">‹</button><span>${i + 1} z ${l.length}</span><button onclick="kKartka(1)" ${i >= l.length - 1 ? 'disabled' : ''} aria-label="Następny przepis">›</button></div>` : ''}</div></div>
        ${kZ.dzien && p ? `<div class="zs-dni"><span>Na który dzień?</span>${[false, true].map(n => `<div>${DNI_KR.map((d, j) => !n && j < mDzienTyg(new Date()) ? '' : `<button class="${kPlan(n)[j] ? 'zaj' : ''}" onclick="kNaObiad(${n},${j})">${d}</button>`).join('')}<small>${n ? 'przyszły' : 'ten tydzień'}</small></div>`).join('')}</div>` : ''}
        ${p ? `<div class="zs-pr"><button class="c" onclick="kDoZakupow()">Do zakupów</button><button class="c" onclick="kZ.dzien=!kZ.dzien; kZeszyt()">Na obiad</button><button onclick="kZ.tryb='pisz'; kZeszyt()">Zmień</button></div>` : ''}
        <div class="zs-pr"><button onclick="mZamknij('m-przepis')">Zamknij</button><button class="r" onclick="kZ.id=null; kZ.tryb='pisz'; kZeszyt()">+ Nowy przepis</button></div>`;
    kGest(el.querySelector('.zs-ka'));
}
function kGest(el) { // kartki przewraca się palcem w bok
    let x = 0, y = 0; el.addEventListener('touchstart', e => { x = e.changedTouches[0].clientX; y = e.changedTouches[0].clientY; }, { passive: true });
    el.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - x, dy = e.changedTouches[0].clientY - y; if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) kKartka(dx < 0 ? 1 : -1); }, { passive: true });
}
function kKartka(d) { const l = kWKat(kZ.kat), i = l.findIndex(p => p.id === kZ.id) + d; if (!l[i]) return; kZ.id = l[i].id; kZ.dzien = false; kZeszyt(d > 0 ? 'p' : 'l'); }
function kZakladka(t) {
    if (kZ.tryb === 'pisz') { kZ.kat = t; document.querySelectorAll('#zs .zs-zak button').forEach(b => b.classList.toggle('on', b.textContent === t)); return; }
    kZ = { kat: t, id: (kWKat(t)[0] || {}).id || null, tryb: 'czytaj' }; kZeszyt('p');
}
function kDoZakupow() {
    const k = kStan(), p = k.przepisy.find(x => x.id === kZ.id), nowe = kSkl(p).filter(x => !k.zakupy.some(z => !z.kup && z.t.toLowerCase() === x.toLowerCase()));
    nowe.forEach(t => k.zakupy.push({ t, kup: false })); saveState(); kListaRender(); showToast(nowe.length ? `Dopisano do zakupów: ${nowe.length}.` : 'Wszystko już jest na liście zakupów.');
}
function kNaObiad(nast, i) { const p = kStan().przepisy.find(x => x.id === kZ.id); kPlan(nast)[i] = p.nazwa; kZ.dzien = false; saveState(); kRender(); kZeszyt(); showToast(`${DNI_KR[i]}: ${p.nazwa}.`); }
function kZeszytPisz(el, zak) {
    const p = kStan().przepisy.find(x => x.id === kZ.id) || { nazwa: '', skladniki: [], link: '' }, pole = (id, w, ph) => `<textarea id="${id}" rows="4" placeholder="${ph}" oninput="mRosnij(this)">${mEsc(w)}</textarea>`;
    el.innerHTML = `<div class="zs-ze">${zak}<div class="zs-ka pis"><input id="mp-n" maxlength="60" autocomplete="off" autocapitalize="sentences" value="${mEsc(p.nazwa)}" placeholder="Nazwa potrawy" aria-label="Nazwa potrawy">
            <div class="zs-cz"><u>składniki</u>${pole('mp-s', kSkl(p).join('\n'), 'mąka 50 dag&#10;twaróg 50 dag&#10;każdy w nowej linii')}</div>
            <div class="zs-cz c2"><u>sposób</u>${pole('mp-t', kSposob(p).join('\n'), 'Zagnieść ciasto…&#10;każdy krok w nowej linii')}</div>
            <input id="mp-l" class="li" inputmode="url" autocomplete="off" value="${mEsc(p.link || '')}" placeholder="link do przepisu (nie musi być)" aria-label="Link do przepisu"></div></div>
        <div class="zs-wk" id="mp-wk" hidden><textarea id="mp-w" class="m-in m-ta" placeholder="Wklej tutaj cały przepis. Składniki i sposób rozdzielą się same."></textarea><button class="d-btn r" onclick="kRozdziel()">Rozdziel</button></div>
        <div class="zs-pr">${kZ.id ? `<button onclick="kUsunPrzepis('${kZ.id}')">Usuń</button>` : ''}<button onclick="${kStan().przepisy.length ? "kZ.tryb='czytaj'; kZ.id=kZ.id||(kWKat(kZ.kat)[0]||{}).id; kZeszyt()" : "mZamknij('m-przepis')"}">Anuluj</button><button onclick="const w=document.getElementById('mp-wk'); w.hidden=!w.hidden; if(!w.hidden) document.getElementById('mp-w').focus()">Wklej tekst</button><button class="r" onclick="kZapiszPrzepis()">Zapisz</button></div>`;
    ['mp-s', 'mp-t'].forEach(i => mRosnij(document.getElementById(i)));
}
// wklejony tekst: nazwa z pierwszej linii (gdy pole puste), składniki i kroki rozpoznane osobno
function kRozdziel() {
    const t = document.getElementById('mp-w').value.trim(); if (!t) return; const n = document.getElementById('mp-n');
    let linie = t.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
    if (!n.value.trim() && linie.length > 1 && linie[0].length <= 60 && !/\d/.test(linie[0]) && !/^sk[łl]adniki/i.test(linie[0])) n.value = linie.shift();
    const txt = linie.join('\n'), sk = kSkladniki(txt), sp = kSposob({ opis: txt, skladniki: sk }), dop = (id, x) => { const e = document.getElementById(id); e.value = [e.value.trim(), ...x].filter(Boolean).join('\n'); mRosnij(e); };
    dop('mp-s', sk); dop('mp-t', sp); document.getElementById('mp-w').value = ''; document.getElementById('mp-wk').hidden = true;
}
// z wklejonego tekstu bierzemy linie wyglądające na składniki (krótkie, z ilością albo w sekcji „składniki”)
function kSkladniki(tekst) {
    const linie = String(tekst).split(/\r?\n/).map(l => l.replace(/^[\s\-•*·–\d.)]+(?=\D)/, '').trim()).filter(Boolean);
    let wSekcji = false; const wynik = [];
    for (const l of linie) {
        if (/^sk[łl]adniki/i.test(l)) { wSekcji = true; continue; }
        if (/^(przygotowanie|spos[óo]b|wykonanie|instrukcj)/i.test(l)) { wSekcji = false; continue; }
        const ilosc = /\d|szt|kg|dag|g\b|ml|l\b|łyż|szklan|garś|szczypt|ząb|opak|puszk/i.test(l);
        if (l.length <= 60 && (wSekcji || ilosc)) wynik.push(l.replace(/[.;,]$/, ''));
    }
    return wynik.length ? wynik : linie.filter(l => l.length <= 60);
}
function kLinkHtml(link, kl = '') { const u = typeof safeUrl === 'function' ? safeUrl(link || '') : (/^https?:\/\//i.test(link || '') ? link : ''); return u ? `<a class="m-link ${kl}" href="${mEsc(u)}" target="_blank" rel="noopener">otwórz stronę przepisu: ${mEsc(u.replace(/^https?:\/\/(www\.)?/i, '').slice(0, 40))}</a>` : ''; }
// przepis udostępniony z przeglądarki (tytuł strony, zaznaczony tekst, link)
function kPrzepisZUdostepnienia(tytul, tekst, url) {
    const linki = String(tekst).match(/https?:\/\/[^\s]+/g) || [];
    const link = url || linki[0] || '';
    const czysty = String(tekst).replace(/https?:\/\/[^\s]+/g, '').trim();
    let nazwa = String(tytul).replace(/\s*[|\-–—]\s*[^|\-–—]*$/, '').trim();
    if (!nazwa && link) { try { nazwa = new URL(link).hostname.replace(/^www\./, ''); } catch (e) {} }
    const k = kStan(), p = { id: mId(), nazwa: (nazwa || 'Nowy przepis').slice(0, 60), link, opis: czysty, skladniki: czysty ? kSkladniki(czysty) : [] };
    k.przepisy.push(p); saveState();
    if (typeof wbUstaw === 'function') wbUstaw('kuchnia'); else kRender();
    kRender(); kPrzepisOkno(p.id, p.skladniki.length ? 'czytaj' : 'pisz');
}
function kZapiszPrzepis() {
    const w = i => document.getElementById(i).value.trim(), lin = i => w(i).split(/\r?\n/).map(x => x.trim()).filter(Boolean), n = w('mp-n');
    if (!n) return document.getElementById('mp-n').focus();
    const k = kStan(), dane = { nazwa: n, link: w('mp-l'), skladniki: lin('mp-s'), sposob: lin('mp-t'), kat: kZ.kat }, st = k.przepisy.find(x => x.id === kZ.id);
    if (st) Object.assign(st, dane); else { kZ.id = mId(); k.przepisy.push({ id: kZ.id, opis: '', ...dane }); }
    kZ.tryb = 'czytaj'; saveState(); try { playSound('stamp'); } catch (e) {} kRender(); kZeszyt();
}
function kUsunPrzepis(id) { closeModalThen('m-przepis', () => showConfirm('Usunąć przepis z zeszytu?', () => { const k = kStan(); k.przepisy = k.przepisy.filter(x => x.id !== id); kZ = null; saveState(); kRender(); })); }
function modulyRender() { try { dRender(); } catch (e) { console.error(e); } try { kRender(); } catch (e) { console.error(e); } }
(function modulyStart() {
    const czekaj = () => { if (typeof stateLoaded !== 'undefined' && stateLoaded && document.getElementById('dysc-box')) modulyRender(); else setTimeout(czekaj, 300); };
    czekaj();
    // po północy odśwież (zły dzień wyłącza się sam, bo pamięta datę)
    let dzien = todayYmd(); setInterval(() => { if (todayYmd() !== dzien) { dzien = todayYmd(); modulyRender(); } }, 60000);
})();
