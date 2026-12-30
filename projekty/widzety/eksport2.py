# Dodatkowe wyglądy widżetów: Dyscyplina B2, B5, K2, K4, N2; Meldunek D3, D4b; kalendarze KW1-KW3. Dopisuje do widzety.json z eksport.py.
import json,os,io,re,math
from PIL import Image
from playwright.sync_api import sync_playwright
import bud2, mech, meld, kalwid, kalwid2
from bud2 import CSS,CSSB,C2,D3
from mech import DM
A='/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/'; RES=A+'res/'; NOD=RES+'drawable-nodpi/'
spec=json.load(open(A+'assets/widzety.json')); r2=lambda n: round(n,2)
br=p_=None
def otworz():
    global br,p_
    p_=sync_playwright().start(); br=p_.chromium.launch()
def foto(cialo,w,h,styl='',js=None,skala=3):
    open('_e.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{styl}html,body{{background:transparent!important;margin:0;padding:0}}</style>{cialo}')
    g=br.new_page(viewport={'width':math.ceil(w),'height':math.ceil(h)},device_scale_factor=skala); g.goto('http://localhost:8790/_e.html'); g.wait_for_timeout(500)
    im=Image.open(io.BytesIO(g.screenshot(omit_background=True))); o=g.evaluate(js) if js else None; g.close(); return im,o
def zapisz(im,n,q=86): im.save(NOD+n+'.webp',quality=q,method=6)
# napis: id, x, linia pisma, wielkość, krój, gruby, kolor + dodatki (a: middle/end, mx: szerokość, f: rodzaj)
def N(id,x,y,fs,kr,b,k,**d):
    k=k.lstrip('#'); o=dict(id=id,x=x,y=y,fs=fs,kr=kr,b=b,k='rgb(%d, %d, %d)'%tuple(int(k[i:i+2],16) for i in (0,2,4)),ls=0,r=0,sr=0,mx=0,f=''); o.update(d); return o
def przesun(o,m):
    for p in o['pola']:
        p['x']=r2(p['x']+m); p['y']=r2(p['y']+m)
        if 'box' in p: p['box']=[r2(p['box'][0]+m),r2(p['box'][1]+m)]+p['box'][2:]
    for k in ('plus','start','stop'):
        if k in o: o[k]=[o[k][0]+m,o[k][1]+m]+o[k][2:]
    for e in o.get('rys',[])+([o['cyf']] if 'cyf' in o else [])+([o['tarcza']] if 'tarcza' in o else []):
        for q in ('x','cx'):
            if q in e: e[q]=r2(e[q]+m)
        for q in ('y','cy'):
            if q in e: e[q]=r2(e[q]+m)
    return o
def dodaj(styl,klucz,w,h,m,o): spec.setdefault(styl,{})[klucz]=dict(przesun(o,m),w=w+2*m,h=h+2*m)
UKR='font-family:none'
FT=f'{CSS}{CSSB}{C2}@font-face{{font-family:RCE;font-weight:700;src:url(node_modules/@fontsource/roboto-condensed/files/roboto-condensed-latin-ext-700-normal.woff2)}}'
SVG=lambda tr,w,h,m: f'<svg style="position:absolute;left:0;top:0;width:{w+2*m}px;height:{h+2*m}px" viewBox="{-m} {-m} {w+2*m} {h+2*m}">{tr}</svg>'
os.makedirs('/tmp/pod',exist_ok=True)

