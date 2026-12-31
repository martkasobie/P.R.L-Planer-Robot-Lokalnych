import sys; sys.path.insert(0,'/tmp')
from nav import *; from arw import D
from PIL import Image,ImageDraw,ImageFont
KA="#pane-editor{background:var(--ng)!important} .nt-arkusz{margin:12px 12px 14px!important} .nt-arkusz::before{border:12px solid transparent!important;border-image:url(grafika/notatnik-kartka.webp) 24 fill/12px stretch!important;filter:none!important;box-shadow:0 3px 8px rgba(0,0,0,.5)} "
LIN=lambda x,kol='#8d7a5a66': f"#note-editor{{line-height:28px!important;background:repeating-linear-gradient(transparent 0 27px,{kol} 27px 28px) 0 {x}px local}}"
V={0:('Teraz',''),1:('1  Ta sama kartka co przy czytaniu',KA),2:('2  Ta sama kartka, w linie',KA+LIN(5)+"#note-editor{margin:8px 0!important;padding:10px 19px!important}"),3:('3  Zeszyt w linie z marginesem',KA+LIN(5)+"#note-editor{margin:8px 0!important;padding:10px 16px 10px 46px!important} .nt-arkusz::after{content:'';position:absolute;left:36px;top:3px;bottom:3px;width:1.5px;background:#8c1c1c;opacity:.55}")}
fo=lambda n,s: ImageFont.truetype(f'/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_{n}.ttf',s)
with sync_playwright() as p:
    b=p.chromium.launch(); O=dict(viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
    for k,(t,c) in V.items():
        pg=strona(b,**O); wejdz(pg); pg.evaluate(D); pg.evaluate("state.notes[0].waz=true; state.notes[0].content+='<div><br></div><div>Blachę wyłożyć papierem. Ciasto przełożyć, wyrównać łyżką i posypać skórką.</div>'; renderArchiveFolders(); renderArchiveNotes(); openModalUI('archive-fullscreen'); loadNoteForEdit(1)")
        if c: pg.add_style_tag(content=c)
        pg.wait_for_timeout(600); pg.screenshot(path=f'/tmp/pi{k}.png'); print(pg.errs); pg.context.close()
    pg=strona(b,**O); wejdz(pg); pg.screenshot(path='/tmp/gora.png'); pg.context.close(); pg=strona(b,**O); wejdz(pg,noc=True); pg.screenshot(path='/tmp/gora2.png'); b.close()
S=Image.new('RGB',(4*640+40,1400),'#8a857c'); d=ImageDraw.Draw(S); d.text((36,12),'Pisanie: trzy warianty kartki',font=fo('gruby',48),fill='#f6efde')
for k,(t,_) in V.items(): x=36+k*640; d.text((x,88),t,font=fo('sredni',32),fill='#f6efde'); a=Image.open(f'/tmp/pi{k}.png').convert('RGB').resize((600,1221),Image.LANCZOS); S.paste('#1d1814',(x-5,139,x+605,1370)); S.paste(a,(x,144))
S.save('/home/claude/Pisanie - 3 warianty.png'); S.resize((1600,S.height*1600//S.width)).save('/tmp/a.png')
Z=Image.new('RGB',(1600,1000)); Z.paste(Image.open('/tmp/gora.png').convert('RGB').crop((0,0,786,1000)),(0,0)); Z.paste(Image.open('/tmp/gora2.png').convert('RGB').crop((0,0,786,1000)),(800,0)); Z.save('/tmp/b.png')
