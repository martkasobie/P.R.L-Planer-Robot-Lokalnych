import sys; sys.path.insert(0,'/tmp')
from nav import *
import json
NAW=[dict(id='a',gdy='Po śniadaniu',robie='Nauka',dni=[0,1,2,3,4],czas=45,min=15,godz='07:30',przyp=True,od='2026-12-21'),dict(id='b',gdy='Po obiedzie',robie='Spacer',dni=[0,1,2,3,4,5,6],czas=30,min=10,godz='16:00',przyp=True,od='2026-12-21'),dict(id='c',gdy='Przed snem',robie='Czytam książkę',dni=[0,1,2,3,4,5,6],czas=30,min=10,godz='21:00',przyp=True,od='2026-12-21'),dict(id='d',gdy='W wolnej chwili',robie='Rozciąganie',dni=[1,3,5],czas=15,min=5,godz='',przyp=False,od='2026-12-21')]
def przyg(pg,licz=True):
    pg.evaluate("()=>{for(const b of document.querySelectorAll('button,a')) if(/^\\s*Dyscyplina\\s*$/.test(b.textContent)){b.click();return}}"); pg.wait_for_timeout(500)
    pg.evaluate("([N,l])=>{const s=dStan();s.nawyki=N;s.od='2026-12-21';const d=todayYmd();s.log={[d]:{a:{min:45,godz:'07:52'}}};if(l)s.timer={id:'b',start:Date.now()-305000};dRender()}",[NAW,licz]); pg.wait_for_timeout(500)
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg); przyg(pg)
        r=pg.evaluate("(()=>{const r=document.getElementById('dysc-plan').getBoundingClientRect();return [r.y+scrollY,r.height]})()"); print(r,pg.errs)
        pg.screenshot(path='/tmp/pn_0.png',clip={'x':9,'y':r[0]-10,'width':394,'height':r[1]+20},full_page=True)
