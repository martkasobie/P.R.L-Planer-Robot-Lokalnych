import sys,json,math,html; sys.path.insert(0,'/tmp')
from nav import *
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/p.r.l-planer-robot-lokalnych/'
W=json.load(open(R+'gazeta/wydania.json')); W=W if isinstance(W,list) else W['wydania']; w=sorted(W,key=lambda q:q['data'])[-1]
A=w['artykuly']; NAG=html.escape(re.sub(r'^([\w ]{3,24})/ ',r'\1: ',A[0]['tytul'])); TX=' '.join(a.get('wstep','') or '' for a in A)
if len(TX)<900: TX=' '.join((a.get('wstep') or '') for q in sorted(W,key=lambda q:q['data'])[-4:] for a in q['artykuly'])
TX=html.escape(TX.replace('\n',' ')); print(w['data'],len(A),NAG,len(TX))
DOL='<div class="gd"><span><img src="moneta-1zl.png">Portfel: <b>0,00 zł</b></span><i>Czytaj gazetę</i></div>'
CSS='''
.pap{background:#e2d8c0 url(grafika/papier.webp) 0 0/420px;background-blend-mode:multiply}
.gd{display:flex;justify-content:space-between;align-items:center;font:400 13px 'Courier Prime',monospace;color:#1c1917}.gd span{display:flex;align-items:center;gap:6px}.gd img{width:28px;height:28px}.gd b{font:700 15px Oswald}.gd i{font:700 14px Oswald;letter-spacing:.7px;text-transform:uppercase;background:#1c1917;color:#f3ead6;padding:9px 14px;font-style:normal}
.mt{font:400 30px/1 'Abril Fatface',serif;color:#8c1c1c;white-space:nowrap;letter-spacing:-.3px}
.dr{font:400 7.6px/9.4px 'Old Standard TT',serif;text-align:justify;hyphens:auto;color:#2a2520;overflow:hidden}
/* 1: złożona na pół */
.n1{position:relative;margin:14px 6px 16px 2px;transform:rotate(-1.1deg);filter:drop-shadow(0 5px 6px rgba(40,28,14,.4)) drop-shadow(0 1px 1px rgba(40,28,14,.4))}
.n1 .w{position:absolute;inset:0;border-radius:1px 2px 12px 9px}.n1 .f{position:relative;height:252px;overflow:hidden;border-radius:1px 1px 9px 9px;padding:12px 13px 0 14px}
.n1 .f:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 78%,rgba(255,250,235,.35) 88%,rgba(90,66,36,.18) 94%,rgba(60,42,20,.62) 100%),linear-gradient(90deg,rgba(70,50,26,.22),transparent 5%,transparent 48.6%,rgba(80,58,30,.16) 49.8%,rgba(255,252,240,.4) 50.6%,transparent 53%,transparent 96%,rgba(70,50,26,.16));pointer-events:none}
.gr{display:flex;justify-content:space-between;border-top:3px double #1c1917;border-bottom:2px solid #1c1917;padding:3px 0 2px;margin-top:6px;font:500 9px Oswald;letter-spacing:.4px}
.n1 h4{margin:8px 0 6px;font:700 20px/1.13 Oswald;text-transform:uppercase;letter-spacing:-.1px}
.n1 .k{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:9px}.n1 .k .dr{height:120px}.n1 .k .dr+.dr{border-left:1px solid #1c1917;padding-left:8px}.n1 .k img{width:100%;mix-blend-mode:multiply;border:1px solid #1c1917}
/* 2: rulon ze sznurkiem */
.n2{position:relative;margin:12px 0 14px}.n2 svg{display:block;width:100%;overflow:visible}
.tg{position:relative;margin:-16px 10px 0 46px;padding:11px 14px 11px 34px;background:#d9c49a url(grafika/papier.webp) 60px 30px/420px;background-blend-mode:multiply;clip-path:polygon(16px 0,100% 0,100% 100%,16px 100%,0 calc(100% - 20px),0 20px);transform:none}
.tgo{transform:rotate(1deg);filter:drop-shadow(0 3px 4px rgba(40,28,14,.4));position:relative}.tgo:after{content:"";position:absolute;left:56px;top:-3px;margin-top:calc(24px);width:11px;height:11px;border-radius:50%;background:#cbbfaf;box-shadow:0 0 0 3px #a3372a,inset 0 1px 2px rgba(0,0,0,.6)}
.tg small{display:block;font:500 10.5px Oswald;letter-spacing:.8px;color:#8c1c1c;text-transform:uppercase}.tg b{display:block;font:700 17px/1.18 Oswald;margin-top:3px}
/* 3: skrzynka na listy */
.n3{position:relative;height:346px;margin:6px 0 12px}
.n3 .g{position:absolute;left:44px;top:4px;width:262px;height:216px;transform:rotate(-2.6deg);filter:drop-shadow(3px 2px 3px rgba(40,28,14,.42))}
.n3 .g .w{position:absolute;inset:0;border-radius:7px 7px 0 0}.n3 .g .f{position:relative;height:100%;border-radius:7px 7px 0 0;padding:13px 13px;overflow:hidden}
.n3 .g .f:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(60,42,20,.5),rgba(255,250,235,.3) 4%,transparent 9%,transparent 62%,rgba(40,28,14,.45) 74%),linear-gradient(90deg,rgba(70,50,26,.25),transparent 6%,transparent 94%,rgba(70,50,26,.2))}
.n3 .g h4{font:700 14px/1.17 Oswald;text-transform:uppercase;margin:7px 0 6px}.n3 .g .mt{font-size:24px}
.n3 .b{position:absolute;left:0;right:0;bottom:0;height:192px}.n3 .b svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.n3 .gd{position:absolute;left:20px;right:20px;bottom:17px;color:#efe6cf}.n3 .gd i{background:#8c1c1c;box-shadow:0 2px 0 #4c0f0f,0 3px 5px rgba(0,0,0,.5)}
'''
def warstwy(l,cien): return ''.join(f'<div class="w pap" style="transform:translate({x}px,{y}px) rotate({r}deg);box-shadow:inset 0 0 0 .6px rgba(70,50,26,.55);filter:brightness({j})"></div>' for x,y,r,j in l)
GR='<div class="gr"><span>ROK I • NR 366</span><span>CZWARTEK, 31 GRUDNIA 2026</span><span>CENA 1 ZŁ</span></div>'
def n1():
    t=TX; return f'''<div class="n1">{warstwy([(6,4,.5,.86),(4.5,5,.2,.95),(3.2,2.6,.35,.9),(1.6,2.8,.1,.97)],1)}<div class="f pap"><div class="mt" style="font-size:30.5px;text-align:center;margin:0 -6px">PRZEGLĄD PORANNY</div>{GR}<h4>{NAG}</h4><div class="k"><div class="dr">{t[:620]}</div><div class="dr">{t[620:1250]}</div><img src="grafika/gaz-archeologia.png"></div></div></div>{DOL}'''
