import numpy as np
from PIL import Image,ImageDraw,ImageFont
B='/home/claude/p.r.l-planer-robot-lokalnych/'; O=Image.open(B+'icon-512.png').convert('RGBA'); K=4
bialy=Image.new('RGBA',O.size,(255,255,255,255)); bialy.alpha_composite(O); O=bialy
def bez_ramki():
    m=Image.new('L',(2048,2048),0); ImageDraw.Draw(m).rounded_rectangle((24*4,24*4,488*4,486*4),112*4,fill=255); m=m.resize((512,512),Image.LANCZOS); w=Image.new('RGBA',(512,512),(255,255,255,255)); w.paste(O,(0,0),m); return w
N=bez_ramki()
def plansza(zr,cx,cy,sr,bok=1024): # sr: średnica widocznego pola w jednostkach rysunku; płótno 108/72
    c=sr*1.5; s=bok/c; w=Image.new('RGBA',(bok,bok),(255,255,255,255)); r=zr.resize((round(512*s),)*2,Image.LANCZOS); w.paste(r,(round(bok/2-cx*s),round(bok/2-cy*s))); return w,s
def A(): return plansza(O,256,256,500)[0]
def Bw(): return plansza(N,254.5,257,524)[0]
def C():
    w,s=plansza(N,256,251,482); d=ImageDraw.Draw(w); y=lambda v: 512+(v-251)*s
    # wstęga przez całą szerokość, napis zostaje oryginalny
    d.rectangle((0,y(254.3),1024,y(369.2)),fill=(0,0,0,255)); d.rectangle((0,y(257.2),1024,y(366.3)),fill=O.getpixel((100,300)))
    # końcówki wstęgi i ich cień znikają, notatnik pod spodem zostaje
    d.rectangle((0,y(369.4),512+(92-256)*s+0,y(382)),fill='white'); d.rectangle((512+(421.5-256)*s,y(369.4),1024,y(381)),fill='white')
    d.rectangle((512+(93.5-256)*s,y(369.4),512+(420.5-256)*s,y(373)),fill=O.getpixel((300,250))); d.rectangle((512+(92.5-256)*s,y(369.4),512+(97-256)*s,y(381)),fill=O.getpixel((300,250))); d.rectangle((512+(417-256)*s,y(369.4),512+(421-256)*s,y(381)),fill=O.getpixel((300,250)))
    t=O.crop((150,262,360,362)); t=t.resize((round(210*s),round(100*s)),Image.LANCZOS); w.paste(t,(round(512+(150-256)*s),round(y(262))))
    return w
    
def maska(k,n=512):
    q=n*4; y,x=np.mgrid[0:q,0:q]; x=np.abs((x+.5)/q*2-1); y=np.abs((y+.5)/q*2-1)
    if k=='kolo': a=x**2+y**2<=1
    elif k=='samsung': a=x**4.6+y**4.6<=1
    else:
        r=.42; dx=np.maximum(x-(1-r),0); dy=np.maximum(y-(1-r),0); a=dx**2+dy**2<=r*r
    return Image.fromarray((a*255).astype('uint8')).resize((n,n),Image.LANCZOS)
def widok(p,k,n): b=p.width; q=p.crop((b//6,b//6,b-b//6,b-b//6)).resize((n,n),Image.LANCZOS); q.putalpha(maska(k,n)); return q
if __name__=='__main__':
    stare=Image.open(B+'apk/android/app/src/main/res/mipmap-xxxhdpi/ic_launcher_foreground.png').convert('RGBA').resize((1024,1024),Image.LANCZOS)
    f=lambda z,g='gruby': ImageFont.truetype(B+f'apk/android/app/src/main/res/font/oswald_{g}.ttf',z)
    W=[('TERAZ',stare),('A  Cała ikona z ramką',A()),('B  Bez ramki, większa',Bw()),('C  Wstęga do brzegów',C())]; M=[('Samsung','samsung'),('Pixel','kolo'),('Xiaomi, inne','kw')]
    S=Image.new('RGB',(300+4*330,120+3*340),'#4a4643'); d=ImageDraw.Draw(S)
    for i,(t,p) in enumerate(W):
        d.text((300+i*330+140,60),t,font=f(27),fill='#f6efde',anchor='mm')
        for j,(n,k) in enumerate(M):
            v=widok(p,k,280); S.paste(v,(300+i*330,110+j*340),v)
    for j,(n,k) in enumerate(M): d.text((40,250+j*340),n,font=f(30),fill='#d9ad62',anchor='lm')
    S.save('/home/claude/Ikona - warianty.png')
