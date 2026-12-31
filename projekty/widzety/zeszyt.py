import math
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as DT,gaussian_filter1d
import etui
from etui import *
Q=8 # piksele na jednostkę
# ---------- metal z mapy wysokości
def siatka(w,h): y,x=np.mgrid[0:int(h*Q),0:int(w*Q)]; return (x+.5)/Q,(y+.5)/Q
def metal(wys,mas,seed=1,brud=1.0,rysy=70,szcz='y',ciepl=(238,234,226)):
    """wys: wysokość w jednostkach, mas: 0..1. Stare srebro/stal: odbicia, szczotkowanie, rysy, czarny brud w szczelinach."""
    rng=np.random.default_rng(seed); h,w=wys.shape; z=G(wys,1.1); gy,gx=np.gradient(z*Q)
    n=np.sqrt(1+gx**2+gy**2); nx,ny=-gx/n,-gy/n; t=np.clip(nx*.62+ny*.86,-1,1)
    L=np.interp(t,[-1,-.75,-.5,-.3,-.12,0,.12,.28,.5,.75,1],[.62,.86,1.0,.74,.80,.70,.76,.50,.27,.20,.42])
    s=rng.standard_normal((h,w)); s=gaussian_filter1d(s,10,axis=1 if szcz=='x' else 0); s=s/s.std()
    L=L+.022*s+.05*szum(rng,w,h,Q*3)
    ao=np.clip((G(z,Q*.9)-z)*1.9,0,1); L*=1-.75*np.clip(ao*brud,0,1)
    r=Image.new('L',(w,h),0); d=ImageDraw.Draw(r)
    for _ in range(rysy):
        a,x,y,l=rng.normal(.4,.9),rng.random()*w,rng.random()*h,rng.gamma(2,2.2)*Q; d.line((x,y,x+l*math.cos(a),y+l*math.sin(a)),fill=int(rng.uniform(40,170)),width=1)
    r=np.asarray(r.filter(ImageFilter.GaussianBlur(.5)),float)/255; L=L*(1-.25*np.roll(r,1,0))+.28*r
    c=np.array(ciepl,float)*np.clip(L,0,1.05)[...,None]; nal=np.clip(ao*1.4*brud+np.clip(szum(rng,w,h,Q*2.2)*.3-.25,0,.35),0,.8)[...,None]
    c=c*(1-nal*.55)+np.array((92,72,46.))*nal*.55*np.clip(L,0,1)[...,None]*1.2
    return Image.fromarray(np.dstack([np.clip(c,0,255),np.clip(mas,0,1)*255]).astype('uint8'),'RGBA')
def ostro(d,k=1.0): return np.clip(d*Q/k+.5,0,1)                 # maska z odległości ze znakiem
def pros(x,y,cx,cy,a,b,r): # odległość do środka zaokrąglonego prostokąta (dodatnia w środku)
    qx,qy=np.abs(x-cx)-a+r,np.abs(y-cy)-b+r; return -(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r)
