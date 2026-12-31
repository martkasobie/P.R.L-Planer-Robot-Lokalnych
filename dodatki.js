// =====================================================================
//  P.R.L - DODATKI (etap 1)
//  Kolejka i zadania powtarzalne, kartki na zachcianki, sprawozdanie,
//  wyszukiwarka, tryb nocny, Dziennik Telewizyjny, kopie zapasowe.
//  Plik ładowany po głównym skrypcie w index.html - korzysta z jego
//  zmiennych (state, stateLoaded, ...) i funkcji (saveState, esc, ...).
// =====================================================================

// ---------- NARZĘDZIA ----------
const MIESIACE = ["Styczeń", "Luty", "Marzec", "Kwiecień", "Maj", "Czerwiec", "Lipiec", "Sierpień", "Wrzesień", "Październik", "Listopad", "Grudzień"];
const MIESIACE_DOPELNIACZ = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"];
const WYDZIALY = { ogolny: 'Ogólny', zaopatrzenie: 'Zaopatrzenie', domowy: 'Domowy', sluzbowy: 'Służbowy' };
const REPEAT_LABELS = { none: 'jednorazowe', daily: 'codziennie', weekly: 'co tydzień', monthly: 'co miesiąc' };

function ymd(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
function parseYmd(s) { const [y, m, d] = String(s).split('-').map(Number); return new Date(y, m - 1, d); }
function todayYmd() { return ymd(new Date()); }
function fmtShort(s) { const d = parseYmd(s); return isNaN(d) ? '' : String(d.getDate()).padStart(2, '0') + '.' + String(d.getMonth() + 1).padStart(2, '0'); }
function fmtLong(d) { return d.getDate() + ' ' + MIESIACE_DOPELNIACZ[d.getMonth()] + ' ' + d.getFullYear(); }
function daysInMonth(y, m) { return new Date(y, m + 1, 0).getDate(); }
function credits() { const c = Number(state.credits); return Number.isFinite(c) && c > 0 ? Math.floor(c) : 0; }

let toastTimer = null, toastDo = 0;
function hideToast() { clearTimeout(toastTimer); toastDo = 0; const el = document.getElementById('prl-toast'); if (el) el.classList.remove('show'); }
// uśpiona aplikacja wstrzymuje zegary, więc po powrocie i po zmianie widoku sprawdzamy, czy komunikat nie wisi za długo
['visibilitychange', 'pageshow', 'resize'].forEach(z => window.addEventListener(z, () => { if (toastDo && Date.now() >= toastDo) hideToast(); }, true));
function showToast(text) {
    let el = document.getElementById('prl-toast');
    if (!el) { el = document.createElement('div'); el.id = 'prl-toast'; document.body.appendChild(el); }
    el.innerText = forma(text); el.classList.add('show');
    clearTimeout(toastTimer); toastDo = Date.now() + 3500; toastTimer = setTimeout(hideToast, 3500);
}

// ---------- FORMA ZWRACANIA SIĘ (Obywatelko / Obywatelu) ----------
// Rozpoznawanie po imieniu. Nick albo nieznane imię -> ogólnie "Obywatelu".
const IMIONA_K = new Set(('anna ania anka anusia hanna hania joanna asia aśka maria marysia marysieńka maryla małgorzata gosia małgosia magda magdalena madzia katarzyna kasia kaśka agnieszka aga agusia barbara basia krystyna krysia ewa ewka ewunia elżbieta ela elka zofia zosia zośka janina jasia teresa tereska monika danuta danka irena irenka jadwiga jadzia dorota dorotka aleksandra ola olka oleńka natalia natalka karolina karolcia julia julka juleczka wiktoria wiktorka alicja ala alusia beata iwona grażyna sylwia ilona aneta renata emilia emilka paulina paula halina urszula ula ulka marta martusia justyna jolanta jola weronika wera nikola zuzanna zuzia zuza amelia maja hela helena helenka lena lenka gabriela gabrysia oliwia laura antonina tosia milena kinga klaudia patrycja patka izabela iza bożena edyta wanda stanisława stasia lucyna lucyna wiesława mirosława bogumiła genowefa jagoda jagna jagienka kornelia ksenia matylda nina pola róża sara sandra roksana marlena marzena kamila daria dominika diana adrianna adriana angelika agata agatka aldona bianka celina czesława dagmara eliza elwira felicja franciszka gertruda grażynka honorata irmina izabella jagienka judyta kalina klara kunegunda leokadia liliana lidia ludmiła łucja magdalenka malwina mariola marianna marzena michalina miłosława nadia otylia regina rozalia sabina sonia stefania tamara wioletta zenobia zyta zdzisława żaneta emma olivia sophie sofia mia isabella charlotte amelie jessica jennifer sarah elizabeth mary nicole natasza ewelina luiza estera blanka wiola wioletta').split(' '));
const IMIONA_M = new Set(('jan janek jasiek jaś piotr piotrek krzysztof krzysiek andrzej andrzejek tomasz tomek paweł pawełek michał michałek marcin marek grzegorz grześ grzesiek józef józek łukasz adam adaś zbigniew zbyszek jerzy jurek tadeusz tadek mateusz mati dariusz darek mariusz wojciech wojtek ryszard rysiek kamil maciej maciek robert rafał jakub kuba kubuś szymon filip bartosz bartek antoni antek franciszek franek stanisław staszek staś henryk heniek kazimierz kazik władysław władek sebastian dawid damian daniel przemysław przemek patryk karol artur arek arkadiusz sławomir sławek mirosław mirek wiesław wiesiek leszek janusz roman edward eugeniusz czesław zdzisław bogdan bogusław stefan zygmunt waldemar wiktor oskar oliwer igor hubert konrad dominik nikodem miłosz aleksander olek alek ignacy leon tymon tymoteusz julian borys bolesław bronisław witold wit witek gustaw norbert radosław radek rafał remigiusz sylwester teodor tobiasz wacław walenty wincenty zenon zenek emil ernest fabian feliks gabriel jacek jarek jarosław jędrzej kajetan kordian krystian ksawery lucjan ludwik maksymilian maks marian norbert olaf przemko seweryn stanisław tadzio wiesio john michael david james robert william thomas george peter paul mark kevin chris alex max leo noah liam lucas').split(' '));
const PLEC_MESKIE_A = new Set(['kuba', 'barnaba', 'bonawentura', 'kosma', 'jarema', 'boryna', 'zawisza']);
function wykryjPlec(imie) {
    const first = String(imie || '').trim().toLowerCase().split(/[\s_.,\-0-9@#!?]+/).filter(Boolean)[0] || '';
    if (!first) return 'n';
    if (IMIONA_K.has(first)) return 'k';
    if (IMIONA_M.has(first) || PLEC_MESKIE_A.has(first)) return 'm';
    return 'n'; // nick lub nieznane imię
}
function plecObywatela() {
    const el = document.getElementById('citizen-name');
    return wykryjPlec(el ? el.value : state.citizenName);
}
// Podmienia formę w tekście komunikatu zależnie od tego, kto korzysta z aplikacji
function forma(text) {
    if (typeof text !== 'string') return text;
    const k = plecObywatela() === 'k';
    const pary = [['Obywatelu', 'Obywatelko'], ['OBYWATELU', 'OBYWATELKO'], ['obywatelu', 'obywatelko'],
        ['Myślałeś', 'Myślałaś'], ['zawstydziłeś', 'zawstydziłaś'], ['Przodownik pracy!', 'Przodownica pracy!'],
        ['Obywatel nie zamierza być gorszy', 'Obywatelka nie zamierza być gorsza'], ['Przyjąłem', 'Przyjęłam']];
    for (const [m, f] of pary) text = k ? text.split(m).join(f) : text.split(f).join(m);
    return text;
}
function odswiezForme() {
    const sq = document.getElementById('splash-quote'); if (sq) sq.innerText = forma('„Obywatelu, nie błądź myślami w chmurach, gdy na stanowisku czeka kolejka zadań!”');
    const si = document.getElementById('search-input'); if (si) si.placeholder = forma('Czego szukasz, obywatelu?');
    if (typeof renderQuote === 'function') renderQuote();
}

// ---------- EWIDENCJA (statystyki do sprawozdań) ----------
function bumpStat(day, dep, key, n) {
    if (!state.stats || typeof state.stats !== 'object') state.stats = {};
    if (!state.statsSince) state.statsSince = todayYmd();
    const s = state.stats[day] || (state.stats[day] = { done: 0, added: 0, dep: {} });
    s[key] = Math.max(0, (Number(s[key]) || 0) + n);
    if (key === 'done') { s.dep = s.dep || {}; const d = dep || 'ogolny'; s.dep[d] = Math.max(0, (Number(s.dep[d]) || 0) + n); }
}

// ---------- ZADANIA: KOLEJKA I POWTARZANIE ----------
function nextDueDate(fromYmd, repeat) {
    const d = parseYmd(fromYmd);
    const add = { daily: 1, weekly: 7 }[repeat];
    if (add) { d.setDate(d.getDate() + add); return ymd(d); }
    if (repeat === 'monthly') { const y = d.getFullYear(), m = d.getMonth() + 1; return ymd(new Date(y, m, Math.min(d.getDate(), daysInMonth(y, m)))); }
    return null;
}

// Zadania powtarzalne, którym minął termin, wracają do kolejki
function processRepeatingTasks() {
    if (!stateLoaded || !Array.isArray(state.tasks)) return;
    const today = todayYmd(); let changed = false;
    state.tasks.forEach(t => {
        if (t.done && t.repeat && t.repeat !== 'none' && t.nextDue && t.nextDue <= today) {
            t.done = false; t.stamp = null; t.doneAt = null; t.zaplacono = false; changed = true;
        }
    });
    if (changed) { saveState(); renderTasks(); renderKartki(); }
}

function addTask() {
    const i = document.getElementById('task-input'); if (!i || !i.value.trim()) return showAlert("Obywatelu! Pusty wniosek odrzucono.");
    const rs = document.getElementById('task-repeat'), repeat = rs && REPEAT_LABELS[rs.value] ? rs.value : 'none';
    const dep = state.activeDepartment || 'ogolny';
    let newId = Date.now(); while (state.tasks.some(t => t.id === newId)) newId++; // unikalny numer nawet przy szybkim dodawaniu
    state.tasks.push({ id: newId, text: i.value.trim(), done: false, stamp: null, stampRotation: 0, department: dep, repeat });
    bumpStat(todayYmd(), dep, 'added', 1);
    i.value = ''; if (rs) rs.value = 'none';
    saveState(); renderTasks(); renderKartki(); if (document.activeElement) document.activeElement.blur();
}

function toggleTask(id) {
    const t = state.tasks.find(x => x.id === id); if (!t) return;
    const today = todayYmd();
    if (!t.done) {
        t.done = true; t.doneAt = Date.now(); t.zaplacono = true; dodajGrosze(GR_ZADANIE);
        bumpStat(today, t.department, 'done', 1);
        if (t.repeat && t.repeat !== 'none') t.nextDue = nextDueDate(today, t.repeat);
        const sid = state.stampSelectionMode === 'random' ? stampDefinitions[Math.floor(Math.random() * stampDefinitions.length)].id : (state.selectedStampIds[Math.floor(Math.random() * state.selectedStampIds.length)] || 2);
        t.stamp = stampDefinitions.find(s => s.id === sid) || stampDefinitions[0];
        t.stampRotation = Math.floor(Math.random() * 20) - 10;
        playSound('stamp');
    } else {
        if (t.doneAt) bumpStat(ymd(new Date(t.doneAt)), t.department, 'done', -1);
        t.done = false; t.stamp = null; t.doneAt = null; t.nextDue = null;
        if (t.zaplacono) { t.zaplacono = false; dodajGrosze(-GR_ZADANIE); }
        revokeDailyCard();
    }
    checkDailyCard();
    saveState(); renderTasks(); renderKartki();
}

// KARTKA DZIENNA: 1 kartka za dzień, w którym wykonano WSZYSTKIE zadania (ze wszystkich wydziałów).
// Odznaczenie zadania tego samego dnia zabiera dzisiejszą kartkę.
function openTasksCount() { return (state.tasks || []).filter(t => !t.done).length; }
function doneTodayCount() { const s = (state.stats || {})[todayYmd()]; return s ? Number(s.done) || 0 : 0; }
function checkDailyCard() {
    if (!state.creditDays || typeof state.creditDays !== 'object') state.creditDays = {};
    const today = todayYmd();
    if (state.creditDays[today] || !(state.tasks || []).length || openTasksCount() > 0 || doneTodayCount() === 0) return;
    state.creditDays[today] = true; state.credits = credits() + 1; dodajGrosze(GR_DZIEN);
    setTimeout(() => showToast('WSZYSTKO WYKONANE! Dzisiejszy odcinek przydzielony i +50 gr premii do portfela.'), 400);
}
function revokeDailyCard() {
    const today = todayYmd();
    if (state.creditDays && state.creditDays[today]) { delete state.creditDays[today]; state.credits = Math.max(0, credits() - 1); dodajGrosze(-GR_DZIEN); showToast('Dzisiejszy odcinek cofnięty – w kolejce znów jest zadanie.'); }
}

function taskItemHtml(t, nr) {
    const id = Number(t.id);
    const rep = t.repeat && t.repeat !== 'none' && REPEAT_LABELS[t.repeat]
        ? `<span class="task-badge">↻ ${REPEAT_LABELS[t.repeat]}${t.done && t.nextDue ? ' • wraca ' + esc(fmtShort(t.nextDue)) : ''}</span>` : '';
    const handle = nr ? `<span class="drag-handle" title="Przeciągnij, aby zmienić miejsce w kolejce" aria-label="Przeciągnij">☰</span>` : `<span class="drag-handle-placeholder"></span>`;
    const nrLbl = nr ? `<span class="queue-nr">NR ${nr} W KOLEJCE</span>` : '';
    const stamp = t.done && t.stamp ? `<div class="stamp-container" style="transform: rotate(${Number(t.stampRotation) || 0}deg); right: 96px; position: absolute;"><div class="stamp-border shape-${safeId(t.stamp.shape)} col-${safeId(t.stamp.color)}"></div><div class="stamp-inner col-${safeId(t.stamp.color)}"><div class="stamp-icon">${trustedStampIcon(t.stamp.icon)}</div><div style="margin-top:2px;">${esc(t.stamp.text)}</div></div></div>` : '';
    return `<li data-id="${id}"${nr ? ' data-queue="1"' : ''} class="task-item flex items-center gap-2 p-2 border-b border-gray-500 bg-white/20 relative group hover:bg-white/40 transition min-h-[50px]">${handle}<input type="checkbox" ${t.done ? 'checked' : ''} onchange="toggleTask(${id})" class="w-5 h-5 accent-[#44403c] cursor-pointer z-10 shrink-0" aria-label="Wykonane"><div class="flex-1 min-w-0 z-10"><span class="font-mono text-sm block break-words ${t.done ? 'line-through opacity-50' : 'cursor-pointer'} selectable-text" onclick="startEditingTask(${id}, this)">${esc(t.text)}</span>${nrLbl || rep ? `<div class="flex flex-wrap gap-x-2 items-center mt-0.5">${nrLbl}${rep}</div>` : ''}</div>${stamp}<button onclick="openTaskOptions(${id})" class="task-more z-10" title="Opcje zadania" aria-label="Opcje zadania">⋯</button><button onclick="deleteTask(${id})" class="text-[#8c1c1c] font-bold px-2 py-1 z-10 border border-transparent hover:border-[#8c1c1c] hover:bg-red-100 active:border-[#8c1c1c] active:bg-red-100 transition uppercase text-xs shrink-0">USUŃ</button></li>`;
}

function renderTasks() {
    const l = document.getElementById('task-list'); if (!l) return;
    const dep = state.activeDepartment || 'ogolny';
    const all = (state.tasks || []).filter(t => (t.department || 'ogolny') === dep);
    if (all.length === 0) {
        l.innerHTML = '<div id="empty-tasks" class="absolute inset-0 flex items-center justify-center opacity-30 pointer-events-none"><span class="czysto-stamp">CZYSTO</span></div>';
    } else {
        // Najpierw kolejka (niewykonane, w ustalonej kolejności), na dole wykonane
        let html = ''; let nr = 0;
        all.filter(t => !t.done).forEach(t => { html += taskItemHtml(t, ++nr); });
        all.filter(t => t.done).forEach(t => { html += taskItemHtml(t, 0); });
        l.innerHTML = html;
    }
    updateTaskProgress();
}

function deleteTask(id) { state.tasks = state.tasks.filter(t => t.id !== id); checkDailyCard(); saveState(); renderTasks(); renderKartki(); }

// Zmiana kolejności: przeciąganie za uchwyt ☰ (palcem lub myszką)
function applyQueueOrder(orderedIds) {
    const dep = state.activeDepartment || 'ogolny';
    const isSlot = t => (t.department || 'ogolny') === dep && !t.done;
    const byId = new Map(state.tasks.map(t => [t.id, t]));
    const queue = orderedIds.map(id => byId.get(id)).filter(Boolean);
    let k = 0;
    state.tasks = state.tasks.map(t => isSlot(t) ? (queue[k++] || t) : t);
    saveState(); renderTasks();
}

function initTaskDrag() {
    const list = document.getElementById('task-list'); if (!list) return;
    list.addEventListener('pointerdown', e => {
        const h = e.target.closest('.drag-handle'); if (!h) return;
        const li = h.closest('li'); if (!li) return;
        e.preventDefault();
        // W trakcie ruchu zadanie przesuwa się tylko wizualnie (transform), a pozostałe płynnie
        // robią mu miejsce. Kolejność zapisujemy dopiero po puszczeniu palca.
        const pid = e.pointerId;
        const queue = [...list.querySelectorAll('li[data-queue]')];
        const from = queue.indexOf(li);
        const others = queue.filter(x => x !== li);
        const rects = queue.map(x => x.getBoundingClientRect());
        const slot = queue.length > 1 ? Math.abs(rects[1].top - rects[0].top) : rects[0].height;
        const mids = others.map(it => { const r = it.getBoundingClientRect(); return r.top + window.scrollY + r.height / 2; });
        const startY = e.clientY + window.scrollY;
        let target = from, lastY = e.clientY, scrollTimer = null, frame = 0;
        li.classList.add('dragging');
        others.forEach(it => { it.style.transition = 'transform 0.18s ease'; it.style.willChange = 'transform'; });
        const update = () => {
            frame = 0;
            const py = lastY + window.scrollY;
            li.style.transform = `translate3d(0, ${py - startY}px, 0)`;
            const t = mids.filter(m => m < py).length;
            if (t === target) return;
            target = t;
            others.forEach((it, k) => {
                const shift = (k >= target && k < from) ? slot : ((k >= from && k < target) ? -slot : 0);
                it.style.transform = shift ? `translate3d(0, ${shift}px, 0)` : '';
            });
        };
        const schedule = () => { if (!frame) frame = requestAnimationFrame(update); };
        const move = ev => {
            if (ev.pointerId !== pid) return;
            ev.preventDefault();
            lastY = ev.clientY; schedule();
            clearInterval(scrollTimer); scrollTimer = null;
            if (lastY < 60) scrollTimer = setInterval(() => { window.scrollBy(0, -10); schedule(); }, 16);
            else if (lastY > window.innerHeight - 60) scrollTimer = setInterval(() => { window.scrollBy(0, 10); schedule(); }, 16);
        };
        const finish = (ev, commit) => {
            if (ev.pointerId !== pid) return;
            clearInterval(scrollTimer); if (frame) cancelAnimationFrame(frame);
            window.removeEventListener('pointermove', move); window.removeEventListener('pointerup', onUp); window.removeEventListener('pointercancel', onCancel);
            if (commit) update();
            li.classList.remove('dragging'); li.style.transform = '';
            others.forEach(it => { it.style.transform = ''; it.style.transition = ''; it.style.willChange = ''; });
            if (!commit || target === from) return;
            const ids = others.map(x => Number(x.dataset.id)); ids.splice(target, 0, Number(li.dataset.id));
            applyQueueOrder(ids);
        };
        const onUp = ev => finish(ev, true), onCancel = ev => finish(ev, false);
        window.addEventListener('pointermove', move, { passive: false }); window.addEventListener('pointerup', onUp); window.addEventListener('pointercancel', onCancel);
    });
}

// Okno opcji zadania
let editingTaskId = null;
function openTaskOptions(id) {
    const t = state.tasks.find(x => x.id === id); if (!t) return;
    editingTaskId = id;
    document.getElementById('to-text').value = t.text;
    document.getElementById('to-repeat').value = REPEAT_LABELS[t.repeat] ? t.repeat : 'none';
    document.getElementById('to-dep').value = WYDZIALY[t.department] ? t.department : 'ogolny';
    const info = document.getElementById('to-info');
    if (info) info.innerText = t.done && t.nextDue ? `Zadanie wróci do kolejki: ${fmtShort(t.nextDue)}` : '';
    openModalUI('task-options-modal');
}
function saveTaskOptions() {
    const t = state.tasks.find(x => x.id === editingTaskId); if (!t) return closeModalUI('task-options-modal');
    const txt = document.getElementById('to-text').value.trim(); if (!txt) return showAlert("Obywatelu! Zadanie bez treści odrzucono.");
    const rep = document.getElementById('to-repeat').value, dep = document.getElementById('to-dep').value;
    t.text = txt;
    if ((t.repeat || 'none') !== rep) { t.repeat = REPEAT_LABELS[rep] ? rep : 'none'; t.nextDue = t.done && t.repeat !== 'none' ? nextDueDate(ymd(new Date(t.doneAt || Date.now())), t.repeat) : null; }
    if (WYDZIALY[dep]) t.department = dep;
    saveState(); renderTasks(); closeModalUI('task-options-modal');
}
function moveTaskToFront() {
    const i = state.tasks.findIndex(x => x.id === editingTaskId); if (i < 0) return;
    const [t] = state.tasks.splice(i, 1); state.tasks.unshift(t);
    saveState(); renderTasks(); closeModalUI('task-options-modal'); showToast('Zadanie przesunięte na początek kolejki.');
}

// ---------- KALENDARZ: wydzieranka z porą roku i dzisiejszą datą ----------
// w okienku dnia mieszczą się dwie krótkie linijki; pełna nazwa jest po stuknięciu w dzień
const SWIETA_KROTKO = { 'Święto Konstytucji 3 Maja': 'Konstytucja 3 Maja', 'Boże Narodzenie (I)': 'Boże Narodz.', 'Boże Narodzenie (II)': 'Boże Narodz.', 'Wniebowzięcie NMP / Wojsko Polskie': 'Wniebo\u00adwzięcie NMP', 'Poniedziałek Wielkanocny': 'Wielkanoc', 'Święto Niepodległości': 'Niepodle\u00adgłości', 'Wszystkich Świętych': 'Wszystkich Świętych', 'Światowy Dzień Zdr. Psych.': 'Zdrowia Psych.', 'Dzień Kosmonautyki': 'Kosmo\u00adnautyki', 'Dzień Programisty': 'Dzień Pro\u00adgramisty', 'Niedz. Handlowa': 'Handlowa' };
// zima XII–II, wiosna III–V, lato VI–VIII, jesień IX–XI; miejsce karteczki z liczbą dnia jest w każdej porze inne (w % obrazka)
const PORY_ROKU = { zima: [62.7, 4.5, 33], wiosna: [3.8, 3.6, 31.4], lato: [63.8, 3.6, 32.4], jesien: [65.4, 4.5, 31.6] };
const poraRoku = d => ['zima', 'zima', 'wiosna', 'wiosna', 'wiosna', 'lato', 'lato', 'lato', 'jesien', 'jesien', 'jesien', 'zima'][d.getMonth()];
const liczbaZPapieru = n => `<span class="kal-licz">${[...String(n)].map(c => `<img src="grafika/cyfra-${c}.webp" alt="">`).join('')}</span>`;
// Przybliżony wschód i zachód słońca dla Warszawy, w czasie lokalnym
function slonceWarszawa(d, lat = 52.23, lon = 21.01) {
    const rad = Math.PI / 180, N = Math.floor((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - new Date(d.getFullYear(), 0, 0)) / 864e5);
    const g = 2 * Math.PI / 365 * (N - 1 + 0.5);
    const eq = 229.18 * (0.000075 + 0.001868 * Math.cos(g) - 0.032077 * Math.sin(g) - 0.014615 * Math.cos(2 * g) - 0.040849 * Math.sin(2 * g));
    const dec = 0.006918 - 0.399912 * Math.cos(g) + 0.070257 * Math.sin(g) - 0.006758 * Math.cos(2 * g) + 0.000907 * Math.sin(2 * g) - 0.002697 * Math.cos(3 * g) + 0.00148 * Math.sin(3 * g);
    const ha = Math.acos(Math.cos(90.833 * rad) / (Math.cos(lat * rad) * Math.cos(dec)) - Math.tan(lat * rad) * Math.tan(dec)) / rad;
    const off = -new Date(d.getFullYear(), d.getMonth(), d.getDate(), 12).getTimezoneOffset();
    const f = m => { m = Math.round(m + off); return Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0'); };
    return [f(720 - 4 * (lon + ha) - eq), f(720 - 4 * (lon - ha) - eq)];
}
function najblizszeSwieto(d) {
    const dzis = new Date(d.getFullYear(), d.getMonth(), d.getDate());
    const lista = [];
    [d.getFullYear(), d.getFullYear() + 1].forEach(y => getHolidays(y).forEach(h => { if (!/^Niedz/.test(h.name)) lista.push({ name: h.name, dt: new Date(y, h.m - 1, h.d) }); }));
    return lista.filter(h => h.dt > dzis).sort((a, b) => a.dt - b.dt)[0] || null;
}
function renderZdzierak() {
    const ob = document.getElementById('kal-obraz'); if (!ob) return;
    const d = new Date(), y = d.getFullYear(), n = d.getDate(), p = poraRoku(d), [x, g, sz] = PORY_ROKU[p];
    ob.innerHTML = `<img class="kal-tlo" src="grafika/kal-${p}.webp" alt=""><div class="kal-kart" style="left:${x}%;top:${g}%;width:${sz}%">${liczbaZPapieru(n)}</div>`;
    const swieta = getHolidays(y).filter(h => h.d === n && h.m === d.getMonth() + 1), dzienRoku = Math.round((new Date(y, d.getMonth(), n) - new Date(y, 0, 1)) / 864e5) + 1;
    document.getElementById('kal-dzis').innerHTML = `<b>${esc(d.toLocaleDateString('pl-PL', { weekday: 'long' }))}</b>${esc(d.toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }))}`;
    const ev = (typeof getEventsForDate === 'function' ? getEventsForDate(n, d.getMonth() + 1, y) : []) || [], sl = slonceWarszawa(d), sw = najblizszeSwieto(d);
    const ile = sw ? Math.round((sw.dt - new Date(y, d.getMonth(), n)) / 864e5) : 0;
    const pole = (t, w, k = '') => `<p class="${k}"><small>${t}</small>${w}</p>`;
    document.getElementById('kal-info').innerHTML = pole('Wezwania dziś', ev.length ? `${ev.length}, ${esc(ev[0].text)}` : 'brak') + pole('Najbliższe święto', sw ? `${esc((SWIETA_KROTKO[sw.name] || sw.name).replaceAll('\u00ad', ''))}, ${ile === 1 ? 'jutro' : ile + ' dni'}` : 'brak')
        + pole('Wschód', sl[0]) + pole('Zachód', sl[1]) + `<p class="r">${swieta.length ? esc(swieta[0].name) + ' • ' : ''}${dzienRoku}. dzień roku</p>`;
}
// Kółko flamastrem wokół dzisiejszego dnia: co dzień inne – raz niedociągnięte, raz zachodzące, raz wyblakłe
// Kółko ołówkiem wokół dzisiejszego dnia – jak ołówek na kartce zaopatrzenia: szary grafit,
// drżąca kreska; co dzień inne zaokrąglone kółko (z zawinięciem, z haczykiem, podwójne, zachodzące)
const KAL_OLOWEK = [
    'M50 10 C80 8 94 33 88 55 C82 78 38 83 18 68 C2 55 10 20 40 13 C52 10 62 15 66 18',
    'M46 12 C76 6 96 28 90 52 C84 76 42 84 20 70 C2 58 6 24 36 14 C50 10 64 14 70 20 C74 24 72 28 68 26',
    'M58 9 C86 12 96 40 84 62 C70 84 26 82 12 60 C0 40 18 12 48 10 C74 8 90 30 82 54 C74 74 40 78 24 64',
    'M30 16 C52 2 90 12 90 44 C90 74 54 84 28 74 C6 64 4 30 26 18 C40 10 58 8 72 16'
]
function zakreslDzis() {
    const c = document.querySelector('#calendar-grid .calendar-cell.today'); if (!c) return;
    const stare = c.querySelector('.kal-marker'); if (stare) stare.remove();
    // dobrze wymieszane losowanie z daty, żeby sąsiednie dni nie były do siebie podobne
    const d = new Date(); let h = ((d.getFullYear() * 372 + d.getMonth() * 31 + d.getDate()) * 2654435761) >>> 0;
    const r = () => { h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0; h = Math.imul(h ^ (h >>> 13), 3266489909) >>> 0; h ^= h >>> 16; return (h >>> 0) / 4294967296; };
    const ksztalt = KAL_OLOWEK[Math.floor(r() * KAL_OLOWEK.length)];
    // rozmiar też co dzień inny: od małego, ciasnego kółka po duże, rozlane; do tego raz szersze, raz wyższe
    const obrot = (-25 + r() * 50).toFixed(1), skala = 0.74 + r() * 0.46, sx = (skala * (0.88 + r() * 0.24)).toFixed(2), sy = (skala * (0.88 + r() * 0.24)).toFixed(2), lustro = r() < 0.5 ? -1 : 1;
    const dx = (-4 + r() * 8).toFixed(1), dy = (-3 + r() * 6).toFixed(1);
    // nacisk ołówka: raz cienko i blado, raz grubo i mocno; czasem kreska słabnie pod koniec
    const grub = (2.6 + r() * 1.2).toFixed(2), krycie = (0.78 + r() * 0.17).toFixed(2), slabnie = (0.5 + r() * 0.25).toFixed(2);
    // dociągnięte do końca albo urwane trochę wcześniej
    const dlugosc = r() < 0.45 ? 100 : Math.round(74 + r() * 24);
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'kal-marker'); svg.setAttribute('viewBox', '0 0 100 88'); svg.setAttribute('aria-hidden', 'true');
    svg.innerHTML = `<defs><filter id="kal-olowek" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2" seed="${Math.floor(r() * 50)}" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="1.8"/></filter><linearGradient id="kal-nacisk" x1="${r() < 0.5 ? 0 : 1}" y1="0" x2="${r() < 0.5 ? 1 : 0}" y2="1"><stop offset="0" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="${slabnie}"/></linearGradient></defs>`
        + `<g transform="translate(${50 + Number(dx)} ${44 + Number(dy)}) rotate(${obrot}) scale(${(sx * lustro).toFixed(2)} ${sy}) translate(-50 -44)"><path d="${ksztalt}" pathLength="100" stroke-dasharray="${dlugosc} 200" fill="none" stroke="url(#kal-nacisk)" stroke-width="${grub}" stroke-linecap="round" stroke-linejoin="round" opacity="${krycie}" filter="url(#kal-olowek)"/></g>`;
    c.appendChild(svg);
}
if (typeof renderCalendar === 'function') {
    const _renderCalendar = renderCalendar;
    window.renderCalendar = function () { _renderCalendar.apply(this, arguments); zakreslDzis(); renderZdzierak(); };
}
// Stuknięcie w kartkę: kalendarz wraca do bieżącego miesiąca i pokazuje wezwania na dziś
function otworzDzisiaj() {
    const d = new Date();
    resetCalendarToToday();
    openEventModal(`${d.getDate()}-${d.getMonth() + 1}-${d.getFullYear()}`);
}

// ---------- PRZESUWANIE WYDZIAŁÓW PALCEM ----------
const KOLEJNOSC_WYDZIALOW = ['ogolny', 'domowy', 'sluzbowy'];
function initDeptSwipe() {
    const zone = document.getElementById('czyn-swipe-zone'); if (!zone) return;
    let sx = 0, sy = 0, active = false;
    zone.addEventListener('touchstart', e => {
        // nie przeszkadzamy w przeciąganiu ☰ i w pisaniu
        active = !e.target.closest('.drag-handle, input, select, textarea, [contenteditable="true"]') && e.touches.length === 1;
        if (active) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }
    }, { passive: true });
    zone.addEventListener('touchend', e => {
        if (!active) return; active = false;
        const t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
        if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
        const cur = KOLEJNOSC_WYDZIALOW.indexOf(state.activeDepartment || 'ogolny');
        const next = cur + (dx < 0 ? 1 : -1);
        if (next < 0 || next >= KOLEJNOSC_WYDZIALOW.length) return;
        switchDepartment(KOLEJNOSC_WYDZIALOW[next]);
        const l = document.getElementById('task-list');
        if (l) { l.classList.remove('slide-from-right', 'slide-from-left'); void l.offsetWidth; l.classList.add(dx < 0 ? 'slide-from-right' : 'slide-from-left'); }
    }, { passive: true });
}

// ---------- ZAMYKANIE OKIEN STUKNIĘCIEM OBOK ----------
// Stuknięcie w przyciemnione tło (poza oknem) zamyka okno - tak jak przycisk zamknięcia.
function initOverlayClose() {
    let downOn = null;
    document.addEventListener('pointerdown', e => { downOn = e.target; }, true);
    document.addEventListener('click', e => {
        const ov = e.target;
        // tylko gdy palec został przyłożony i podniesiony na samym tle (np. nie przy zaznaczaniu tekstu)
        if (!ov.classList || !ov.classList.contains('app-modal-overlay') || ov !== downOn) return;
        if (modalStack[modalStack.length - 1] !== ov.id) return;
        if (ov.id === 'confirm-modal') return resolveConfirm(false);
        if (ov.id === 'dt-modal') return closeDziennik();
        closeModalUI(ov.id);
    });
}

// ---------- KARTKI NA ZACHCIANKI ----------
const MIES_SKROT = ['STY', 'LUT', 'MAR', 'KWI', 'MAJ', 'CZE', 'LIP', 'SIE', 'WRZ', 'PAŹ', 'LIS', 'GRU'];
function renderKartki() {
    const now = new Date(), have = credits();
    const bal = document.getElementById('kartki-balance'); if (bal) bal.innerText = have;
    const mon = document.getElementById('kz-month'); if (mon) mon.innerText = `${MIESIACE[now.getMonth()]} ${now.getFullYear()}`;
    const own = document.getElementById('kz-owner'); if (own) own.innerText = (document.getElementById('citizen-name')?.value || state.citizenName || '').trim() || '................';

    // Odcinki na kartce (12 miejsc dookoła pola środkowego): najpierw zrealizowane w tym miesiącu,
    // potem ważne (do wykorzystania), reszta pusta. Przy ponad 12 ostatni odcinek pokazuje "+N".
    const slots = [...document.querySelectorAll('.kz-ticket .kz-cp')];
    if (slots.length) {
        const monthKey = ymd(now).slice(0, 7);
        const RZYM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
        const mies = `${RZYM[now.getMonth()]} ${String(now.getFullYear()).slice(2)}`;
        const used = Math.min((state.redemptions || []).filter(r => String(r.date || '').startsWith(monthKey)).length, 6);
        const wolne = slots.length - used;
        const active = have > wolne ? wolne - 1 : have, more = have - active;
        const kinds = [];
        for (let k = 0; k < used; k++) kinds.push('kz-used');
        for (let k = 0; k < active; k++) kinds.push('kz-active');
        if (more > 0) kinds.push('kz-more');
        while (kinds.length < slots.length) kinds.push('kz-empty');
        // Każda pieczątka "odbita" inaczej - wartości zależą od realizacji, więc przy odświeżeniu się nie zmieniają
        const realizacje = (state.redemptions || []).filter(r => String(r.date || '').startsWith(monthKey));
        const odbicie = seed => { let h = (Number(seed) || 1) >>> 0; const rnd = () => { h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0; h = Math.imul(h ^ (h >>> 13), 3266489909) >>> 0; h ^= h >>> 16; return (h >>> 0) / 4294967296; };
            const ct = () => (1 + rnd() * 5).toFixed(1) + '%';
            return `--ct1:${ct()};--ct2:${ct()};--ct3:${ct()};--ct4:${ct()};--ct5:${ct()};--ct6:${ct()};--ct7:${ct()};--ct8:${ct()};--st-rot:${(-34 + rnd() * 32).toFixed(1)}deg;--st-dx:${(-3 + rnd() * 6).toFixed(1)}px;--st-dy:${(-2 + rnd() * 4).toFixed(1)}px;--st-sc:${(0.9 + rnd() * 0.12).toFixed(2)};--st-op:${(0.48 + rnd() * 0.16).toFixed(2)};--st-mx:${Math.round(10 + rnd() * 80)}%;--st-my:${Math.round(10 + rnd() * 80)}%;--st-ang:${Math.round(rnd() * 360)}deg;--st-ang2:${Math.round(80 + rnd() * 30)}deg;--st-fade:${(0.35 + rnd() * 0.4).toFixed(2)}`; };
        slots.forEach((el, k) => {
            const kind = kinds[k];
            el.className = 'kz-cp ' + (kind === 'kz-more' ? 'kz-active' : kind);
            el.style.cssText = kind === 'kz-used' ? odbicie((realizacje[k] && realizacje[k].id) || (k + 1) * 7919) : '';
            el.innerHTML = kind === 'kz-more'
                ? `<div class="kz-cp-in"><b>Odcinki</b><span>+${more}</span><span>${mies}</span></div>`
                : `<div class="kz-cp-in"><b>Odcinek</b><span>1 szt.</span><span>${mies}</span></div>`;
        });
    }

    const st = document.getElementById('kartki-today');
    if (st) {
        const open = openTasksCount();
        if (state.creditDays && state.creditDays[todayYmd()]) { st.innerText = '✓ Dzisiejszy odcinek przydzielony!'; st.className = 'kz-today ok'; }
        else if (!(state.tasks || []).length) { st.innerText = 'Dziś: brak zadań w kolejce – dodaj plan na dziś.'; st.className = 'kz-today info'; }
        else if (open > 0) { st.innerText = `Dziś: do odcinka zostało ${open} ${open === 1 ? 'zadanie' : (open < 5 ? 'zadania' : 'zadań')}.`; st.className = 'kz-today todo'; }
        else { st.innerText = 'Dziś: odhacz choć jedno zadanie, żeby dostać odcinek.'; st.className = 'kz-today info'; }
    }

    const list = document.getElementById('kartki-rewards');
    if (list) {
        const rewards = Array.isArray(state.rewards) ? state.rewards : [];
        list.innerHTML = rewards.length === 0
            ? '<li><span class="kz-name" style="font-weight:normal;font-style:italic;font-size:10px;color:#44403c">Brak towaru w asortymencie. Dopisz pierwszy poniżej.</span></li>'
            : rewards.map(r => `<li><span class="kz-name">${esc(r.name)}</span><button onclick="redeemReward(${Number(r.id)})" class="kz-btn" ${have >= 1 ? '' : 'disabled'}>Realizuj</button><button onclick="deleteReward(${Number(r.id)})" class="kz-del" aria-label="Usuń towar">✕</button></li>`).join('');
    }
    // "Zrealizowano" pokazuje tylko bieżący miesiąc - z nowym miesiącem lista sama się czyści
    const hist = document.getElementById('kartki-history');
    if (hist) {
        const mk = ymd(now).slice(0, 7);
        const red = (Array.isArray(state.redemptions) ? state.redemptions : []).filter(x => String(x.date || '').startsWith(mk));
        const hl = document.getElementById('kz-hist-label'); if (hl) hl.innerText = `Zrealizowano – ${MIESIACE[now.getMonth()]}`;
        hist.innerHTML = red.length ? red.slice(0, 6).map(x => `<li>${esc(fmtShort(x.date))} – ${esc(x.name)}</li>`).join('') + (red.length > 6 ? `<li>…i ${red.length - 6} więcej</li>` : '') : '<li style="font-style:italic">W tym miesiącu jeszcze nic.</li>';
    }
}
function addReward() {
    const n = document.getElementById('reward-name');
    const name = n.value.trim();
    if (!name) return showAlert("Obywatelu! Wpisz nazwę towaru.");
    if (!Array.isArray(state.rewards)) state.rewards = [];
    state.rewards.push({ id: Date.now(), name: name.substring(0, 60), cost: 1 });
    n.value = ''; if (document.activeElement) document.activeElement.blur();
    saveState(); renderKartki();
}
function deleteReward(id) {
    showConfirm("Wycofać ten towar z asortymentu?", () => { state.rewards = (state.rewards || []).filter(r => r.id !== id); saveState(); renderKartki(); });
}
// Każdy towar kosztuje 1 odcinek
function redeemReward(id) {
    const r = (state.rewards || []).find(x => x.id === id); if (!r) return;
    if (credits() < 1) return showAlert("Brak ważnych odcinków!\n\nOdcinek dostajesz za każdy dzień, w którym wykonasz wszystkie zadania. Do roboty!");
    showConfirm(`Zrealizować 1 odcinek na: ${r.name}?`, () => {
        state.credits = credits() - 1;
        if (!Array.isArray(state.redemptions)) state.redemptions = [];
        state.redemptions.unshift({ id: Date.now(), name: r.name, cost: 1, date: todayYmd() });
        state.redemptions = state.redemptions.slice(0, 200);
        saveState(); renderKartki(); playSound('stamp');
        showAlert(`TOWAR WYDANY!\n\n„${r.name}” – zasłużone, obywatelu!`);
    });
}

// ---------- SPRAWOZDANIE Z WYKONANIA PLANU ----------
function periodRange(kind) {
    const now = new Date(), y = now.getFullYear(), m = now.getMonth(), q = Math.floor(m / 3);
    const ROM = ['I', 'II', 'III', 'IV'];
    switch (kind) {
        case 'm': return { start: new Date(y, m, 1), end: new Date(y, m + 1, 1), label: `${MIESIACE[m]} ${y}` };
        case 'pm': { const s = new Date(y, m - 1, 1); return { start: s, end: new Date(y, m, 1), label: `${MIESIACE[s.getMonth()]} ${s.getFullYear()}` }; }
        case 'pq': { const s = new Date(y, q * 3 - 3, 1); return { start: s, end: new Date(y, q * 3, 1), label: `${ROM[Math.floor(s.getMonth() / 3)]} kwartał ${s.getFullYear()}` }; }
        case 'y': return { start: new Date(y, 0, 1), end: new Date(y + 1, 0, 1), label: `Rok ${y}` };
        default: return { start: new Date(y, q * 3, 1), end: new Date(y, q * 3 + 3, 1), label: `${ROM[q]} kwartał ${y}` };
    }
}
function openRaport() { const s = document.getElementById('raport-period'); if (s && !s.value) s.value = 'q'; renderRaport(); openModalUI('report-modal'); }
function renderRaport() {
    const doc = document.getElementById('report-doc'); if (!doc) return;
    const kind = (document.getElementById('raport-period') || {}).value || 'q';
    const { start, end, label } = periodRange(kind);
    const inRange = ms => Number.isFinite(ms) && ms >= start.getTime() && ms < end.getTime();
    let done = 0, added = 0; const byDep = {}; let best = null;
    for (const day in (state.stats || {})) {
        const d = parseYmd(day); if (isNaN(d) || !inRange(d.getTime())) continue;
        const s = state.stats[day] || {};
        const dn = Number(s.done) || 0; done += dn; added += Number(s.added) || 0;
        for (const k in (s.dep || {})) byDep[k] = (byDep[k] || 0) + (Number(s.dep[k]) || 0);
        if (dn > 0 && (!best || dn > best.n)) best = { day, n: dn };
    }
    const goals = (state.plans || []).filter(p => inRange(Number(p.completedAt)));
    const notes = (state.notes || []).filter(n => inRange(Number(n.id))).length;
    const reports = (state.reports || []).filter(r => inRange(Number(r.id))).length;
    const spent = (state.redemptions || []).filter(r => { const d = parseYmd(r.date); return !isNaN(d) && inRange(d.getTime()); });
    const norm = added > 0 ? Math.round(done / added * 100) : (done > 0 ? 100 : 0);
    const rating = norm >= 90 ? ['PRZODOWNIK PRACY', ''] : norm >= 60 ? ['WZOROWY OBYWATEL', ''] : norm >= 30 ? ['WYMAGA NADZORU', ''] : ['WYMAGA REEDUKACJI', ''];
    const depRows = Object.keys(WYDZIALY).map(k => `<tr><td>Wydział ${WYDZIALY[k]}</td><td class="text-right font-bold">${byDep[k] || 0}</td></tr>`).join('');
    const name = (document.getElementById('citizen-name')?.value || state.citizenName || 'OBYWATEL(KA)').trim();
    doc.innerHTML = `
        <div class="text-[9px] uppercase tracking-widest text-gray-700 flex justify-between"><span>Ministerstwo Administracji Publicznej</span><span>Egz. nr 1</span></div>
        <h3 class="font-['Oswald'] text-xl sm:text-2xl text-[#8c1c1c] uppercase mt-2 leading-tight">Sprawozdanie z wykonania planu</h3>
        <div class="text-xs font-bold uppercase border-b-2 border-double border-black pb-2 mb-3">Okres: ${esc(label)} • Obywatel(ka): ${esc(name)}</div>
        <table class="w-full text-xs font-mono report-table">
            <tr><td>Zadania przyjęte do realizacji</td><td class="text-right font-bold">${added}</td></tr>
            <tr><td>Zadania wykonane</td><td class="text-right font-bold">${done}</td></tr>
            ${depRows}
            <tr><td>Wykonanie normy</td><td class="text-right font-bold">${norm}%</td></tr>
            <tr><td>Najlepszy dzień</td><td class="text-right font-bold">${best ? esc(fmtShort(best.day)) + ' (' + best.n + ')' : '—'}</td></tr>
            <tr><td>Cele długoterminowe osiągnięte</td><td class="text-right font-bold">${goals.length}</td></tr>
            <tr><td>Notatki złożone do akt</td><td class="text-right font-bold">${notes}</td></tr>
            <tr><td>Raporty samokrytyki</td><td class="text-right font-bold">${reports}</td></tr>
            <tr><td>Dni z kompletem zadań (zdobyte odcinki)</td><td class="text-right font-bold">${Object.keys(state.creditDays || {}).filter(d => { const x = parseYmd(d); return !isNaN(x) && inRange(x.getTime()); }).length}</td></tr>
            <tr><td>Odcinki zrealizowane na zachcianki</td><td class="text-right font-bold">${spent.length}</td></tr>
        </table>
        ${goals.length ? `<div class="text-[10px] mt-2"><span class="font-bold uppercase">Osiągnięte cele:</span> ${goals.map(g => esc(g.text)).join(', ')}</div>` : ''}
        <div class="relative h-24 mt-3"><div class="report-stamp ${rating[1]}">${rating[0]}</div></div>
        <div class="text-[9px] italic text-gray-700 border-t border-gray-500 pt-1">Ewidencja prowadzona od: ${state.statsSince ? esc(fmtShort(state.statsSince) + '.' + state.statsSince.slice(0, 4)) : 'dziś'}. Sporządzono: ${fmtLong(new Date())}.</div>`;
}
function downloadRaport() {
    const doc = document.getElementById('report-doc'); if (!doc || typeof html2canvas === 'undefined') return showAlert("Aparat fotograficzny niedostępny (brak internetu?).");
    html2canvas(doc, { scale: 2, backgroundColor: '#f5eedc' }).then(c => { const a = document.createElement('a'); a.download = `Sprawozdanie_PRL_${todayYmd()}.png`; a.href = c.toDataURL('image/png'); a.click(); }).catch(() => showAlert("Błąd aparatu."));
}

// ---------- WYSZUKIWARKA WSZYSTKIEGO ----------
function openSearch() {
    const i = document.getElementById('search-input'); if (i) i.value = '';
    renderSearch(); openModalUI('search-modal');
    setTimeout(() => { if (i) i.focus(); }, 60);
}
function hl(text, term) {
    const safe = esc(text); if (!term) return safe;
    const re = new RegExp(esc(term).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi');
    return safe.replace(re, m => `<mark>${m}</mark>`);
}
function snippet(text, term) {
    const t = String(text || '').replace(/\s+/g, ' ').trim(); const i = t.toLowerCase().indexOf(term);
    if (i < 0) return t.substring(0, 80);
    const s = Math.max(0, i - 30); return (s > 0 ? '…' : '') + t.substring(s, i + term.length + 50) + (i + term.length + 50 < t.length ? '…' : '');
}
function renderSearch() {
    const box = document.getElementById('search-results'); if (!box) return;
    const term = (document.getElementById('search-input')?.value || '').toLowerCase().trim();
    if (term.length < 2) { box.innerHTML = '<p class="text-xs italic text-gray-600 p-2">Wpisz co najmniej 2 litery. Przeszukam zadania, notatki, kalendarz, cele, samokrytykę i kartki.</p>'; return; }
    const has = v => String(v || '').toLowerCase().includes(term);
    const groups = [];
    const tasks = (state.tasks || []).filter(t => has(t.text)).slice(0, 20).map(t => ({ kind: 'task', id: t.id, title: t.text, sub: `Wydział ${WYDZIALY[t.department] || 'Ogólny'}${t.done ? ' • wykonane' : ''}` }));
    if (tasks.length) groups.push(['Czyn społeczny', tasks]);
    const notes = (state.notes || []).map(n => ({ n, txt: plainText(n.content) })).filter(x => has(x.n.title) || has(x.n.tags) || has(x.txt)).slice(0, 20)
        .map(x => ({ kind: 'note', id: x.n.id, title: x.n.title || 'Dokument bez tytułu', sub: snippet(has(x.txt) ? x.txt : (x.n.tags || ''), term) }));
    if (notes.length) groups.push(['Notatnik archiwalny', notes]);
    const evs = [];
    for (const k in (state.events || {})) { if (!isDateKey(k) || !Array.isArray(state.events[k])) continue; state.events[k].forEach(e => { if (has(e.text)) { const [d, m, y] = k.split('-').map(Number); evs.push({ kind: 'event', key: k, title: e.text, sub: `${d} ${MIESIACE_DOPELNIACZ[m - 1]} ${y}${e.recurrence && e.recurrence !== 'none' ? ' (cykl)' : ''}` }); } }); }
    if (evs.length) groups.push(['Kalendarz', evs.slice(0, 20)]);
    const plans = (state.plans || []).filter(p => has(p.text)).map(p => ({ kind: 'plan', id: p.id, title: p.text, sub: `${p.currentValue} / ${p.targetValue} ${p.unit}` }));
    if (plans.length) groups.push(['Plan długoterminowy', plans]);
    const reps = (state.reports || []).filter(r => has(r.subject) || has(r.desc) || has(r.reason) || has(r.fix)).slice(0, 20).map(r => ({ kind: 'report', id: r.id, title: r.desc || r.subject, sub: `${r.date} • ${r.subject}` }));
    if (reps.length) groups.push(['Archiwum przewinień', reps]);
    const rew = (state.rewards || []).filter(r => has(r.name)).map(r => ({ kind: 'reward', id: r.id, title: r.name, sub: `${r.cost} kart.` }));
    if (rew.length) groups.push(['Kartki na zachcianki', rew]);
    if (!groups.length) { box.innerHTML = '<p class="text-xs font-bold text-center p-4">Brak wyników. Akta milczą.</p>'; return; }
    box.innerHTML = groups.map(([name, items]) => `<div class="mb-3"><div class="text-[10px] font-bold uppercase bg-[#292524] text-[#dcd0c0] px-2 py-1">${name} (${items.length})</div><ul>${items.map(it => `<li class="search-hit" data-kind="${it.kind}" data-id="${it.id != null ? Number(it.id) : ''}" data-key="${it.key ? esc(it.key) : ''}"><div class="font-bold text-xs break-words">${hl(it.title, term)}</div><div class="text-[10px] text-gray-700 break-words">${hl(it.sub, term)}</div></li>`).join('')}</ul></div>`).join('');
}
function initSearch() {
    const box = document.getElementById('search-results'); if (!box) return;
    box.addEventListener('click', e => {
        const li = e.target.closest('.search-hit'); if (!li) return;
        const kind = li.dataset.kind, id = Number(li.dataset.id), key = li.dataset.key;
        closeModalThen('search-modal', () => goToSearchHit(kind, id, key));
    });
}
function flash(el) { if (!el) return; el.scrollIntoView({ behavior: 'smooth', block: 'center' }); el.classList.add('flash-hit'); setTimeout(() => el.classList.remove('flash-hit'), 2200); }
function goToSearchHit(kind, id, key) {
    const widok = { task: 'dzis', event: 'kalendarz', plan: 'cele', report: 'samokrytyka', reward: 'kartka' }[kind];
    if (widok) wbUstaw(widok);
    if (kind === 'task') { const t = state.tasks.find(x => x.id === id); if (!t) return; if ((t.department || 'ogolny') !== state.activeDepartment) switchDepartment(t.department || 'ogolny'); setTimeout(() => flash(document.querySelector(`#task-list li[data-id="${id}"]`)), 50); }
    else if (kind === 'note') viewNoteInternal(id);
    else if (kind === 'event' && isDateKey(key)) { const [d, m, y] = key.split('-').map(Number); state.viewDate = new Date(y, m - 1, d); renderCalendar(); flash(document.getElementById('calendar-swipe-zone')); setTimeout(() => openEventModal(key), 300); }
    else if (kind === 'plan') openEditGoalModal(id);
    else if (kind === 'report') flash(document.getElementById('sc-history-list'));
    else if (kind === 'reward') flash(document.getElementById('kartki-section'));
}

// ---------- TRYB NOCNY (GODZINA MILICYJNA) ----------
function nightSetting() { const m = state.settings && state.settings.night; return ['auto', 'on', 'off'].includes(m) ? m : 'auto'; }
function isCurfewHour() { const h = new Date().getHours(); return h >= 22 || h < 6; }
function applyNightMode() {
    const mode = nightSetting(), on = mode === 'on' || (mode === 'auto' && isCurfewHour());
    document.body.classList.toggle('night-mode', on);
    const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.setAttribute('content', on ? '#0d0d0d' : '#262626');
    const b = document.getElementById('night-toggle'); if (b) b.innerText = (on ? '☾\uFE0E' : '☀\uFE0E') + ' Noc: ' + (mode === 'auto' ? 'auto' : (mode === 'on' ? 'wł.' : 'wył.'));
    // Komunikat o godzinie milicyjnej - raz na noc
    const splash = document.getElementById('splash-screen'), splashGone = !splash || splash.style.display === 'none';
    if (on && mode === 'auto' && splashGone && stateLoaded) {
        const d = new Date(); if (d.getHours() < 6) d.setDate(d.getDate() - 1);
        const nightKey = ymd(d);
        if (state.lastCurfew !== nightKey) { state.lastCurfew = nightKey; saveState(); showToast('☾\uFE0E GODZINA MILICYJNA! Obywatelu, cisza nocna obowiązuje. Ekran przyciemniono.'); }
    }
}
function cycleNightMode() {
    const next = { auto: 'on', on: 'off', off: 'auto' }[nightSetting()];
    state.settings = { ...(state.settings || {}), night: next };
    saveState(); applyNightMode();
    showToast(next === 'auto' ? 'Tryb nocny: automatycznie (22:00–6:00)' : (next === 'on' ? 'Tryb nocny: zawsze włączony' : 'Tryb nocny: wyłączony'));
}

// ---------- DZIENNIK TELEWIZYJNY ----------
const NAGLOWKI_DT = [
    "Huta im. Lenina przekroczyła plan o 112%. Obywatel nie zamierza być gorszy.",
    "W sklepie na rogu rzucili papier toaletowy. Kolejka ustawiła się przed świtem.",
    "Brygada z Wydziału Domowego zameldowała: zmywanie naczyń przebiegło zgodnie z harmonogramem.",
    "Rzecznik prasowy kuchni dementuje plotki o braku kawy. Kawa jest, tylko się schowała.",
    "Komisja ds. Odkurzania zebrała się na posiedzeniu nadzwyczajnym. Kurz nie stawił się na wezwanie.",
    "Ogłoszono nowy plan pięcioletni. Pierwsze zadanie: wstać z kanapy.",
    "Pralka automatyczna „Frania” bije rekordy popularności wśród przodowników pracy.",
    "Naukowcy potwierdzili: lista zadań nie wykona się sama. Badania trwają.",
    "Z Moskwy donoszą o udanym starcie rakiety. Z kuchni – o udanym starcie czajnika.",
    "Kolejarze apelują: nie spóźniajmy się z zadaniami bardziej niż pociąg relacji Warszawa–Gdynia.",
    "Spółdzielnia Ucho donosi: plotka o wolnym weekendzie okazała się nieprawdziwa.",
    "Gazetka ścienna zaktualizowana. Na pierwszej stronie – wzorowo wykonane zadania z wczoraj.",
    "Mróz nie straszny! Przodownicy pracy rozgrzewają się wykonywaniem norm.",
    "Delegacja z Bułgarii przywiozła dżem. Wydział Zaopatrzenia w gotowości.",
    "Pogoda na jutro: zachmurzenie umiarkowane, motywacja – wysoka."
];
function dtComment(n) {
    if (n === 0) return "Towarzysze z wydziału porządkowego są zaniepokojeni.";
    if (n <= 2) return "Skromnie, ale naprzód!";
    if (n <= 5) return "Norma wykonana. Gratulacje od Komitetu!";
    return "Przodownik pracy! Wyróżnienie w gazetce ściennej.";
}
// okno: samo przy pierwszym uruchomieniu w danym dniu, potem z przycisku na stronie Dziś
function openDziennik() {
    const now = new Date(), today = todayYmd();
    const y = new Date(now); y.setDate(y.getDate() - 1);
    const yStats = (state.stats || {})[ymd(y)], yDone = yStats ? Number(yStats.done) || 0 : null;
    const evs = getEventsForDate(now.getDate(), now.getMonth() + 1, now.getFullYear());
    const hols = getHolidays(now.getFullYear()).filter(h => h.d === now.getDate() && h.m === now.getMonth() + 1);
    const open = (state.tasks || []).filter(t => !t.done);
    const perDep = Object.keys(WYDZIALY).map(k => [k, open.filter(t => (t.department || 'ogolny') === k).length]).filter(x => x[1] > 0);
    const goal = (state.plans || []).filter(p => p.targetValue > 0 && p.currentValue < p.targetValue).sort((a, b) => b.currentValue / b.targetValue - a.currentValue / a.targetValue)[0];
    const weekday = now.toLocaleDateString('pl-PL', { weekday: 'long' });
    const poz = [];
    if (hols.length) poz.push(['swieto', 'Święto', hols.map(h => esc(h.name)).join(' • ')]);
    poz.push(['wez', 'Wezwania', evs.length ? evs.map(e => esc(e.text)).join(' • ') : 'brak – rzadka chwila spokoju']);
    poz.push(['czyn', 'Czyn społeczny', open.length ? `${open.length} zad.: ${perDep.map(([k, n]) => WYDZIALY[k].toLowerCase() + ' ' + n).join(', ')}` : 'kolejka pusta. Czysto!']);
    if (yDone !== null) poz.push(['wcz', 'Wczoraj', `wykonano ${yDone} zad.`]);
    if (goal) { const pr = Math.floor(goal.currentValue / goal.targetValue * 100); poz.push(['plan', 'Plan', `„${esc(goal.text)}” <span class="dz-pasek"><i style="width:${pr}%"></i></span> ${pr}%`]); }
    poz.push(['kart', 'Kartki', `na koncie <span class="dz-odc">${credits()}</span>`]);
    let pol;
    if (evs.length) pol = `Dziś najważniejsze: ${esc(evs[0].text)}. Pamiętaj o tym, Obywatelu!`;
    else if (open.length) pol = `Na dobry początek: „${esc(open[0].text)}”.`;
    else if (goal) pol = `Krok w stronę planu „${esc(goal.text)}”.`;
    else pol = 'Dziś bez wezwań i zadań. Odpoczynek też jest w planie.';
    const html = `<div class="dz-lista">${poz.map(([k, t, txt], i) => `<div class="dz-poz ${k}" style="animation-delay:${(i * 0.12).toFixed(2)}s"><span class="tag">${t}</span><div class="tx">${txt}</div></div>`).join('')}</div>`
        + `<div class="dz-polecamy"><b>Polecamy</b>${pol}</div>`;
    const dat = document.getElementById('dz-data'); if (dat) dat.textContent = `${weekday}, ${String(now.getDate()).padStart(2, '0')}.${String(now.getMonth() + 1).padStart(2, '0')}.${now.getFullYear()}`;
    const przy = document.getElementById('dz-przyjete'); if (przy) przy.textContent = forma('Przyjąłem');
    const c = document.getElementById('dt-content'); if (c) c.innerHTML = forma(html);
    document.querySelectorAll('.dz-kas .szp').forEach(e => { e.style.animation = 'none'; void e.offsetWidth; e.style.animation = ''; });
    openModalUI('dt-modal');
    if (state.lastDT !== today) { state.lastDT = today; saveState(); }
}
function closeDziennik() { closeModalThen('dt-modal', () => maybeBackupReminder()); }

// ---------- KOPIE ZAPASOWE ----------
const SNAP_PREFIX = 'snap_', SNAP_KEEP = 5;
function idbReq(req) { return new Promise((res, rej) => { req.onsuccess = () => res(req.result); req.onerror = () => rej(req.error); }); }
async function dailySnapshot() {
    if (!stateLoaded) return;
    try {
        const db = await initDB();
        const keys = (await idbReq(db.transaction('appState', 'readonly').objectStore('appState').getAllKeys())).filter(k => String(k).startsWith(SNAP_PREFIX)).sort();
        const key = SNAP_PREFIX + todayYmd();
        const store = db.transaction('appState', 'readwrite').objectStore('appState');
        if (!keys.includes(key)) { await idbReq(store.put(JSON.parse(JSON.stringify(state)), key)); keys.push(key); keys.sort(); }
        const extra = keys.slice(0, Math.max(0, keys.length - SNAP_KEEP));
        if (extra.length) { const st = db.transaction('appState', 'readwrite').objectStore('appState'); for (const k of extra) await idbReq(st.delete(k)); }
    } catch (e) { console.warn('Kopia dzienna nieudana:', e); }
    renderBackupInfo();
}
async function openBackups() {
    const list = document.getElementById('backups-list'); if (!list) return;
    list.innerHTML = '<li class="text-xs italic">Przeszukuję szuflady...</li>';
    openModalUI('backups-modal');
    try {
        const db = await initDB(); const st = db.transaction('appState', 'readonly').objectStore('appState');
        const keys = (await idbReq(st.getAllKeys())).filter(k => String(k).startsWith(SNAP_PREFIX)).sort().reverse();
        if (!keys.length) { list.innerHTML = '<li class="text-xs italic">Brak kopii. Pierwsza powstanie przy kolejnym uruchomieniu.</li>'; return; }
        const rows = [];
        for (const k of keys) { const s = await idbReq(db.transaction('appState', 'readonly').objectStore('appState').get(k)); rows.push({ k, s }); }
        list.innerHTML = rows.map(({ k, s }) => { const day = k.slice(SNAP_PREFIX.length); return `<li class="flex items-center gap-2 border border-gray-400 bg-white/50 p-2"><div class="flex-1 text-left"><div class="font-bold text-xs">${esc(fmtShort(day))}.${esc(day.slice(0, 4))}</div><div class="text-[10px] text-gray-700">zadania: ${(s && s.tasks || []).length} • notatki: ${(s && s.notes || []).length} • kartki: ${Number(s && s.credits) || 0}</div></div><button data-snap="${esc(k)}" class="snap-restore text-[10px] font-bold uppercase px-2 py-2 bg-[#44403c] text-white">Przywróć</button></li>`; }).join('');
    } catch (e) { list.innerHTML = '<li class="text-xs">Nie udało się odczytać kopii.</li>'; }
}
function initBackups() {
    const list = document.getElementById('backups-list'); if (!list) return;
    list.addEventListener('click', e => {
        const b = e.target.closest('.snap-restore'); if (!b) return;
        const key = b.dataset.snap, day = key.slice(SNAP_PREFIX.length);
        showConfirm(`Przywrócić akta z dnia ${fmtShort(day)}.${day.slice(0, 4)}?\n\nObecny stan zostanie zastąpiony (dzisiejsza kopia zostaje w szufladzie).`, async () => {
            try {
                const db = await initDB(); const snap = await idbReq(db.transaction('appState', 'readonly').objectStore('appState').get(key));
                if (!snap) return showAlert("Kopia zniknęła z szuflady.");
                await saveToDB(snap); location.reload();
            } catch (err) { showAlert("Nie udało się przywrócić kopii."); }
        });
    });
}
function backupFile() {
    const blob = new Blob([JSON.stringify(state)], { type: 'application/json' });
    return new File([blob], `PRL_Akta_${todayYmd().replace(/-/g, '')}.json`, { type: 'application/json' });
}
function markExported() { state.lastExport = Date.now(); saveState(); renderBackupInfo(); }
function exportData() {
    if (document.activeElement) document.activeElement.blur();
    const f = backupFile(), url = URL.createObjectURL(f), link = document.createElement('a');
    link.href = url; link.download = f.name; document.body.appendChild(link); link.click(); document.body.removeChild(link); URL.revokeObjectURL(url);
    markExported(); showAlert("Pobrano plik z kopią akt!\n\nSchowaj go w bezpiecznym miejscu (np. Dysk Google lub e-mail do siebie).");
}
function canShareBackup() { try { return !!(navigator.canShare && navigator.canShare({ files: [backupFile()] })); } catch (e) { return false; } }
async function shareBackup() {
    if (!canShareBackup()) return exportData();
    try { await navigator.share({ files: [backupFile()], title: 'Kopia akt P.R.L' }); markExported(); }
    catch (e) { if (e && e.name !== 'AbortError') exportData(); }
}
function renderBackupInfo() {
    const el = document.getElementById('backup-info'); if (!el) return;
    const days = state.lastExport ? Math.floor((Date.now() - Number(state.lastExport)) / 864e5) : null;
    el.innerText = days === null ? 'Nie zdeponowano jeszcze żadnej kopii poza telefonem.' : (days === 0 ? 'Ostatnia kopia poza telefonem: dziś.' : `Ostatnia kopia poza telefonem: ${days} dni temu.`);
    el.classList.toggle('text-[#8c1c1c]', days === null || days >= 7);
    const sb = document.getElementById('btn-share-backup'); if (sb) sb.classList.toggle('hidden', !canShareBackup());
}
function isYmd(x) { return /^\d{4}-\d{2}-\d{2}$/.test(String(x || '')); }
function maybeBackupReminder() {
    if (!stateLoaded) return;
    const hasData = (state.tasks || []).length + (state.notes || []).length + (state.plans || []).length > 0;
    const days = state.lastExport ? Math.floor((Date.now() - Number(state.lastExport)) / 864e5) : Infinity;
    const today = todayYmd();
    // Raz w miesiącu: gdy od ostatniej kopii poza telefonem minęło 30 dni i od ostatniego przypomnienia też.
    const odPrzyp = isYmd(state.lastBackupReminder) ? Math.floor((new Date(today + 'T12:00:00') - new Date(state.lastBackupReminder + 'T12:00:00')) / 864e5) : Infinity;
    if (!hasData || days < 30 || odPrzyp < 30) return;
    state.lastBackupReminder = today; saveState();
    showChoice(`OBYWATELU! ${days === Infinity ? 'Akta nie mają jeszcze żadnej kopii poza telefonem.' : `Od ostatniej kopii akt minął miesiąc (${days} dni).`}\n\nJeśli telefon zginie lub się zepsuje, akta przepadną. Zdeponuj kopię w bezpiecznym miejscu, na przykład wyślij ją sobie mailem albo zapisz na Dysku.`, 'Przypomnij za miesiąc', () => {}, canShareBackup() ? 'Wyślij kopię' : 'Pobierz kopię', () => { canShareBackup() ? shareBackup() : exportData(); });
}

// ---------- START ----------
// Wywoływane z init() w index.html, po wczytaniu akt
function prlAfterInit() {
    // Szkic samokrytyki wraca do formularza
    const sc = state.selfCriticism || {};
    const s = document.getElementById('sc-subject'); if (s && sc.subject && [...s.options].some(o => o.value === sc.subject)) s.value = sc.subject;
    [['sc-desc', 'desc'], ['sc-reason', 'reason'], ['sc-fix', 'fix']].forEach(([id, k]) => { const el = document.getElementById(id); if (el && typeof sc[k] === 'string') el.value = sc[k]; });
    if (!state.kartkiV2) { state.kartkiV2 = true; state.credits = 0; state.creditDays = {}; (state.tasks || []).forEach(t => { delete t.creditLock; }); }
    (state.tasks || []).forEach(t => { if (t.repeat === '2d' || t.repeat === '3d') t.repeat = 'daily'; });
    if (!Array.isArray(state.rewards)) state.rewards = [];
    if (!Array.isArray(state.redemptions)) state.redemptions = [];
    // Porządki: wpisy o realizacji starsze niż 13 miesięcy są usuwane (sprawozdanie roczne ich nie potrzebuje)
    const granica = new Date(); granica.setMonth(granica.getMonth() - 13); const gr = ymd(granica);
    state.redemptions = state.redemptions.filter(r => String(r.date || '') >= gr);
    renderKartki(); renderBackupInfo(); applyNightMode(); odswiezForme(); renderZdzierak();
    const cn = document.getElementById('citizen-name'); if (cn) cn.addEventListener('input', () => { const o = document.getElementById('kz-owner'); if (o) o.innerText = cn.value.trim() || '................'; odswiezForme(); });
    initTaskDrag(); initSearch(); initBackups(); initDeptSwipe(); initOverlayClose();
    const rn = document.getElementById('reward-name'); if (rn) rn.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.keyCode === 13) { ev.preventDefault(); addReward(); } });
    const tr = document.getElementById('task-repeat'); if (tr) tr.addEventListener('change', () => { if (document.activeElement) document.activeElement.blur(); });
}
// ---------- PORTFEL (złotówki do gazety) ----------
// Kwoty trzymane w groszach. +20 gr za każde wykonane zadanie, +50 gr premii za cały wykonany dzień.
// Niewydane pieniądze przechodzą na kolejne dni.
const GR_ZADANIE = 20, GR_DZIEN = 50, GR_ARTYKUL = 100, GAZETA_DARMOWE = 2;
function portfel() { const g = Number(state.portfel); return Number.isFinite(g) && g > 0 ? Math.floor(g) : 0; }
function dodajGrosze(g) { state.portfel = Math.max(0, portfel() + g); renderPortfel(); }
function zl(g) { return (g / 100).toFixed(2).replace('.', ',') + ' zł'; }
function renderPortfel() { document.querySelectorAll('.gz-saldo').forEach(el => el.textContent = zl(portfel())); }

