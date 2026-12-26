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
    if (!el) { el = document.createElement('div'); el.id = id; el.className = 'app-modal-overlay'; document.body.appendChild(el); }
    el.innerHTML = `<div class="app-modal-window m-okno">${html}</div>`;
    openModalUI(id);
    return el;
}
const mZamknij = id => closeModalUI(id);

// ---------- DYSCYPLINA ----------
function dStan() {
    if (!state.dysc) {
        state.dysc = {
            nawyki: [
                { id: 'jezyk', gdy: 'Przy kawie', robie: 'Język', dni: [0, 1, 2, 3, 4, 5, 6], czas: 15, min: 5, godz: '07:30', przyp: true },
                { id: '3d', gdy: 'Po kolacji', robie: '3D', dni: [0, 2], czas: 45, min: 10, godz: '18:30', przyp: true, hobby: true },
                { id: 'aplikacja', gdy: 'Po kolacji', robie: 'Aplikacja', dni: [1, 3], czas: 45, min: 10, godz: '18:30', przyp: true, hobby: true },
                { id: 'lista', gdy: 'Po obiedzie', robie: 'Lista zakupów', dni: [5], czas: 10, min: 5, godz: '14:00', przyp: true },
                { id: 'gotowanie', gdy: 'W niedzielę', robie: 'Zakupy, gotowanie, pakowanie', dni: [6], czas: 120, min: 30, godz: '11:00', przyp: true }
            ],
            log: {}, zly: null, cele: {}, timer: null, od: todayYmd()
        };
    }
    const s = state.dysc; s.od = s.od || todayYmd(); s.log = s.log || {}; s.cele = s.cele || {}; s.nawyki = s.nawyki || [];
    return s;
}
const dZly = () => dStan().zly === todayYmd();
const dNorma = n => dZly() ? n.min : n.czas;
function dWpis(dzien, id) { const l = dStan().log[dzien]; return l ? l[id] : null; }
function dDzisiejsze() {
    const t = mDzienTyg(new Date());
    return dStan().nawyki.filter(n => n.dni.includes(t)).sort((a, b) => (a.godz || '99').localeCompare(b.godz || '99'));
}
function dZapisz(id, minuty) {
    const s = dStan(), d = todayYmd(); s.log[d] = s.log[d] || {};
    const n = s.nawyki.find(x => x.id === id); if (!n) return;
    const teraz = new Date();
    s.log[d][id] = { min: Math.max(1, Math.round(minuty)), godz: String(teraz.getHours()).padStart(2, '0') + ':' + String(teraz.getMinutes()).padStart(2, '0'), zly: dZly() };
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
function dStart(id) { const s = dStan(); s.timer = { id, start: Date.now() }; saveState(); dRender(); }
function dStop() {
    const s = dStan(), t = s.timer; if (!t) return;
    const n = s.nawyki.find(x => x.id === t.id); s.timer = null;
    const min = (Date.now() - t.start) / 60000;
    if (n && min >= Math.max(1, Math.min(n.min, dNorma(n)))) dZapisz(n.id, min);
    else { saveState(); if (n) showAlert(`Zapisano za mało czasu. Minimum to ${n.min} minut, wróć do zadania, kiedy możesz.`); }
    dRender();
}
function dZlyPrzelacz() { const s = dStan(); s.zly = dZly() ? null : todayYmd(); saveState(); dRender(); }

// tydzień: plan (zaplanowane dni do dziś), wykonane, minuty, procent normy
function dTydzien() {
    const s = dStan(), pocz = mPoczatekTyg(), dzis = mDzienTyg(new Date());
    const wiersze = s.nawyki.map(n => {
        let plan = 0, wyk = 0, min = 0, norma = 0;
        for (let i = 0; i <= dzis; i++) {
            if (!n.dni.includes(i)) continue;
            const d = new Date(pocz); d.setDate(d.getDate() + i); const k = ymd(d), w = dWpis(k, n.id);
            if (k < s.od && !w) continue; // dni sprzed założenia planu się nie liczą
            const zly = s.zly === k || (w && w.zly);
            plan++; norma += zly ? n.min : n.czas;
            if (w) { wyk++; min += w.min; }
        }
        return { n, plan, wyk, min, proc: norma ? Math.min(100, Math.round(min / norma * 100)) : 0 };
    }).filter(w => w.plan > 0);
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
    return { wiersze, plan, wyk, min, proc: plan ? Math.round(wyk / plan * 100) : 0, dni, norma: sr(normy), minimum: sr(mins), dzis };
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
function dBebenki(sek) {
    const m = Math.floor(sek / 60), s = Math.floor(sek % 60), mm = String(Math.min(m, 999)).padStart(2, '0'), ss = String(s).padStart(2, '0');
    return `<div class="d-beb">${[...mm].map(c => `<b>${c}</b>`).join('')}<span>:</span>${[...ss].map(c => `<b class="r">${c}</b>`).join('')}</div>`;
}
function dRender() {
    const box = document.getElementById('dysc-box'); if (!box) return;
    const s = dStan(), lista = dDzisiejsze(), d = todayYmd(), zly = dZly();
    const teraz = new Date(), hhmm = String(teraz.getHours()).padStart(2, '0') + ':' + String(teraz.getMinutes()).padStart(2, '0');
    const zrobione = lista.filter(n => dWpis(d, n.id)), czeka = lista.filter(n => !dWpis(d, n.id));
    // na górze: zadanie z włączonym minutnikiem, potem najbliższe w czasie
    let glowne = s.timer ? czeka.find(n => n.id === s.timer.id) : null;
    if (!glowne) glowne = czeka.find(n => (n.godz || '') >= hhmm) || czeka[0] || null;
    const reszta = czeka.filter(n => n !== glowne);
    const celTyg = s.cele[mKluczTyg()] || '';
    const opis = n => `${dNorma(n)}'${zly ? '' : ` • min ${n.min}'`}`;
    let h = `<div class="d-zly${zly ? ' on' : ''}"><button class="d-przel" onclick="dZlyPrzelacz()" role="switch" aria-checked="${zly}" aria-label="Zły dzień"><i></i></button><b>Zły dzień</b><span>${zly ? '– dziś wystarczy minimum, liczy się jako 100% normy' : '– minimum = 100% normy'}</span></div>`;
    if (glowne) {
        const t = s.timer && s.timer.id === glowne.id;
        h += `<div class="d-zad d-big"><span class="g">${mEsc(glowne.godz || '')}</span><span class="o"><b>${mEsc(glowne.gdy)} – ${mEsc(glowne.robie)}</b><br>${opis(glowne)}${glowne.hobby ? ` • cel: <i>${mEsc(celTyg || 'ustaw cel tygodnia')}</i>` : ''}</span>
            <span class="d-akcje">${t ? '' : `<button class="d-btn j" onclick="dStart('${glowne.id}')">Minutnik</button>`}<button class="d-btn r" onclick="dWykonano('${glowne.id}')">Wykonano</button></span></div>`;
        if (t) {
            const sek = (Date.now() - s.timer.start) / 1000, cel = dNorma(glowne) * 60;
            h += `<div class="d-licz" id="d-licz">${dBebenki(sek)}<div class="o">${mEsc(glowne.robie)} • z ${dNorma(glowne)}'<br><span id="d-zost">${sek >= cel ? 'norma wykonana' : 'zostało ' + Math.floor((cel - sek) / 60) + ':' + String(Math.floor((cel - sek) % 60)).padStart(2, '0')}</span></div><button class="d-btn r" onclick="dStop()">Stop</button></div>`;
        }
    } else if (lista.length) h += `<div class="d-pusto">Na dziś wszystko wykonane. Odcinek zasłużony.</div>`;
    else h += `<div class="d-pusto">Dziś nie ma zaplanowanych nawyków.</div>`;
    reszta.forEach(n => { h += `<div class="d-zad"><span class="g">${mEsc(n.godz || '')}</span><span class="o"><b>${mEsc(n.gdy)} – ${mEsc(n.robie)}</b> • ${opis(n)}</span><button class="d-btn" onclick="dWykonano('${n.id}')">Wykonano</button></div>`; });
    zrobione.forEach(n => { const w = dWpis(d, n.id); h += `<div class="d-zad done"><span class="g">${w.godz}</span><span class="o"><b>${mEsc(n.gdy)} – ${mEsc(n.robie)}</b> • ${w.min}'</span><button class="d-cof" onclick="dCofnij('${n.id}')">cofnij</button></div>`; });
    const t = dTydzien();
    h += `<div class="d-druk"><div class="t">Sprawozdanie tygodniowe<small>z wykonania planu • tydz. ${mNrTyg()} • stan na ${teraz.toLocaleDateString('pl-PL', { day: 'numeric', month: 'short' })}, ${hhmm}</small></div>
        <table><tr><th>ZADANIE</th><th>PLAN</th><th>WYK.</th><th>MIN.</th><th class="w">% NORMY</th></tr>
        ${t.wiersze.map(w => `<tr><td>${mEsc(w.n.robie)}</td><td>${w.plan}</td><td>${w.wyk}</td><td>${w.min}</td><td class="pc"><i style="width:${w.proc}%"></i><span>${w.proc}%</span></td></tr>`).join('')}
        <tr class="suma"><td>Razem</td><td>${t.plan}</td><td>${t.wyk}</td><td>${t.min}</td><td class="pc"><i style="width:${t.proc}%"></i><span>${t.proc}%</span></td></tr></table>
        <div class="zal"><div class="h"><span>ZAŁ. 1 • MINUTY DZIENNIE</span><span>kółko = dziś</span></div><div class="mm">${dWykres(t)}</div></div>
        <div class="dol"><span>minimum = wykonanie • pieczątka po zamknięciu tygodnia</span><span class="d-st${t.dzis === 6 && t.proc >= 100 ? ' on' : ''}">PRZYJĘTO</span></div></div>`;
    h += `<div class="d-cel"><span>CEL TYGODNIA (HOBBY)</span><button onclick="dCelEdytuj()">${celTyg ? `<i>${mEsc(celTyg)}</i>` : 'ustaw cel tygodnia'}</button></div>`;
    h += `<details class="d-plan"><summary>Plan nawyków <span>${s.nawyki.length}</span></summary>${s.nawyki.map(n => `<button class="d-pl" onclick="dEdytuj('${n.id}')"><b>Gdy ${mEsc(n.gdy.toLowerCase())}, to ${mEsc(n.robie.toLowerCase())}</b><span>${n.dni.length === 7 ? 'codziennie' : n.dni.map(i => DNI_KR[i].toLowerCase()).join(', ')} • ${n.czas}' / min ${n.min}' • ${n.przyp && n.godz ? 'budzik ' + n.godz : 'bez budzika'}</span></button>`).join('')}<button class="d-btn" onclick="dEdytuj()">+ Nowa pozycja planu</button></details>`;
    h += `<div class="d-stopka"><span>Do dziś: ${t.wyk} z ${t.plan}</span></div>`;
    box.innerHTML = h;
}
function dCelEdytuj() {
    const s = dStan(), k = mKluczTyg();
    mOkno('m-cel', `<h3 class="m-tyt">Cel tygodnia</h3><p class="m-op">Jeden mały cel dla hobby, np. „kończę oświetlenie sceny”.</p>
        <input id="m-cel-t" class="m-in" maxlength="80" value="${mEsc(s.cele[k] || '')}" placeholder="kończę oświetlenie sceny">
        <div class="m-pr"><button class="d-btn j" onclick="mZamknij('m-cel')">Anuluj</button><button class="d-btn r" onclick="dStan().cele['${k}']=document.getElementById('m-cel-t').value.trim(); saveState(); mZamknij('m-cel'); dRender();">Zapisz</button></div>`);
}
function dEdytuj(id) {
    const s = dStan(), n = s.nawyki.find(x => x.id === id) || { gdy: '', robie: '', dni: [0, 1, 2, 3, 4], czas: 30, min: 10, godz: '', przyp: true };
    mOkno('m-nawyk', `<h3 class="m-tyt">Wniosek o nawyk</h3><p class="m-op">druk nr D-1 • wypełnić czytelnie</p>
        <label class="m-lab">Gdy (sytuacja)</label><input id="mn-gdy" class="m-in" value="${mEsc(n.gdy)}" placeholder="po kolacji">
        <label class="m-lab">To robię (czynność)</label><input id="mn-rob" class="m-in" value="${mEsc(n.robie)}" placeholder="siadam do 3D">
        <label class="m-lab">W dni</label><div class="m-dni">${DNI_KR.map((d, i) => `<label><input type="checkbox" value="${i}" ${n.dni.includes(i) ? 'checked' : ''}><span>${d}</span></label>`).join('')}</div>
        <div class="m-2"><div><label class="m-lab">Czas zwykły (min)</label><input id="mn-czas" type="number" min="1" class="m-in" value="${n.czas}"></div><div><label class="m-lab">Minimum (min)</label><input id="mn-min" type="number" min="1" class="m-in" value="${n.min}"></div></div>
        <div class="m-2"><div><label class="m-lab">Godzina</label><input id="mn-godz" type="time" class="m-in" value="${mEsc(n.godz || '')}"></div><div><label class="m-lab">Przypomnienie</label><label class="m-chk"><input id="mn-przyp" type="checkbox" ${n.przyp ? 'checked' : ''}> włączone</label></div></div>
        <label class="m-chk"><input id="mn-hobby" type="checkbox" ${n.hobby ? 'checked' : ''}> hobby – pokazuj cel tygodnia</label>
        <div class="m-pr">${id ? `<button class="d-btn j" onclick="dUsun('${id}')">Usuń</button>` : `<button class="d-btn j" onclick="mZamknij('m-nawyk')">Anuluj</button>`}<button class="d-btn r" onclick="dZapiszNawyk('${id || ''}')">Zatwierdź</button></div>`);
}
function dZapiszNawyk(id) {
    const v = k => document.getElementById(k).value.trim();
    const dni = [...document.querySelectorAll('#m-nawyk .m-dni input:checked')].map(x => +x.value);
    if (!v('mn-rob') || !dni.length) return showAlert('Wniosek niekompletny: wpisz czynność i zaznacz co najmniej jeden dzień.');
    const czas = Math.max(1, +v('mn-czas') || 1), min = Math.max(1, Math.min(czas, +v('mn-min') || 1));
    const s = dStan(), dane = { gdy: v('mn-gdy') || 'Gdy mogę', robie: v('mn-rob'), dni, czas, min, godz: v('mn-godz'), przyp: document.getElementById('mn-przyp').checked, hobby: document.getElementById('mn-hobby').checked };
    const st = s.nawyki.find(x => x.id === id);
    if (st) Object.assign(st, dane); else s.nawyki.push({ id: mId(), ...dane });
    saveState(); mZamknij('m-nawyk'); dRender();
}
function dUsun(id) {
    closeModalThen('m-nawyk', () => showConfirm('Usunąć ten nawyk z planu? Wpisy z poprzednich dni zostaną w sprawozdaniach.', () => { const s = dStan(); s.nawyki = s.nawyki.filter(x => x.id !== id); if (s.timer && s.timer.id === id) s.timer = null; saveState(); dRender(); }));
}
// minutnik: odświeżanie bębenków co sekundę
setInterval(() => {
    const s = state && state.dysc; if (!s || !s.timer) return;
    const box = document.getElementById('d-licz'); if (!box) return;
    const n = s.nawyki.find(x => x.id === s.timer.id); if (!n) return;
    const sek = (Date.now() - s.timer.start) / 1000, cel = dNorma(n) * 60;
    const b = box.querySelector('.d-beb'); if (b) b.outerHTML = dBebenki(sek);
    const z = document.getElementById('d-zost'); if (z) z.textContent = sek >= cel ? 'norma wykonana' : 'zostało ' + Math.floor((cel - sek) / 60) + ':' + String(Math.floor((cel - sek) % 60)).padStart(2, '0');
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
    const k = state.kuch; k.przepisy = k.przepisy || []; k.plan = k.plan || {}; k.sloiki = k.sloiki || []; k.zakupy = k.zakupy || []; k.niedziela = k.niedziela || {};
    return k;
}
const K_SLOWA = [[/gulasz|bigos|wołow|goląb|gołąb|kotlet|mięs|sos/i, '#7a4a2a'], [/pierog|kopytk|knedl|naleśn|kluski|makaron|ryż|kasza|placki/i, '#e8dcb8'], [/ogórk|szczaw|groch|fasolk|zielon|szpinak/i, '#a9a45a'], [/pomidor|barszcz|chili|papryk|leczo/i, '#b45a2a'], [/żurek|grzyb|krupnik|rosół|kurczak/i, '#c9a86a']];
function kKolor(nazwa) { for (const [r, k] of K_SLOWA) if (r.test(nazwa)) return k; let h = 0; for (const c of String(nazwa).toLowerCase()) h = (h * 31 + c.charCodeAt(0)) >>> 0; return K_KOLORY[h % K_KOLORY.length]; }
// w sobotę i niedzielę planujemy już przyszły tydzień (zakupy w sobotę, gotowanie w niedzielę)
const kWeekend = () => mDzienTyg(new Date()) >= 5;
function kKluczPlanu() { const d = mPoczatekTyg(); if (kWeekend()) d.setDate(d.getDate() + 7); return ymd(d); }
function kPlanTyg() { const k = kStan(), t = kKluczPlanu(); k.plan[t] = k.plan[t] || {}; return k.plan[t]; }
function kPrzepis(nazwa) { return kStan().przepisy.find(p => p.nazwa.toLowerCase() === String(nazwa || '').toLowerCase()); }
function kListaAuto() {
    const plan = kPlanTyg(), sk = [];
    Object.values(plan).forEach(n => { const p = kPrzepis(n); if (p) p.skladniki.forEach(s => { if (!sk.some(x => x.toLowerCase() === s.toLowerCase())) sk.push(s); }); });
    return sk;
}
function kZakupy() {
    const k = kStan(), auto = kListaAuto();
    auto.forEach(s => { if (!k.zakupy.some(z => z.t.toLowerCase() === s.toLowerCase())) k.zakupy.push({ t: s, auto: true, kup: false }); });
    k.zakupy = k.zakupy.filter(z => !z.auto || auto.some(s => s.toLowerCase() === z.t.toLowerCase()));
    return k.zakupy;
}
function kRender() {
    const box = document.getElementById('kuch-box'); if (!box) return;
    const k = kStan(), plan = kPlanTyg(), dz = kWeekend() ? -1 : mDzienTyg(new Date());
    const dni = [0, 1, 2, 3, 4].concat(plan[5] || plan[6] ? [5, 6].filter(i => plan[i]) : []);
    let h = `<div class="k-tab"><div class="t">JADŁOSPIS${kWeekend() ? '<small>na przyszły tydzień</small>' : ''}</div>${dni.map(i => `<button class="w${i < dz ? ' zj' : i === dz ? ' dz' : ' nx'}" onclick="kUstawDanie(${i})"><b>${DNI_KR[i]}</b><span>${mEsc(plan[i] || '— wpisz obiad —')}</span></button>`).join('')}</div>`;
    const zj = k.sloiki.filter(s => s.zj).length;
    h += `<div class="k-ob"><div class="k-rz">${k.sloiki.slice(-11).map(s => `<button class="k-dj${s.zj ? ' zj' : ''}" style="--z:${s.kolor}" onclick="kSloik('${s.id}')" aria-label="${mEsc(s.danie)}${s.zj ? ', zjedzone' : ''}"><i class="s">${s.zj ? '' : '<em style="left:7px;top:16px"></em><em style="left:20px;top:26px"></em><em style="left:10px;top:32px"></em>'}</i><i class="z"></i><span class="et">${mEsc(s.danie.split(' ')[0].toLowerCase())}</span></button>`).join('')}<button class="k-dj nowy" onclick="kDodajSloik()" aria-label="Dodaj ugotowany słoik">+</button></div>
        <div class="k-cnt"><span><b>${k.sloiki.length}</b>UGOTOWANO</span><span><b>${zj}</b>ZJEDZONO</span><span><b>${k.sloiki.length - zj}</b>ZOSTAŁO</span></div></div>
        <div class="k-leg"><span>stuknij słoik = zjedzone</span><span>„+” = dodaj ugotowany</span></div>`;
    const zak = kZakupy(), dokup = zak.filter(z => !z.kup);
    h += `<button class="k-zak" onclick="kListaOtworz()">Lista zakupów <small>(z przepisów)</small><br>${zak.length ? zak.slice(0, 6).map(z => z.kup ? `<s>${mEsc(z.t)}</s>` : mEsc(z.t)).join(' • ') : '<small>dopisz przepisy do obiadów, a składniki trafią tutaj</small>'}${zak.length > 6 ? ` <small>+${zak.length - 6}</small>` : ''}</button>`;
    h += `<div class="k-dol"><button class="d-btn" onclick="kPrzepisOkno()">+ Przepis</button><button class="d-btn" onclick="kListaOtworz()">Lista zakupów${dokup.length ? ' (' + dokup.length + ')' : ''}</button><button class="d-btn r" onclick="kNiedziela()">Niedziela: gotuję</button></div>`;
    if (k.przepisy.length) h += `<details class="d-plan"><summary>Zeszyt z przepisami <span>${k.przepisy.length}</span></summary>${k.przepisy.map(p => `<button class="d-pl" onclick="kPrzepisOkno('${p.id}')"><b>${mEsc(p.nazwa)}</b><span>${p.skladniki.length} składników</span></button>${kLinkHtml(p.link, 'k-zlink')}`).join('')}</details>`;
    box.innerHTML = h;
}
function kUstawDanie(i) {
    const k = kStan(), plan = kPlanTyg();
    const opcje = k.przepisy.map(p => `<button class="d-pl" onclick="kWybierzDanie(${i}, this.dataset.n)" data-n="${mEsc(p.nazwa)}"><b>${mEsc(p.nazwa)}</b></button>`).join('');
    mOkno('m-danie', `<h3 class="m-tyt">Obiad – ${DNI_KR[i]}</h3>${opcje ? `<div class="m-lista">${opcje}</div>` : '<p class="m-op">Zeszyt z przepisami jest pusty. Wpisz nazwę obiadu albo dodaj przepis.</p>'}
        <label class="m-lab">albo wpisz</label><input id="m-danie-t" class="m-in" value="${mEsc(plan[i] || '')}" placeholder="np. pierogi ruskie">
        <div class="m-pr"><button class="d-btn j" onclick="kWybierzDanie(${i}, '')">Wyczyść</button><button class="d-btn r" onclick="kWybierzDanie(${i}, document.getElementById('m-danie-t').value)">Zapisz</button></div>`);
}
function kWybierzDanie(i, n) { const plan = kPlanTyg(); n = String(n || '').trim(); if (n) plan[i] = n; else delete plan[i]; saveState(); mZamknij('m-danie'); kRender(); }
function kSloik(id) { const s = kStan().sloiki.find(x => x.id === id); if (!s) return; s.zj = !s.zj; s.kiedy = s.zj ? todayYmd() : null; saveState(); kRender(); }
function kDodajSloik() {
    const plan = kPlanTyg(), dz = mDzienTyg(new Date()), dania = [...new Set(Object.values(plan))];
    const dom = plan[dz] || dania[0] || '';
    mOkno('m-sloik', `<h3 class="m-tyt">Ugotowany słoik</h3>${dania.length ? `<div class="m-lista">${dania.map(d => `<button class="d-pl" data-n="${mEsc(d)}" onclick="kNowySloik(this.dataset.n)"><b>${mEsc(d)}</b></button>`).join('')}</div>` : ''}
        <label class="m-lab">danie</label><input id="m-sloik-t" class="m-in" value="${mEsc(dom)}" placeholder="np. gulasz">
        <div class="m-pr"><button class="d-btn j" onclick="mZamknij('m-sloik')">Anuluj</button><button class="d-btn r" onclick="kNowySloik(document.getElementById('m-sloik-t').value)">Dodaj</button></div>`);
}
function kNowySloik(n) { n = String(n || '').trim(); if (!n) return; kStan().sloiki.push({ id: mId(), danie: n, kolor: kKolor(n), zj: false, data: todayYmd() }); saveState(); mZamknij('m-sloik'); kRender(); }
function kPrzepisOkno(id) {
    const p = kStan().przepisy.find(x => x.id === id) || { nazwa: '', skladniki: [], link: '', opis: '' };
    mOkno('m-przepis', `<h3 class="m-tyt">${id ? 'Przepis' : 'Nowy przepis'}</h3>
        <label class="m-lab">nazwa</label><input id="mp-n" class="m-in" value="${mEsc(p.nazwa)}" placeholder="pierogi ruskie">
        <label class="m-lab">link do przepisu</label><input id="mp-l" class="m-in" value="${mEsc(p.link || '')}" placeholder="https://…">${kLinkHtml(p.link)}
        <label class="m-lab">wklej przepis albo składniki – każdy w nowej linii</label><textarea id="mp-t" class="m-in m-ta" placeholder="ziemniaki 1 kg&#10;twaróg 50 dag&#10;cebula 2 szt.">${mEsc(p.opis || p.skladniki.join('\n'))}</textarea>
        <p class="m-op">Na stronie przepisu zaznacz składniki i udostępnij je do P.R.L. albo skopiuj i wklej tutaj. Z tekstu wybiorę linie, które wyglądają na składniki.</p>
        <div class="m-pr">${id ? `<button class="d-btn j" onclick="kUsunPrzepis('${id}')">Usuń</button>` : `<button class="d-btn j" onclick="mZamknij('m-przepis')">Anuluj</button>`}<button class="d-btn r" onclick="kZapiszPrzepis('${id || ''}')">Zapisz</button></div>`);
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
    kRender(); kPrzepisOkno(p.id);
}
function kZapiszPrzepis(id) {
    const n = document.getElementById('mp-n').value.trim(), l = document.getElementById('mp-l').value.trim(), t = document.getElementById('mp-t').value;
    if (!n) return showAlert('Wpisz nazwę przepisu.');
    const k = kStan(), dane = { nazwa: n, link: l, opis: t, skladniki: kSkladniki(t) };
    const st = k.przepisy.find(x => x.id === id);
    if (st) Object.assign(st, dane); else k.przepisy.push({ id: mId(), ...dane });
    saveState(); mZamknij('m-przepis'); kRender();
}
function kUsunPrzepis(id) { closeModalThen('m-przepis', () => showConfirm('Usunąć przepis z zeszytu?', () => { const k = kStan(); k.przepisy = k.przepisy.filter(x => x.id !== id); saveState(); kRender(); })); }
function kListaOtworz() {
    const zak = kZakupy();
    mOkno('m-zakupy', `<h3 class="m-tyt">Lista zakupów</h3><div class="m-lista m-zak">${zak.length ? zak.map((z, i) => `<label class="m-chk"><input type="checkbox" ${z.kup ? 'checked' : ''} onchange="kStan().zakupy[${i}].kup=this.checked; saveState(); kRender();"> <span>${mEsc(z.t)}</span></label>`).join('') : '<p class="m-op">Pusto. Dopisz coś albo dodaj przepisy do obiadów.</p>'}</div>
        <div class="m-2"><input id="m-zak-t" class="m-in" placeholder="dopisz, np. chleb"><button class="d-btn" onclick="kDopisz()">Dopisz</button></div>
        <div class="m-pr"><button class="d-btn j" onclick="kStan().zakupy=kStan().zakupy.filter(z=>!z.kup); saveState(); mZamknij('m-zakupy'); kRender();">Usuń kupione</button><button class="d-btn r" onclick="mZamknij('m-zakupy'); kRender();">Gotowe</button></div>`);
}
function kDopisz() { const v = document.getElementById('m-zak-t').value.trim(); if (!v) return; kStan().zakupy.push({ t: v, kup: false }); saveState(); forceCloseModal('m-zakupy'); kListaOtworz(); }
function kNiedziela() {
    const k = kStan(), nd = k.niedziela[mKluczTyg()] || {}, plan = kPlanTyg();
    const kroki = [['zakupy', 'Zakupy'], ['gotowanie', 'Gotowanie'], ['pakowanie', 'Pakowanie do pudełek']];
    const ile = Object.keys(plan).length || 5;
    mOkno('m-niedz', `<h3 class="m-tyt">Niedziela: gotuję</h3><div class="m-lista">${kroki.map(([id, t]) => `<label class="m-chk"><input type="checkbox" data-k="${id}" ${nd[id] ? 'checked' : ''}> <span>${t}</span></label>`).join('')}</div>
        <p class="m-op">Po zaznaczeniu pakowania na półce stanie ${ile} nowych słoików z obiadami z jadłospisu.</p>
        <div class="m-pr"><button class="d-btn j" onclick="mZamknij('m-niedz')">Zamknij</button><button class="d-btn r" onclick="kNiedzielaZapisz()">Zapisz</button></div>`);
}
function kNiedzielaZapisz() {
    const k = kStan(), klucz = mKluczTyg(), byl = !!(k.niedziela[klucz] || {}).pakowanie, nd = {};
    document.querySelectorAll('#m-niedz input[data-k]').forEach(x => nd[x.dataset.k] = x.checked);
    k.niedziela[klucz] = nd;
    if (nd.pakowanie && !byl) {
        // słoiki na nowy tydzień: plan na przyszły tydzień albo bieżący, gdy przyszłego nie ma
        const pl = kPlanTyg();
        const dania = Object.keys(pl).sort().map(i => pl[i]);
        k.sloiki = k.sloiki.filter(s => !s.zj);
        (dania.length ? dania : Array(5).fill('obiad')).forEach(n => k.sloiki.push({ id: mId(), danie: n, kolor: kKolor(n), zj: false, data: todayYmd() }));
        try { playSound('stamp'); } catch (e) {}
    }
    saveState(); mZamknij('m-niedz'); kRender();
}

function modulyRender() { try { dRender(); } catch (e) { console.error(e); } try { kRender(); } catch (e) { console.error(e); } }
(function modulyStart() {
    const czekaj = () => { if (typeof stateLoaded !== 'undefined' && stateLoaded && document.getElementById('dysc-box')) modulyRender(); else setTimeout(czekaj, 300); };
    czekaj();
    // po północy odśwież (zły dzień wyłącza się sam, bo pamięta datę)
    let dzien = todayYmd(); setInterval(() => { if (todayYmd() !== dzien) { dzien = todayYmd(); modulyRender(); } }, 60000);
})();
