# Cieńsze papiery: 5 do Notatnika (n1..n5), 5 jasnoszarych gazetowych (g1..g5, kafelki bez szwu). Zapis do /tmp/pap2
import numpy as np, os, math
from scipy.ndimage import gaussian_filter as GF
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.abspath(__file__))+'/../..'; O='/tmp/pap2'; os.makedirs(O,exist_ok=True)
def sz(r,h,w,s):
    a=GF(r.standard_normal((h,w)),s,mode='wrap'); return a/a.std()
def wlokna(h,w,ile,seed,kol,dl=(4,16),al=(14,46),gr=1):
    S=2; L=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(L,'RGBA'); r=np.random.default_rng(seed)
    for _ in range(ile):
        x,y,l,o=r.random()*w,r.random()*h,r.uniform(*dl),r.random()*6.28; k=r.uniform(-.5,.5); c=kol[r.integers(len(kol))]+(int(r.uniform(*al)),)
        P=[(x+l*t*math.cos(o+k*t),y+l*t*math.sin(o+k*t)) for t in np.linspace(0,1,6)]
        for dx in (-w,0,w):
            for dy in (-h,0,h): d.line([((X+dx)*S,(Y+dy)*S) for X,Y in P],fill=c,width=gr)
    return np.asarray(L.resize((w,h),Image.LANCZOS)).astype(float)
def nal(a,l): t=l[...,3:]/255; return a*(1-t)+l[...,:3]*t
def baza(h,w,kol,seed,ziarno=.004,chmura=.006,s=60):
    r=np.random.default_rng(seed); return np.array(kol,float)*(1+ziarno*sz(r,h,w,.8)+chmura*sz(r,h,w,s))[...,None]
def zap(n,a,q=95): Image.fromarray(np.clip(np.round(a),0,255).astype('uint8')).save(f'{O}/{n}.webp',quality=q,method=6,use_sharp_yuv=True)
def swiatlo(h,seed,s,moc): # fałdy oświetlone z lewej u góry
    r=np.random.default_rng(seed); f=sz(r,*h,s); gy,gx=np.gradient(f); g=gx+gy; return 1+moc*g/g.std()
def druk(h,w,seed,kol,al,px=17,blur=1.6,lam=3): # przebijający druk z drugiej strony, odwrócony
    T=Image.new('L',(w,h),0); d=ImageDraw.Draw(T); f=ImageFont.truetype(R+'/apk/android/app/src/main/res/font/courier_zwykly.ttf',px); r=np.random.default_rng(seed); kw=w/lam; sl='komunikat plan zakład dostawa zebranie brygada wykonano norma lokalna sprawa w o z do na i miasto poranny'.split()
    for k in range(lam):
        y=6
        while y<h-px:
            if r.random()<.07: y+=px*1.3; continue
            s=''
            while d.textlength(s,font=f)<kw-34: s+=sl[r.integers(len(sl))]+' '
            while d.textlength(s,font=f)>kw-22: s=s[:-1]
            d.text((k*kw+10,y),s,font=f,fill=255); y+=px*1.28
    t=np.asarray(T.transpose(Image.FLIP_LEFT_RIGHT),float); t=GF(t,blur,mode='wrap')[...,None]/255*al; return t,np.array(kol,float)
def brzeg(a,moc=.05,s=7):
    h,w=a.shape[:2]; y,x=np.mgrid[:h,:w]; d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)); return a*(1-moc*np.exp(-d/s))[...,None]
H,W=1240,722; KR=(241,233,213); BR=[(150,122,82),(120,98,66),(255,250,236)]
# --- notatnik
zap('n1',brzeg(baza(H,W,(242,235,217),1,.006,.004),.04))                                            # gładki maszynowy
zap('n2',brzeg(nal(baza(H,W,KR,2,.010,.006),wlokna(H,W,1100,2,BR,(6,22),(45,110))),.05))               # zeszytowy z drobnymi włóknami
a=baza(H,W,(243,237,220),3,.006,.004); t,k=druk(H,W,5,(96,78,54),.13,33,2.6,1); a=a*(1-t)+k*t; zap('n3',brzeg(a*swiatlo((H,W),4,(40,24),.0045)[...,None],.05)) # przebitka
a=baza(H,W,KR,4,.006,.005); x=np.arange(W); y=np.arange(H)[:,None]; r=np.random.default_rng(9); z=1+.021*np.sin(2*np.pi*y/7+.25*sz(r,H,W,30))*(1+.35*sz(r,H,W,12)); p=(x%118)/118; z=z-.045*np.exp(-((p-.5)*118/1.4)**2); zap('n4',brzeg(a*z[...,None],.05)) # prążkowany listowy
a=baza(H,W,(240,231,210),6,.007,.006); f=np.ones((H,W)); yy,xx=np.mgrid[:H,:W].astype(float); r=np.random.default_rng(12)
def zgiecie(d,szer): return -.075*np.exp(-(d/1.5)**2)+.035*np.exp(-((d-3)/2.2)**2)-.028*np.where(d<0,np.exp(d/szer),0)+.012*np.where(d>0,np.exp(-d/szer),0)
f+=zgiecie(yy-H*.5+1.2*sz(r,H,W,(400,40)),60)+zgiecie(xx-W*.5+1.2*sz(r,H,W,(40,400)),46); a=nal(a,wlokna(H,W,350,7,BR,(5,14),(10,28))); zap('n5',brzeg(a*f[...,None],.06)) # cienki, składany na cztery
# --- gazeta: szary bez żółci i bez niebieskiego
Q=720; SZ=[(110,107,101),(150,147,140),(250,249,246)]
zap('g1',baza(Q,Q,(225,221,215),21,.007,.004,70))                                                    # gładki, najjaśniejszy
zap('g2',nal(baza(Q,Q,(217,213,206),22,.014,.006,50),wlokna(Q,Q,1300,22,SZ,(5,17),(40,100))))          # zwykły gazetowy z włóknami
a=baza(Q,Q,(221,217,211),23,.008,.004); t,k=druk(Q,Q,24,(70,68,64),.15,15,1.5,3); zap('g3',a*(1-t)+k*t) # cienki, przebija druk
a=nal(baza(Q,Q,(211,207,200),25,.016,.008,40),wlokna(Q,Q,420,25,[(70,67,62),(120,116,108),(252,251,248)],(1.5,7),(60,140),2)); zap('g4',a) # makulaturowy z drobinkami
r=np.random.default_rng(31); f=sum(np.abs(sz(r,Q,Q,(46,46)))**.8*w for w in (1,.8,.6)); gy,gx=np.gradient(GF(f,1.1,mode='wrap')); g=gx*.8+gy; g/=g.std()
zap('g5',baza(Q,Q,(220,216,210),26,.008,.004)*(1+.016*np.clip(g,-3,3))[...,None]) # cienki, lekko zmięty
