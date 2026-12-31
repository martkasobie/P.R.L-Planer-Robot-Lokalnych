# papiery do Notatnika: 4 gramatury + kartki do czytania; zapis do /tmp/pap/*.webp
import kwity,os; from telegram3 import *; from archiwum import pros
kwity.q=3; os.makedirs('/tmp/pap',exist_ok=True)
def z(n,im,q_=86): im.save(f'/tmp/pap/{n}.webp',quality=q_,method=6)
def rwany(w,h,seed,amp):
    def f(d,s):
        r=np.random.default_rng(seed); g=lambda n: (lambda a: a/np.abs(a).max()*amp)(G(r.standard_normal(n),2.5)+.6*G(r.standard_normal(n),.8)); a,b,c,e=g(int(w)+1),g(int(h)+1),g(int(w)+1),g(int(h)+1); k=amp+.5
        d.polygon([(x*s,(k+a[x])*s) for x in range(int(w)+1)]+[((w-k+b[y])*s,y*s) for y in range(int(h)+1)]+[(x*s,(h-k+c[x])*s) for x in range(int(w),-1,-1)]+[((k+e[y])*s,y*s) for y in range(int(h),-1,-1)],fill=255)
    return f
W_,H_=373,452
# 30 g przebitka: cienka, pofalowana, prześwituje poprzednia strona
a=np.asarray(arkusz(W_,H_,pros(W_,H_,1),(243,237,220),(170,140,96),5,st=.35)).astype(float).copy(); hh,ww=a.shape[:2]; r=np.random.default_rng(3); f=G(r.standard_normal((hh,ww)),(70,16))+.6*G(r.standard_normal((hh,ww)),(18,50)); f/=f.std(); gx=np.gradient(f,axis=1); gx/=gx.std(); a[...,:3]*=(1+.020*gx+.008*f)[...,None]
T_=Image.new('L',(ww,hh),0); d=ImageDraw.Draw(T_); ft=ImageFont.truetype(kwity.__file__.replace('kwity.py','')+'../p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/courier_zwykly.ttf',45)
for i,s in enumerate(('grabie, sznurek, nasiona','rzodkiewki, konewka,','rękawice ogrodowe','','kupić w sobotę rano,','zanim zamkną o 13')): d.text((60,105+i*78),s,font=ft,fill=255)
t=np.asarray(T_.transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(2.2)),float)[...,None]/255*.10; a[...,:3]=a[...,:3]*(1-t)+np.array((90,74,52.))*t; z('p1',Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA'))
# 60 g zeszyt w kratkę
zeszyt.Q=3; i=papier(W_,H_,dict(L='tnij',G='tnij',P='tnij',D='tnij'),'krata',11,(('y',H_*.52,.6),),None,.3)[0]; zeszyt.Q=8; z('p2',i.crop((9,9,i.width-9,i.height-9)))
# 80 g szary makulaturowy z drobinkami
a=np.asarray(arkusz(W_,H_,pros(W_,H_,1),(214,203,180),(104,80,50),21,st=.6)).astype(float).copy(); im=Image.fromarray(a.astype('uint8'),'RGBA'); d=ImageDraw.Draw(im,'RGBA'); r=np.random.default_rng(8)
for _ in range(900): x,y,l,o=r.random()*im.width,r.random()*im.height,r.uniform(1.5,9),r.random()*6.3; c=[(92,74,50),(120,98,68),(246,238,220),(70,60,48)][r.integers(4)]; d.line((x,y,x+l*math.cos(o),y+l*math.sin(o)),fill=c+(int(r.uniform(40,120)),),width=int(r.choice([1,1,2])))
z('p3',im)
# 200 g gruby, czerpany: wyraźna faktura i strzępione brzegi
a=np.asarray(arkusz(W_,H_,rwany(W_,H_,4,2.6),(238,227,200),(140,104,62),31,st=.75)).astype(float).copy(); hh,ww=a.shape[:2]; r=np.random.default_rng(6); f=G(r.standard_normal((hh,ww)),2.0); f/=f.std(); g=G(r.standard_normal((hh,ww)),5); g/=g.std(); h_=f*.7+g*.6; gy,gx=np.gradient(h_); a[...,:3]*=np.clip(1-(gx*.55+gy*.85)*.085,.8,1.15)[...,None]; z('p4',Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA'))
# kartki do czytania
z('c1',arkusz(393,800,pros(393,800,0),(239,230,208),(140,104,62),41,(('y',400,.5),),st=.5)); z('c2',arkusz(361,620,pros(361,620,2),(241,233,213),(140,104,62),42,(('y',207,.8),('y',414,.8)),((285,520,26),),st=.8)); z('c3',arkusz(361,620,pros(361,620,2),(241,233,213),(140,104,62),43,(),(),st=.7)); z('t1',arkusz(393,700,lambda d,s: d.polygon([(X*s,Y*s) for X,Y in ((0,30),(18,30),(28,0),(170,0),(180,30),(393,30),(393,700),(0,700))],fill=255),(203,178,130),(110,76,40),44,st=.7)); z('c4',arkusz(361,620,rwany(361,620,7,1.6),(240,231,208),(140,104,62),45,(('x',180,.6),),st=.8))