def n2():
    cx,cy,r=0,64,52; wi=[]; slowa=TX.split(' ')
    # druk owija się wokół rulonu: przy brzegach wiersze robią się coraz niższe
    poz=0; kol=[(24,58),(88,58),(152,58),(216,24),(262,44)]
    for i,th in enumerate(range(-84,88,7)):
        if -36<th<30: continue
        a=math.radians(th); y=cy+r*math.sin(a); c=math.cos(a)
        for x,sz in kol:
            s=TX[poz:poz+int(sz/3.05)]; poz=(poz+len(s))%(len(TX)-60); wi.append(f'<text transform="translate({x} {y+2.2*c:.1f}) scale(1 {max(c,.12):.2f})" font-family="Old Standard TT" font-size="6.6" fill="#2a2520" textLength="{sz}" lengthAdjust="spacingAndGlyphs">{s}</text>')
    sp='M318 64'+''.join(f' L{318+(1.2+13*q/110)*math.cos(q*.2):.1f} {64+(3+46*q/110)*math.sin(q*.2):.1f}' for q in range(0,111))
    szn=lambda x,k: f'<path d="M{x} 12.5C{x+6} 34 {x+6} 94 {x-1} 115.5" fill="none" stroke="{k}" stroke-width="3.2"/><path d="M{x} 12.5C{x+6} 34 {x+6} 94 {x-1} 115.5" fill="none" stroke="#ead9b4" stroke-width="3.2" stroke-dasharray="2.4 3.2"/>'
    svg=f'''<svg viewBox="0 0 350 128"><defs><linearGradient id="ru" x2="0" y2="1"><stop offset="0" stop-color="#4a3418" stop-opacity=".62"/><stop offset=".13" stop-color="#6b4d27" stop-opacity=".2"/><stop offset=".33" stop-color="#fffaf0" stop-opacity=".5"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset=".85" stop-color="#4a3418" stop-opacity=".34"/><stop offset="1" stop-color="#2e1f0c" stop-opacity=".72"/></linearGradient>
    <pattern id="pa" width="420" height="420" patternUnits="userSpaceOnUse"><rect width="420" height="420" fill="#e2d8c0"/><image href="grafika/papier.webp" width="420" height="420" style="mix-blend-mode:multiply"/></pattern><filter id="ci" x="-10%" y="-20%" width="120%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#28190a" flood-opacity=".5"/></filter></defs>
    <g filter="url(#ci)"><path id="cy" d="M18 12H318A15 52 0 0 1 318 116H18A9 52 0 0 1 18 12Z" fill="url(#pa)"/></g>{''.join(wi)}
    <g transform="translate(24 47.500) scale(1 .96)"><path d="M0 -11H274M0 31H274" stroke="#1c1917" stroke-width="1.600"/><path d="M0 -13.500H274M0 33.500H274" stroke="#1c1917" stroke-width=".6"/><text y="22" font-family="Abril Fatface" font-size="31" fill="#8c1c1c" textLength="272" lengthAdjust="spacingAndGlyphs">PRZEGLĄD PORANNY</text></g>
    <path d="M18 12H318A15 52 0 0 1 318 116H18A9 52 0 0 1 18 12Z" fill="url(#ru)"/><path d="M20 108.500H316" stroke="#4a3418" stroke-width=".9" opacity=".6"/><path d="M20 110H316" stroke="#fff6e0" stroke-width=".6" opacity=".6"/>
    <ellipse cx="318" cy="64" rx="15" ry="52" fill="#cdbf9f"/><ellipse cx="318" cy="64" rx="15" ry="52" fill="none" stroke="#7a6237" stroke-width="1"/><path d="{sp}" fill="none" stroke="#5a4320" stroke-width=".9" opacity=".85"/><ellipse cx="317" cy="64" rx="2.600" ry="8" fill="#2e1f0c" opacity=".85"/>
    <g style="filter:drop-shadow(1px 1px 1px rgba(30,18,6,.6))">{szn(66,'#a3372a')}{szn(72,'#a3372a')}<path d="M72 92C52 82 40 92 46 100S66 100 72 95C80 86 98 82 100 92S84 103 73 95M71 95C66 104 62 112 60 124M74 95C80 104 78 112 66 125" fill="none" stroke="#a3372a" stroke-width="2.600"/><path d="M72 92C52 82 40 92 46 100S66 100 72 95C80 86 98 82 100 92S84 103 73 95M71 95C66 104 62 112 60 124M74 95C80 104 78 112 66 125" fill="none" stroke="#ead9b4" stroke-width="2.600" stroke-dasharray="2 2.800"/><rect x="68.500" y="90.500" width="8" height="8" rx="3" fill="#a3372a"/></g></svg>'''
    return f'''<div class="n2">{svg}<div class="tgo"><div class="tg" style="margin-left:46px;margin-top:-6px"><small>31 grudnia 2026 • cena 1 zł</small><b>{NAG}</b></div></div></div>{DOL}'''
