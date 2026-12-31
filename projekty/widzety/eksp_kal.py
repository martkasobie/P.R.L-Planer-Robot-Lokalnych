# Eksport grafiki kalendarza: 4 pory roku bez daty, karteczka i cyfry
import io,os,subprocess
from kalwid import *
from playwright.sync_api import sync_playwright
from PIL import Image
G='/home/claude/p.r.l-planer-robot-lokalnych/grafika/'; os.makedirs(G,exist_ok=True)
U=40
def cy(t):
    q=F(1,300+int(t)); cyfry(q,t,.17*U,.13*U,1.6*U); return f'<svg id="cyf{t}" viewBox="0 0 {1.34*U} {1.9*U}" width="{1.34*U}" height="{1.9*U}">{q.o}</svg>'
def ka():
    q=F(1,77); w,h=122,80; F.darty(q,[(4,6),(4+(w-8)*.5,3),(w-4,4),(w-3,h*.5),(w-4,h-4),(w*.45,h-3),(5,h-5),(3,h*.4)],'#efe4c8',1.6); return f'<svg id="karteczka" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{q.o}</svg>'
sc=''.join(f'<div class="v" id="s{p}" style="width:370px;height:220px;box-shadow:none;background:none">{scen(f,370)}<u class="vst s"></u></div>' for p,f in SCE.items())
open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{CX}body{{margin:0;background:none}}svg{{display:block}}.vst.s{{background:linear-gradient(90deg,rgba(140,95,45,.28),transparent 6% 94%,rgba(140,95,45,.28)),url(papier.png) 0 0/300px,#fbf3e0}}.vst.s:before{{display:none}}</style>{DEF}{sc}{ka()}{"".join(cy(str(i)) for i in range(10))}')
S=subprocess.Popen(['python3','-m','http.server','8790'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
import time; time.sleep(1)
NZ={'Z':'zima','W':'wiosna','L':'lato','J':'jesien'}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':400,'height':900},device_scale_factor=3); g.goto('http://localhost:8790/bud.html'); g.wait_for_timeout(900)
    for k,n in NZ.items(): Image.open(io.BytesIO(g.locator('#s'+k).screenshot())).convert('RGB').save(f'{G}kal-{n}.webp',quality=84,method=6)
    Image.open(io.BytesIO(g.locator('#karteczka').screenshot(omit_background=True))).save(f'{G}kal-karteczka.webp',quality=88,method=6)
    for i in range(10): Image.open(io.BytesIO(g.locator(f'#cyf{i}').screenshot(omit_background=True))).save(f'{G}cyfra-{i}.webp',quality=88,method=6)
    b.close()
S.kill()