def dyscyplina():
    W,H,m=262,178,7
    # napisy zmienne znikają z rysunku; rysuje je telefon
    ZM={'Spacer','potem 21:00','Czytam','książkę 21:00','1 z 3','o 21:00','w toku','książkę','Czytam książkę'}
    T0,C0=mech.T,mech.C
    mech.T=lambda x,y,s,*a,**k: '' if s in ZM else T0(x,y,s,*a,**k)
    # HTML: B2 i B5
    for styl,f in (('b2',bud2.b2),('b5',bud2.b5n)):
        for r,kl in ((0,'d'),(1,'dr')):
            h=f(r)
            if styl=='b2': h=re.sub(r'<circle cx="[\d.]+" cy="33" r="2.8"[^>]*/>','',h); h=re.sub(r'<path d="M[\d.]+ 1V37"[^>]*/>','',h)
            baza=f'<div class="w" style="position:absolute;left:{m}px;top:{m}px;width:{W}px;height:{H}px">{h}</div>'
            uk='.led,.vfd,.dymo,.etk .t{visibility:hidden}.raster,.siat{clip-path:inset(0 0 0 190px)}'+('.w>.t.b{visibility:hidden}' if styl=='b2' else '')
            if styl=='b5': baza=baza.replace('>1 / 3<','><')
            im,_=foto(f'<style>{FT}{uk}</style>{D3}{DM}'+baza,W+2*m,H+2*m); zapisz(im,f'w_{styl}_{kl}')
            if r==0:
                im,_=foto(f'<style>{FT}.w *{{visibility:hidden}}.w .raster,.w .siat{{visibility:visible;clip-path:inset(0 56px 0 0)}}</style>'+baza,W+2*m,H+2*m); zapisz(im,f'w_{styl}_n',80)
            if styl=='b2': o=dict(pola=[N('licznik',204,75,13,'Oswald',1,'#ff6a48',sw='rgb(255, 58, 24)'),N('linia',16,151.5,12,'Courier',1,'#1f1b18',mx=160),N('potem',16,164,10,'Courier',0,'#6d655a',mx=160)],cyf=dict(x=14,y=71,w=184,fs=66,k='rgb(255, 74, 38)',sw='rgb(255, 60, 20)'),rys=[dict(t='skala',x=8,y=97)])
            else: o=dict(pola=[N('licznik5',214,75,13,'Oswald',1,'#c4e87c',ls=.046,sw='rgb(180, 240, 90)'),N('linia5',18,143.6,11.5,'Oswald',1,'#f4efe2',f='tasma',mx=226,ls=.14,tlo='rgb(140, 28, 28)',box=[9,130,19.5,9]),N('potem',18,165.6,11.5,'Oswald',1,'#f4efe2',f='tasma',mx=226,ls=.14,tlo='rgb(31, 27, 25)',box=[9,152,19.5,9])],cyf=dict(x=16,y=73,w=184,fs=66,k='rgb(211, 245, 138)',sw='rgb(180, 240, 90)'),start=[9,99,117,24],stop=[136,99,117,24])
            o['nakl']='w'; dodaj(styl,kl,W,H,m,o)
    mech.C=lambda *a,**k:''
    mech.pas=lambda *a,**k:''
    krt0=mech.kartka; mech.kartka=lambda x,y,w,h,rot=0,wn='': krt0(x,y,w,h,0,wn)
    for styl,f in (('k2',mech.k2),('k4',mech.k4),('n2',mech.n2)):
        for r,kl in ((0,'d'),(1,'dr')):
            h=f(r)
            if styl=='k4': h=re.sub(r'<path d="M-3\.500 -52L[^>]*/>','',h); h=re.sub(r'<path d="[^"]*" stroke="#a82a1e" stroke-width="7"[^>]*/>','',h)
            if styl=='n2': h,n=re.subn(r'<g filter="url\(#c1\)"><path d="M-1\.100 4V.*?stroke-width="\.6"/>(?=<circle)','',h,flags=re.S); assert n==1,n
            im,_=foto(f'<style>{FT}</style>{D3}{DM}'+SVG(h,W,H,m),W+2*m,H+2*m); zapisz(im,f'w_{styl}_{kl}')
            if styl=='k2': o=dict(pola=[N('nazwa',206,90,14,'Courier',1,'#1f1b18',a='middle',mx=90,f='lam',lh=15),N('potemg',206,121,11.5,'Courier',0,'#4a4030',a='middle',mx=90),N('licznik',206,146,14,'Oswald',1,'#8c1c1c',a='middle',ls=.043)],cyf=dict(x=163,y=52.1,w=86,fs=28,k='rgb(255, 176, 90)' if r else 'rgb(246, 239, 220)'),rys=[dict(t='pas',cx=78,cy=72,rx=60,h=25,fs=13)])
            if styl=='k4': o=dict(pola=[N('nazwa',68,142,13,'Courier',1,'#1f1b18',mx=128),N('potemg',68,157,11.5,'Courier',0,'#6d5c44',mx=80),N('licznik',195,159,13.5,'Oswald',1,'#8c1c1c',a='end',ls=.044)],cyf=dict(x=83,y=111.2,w=96,fs=34,k='rgb(255, 176, 90)' if r else 'rgb(246, 239, 220)'),rys=[dict(t='luk',cx=131,cy=122)])
            if styl=='n2': o=dict(pola=[N('nazwa',197.5,97,14.5,'Courier',1,'#1f1b18',a='middle',mx=92,f='lam',lh=15),N('potemg',197.5,128,11.5,'Courier',0,'#6d5c44',a='middle',mx=92),N('licznik',197.5,150,14,'Oswald',1,'#3a2c1a',a='middle',ls=.043)],cyf=dict(x=154,y=69.1,w=87,fs=28,k='rgb(246, 239, 220)' if r else 'rgb(148, 137, 122)'),tarcza=dict(cx=65.5,cy=87.5,R=48),rys=[dict(t='alarm',cx=65.5,cy=87.5,R=48)])
            dodaj(styl,kl,W,H,m,o)
    mech.T,mech.C,mech.kartka=T0,C0,krt0