def n3():
    nit=lambda x,y: f'<circle cx="{x}" cy="{y}" r="4" fill="url(#ni)" stroke="#1c1917" stroke-width=".7"/><path d="M{x-2.2} {y+1.4}L{x+2.2} {y-1.4}" stroke="#1c1917" stroke-width=".9"/>'
    b=f'''<svg viewBox="0 0 350 192" preserveAspectRatio="none"><defs><linearGradient id="bl" x2="0" y2="1"><stop offset="0" stop-color="#6e665c"/><stop offset=".5" stop-color="#5a534b"/><stop offset="1" stop-color="#443e38"/></linearGradient><radialGradient id="ni" cx=".35" cy=".3"><stop offset="0" stop-color="#d8d0c0"/><stop offset="1" stop-color="#5a5248"/></radialGradient><linearGradient id="kl" x2="0" y2="1"><stop offset="0" stop-color="#8d8477"/><stop offset=".5" stop-color="#6d655a"/><stop offset="1" stop-color="#4a443d"/></linearGradient>
    <filter id="sz" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 -.16"/><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="c3" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#1a1208" flood-opacity=".5"/></filter></defs>
    <g filter="url(#c3)"><path d="M6 1H28L34 13H316L322 1H344Q349 1 349 6V184Q349 190 343 190H7Q1 190 1 184V6Q1 1 6 1Z" fill="url(#bl)" stroke="#2a2622"/></g><path d="M6 1H28L34 13H316L322 1H344Q349 1 349 6V184Q349 190 343 190H7Q1 190 1 184V6Q1 1 6 1Z" fill="#000" filter="url(#sz)" opacity=".5"/><path d="M4 5.500Q4 3.500 6 3.500H27L33 15.500H317L323 3.500H344" fill="none" stroke="#a89e8e" stroke-width="1.200" opacity=".8"/>
    <rect x="26" y="15" width="298" height="25" rx="3" fill="url(#kl)" stroke="#2a2622"/><path d="M28 17H322" stroke="#c3b9a8" opacity=".7"/><text x="175" y="33" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="13" letter-spacing="5" fill="#1c1917" opacity=".8">LISTY I GAZETY</text>
    <g transform="translate(70 53)"><rect width="210" height="66" rx="3" fill="#f3ead6" stroke="#1c1917" stroke-width="1.500"/><rect x="3.500" y="3.500" width="203" height="59" rx="1.500" fill="none" stroke="#8c1c1c" stroke-width="1.200"/><text x="105" y="21" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="11" letter-spacing="1.500" fill="#8c1c1c">31 GRUDNIA • NOWE WYDANIE</text><text x="105" y="42" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="17" fill="#1c1917">Jan Kowalski</text><text x="105" y="56" text-anchor="middle" font-family="Courier Prime" font-size="10.500" fill="#4a4030">cena 1 zł • dziś 1 bezpłatny</text></g>
    {nit(16,28)}{nit(334,28)}{nit(16,176)}{nit(334,176)}{nit(78,86).replace('r="4"','r="2.6"')}{nit(272,86).replace('r="4"','r="2.6"')}
    <circle cx="308" cy="86" r="10" fill="url(#ni)" stroke="#1c1917"/><rect x="306.600" y="80" width="2.800" height="12" rx="1.200" fill="#1c1917"/></svg>'''
    return f'''<div class="n3"><div style="position:absolute;left:30px;right:30px;top:148px;height:24px;background:#171411"></div><div class="g">{warstwy([(5,2,.8,.86),(3.4,1.2,.4,.95),(-2.5,1.5,-.5,.9)],1)}<div class="f pap"><div class="mt">PRZEGLĄD PORANNY</div>{GR.replace('CZWARTEK, 31 GRUDNIA 2026','31 GRUDNIA 2026')}<h4>{NAG}</h4><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><div class="dr" style="height:90px">{TX[:400]}</div><div class="dr" style="height:90px">{TX[400:800]}</div></div></div></div><div class="b">{b}{DOL}</div></div>'''