def poduszka(d,wys,sze): return wys*np.sqrt(np.clip(1-(1-np.clip(d/sze,0,1))**2,0,1))
def ogniwa(w,h,cy,szer,typ,seed=1,**k):
    """bransoleta pionowa przez całą wysokość h, zwęża się od zegarka; szer(y)->połowa szerokości"""
    x,y=siatka(w,h); cx=w/2; u=np.abs(y-cy); s=szer(u); z=np.zeros_like(x); m=np.zeros_like(x)
    if typ=='trzy':
        P=9.2
        for i in range(-12,13):
            yc=cy+i*P
            for a,b,ox in ((.42,1,0),(-1,-.42,0)):
                d=pros((x-cx)/1,y,(a+b)/2*s,yc,(b-a)/2*s-.25,P/2-.28,1.3); z=np.maximum(z,poduszka(d,1.5,2.0)); m=np.maximum(m,ostro(d))
            d=pros(x-cx,y,0,yc+P/2,.40*s,P/2-.28,1.3); z=np.maximum(z,poduszka(d,1.9,2.2)); m=np.maximum(m,ostro(d))
    elif typ=='harm': # harmonijka: szerokie segmenty zachodzące na siebie, z karbowanym środkiem
        P=5.6
        for i in range(-20,21):
            yc=cy+i*P; d=pros(x-cx,y,0,yc,s-(0 if i%2 else 1.1),P/2-.22,1.0); f=poduszka(d,1.35,1.7); ax=np.abs(x-cx)/s
            karb=.32*np.abs(np.sin((x-cx)*math.pi/1.55))*(ax<.36); rowek=-.7*np.exp(-((ax-.44)/.022)**2); z=np.maximum(z,f+np.where(d>.4,karb+rowek,0)); m=np.maximum(m,ostro(d))
    else: # plecionka mediolańska
        K,P=2.3,1.75; kol=np.floor((x-cx)/K); fx=(x-cx)/K-kol-.5; sg=np.where(kol%2==0,1,-1); yy=(y+sg*fx*K*.75)/P; fy=yy-np.floor(yy)-.5
        e=1-(fx/.56)**2-(fy/.47)**2; z=.95*np.sqrt(np.clip(e,0,1)); d=s-np.abs(x-cx); z=np.where(d<1.7,poduszka(np.minimum(d,1.7-d+1.0),1.1,.9),z); m=ostro(d)
    return x,y,cx,z,m
def koperta_okr(x,y,cx,cy,R,r,z,m,uszy=None,kor=True):
    if uszy is not None:
        ux,ul,ug=uszy
        for a in (-1,1):
            for b in (-1,1):
                d=pros(x+ (y-cy)*0,y,cx+a*ux,cy+b*ul,ug,8,2.2); f=2.6*np.clip(d/2.2,0,1)**.6+1.2; g=d>0; z=np.where(g,np.maximum(z,f),z); m=np.maximum(m,ostro(d))
    if kor:
        d=pros(x,y,cx+R+2.6,cy,3.6,5.4,1.2); f=1.6+1.4*np.clip(d/1.4,0,1)+.45*np.sin(y*math.pi*2/1.35); z=np.where(d>0,f,z); m=np.maximum(m,ostro(d))
    q=np.hypot(x-cx,y-cy); d=R-q; t=np.clip((R-q)/(R-r),0,1); f=2.2+3.4*np.where(t<.62,np.sqrt(np.clip(1-(1-t/.62)**2,0,1)),1-.85*np.clip((t-.70)/.30,0,1)); f=f-.45*np.exp(-((t-.66)/.035)**2)
    return np.where(d>0,f,z),np.maximum(m,ostro(d))
def koperta_pr(x,y,cx,cy,A,B,a,b,z,m,kor=True):
    if kor:
        d=pros(x,y,cx+A+2.3,cy,3.4,5.2,1.2); f=1.6+1.4*np.clip(d/1.4,0,1)+.45*np.sin(y*math.pi*2/1.35); z=np.where(d>0,f,z); m=np.maximum(m,ostro(d))
    d=pros(x,y,cx,cy,A,B,15); w=A-a; t=np.clip(d/w,0,1); f=2.2+3.2*np.where(t<.6,np.sqrt(np.clip(1-(1-t/.6)**2,0,1)),1-.85*np.clip((t-.7)/.3,0,1))-.45*np.exp(-((t-.65)/.04)**2)
    return np.where(d>0,f,z),np.maximum(m,ostro(d))
