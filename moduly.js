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
function dStart(id) {
    const s = dStan(), inny = s.timer && s.timer.id !== id ? s.nawyki.find(x => x.id === s.timer.id) : null;
    if (inny) return showAlert(`Minutnik już liczy: ${inny.robie}. Najpierw naciśnij przy nim Stop.`);
    s.timer = { id, start: Date.now() }; saveState(); dRender();
}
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
function dBebenki(sek) {
    const m = Math.floor(sek / 60), s = Math.floor(sek % 60), mm = String(Math.min(m, 999)).padStart(2, '0'), ss = String(s).padStart(2, '0');
    return `<div class="d-beb">${[...mm].map(c => `<b>${c}</b>`).join('')}<span>:</span>${[...ss].map(c => `<b class="r">${c}</b>`).join('')}</div>`;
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
// karta nawyku: godzina, opis, minutnik i wykonanie; dzisiejsze są na początku listy
function dKarta(n, nowy) {
    const s = dStan(), w = dWpis(todayYmd(), n.id), t = s.timer && s.timer.id === n.id, norma = dNorma(n);
    const opis = `${n.dni.includes(mDzienTyg(new Date())) ? '<em>dziś</em> • ' : ''}${dDniTxt(n)}<br>${norma}'${dZly() ? '' : ` • min ${n.min}'`}${n.przyp && n.godz ? ' • budzik' : ''}`;
    let h = `<div class="d-zad d-big${w ? ' done' : ''}${nowy ? ' nowy' : ''}"><span class="g">${mEsc(n.godz || '–')}</span><span class="o"><b>${mEsc(n.gdy)} – ${mEsc(n.robie)}</b><br>${w ? `wykonane dziś o ${w.godz} • ${w.min}'` : opis}<br><button class="d-cof" onclick="dEdytuj('${n.id}')" aria-label="Zmień nawyk ${mEsc(n.robie)}">zmień</button></span>
        <span class="d-akcje">${w ? `<button class="d-btn j" onclick="dCofnij('${n.id}')">Cofnij</button>` : `${t ? '' : `<button class="d-btn j" onclick="dStart('${n.id}')">Minutnik</button>`}<button class="d-btn r" onclick="dWykonano('${n.id}')">Wykonano</button>`}</span></div>`;
    if (t && !w) {
        const sek = (Date.now() - s.timer.start) / 1000, cel = norma * 60;
        h += `<div class="d-licz" id="d-licz">${dBebenki(sek)}<div class="o">${mEsc(n.robie)} • z ${norma}'<br><span id="d-zost">${sek >= cel ? 'norma wykonana' : 'zostało ' + Math.floor((cel - sek) / 60) + ':' + String(Math.floor((cel - sek) % 60)).padStart(2, '0')}</span></div><button class="d-btn r" onclick="dStop()">Stop</button></div>`;
    }
    return h;
}
function dPlanRender(nowyId) {
    const el = document.getElementById('dysc-plan'); if (!el) return; const s = dStan(), dz = dDzisiejsze();
    const lista = [...dz, ...s.nawyki.filter(n => !dz.includes(n))];
    const stary = document.getElementById('d-form'), fokus = stary && stary.contains(document.activeElement) ? document.activeElement : null;
    el.innerHTML = `<div class="d-plan"><div class="tyt">Plan nawyków <span>${s.nawyki.length}</span></div>${typeof prlSkupienie === 'function' ? prlSkupienie() : ''}
        ${lista.map(n => dForm === n.id ? dFormHtml(n) : dKarta(n, n.id === nowyId)).join('')}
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
    dForm = null; saveState(); try { playSound('stamp'); } catch (e) {}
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
    const k = state.kuch; k.przepisy = k.przepisy || []; k.plan = k.plan || {}; k.sloiki = k.sloiki || []; k.zakupy = k.zakupy || []; k.niedziela = k.niedziela || {}; k.pominiete = k.pominiete || {};
    return k;
}
const K_SLOWA = [[/gulasz|bigos|wołow|goląb|gołąb|kotlet|mięs|sos/i, '#7a4a2a'], [/pierog|kopytk|knedl|naleśn|kluski|makaron|ryż|kasza|placki/i, '#e8dcb8'], [/ogórk|szczaw|groch|fasolk|zielon|szpinak/i, '#a9a45a'], [/pomidor|barszcz|chili|papryk|leczo/i, '#b45a2a'], [/żurek|grzyb|krupnik|rosół|kurczak/i, '#c9a86a']];
function kKolor(nazwa) { for (const [r, k] of K_SLOWA) if (r.test(nazwa)) return k; let h = 0; for (const c of String(nazwa).toLowerCase()) h = (h * 31 + c.charCodeAt(0)) >>> 0; return K_KOLORY[h % K_KOLORY.length]; }
// tablica pokazuje bieżący albo przyszły tydzień, zawsze od poniedziałku do niedzieli
let kNast = false;
const kWeekend = () => mDzienTyg(new Date()) >= 5;
function kKlucz(nast) { const d = mPoczatekTyg(); if (nast) d.setDate(d.getDate() + 7); return ymd(d); }
function kPlan(nast) { const k = kStan(), t = kKlucz(nast); k.plan[t] = k.plan[t] || {}; return k.plan[t]; }
// tydzień, na który gotuje się teraz: w weekend przyszły (jeśli jest zaplanowany), inaczej bieżący
function kPlanGotowania() { const n = kPlan(true); return kWeekend() && Object.keys(n).length ? n : kPlan(false); }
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
        ${DNI_KR.map((d, i) => `<label class="w${i < dz ? ' zj' : i === dz ? ' dz' : ' nx'}"><b>${d}</b><input data-i="${i}" list="k-dania" autocomplete="off" enterkeyhint="next" maxlength="60" value="${mEsc(plan[i] || '')}" placeholder="wpisz obiad" aria-label="Obiad, ${d}" oninput="kDanie(this)" onchange="kDanieKoniec()" onkeydown="kDanieEnter(event, this)"></label>`).join('')}</div>`;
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
// ---- niedzielne gotowanie i zeszyt z przepisami
const K_KROKI = [['zakupy', 'Zakupy'], ['gotowanie', 'Gotowanie'], ['pakowanie', 'Pakowanie do słoików']];
function kResztaRender() {
    const el = document.getElementById('k-reszta'), k = kStan(), nd = k.niedziela[mKluczTyg()] || {}, ile = Object.keys(kPlanGotowania()).length;
    const otw = [...el.querySelectorAll('details')].map(d => d.open);
    el.innerHTML = `<details class="d-plan"${otw[0] ? ' open' : ''}><summary>Gotowanie na tydzień <span>${K_KROKI.filter(x => nd[x[0]]).length} z 3</span></summary>
        ${K_KROKI.map(([id, t]) => `<label class="m-chk"><input type="checkbox" ${nd[id] ? 'checked' : ''} onchange="kKrok('${id}', this.checked)"> <span>${t}</span></label>`).join('')}
        <p class="m-op">${ile ? `Po zaznaczeniu pakowania na półkę trafią nowe słoiki z obiadami z jadłospisu (${ile}).` : 'Wpisz obiady na tablicy, a po zaznaczeniu pakowania słoiki same trafią na półkę.'}</p></details>
        <details class="d-plan"${otw[1] ? ' open' : ''}><summary>Zeszyt z przepisami <span>${k.przepisy.length}</span></summary>${k.przepisy.map(p => `<button class="d-pl" onclick="kPrzepisOkno('${p.id}')"><b>${mEsc(p.nazwa)}</b><span>${p.skladniki.length} składników</span></button>${kLinkHtml(p.link, 'k-zlink')}`).join('')}<button class="d-btn" onclick="kPrzepisOkno()">+ Przepis</button></details>`;
}
function kKrok(id, tak) {
    const k = kStan(), t = mKluczTyg(), nd = k.niedziela[t] = k.niedziela[t] || {}; nd[id] = tak;
    if (id === 'pakowanie' && tak && !nd.spakowane) {
        const pl = kPlanGotowania(), dania = Object.keys(pl).sort().map(i => pl[i]);
        if (dania.length) {
            nd.spakowane = true;
            dania.forEach(n => k.sloiki.push({ id: mId(), danie: n, kolor: kKolor(n), zj: false, data: todayYmd() }));
            try { playSound('stamp'); } catch (e) {} showToast(`Na półce stanęło nowych słoików: ${dania.length}.`);
        }
    }
    saveState(); kPolkaRender(); kResztaRender();
}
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
function modulyRender() { try { dRender(); } catch (e) { console.error(e); } try { kRender(); } catch (e) { console.error(e); } }
(function modulyStart() {
    const czekaj = () => { if (typeof stateLoaded !== 'undefined' && stateLoaded && document.getElementById('dysc-box')) modulyRender(); else setTimeout(czekaj, 300); };
    czekaj();
    // po północy odśwież (zły dzień wyłącza się sam, bo pamięta datę)
    let dzien = todayYmd(); setInterval(() => { if (todayYmd() !== dzien) { dzien = todayYmd(); modulyRender(); } }, 60000);
})();
