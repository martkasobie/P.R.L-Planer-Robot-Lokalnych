# Cały kalendarz w prawdziwej aplikacji (maj 2027, bociany B5), dzień i noc
import sys,io,base64,datetime; sys.path.insert(0,'/tmp')
from nav import *
import kalend8 as K
from PIL import Image
open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{K.STY}{K.CX}body{{margin:0}}.vst.s{{background:linear-gradient(90deg,rgba(140,95,45,.28),transparent 6% 94%,rgba(140,95,45,.28)),url(papier.png) 0 0/300px,#fbf3e0}}.vst.s:before{{display:none}}</style>{K.DEF}<div class="v" id="sc" style="width:370px;height:220px;box-shadow:none">{K.scen(K.b5,370)}<u class="vst s"></u></div>')
CSS2='''#calendar-swipe-zone.kal-scienny{background:#eadcb9 url(PAP) 0 0/300px !important;background-blend-mode:multiply!important;padding:0!important;border-color:#a08a5c!important}
#calendar-swipe-zone .kw-scena{display:block;width:100%;height:auto}
#calendar-swipe-zone .kw-dzis{display:flex;justify-content:center;gap:8px;font:600 19px/36px Oswald;color:#1c1917}.kw-dzis b{color:#8c1c1c;font-weight:600}
#calendar-swipe-zone.kal-scienny .kal-pasek{margin:0!important;background:#9a3f2b!important;padding:4px 6px!important}
#calendar-swipe-zone.kal-scienny .kal-pasek #calendar-month-year{font-size:19px!important;letter-spacing:1px!important}
#calendar-swipe-zone.kal-scienny .calendar-grid{border:0!important;padding:0 6px 6px}
#calendar-swipe-zone.kal-scienny .cal-header{font-size:13px!important;font-weight:600;padding:4px 0!important}
#calendar-swipe-zone.kal-scienny .calendar-cell{border-right:0!important;border-color:#c2ab7c!important;aspect-ratio:auto!important;height:auto!important;min-height:50px!important;padding:2px 1px 3px!important;overflow:visible}
#calendar-swipe-zone.kal-scienny .calendar-cell>span:first-child{font-size:16px!important;font-weight:500!important;line-height:20px!important;margin-left:4px!important;color:#1c1917}
#calendar-swipe-zone.kal-scienny .calendar-cell.weekend>span:first-child{color:#8c1c1c}
#calendar-swipe-zone.kal-scienny .calendar-cell.active:not(.today),#calendar-swipe-zone.kal-scienny .calendar-cell.today.active,body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-grid .calendar-cell.active:not(.today),body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-grid .calendar-cell.today.active{background:transparent!important}
#calendar-swipe-zone.kal-scienny{overflow:visible!important}#calendar-swipe-zone:after{content:'';position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 0 26px rgba(130,88,40,.38);z-index:2}.kw-tas{position:absolute;top:-7px;width:58px;height:19px;z-index:6;background:rgba(214,178,98,.78);border:solid rgba(150,110,50,.25);border-width:0 1px;box-shadow:0 1px 2px rgba(50,35,15,.3)}body.night-mode .kw-tas{filter:brightness(.6)}
#calendar-swipe-zone.kal-scienny .calendar-grid .calendar-cell.today,body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-grid .calendar-cell.today{border-right:0!important}
#calendar-swipe-zone .event-marker{display:none!important}
#calendar-swipe-zone.kal-scienny .calendar-cell .cal-event-text{font:600 8.500px/10px Oswald!important;letter-spacing:0!important;text-align:center;white-space:normal!important;overflow:hidden;display:-webkit-box!important;-webkit-line-clamp:2;-webkit-box-orient:vertical;margin:1px 1px 0!important;padding:1px 1px!important;border:0!important;border-radius:0!important;background:#dcbd7c!important;color:#6d1512!important;hyphens:auto;text-transform:none!important}
#calendar-swipe-zone.kal-scienny .calendar-cell .user-event{background:#d1d5db!important;color:#1c1917!important}
#calendar-swipe-zone.kal-scienny .kal-marker{left:-3px!important;top:-3px!important;width:36px!important;height:29px!important}
.kw-info{display:grid;grid-template-columns:1fr 1fr;background:rgba(214,190,130,.45);border-top:1px solid #a08a5c}.kw-info p{padding:6px 6px 7px;text-align:center;border-top:1px solid #a08a5c;font:700 14px/18px 'Courier Prime';color:#1c1917}.kw-info p:nth-child(-n+2){border-top:0}.kw-info p:nth-child(2n){border-left:1px solid #a08a5c}.kw-info small{display:block;font:400 11.500px/15px 'Courier Prime';color:#4a3d2a}.kw-info .kw-r{grid-column:1/-1;border-left:0!important;font:400 12px/14px 'Courier Prime';padding:5px}
#calendar-swipe-zone>p,#calendar-swipe-zone .kal-gora,#calendar-swipe-zone>.absolute{display:none!important}
body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny{background:#2f2b28!important}body.night-mode .kw-scena{filter:brightness(.66) saturate(.92)}body.night-mode .kw-dzis{color:#ddd5c9!important}body.night-mode .kw-dzis b{color:#c9694f}
body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .kal-pasek{background:#6d2c1f!important}body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny #calendar-month-year{color:#eadcc0!important}
body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-cell>span:first-child{color:#ddd5c9!important}body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-cell.weekend>span:first-child,body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .cal-header:nth-child(6),body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .cal-header:nth-child(7){color:#c9694f!important}
body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-cell{border-color:#4a4540!important}body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-cell .cal-event-text{background:#6e5a34!important;color:#f0dfb8!important}body.night-mode .paper-sheet #calendar-swipe-zone.kal-scienny .calendar-cell .user-event{background:#5f5a55!important;color:#f1ede6!important}
body.night-mode .kw-info{background:#3a3530;border-color:#57504a}body.night-mode .kw-info p{color:#eadfcb;border-color:#57504a!important}body.night-mode .kw-info small,body.night-mode .kw-info .kw-r{color:#b9ad9a}body.night-mode .kal-marker{color:#cfc6b8!important}'''
JS='''([img,css])=>{const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
state.events={'25-5-2027':[{id:1,text:'Dentysta',recurrence:'none'}],'11-5-2027':[{id:2,text:'Zebranie',recurrence:'none'}],'20-5-2027':[{id:3,text:'Działka',recurrence:'none'}]};state.viewDate=new Date();wbUstaw('kalendarz');renderCalendar();
const z=document.getElementById('calendar-swipe-zone'),d=new Date(),sl=slonceWarszawa(d),sw=najblizszeSwieto(d),ile=Math.round((sw.dt-new Date(d.getFullYear(),d.getMonth(),d.getDate()))/864e5),ev=getEventsForDate(d.getDate(),d.getMonth()+1,d.getFullYear());
const dr=Math.round((new Date(d.getFullYear(),d.getMonth(),d.getDate())-new Date(d.getFullYear(),0,1))/864e5)+1;
z.insertAdjacentHTML('afterbegin',`<i class="kw-tas" style="left:-19px;transform:rotate(-38deg)"></i><i class="kw-tas" style="right:-19px;transform:rotate(38deg)"></i><img class="kw-scena" src="${img}"><div class="kw-dzis"><b>${d.toLocaleDateString('pl-PL',{weekday:'long'})}</b>${d.toLocaleDateString('pl-PL',{day:'numeric',month:'long'})}</div>`);
z.insertAdjacentHTML('beforeend',`<div class="kw-info"><p><small>Wezwania dziś</small>${ev.length}, ${ev[0].text}</p><p><small>Najbliższe święto</small>${sw.name}, ${ile===1?'jutro':ile+' dni'}</p><p><small>Wschód</small>${sl[0]}</p><p><small>Zachód</small>${sl[1]}</p><p class="kw-r">${dr}. dzień roku</p></div>`);
document.querySelectorAll('.cal-event-text').forEach(e=>{if(/Konstytucji/.test(e.textContent))e.textContent='Konstytucja 3 Maja'});return [sl,sw.name,ile,dr,document.documentElement.scrollWidth]}'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':370,'height':220},device_scale_factor=4); g.goto('http://localhost:8790/bud.html'); g.wait_for_timeout(700); im=Image.open(io.BytesIO(g.locator('#sc').screenshot())).convert('RGB'); im.save('b5.webp',quality=90); import os; print('obrazek',im.size,os.path.getsize('b5.webp')//1024,'KB')
    u=lambda f,t:'data:image/%s;base64,'%t+base64.b64encode(open(f,'rb').read()).decode()
    css=CSS2.replace('PAP',u('papier.png','png'))
    for noc in (0,1):
        pg=strona(b,viewport={'width':412,'height':915},has_touch=True,is_mobile=True,device_scale_factor=3,timezone_id='Europe/Warsaw',locale='pl-PL'); pg.clock.set_fixed_time(datetime.datetime(2027,5,25,8,0,tzinfo=datetime.timezone.utc)); wejdz(pg,noc=bool(noc)); print(pg.evaluate(JS,[u('b5.webp','webp'),css])); pg.wait_for_timeout(500); pg.evaluate('window.scrollTo(0,0)')
        pg.screenshot(path=f'ap_{noc}.png'); h=pg.evaluate("document.getElementById('calendar-swipe-zone').getBoundingClientRect().bottom"); pg.set_viewport_size({'width':412,'height':int(h+34)}); pg.wait_for_timeout(200); pg.screenshot(path=f'apc_{noc}.png'); print(h,pg.errs)
