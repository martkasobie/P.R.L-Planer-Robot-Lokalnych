import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(7); N=720
def gladki(s,amp): 
    a=rng.normal(size=(N//s+2,N//s+2)); i=Image.fromarray(((a-a.min())/(np.ptp(a))*255).astype('uint8')).resize((N,N),Image.BICUBIC); return (np.asarray(i,float)/255-.5)*2*amp
def zapisz(n,g,baza=128): # szara mapa do nakładania trybem overlay/multiply
    Image.fromarray(np.clip(g,0,255).astype('uint8')).save(n)
ziarno=rng.normal(size=(N,N))
# papier maszynowy: ziarno, chmurki, włókna
def wlokna(ile,dl,jas):
    i=Image.new('L',(N*2,N*2),128); d=ImageDraw.Draw(i)
    for _ in range(ile):
        x,y=rng.uniform(0,2*N,2); a=rng.uniform(0,6.3); p=[(x,y)]
        for _ in range(5): a+=rng.normal()*.5; x+=np.cos(a)*dl; y+=np.sin(a)*dl; p.append((x,y))
        d.line(p,fill=int(128+rng.choice([-1,1])*rng.uniform(8,jas)),width=1)
    return np.asarray(i.resize((N,N),Image.LANCZOS),float)-128
b=np.asarray(Image.fromarray((ziarno*40+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)),float)-128
zapisz('papier.png',246+b*.35+gladki(120,7)+gladki(30,3)+wlokna(700,7,46)*.8)
zapisz('karton.png',232+b*.7+gladki(160,12)+gladki(24,6)+wlokna(2600,5,90)*1.0)
zapisz('gazeta.png',238+b*.6+gladki(60,8)+wlokna(1200,3,70))
m=np.cumsum(rng.normal(size=(N,N)),axis=1); m-=m.mean(axis=1,keepdims=True)
szl=np.asarray(Image.fromarray((rng.normal(size=(N,N))*50+128).clip(0,255).astype('uint8')).resize((N*30,N)).crop((0,0,N,N)),float)-128
zapisz('metal.png',214+szl*.16+gladki(200,10)+b*.15)
y,x=np.mgrid[0:N,0:N]; w=((x//3+y//3)%2)*22-11+np.sin(x*2*np.pi/6)*9+np.sin(y*2*np.pi/6)*9
zapisz('juta.png',196+w+gladki(6,16)+gladki(40,10)+b*.5)
kor=gladki(5,26)+gladki(11,18)+b*.9
zapisz('korek.png',196+kor)
# zabrudzenia i ślad po szklance (czerń z przezroczystością)
i=Image.new('L',(600,600),0); d=ImageDraw.Draw(i)
for k in range(5): d.ellipse([60+k*2,60-k,520-k,520+k],outline=int(rng.uniform(70,150)),width=int(rng.integers(2,8)))
g=np.asarray(i.filter(ImageFilter.GaussianBlur(3)),float)*(.55+.45*np.clip(gladki(90,1.4)[:600,:600]+.5,0,1)); o=np.zeros((600,600,4),'uint8'); o[...,:3]=(92,58,28); o[...,3]=g.clip(0,255); Image.fromarray(o).save('kawa.png')
# maska starego tuszu: dziury w pieczątce
t=(b*2.2+gladki(18,60)+gladki(60,40)); o=np.zeros((N,N,4),'uint8'); o[...,3]=np.where(t>-46,255,40); Image.fromarray(o).filter(ImageFilter.GaussianBlur(.6)).save('tusz.png')