// ---------- GAZETA "PRZEGLĄD PORANNY" ----------
// w aplikacji na telefonie strona leży w pamięci, a gazeta przychodzi z sieci
const GAZETA_ADRES = (window.PRL_SIEC || './') + 'gazeta/';
// Drukarnia (GitHub Actions) codziennie zapisuje gazeta/dzis.json. Dwa pierwsze artykuły są za darmo,
// każdy następny kosztuje 1 zł z portfela. Pełny tekst czyta się na stronie źródła.
let gazetaWydanie = null, gazetaIdx = 0;
function gazetaStan() {
    if (!state.gazeta || typeof state.gazeta !== 'object') state.gazeta = {};
    if (!state.gazeta.kupione || typeof state.gazeta.kupione !== 'object') state.gazeta.kupione = {};
    if (!state.gazeta.przeczytane || typeof state.gazeta.przeczytane !== 'object') state.gazeta.przeczytane = {};
    return state.gazeta;
}
function poprawneWydanie(w) {
    return w && typeof w === 'object' && /^\d{4}-\d{2}-\d{2}$/.test(String(w.data)) && Array.isArray(w.artykuly)
        ? { data: w.data, artykuly: w.artykuly.filter(a => a && typeof a.tytul === 'string' && safeUrl(a.link)).slice(0, 12) } : null;
}
// Drukarnia trzyma kilka wydań (także jutrzejsze, drukowane z wyprzedzeniem) – bierzemy
// najnowsze, które już obowiązuje. Starszy plik dzis.json zostaje jako zapas.
function wydanieNaDzis(lista) {
    const dzis = todayYmd();
    return (lista || []).map(poprawneWydanie).filter(w => w && w.data <= dzis).sort((x, y) => y.data.localeCompare(x.data))[0] || null;
}
async function pobierzGazete() {
    const g = gazetaStan();
    try {
        const r = await fetch(GAZETA_ADRES + 'wydania.json?t=' + Date.now(), { cache: 'no-store' });
        if (!r.ok) throw new Error('HTTP ' + r.status);
        const j = await r.json();
        if (j && Array.isArray(j.wydania)) g.wydania = j.wydania.map(poprawneWydanie).filter(Boolean).slice(0, 4);
    } catch (e) {
        try {
            const r = await fetch(GAZETA_ADRES + 'dzis.json?t=' + Date.now(), { cache: 'no-store' });
            if (r.ok) { const w = poprawneWydanie(await r.json()); if (w) g.ostatnie = w; }
        } catch (e2) { /* bez sieci – zostają zapisane wydania */ }
    }
    const w = wydanieNaDzis([...(g.wydania || []), g.ostatnie]);
    if (w) g.ostatnie = w;
    saveState(); renderGazetaSkrot();
    return w;
}
async function openGazeta() {
    const g0 = gazetaStan();
    gazetaWydanie = wydanieNaDzis([...(g0.wydania || []), g0.ostatnie]);
    gazetaIdx = 0; initGazetaSwipe(); renderGazeta(); wbPokaz('gazeta'); navUstal();
    const w = await pobierzGazete();
    if (w && (!gazetaWydanie || w.data !== gazetaWydanie.data || w.artykuly.length !== gazetaWydanie.artykuly.length)) { gazetaWydanie = w; gazetaIdx = 0; renderGazeta(); }
}
function artykulPrzeczytany(a) { return !!(a && gazetaStan().przeczytane[a.id]); }
function artykulDostepny(a, i) { return i < GAZETA_DARMOWE || !!gazetaStan().kupione[a.id]; }
function gazetaNr(data) { const d = new Date(data + 'T12:00:00'); return Math.round((d - new Date(d.getFullYear(), 0, 1)) / 864e5) + 1; }
// artykuły przychodzą bez zdjęć, więc drukarnia dobiera rycinę do tematu
const GAZETA_RYCINY = [['kosmos', /kosmo|planet|gwiazd|galakt|satelit|orbit|astro|księżyc|marsj|teleskop|rakiet/i], ['archeologia', /archeolog|wykopalis|starożytn|grobow|osad[aęy]|neolit|epoki brązu|cmentarzysk/i], ['jedzenie', /jedzen|diet|żywno|kuchni|chleb|piernik|przypraw|potraw|smak|obżar|przejedz|owoc|warzyw|kaw[aęy]|herbat/i], ['zdrowie', /zdrow|chorob|lek(?:i|ów|arz|arst|arz)|pacjent|nowotw|rak(?:a|iem|u)?\b|szczep|wirus|bakter|serc|medyc|zakaże|sen\b|snu\b|organizm/i], ['zwierzeta', /zwierz|ptak|ryb[aęy]|owad|pszcz|wilk|niedźw|żubr|nietoper|ssak|gatun|koty|kot[aów]*\b|ps(?:y|ów|a)\b/i], ['rosliny', /roślin|drzew|las(?:y|ów|u|ach)|grzyb|kwiat|nasion|upraw|rolni|gleb/i], ['pogoda', /pogod|klimat|temperatur|susz|powod|lodow|morz|bałty|rzek|atmosfer|smog|powietrz|zim[aęy]\b/i], ['technika', /robot|sztuczn|algorytm|komputer|technolog|bater|energi|silnik|dron|inżynier|materiał|druk 3d/i], ['fizyka', /fizy|atom|kwant|cząst|laser|matematy|foton|cern|nobel/i], ['historia', /histor|wiek[uów]|średniow|język|książ|literat|powstan|wojn|król|zabyt|muze|archiw|kultur/i], ['ludzie', /psycholog|społecz|ludzi|człowiek|dzieci|nastolat|emocj|relacj|zachowa|szef|prac[aęuy]|bliski|rodzin|badan[iy]/i]];
const gazetaRycina = a => { const t = a.tytul + ' ', w = t + (a.wstep || ''); return ((GAZETA_RYCINY.find(r => r[1].test(t)) || GAZETA_RYCINY.find(r => r[1].test(w))) || ['nauka'])[0]; };
function gazetaDo(i) { const k = i - gazetaIdx; if (k) { gazetaStrona(k); const g = document.querySelector('#gz-tresc .gz-gazeta'); if (g) g.scrollIntoView({ block: 'nearest' }); } }
function renderGazeta() {
    renderPortfel();
    const box = document.getElementById('gz-tresc'), pager = document.getElementById('gz-pager'); if (!box) return;
    const w = gazetaWydanie;
    if (!w || !w.artykuly.length) {
        box.innerHTML = `<div class="gz-pusta">Pierwsze wydanie jeszcze w drukarni.<br>Gazeta przychodzi codziennie rano.</div>`;
        if (pager) pager.innerHTML = ''; return;
    }
    gazetaIdx = Math.max(0, Math.min(gazetaIdx, w.artykuly.length - 1));
    const a = w.artykuly[gazetaIdx], dostep = artykulDostepny(a, gazetaIdx), kupiony = !!gazetaStan().kupione[a.id], przecz = artykulPrzeczytany(a);
    const d = new Date(w.data + 'T12:00:00');
    const dzienTyg = d.toLocaleDateString('pl-PL', { weekday: 'long' }).toUpperCase();
    const stara = w.data !== todayYmd() ? `<div class="gz-stare">Wydanie z ${esc(fmtShort(w.data))} – dzisiejsze jeszcze w drukarni</div>` : '';
    const jezyk = a.jezyk === 'en' ? ' • po angielsku' : '';
    const wstep = a.wstep ? esc(a.wstep.replace(/([a-ząćęłńóśźż][.!?])(?=[A-ZĄĆĘŁŃÓŚŹŻ])/g, '$1 ')) : 'Pełny tekst na stronie źródła.', tytul = a.tytul.replace(/^([\p{L} ]{3,24})\/ /u, '$1: ');
    // pierwsze zdanie nad ryciną, reszta pod nią
    const zd = wstep.match(/^[\s\S]{40,190}?[a-ząćęłńóśźż”"][.!?](?=\s+[A-ZĄĆĘŁŃÓŚŹŻ„"])/), pocz = zd ? zd[0] : wstep, dalej = zd ? wstep.slice(zd[0].length).trim() : '';
    const rok = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'][d.getFullYear() - 2026] || String(d.getFullYear()), zad = state.tasks || [], zrob = zad.filter(t => t.done).length;
    const inne = w.artykuly.map((x, i) => [x, i]).filter(x => x[1] !== gazetaIdx).slice(0, 2), wielkosc = tytul.length > 95 ? ' s3' : tytul.length > 60 ? ' s2' : '';
    box.innerHTML = `${stara}<div class="gz-gazeta${dostep ? '' : ' zamknieta'}${przecz ? ' przeczytany' : ''}">
        <div class="gz-tresc-g">
          <div class="gz-tytul">PRZEGLĄD PORANNY</div>
          <div class="gz-gora"><span>ROK ${rok} • NR ${gazetaNr(w.data)}</span><span>${esc(dzienTyg)}, ${d.getDate()} ${MIESIACE_DOPELNIACZ[d.getMonth()].toUpperCase()} ${d.getFullYear()}</span><span>CENA 1 ZŁ</span></div>
          <h3 class="gz-naglowek${wielkosc}">${esc(tytul)}</h3>
          <div class="gz-linia"><span>Artykuł ${gazetaIdx + 1} z ${w.artykuly.length}${gazetaIdx < GAZETA_DARMOWE ? ', bezpłatny' : ''}${jezyk}</span></div>
          <div class="gz-kol"><div class="gz-lead"><p>${pocz}</p><img class="gz-ryc" src="grafika/gaz-${gazetaRycina(a)}.png" alt="" width="520" height="354"><small>Rys. redakcja</small>${dalej ? `<p>${dalej}</p>` : ''}</div>
            <div class="gz-bok"><div class="gz-has"><i>HASŁO DNIA</i>${esc(forma(quotes[gazetaNr(w.data) % quotes.length]))}</div>
              <div class="gz-ram"><b>PLAN DNIA</b>wykonano<strong>${zrob} z ${zad.length}</strong>zadań</div>
              ${inne.length ? `<div class="gz-ram"><b>W NUMERZE</b>${inne.map(([x, i]) => `<button onclick="gazetaDo(${i})">${esc(x.tytul.length > 46 ? x.tytul.slice(0, 44).replace(/\s\S*$/, '') + '…' : x.tytul)}${artykulDostepny(x, i) ? '' : ' <u>1 zł</u>'}</button>`).join('')}</div>` : ''}</div></div>
          <div class="gz-stopka"><span>Źródło: ${esc(a.zrodlo || '')}</span>${dostep ? `<button class="gz-btn${przecz ? ' jasny' : ''}" onclick="czytajArtykul()">${przecz ? 'Czytaj ponownie' : 'Czytaj całość'}</button>` : ''}</div>
          ${kupiony ? `<div class="gz-stempel">ZAPŁACONO<small>1,00 ZŁ</small></div>` : ''}
          ${przecz ? '<div class="gz-ucho"></div>' : ''}
        </div>
        ${dostep ? '' : `<div class="gz-paragon-wrap"><i class="gz-tasma t1"></i><i class="gz-tasma t2"></i><div class="gz-paragon" id="gz-paragon">
            <div class="pg-h">KIOSK<br>NIP 000-00-00-${String(gazetaNr(w.data)).padStart(3, '0')}</div>
            <div class="pg-l"><span>Przegląd Poranny</span><span>art. ${gazetaIdx + 1}/${w.artykuly.length}</span></div>
            <div class="pg-l wybl"><span>1 szt. x 1,00</span><span>1,00</span></div>
            <div class="pg-r"><span>RAZEM PLN</span><span>1,00</span></div>
            <div class="pg-f">DZIĘKUJEMY • ZAPRASZAMY</div></div></div>
          <div class="gz-zaplata"><button class="gz-btn" onclick="kupArtykul()" ${portfel() < GR_ARTYKUL ? 'disabled' : ''}>Ureguluj rachunek</button>
            ${portfel() < GR_ARTYKUL ? `<div class="b">${forma('Za mało w portfelu, Obywatelu. Wykonaj czyn społeczny.')}</div>` : ''}</div>`}
      </div>`;
    if (pager) pager.innerHTML = `<button class="gz-str" onclick="gazetaStrona(-1)" ${gazetaIdx === 0 ? 'disabled' : ''} aria-label="Poprzedni artykuł">&lt;</button>`
        + w.artykuly.map((x, i) => `<span class="gz-kropka${i === gazetaIdx ? ' akt' : ''}${artykulDostepny(x, i) ? '' : ' platny'}${artykulPrzeczytany(x) ? ' przecz' : ''}"></span>`).join('')
        + `<button class="gz-str" onclick="gazetaStrona(1)" ${gazetaIdx === w.artykuly.length - 1 ? 'disabled' : ''} aria-label="Następny artykuł">&gt;</button>`;
}
// krzyżówka wystająca spod gazety; hasła zmieniają się co dzień, to tylko ozdoba
const GAZETA_HASLA = [['PLAN', 'CZAS'], ['ŻUREK', 'OBIAD'], ['PRACA', 'DOM'], ['NORMA', 'PIEC'], ['HERBATA', 'RANO'], ['SOBOTA', 'SPACER'], ['SYRENA', 'KIOSK']];
function gazetaKrzyzowka(nr) {
    const [h1, h2] = GAZETA_HASLA[nr % GAZETA_HASLA.length], b = 13.8, lit = {}, k1 = 0, k2 = 9 + nr % 3; let kr = '', cz = '', tx = '';
    [...h1].forEach((z, i) => { lit['1,' + (k1 + i)] = z; }); [...h2].forEach((z, i) => { lit['2,' + (k2 + i)] = z; });
    const pelne = new Set([`1,${k1 + h1.length}`, `2,${k2 - 1}`, `2,${k2 + h2.length}`, '0,3', '0,9', '0,15', '1,18', '2,4', '2,20', '0,20']);
    for (let w = 0; w < 3; w++) for (let q = 0; q < 22; q++) {
        const k = w + ',' + q, p = `M${(1 + q * b).toFixed(1)} ${(1 + w * b).toFixed(1)}h${b}v${b}h-${b}z`; if (pelne.has(k) && !lit[k]) cz += p; else kr += p;
        if (lit[k]) tx += `<text x="${(8 + q * b).toFixed(1)}" y="${(12.3 + w * b).toFixed(1)}">${lit[k]}</text>`;
    }
    return `<svg class="gs-krzyz" viewBox="0 0 305.6 43.4"><path d="${kr}"/><path class="cz" d="${cz}"/>${tx}</svg>`;
}
function renderGazetaSkrot() {
    const el = document.getElementById('gazeta-skrot'); if (!el) return;
    const g0 = gazetaStan(), w = wydanieNaDzis([...(g0.wydania || []), g0.ostatnie]);
    const d = w ? new Date(w.data + 'T12:00:00') : new Date();
    const data = `${d.getDate()} ${MIESIACE_DOPELNIACZ[d.getMonth()]} ${d.getFullYear()}`;
    let nag, info;
    if (w && w.artykuly.length) {
        const platne = w.artykuly.filter((a, i) => !artykulDostepny(a, i)).length, przecz = w.artykuly.filter(artykulPrzeczytany).length;
        nag = esc((w.artykuly.find((x, i) => artykulDostepny(x, i) && !artykulPrzeczytany(x)) || w.artykuly.find(x => !artykulPrzeczytany(x)) || w.artykuly[0]).tytul);
        info = (przecz === w.artykuly.length ? 'Wszystko przeczytane' : przecz ? `Przeczytane ${przecz} z ${w.artykuly.length}${platne ? ` • ${platne} do kupienia` : ''}` : `Dziś ${w.artykuly.length} ${w.artykuly.length === 1 ? 'artykuł' : w.artykuly.length < 5 ? 'artykuły' : 'artykułów'} • ${Math.min(GAZETA_DARMOWE, w.artykuly.length)} ${w.artykuly.length === 1 ? 'bezpłatny' : 'bezpłatne'}${platne ? ` • ${platne} do kupienia` : ''}`)
            + `${w.data !== todayYmd() ? ' • wydanie z ' + esc(fmtShort(w.data)) : ''}`;
    } else { nag = 'Pierwsze wydanie jeszcze w drukarni'; info = 'Gazeta przychodzi codziennie rano'; }
    const wszystko = w && w.artykuly.length && w.artykuly.every(artykulPrzeczytany);
    const a1 = w && w.artykuly.length ? w.artykuly.find((x, i) => artykulDostepny(x, i) && !artykulPrzeczytany(x)) || w.artykuly.find(x => !artykulPrzeczytany(x)) || w.artykuly[0] : null;
    if (a1) nag = esc(a1.tytul.replace(/^([\p{L} ]{3,24})\/ /u, '$1: '));
    // drobny druk w łamach to wstępy z ostatnich wydań, wystarczy go zawsze na trzy kolumny
    let druk = [w, ...(g0.wydania || [])].filter(Boolean).flatMap(x => x.artykuly.map(a => a.wstep || '')).join(' ').replace(/\s+/g, ' ').trim() || 'Gazeta przychodzi codziennie rano, prosto z drukarni. Pierwsze wydanie jest już składane.';
    while (druk.length < 1300) druk += ' ' + druk;
    const lam = [0, 330, 660].map(k => `<p>${esc(druk.slice(k ? druk.indexOf(' ', k) + 1 : 0, k + 620))}</p>`).join('');
    const nr = gazetaNr(w ? w.data : todayYmd()), rok = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'][d.getFullYear() - 2026] || String(d.getFullYear()), dl = nag.length;
    el.innerHTML = `<div class="gs-gazeta${wszystko ? ' gs-czytana' : ''}"><div class="gs-kartka gs-spod" aria-hidden="true">${gazetaKrzyzowka(nr)}</div><div class="gs-kartka"></div><div class="gs-kartka"></div>
        <div class="gs-przod"><div class="gs-tytul">PRZEGLĄD PORANNY</div><div class="gs-gora"><span>ROK ${rok} • NR ${nr}</span><span>${esc(data.toUpperCase())}</span><span>CENA 1 ZŁ</span></div>
          <div class="gs-kol"><div><h3 class="gs-nag${dl > 125 ? ' s3' : dl > 85 ? ' s2' : ''}">${nag}</h3><svg class="gs-kreska" viewBox="0 0 190 9" preserveAspectRatio="none" aria-hidden="true"><path d="M2 5.500Q80 1 188 2.500Q116 3.500 56 8"/></svg></div>
            <div class="gs-ryc"><img src="grafika/gaz-${a1 ? gazetaRycina(a1) : 'technika'}.png" alt=""><small>Rys. redakcja</small></div></div>
          <div class="gs-lam" aria-hidden="true">${lam}</div></div>
        ${wszystko ? `<svg class="gs-rog" viewBox="0 0 35 35" aria-hidden="true"><defs><linearGradient id="gs-rg" x1="1" y1="0" x2="0" y2="1"><stop offset=".48" stop-color="#8f7d5b"/><stop offset=".62" stop-color="#d3c6a6"/><stop offset="1" stop-color="#efe6d0"/></linearGradient></defs><path d="M-2.500 2L34 38H4Q-3 38 -3 31Z" fill="#28190a" opacity=".22"/><path d="M-1.200 1L34.500 36.500H5.500Q-1.500 36.500 -1.500 29.500Z" fill="#28190a" opacity=".28"/><path d="M0 0L35 35H7Q0 35 0 28Z" fill="url(#gs-rg)" stroke="#8d7b58" stroke-width=".6"/></svg>` : ''}</div>
        <div class="gs-dol"><span class="gs-portfel"><img src="moneta-1zl.png" alt=""><span>Portfel: <b class="gz-saldo">${zl(portfel())}</b><small>${info}</small></span></span><span class="gz-btn">Czytaj gazetę</span></div>`;
}
function gazetaStrona(k) {
    const w = gazetaWydanie; if (!w || !w.artykuly.length) return;
    const nowy = Math.max(0, Math.min(w.artykuly.length - 1, gazetaIdx + k));
    if (nowy === gazetaIdx) { const g = document.querySelector('#gz-tresc .gz-gazeta'); if (g) { g.classList.remove('gz-opor'); void g.offsetWidth; g.classList.add('gz-opor'); } return; }
    gazetaIdx = nowy; renderGazeta();
    const g = document.querySelector('#gz-tresc .gz-gazeta'); if (g) g.classList.add(k > 0 ? 'gz-z-prawej' : 'gz-z-lewej');
}
// Przesuwanie palcem po gazecie: w lewo – następny artykuł, w prawo – poprzedni
function initGazetaSwipe() {
    const el = document.getElementById('gz-tresc'); if (!el || el.dataset.swipe) return; el.dataset.swipe = '1';
    let x0 = null, y0 = 0, t0 = 0;
    el.addEventListener('touchstart', e => { if (e.touches.length !== 1) { x0 = null; return; } x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; t0 = Date.now(); }, { passive: true });
    el.addEventListener('touchend', e => {
        if (x0 === null) return; const t = e.changedTouches[0], dx = t.clientX - x0, dy = t.clientY - y0; x0 = null;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5 && Date.now() - t0 < 800) gazetaStrona(dx < 0 ? 1 : -1);
    }, { passive: true });
}
function kupArtykul() {
    const w = gazetaWydanie; if (!w) return; const a = w.artykuly[gazetaIdx]; if (!a || artykulDostepny(a, gazetaIdx)) return;
    if (portfel() < GR_ARTYKUL) return renderGazeta();
    dodajGrosze(-GR_ARTYKUL);
    const g = gazetaStan();
    if (g.kupioneData !== w.data) { g.kupione = {}; g.kupioneData = w.data; }
    g.kupione[a.id] = true; saveState(); playSound('stamp');
    // pieczątka „Zapłacono” na paragonie, potem paragon odpada
    const pg = document.getElementById('gz-paragon'), btn = document.querySelector('.gz-zaplata .gz-btn');
    if (btn) btn.disabled = true;
    if (pg) { pg.insertAdjacentHTML('beforeend', '<div class="gz-stempel">ZAPŁACONO<small>1,00 ZŁ</small></div>'); setTimeout(() => { renderGazeta(); renderGazetaSkrot(); }, 800); }
    else { renderGazeta(); renderGazetaSkrot(); }
}
function czytajArtykul() {
    const w = gazetaWydanie; if (!w) return; const a = w.artykuly[gazetaIdx]; if (!a || !artykulDostepny(a, gazetaIdx)) return;
    const u = safeUrl(a.link); if (u) window.open(u, '_blank', 'noopener');
    const g = gazetaStan();
    if (!g.przeczytane[a.id]) {
        g.przeczytane[a.id] = todayYmd();
        // trzymamy tylko ostatnie wpisy, żeby akta nie puchły
        const klucze = Object.keys(g.przeczytane); if (klucze.length > 200) klucze.sort((x, y) => String(g.przeczytane[x]).localeCompare(String(g.przeczytane[y]))).slice(0, klucze.length - 200).forEach(k => delete g.przeczytane[k]);
        saveState(); setTimeout(() => { renderGazeta(); renderGazetaSkrot(); }, 300);
    }
}
// Wywoływane po ustawieniu stateLoaded w init()
// Wydział Zaopatrzenia przeniesiony do Kuchni: zakupy trafiają na listę zakupów, a powtarzane zadania do Wydziału Domowego
function przeniesZaopatrzenie() {
    const stare = (state.tasks || []).filter(t => t.department === 'zaopatrzenie');
    if (state.activeDepartment === 'zaopatrzenie') state.activeDepartment = 'ogolny';
    if (stare.length && typeof kStan === 'function') {
        const lista = kStan().zakupy;
        stare.forEach(t => {
            if (t.repeat && t.repeat !== 'none') { t.department = 'domowy'; return; }
            if (!lista.some(z => z.t.toLowerCase() === String(t.text).toLowerCase())) lista.push({ t: String(t.text), kup: !!t.done });
        });
        state.tasks = state.tasks.filter(t => t.department !== 'zaopatrzenie');
        saveState();
    }
    updateDepartmentTabsUI(state.activeDepartment || 'ogolny'); renderTasks();
}
function prlAfterLoad() {
    przeniesZaopatrzenie();
    processRepeatingTasks(); dailySnapshot(); renderPortfel(); renderGazetaSkrot(); pobierzGazete();
    let ostatniDzien = todayYmd();
    const tik = () => { processRepeatingTasks(); applyNightMode(); if (todayYmd() !== ostatniDzien) { ostatniDzien = todayYmd(); renderKartki(); renderZdzierak(); renderCalendar(); pobierzGazete(); } };
    setInterval(tik, 60000);
    document.addEventListener('visibilitychange', () => { if (!document.hidden) tik(); });
}
// Wywoływane po kliknięciu PRZYSTĄP DO PRACY (po zniknięciu ekranu startowego)
function prlAfterEnter() {
    applyNightMode();
    if (stateLoaded && state.lastDT !== todayYmd()) openDziennik(); else maybeBackupReminder();
}