# ---------- papier
def papier(w,h,krawedzie,typ,seed,zgiecia=(),plama=None,gniot=.5):
    """krawedzie: dict L,G,P,D -> 'tnij'|'rwij'; zwraca obraz i maskę; w,h w jednostkach (z marginesem 3)"""
    rng=np.random.default_rng(seed); W2,H2=int((w+6)*Q),int((h+6)*Q); x,y=siatka(w+6,h+6); x=x[:H2,:W2]-3; y=y[:H2,:W2]-3
    def br(rod,n,amp):
        a=rng.standard_normal(n)
        if rod=='tnij': f=gaussian_filter1d(a,Q*22); return f/ (np.abs(f).max()+1e-6)*.55
        f=gaussian_filter1d(a,Q*5.5); g=gaussian_filter1d(rng.standard_normal(n),Q*1.0); e=gaussian_filter1d(rng.standard_normal(n),1.6); return f/f.std()*amp+g/g.std()*amp*.42+e/e.std()*amp*.13
    dl={k:br(v,H2 if k in 'LP' else W2,.95) for k,v in krawedzie.items()}
    D=dict(L=x-dl['L'][:,None],P=w-x-dl['P'][:,None],G=y-dl['G'][None,:],D=h-y-dl['D'][None,:]); d=np.minimum.reduce(list(D.values()))
    baza=np.array((239,231,209.)); plam=np.clip(szum(rng,W2,H2,Q*11)*.5+.5,0,1); kol=np.ones((H2,W2,3))*baza
    kol*=(1+.012*szum(rng,W2,H2,1)+.012*szum(rng,W2,H2,3))[...,None]; kol=kol*(1-.13*plam[...,None])+np.array((196,160,104.))*.13*plam[...,None]
    def lin(l,c,s,al): # linia druku o szerokości s
        nonlocal kol; a=np.clip((s/2-np.abs(l))*Q+.5,0,1)*al*np.clip(.82+.16*szum(rng,W2,H2,2),0,1); kol=kol*(1-a[...,None])+np.array(c,float)*a[...,None]
    fal=.12*np.sin(y/30)+.08*np.sin(x/23)
    if typ=='krata':
        P=7.6; lin((x+fal+1.2)%P-P/2,(128,116,104),.42,.55); lin((y+fal)%P-P/2,(128,116,104),.42,.55)
    else:
        P=typ[1]; k=np.round((y+fal-typ[2])/P); lin(np.where(k>=0,y+fal-typ[2]-k*P,9),(120,108,98),.45,.62); lin(x-typ[3],(176,62,48),.6,.62)
    z=np.zeros((H2,W2)); # zagniecenia: losowe płaszczyzny
    for _ in range(int(46*gniot)):
        a=rng.random()*math.pi; px,py=rng.random()*w,rng.random()*h; z+=np.abs((x-px)*math.cos(a)+(y-py)*math.sin(a))*rng.normal(0,.030)
    z+=szum(rng,W2,H2,Q*7)*.35*gniot; gy,gx=np.gradient(G(z,1.4)*Q/ (Q) *Q); kol*=np.clip(1-(gx*.55+gy*.85)*.42,.6,1.18)[...,None]
    for (o,p,s) in zgiecia:
        l=(x-p if o=='x' else y-p)+.25*np.sin((y if o=='x' else x)/9); kol*=(1-.20*np.exp(-((l-.35)/.42)**2)+.10*np.exp(-((l+.45)/.42)**2)-.05*s*np.exp(-np.clip(l,0,99)/9)*(l>0))[...,None]
    if plama:
        px,py,r=plama; q=np.hypot(x-px,y-py)+.9*szum(rng,W2,H2,Q*2.4); a=(.16*(q<r)+.30*np.exp(-((q-r)/.8)**2))[...,None]; kol=kol*(1-a)+np.array((150,104,56.))*a
    kr=np.clip(1-d/7,0,1)*np.clip(.55+.4*szum(rng,W2,H2,Q*3),0,1); kol=kol*(1-.34*kr[...,None])+np.array((158,116,66.))*.34*kr[...,None]
    for k,v in krawedzie.items(): # białe włókna na rozdarciu
        if v=='rwij': sz=.75+.45*gaussian_filter1d(rng.standard_normal(D[k].shape[0 if k in 'LP' else 1]),Q*.7)*3; sz=sz[:,None] if k in 'LP' else sz[None,:]; a=np.clip((np.clip(sz,.2,2.2)-D[k])*Q*.5,0,1)*(D[k]>0)*.8; kol=kol*(1-a[...,None])+np.array((250,245,232.))*a[...,None]
    return Image.fromarray(np.dstack([np.clip(kol,0,255),ostro(d)*255]).astype('uint8'),'RGBA'),d
