import numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng=np.random.default_rng(31); N=720; y,x=np.mgrid[0:N,0:N].astype(float)
def gl(s,amp,sy=None):
    sy=sy or s; a=rng.normal(size=(N//sy+3,N//s+3)); i=Image.fromarray(((a-a.min())/np.ptp(a)*255).astype('uint8')).resize((N,N),Image.BICUBIC); return (np.asarray(i,float)/255-.5)*2*amp
def bl(a,r): m,s=a.min(),np.ptp(a)+1e-9; return np.asarray(Image.fromarray(((a-m)/s*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),float)/255*s+m
def zap(n,g): Image.fromarray(np.clip(g,0,255).astype('uint8')).save(n)
K=lambda *c: np.array(c,float)
mix=lambda a,b,m: a*(1-m[...,None])+b*m[...,None]
def warstwa(f):
    i=Image.new('L',(N*2,N*2),0); f(ImageDraw.Draw(i)); return np.asarray(i.resize((N,N),Image.LANCZOS),float)/255
def rysy(ile,dl,kat=.5,mx=230):
    def f(d):
        for _ in range(ile):
            a=rng.uniform(0,2*N,2); k=rng.uniform(-kat,kat); l=rng.uniform(dl*.3,dl)*2; d.line([tuple(a),(a[0]+l,a[1]+k*l)],fill=int(rng.uniform(70,mx)),width=int(rng.integers(1,4)))
    return warstwa(f)
def pekn(ile,dl):
    def f(d):
        for _ in range(ile):
            a,b=rng.uniform(0,2*N,2); n=int(rng.uniform(.4,1)*dl/6); p=[]
            for i in range(n): p.append((a,b)); a+=12; b+=rng.normal()*1.5
            for i in range(n-1): d.line([p[i],p[i+1]],fill=255,width=max(1,int(5*np.sin(np.pi*i/n)+rng.uniform(0,1.4))))
    return warstwa(f)
slo=lambda s,a: np.sin((y+gl(230,a,80)+gl(50,3,14))/s)
wl=gl(150,1,1)+gl(60,.8,1)+gl(24,.6,2) # włókna
gw=lambda pts: np.clip(sum(np.exp(-(((x-a)**2+(y-b)**2)/14.)) for a,b in pts),0,1)
# D4 wyszarzała deska
m=np.clip(.5+slo(5,16)*.22+wl*.33+gl(130,.35,40),0,1); f=mix(K(92,84,74),K(172,162,146),m); f=mix(f,K(120,92,64),np.clip(gl(120,1.5,60)-.35,0,.55)); f=mix(f,K(34,28,23),pekn(150,170)*.92)
pt=[(rng.uniform(0,N),rng.uniform(0,N)) for _ in range(26)]; f=mix(f,K(84,48,28),np.clip(sum(np.exp(-(((x-a)**2/60+(y-b)**2/60))) for a,b in pt),0,.7)); f=mix(f,K(30,22,18),gw(pt)); zap('dr_deska.png',f+rng.normal(size=(N,N,1))*5)
# D5 stary dąb: pory, plamy atramentu i kubka, rysy
m=np.clip(.48+slo(6.5,22)*.17+wl*.3,0,1); f=mix(K(70,46,28),K(134,96,60),m); f=mix(f,K(40,26,16),(gl(18,1,2)>.42)*.55*1.); pl=np.clip(gl(80,1.7)-.55,0,1); f=mix(f,K(38,26,20),pl*.6)
for a,b,r in ((190,120,46),(520,330,52),(250,560,44)): q=np.abs(np.hypot(x-a,y-b)-r); f=mix(f,K(34,22,15),np.exp(-(q/2.6)**2)*.55*np.clip(.6+gl(60,.9),0,1))
f=mix(f,K(170,134,92),rysy(130,80)*.62); f=mix(f,K(26,17,11),pekn(36,110)*.85); zap('dr_dab.png',f+rng.normal(size=(N,N,1))*5)
# D6 starta bejca: ciemna farba zdarta do gołego drewna
go=np.clip(.5+slo(5.5,18)*.24+wl*.3,0,1); g=mix(K(142,104,66),K(196,160,112),go); c=K(60,36,25)+(wl*7)[...,None]+(slo(5.5,18)*4)[...,None]
ma=np.clip((gl(90,1.2,26)+gl(26,.8,6)+gl(9,.45,2)-.42)*2.6,0,1); f=mix(c,g,ma*.8); f=mix(f,K(28,15,10),np.clip(1-np.abs(ma-.25)*7,0,1)*.3); f=mix(f,K(186,150,104),rysy(90,60)*.7); f=mix(f,K(22,13,9),pekn(40,120)*.85); zap('dr_bejca.png',f+rng.normal(size=(N,N,1))*5)
# D7 zdarta bejca w kolorze starego dębu
rng=np.random.default_rng(64)
wl=gl(150,1,1)+gl(60,.8,1)+gl(24,.6,2); go=np.clip(.5+slo(5.5,18)*.22+wl*.3,0,1); g=mix(K(128,98,64),K(178,146,104),go); m=np.clip(.48+slo(6.5,22)*.17+wl*.3,0,1); c=mix(K(62,41,26),K(118,83,51),m); c=mix(c,K(38,25,16),(gl(18,1,2)>.42)*.5)
ma=np.clip((gl(90,1.2,26)+gl(26,.8,6)+gl(9,.45,2)-.4)*2.6,0,1); f=mix(c,g,ma*.8); f=mix(f,K(34,22,14),np.clip(1-np.abs(ma-.22)*6,0,1)*.35); f=mix(f,K(176,142,100),rysy(90,60)*.6); f=mix(f,K(24,16,10),pekn(44,120)*.85); zap('dr_dabz.png',f+rng.normal(size=(N,N,1))*5)
# M4 poczerniałe żelazo z nalotem rdzy
b=gl(26,1)+gl(8,.6)+gl(3,.4); f=mix(K(38,35,33),K(76,71,66),np.clip(.45+b*.26,0,1)); r=np.clip((gl(70,1.2)+gl(20,.7)+gl(6,.45)-.62)*2.4,0,1); f=mix(f,mix(K(84,44,24),K(134,78,40),np.clip(.5+b*.4,0,1)),r*.85); f=mix(f,K(118,112,104),rysy(110,60)*.45); zap('me_zelazo.png',f+rng.normal(size=(N,N,1))*6)
# M5 stary cynk: matowa szarość, zacieki, naloty
b=gl(60,1)+gl(18,.6)+gl(5,.3); f=mix(K(52,50,47),K(92,88,82),np.clip(.5+b*.33,0,1)); f=mix(f,K(122,117,107),np.clip((gl(22,1.1)+gl(6,.5)-.72)*2,0,1)*.55); f=mix(f,K(44,41,37),np.clip((gl(14,1.2,220)+gl(60,.4,300)-.5)*1.7,0,1)*.6); f=mix(f,K(40,37,34),rysy(150,70)*.6); f=mix(f,K(136,130,120),rysy(70,40)*.5); f=mix(f,K(104,66,40),np.clip((gl(40,1.2)+gl(9,.5)-1.0)*3,0,1)*.7); zap('me_cynk.png',f+rng.normal(size=(N,N,1))*5)
# M6 zardzewiała stal
b=gl(34,1)+gl(11,.8)+gl(4,.6); f=mix(K(50,32,24),K(104,64,42),np.clip(.45+b*.3,0,1)); f=mix(f,K(128,84,54),np.clip((gl(9,1)+gl(3,.7)-.55)*1.6,0,1)*.55); f=mix(f,K(52,48,45),np.clip((gl(100,1.4)+gl(24,.7)+gl(7,.4)-.5)*3,0,1)*.88); f=mix(f,K(30,18,13),np.clip((gl(4,1)-.52)*3,0,1)*.8); zap('me_rdza.png',f+rng.normal(size=(N,N,1))*7)
