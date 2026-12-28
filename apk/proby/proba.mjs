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
    sh(`pm grant ${P} android.permission.POST_NOTIFICATIONS; cmd notification allow_dnd ${P}; appops set ${P} SCHEDULE_EXACT_ALARM allow`);
    await js(`requestFCMToken()`); await spij(800); zrzut('powiadomienia'); await js(`closeModalUI('alert-modal'); wbUstaw('dzis'); wbUstaw('telefon')`); await spij(700); zrzut('telefon');
    const s = await js('PRL_TELEFON.Telefon.stan().then(JSON.stringify)'), z = JSON.parse(s); spr('zgody', z.powiadomienia && z.skupienie && z.budziki, s);
    const p = await js(`PRL_TELEFON.LocalNotifications.getPending().then(r=>JSON.stringify(r.notifications.map(n=>[n.id,n.title,n.schedule&&(n.schedule.at||n.schedule.on)])))`); const l = JSON.parse(p); spr('zaplanowane', l.length > 20 && l.some(x => x[0] === 1), l.length + ' ' + JSON.stringify(l.slice(0, 4)));
});
await proba('minutnik', async () => {
    spr('przed skupieniem', zen() === '0', zen());
    await js(`prlTelefon('skupienie')`); await js(`wbUstaw('dyscyplina')`); await js(`dStart('c')`); await spij(2500); zrzut('minutnik');
    spr('skupienie włączone', zen() !== '0', zen());
    await rozwin(); zrzut('powiadomienie-minutnika'); sh('cmd statusbar collapse'); await spij(500);
    sh('input keyevent HOME'); await spij(1500); sh(`am kill ${P}`); await spij(1500); const zyje = (() => { try { return sh(`pidof ${P}`); } catch (e) { return ''; } })(); console.log('proces po zamknięciu:', zyje || 'zamknięty');
    let po = ''; for (let i = 0; i < 40; i++) { await spij(2000); if (zen() === '0') { po = i * 2 + ' s'; break; } } spr('skupienie wyłączone po czasie', !!po, po); await spij(1500);
    const d = sh('dumpsys notification --noredact'); spr('dzwonek', d.includes('NORMA WYKONANA') && /minutnik_koniec/.test(d));
    zrzut('dzwonek'); await rozwin(); zrzut('dzwonek-lista'); const dot = dotknij('Zapisz i zakończ|ZAPISZ I ZAKOŃCZ'); spr('przycisk w powiadomieniu', dot); if (!dot) otworz('-a', 'android.intent.action.VIEW', '-d', 'prl://otworz/stop'); await spij(500); sh('cmd statusbar collapse');
    await podlacz(); await az(`!state.dysc.timer`); await spij(1500); zrzut('po-zapisie'); const w = await js(`JSON.stringify([state.dysc.timer,dWpis(todayYmd(),'c'),wbWidok])`); spr('wynik zapisany z powiadomienia', JSON.parse(w)[0] === null && !!JSON.parse(w)[1], w);
});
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
    for (const w of ['meldunek', 'jadlospis', 'dyscyplina']) { otworz(); await spij(800); await js(`prlTelefon('w-${w}')`); await spij(2500); if (nr < 40) zrzut('dodaj-' + w); console.log(w, dotknij('Add to home screen|Add automatically|Add|Dodaj.*')); await spij(2000); }
    otworz(); await spij(500); await js(`while(modalStack.length) closeModalUI(modalStack[modalStack.length-1]); state.dysc.nawyki[1].czas=25; dStart('b'); saveState()`); await spij(1500);
    sh('input keyevent HOME'); await spij(2500); zrzut('ekran-glowny'); for (const k of [1, 2]) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); zrzut('ekran-prawo-' + k); } for (const k of [1, 2, 3]) { sh('input swipe 100 1300 900 1300 150'); await spij(1500); zrzut('ekran-lewo-' + k); }
    for (const st of ['kwity', 'szafa', 'szuflada', 'maszynopis']) {
        otworz(); await spij(900); await js(`prlTelefon('styl-wszystkie','${st}')`); await spij(1800); if (st === 'kwity') { await js(`wbUstaw('telefon'); document.querySelector('.t-styl').scrollIntoView({block:'center'})`); await spij(2500); zrzut('wybor-stylu'); }
        sh('input keyevent HOME'); await spij(2200); zrzut('styl-' + st + '-1'); for (const k of [2, 3]) { sh('input swipe 900 1300 100 1300 150'); await spij(1800); zrzut('styl-' + st + '-' + k); } sh('input keyevent HOME'); await spij(700);
    }
    otworz(); await spij(900); await js(`prlTelefon('styl-meldunek','szuflada'); prlTelefon('styl-jadlospis','kwity'); prlTelefon('styl-dyscyplina','szafa')`); await spij(1800); sh('input keyevent HOME'); await spij(2200); zrzut('mieszane-1'); sh('input swipe 900 1300 100 1300 150'); await spij(1800); zrzut('mieszane-2'); sh('input keyevent HOME'); await spij(700);
    otworz(); await spij(800); await js(`state.dysc.timer=null; state.dysc.nawyki[1].czas=90; saveState()`); await spij(1500); await js(`dStart('b')`); await spij(1500); sh('input keyevent HOME'); await spij(2500); zrzut('ponad-godzine-1'); for (const k of [2, 3]) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); zrzut('ponad-godzine-' + k); }
    otworz(); await spij(800); await js(`state.dysc.timer=null; state.dysc.nawyki[1].czas=30; saveState()`); await spij(1500); sh('input keyevent HOME'); await spij(2500); zrzut('bez-minutnika-1'); for (const k of [2, 3]) { sh('input swipe 900 1300 100 1300 150'); await spij(1500); zrzut('bez-minutnika-' + k); }
    otworz(); await spij(800); await js(`dStart('b')`); await spij(1200); sh('input keyevent HOME'); await spij(1200);
    const d = sh('dumpsys appwidget'); spr('widżety na ekranie', (d.match(/AppWidgetId\{|host\.callbacks|id=\d+\n?.*hostId/g) || []).length > 0, (d.match(new RegExp('provider=.*prl.*', 'g')) || []).length + '');
    sh('cmd uimode night yes'); await spij(2500); zrzut('ekran-noc'); sh('cmd uimode night no');
    otworz(); await spij(800); await js(`dStan().timer=null; saveState()`); await spij(1200); spr('stop wyłącza skupienie', zen() === '0', zen());
});
await proba('aktualizacja', async () => {
    const zip = readdirSync('wydanie').find(f => f.startsWith('strona-')); rmSync('nowa', { recursive: true, force: true }); execFileSync('unzip', ['-q', 'wydanie/' + zip, '-d', 'nowa']);
    writeFileSync('nowa/index.html', readFileSync('nowa/index.html', 'utf8').replace(/"wydanie":"[^"]+","numer":\d+/, '"wydanie":"v999","numer":999999').replace(/<title>[^<]*/, '<title>NOWA')); execFileSync('zip', ['-qr', '../nowa.zip', '.'], { cwd: 'nowa' });
    const dane = readFileSync('nowa.zip'), info = JSON.stringify({ wydanie: 'v999', numer: 999999, interfejs: 2, plik: 'nowa.zip', sha256: createHash('sha256').update(dane).digest('hex') });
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
