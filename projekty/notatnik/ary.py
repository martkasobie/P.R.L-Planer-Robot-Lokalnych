import sys,base64; sys.path.insert(0,'/tmp')
import arx; from arx import *
u=lambda n: 'url(data:image/webp;base64,'+base64.b64encode(open(f'/tmp/pap/{n}.webp','rb').read()).decode()+')'
FO_=lambda n,s: ImageFont.truetype(f'/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_{n}.ttf',s)
JS3=JS_.replace(":pusw(15,22)}",":''}").replace("padding:10px 12px 9px 40px","padding:10px 12px 9px ${waz(n)?40:14}px")
assert JS3!=JS_
js=lambda k,extra='': '(()=>{const VAR=3,KROK="%s";%s;%s})()'%(k,JS3,extra)
def nowa(p):
    b=p.chromium.launch(); pg=strona(b,viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True); wejdz(pg); pg.evaluate(D); pg.add_style_tag(content=BAZA); pg.evaluate("renderArchiveFolders();renderArchiveNotes();openModalUI('archive-fullscreen')"); return b,pg
PAP4={1:('p1','28px','0 1px 1.5px rgba(60,40,15,.28)'),2:('p2','','0 2px 4px rgba(60,40,15,.4)'),3:('p3','','0 2.5px 5px rgba(60,40,15,.45)'),4:('p4','','')}
CZY={}
BEL='<div class="ndol" style="margin:0">%s</div>'
AK='<button class="nb on">Ważne</button><button class="nb">Przypnij</button><button class="nb">Edytuj</button><button class="nb">Zniszcz</button>'
TR_='''<p>1 kg twarogu, 6 jajek,<br>szklanka cukru, pół kostki masła, skórka z jednej pomarańczy.</p><p>Piec godzinę w 180 stopniach. Nie otwierać piekarnika!</p><p>Mama mówi, że najlepszy jest na drugi dzień.</p>'''
STO='<div style="text-align:right;font:400 14px \'Special Elite\';color:#1f1a15;transform:rotate(-3deg);opacity:.8;line-height:1.2">ZARCHIWIZOWANO<br>PRZEZ: OBYWATELKĘ</div>'
wst=lambda w,h,st: f'<svg width="{w}" height="{h}" viewBox="0 0 16 30" preserveAspectRatio="none" style="position:absolute;{st};filter:drop-shadow(0 1.5px 1.5px rgba(40,20,5,.45))"><path d="M0 0H16V30L8 23L0 30Z" fill="#8c1c1c"/><path d="M1.500 0V26" stroke="#fff" stroke-opacity=".18" stroke-width=".8"/></svg>'
cz=lambda s,x='': f'<style>.R p{{margin:0 0 1em}}</style><div class="R" style="font:400 17.5px \'Courier Prime\';line-height:1.55;color:#1f1a15;{x}">{s}</div>'
TT=lambda f='',t='Sernik babci Zosi': f'<div style="font:700 29px Oswald;color:#8c1c1c;text-transform:uppercase;line-height:1.15;{f}">{t}</div>'
MA="font:400 13px 'Courier Prime';color:#5f5241"
ZAM='<button style="width:100%;background:#8c1c1c;color:#f6ecd4;font:700 16px Oswald;letter-spacing:1px;padding:11px;margin-top:9px">ZAMKNIJ</button>'
def czyt():
    ram=lambda bg,s: f'<div style="position:fixed;inset:0;z-index:100000;background:{bg};overflow:hidden">{s}</div>'; dol='position:absolute;left:16px;right:16px;bottom:16px'
    linki=lambda k,l=('WAŻNE','PRZYPNIJ','EDYTUJ','ZNISZCZ'): ''.join(f'<span style="font:500 14px Oswald;letter-spacing:.7px;color:{"#c0392b" if 0 else ("#8c1c1c" if i==0 else k)};border-bottom:1.5px solid {"#8c1c1c" if i==0 else k};padding:3px 1px">{t}</span>' for i,t in enumerate(l))
    r={}
    # 1 cała kartka na ekranie
    r[1]=ram(f'{u("c1")} center/100% 100%,#efe6d2',wst(24,54,'right:26px;top:0')+f'<div style="padding:30px 26px"><div style="{MA}">31.12.2026 &nbsp; #ciasto</div>{TT("margin:4px 60px 14px 0;font-size:31px")}<div style="border-top:3px double #1f1a15;margin-bottom:20px"></div>{cz(TR_,"font-size:18.5px;line-height:1.6")}</div><div style="position:absolute;right:28px;bottom:96px">{STO}</div><div style="position:absolute;left:0;right:0;bottom:0;padding:16px 22px 20px;border-top:1.5px solid #1f1a15;display:flex;justify-content:space-between;align-items:center"><span style="font:700 15px Oswald;letter-spacing:.7px;color:#1f1a15">◀ SPIS</span>{linki("#1f1a15")}</div>')
    # 2 list złożony na trzy
    r[2]=ram('#2a2420',f'<div style="position:absolute;left:16px;top:18px;width:361px;height:654px;background:{u("c2")} center/100% 100%;box-shadow:0 5px 14px rgba(0,0,0,.6)">{wst(24,50,"right:24px;top:-5px")}<div style="padding:28px 26px"><div style="display:flex;justify-content:space-between;{MA};padding-right:52px"><span>31.12.2026</span><span>#ciasto</span></div><div style="font:700 21px \'Courier Prime\';color:#8c1c1c;text-align:center;margin:30px 0 26px"><span style="border-bottom:2px solid #8c1c1c;padding-bottom:2px">SERNIK BABCI ZOSI</span></div>{cz(TR_)}</div><div style="position:absolute;right:26px;bottom:30px">{STO}</div></div><div style="{dol}">{BEL%AK}{ZAM}</div>')
    # 3 w teczce
    r[3]=ram('#2a2420',f'<div style="position:absolute;left:0;right:0;top:14px;height:800px;background:{u("t1")} center/100% 100%"></div><div style="position:absolute;left:34px;top:22px;width:130px;text-align:center;font:700 14px \'Courier Prime\';color:#1f1a15">PRZEPISY</div><div style="position:absolute;left:14px;right:14px;top:56px;height:604px;background:{u("c3")} center/100% 100%;box-shadow:0 2px 6px rgba(50,30,5,.5)">{wst(24,50,"right:24px;top:-6px")}<div style="padding:26px 24px">{TT("margin-right:50px")}<div style="{MA};margin:4px 0 12px">31.12.2026 &nbsp; #ciasto</div><div style="border-top:1.5px solid #1f1a15;margin-bottom:18px"></div>{cz(TR_)}</div><div style="position:absolute;right:24px;bottom:26px">{STO}</div></div><div style="{dol}">{BEL%AK}{ZAM}</div>')
    # 4 druk urzędowy
    kom=lambda a,b,w: f'<div style="flex:{w};padding:5px 9px 6px;border-right:1px solid #1f1a15"><div style="font:500 9.5px Oswald;letter-spacing:.8px;color:#5f5241">{a}</div><div style="font:700 14px \'Courier Prime\';color:#1f1a15">{b}</div></div>'
    pie='<svg width="128" height="50" style="position:absolute;left:24px;bottom:34px;transform:rotate(-7deg);opacity:.8" viewBox="0 0 128 50"><rect x="3" y="8" width="122" height="34" fill="none" stroke="#1f1a15" stroke-width="2.600"/><rect x="7" y="12" width="114" height="26" fill="none" stroke="#1f1a15" stroke-width=".8"/><text x="65" y="31.500" text-anchor="middle" style="font:700 18px Oswald;letter-spacing:1.500px" fill="#1f1a15">ARCHIWUM</text></svg>'
    r[4]=ram('#2a2420',f'<div style="position:absolute;left:16px;top:18px;width:361px;height:654px;background:{u("c4")} center/100% 100%;filter:drop-shadow(0 4px 7px rgba(0,0,0,.6))">{wst(24,50,"right:24px;top:-3px")}<div style="padding:62px 20px 0"><div style="display:flex;border:1.5px solid #1f1a15;border-right:0">{kom("DATA","31.12.2026",1.15)}{kom("TECZKA","PRZEPISY",1)}{kom("TAGI","#ciasto",.95).replace("1px solid","1.5px solid")}</div><div style="border:1.5px solid #1f1a15;border-top:0;padding:14px 12px 380px;height:470px;box-sizing:border-box">{TT("font-size:25px;margin-bottom:12px")}{cz(TR_,"font-size:17px")}</div></div><div style="position:absolute;left:20px;top:27px;font:700 17px Oswald;letter-spacing:1px;color:#1f1a15">NOTATKA SŁUŻBOWA</div>{pie}<div style="position:absolute;right:26px;bottom:34px">{STO.replace("14px","13px")}</div></div><div style="{dol}">{BEL%AK}{ZAM}</div>')
    # 5 plik kartek, przewracanie
    st=''.join(f'<div style="position:absolute;left:{16+dx}px;top:{26+dy}px;width:361px;height:600px;background:{u("c3")} center/100% 100%;transform:rotate({ro}deg);box-shadow:0 2px 6px rgba(0,0,0,.5);filter:brightness({br})"></div>' for dx,dy,ro,br in ((4,14,1.3,.82),(-3,9,-.9,.9)))
    r[5]=ram('#2a2420',st+f'<div style="position:absolute;left:16px;top:22px;width:361px;height:604px;background:{u("c3")} center/100% 100%;box-shadow:0 3px 9px rgba(0,0,0,.55)">{wst(24,50,"right:24px;top:-5px")}<div style="padding:26px 26px">{TT("margin-right:50px")}<div style="{MA};margin:4px 0 12px">31.12.2026 &nbsp; #ciasto</div><div style="border-top:3px double #1f1a15;margin-bottom:18px"></div>{cz(TR_)}</div><div style="position:absolute;right:26px;bottom:28px">{STO}</div></div><div style="position:absolute;left:22px;right:22px;top:645px;display:flex;justify-content:space-between;align-items:center;font:500 14px Oswald;letter-spacing:.7px;color:#efe6d2"><span>◀ POPRZEDNIA</span><span style="font:400 13px \'Courier Prime\';color:#b9a986">1 z 26</span><span>NASTĘPNA ▶</span></div><div style="{dol}">{BEL%AK}{ZAM}</div>')
    return r
