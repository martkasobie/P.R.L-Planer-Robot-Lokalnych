# Telegram w kolorze kwitu bagażowego: 3 wersje + pasek biletów w tym samym papierze
import kwity
from kwity import *
KRAFT,BRUD=(224,204,166),(122,82,42)
BR='#5a4933'; l='#2b2019'
def tasma(k,i,x,y,s,fs=14.5,w=700,kol=CZ,ro=0,rw=False,c=(242,232,206)):
    W_=len(s)*fs*.601+14
    def ms(d,z):
        rng=np.random.default_rng(90+i); lw=[(rng.uniform(0,2.2) if rw else .4*(j%2),j*17.5/8) for j in range(9)]; pr=[(W_-(rng.uniform(0,2.2) if rw else .4*(j%2)),j*17.5/8) for j in range(9)]; d.polygon([(a*z,b*z) for a,b in lw+pr[::-1]],fill=255)
    return f'<g transform="rotate({ro} {x} {y})">'+pl(f'{k}t{i}',lambda: arkusz(W_,17.5,ms,c,(150,108,62),70+i,st=.5),x,y,W_,17.5,'ws')+M(x+7,y+13,s,fs,kol,w=w)+'</g>'
def datownik(x,y,r=30,ro=-11,al=.86,id_='lk'):
    k=r/30; return f'<g filter="url(#ste)" opacity="{al}"><g transform="translate({x} {y}) rotate({ro}) scale({k})"><g fill="none" stroke="{CZ}"><circle r="30" stroke-width="2"/><circle r="19.500" stroke-width="1"/><path d="M-29 -7H29M-29 7H29" stroke-width="1.200"/></g><path id="{id_}" d="M-22.500 0A22.500 22.500 0 0 1 22.500 0" fill="none"/><text class="os" style="font-size:7.500px;font-weight:700;letter-spacing:1px" fill="{CZ}" text-anchor="middle"><textPath href="#{id_}" startOffset="50%">P.R.L. POCZTA</textPath></text>{O(0,4.6,"31.XII.26",12,CZ,"middle")}{O(0,16.500,"★",7,CZ,"middle")}</g></g>'
def trabka(x,y,s=1,kol=CZ): # trąbka pocztowa
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{kol}" stroke-linecap="round"><circle r="7.200" stroke-width="2"/><circle r="4" stroke-width="1.100"/><path d="M0 -7.200H-14" stroke-width="2"/><path d="M-16.500 -9.400V-5" stroke-width="2"/><path d="M0 6.200C6 6.200 11 4.600 15.500 .5Q17.800 6.500 15.500 13.500C11 9.600 6 8.200 0 8.200Z" fill="{kol}" stroke-width=".8" stroke-linejoin="round"/></g>'
def lak(r=19): # pieczęć z laku z odciśniętym plusem
    n=int(r*2.5*10); y,x=(np.mgrid[0:n,0:n]+.5)/10-r*1.25; rng=np.random.default_rng(5); th=np.arctan2(y,x); q_=np.hypot(x,y)
    R=r*(1+.045*np.sin(3*th+1)+.04*np.sin(5*th+.4)+.025*np.sin(9*th+2)); d=R-q_; z=2.6*np.sqrt(np.clip(1-(1-np.clip(d/3.4,0,1))**2,0,1)); w=r*.70
    z=z-1.5*np.clip((w-q_)/.9+.5,0,1); z=z+.35*np.exp(-((q_-r*.60)/.45)**2)
    a,b=r*.40,r*.105; pd=np.maximum(np.minimum(b-np.abs(x),a-np.abs(y)),np.minimum(b-np.abs(y),a-np.abs(x))); z=z+1.35*np.clip(pd/.9+.5,0,1)+.10*G(rng.standard_normal((n,n)),14)*14
    z=G(z,2.2); gy,gx=np.gradient(z*10); nn=np.sqrt(1+gx**2+gy**2); t=(gx*.55+gy*.85)/nn; nz=1/nn; sp=np.clip((gx*.5+gy*.75+.52)/nn/1.03,0,1)**26
    L_=np.clip(.70*nz+.62*t*1.0+.12,.12,1.5); c=np.array((146,34,26.))*L_[...,None]*1.12+np.array((255,214,190.))*sp[...,None]*.42; pc=np.clip(pd/.5+.5,0,1)[...,None]*.42; c=c*(1-pc)+np.array((238,204,170.))*np.clip(L_,0,1.1)[...,None]*pc
    return Image.fromarray(np.dstack([np.clip(c,0,255),np.clip(d*10/1.5,0,1)*255]).astype('uint8'),'RGBA')