def wskazowki():
    # kwadrat o boku 2R, środek w osi; ekran główny sam je obraca
    kw=lambda n,R,tr: zapisz(foto(f'{DM}<svg style="position:absolute;left:0;top:0;width:200px;height:200px" viewBox="{-R} {-R} {2*R} {2*R}">{tr}</svg>',200,200)[0],n,90)
    R,kol=48,'#f3e6c4'
    wh=lambda d,s: f'<path d="M-{s*.5} 8L-{s*.42} -{d*.55:.1f}L-{s} -{d*.7:.1f}L0 -{d}L{s} -{d*.7:.1f}L{s*.42} -{d*.55:.1f}L{s*.5} 8Z" fill="{kol}"/><path d="M0 -{d*.62:.1f}L-{s*.45} -{d*.71:.1f}L0 -{d*.9:.1f}L{s*.45} -{d*.71:.1f}Z" fill="#b9d08a"/>'
    kw('w_n2_godz',R,wh(R*.52,3.6)); kw('w_n2_min',R,wh(R*.78,3)+f'<circle r="{R*.07:.1f}" fill="url(#mos)" stroke="{kol}" stroke-width=".6"/>')
    kw('w_d3_godz',28,meld.reka(0,14,3.4,'#1f1711')); kw('w_d3_min',28,meld.reka(0,21,2.6,'#1f1711')+'<circle r="2.200" fill="#a82a1e"/>')
    Image.new('RGBA',(600,600),(0,0,0,0)).save(NOD+'w_pusta.webp',lossless=True)

def meldunek():
    W,H,m=374,192,3; T0=meld.T; ZM=set(meld.ZA)|{'wtorek 29 grudnia','opóźnione: jeszcze 2','1 z 3','wt. 29.XII','i jeszcze 2','Gulasz z kaszą','3 z 3'}
    meld.T=lambda x,y,s,*a,**k: '' if s in ZM else T0(x,y,s,*a,**k); re0=meld.reka; meld.reka=lambda *a:''
    h=meld.d3(0); h=re.sub(r'<text [^>]*RC,RCE" fill="[^"]*">[^<]*</text>','',h); h=re.sub(r'<circle cx="\d+" cy="175" r="4\.500"[^>]*/>','',h); h=h.replace('<path d="M0 5V-18" stroke="#a82a1e" stroke-width="1" transform="rotate(200)"/><circle r="2.200" fill="#a82a1e"/>','')
    im,_=foto(f'<style>{FT}</style>{D3}{DM}{meld.DN}'+SVG(h,W,H,m),W+2*m,H+2*m); zapisz(im,'w_d3_m')
    kl=lambda id,x,y,cw,n,k,hh=22: N(id,x,y+hh-5,16.5,'RC',1,k,f='klapki',cw=cw,n=n,sy=y+hh/2)
    dodaj('d3','m',W,H,m,dict(pola=[N('dzien',357,27.5,13,'Oswald',0,'#f6ecd2',a='end',ls=.046)]+[q for i in range(3) for q in (kl(f'nr{i+1}',10,50+i*25,14,1,'#f4ecd8'),kl(f'z{i+1}',30,50+i*25,14,19,'#f4ecd8'))]+[N('opoz',294,136,9.5,'Oswald',0,'#e8705c',a='end',ls=.06),kl('obiad',10,140,14.2,20,'#fbf3df',23)],plus=[319,129,28,28],tarcza=dict(cx=333,cy=77,R=28),rys=[dict(t='kropki',cx=104,cy=175)]))
    for e,k in ((0,'m'),(1,'mp')):
        h=meld.d4(e,'cz'); h=re.sub(r'<path d="M34 \d+l7 4\.500l-7 4\.500Z"[^>]*/>','',h)
        lin='<rect x="10" y="10" width="280" height="165" fill="url(#lin)"/>'; assert lin in h
        im,_=foto(f'<style>{FT}</style>{D3}{DM}{meld.DN}'+SVG(h,W,H,m),W+2*m,H+2*m); zapisz(im,f'w_d4b_{k}')
        y=134 if e else 126
        P=[N('obiad',81,y+16.5,14.5,'Courier',1,'#1c1713',mx=184),N('licznik',329.5,107.5,13,'Oswald',1,'#8c1c1c',a='middle',ls=.046)]
        if not e: P+=[N('dataK',265,41,12.5,'Oswald',0,'#d8d2c2',a='end',ls=.048)]+[N(f'z{i+1}',48,71+i*21,15,'Courier',1,'#fbf6e8',mx=216 if i<2 else 134,f='strz') for i in range(3)]+[N('wiecej',265,113,11.5,'Courier',0,'#d8d2c2',a='end')]
        dodaj('d4b',k,W,H,m,dict(pola=P,plus=[310,129,39,24]))
    meld.T,meld.reka=T0,re0