FN=''.join(f"@font-face{{font-family:'{n}{e}';src:url(_{p}{'-e' if e else ''}.woff2)}}" for n,p in (('PWP','playwrite-pl'),('GRA','grape-nuts'),('SQP','square-peg')) for e in ('','E'))+"@font-face{font-family:CSO;src:url(_coming-soon.woff2)}"
TUSZ='#17140f'
def pi(x,y,s,f,fs,gr=.25,a='middle',ex=''): fam="CSO" if f=='CSO' else f"'{f}','{f}E'"; return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font-family:{fam};font-size:{fs}px" fill="{TUSZ}" stroke="{TUSZ}" stroke-width="{gr}" stroke-linejoin="round" {ex}>{s}</text>'
def kr(d,s=1,op=.95): return f'<path d="{d}" fill="none" stroke="{TUSZ}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
PAP={}
def img(k,f):
    if k not in PAP: PAP[k]=f()
    return PAP[k]
DEZ='''<svg width="0" height="0" style="position:absolute"><defs><filter id="pc" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=".5" dy="1.300" stdDeviation="1.100" flood-color="#120802" flood-opacity=".6"/></filter><filter id="tu" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.95" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter><filter id="bz" x="-20%" y="-10%" width="140%" height="120%"><feDropShadow dx=".9" dy="1.800" stdDeviation="1.500" flood-color="#0c0501" flood-opacity=".75"/></filter></defs></svg>'''
def zeg(k,im,x,y,w,h): return f'<g filter="url(#bz)">{IM(im,x,y,w,h)}</g>'
def tlo(k,b,j,seed,ile,szw,kol): return img('sk'+k,lambda: etui(skora(260,170,b,j,5.4,1,seed,grzbiet=131,ile=ile,rysy=90),szw,kol))
def rozb(sk): return sk
WH=(110,186) # pole bransolety
def m1(): # okrągły, bransoleta z trzech rzędów ogniw
    x,y,cx,z,m=ogniwa(110,186,92,lambda u: 19.5-np.clip((u-40)/50,0,1)*2.6,'trzy'); z,m=koperta_okr(x,y,cx,92,45,38.6,z,m,(22.5,45,3.4)); return metal(z,m,3,1.0,120)
def m2(): # telewizorek na harmonijce
    x,y,cx,z,m=ogniwa(110,186,92,lambda u: 21.5+0*u,'harm'); z,m=koperta_pr(x,y,cx,92,43,45,36.5,38.5,z,m); return metal(z,m,5,1.15,130)
def m3(): # cienki okrągły na plecionce
    x,y,cx,z,m=ogniwa(110,186,92,lambda u: 17.5-np.clip((u-40)/50,0,1)*1.2,'plec'); z,m=koperta_okr(x,y,cx,92,43.5,38.4,z,m,(19.5,44,2.9)); return metal(z,m,8,.9,110)
CX,CY=66,88
def zawin(im):
    a=np.asarray(im).astype(float).copy(); y=(np.arange(a.shape[0])+.5)/Q-92+CY; gora,dol=y-.2,176-y; d=np.minimum(gora,dol); a[...,:3]*=(.30+.70*np.sqrt(np.clip(1-(1-np.clip(d/9,0,1))**2,0,1)))[:,None,None]; a[...,3]*=np.clip(d*Q+.5,0,1)[:,None]; return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