def plansza(im,nap,tyt,plik):
    n=len(im); S=Image.new('RGB',(n*620+50,1470),'#8a857c'); d=ImageDraw.Draw(S); d.text((36,14),tyt,font=FO_('gruby',46),fill='#f6efde')
    for i,(a,t) in enumerate(zip(im,nap)): x=36+i*620; d.text((x,90),t,font=FO_('sredni',31),fill='#f6efde'); a=Image.open(a).convert('RGB').resize((580,1181),Image.LANCZOS); S.paste('#1d1814',(x-5,141,x+585,1332)); S.paste(a,(x,146))
    S=S.crop((0,0,S.width,1372)); S.save(plik); return S
if __name__=='__main__':
    with sync_playwright() as p:
        b,pg=nowa(p); pg.evaluate(js('spis')); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/y0.png'); b.close()
        for k,(im,_,cn) in PAP4.items():
            b,pg=nowa(p); pg.evaluate("loadNoteForEdit(1)"); pg.evaluate(js('pisz')); r='38%' if k==2 else ''
            pg.evaluate("([bg,cn,k])=>{const e=document.getElementById('note-editor'),p=document.getElementById('pane-editor');p.style.setProperty('background','#cdbd98','important');e.style.cssText='margin:10px;width:auto;max-width:none;padding:20px 20px 20px '+(k==2?'22px':'20px')+'!important;line-height:'+(k==2?'30.4px':'28px')+'!important;font-size:17px!important';e.style.setProperty('background',bg+' center/100% 100%','important');if(cn)e.style.boxShadow=cn;if(k==4)e.style.filter='drop-shadow(0 1px 0 #b9a47a) drop-shadow(0 2px 0 #a28c60) drop-shadow(0 5px 5px rgba(50,30,5,.5))';if(k==1){e.style.transform='rotate(-.4deg)'}}",[u(im),cn,k]); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/y{k}.png'); print(pg.errs); b.close()
        for k,h in czyt().items(): b,pg=nowa(p); pg.evaluate("h=>document.body.insertAdjacentHTML('beforeend',h)",h); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/r{k}.png'); b.close()
    A_=plansza([f'/tmp/y{k}.png' for k in range(5)],('Spis: zakładka tylko przy ważnych','1  Cienka przebitka, 30 g','2  Zeszytowa w kratkę, 60 g','3  Szara makulaturowa, 80 g','4  Gruba czerpana, 200 g'),'Pisanie: cztery gramatury papieru','/home/claude/Notatnik - papier do pisania.png')
    B_=plansza([f'/tmp/r{k}.png' for k in range(1,6)],('A  Cała kartka na ekranie','B  List złożony na trzy','C  Kartka w teczce','D  Druk urzędowy','E  Plik kartek'),'Czytanie: pięć pomysłów','/home/claude/Notatnik - czytanie.png')
    Z=Image.new('RGB',(1890,830)); w=1890; a=A_.resize((w,A_.height*w//A_.width),Image.LANCZOS); a.save('/tmp/ya.png'); B_.resize((w,B_.height*w//B_.width),Image.LANCZOS).save('/tmp/yb.png')