def pieczec(x,y,r=19): return f'<g filter="url(#pc)">{IM(img("lak",lak),x-r*1.25,y-r*1.25,r*2.5,r*2.5)}</g>'
def pap_(k,ms,seed,w=362,**e): return pl(k,lambda: arkusz(w,180,ms,KRAFT,BRUD,seed,**e),0,0,w,180)
# 1: układ jak kwit bagażowy: ramka, naklejone paski, odcinek z plusem
def t1():
    def ms(d,s): d.rounded_rectangle((0,0,362*s,180*s),1.5*s,fill=255); dziury(d,s,281,3,180)
    o=pap_('t1',ms,3,zg=(('x',140,.9),('y',92,.6)),gil=((150,96,60),(4,8,276,172),.17),st=1.1)
    t=f'<rect x="9" y="9" width="264" height="162" fill="none" stroke="{l}" stroke-width="1.600"/><rect x="12" y="12" width="258" height="156" fill="none" stroke="{l}" stroke-width=".5"/>'
    t+=S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+L(12,136,270,136,s=.8)+L(188,136,188,168,s=.8)
    t+=O(20,147,'STOŁÓWKA DONOSI',7.5,BR,w=500,ls=.8)+O(196,147,'NAWYKI',7.5,BR,w=500,ls=.8)+O(321,75,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(293,100,349,100,s=.7)+O(321,163,'DOPISZ',9.5,KR,'middle',ls=1); o+=DR(t)
    o+=trabka(321,34,1.35,l).replace('<g ','<g opacity=".88" ',1)+M(262,34,'№ 0365',13.5,KR,'end')+O(321,94,'31 XII',16.5,KR,'middle')
    for i,(z,x,ro) in enumerate((('ZADZWONIĆ DO URZĘDU',19,-.5),('ODEBRAĆ PACZKĘ',22,.4),('PODLAĆ KWIATY',18,-.25))): o+=tasma('t1',i,x,49.5+i*20.8,z,ro=ro)
    o+=tasma('t1',3,20,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,.4)
    return o+M(20,162,'Gulasz z kaszą',14.5,KR)+M(196,162,'1 z 3',14.5)+plus(321,130,17)
# 2: telegram składany, zaklejony lakiem; tekst pisany wprost na blankiecie
def t2():
    ms=lambda d,s: d.rounded_rectangle((0,0,362*s,180*s),1.5*s,fill=255)
    o=pap_('t2',ms,23,zg=(('y',46,1.1),('y',131,1.1)),pasy=((0,0,362,5,(124,27,21),.95),(0,175,362,180,(124,27,21),.95)),plamy=((250,80,15),),st=1.1)
    t=trabka(31,24,1.05,l)+S_(53,34,'TELEGRAM',24,l,ls=1.6)+O(232,20,'NADANO DNIA',7,BR,w=500,ls=.7)+O(300,20,'NUMER',7,BR,w=500,ls=.7)+L(224,12,224,40,l,.7)+L(292,12,292,40,l,.7)
    t+=''.join(L(16,69+i*19.5,284,69+i*19.5,BR,.6,'1 2') for i in range(3))+O(16,143,'STOŁÓWKA DONOSI',7.5,BR,w=500,ls=.8)+O(196,143,'NAWYKI',7.5,BR,w=500,ls=.8)+L(188,137,188,168,l,.7)+O(322,166,'DOPISZ',9.5,KR,'middle',ls=1); o+=DR(t)
    o+=datownik(313,79,27,-9,.8,'lk2')
    o+=''.join(M(16,65.5+i*19.5,z,15.5) for i,z in enumerate(('ZADZWONIĆ DO URZĘDU','ODEBRAĆ PACZKĘ','PODLAĆ KWIATY')))+M(16,123,'I JESZCZE 2 SPRAWY',12.5,BR,w=400)
    return o+M(232,35,'31 XII',14)+M(300,35,'0365',14.5,KR)+M(16,160,'Gulasz z kaszą',14.5,KR)+M(196,160,'1 z 3',14.5)+pieczec(322,134,18.5)
# 3: słupy i druty w nagłówku, urwane kawałki taśmy, klucz telegrafu jako plus
def t3():
    def ms(d,s):
        rng=np.random.default_rng(12); g_=G(rng.standard_normal(182),2.2); g_=g_/np.abs(g_).max()*1.8; d.polygon([(0,0),(362*s,0)]+[((360+g_[i])*s,i*s) for i in range(181)]+[(0,180*s)],fill=255); d.ellipse((7*s,84*s,16*s,93*s),fill=0); d.ellipse((7*s,140*s,16*s,149*s),fill=0)
    o=pap_('t3',ms,37,zg=(('x',232,.8),),plamy=(),st=1.15)
    dr=''
    X=(26,122,218,314)
    for a in X: dr+=L(a,9,a,44,l,1.8)+L(a-9,14,a+9,14,l,1.5)+L(a-6.5,20,a+6.5,20,l,1.2)+''.join(f'<circle cx="{a+s*q_}" cy="{yy-2}" r="1.300" fill="{l}"/>' for q_,yy in ((8,14),(5.5,20)) for s in (-1,1))
    for a,b in zip((-70,)+X,X+(410,)):
        for off,yy in ((8,11.5),(-8,11.5),(5.5,17.5),(-5.5,17.5)): dr+=f'<path d="M{max(a+off,.5)} {yy if a+off>0 else yy+3}Q{(max(a+off,0)+min(b+off,360))/2} {yy+7} {min(b+off,360)} {yy if b+off<360 else yy+3}" stroke="{l}" stroke-width=".55" fill="none"/>'
    t=dr+L(0,44,361,44,l,1.8)+L(0,46.3,361,46.3,l,.5)+L(26,138,274,138,l,.7)+L(200,138,200,170,l,.7)+O(26,149,'STOŁÓWKA DONOSI',7.5,BR,w=500,ls=.8)+O(208,149,'NAWYKI',7.5,BR,w=500,ls=.8)+O(318,166,'DOPISZ',9.5,KR,'middle',ls=1)+O(318,61,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(290,85,346,85,l,.7); o+=DR(t)
    o+=pl('t3n',lambda: arkusz(150,25,lambda d,s: d.rectangle((0,0,150*s,25*s),fill=255),(124,30,23),(60,14,10),51,st=.8),59,14,150,25,'ws',ex='transform="rotate(-.8 134 26)"')+f'<g transform="rotate(-.8 134 26)">{S_(134,33.5,"TELEGRAM",21,"#f3e4c2","middle",2)}</g>'
    for i,(z,x,ro) in enumerate((('ZADZWONIĆ DO URZĘDU',26,.6),('ODEBRAĆ PACZKĘ',34,-.8),('PODLAĆ KWIATY',25,.5))): o+=tasma('t3',i,x,51.5+i*21,z,14.5,ro=ro,rw=True)
    o+=tasma('t3',3,30,115,'I JESZCZE 2 SPRAWY',12.5,400,BR,-.5,True)
    o+=M(26,164,'Gulasz z kaszą',14.5,KR)+M(208,164,'1 z 3',14.5)+O(318,79.5,'31 XII',16.5,KR,'middle')+M(318,101,'№ 0365',12.5,CZ,'middle')
    return o+plus(318,132,18,'ba')
def pasek(r):
    import re
    img.__globals__['PAP'].pop('c2',None); s=re.sub(r'\(228,214,184\)','KRAFT',SRC).replace('((a-2.6)*s','((a+6-2.6)*s').replace('(a+2.6)*s','(a+6+2.6)*s')
    ns=dict(vars(kwity)); ns['KRAFT']=KRAFT; exec(s,ns); h=ns['c2']()
    if not r: h=h.replace('24:55','30:00').replace('POZOSTAŁO','NASTAWIONO')
    return h
import inspect; SRC=inspect.getsource(kwity.c2)
kwity.KOM=(('1  Naklejone paski, z odcinkiem jak w kwicie',t1,lambda: pasek(1)),('2  Składany, zapieczętowany lakiem',t2,lambda: pasek(0)),('3  Z drutami i urwaną taśmą',t3,lambda: pasek(1)))
if __name__=='__main__': kwity.zdj('/home/claude/Telegram - 3 warianty.png')