def lewa(k,fm): return zeg(k,img('z'+k,lambda: zawin(fm())),CX-55,CY-92,110,186)
def kreskowy(cx,cy,R,pat,kol,rys):
    o=f'<g transform="translate({cx} {cy})"><clipPath id="k{rys}"><circle r="{R}"/></clipPath>'+IM(pat,-R,-R,2*R,2*R,f'clip-path="url(#k{rys})"')
    for i in range(60):
        g=i%5==0; q=i%15==0; o+=f'<path d="M0 -{R-1.5}V-{R-(9 if g else 3)}" transform="rotate({i*6})" stroke="{kol}" stroke-width="{1.7 if g else .4}" opacity="{.95 if g else .7}"/>'+(f'<path d="M-1.700 -{R-1.5}V-{R-9}M1.700 -{R-1.5}V-{R-9}" stroke="{kol}" stroke-width="1.500"/>' if i==0 else '')
    o+=f'<text y="-{R*.36:.1f}" text-anchor="middle" class="os" style="font-size:5.200px;letter-spacing:.8px" fill="{kol}">P.R.L.</text>'
    o+=f'<g filter="url(#ws)">{reka2((20%12+50/60)*30,R*.56,2.2,kol,"p")}{reka2(300,R*.84,1.7,kol,"p")}<circle r="2" fill="{kol}"/><circle r=".8" fill="#d8d2c6"/></g>'
    ry=np.random.default_rng(rys); rs=''.join(f'<path d="M{ry.uniform(-.7,.7)*R:.1f} {ry.uniform(-.7,.7)*R:.1f}l{ry.normal(0,R*.22):.1f} {ry.normal(0,R*.14):.1f}" stroke="#fff" stroke-width="{ry.uniform(.2,.5):.2f}" opacity="{ry.uniform(.18,.5):.2f}"/>' for _ in range(16))
    return o+f'<circle r="{R}" fill="url(#wkl)"/><g clip-path="url(#k{rys})">{rs}</g><circle r="{R}" fill="url(#szk2)"/></g>'
def telew(cx,cy,a,b):
    kol='#e2d3a8'; R=12.5; o=f'<clipPath id="tv"><rect x="{cx-a}" y="{cy-b}" width="{2*a}" height="{2*b}" rx="{R}"/></clipPath>'+IM(img('pt',lambda: patyna(80,(44,38,33),(116,86,54),91,.85)),cx-a,cy-b,2*a,2*b,'clip-path="url(#tv)"')
    for i in range(60):
        g=i%5==0; w=math.radians(i*6); s,c=math.sin(w),-math.cos(w); p=(abs(s/(a-1.5))**4+abs(c/(b-1.5))**4)**-.25; L=4.2 if g else 2; o+=f'<path d="M{cx+s*p:.1f} {cy+c*p:.1f}L{cx+s*(p-L):.1f} {cy+c*(p-L):.1f}" stroke="{kol}" stroke-width="{1.300 if g else .45}" opacity="{.95 if g else .65}"/>'
        if g: q=p-10; o+=f'<text x="{cx+s*q:.1f}" y="{cy+c*q+3.2:.1f}" text-anchor="middle" class="os" style="font-size:9px;font-weight:500" fill="{kol}">{i//5 or 12}</text>'
    o+=f'<text x="{cx}" y="{cy-11}" text-anchor="middle" class="os" style="font-size:5px;letter-spacing:.8px" fill="{kol}">P.R.L.</text><g transform="translate({cx} {cy})" filter="url(#ws)">{reka2((20%12+50/60)*30,18.5,2.8,kol,"miecz")}{reka2(300,28.5,2.3,kol,"miecz")}<circle r="2.200" fill="{kol}"/><circle r=".9" fill="#4a3a20"/></g>'
    ry=np.random.default_rng(9); return o+'<g clip-path="url(#tv)">'+''.join(f'<path d="M{cx+ry.uniform(-30,30):.1f} {cy+ry.uniform(-34,34):.1f}l{ry.normal(0,10):.1f} {ry.normal(0,6):.1f}" stroke="#fff" stroke-width="{ry.uniform(.2,.5):.2f}" opacity="{ry.uniform(.15,.45):.2f}"/>' for _ in range(20))+f'</g><rect x="{cx-a}" y="{cy-b}" width="{2*a}" height="{2*b}" rx="{R}" fill="url(#szk2)"/>'
