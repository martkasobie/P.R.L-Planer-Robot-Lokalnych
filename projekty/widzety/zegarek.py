# Widżet N2 "Zegarek w etui": tła, wskazówki, przetarcia, czcionka i opis w widzety.json.
# Rysunki bierze z etui.py (skóra), zeszyt.py (metal, kartka, pismo), zeszyt2.py i zeszyt3.py (tarcza kwadratowa, przetarcia).
# Pliki _*.woff2 to czcionki z @fontsource: grape-nuts, playwrite-pl, square-peg, coming-soon, old-standard-tt.
import json,io,os,re,sys,time,subprocess
import zeszyt,zeszyt2,zeszyt3 as Z3
from zeszyt3 import *
from playwright.sync_api import sync_playwright
A='/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/'; NOD=A+'res/drawable-nodpi/'; W,H,m=262,178,7
CZER='#9e1b14'; KOL='#241a12'; TLO=lambda: patyna(80,(233,222,192),(134,96,54),31,.95)
def bez(h,wsk,szklo):
    """rozdziela tarczę: bez wskazówek (obraca je telefon) i bez szkła (leży nad wskazówkami)"""
    a=h.index('<g transform="translate(66 88)" filter="url(#ws)">'); b=h.index('</g>',a)+4; g,r=h[:a],h[b:]
    i=r.index('<g clip-path'); return g+r[:i],re.search(r'<clipPath.*?</clipPath>',h).group(0)+r[i:]
def tlo_(r):
    t,s=bez(tel('n2'+str(r),img('da',TLO),KOL,'miecz'),0,0)
    o=zeszyt2.sk()+lewa('p',mp)+t+kart('3',146,15,102,146,pap)+pi(197,37,'Dyscyplina','GRA',21,.5)+kr('M163 42.500C179 41 209 42.200 231 40.600',.95)+(petla(197,64,-1) if r else ''); return o,s
def foto(b,tr,vb,w,h,sk=3):
    st=f"{CSS}{CSSB}{C2}{FN}html,body{{background:transparent!important;margin:0;padding:0}}"
    open('_e.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{st}</style>{D3}{mech.DM}{DE}{zeszyt.DEZ}<svg style="position:absolute;left:0;top:0;width:{w}px;height:{h}px" viewBox="{vb}">{tr}</svg>')
    g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sk); g.goto('http://localhost:8790/_e.html'); g.wait_for_timeout(900); im=Image.open(io.BytesIO(g.screenshot(omit_background=True))); g.close(); return im
def N(id,y,fs,k,gr,**d): return dict(dict(id=id,x=197+m,y=y+m,fs=fs,kr='Pismo',b=0,k='rgb(%d, %d, %d)'%tuple(int(k[i:i+2],16) for i in (1,3,5)),gr=gr,ls=0,r=0,sr=0,mx=94,f='',a='middle'),**d)
def czcionka():
    from fontTools import subset,merge
    from fontTools.ttLib import TTFont
    pl=[]
    for z in ('_grape-nuts.woff2','_grape-nuts-e.woff2'):
        op=subset.Options(); op.layout_features=[]; op.hinting=False; f=TTFont(z); f.flavor=None; s=subset.Subsetter(op); s.populate(unicodes=set(f.getBestCmap())); s.subset(f)
        for t in ('GSUB','GPOS','GDEF','DSIG'):
            if t in f: del f[t]
        f.save(z[:-6]+'.ttf'); pl.append(z[:-6]+'.ttf')
    a=merge.Merger().merge(pl); a.save(A+'res/font/dlugopis.ttf'); c=a.getBestCmap(); print('dlugopis',os.path.getsize(A+'res/font/dlugopis.ttf'),'brak:',[x for x in 'ąćęłńóśźżĄĆĘŁŃÓŚŹŻ…–—„”0123456789!?:.,-/()+&%' if ord(x) not in c])
if __name__=='__main__':
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1); VB=f'{-m} {-m} {W+2*m} {H+2*m}'
    try:
        with sync_playwright() as p:
            b=p.chromium.launch()
            for r,k in ((0,'d'),(1,'dr')):
                o,s=tlo_(r); foto(b,o,VB,W+2*m,H+2*m).save(NOD+f'w_n2_{k}.webp',quality=86,method=6)
            foto(b,s+IM(nakladka(),143,12,108,152),VB,W+2*m,H+2*m).save(NOD+'w_n2_n.webp',quality=80,method=6)
            R=32; ci='<filter id="cw" x="-60%" y="-20%" width="220%" height="140%"><feDropShadow dx="0" dy="0" stdDeviation=".7" flood-color="#120802" flood-opacity=".5"/></filter>'
            for n,d,sz,do in (('godz',18.5,2.8,''),('min',28.5,2.3,f'<circle r="2.200" fill="{KOL}"/><circle r=".9" fill="#b9ab8a"/>')): foto(b,ci+f'<g filter="url(#cw)">{reka2(0,d,sz,KOL,"miecz")}{do}</g>',f'{-R} {-R} {2*R} {2*R}',200,200).save(NOD+f'w_n2_{n}.webp',quality=90,method=6)
            b.close()
    finally: srv.kill()
    J=A+'assets/widzety.json'; sp=json.load(open(J))
    for k in ('d','dr'): sp['n2'][k]=dict(pola=[N('nazwa',101,19.5,CZER,.6,f='lam',lh=15.5),N('potemg',131,13.5,TUSZ,.35),N('licznik',150.5,17,TUSZ,.45,mx=0)],cyf=dict(x=157+m,y=73+m,w=80,fs=27.5,k='rgb(23, 20, 15)',pismo='casual',b=1 if k=='dr' else 0),tarcza=dict(cx=CX+m,cy=CY+m,R=R),nakl='w',w=W+2*m,h=H+2*m)
    if sp['n2']['d']['cyf']['b']==0: sp['n2']['d']['cyf']['gr']=.35
    json.dump(sp,open(J,'w'),ensure_ascii=False,separators=(',',':')); czcionka(); os.system(f'ls -la {NOD}w_n2*')