def kalendarz():
    m=5; z=kalwid.D_(2026,12,30); kalwid.cyfry=lambda *a,**k:None
    CIEN='.x9kw{box-shadow:0 1.500px 4px rgba(0,0,0,.45)!important;position:absolute!important;left:%dpx;top:%dpx}'%(m,m)
    ST=f'{kalwid.STY}{kalwid.CX}{kalwid.CKW}{kalwid2.C2W}{CIEN}'
    JS='''L=>L.map(([id,q,o])=>{const e=document.querySelector(q),c=getComputedStyle(e),h=e.innerHTML,g=document.createRange();g.selectNodeContents(e);const z=g.getBoundingClientRect(),b=e.getBoundingClientRect();e.innerHTML='<span style="display:inline-block;width:0;height:0"></span>'+h;const y=e.firstChild.getBoundingClientRect().top;e.innerHTML=h;return {id,y,l:z.left,p:z.right,bl:b.left,bt:b.top,bw:b.width,bh:b.height,fs:parseFloat(c.fontSize),k:c.color,b:+c.fontWeight>=600?1:0,ls:c.letterSpacing==='normal'?0:parseFloat(c.letterSpacing)/parseFloat(c.fontSize),pl:parseFloat(c.paddingLeft)}})'''
    def miary(html,w,h,L): return {q['id']:q for q in foto(f'<style>{ST}</style>{kalwid.DEF}'+html,w+2*m,h+2*m,js=f'()=>({JS})({json.dumps(L)})')[1]}
    def nap(q,id,**d):
        o=dict(id=id,x=r2(q['l']-m),y=r2(q['y']-m),fs=q['fs'],kr='Oswald',b=q['b'],k=q['k'],ls=r2(q['ls']),r=0,sr=0,mx=0,f=''); o.update(d); return o
    lic=lambda q: dict(t='liczba',x=r2(q['bl']-m),y=r2(q['bt']-m),w=q['bw'],h=q['bh'])
    PO=(('zima','Z'),('wiosna','W'),('lato','L'),('jesien','J'))
    EZ=[('dziś','Dentysta','z'),('pt 1','Nowy Rok','s'),('wt 5','Zebranie','z')]
    # KW1
    k1=kalwid2.kw1b('Z',z,('1 wezwanie','Dentysta')); q=miary(k1,170,170,[['b','.y1p b'],['a','.y1p span'],['d','.y1p .y1d'],['l','.y1p>svg']])
    O1=dict(pola=[nap(q['b'],'dzien',mx=86),nap(q['a'],'ile',mx=86),nap(q['d'],'pierwsze',mx=86)],rys=[lic(q['l'])])
    # KW2
    k2=kalwid2.kw2b('Z',z,EZ); q=miary(k2,350,170,[['b','.y1p b'],['a','.y1p span'],['l','.y1p>svg']]+[x for i in range(3) for x in ([f'i{i}',f'.x9pr p:nth-of-type({i+1}) i'],[f's{i}',f'.x9pr p:nth-of-type({i+1}) span'])]+[['w','.x9pr em:nth-of-type(1) b'],['z','.x9pr em:nth-of-type(2) b']])
    pr=max(q['w']['p'],q['z']['p'])-m
    O2=dict(pola=[nap(q['b'],'dzien',mx=126),nap(q['a'],'miesiac',mx=126)]+[x for i in range(3) for x in (nap(q[f'i{i}'],f'k{i+1}',mx=36),nap(q[f's{i}'],f'w{i+1}',f='chip',mx=r2(pr-(q[f's{i}']['l']-m)-5),box=[r2(q[f's{i}']['bl']-m),r2(q[f's{i}']['bt']-m),q[f's{i}']['bh'],5]))]+[nap(q['w'],'wschod',a='end',x=r2(pr)),nap(q['z'],'zachod',a='end',x=r2(pr))],rys=[lic(q['l'])])
    # KW3
    k3=kalwid.kw3('Z',z,{25:('Boże Nar.',1)},{30:'Dentysta'}); k3=re.sub(r'(<div class="x9ms"><s>‹</s>)([^<]+)',r'\1<span class="nmm">\2</span>',k3)
    q=miary(k3,350,364,[['b','.x9bk b'],['l','.x9bk>svg'],['m','.nmm'],['p','.x9ms'],['g','.x9si'],['e','.x9si>div:nth-of-type(2) em'],['c','.x9si>div:nth-of-type(2)']])
    sr=lambda t: r2((q[t]['l']+q[t]['p'])/2-m); g=q['g']; y0=q['c']['bt']-m
    O3=dict(pola=[nap(q['b'],'dzien',a='middle',x=sr('b'),mx=136),nap(q['m'],'miesiac',a='middle',x=r2(q['p']['bl']+q['p']['bw']/2-m))],rys=[lic(q['l']),dict(t='siatka',x=r2(q['c']['bl']-m-q['c']['bw']),y=r2(y0),w=r2(q['c']['bw']*7),h=186,by=r2(q['e']['y']-m-y0))],pasek=[r2(q['p']['bl']),r2(q['p']['bt']),r2(q['p']['bw']),r2(q['p']['bh'])],dni=[r2(q['c']['bl']-q['c']['bw']),r2(q['c']['bt']),r2(q['c']['bw']*7),186])
    HID='.y1p b,.y1p span,.x9pr p i,.x9pr p span,.x9pr em b,.x9bk b,.nmm,.x9si>div{visibility:hidden!important}'
    import copy
    for por,L in PO:
        for styl,html,w,h,o in (('kal1',kalwid2.kw1b(L,z,('1 wezwanie','Dentysta')),170,170,O1),('kal2',kalwid2.kw2b(L,z,EZ),350,170,O2),('kal3',re.sub(r'(<div class="x9ms"><s>‹</s>)([^<]+)',r'\1<span class="nmm">\2</span>',kalwid.kw3(L,z,{},{})),350,364,O3)):
            im,_=foto(f'<style>{ST}{HID}</style>{kalwid.DEF}'+html,w+2*m,h+2*m); zapisz(im,f'w_{styl}_{por}',84); dodaj(styl,por,w,h,m,copy.deepcopy(o))
    im,_=foto(kalwid.OL.replace('<svg ','<svg style="position:absolute;left:0;top:0;width:34px;height:26px" '),34,26,skala=5); zapisz(im,'w_olowek',92)
    G='/home/claude/p.r.l-planer-robot-lokalnych/grafika/'
    for i in range(10): Image.open(f'{G}cyfra-{i}.webp').save(NOD+f'w_cyfra{i}.webp',quality=88,method=6)

def czcionka():
    from fontTools import subset,merge
    from fontTools.ttLib import TTFont
    pl=[]
    for zz in ('latin','latin-ext'):
        op=subset.Options(); op.layout_features=[]; op.hinting=False; f=TTFont(f'node_modules/@fontsource/roboto-condensed/files/roboto-condensed-{zz}-700-normal.woff2'); f.flavor=None; s=subset.Subsetter(op); s.populate(unicodes=set(f.getBestCmap())); s.subset(f)
        for t in ('GSUB','GPOS','GDEF','DSIG'):
            if t in f: del f[t]
        q=f'_{zz}.ttf'; f.save(q); pl.append(q)
    a=merge.Merger().merge(pl); a.save(RES+'font/klapki.ttf'); c=a.getBestCmap(); print('klapki',os.path.getsize(RES+'font/klapki.ttf'),all(ord(x) in c for x in 'ĄĆĘŁŃÓŚŹŻ…0123456789!:.,-'))
otworz(); dyscyplina(); wskazowki(); meldunek(); kalendarz(); br.close(); p_.stop(); czcionka()
json.dump(spec,open(A+'assets/widzety.json','w'),ensure_ascii=False,separators=(',',':'))