PETLA='M-41 3C-44 -15 -14 -21 6 -20.500C32 -20 45 -12 43.500 1C42 14 14 18 -8 17C-31 16 -44 10 -42 -3C-41 -10 -34 -15 -25 -17.500'
def petla(x,y,rot=-1.5,s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} .78)">{kr(PETLA,1.050,.9)}</g>'
def kart(k,x,y,w,h,f,rot=0): im,_=img('p'+k,f); return f'<g filter="url(#pc)">{IM(im,x-3,y-3,w+6,h+6)}</g>'
def rogi(k,sk,x,y,w,h,ktore):
    o=''
    for i,(a,b,r) in enumerate(((x,y,0),(x+w,y,90),(x+w,y+h,180),(x,y+h,270))):
        if i in ktore: o+=f'<g transform="translate({a} {b}) rotate({r})" filter="url(#ws)"><clipPath id="rz{k}{i}"><path d="M-3 -3H20Q9 8 -3 20Z"/></clipPath>'+IM(sk.crop((i*150+60,300,i*150+190,430)),-3,-3,26,26,f'clip-path="url(#rz{k}{i})"')+'<path d="M20 -3Q9 8 -3 20" fill="none" stroke="#1f0f05" stroke-width=".8"/></g>'
    return o
def v1(r):
    o=tlo('1',(104,62,36),(182,138,94),101,1.05,121,'#cdb088')+lewa('1',m1)+cyferblat(CX,CY,38,img('t1',lambda: patyna(76,(232,221,192),(132,94,52),31,.9)),'#241a12',(0,1,2,3,4,5,7,8,9,10,11),'lisc',fs=9)
    o+=kart('1',145,13,105,149,lambda: papier(105,149,dict(L='rwij',G='tnij',P='tnij',D='tnij'),'krata',11,(('y',77,1),),None,.35))+rogi('1',img('s1',lambda: skora(260,170,(94,54,30),(172,128,86),4,1,113,ile=.9)),145,13,105,149,(1,2))
    t=pi(196,33,'Dyscyplina','PWP',13.5,.3)+kr('M164 39.500C180 37.500 205 38.500 229 37.500',.9)
    c=pi(197.5,73.6,'24:55' if r else '30:00','CSO',27.5,.75 if r else .35)+(petla(197.5,64.6,-1) if r else '')
    t+=(pi(197.5,103,'Spacer','PWP',14.5,.3)+pi(197.5,128,'potem 21:00','PWP',9.5,.2) if r else pi(197.5,98,'Czytam','PWP',14,.3)+pi(197.5,113.5,'książkę','PWP',14,.3)+pi(197.5,130,'o 21:00','PWP',10,.2))+pi(197.5,151,'1 z 3','PWP',12.5,.22,ex='letter-spacing="-.6"')
    return o+c+f'<g filter="url(#tu)">{t}</g>'
def v2(r):
    o=tlo('2',(80,50,34),(168,126,88),131,1.15,151,'#bfa077')+lewa('2',m2)+telew(CX,CY,36.2,38.2)
    P=15.2; o+=kart('2',144,17,107,143,lambda: papier(107,143,dict(L='tnij',G='rwij',P='rwij',D='rwij'),('l',P,22.5,14),23,(('x',56,1),('y',84,1)),(88,122,11),.55))
    tas=f'<g transform="rotate(-3 197 16)"><path d="M174 9.500L175.200 11L173.800 12.600L175 14.200L173.900 16L175.100 17.800L174 19.600L175 21.300L174 22.500H221L222 21L220.800 19.400L222 17.600L220.900 15.800L222.100 14L221 12.200L222 10.800L221 9.500Z" fill="#d9b66e" opacity=".62"/><path d="M174 11.500H221M174 20.800H221" stroke="#fff" stroke-width=".7" opacity=".3"/><path d="M186 9.500V22.500M203 9.500V22.500" stroke="#7d5a22" stroke-width=".4" opacity=".4"/></g>'
    t=pi(204,36,'Dyscyplina','GRA',18.5,.42)+kr('M176 41C190 39.500 214 40.600 233 39.200',.95)
    c=pi(204,71.6,'24:55' if r else '30:00','CSO',26.5,.75 if r else .35)+(petla(204,62.6,-1) if r else '')
    t+=(pi(204,98.5,'Spacer','GRA',18.5,.42)+pi(204,129,'potem 21:00','GRA',13.5,.3) if r else pi(204,98.5,'Czytam','GRA',18.5,.42)+pi(204,113.7,'książkę','GRA',18.5,.42)+pi(204,129,'o 21:00','GRA',13.5,.3))+pi(204,149,'1 z 3','GRA',17,.42)
    return o+tas+c+f'<g filter="url(#tu)">{t}</g>'
