import numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng=np.random.default_rng(23); N=720; y,x=np.mgrid[0:N,0:N].astype(float)
def gl(s,amp,sy=None):
    sy=sy or s; a=rng.normal(size=(N//sy+3,N//s+3)); i=Image.fromarray(((a-a.min())/np.ptp(a)*255).astype('uint8')).resize((N,N),Image.BICUBIC); return (np.asarray(i,float)/255-.5)*2*amp
def bl(a,r): m,s=a.min(),np.ptp(a)+1e-9; return np.asarray(Image.fromarray(((a-m)/s*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),float)/255*s+m
z=lambda n,g: Image.fromarray(np.clip(g,0,255).astype('uint8')).save(n)
# stal szczotkowana: długie cienkie rysy
r=sum(gl(s,a,1) for s,a in ((240,11),(90,8),(30,5))); z('stal.png',226+r+gl(300,7,60))
# lakier młotkowy: okrągłe wgłębienia
from scipy.spatial import cKDTree
p=[]; 
g=np.arange(-12,N+13,11.5)
for i,a in enumerate(g):
    for b in g: p.append((b+(i%2)*5.7+rng.normal()*2.1,a+rng.normal()*2.1))
t=cKDTree(p); d,_=t.query(np.c_[x.ravel(),y.ravel()],k=2); h=bl(np.minimum((d[:,1]-d[:,0]).reshape(N,N),6.5),1.5); gy,gx=np.gradient(h); z('mlot2.png',200-(gx+gy)*62+h*2)
# stara blacha malowana: odpryski i rysy (kolorowa)
f=np.zeros((N,N,3))+np.array([232,228,214]); f+= (gl(140,7)+gl(3,3)+rng.normal(size=(N,N))*3)[...,None]
n=gl(34,1)+gl(9,.75)+gl(4,.35); od=n>np.percentile(n,96.2); ob=(n>np.percentile(n,94.6))&~od
i=Image.new('L',(N,N),0); dr=ImageDraw.Draw(i)
for _ in range(46):
    a=rng.uniform(0,N,2); k=rng.uniform(-.5,.5); l=rng.uniform(15,90); dr.line([tuple(a),(a[0]+l,a[1]+k*l)],fill=int(rng.uniform(70,190)),width=1)
rys=np.asarray(i,float)[...,None]/255
rdza=np.array([128,78,42])+(gl(6,26)+rng.normal(size=(N,N))*8)[...,None]*np.array([1,.75,.5])
f=np.where(ob[...,None],f*1.06+6,f); f=np.where(od[...,None],rdza,f); f=f*(1-rys*.55)
Image.fromarray(f.clip(0,255).astype('uint8')).save('blacha3.png')
# sosna: szerokie słoje i sęki
sx=[(70,60,15),(265,30,11),(470,95,16),(640,40,12),(150,250,14),(390,215,17),(600,290,13),(60,430,15),(300,410,12),(520,470,16),(180,620,14),(440,650,13),(670,600,15)]
yy=y+gl(200,16,70); c=np.zeros((N,N)); 
for a,b,s in sx:
    q=((x-a)/3.1)**2+(y-b)**2; yy+=np.sign(y-b)*(-1)*s*1.5*np.exp(-q/(2*(s*1.25)**2))*-1
    e=np.sqrt(((x-a)/1.25)**2+(y-b)**2); c+=np.where(e<s*.62,-92+np.cos(e*1.5)*14,0)+np.where((e>=s*.62)&(e<s*.85),-46,0)*1
ph=(yy/15)%1; z('sosna.png',bl(236-np.power(ph,3)*48+c+gl(60,6,2),.7)+rng.normal(size=(N,N))*2.5)
# orzech: ciemne, falujące słoje "w górki"
u=y+34*np.sin(x/120+gl(260,1.6))+gl(180,34,60)+gl(40,3,8); v=np.sin(u/4.6)*15+np.sin(u/11+1)*20+np.sin(u/2.3)*6; por=np.where(gl(16,1,2)>.55,-34,0); z('orzech.png',206+v+por+gl(70,10,3))
# mahoń: pionowe pasy połysku i drobne kreski
pas=np.sin((x+gl(300,20,200))/26)*13+np.sin(x/9+gl(200,2))*6; z('mahon.png',220+pas+gl(40,16,1)+np.where(gl(12,1,1)>.66,-22,0))
