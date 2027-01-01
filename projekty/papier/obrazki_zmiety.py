# Obrazki do wyboru: 5 papierów w Notatniku (pisanie i czytanie), 5 w Przeglądzie Porannym (strona i skrót na Dziś)
import sys; sys.path.insert(0,'/tmp')
from nav import *; from arw import D
import base64
from PIL import Image,ImageDraw,ImageFont
u=lambda n:'url(data:image/webp;base64,'+base64.b64encode(open(f'/tmp/pap2/{n}.webp','rb').read()).decode()+')'
N=['Teraz','1  Gładki maszynowy','2  Zeszytowy z włóknami','3  Cienki, prześwitujący','4  Listowy, prążkowany','5  Cienki, składany na cztery']
G=['Gładki, najjaśniejszy (wybrany)','1  Kilka miękkich zagięć','2  Zmięty i wyprostowany','3  Drobno pognieciony']
SZARA='''.gz-skrot{--papier:#dcd8d2!important} .gz-gazeta{border-color:#8b8781!important} .gs-kartka:nth-child(2){background:#b4b0a9!important} .gs-kartka:nth-child(3){background:#c8c4bd!important} .gs-krzyz path:not(.cz){fill:#e6e3dd!important} .gs-rog{filter:saturate(.12) brightness(1.06)}
.gs-przod:after{background:linear-gradient(0deg,rgba(44,41,37,.55),rgba(60,57,52,.16) 13px,rgba(255,255,252,.35) 28px,transparent 52px),linear-gradient(90deg,rgba(50,47,43,.2),transparent 5%,transparent 48.6%,rgba(60,57,52,.14) 49.8%,rgba(255,255,252,.36) 50.6%,transparent 53%,transparent 96%,rgba(50,47,43,.16))!important} .gz-has{color:#ece9e3!important}'''
def cn(k): return '' if not k else f".nt-arkusz::before,.viewer-paper::before,.viewer-paper::after{{border-image-source:{u('n%d'%k)}!important;border-image-slice:14 fill!important;border-image-width:7px!important}}"
def cg(k): return SZARA+f".gz-gazeta{{background:#dcd8d2 {u(['g1','z1','z2','z3'][k])} 0 0/420px!important;background-blend-mode:normal!important}} .gs-spod,.gs-przod{{background:#dcd8d2 {u(['g1','z1','z2','z3'][k])} 0 0/420px!important}}"
fo=lambda n,s: ImageFont.truetype(f'/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_{n}.ttf',s)
O=dict(viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
def plansza(plik,tyt,nazwy,rz,H1,H2,zb,kolumn=6,W=560):
    S=Image.new('RGB',(kolumn*(W+40)+32,150+H1+30+H2+30+380+36),'#8a857c'); d=ImageDraw.Draw(S); d.text((36,12),tyt,font=fo('gruby',50),fill='#f6efde')
    for k in range(kolumn):
        x=36+k*(W+40); d.text((x,90),nazwy[k],font=fo('sredni',33),fill='#f6efde')
        for (n,h,y) in ((rz[0],H1,146),(rz[1],H2,146+H1+30)):
            a=Image.open(f'/tmp/{n}{k}.png').convert('RGB'); a=a.resize((W,round(a.height*W/a.width)),Image.LANCZOS).crop((0,0,W,h)); S.paste(a,(x,y))
        a=Image.open('/tmp/pap2/'+['g1','z1','z2','z3'][k]+'.webp').convert('RGB'); S.paste(a.resize((W,W),Image.LANCZOS).crop((0,90,W,470)),(x,146+H1+30+H2+30))
    S.save(plik); return S
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in range(4):
        pg=strona(b,**O); wejdz(pg); pg.add_style_tag(content=cg(k))
        pg.wait_for_timeout(1500); e=pg.locator('.gz-skrot').first; e.scroll_into_view_if_needed(); bb=e.bounding_box(); pg.evaluate(f"window.scrollBy(0,{bb['y']-120})"); pg.wait_for_timeout(500); bb=e.bounding_box(); pg.screenshot(path=f'/tmp/gd{k}.png',clip=dict(x=10,y=bb['y']-14,width=373,height=min(bb['height']+24,800-bb['y']+14)))
        pg.evaluate("wbUstaw('gazeta')"); pg.wait_for_timeout(1800); pg.evaluate("window.scrollTo(0,0)"); pg.screenshot(path=f'/tmp/gg{k}.png',clip=dict(x=10,y=150,width=373,height=650)); print(pg.errs); pg.context.close()
    b.close()
g=Image.open('/tmp/gd0.png'); h=round(g.height*560/g.width); c=plansza('/home/claude/Przeglad Poranny - lekko zmiety.png','Przegląd Poranny: najjaśniejszy papier, lekko zmięty',G,('gg','gd'),975,h,(450,960),4); c.resize((1700,c.height*1700//c.width),Image.LANCZOS).save('/tmp/a.png')