def v3(r):
    o=tlo('3',(92,58,38),(178,136,96),161,1.1,181,'#c4a67c')+lewa('3',m3)+kreskowy(CX,CY,37.9,img('t3',lambda: patyna(76,(214,207,192),(138,112,76),67,.8)),'#1f1a15',3)
    o+=kart('3',146,19,102,141,lambda: papier(102,141,dict(L='tnij',G='tnij',P='rwij',D='rwij'),'krata',37,(('y',72,1),('x',50,1)),None,1.25))
    sp='M0 0V-17C0 -23.500 9 -23.500 9 -17V7C9 15.500 -3.500 15.500 -3.500 7V-12'; s=f'<g transform="translate(156 22) rotate(3)" fill="none" stroke-linecap="round"><path d="{sp}" stroke="#1a100a" stroke-width="2.200" opacity=".35" transform="translate(.7 1.100)"/><path d="{sp}" stroke="#5f584e" stroke-width="1.900"/><path d="{sp}" stroke="#cfc9bc" stroke-width="1.050"/><path d="{sp}" stroke="#f4f0e6" stroke-width=".4" transform="translate(-.25 -.25)"/></g>'
    t=pi(204,38.500,'Dyscyplina','SQP',22,.5)+kr('M178 43.500C192 41.500 214 43 233 41.500',.9)
    c=pi(197.5,76.6,'24:55' if r else '30:00','CSO',27.0,.75 if r else .35)+(petla(197.5,67.6,-1) if r else '')
    t+=(pi(197.5,105,'Spacer','SQP',21,.5)+pi(197.5,130,'potem 21:00','SQP',16,.35) if r else pi(197.5,101,'Czytam','SQP',21,.5)+pi(197.5,116,'książkę','SQP',21,.5)+pi(197.5,131,'o 21:00','SQP',16,.35))+pi(197.5,150,'1 z 3','SQP',19,.5)
    return o+c+f'<g filter="url(#tu)">{t}</g>'+s
def zdjecie(wars,plik):
    import subprocess,time
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1)
    try:
        kom=''.join(f'<div><b>{t}</b><div class="p">'+''.join(f'<svg viewBox="-7 -7 276 192" width="552" height="384" style="overflow:visible">{f(r)}</svg>' for r in (0,1))+'</div></div>' for t,f in wars)
        open('/home/claude/wid/_ze.html','w').write(f"<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}{FN}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}body{{margin:0;background:#8a857c}}#o{{padding:26px 30px 20px;width:max-content}}#o b{{display:block;font:700 30px Os,Oswald;color:#f6efde;margin:4px 0 8px}}.p{{display:flex;gap:26px;margin-bottom:12px}}</style>{D3}{mech.DM}{DE}{DEZ}<div id=o>{kom}</div>")
        with sync_playwright() as p:
            b=p.chromium.launch(); g=b.new_page(viewport={'width':1250,'height':1400},device_scale_factor=1.6); g.goto('http://localhost:8790/_ze.html'); g.wait_for_timeout(2000); g.locator('#o').screenshot(path=plik); b.close()
    finally: srv.kill()
if __name__=='__main__':
    f='/home/claude/Budzik podrozny - kartka z zeszytu.png'
    zdjecie((('1  Okrągły, kartka w kratkę',v1),('2  Na harmonijce, kartka w linie na taśmie',v2),('3  Na plecionce, kartka na spinaczu',v3)),f)
    i=Image.open(f).convert('RGB'); w,h=i.size; print(i.size); i.crop((0,0,w//2,h)).save('/tmp/a.png'); i.crop((w//2,0,w,h)).save('/tmp/b.png')
