import numpy as np
from PIL import Image, ImageFilter
rng=np.random.default_rng(11); N=720
def gl(s,amp,sy=None):
    sy=sy or s; a=rng.normal(size=(N//sy+3,N//s+3)); i=Image.fromarray(((a-a.min())/np.ptp(a)*255).astype('uint8')).resize((N,N),Image.BICUBIC); return (np.asarray(i,float)/255-.5)*2*amp
z=lambda n,g: Image.fromarray(np.clip(g,0,255).astype('uint8')).save(n)
# drewno: słoje wzdłuż poziomu, lekko falujące
y,x=np.mgrid[0:N,0:N]; f=y+gl(240,26,90)+gl(60,3,20); sl=np.sin(f*2*np.pi/13)*9+np.sin(f*2*np.pi/47+1)*13; por=np.where(gl(26,1,2)>.62,-26,0)
z('drewno.png',214+sl+gl(90,8,2)+por+rng.normal(size=(N,N))*3)
# lakier młotkowy
h=gl(7,1)+gl(11,.7); gy,gx=np.gradient(h); z('mlotek.png',206+(gx+gy)*150)
# zagniecenia cienkiego papieru: fasetki z ostrymi krawędziami
p=rng.uniform(-60,N+60,(46,2)); v=rng.uniform(-1,1,(46,2)); d=((x[...,None]-p[:,0])**2+(y[...,None]-p[:,1])**2); k=np.argsort(d,axis=2)[...,:2]; a=k[...,0]
fac=(x-p[a,0])*v[a,0]*.10+(y-p[a,1])*v[a,1]*.10; ed=np.sqrt(np.take_along_axis(d,k[...,1:2],2)[...,0])-np.sqrt(np.take_along_axis(d,k[...,:1],2)[...,0])
g=238+fac.clip(-13,13)-np.exp(-ed/1.6)*22+np.exp(-((ed-4)/2)**2)*8; z('zgniot.png',np.asarray(Image.fromarray(g.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)),float)+rng.normal(size=(N,N))*2.5)
