# Kalendarz 20F, wiosna: gniazdo z chatą (B3), gniazdo z drugim bocianem w locie (B4), bociany w jeziorku (B5)
from kalend7 import *
def gniazdo(q):
    q.at(0,0); D(q,[(112,206),(115,140),(131,140),(134,206)],BZ); bocian(q,136,134,.86,1,'klek')
    for x,m in ((82,1),(172,-1)):
        q.at(x,128,.62,0,m); D(q,[(-8,4),(-10,-22),(6,-24),(12,4)],BI); D(q,elp(-3,-28,12,10.5),BI); D(q,[(-11,-34),(-12,-24),(-36,-36)],CK2); c=q.p(-5,-30); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2" fill="#2b2622"/>'
    q.at(0,0); R=random.Random(8)
    for i in range(34):
        t=R.uniform(-1,1); yy=R.uniform(122,146); w=56-(yy-122)*.75; cx=123+t*w*.62; l=R.uniform(16,30); a=R.uniform(-.38,.38); q.S(cx-math.cos(a)*l,yy-math.sin(a)*l,cx+math.cos(a)*l,yy+math.sin(a)*l,R.uniform(4,6),R.choice((BZ,'#8a5a34','#a9742a','#57402a')))
def zaba(q,x,y,s,k='#6a6a38'):
    q.at(x,y,s); D(q,elp(0,-7,13,8.5),k); D(q,elp(-6,-16,5,5),k); D(q,elp(6,-16,5,5),k); D(q,[(-13,-4),(-19,2),(-8,2)],k); D(q,[(13,-4),(19,2),(8,2)],k)
    for a in (-6,6): c=q.p(a,-16.500); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.800" fill="#f6f0e1"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="1.400" fill="#2b2622"/>'
def chata(q,x,y,s): # chałupa ze słomianym dachem
    q.at(x,y,s); D(q,[(22,-72),(22,-98),(35,-98),(35,-66)],BZ); D(q,[(-46,0),(-46,-40),(46,-40),(46,0)],'#efe4c8')
    j=q.jed; q.jed=20; q.P([(-60,-36),(-38,-78),(38,-78),(60,-36)],MD); q.jed=j
    D(q,[(-9,0),(-9,-30),(9,-30),(9,0)],BZ)
    for a in (-28,28): D(q,[(a-9,-12),(a-9,-29),(a+9,-29),(a+9,-12)],CE); D(q,[(a-5.5,-15),(a-5.5,-26),(a+5.5,-26),(a+5.5,-15)],'#f1dca6')
def plot(q,x0,n,y):
    q.at(0,0); q.S(x0-6,y-15,x0+n*15-8,y-16,4,BZ)
    for i in range(n): D(q,[(x0+i*15-3.5,y),(x0+i*15-3.5,y-22),(x0+i*15,y-28),(x0+i*15+3.5,y-22),(x0+i*15+3.5,y)],('#8a5a34',BZ)[i%2])
def b3():
    q=F(1,811); q.raw(tl('#cfc09a')).grunt(OL3,186); chata(q,288,198,.98); gniazdo(q)
    tulip2(q,34,208,1.1,RE,-4); tulip2(q,72,209,1,MD,3); tulip2(q,170,209,1.05,RE,4); plot(q,204,11,212); q.at(0,0); return data(q,'12').o
def b4():
    q=F(1,823); q.raw(tl('#cfc09a')).grunt(OL3,186); q.slonce(14,14,22,MD,5,.1,1.5); gniazdo(q); bocianL(q,292,132,.52,-6)
    for x,k,a in ((34,RE,-4),(72,MD,3),(176,RE,4),(216,MA,-3),(256,RE,3),(298,MD,-4),(340,RE,4)): tulip2(q,x,210,1.0 if x<180 else .84,k,a)
    q.at(0,0); return data(q,'12').o
def palka(q,x,y,h,a): q.at(x,y,1,a).S(0,0,0,-h,3.6,OL2); D(q,[(-4,-h+6),(-4,-h-18),(4,-h-18),(4,-h+6)],BZ); q.S(0,-h-18,0,-h-26,2.4,OL2)
def bezk(q,L): # łata wody bez konturu
    d=q.o; q.o=''; je=q.jed; q.jed=8; q.P(L,'#a3967c',j=1); q.jed=je; n=q.o; i=n.index('<g '); j=n.index('</g>'); q.o=d+n[i:j+4]
def b5(): # jeziorko: woda ciepłoszara, bez niebieskiego
    q=F(1,846); q.raw(tl('#dccfab')).grunt(OL3,150); R=q.R
    q.jed=28
    def paski(y0,y1): # woda: długie falujące paski dartego papieru, przez całą szerokość
        y=y0;n=int(y0)
        while y<y1:
            T=[(x,y+math.sin(x/12.5+n*1.9)*3.6+R.uniform(-.5,.5)) for x in range(-14,390,7)]
            D(q,T+[(390,y+17),(-14,y+17)],('#a99c81','#968a70','#b9ad91','#a0937a')[n%4]); y+=10.5; n+=1
    paski(167,184)
    fala=lambda x,y,w: D(q,[(x-w,y),(x-w*.4,y-3),(x+w*.4,y-2.500),(x+w,y),(x+w*.4,y+2.500),(x-w*.4,y+2)],'#ece4d0')
    for h,x,a in ((62,14,-5),(78,30,2),(56,46,7)): palka(q,x,182,h,a)
    for h,x,a in ((58,330,-6),(74,346,1),(52,361,6)): palka(q,x,186,h,a)
    q.at(0,0); bocian(q,262,204,1.02,1,'stoi'); bocian(q,142,200,1.0,1,'je')
    q.at(0,0) # nogi i dziób w wodzie
    paski(191,226)
    for x,y,w in ((272,193,20),(150,192,19),(78,194,13)): fala(x,y,w)
    for x,y,s in ((206,186,1.35),(40,214,.9)): q.at(x,y,s); D(q,elp(0,0,17,6),OL3)
    zaba(q,206,184,1); q.at(320,196,1); D(q,elp(0,2,18,6),OL2)
    for a in (-60,-30,0,30,60): u=math.radians(a); D(q,[(-3,-2),(math.sin(u)*13-3,-2-math.cos(u)*13),(math.sin(u)*17,-3-math.cos(u)*17),(math.sin(u)*13+3,-2-math.cos(u)*12),(3,-2)],'#f6f0e1')
    q.C(0,-5,4,MD); q.at(0,0); return data(q,'25',14,8,116,72).o
WB=[('B3','Gniazdo i chata','chałupa ze słomianym dachem i płotek',b3),('B4','Gniazdo, drugi wraca','bocian nadlatuje, na dole rząd tulipanów',b4),('B5','Bociany w jeziorku','brodzą w wodzie, pałki wodne i żabka na liściu',b5)]
if __name__=='__main__':
    b='<div class="ark2 uk" style="grid-template-columns:1fr"><div class="wwr">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="v">{scen(f,564)}<u class="vst s"></u></div></div>' for k,n,o,f in WB)+'</div></div>'
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{CX}.vst.s{{background:linear-gradient(90deg,rgba(140,95,45,.3),transparent 6% 94%,rgba(140,95,45,.3)),url(papier.png) 0 0/300px,#fbf3e0}}.vst.s:before{{display:none}}</style>{DEF}{b}')
