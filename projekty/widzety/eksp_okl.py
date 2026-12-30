import io,subprocess,time
from okladki2 import *
from przepisy import CP
from playwright.sync_api import sync_playwright
from PIL import Image
h,s=r2(); G='/home/claude/p.r.l-planer-robot-lokalnych/grafika/'
open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}{FD}body{{margin:0;padding:6px;background:none}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DD}<svg id="okl" viewBox="0 0 370 {h}" width="370" height="{h}" style="overflow:visible;display:block">{s}</svg>')
S=subprocess.Popen(['python3','-m','http.server','8790'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':400,'height':300},device_scale_factor=3); g.goto('http://localhost:8790/bud.html'); g.wait_for_timeout(800); g.evaluate("document.body.style.background='transparent'")
    i=Image.open(io.BytesIO(g.screenshot(clip={'x':2,'y':2,'width':382,'height':h+12},omit_background=True))); i.save(G+'zeszyt.webp',quality=84,method=6); print(i.size,h); b.close()
S.kill()
