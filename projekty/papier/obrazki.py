# Obrazki do wyboru: 5 papierów w Notatniku (pisanie i czytanie), 5 w Przeglądzie Porannym (strona i skrót na Dziś)
import sys; sys.path.insert(0,'/tmp')
from nav import *; from arw import D
import base64
from PIL import Image,ImageDraw,ImageFont
u=lambda n:'url(data:image/webp;base64,'+base64.b64encode(open(f'/tmp/pap2/{n}.webp','rb').read()).decode()+')'
N=['Teraz','1  Gładki maszynowy','2  Zeszytowy z włóknami','3  Cienki, prześwitujący','4  Listowy, prążkowany','5  Cienki, składany na cztery']
G=['Teraz','1  Gładki, najjaśniejszy','2  Zwykły gazetowy','3  Cienki, przebija druk','4  Makulaturowy z drobinkami','5  Cienki, lekko zmięty']
SZARA='''.gz-skrot{--papier:#dcd8d2!important} .gz-gazeta{border-color:#8b8781!important} .gs-kartka:nth-child(2){background:#b4b0a9!important} .gs-kartka:nth-child(3){background:#c8c4bd!important} .gs-krzyz path:not(.cz){fill:#e6e3dd!important} .gs-rog{filter:saturate(.12) brightness(1.06)}
.gs-przod:after{background:linear-gradient(0deg,rgba(44,41,37,.55),rgba(60,57,52,.16) 13px,rgba(255,255,252,.35) 28px,transparent 52px),linear-gradient(90deg,rgba(50,47,43,.2),transparent 5%,transparent 48.6%,rgba(60,57,52,.14) 49.8%,rgba(255,255,252,.36) 50.6%,transparent 53%,transparent 96%,rgba(50,47,43,.16))!important} .gz-has{color:#ece9e3!important}'''
def cn(k): return '' if not k else f".nt-arkusz::before,.viewer-paper::before,.viewer-paper::after{{border-image-source:{u('n%d'%k)}!important;border-image-slice:14 fill!important;border-image-width:7px!important}}"
def cg(k): return '' if not k else SZARA+f".gz-gazeta{{background:#dcd8d2 {u('g%d'%k)} 0 0/420px!important;background-blend-mode:normal!important}} .gs-spod,.gs-przod{{background:#dcd8d2 {u('g%d'%k)} 0 0/420px!important}}"
fo=lambda n,s: ImageFont.truetype(f'/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_{n}.ttf',s)
O=dict(viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
def plansza(plik,tyt,nazwy,rz,H1,H2,zb,kolumn=6,W=560):
    S=Image.new('RGB',(kolumn*(W+40)+32,150+H1+30+H2+30+380+36),'#8a857c'); d=ImageDraw.Draw(S); d.text((36,12),tyt,font=fo('gruby',50),fill='#f6efde')
    for k in range(kolumn):
        x=36+k*(W+40); d.text((x,90),nazwy[k],font=fo('sredni',33),fill='#f6efde')
        for (n,h,y) in ((rz[0],H1,146),(rz[1],H2,146+H1+30)):
            a=Image.open(f'/tmp/{n}{k}.png').convert('RGB'); a=a.resize((W,round(a.height*W/a.width)),Image.LANCZOS).crop((0,0,W,h)); S.paste(a,(x,y))
        a=Image.open(f'/tmp/{rz[0]}{k}.png').convert('RGB'); x0,y0=zb; S.paste(a.crop((x0,y0,x0+280,y0+190)).resize((W,380),Image.LANCZOS),(x,146+H1+30+H2+30))
    S.save(plik); return S
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in range(6):
        pg=strona(b,**O); wejdz(pg); pg.evaluate(D); pg.evaluate("state.notes[0].waz=true; state.notes[0].content+='<div><br></div><div>Blachę wyłożyć papierem. Ciasto przełożyć, wyrównać łyżką i posypać skórką.</div>'; renderArchiveFolders(); renderArchiveNotes(); openModalUI('archive-fullscreen'); loadNoteForEdit(1)")
        if k: pg.add_style_tag(content=cn(k)+cg(k))
        pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/np{k}.png')
        pg.evaluate("while(modalStack.length){const q=modalStack.length;exitArchive();if(modalStack.length>=q)break} viewNoteInternal(1)"); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/nc{k}.png'); print(k,pg.errs); pg.context.close()
        pg=strona(b,**O); wejdz(pg)
        if k: pg.add_style_tag(content=cg(k))
        pg.wait_for_timeout(1500); e=pg.locator('.gz-skrot').first; e.scroll_into_view_if_needed(); bb=e.bounding_box(); pg.evaluate(f"window.scrollBy(0,{bb['y']-120})"); pg.wait_for_timeout(500); bb=e.bounding_box(); pg.screenshot(path=f'/tmp/gd{k}.png',clip=dict(x=10,y=bb['y']-14,width=373,height=min(bb['height']+24,800-bb['y']+14)))
        pg.evaluate("wbUstaw('gazeta')"); pg.wait_for_timeout(1800); pg.evaluate("window.scrollTo(0,0)"); pg.screenshot(path=f'/tmp/gg{k}.png',clip=dict(x=10,y=150,width=373,height=650)); print(pg.errs); pg.context.close()
    b.close()
a=plansza('/home/claude/Notatnik - 5 papierow.png','Notatnik archiwalny: cieńszy papier (pisanie, czytanie, zbliżenie)',N,('np','nc'),1140,1140,(40,1040)); g=[Image.open(f'/tmp/gd{k}.png') for k in range(6)]; h=round(g[0].height*560/g[0].width)
c=plansza('/home/claude/Przeglad Poranny - 5 papierow.png','Przegląd Poranny: jasnoszary papier gazetowy (gazeta, strona Dziś, zbliżenie)',G,('gg','gd'),975,h,(470,1010))
for n,i in (('a',a),('b',c)): i.resize((1900,i.height*1900//i.width),Image.LANCZOS).save(f'/tmp/{n}.png')
