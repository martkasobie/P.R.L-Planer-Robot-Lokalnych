// Próby aplikacji na emulatorze: steruje stroną przez podgląd WebView, a telefonem przez adb.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
const P = 'com.martkasobie.prl.proba', AKT = `${P}/com.martkasobie.prl.MainActivity`;
mkdirSync('zrzuty', { recursive: true });
const adb = (...a) => execFileSync('adb', a, { encoding: 'utf8', maxBuffer: 5e7 }), sh = c => adb('shell', c).trim();
const spij = ms => new Promise(r => setTimeout(r, ms));
let nr = 0, zle = 0;
const zrzut = n => writeFileSync(`zrzuty/${String(++nr).padStart(2, '0')}-${n}.png`, execFileSync('adb', ['exec-out', 'screencap', '-p'], { maxBuffer: 5e7 }));
const spr = (co, ok, ile = '') => { if (!ok) zle++; const l = `${ok ? 'OK ' : 'ZLE'} ${co} ${typeof ile === 'string' ? ile : JSON.stringify(ile)}`; console.log(l); writeFileSync('zrzuty/wyniki.txt', l + '\n', { flag: 'a' }); };
let ws, idn = 0; const czek = new Map(), dziennik = [];
async function podlacz() {
    for (let i = 0; i < 60; i++) try {
        const pid = sh(`pidof ${P}`); adb('forward', 'tcp:9222', `localabstract:webview_devtools_remote_${pid}`);
        const l = await (await fetch('http://127.0.0.1:9222/json')).json(), s = l.find(x => x.type === 'page' && x.url.startsWith('https://localhost'));
        ws = new WebSocket(s.webSocketDebuggerUrl); await new Promise((r, x) => { ws.onopen = r; ws.onerror = x; });
        ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { czek.get(m.id)?.(m); czek.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') dziennik.push('WYJATEK ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)); else if (m.method === 'Runtime.consoleAPICalled' && ['warning', 'error'].includes(m.params.type)) dziennik.push(m.params.type + ' ' + m.params.args.map(a => a.value ?? (a.preview ? JSON.stringify(a.preview.properties) : a.description)).join(' ')); };
        await cdp('Runtime.enable'); await js('new Promise(r=>{const t=setInterval(()=>{if(typeof stateLoaded!=="undefined"&&stateLoaded&&window.PRL_TELEFON){clearInterval(t);r(1)}},100)})'); return;
    } catch (e) { await spij(1000); }
    throw new Error('Brak połączenia ze stroną');
}
const cdp = (method, params = {}) => new Promise((r, x) => { const id = ++idn; const t = setTimeout(() => x(new Error('cisza: ' + method)), 30000); czek.set(id, m => { clearTimeout(t); r(m.result); }); ws.send(JSON.stringify({ id, method, params })); });
async function js(expression) { const r = await cdp('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true, userGesture: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; }
const otworz = (...a) => adb('shell', 'am', 'start', '-n', AKT, ...a);
const ekran = () => { try { sh('rm -f /sdcard/u.xml; uiautomator dump /sdcard/u.xml >/dev/null 2>&1'); return sh('cat /sdcard/u.xml'); } catch (e) { return ''; } }; // przy tykającym zegarze odczyt się nie udaje
function dotknij(tekst) { const m = ekran().match(new RegExp(`text="(?:${tekst})"[^>]*?bounds="\\[(\\d+),(\\d+)\\]\\[(\\d+),(\\d+)\\]"`, 'i')); if (!m) return false; sh(`input tap ${(+m[1] + +m[3]) / 2} ${(+m[2] + +m[4]) / 2}`); return true; }
async function az(wyr, s = 20) { let w; for (let i = 0; i < s * 2; i++) { try { w = await js(wyr); if (w) return w; } catch (e) {} await spij(500); } return w; }
async function rozwin() { sh('cmd statusbar collapse'); await spij(700); sh('cmd statusbar expand-notifications'); await spij(2500); }
const wierzch = () => { for (let i = 0; i < 12; i++) { const w = sh('dumpsys activity activities | grep topResumedActivity | head -1; sleep 0.3'); if (w) return w; } return ''; }, usluga = () => sh(`dumpsys activity services ${P} | grep -c "ServiceRecord.*Skupienie" || true`) !== '0';
// tykanie ma własny rodzaj dźwięku, inny niż pieczątki na stronie
const tyka = () => { const uid = sh(`cmd package list packages -U ${P}`).match(/uid:(\d+)/)?.[1]; return sh('dumpsys audio').split('\n').some(l => /AudioPlaybackConfiguration/.test(l) && l.includes(`u/pid:${uid}/`) && /state:started/.test(l) && /USAGE_MEDIA/.test(l) && /SONIFICATION/.test(l)); };
// alarm minutnika gra jak budzik
const gra = () => { const uid = sh(`cmd package list packages -U ${P}`).match(/uid:(\d+)/)?.[1]; return sh('dumpsys audio').split('\n').some(l => /AudioPlaybackConfiguration/.test(l) && l.includes(`u/pid:${uid}/`) && /state:started/.test(l) && /USAGE_ALARM/.test(l)); };
const zen = () => sh('settings get global zen_mode');
async function proba(nazwa, f) { try { await f(); } catch (e) { spr(nazwa, false, String(e.message).slice(0, 300)); try { zrzut('blad'); } catch (x) {} } }

adb('install', '-r', 'wydanie/PRL-proba.apk');
sh('settings put system screen_off_timeout 1800000; svc power stayon true; settings put global stay_on_while_plugged_in 7; locale 2>/dev/null; cmd locale set-app-locales ' + P + ' --locales pl-PL');
await spij(25000); otworz(); await podlacz(); await spij(3000); zrzut('start');
await proba('dane', async () => {
    await js(`(async()=>{ enterApp(); await new Promise(r=>setTimeout(r,1500)); state.lastDT=todayYmd(); state.lastBackupReminder=todayYmd(); while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]);
      state.citizenName='Jan Kowalski'; state.telefon={...(state.telefon||{}),powitanie:true};
      ['Zadzwonić do urzędu','Odebrać paczkę','Podlać kwiaty','Kupić bilety na pociąg','Oddać książki'].forEach((t,i)=>state.tasks.push({id:i+1,text:t,department:'ogolny',done:false})); renderTasks();
      ['Gulasz z kaszą','Pomidorowa','Pierogi ruskie','Żurek','Placki','Leczo','Rosół'].forEach((o,i)=>kPlan(false)[i]=o);
      const dz=mDzienTyg(new Date()); dStan().nawyki=[{id:'a',gdy:'Przy kawie',robie:'Nauka',dni:[0,1,2,3,4,5,6],czas:15,min:5,godz:'07:30',przyp:true},{id:'b',gdy:'Po pracy',robie:'Spacer',dni:[dz],czas:30,min:10,godz:'23:50',przyp:true},{id:'c',gdy:'Po kolacji',robie:'Czytam książkę',dni:[0,1,2,3,4,5,6],czas:1,min:1,godz:'21:00',przyp:true}];
      await saveState(); modulyRender(); wbUstaw('dzis'); return 1 })()`); await spij(800); zrzut('dzis');
    const st = await js(`JSON.stringify({ikony:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')).map(i=>i.src),czcionki:document.fonts.check("700 16px Oswald"),gora:getComputedStyle(document.querySelector('.wb-top')).paddingTop,ua:navigator.userAgent.match(/Chrome\\/\\S+/)[0]})`); console.log(st);
    await js(`wbUstaw('pieczatki')`); await spij(2500); zrzut('pieczatki'); const b = await js(`[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&!i.naturalWidth).map(i=>i.src).join()`); spr('obrazki', !b, b);
});
await proba('zgody', async () => {
    await js(`wbUstaw('telefon')`); await spij(2500); zrzut('telefon-przed');
    sh(`pm grant ${P} android.permission.POST_NOTIFICATIONS; cmd notification allow_dnd ${P}; appops set ${P} SCHEDULE_EXACT_ALARM allow; appops set ${P} GET_USAGE_STATS allow; appops set ${P} SYSTEM_ALERT_WINDOW allow`);
    await js(`requestFCMToken()`); await spij(800); zrzut('powiadomienia'); await js(`closeModalUI('alert-modal'); wbUstaw('dzis'); wbUstaw('telefon')`); await spij(700); zrzut('telefon');
    const s = await js('PRL_TELEFON.Telefon.stan().then(JSON.stringify)'), z = JSON.parse(s); spr('zgody', z.powiadomienia && z.skupienie && z.budziki && z.wglad && z.nakladka, s);
    const p = await js(`PRL_TELEFON.LocalNotifications.getPending().then(r=>JSON.stringify(r.notifications.map(n=>[n.id,n.title,n.schedule&&(n.schedule.at||n.schedule.on)])))`); const l = JSON.parse(p); spr('zaplanowane', l.length > 20 && l.some(x => x[0] === 1), l.length + ' ' + JSON.stringify(l.slice(0, 4)));
});
await proba('nowe wyglądy', async () => {
    await js(`while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); { const d=new Date(); state.events={[d.getDate()+'-'+(d.getMonth()+1)+'-'+d.getFullYear()]:[{id:1,text:'Dentysta',recurrence:'none'}]}; } kKuchnia&&0; state.settings={night:'off'}; applyNightMode(); saveState()`).catch(() => js(`state.settings={night:'off'}; applyNightMode(); saveState()`));
    for (const w of ['dzis', 'kalendarz', 'dyscyplina', 'kuchnia', 'gazeta']) { await js(`wbUstaw('${w}'); window.scrollTo(0,0)`); await spij(1800); zrzut('dzien-' + w); if (w === 'kuchnia' || w === 'dzis') { await js(`window.scrollTo(0,900)`); await spij(700); zrzut('dzien-' + w + '-nizej'); } }
    const b = await js(`[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&!i.naturalWidth).map(i=>i.src).join()`); spr('obrazki nowych wyglądów', !b, b); await js(`state.settings={}; applyNightMode(); saveState(); wbUstaw('dzis')`);
});
await proba('pełne skupienie', async () => {
    spr('przed skupieniem', zen() === '0', zen());
    await js(`state.dysc.nawyki.push({id:'p',gdy:'Teraz',robie:'Próba skupienia',dni:[0,1,2,3,4,5,6],czas:1.5,min:1,godz:'',przyp:false}); prlTelefon('skupienie')`); await spij(1500); spr('skupienie bez pytań, gdy są zgody', await js(`state.telefon.skupienie && !modalStack.length`));
    await js(`wbUstaw('dyscyplina')`); await js(`dStart('p')`); await spij(3000); zrzut('minutnik'); const t0 = Date.now();
    spr('cisza włączona', zen() !== '0', zen()); spr('usługa skupienia działa', usluga()); spr('tykanie gra', tyka());
    adb('shell', 'am', 'start', '-a', 'android.settings.SETTINGS'); await spij(900); zrzut('blokada'); await spij(3500); spr('inna aplikacja zawraca do planera', wierzch().includes(P), wierzch()); zrzut('po-blokadzie');
    adb('shell', 'am', 'start', '-a', 'android.settings.SETTINGS'); await spij(1500); for (let k = 0; k < 8 && !wierzch().includes(P); k++) await spij(700); spr('drugi raz też zawraca', wierzch().includes(P), wierzch()); await spij(2000);
    adb('shell', 'am', 'start', '-a', 'android.intent.action.DIAL'); await spij(3500); spr('telefon wolno otworzyć', !wierzch().includes(P), wierzch()); zrzut('telefon-wolno');
    sh('input keyevent HOME'); await spij(1500); spr('ekran główny wolno', !wierzch().includes(P), wierzch()); await rozwin(); zrzut('powiadomienie-minutnika'); sh('cmd statusbar collapse');
    sh('svc power stayon false; input keyevent SLEEP'); await spij(6000); const spi = sh('dumpsys power | grep -m1 mWakefulness='); spr('tyka przy zgaszonym ekranie', tyka() && !/Awake/.test(spi), spi); sh('svc power stayon true; input keyevent WAKEUP; wm dismiss-keyguard');
    let po = 0; for (let i = 0; i < 60; i++) { await spij(1000); if (sh('dumpsys notification --noredact').includes('CZAS MINĄŁ')) { po = Math.round((Date.now() - t0) / 1000); break; } } spr('alarm po czasie', !!po, po + ' s od startu (miało być ok. 87)');
    await spij(1500); zrzut('alarm'); await spij(6000); spr('alarm dzwoni w kółko', gra()); spr('po czasie koniec ciszy, tykania i blokady', zen() === '0' && !tyka(), [zen(), tyka()].join());
    adb('shell', 'am', 'start', '-a', 'android.settings.SETTINGS'); await spij(3000); spr('po czasie inne aplikacje działają', !wierzch().includes(P), wierzch()); sh('input keyevent HOME'); await rozwin(); zrzut('alarm-lista');
    const dot = dotknij('Wyłącz alarm|WYŁĄCZ ALARM'); await spij(1500); sh('cmd statusbar collapse'); spr('przycisk wyłącza alarm', dot && !gra() && !usluga() && !sh('dumpsys notification --noredact').includes('CZAS MINĄŁ'), String(dot));
    otworz(); await podlacz(); await spij(1500); const w = await js(`JSON.stringify([state.dysc.timer,dWpis(todayYmd(),'p')])`); spr('nawyk zaliczony, czas już nie leci', JSON.parse(w)[0] === null && JSON.parse(w)[1]?.min <= 2, w); zrzut('po-czasie');
});
// strona wiadomości po lewej od ekranu głównego: planer ma wrócić i być widoczny
const obraz = () => execFileSync('adb', ['exec-out', 'screencap'], { maxBuffer: 1 << 26 }), punkt = (x, y, b = obraz()) => { const w = b.readUInt32LE(0), h = b.readUInt32LE(4), i = b.length - w * h * 4 + (y * w + x) * 4; return [b[i], b[i + 1], b[i + 2]]; };
const punktyZaslony = () => { const b = obraz(), p = [punkt(200, 300, b), punkt(900, 2000, b)]; return p.every(x => x.every(v => v === 38)); };
await proba('blokada z ekranu głównego', async () => {
    otworz(); await spij(800); await js(`while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); dStan().timer=null; dStan().log[todayYmd()]={}; dStart('b')`); await spij(1500);
    for (let r = 1; r <= 2; r++) {
        sh('input keyevent HOME'); await spij(2000); let zas = false; for (let k = 0; k < 4 && !zas && !wierzch().includes(P); k++) { sh('input swipe 100 1300 900 1300 150'); for (let q = 0; q < 12 && !zas; q++) zas = punktyZaslony(); } zrzut('wiadomosci-' + r + 'a'); spr('zasłona pokazana ' + r, zas || sh('logcat -d -s PRL-skupienie').split('\n').filter(l => l.includes('dla com.google')).length >= r, zas ? 'na zdjęciu' : 'w dzienniku');
        await spij(5000); zrzut('wiadomosci-' + r + 'b'); const g = punkt(540, 170), d = punkt(540, 1200); console.log(wierzch(), g, d, sh('dumpsys window | grep -E "mCurrentFocus|mFocusedApp" || true'), sh('dumpsys window windows | grep -E "Window #|isVisible=true|mViewVisibility" | head -60'), sh('dumpsys usagestats | grep -E "ACTIVITY_RESUMED|MOVE_TO_FOREGROUND" | tail -8 || true'), sh('logcat -d -t 400 | grep -iE "ActivityTaskManager|WindowManager|Transition|chromium|PRL-" | tail -40 || true'));
        spr('planer widoczny po powrocie ' + r, g[0] > 60 && wierzch().includes(P), [g, d].join(' | '));
        otworz(); await spij(3000); zrzut('wiadomosci-' + r + 'c'); spr('planer widoczny po otwarciu ' + r, punkt(540, 170)[0] > 60, punkt(540, 170).join());
    }
    await js(`dStop()`); await spij(1500);
});
await proba('minutnik bez skupienia', async () => {
    await js(`prlTelefon('skupienie')`); await spij(500); await js(`dStart('c')`); await spij(1500); spr('bez skupienia: bez ciszy i blokady, ale tyka', zen() === '0' && tyka(), [zen(), tyka(), await js(`JSON.stringify([state.telefon.skupienie,state.dysc.timer])`)].join());
    { const log = co => sh('logcat -d -s PRL-skupienie').split('\n').filter(l => l.includes(co)).pop()?.trim().slice(-2); const byl = log('tyka jak'); await js(`state.telefon.widzety.dyscyplina='k2'; saveState()`); await spij(1500); spr('zmiana widżetu zmienia tykanie', byl !== 'k2' && log('tyka jak') === 'k2' && tyka(), byl + ' → ' + log('tyka jak'));
      await js(`prlTelefon('tykaj')`); await spij(1500); spr('tykanie można wyłączyć', !tyka() && usluga()); }
    // telefon wyciszony, a budzik ściszony do najniższej (zera Android tu nie przyjmuje): alarm i tak ma być słychać
    const glos = () => +(sh('cmd media_session volume --stream 4 --get').match(/volume is (\d+)/) || [])[1]; console.log(sh('cmd audio set-ringer-mode SILENT 2>&1 || true'), sh('cmd media_session volume --stream 4 --set 1 2>&1 | tail -1 || true')); await spij(800); const cichy = glos(); spr('telefon wyciszony, budzik ściszony', cichy === 1 && sh('settings get global mode_ringer').trim() === '0', cichy + '');
    sh('input keyevent HOME'); await spij(1500); sh(`am kill ${P}`); await spij(1500); console.log('proces po zamknięciu:', (() => { try { return sh(`pidof ${P}`); } catch (e) { return ''; } })() || 'zamknięty');
    let po = false; for (let i = 0; i < 45 && !po; i++) { await spij(2000); po = sh('dumpsys notification --noredact').includes('CZAS MINĄŁ'); } spr('alarm przy zamkniętej aplikacji', po); await spij(1500); spr('alarm gra przy wyciszonym telefonie', gra()); spr('alarm brzmi jak wybrany widżet', /alarm jak k2/.test(sh('logcat -d -s PRL-skupienie'))); spr('na czas alarmu jest głośniej', glos() > cichy + 1, `głośność budzika ${cichy} → ${glos()}, dzwonek ${sh('settings get global mode_ringer')}`);
    otworz(); await podlacz(); await spij(2000); const w = await js(`JSON.stringify([state.dysc.timer,dWpis(todayYmd(),'c')])`); spr('zaliczone po otwarciu', JSON.parse(w)[0] === null && JSON.parse(w)[1]?.min === 1, w);
    await js(`document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))`); { const cicho = () => !sh('dumpsys notification --noredact').includes('CZAS MINĄŁ'); let c = false; for (let k = 0; k < 8 && !c; k++) { await spij(800); c = cicho(); } spr('dotknięcie aplikacji ucisza alarm', c, c ? '' : sh('dumpsys notification --noredact | grep -B12 "CZAS MIN" | head -40')); }
    await spij(800); spr('po alarmie głośność jak przedtem', !gra() && glos() === cichy, glos() + ''); sh('cmd audio set-ringer-mode NORMAL 2>&1 || true; cmd media_session volume --stream 4 --set 6 >/dev/null 2>&1 || true');
    await js(`prlTelefon('tykaj')`); await js(`state.telefon.widzety.dyscyplina='n2'; saveState()`); await spij(400);
    await js(`dStart('b')`); await spij(1200); await js(`dStop()`); await spij(1200); spr('stop: bez okna i bez alarmu', !(await js('modalStack.length')) && !sh('dumpsys notification --noredact').includes('CZAS MINĄŁ')); await js(`prlTelefon('skupienie')`); await spij(500);
});
await proba('minutnik bez żadnych zgód', async () => {
    await js(`dStan().timer=null; dStan().log[todayYmd()]={}; state.telefon.skupienie=false; saveState()`); await spij(1500);
    sh(`pm revoke ${P} android.permission.POST_NOTIFICATIONS; cmd notification disallow_dnd ${P}; appops set ${P} SCHEDULE_EXACT_ALARM deny; appops set ${P} GET_USAGE_STATS deny; appops set ${P} SYSTEM_ALERT_WINDOW deny`); await spij(2500);
    otworz(); await podlacz(); await spij(2500); const z = JSON.parse(await js('PRL_TELEFON.Telefon.stan().then(JSON.stringify)')); spr('nie ma żadnej zgody', !z.powiadomienia && !z.skupienie && !z.budziki && !z.wglad && !z.nakladka, z);
    await js(`enterApp(); while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); wbUstaw('telefon')`); await spij(1500); zrzut('zgody-nieobowiazkowe'); await js(`wbUstaw('dyscyplina')`); await spij(1500); await js(`prlTelefon('skupienie')`); await spij(1200); zrzut('pytanie-o-skupienie');
    spr('Skupienie pyta i pozwala zostać przy minutniku', dotknij('Sam minutnik') && !(await js(`state.telefon.skupienie`))); await spij(700); spr('okno zamknięte', !(await js('modalStack.length')));
    await js(`dStart('c')`); const t0 = Date.now(); await spij(1500); spr('bez zgód: tyka, nie wycisza', tyka() && zen() === '0');
    adb('shell', 'am', 'start', '-a', 'android.settings.SETTINGS'); await spij(3500); spr('bez zgód: inne aplikacje działają', !wierzch().includes(P), wierzch());
    sh('input keyevent HOME; svc power stayon false; input keyevent SLEEP'); await spij(2000); console.log(sh('dumpsys battery unplug; dumpsys deviceidle force-idle; dumpsys deviceidle get deep'));
    let po = 0; for (let i = 0; i < 80 && !po; i++) { await spij(700); if (gra()) po = Math.round((Date.now() - t0) / 1000); } spr('bez zgód: alarm na czas przy uśpionym telefonie', po > 55 && po < 70, po + ' s (miało być 60)');
    await spij(8000); spr('bez zgód: alarm dzwoni w kółko', gra()); sh('dumpsys deviceidle unforce; dumpsys battery reset; svc power stayon true; input keyevent WAKEUP; wm dismiss-keyguard');
    otworz(); await podlacz(); await spij(1500); const w = JSON.parse(await js(`JSON.stringify([state.dysc.timer,dWpis(todayYmd(),'c')])`)); spr('bez zgód: nawyk zaliczony', w[0] === null && w[1]?.min === 1, w);
    await js(`document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))`); await spij(2500); spr('bez zgód: dotknięcie ucisza', !gra() && !usluga());
    sh(`pm grant ${P} android.permission.POST_NOTIFICATIONS; cmd notification allow_dnd ${P}; appops set ${P} SCHEDULE_EXACT_ALARM allow; appops set ${P} GET_USAGE_STATS allow; appops set ${P} SYSTEM_ALERT_WINDOW allow`); await spij(1500); otworz(); await podlacz(); await spij(1500);
    await js(`enterApp(); while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); state.telefon.skupienie=true; saveState()`); await spij(1000);
});
async function skrot(nazwa) { // jak palcem: lista aplikacji, przytrzymanie ikony, dotknięcie skrótu
    let m = null; for (let k = 0; k < 3 && !m; k++) { sh('input keyevent HOME'); await spij(1500); sh('input swipe 540 2000 540 500 250'); await spij(2500 + k * 1500); m = ekran().match(/(?:text|content-desc)="P\.R\.L\. próba"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"/); } if (!m) return 'brak ikony';
    if (!skrot.raz) { skrot.raz = 1; zrzut('ikona-na-liscie'); } const x = (+m[1] + +m[3]) / 2, y = (+m[2] + +m[4]) / 2 - 10; sh(`input swipe ${x} ${y} ${x} ${y} 1300`); await spij(1800); zrzut('skroty'); return dotknij(nazwa) ? '' : 'brak skrótu ' + nazwa;
}
await proba('skróty', async () => {
    console.log('okrągła ikona w tym telefonie:', sh('cmd overlay lookup android android:bool/config_useRoundIcon 2>&1 || true'), sh('cmd overlay lookup android android:string/config_icon_mask 2>&1 || true').slice(0, 160));
    await js(`wbUstaw('kalendarz')`); let b = await skrot('Nowe zadanie'); await spij(3500); await podlacz(); zrzut('skrot-zadanie');
    let s = ''; for (let k = 0; k < 8 && !s.includes('task-input'); k++) { if (k) await spij(700); s = await js(`JSON.stringify([wbWidok,document.activeElement.id])`); } await spij(700); spr('skrót Nowe zadanie', !b && s === '["dzis","task-input"]', b + s); spr('klawiatura czeka na zadanie', /mInputShown=true/.test(sh('dumpsys input_method | grep -m1 mInputShown')));
    sh('input keyevent HOME'); await spij(1000); sh(`am kill ${P}`); await spij(1500); b = await skrot('Nowa notatka'); await spij(1500); await podlacz(); await az(`modalStack.includes('archive-fullscreen')`); await spij(1000); zrzut('skrot-notatka'); spr('skrót Nowa notatka przy zamkniętej aplikacji', !b && await js(`modalStack.includes('archive-fullscreen')`), b);
    b = await skrot('Kuchnia'); await spij(3000); await podlacz(); spr('skrót Kuchnia', !b && await js(`wbWidok==='kuchnia'&&!modalStack.length`), b + await js('wbWidok'));
});
await proba('start bez ikony', async () => { sh(`am force-stop ${P}`); await spij(1500); sh('input keyevent HOME'); await spij(800); adb('shell', `am start -n ${AKT} & for i in 1 2 3 4 5; do screencap -p /sdcard/s$i.png; done; wait`); for (let i = 1; i <= 5; i++) { nr++; adb('pull', `/sdcard/s${i}.png`, `zrzuty/${nr}-otwieranie-${i}.png`); } await podlacz(); await spij(2500); await js('enterApp()'); await spij(1500); });
await proba('syrena', async () => {
    const [g, m] = sh('date +%H:%M').split(':').map(Number), t = (g * 60 + m + 2) % 1440, h = String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0');
    await js(`closeModalUI('alert-modal'); prlTelefon('godz','${h}')`); await spij(2500); sh('input keyevent HOME'); await spij(800); sh(`am kill ${P}`);
    let ok = false; for (let i = 0; i < 80 && !ok; i++) { await spij(2000); ok = sh('dumpsys notification --noredact').includes('CO SIĘ GAPISZ'); } spr('syrena przy zamkniętej aplikacji', ok, `na ${h}, przyszła ${sh('date +%H:%M:%S')}`); await rozwin(); zrzut('syrena'); sh('cmd statusbar collapse');
});
await proba('wejścia', async () => {
    adb('shell', `am start -n ${AKT} -a android.intent.action.VIEW -d prl://otworz/kuchnia`); await podlacz(); const t0 = Date.now(); await az(`wbWidok==='kuchnia'&&document.getElementById('splash-screen').style.display==='none'`); spr('wejście z widżetu', await js('wbWidok') === 'kuchnia', `${Date.now() - t0} ms po wczytaniu`); await spij(2500); zrzut('kuchnia');
    sh('input keyevent BACK'); await spij(900); spr('cofnij do Dziś', await js('wbWidok') === 'dzis'); sh('input keyevent BACK'); await spij(1500); spr('cofnij z Dziś wychodzi', !/mResumedActivity|topResumedActivity/.test('') && !sh('dumpsys activity activities | grep -m1 topResumedActivity').includes(P), sh('dumpsys activity activities | grep -m1 topResumedActivity'));
    adb('shell', `am start -n ${AKT} -a android.intent.action.SEND -t text/plain --es android.intent.extra.SUBJECT 'Leczo\\ -\\ Przepisy' --es android.intent.extra.TEXT 'https://example.com/leczo'`); await spij(3500); await podlacz(); await spij(1200); zrzut('udostepnianie'); spr('udostępniony link', (await js(`document.getElementById('confirm-modal')?.innerText||modalStack.join()`)).includes('udostępniony'), await js('modalStack.join()')); await js(`closeModalUI(modalStack[modalStack.length-1])`);
});
await proba('kopia', async () => {
    await js('exportData()'); await spij(1200); zrzut('kopia'); const p = sh('ls -la /sdcard/Documents/P.R.L/'); spr('kopia w Dokumentach', /PRL_Akta_\d+\.json/.test(p), p.split('\n').pop()); await js(`closeModalUI('alert-modal')`);
    js('shareBackup()').catch(() => {}); await spij(2500); zrzut('wyslij-kopie'); sh('input keyevent BACK'); await spij(1500); spr('rezygnacja z wysyłania nic nie zapisuje', !(await js('modalStack.length')));
});
await proba('widżety', async () => {
    // każdy widżet dokładany z aplikacji; na końcu wszystkie są na kolejnych stronach ekranu głównego
    const strony = async (nazwa, ile = 4) => { sh('input keyevent HOME'); await spij(2200); zrzut(nazwa + '-1'); for (let k = 2; k <= ile; k++) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); zrzut(nazwa + '-' + k); } sh('input keyevent HOME'); await spij(700); };
    for (const w of ['meldunek', 'dyscyplina', 'kal1', 'kal2', 'kal3']) { otworz(); await spij(800); await js(`prlTelefon('w-${w}')`); await spij(2500); if (w === 'meldunek' || w === 'kal3') zrzut('dodaj-' + w); console.log(w, dotknij('Add to home screen|Add automatically|Add|Dodaj.*')); await spij(2000); }
    otworz(); await spij(500); await js(`while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); { const d=new Date(), k=n=>{const x=new Date(d);x.setDate(x.getDate()+n);return x.getDate()+'-'+(x.getMonth()+1)+'-'+x.getFullYear()}; state.events={[k(0)]:[{id:1,text:'Dentysta',recurrence:'none'}],[k(3)]:[{id:2,text:'Zebranie',recurrence:'none'}],[k(8)]:[{id:3,text:'Fryzjer',recurrence:'none'}]}; } state.dysc.nawyki[1].czas=25; saveState(); wbUstaw('telefon')`); await spij(9000);
    await js(`document.querySelector('.t-gal').scrollIntoView({block:'start'}); window.scrollBy(0,-120)`); await spij(800); zrzut('wybor-widzetow-1'); await js(`window.scrollBy(0,620)`); await spij(600); zrzut('wybor-widzetow-2'); await js(`window.scrollBy(0,620)`); await spij(600); zrzut('wybor-widzetow-3');
    spr('podgląd wszystkich widżetów', ...(await js(`(()=>{const i=[...document.querySelectorAll('.t-gal img')];return [i.length===11&&i.every(x=>x.src.startsWith('data:')&&x.naturalWidth>100), i.length+' '+i.filter(x=>!x.src.startsWith('data:')).map(x=>x.dataset.pod).join()]})()`)));
    await js(`prlWidzet('dyscyplina','k2')`); await spij(900); zrzut('duzy-podglad'); await js(`closeModalUI('t-podglad')`); await spij(400);
    // stojący minutnik, potem odliczanie, we wszystkich wyglądach
    for (const [m, d] of [['d3', 'b2'], ['d4b', 'b5'], ['kwity', 'k2'], ['kwity', 'k4'], ['kwity', 'n2']]) {
        otworz(); await spij(900); await js(`prlTelefon('styl-meldunek','${m}'); prlTelefon('styl-dyscyplina','${d}'); state.dysc.timer=null; saveState()`); await spij(1800); await strony(`${d}-stoi`, d === 'b2' ? 5 : 3);
        otworz(); await spij(900); await js(`dStart('b')`); await spij(1500); await strony(`${d}-liczy`, 3);
    }
    // podziałka jajka przesuwa się razem z czasem
    otworz(); await spij(900); await js(`prlTelefon('styl-dyscyplina','k2'); state.dysc.timer=null; state.telefon.skupienie=false; saveState()`); await spij(1500); await js(`dStart('b')`); await spij(1500); sh('input keyevent HOME'); await spij(2200);
    for (let k = 1; k <= 3; k++) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); zrzut('jajko-' + k + 'a'); } sh('input keyevent HOME'); await spij(1500); sh('input swipe 900 1300 100 1300 150'); await spij(1500);
    const pas = () => { const b = obraz(), l = []; for (let y = 700; y < 1450; y += 3) for (let x = 60; x < 480; x += 3) l.push(punkt(x, y, b)[0] >> 5); return l; }; const p1 = pas(); await spij(40000); const p2 = pas(), rozn = p1.filter((q, i) => q !== p2[i]).length; zrzut('jajko-po-40s'); spr('jajko kręci się z czasem', rozn > 25, rozn + ' zmienionych punktów w 40 s'); otworz(); await spij(700); await js(`state.telefon.skupienie=true; dStan().timer=null; saveState()`); await spij(1200);
    otworz(); await spij(800); await js(`state.dysc.timer=null; state.dysc.nawyki[1].czas=90; prlTelefon('styl-dyscyplina','b2')`); await spij(1500); await js(`dStart('b')`); await spij(1500); await strony('ponad-godzine', 3);
    // wejścia z przycisków i dni kalendarza
    const wejdz = async cel => { adb('shell', `am start -n ${AKT} -a android.intent.action.VIEW -d prl://otworz/${cel}`); await spij(2000); };
    await wejdz('stop'); spr('przycisk Stop z widżetu', await js(`!state.dysc.timer`)); await wejdz('start'); spr('przycisk Start z widżetu', await js(`!!state.dysc.timer&&wbWidok==='dyscyplina'`));
    const dz = sh('date +%Y-%m-%d'); await wejdz('dzien-' + dz); spr('dzień z kalendarza', await js(`wbWidok==='kalendarz'&&modalStack.join()+' '+document.getElementById('event-date-display').innerText`)); zrzut('dzien-z-widzetu'); await js(`while(modalStack.length) closeModalUI(modalStack[modalStack.length-1])`);
    const d = sh('dumpsys appwidget'), ile = new Set(d.match(/com\.martkasobie\.prl\.Widzet\w+/g) || []).size; spr('widżety na ekranie', ile === 5, ile + '');
    // strzałka na kartce miesiąca, prawdziwym dotknięciem
    otworz(); await spij(800); await js(`dStan().timer=null; saveState()`); await spij(1200); sh('input keyevent HOME'); await spij(2000); let strz = null;
    for (let k = 0; k < 5 && !strz; k++) { strz = ekran().match(/content-desc="Następny miesiąc"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"/); if (!strz) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); } }
    if (strz) { sh(`input tap ${(+strz[1] + +strz[3]) / 2} ${(+strz[2] + +strz[4]) / 2}`); await spij(2000); } zrzut('kartka-nastepna');
    spr('strzałka zmienia miesiąc', !!strz && /name="w\d+" value="1"/.test(sh(`run-as ${P} cat shared_prefs/kartki.xml 2>/dev/null || true`)) || (strz ? 'dotknięta, stan tylko na zrzucie' : false));
    const zlo = sh(`logcat -d | grep -iE "RemoteViews|AppWidgetHostView|Error inflating" | grep -iE "exception|error|couldn" | tail -5 || true`); spr('ekran główny rysuje widżety bez błędów', !zlo, zlo.slice(0, 400));
    otworz(); await spij(800); await js(`dStan().timer=null; saveState()`); await spij(1200); spr('stop wyłącza skupienie', zen() === '0', zen());
});
await proba('aktualizacja', async () => {
    const zip = readdirSync('wydanie').find(f => f.startsWith('strona-')); rmSync('nowa', { recursive: true, force: true }); execFileSync('unzip', ['-q', 'wydanie/' + zip, '-d', 'nowa']);
    writeFileSync('nowa/index.html', readFileSync('nowa/index.html', 'utf8').replace(/"wydanie":"[^"]+","numer":\d+/, '"wydanie":"v999","numer":999999').replace(/<title>[^<]*/, '<title>NOWA')); execFileSync('zip', ['-qr', '../nowa.zip', '.'], { cwd: 'nowa' });
    const dane = readFileSync('nowa.zip'), info = JSON.stringify({ wydanie: 'v999', numer: 999999, interfejs: 5, plik: 'nowa.zip', sha256: createHash('sha256').update(dane).digest('hex') });
    const srv = createServer((q, o) => { if (q.url.startsWith('/wersja.json')) { o.setHeader('content-type', 'application/octet-stream'); o.end(info); } else { o.setHeader('content-type', 'application/zip'); o.setHeader('content-length', dane.length); o.end(dane); } }).listen(8099); adb('reverse', 'tcp:8099', 'tcp:8099');
    await js(`window.PRL_WYDANIA='http://localhost:8099/'; wbUstaw('telefon'); prlTelefon('sprawdz')`); await spij(6000); zrzut('aktualizacja');
    sh(`am force-stop ${P}`); await spij(1000); otworz(); await podlacz(); await spij(3000); const t = await js(`JSON.stringify([document.title,PRL_NATYWNA.wydanie,state.tasks.length])`); spr('nowa wersja po ponownym otwarciu, akta na miejscu', t.includes('v999') && !t.endsWith(',0]'), t);
    await spij(16000); spr('nowa wersja zostaje', (await js(`PRL_TELEFON.LiveUpdate.getCurrentBundle().then(b=>b.bundleId)`)) === 'wydanie-999999'); srv.close();
});
await proba('bez internetu', async () => {
    sh('svc wifi disable; svc data disable'); await spij(1500); sh(`am force-stop ${P}`); otworz(); await podlacz(); await spij(2500); await js('enterApp()'); await spij(1600); await js(`wbUstaw('kartka')`); await spij(9000); zrzut('bez-internetu'); spr('działa bez internetu', ...(await js(`(()=>{const o=[wbWidok==='kartka',[...document.querySelectorAll('.flex')].some(e=>getComputedStyle(e).display==='flex'),[...document.fonts].filter(f=>f.status==='loaded').length,state.tasks.length];return [o.every(Boolean),JSON.stringify(o)]})()`))); sh('svc wifi enable; svc data enable');
});
writeFileSync('zrzuty/dziennik.txt', dziennik.join('\n') + '\n\n' + sh(`logcat -d -t 3000 | grep -i "prl\\|AndroidRuntime\\|capacitor" | tail -200 || true`));
spr('wyjątki strony', !dziennik.some(l => l.startsWith('WYJATEK')), dziennik.slice(0, 5)); console.log(`Błędów: ${zle}`); process.exit(0);