// ===== WIDOKI: pasek boczny (komputer) / szuflada (telefon) i nagłówek aplikacji =====
const WB_IKONY = {
    dzis: '<path d="M4 10l8-6 8 6v10H4z"/><path d="M10 20v-6h4v6"/>',
    dyscyplina: '<rect x="6" y="3" width="12" height="18" rx="1"/><path d="M9 7h6M9 11h6M9 15h3"/>',
    kuchnia: '<path d="M5 11h14v6a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z"/><path d="M3 11h18M9 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4"/>',
    kalendarz: '<rect x="4" y="5" width="16" height="15" rx="1"/><path d="M4 9h16M8 3v4M16 3v4"/>',
    kartka: '<rect x="4" y="6" width="16" height="12" rx="1"/><path d="M10 6v12" stroke-dasharray="2 2"/>',
    gazeta: '<rect x="4" y="5" width="16" height="14" rx="1"/><path d="M7 9h10M7 12h10M7 15h6"/>',
    tablica: '<rect x="4" y="4" width="16" height="16" rx="1"/><circle cx="9" cy="9" r="1.2"/><path d="M8 14h8M8 17h5"/>',
    akta: '<path d="M4 6h6l2 2h8v11H4z"/>',
    cele: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>',
    samokrytyka: '<path d="M6 4h12v16H6z"/><path d="M9 9l2 2 4-4"/>',
    pieczatki: '<path d="M10.2 11.5c0-2-1.7-2.9-1.7-5a3.5 3.5 0 0 1 7 0c0 2.1-1.7 3-1.7 5"/><path d="M5 17v-2.2a3.3 3.3 0 0 1 3.3-3.3h7.4a3.3 3.3 0 0 1 3.3 3.3V17z"/><path d="M4 20.5h16"/>',
    kopie: '<path d="M7 4h10v16H7z"/><path d="M10 8h4M10 12h4"/><path d="M4 7v13h10"/>',
    szukaj: '<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',
    noc: '<path d="M15 4a8 8 0 1 0 5 12A7 7 0 0 1 15 4z"/>',
    menu: '<path d="M4 7h16M4 12h16M4 17h16"/>',
    plus: '<path d="M12 5v14M5 12h14"/>'
};
const wbIk = (n, s = 18) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${WB_IKONY[n]}</svg>`;
// widoki na stronie (data-w); trzecia pozycja to własny sposób otwarcia
const WB_MENU = [
    ['Na co dzień', [['dzis', 'Dziś'], ['dyscyplina', 'Dyscyplina'], ['kuchnia', 'Kuchnia'], ['kalendarz', 'Kalendarz'], ['kartka', 'Kartka zaopatrzenia']]],
    ['Do czytania', [['gazeta', 'Przegląd Poranny', () => openGazeta()]]],
    ['Biuro', [['akta', 'Notatnik archiwalny', () => { wbPokaz('dzis'); openModalUI('archive-fullscreen'); }], ['cele', 'Plan długoterminowy'], ['samokrytyka', 'Samokrytyka'], ['pieczatki', 'Pieczątki']]],
    ['Ustawienia', [['kopie', 'Kopie zapasowe']]]
];
const WB_POZ = WB_MENU.flatMap(g => g[1]);
const WB_NAZWY = Object.fromEntries(WB_POZ.map(([k, n]) => [k, n]));
let wbWidok = 'dzis';
function wbData() {
    try { return new Date().toLocaleDateString('pl-PL', { weekday: 'long', day: 'numeric', month: 'long' }); } catch (e) { return ''; }
}
function wbZaznacz() {
    const akt = modalStack.includes('archive-fullscreen') ? 'akta' : wbWidok;
    document.querySelectorAll('.wb-it[data-k]').forEach(b => b.classList.toggle('akt', b.dataset.k === akt));
}
// samo pokazanie widoku; krok "wstecz" dokłada navUstal()
function wbPokaz(w) {
    if (!WB_NAZWY[w] || w === 'akta') w = 'dzis';
    wbWidok = w;
    document.body.dataset.widok = w;
    document.querySelectorAll('[data-w]').forEach(el => el.classList.toggle('wb-pokaz', el.dataset.w.split(' ').includes(w)));
    document.querySelectorAll('#uklad > div').forEach(k => k.classList.toggle('wb-pusta', !k.querySelector('.wb-pokaz')));
    wbZaznacz();
    const t = document.getElementById('wb-tyt'); if (t) t.innerHTML = `<b>${WB_NAZWY[w]}</b><span>${wbData()}</span>`;
    window.scrollTo({ top: 0 });
    // kalendarz i wykres liczą rozmiary dopiero, gdy są widoczne
    if (w === 'kalendarz') { try { renderCalendar(); } catch (e) {} }
    if (w === 'dyscyplina' || w === 'kuchnia') { try { if (typeof modulyRender === 'function') modulyRender(); } catch (e) {} }
    if (w === 'cele') { try { renderPlans(); } catch (e) {} }
}
// przejście do działu (z menu, z wyszukiwarki, z przycisku)
function wbUstaw(w) {
    if (modalStack.includes('archive-fullscreen')) exitArchive();
    document.body.classList.remove('wb-otwarte');
    const poz = WB_POZ.find(x => x[0] === w);
    if (poz && poz[2]) poz[2](); else wbPokaz(w);
    navUstal();
}
function wbSzuflada(otworz) { document.body.classList.toggle('wb-otwarte', otworz); navUstal(); }
function wbStart() {
    if (document.querySelector('.wb-side')) return;
    const side = document.createElement('nav');
    side.className = 'wb-side'; side.setAttribute('aria-label', 'Działy aplikacji');
    side.innerHTML = `<div class="wb-logo">P.R.L.<small>Planer Robót Lokalnych</small></div>` + WB_MENU.map(([gr, it]) =>
        `<div class="wb-gr">${gr}</div>` + it.map(([k, n]) => `<button class="wb-it" data-k="${k}">${wbIk(k)}<span>${n}</span></button>`).join('')).join('');
    const cien = document.createElement('div'); cien.className = 'wb-cien'; cien.onclick = () => wbSzuflada(false);
    const top = document.createElement('div'); top.className = 'wb-top';
    top.innerHTML = `<button class="wb-ib wb-menu" aria-label="Menu" onclick="wbSzuflada(true)">${wbIk('menu', 20)}</button>
        <div class="wb-tyt" id="wb-tyt"></div>
        <button class="wb-ib" aria-label="Szukaj" onclick="openSearch()">${wbIk('szukaj')}</button>
        <button class="wb-ib" aria-label="Tryb nocny" onclick="cycleNightMode()">${wbIk('noc')}</button>`;
    document.body.prepend(cien); document.body.prepend(side);
    const main = document.getElementById('main-app-container'); main.parentNode.insertBefore(top, main);
    side.addEventListener('click', e => { const b = e.target.closest('.wb-it'); if (b) wbUstaw(b.dataset.k); });
    document.body.classList.add('widoki');
    wbPokaz('dzis'); // aplikacja zawsze zaczyna od strony głównej
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wbStart); else wbStart();