if __name__=='__main__':
    import subprocess,time
    S=subprocess.Popen(['python3','-m','http.server','8765','-d',R],stdout=-3,stderr=-3); time.sleep(1); im=[]
    try:
        with sync_playwright() as p:
            b=p.chromium.launch()
            for f in (n1,n2,n3):
                pg=strona(b,viewport={'width':390,'height':1100},is_mobile=True,has_touch=True,device_scale_factor=2.5,locale='pl-PL'); wejdz(pg)
                pg.evaluate("([h,c])=>{const s=document.createElement('style');s.textContent=c+'#gazeta-skrot{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;transform:none!important}#gazeta-skrot:before,#gazeta-skrot:after{display:none!important}';document.head.appendChild(s);const e=document.getElementById('gazeta-skrot');window.renderGazetaSkrot=()=>{};e.innerHTML=h;state.tasks=['Zadzwonić do urzędu','Odebrać paczkę'].map((t,i)=>({id:i+1,text:t,department:'ogolny',done:false}));renderTasks();window.scrollTo(0,e.getBoundingClientRect().top+scrollY-250)}",[f(),CSS]); pg.wait_for_timeout(900)
                pg.screenshot(path=f'/tmp/n{len(im)}.png',clip={'x':0,'y':60,'width':390,'height':760}); im.append(Image.open(f'/tmp/n{len(im)}.png').convert('RGB')); print(pg.errs)
    finally: S.kill()
    F=lambda z: ImageFont.truetype(R+'apk/android/app/src/main/res/font/oswald_gruby.ttf',z); w0,h0=im[0].size
    O=Image.new('RGB',(3*(w0+40)+40,h0+150),'#4a4643'); d=ImageDraw.Draw(O)
    for i,(t,q) in enumerate(zip(('1  Złożona na pół','2  Rulon ze sznurkiem','3  W skrzynce na listy'),im)): d.text((40+i*(w0+40),36),t,font=F(50),fill='#f6efde'); O.paste(q,(40+i*(w0+40),120))
    O.save('/home/claude/Przeglad Poranny - zlozona gazeta.png'); O.resize((1650,O.height*1650//O.width),Image.LANCZOS).save('/tmp/z.png')
