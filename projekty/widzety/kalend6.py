# Kalendarz 20F: zima z bałwanem ZAAKCEPTOWANA; cyfry z dużych kawałków papieru, zwykła czcionka; po 2 warianty wiosny, lata, jesieni
from kalend5 import *
CD={'0':[(.5,.1),(.86,.32),(.92,.8),(.86,1.28),(.5,1.5),(.14,1.28),(.08,.8),(.14,.32),(.5,.1)],'1':[(.16,.46),(.6,.12),(.6,.8),(.6,1.5)],
'2':[(.1,.42),(.32,.13),(.72,.14),(.88,.48),(.55,.98),(.14,1.46),(.94,1.46)],'3':[(.1,.18),(.52,.1),(.86,.36),(.72,.68),(.4,.78),(.78,.92),(.9,1.24),(.52,1.5),(.08,1.38)],
'4':[(.62,.1),(.1,1.04),(.98,1.04),None,(.72,.62),(.72,1.52)],'5':[(.88,.12),(.2,.12),(.16,.7),(.6,.64),(.9,1),(.74,1.4),(.4,1.5),(.08,1.36)],
'6':[(.78,.12),(.36,.38),(.12,.92),(.24,1.38),(.58,1.5),(.88,1.22),(.7,.86),(.28,.94)],'7':[(.08,.12),(.92,.12),(.62,.8),(.38,1.52)],
'8':[(.5,.1),(.82,.28),(.76,.6),(.5,.76),(.18,1.02),(.14,1.32),(.5,1.5),(.86,1.32),(.82,1.02),(.5,.76),(.24,.6),(.18,.28),(.5,.1)],'9':[(.22,1.5),(.64,1.24),(.88,.7),(.76,.24),(.42,.1),(.12,.38),(.3,.76),(.72,.68)]}
class F(Q):
    jed=28
    def darty(s,W,k,e=1): # jeden kawałek dartego papieru
        s.o+=f'<g filter="url(#dci)"><path d="{pd(W)}" fill="{k}" stroke="#f4ead2" stroke-width="{1.5*e}" stroke-linejoin="round" filter="url(#vwz)"/></g>'; return s
    def moz(s,W,k,g=11.5):
        x=[a for a,_ in W];y=[b for _,b in W]; m=min(max(x)-min(x),max(y)-min(y))
        if m<s.jed: return s.darty(W,kol(k,s.R.choice((-6,0,6))))
        return super().moz(W,k,g if m>34 else 9.5)
def cyfry(q,t,x,y,h,kk=(RE,)): # x,y lewy górny róg; każdy odcinek to osobny duży papierek
    u=h/1.6; R=q.R; gr=u*.31
    for n,c in enumerate(t):
        X=x+n*u*1.22; L=CD[c]; o=[]
        for A,B in zip(L,L[1:]):
            if not A or not B: continue
            d=math.hypot(B[0]-A[0],B[1]-A[1]); m=max(1,round(d/.5))
            for i in range(m):
                a=[A[j]+(B[j]-A[j])*i/m for j in (0,1)]; b=[A[j]+(B[j]-A[j])*(i+1)/m for j in (0,1)]; o.append((a,b))
        for i,(a,b) in enumerate(o):
            ax,ay,bx,by=X+a[0]*u,y+a[1]*u,X+b[0]*u,y+b[1]*u; d=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/d,(by-ay)/d; e=gr*.34; z=lambda: R.uniform(-1.3,1.3); w=gr/2*R.uniform(.98,1.14)
            q.o+=f'<g filter="url(#dci)"><path d="{pd([(ax-ux*e-uy*w+z(),ay-uy*e+ux*w+z()),(bx+ux*e-uy*w+z(),by+uy*e+ux*w+z()),(bx+ux*e+uy*w+z(),by+uy*e-ux*w+z()),(ax-ux*e+uy*w+z(),ay-uy*e-ux*w+z())])}" fill="{kol(kk[n%len(kk)],(0,-16,10,-6,16)[i%5])}" stroke="#f4ead2" stroke-width=".9" stroke-linejoin="round"/></g>'
def data(q,t,x=232,y=10,w=122,h=80):
    F.darty(q,[(x,y+2),(x+w*.5,y-1),(x+w,y),(x+w+2,y+h*.5),(x+w-1,y+h),(x+w*.45,y+h+2),(x+2,y+h-1),(x-2,y+h*.4)],'#efe4c8',1.6)
    hh=h*.77; u=hh/1.6; sz=u*(len(t)*1.22-.22); cyfry(q,t,x+(w-sz)/2,y+(h-hh)/2-hh*.0,hh); return q
def zima(t='30'):
    q=Q(1,41+ord('Z')); q.raw(tl('#b3a994')).grunt(SN,180); q.snieg(24).at(92,194,1.13,-3).balwan().at(222,196,1.05,2).sanki(); q.at(0,0); return data(q,t).o
def kwiatd(q,x,y,s,k,a=0): # duży kwiatek z pięciu papierków
    q.at(x,y,s,a).S(0,0,1,-30,4.5,OL2); q.P([(1,-6),(16,-20),(19,-8)],OL3)
    for i in range(5): q.C(1+math.cos(i*1.257-1.57)*9.5,-36+math.sin(i*1.257-1.57)*9.5,7.4,k)
    q.C(1,-36,5.5,MD if k!=MD else BZ)
def tulip2(q,x,y,s,k,a=0): q.at(x,y,s,a).S(0,0,0,-30,4.5,OL2); q.P([(-1,-2),(-15,-22),(-6,-6)],OL3).P([(1,-2),(14,-24),(6,-5)],OL2).P([(-10,-48),(-4,-40),(0,-50),(5,-40),(11,-48),(9,-28),(-8,-28)],k)
def kwiecie(q,L,k=SN,r=6.4):
    for x,y in L:
        f=q.R.uniform(0,6); [q.C(x+math.cos(f+i*1.257)*r*.95,y+math.sin(f+i*1.257)*r*.95,r*.72,k) for i in range(5)]; q.C(x,y,r*.52,MD)
# wiosna 1: kwitnąca jabłoń, ptaszek i tulipany
def w1():
    q=F(1,301); q.raw(tl('#eadfc2')).grunt(OL3,182); q.slonce(14,16,24,MD,5,.1,1.5)
    q.at(112,200,1.1).S(-6,-52,-38,-86,9,BZ).S(6,-56,36,-90,9,BZ).P([(-16,2),(-11,-72),(12,-73),(18,2)],BZ)
    for x,y,r,k in ((-34,-100,27,OL3),(34,-104,28,OL2),(0,-128,29,OL3),(0,-96,24,OL2)): q.C(x,y,r,k)
    kwiecie(q,((-44,-106),(-24,-86),(-6,-138),(18,-118),(42,-112),(26,-88),(-18,-116),(2,-98)))
    q.at(212,128,1.45).ptak(); tulip2(q,212,206,1.15,RE,-4); tulip2(q,252,208,1.25,MD,3); tulip2(q,296,206,1.1,RE,5); tulip2(q,336,208,1.2,MA,-3)
    q.at(0,0); return data(q,'12').o
# wiosna 2: drzewo z listków, z domkiem dla ptaków
def w2():
    q=F(1,322); q.raw(tl('#d9ceb0')).grunt(OL2,184)
    q.at(258,202,1.08).P([(-15,2),(-9,-60),(-4,-88),(6,-88),(11,-60),(17,2)],BZ).S(-4,-66,-48,-100,9,BZ).S(6,-70,50,-96,9,BZ).S(0,-84,-12,-130,8,BZ).S(3,-84,28,-124,7,BZ)
    for i,(x,y) in enumerate(((-58,-104),(-48,-116),(-36,-108),(-40,-90),(-22,-134),(-10,-144),(-2,-128),(-22,-112),(20,-138),(34,-134),(40,-118),(20,-114),(54,-108),(62,-94),(46,-84),(4,-108),(-62,-88),(30,-98))): q.C(x,y,10.5,(OL2,OL3)[i%2],1.25)
    kwiecie(q,((-52,-98),(-14,-120),(12,-128),(48,-104),(30,-116),(-30,-122)),SN,6)
    q.at(258,152,1.15); q.darty([q.p(*c) for c in ((-15,24),(-15,-5),(15,-5),(15,24))],MD).darty([q.p(*c) for c in ((-22,-2),(0,-22),(22,-3))],RE).C(0,8,6,CK2)
    q.at(176,66,1.35,0,1).ptak(MA); kwiatd(q,36,208,1.2,RE,-5); kwiatd(q,86,206,1.3,KE,4); kwiatd(q,138,208,1.15,RE,-3); kwiatd(q,186,206,1.05,MD,4)
    q.at(0,0); return data(q,'25',14,10).o
def slonD(q,x,y,s,a=0,n=11): # słonecznik, płatki z całych papierków
    q.at(x,y,s,a).S(0,2,1,-80,7.5,OL2).P([(1,-20),(20,-44),(46,-40),(28,-16)],OL3).P([(0,-32),(-18,-54),(-44,-52),(-26,-28)],OL2)
    for i in range(n):
        t=i*6.283/n+q.R.uniform(-.08,.08); r=q.R.uniform(40,48); u=(math.cos(t),math.sin(t)); v=(-u[1],u[0]); q.darty([q.p(1+u[0]*g1+v[0]*b,-104+u[1]*g1+v[1]*b) for g1,b in ((15,8),(32,10),(r,1),(32,-10),(15,-8))],(MD,'#dcb158','#bd8a30')[i%3])
    q.jed,je=28,q.jed; q.C(1,-104,24,BZ); q.jed=je; X=[q.p(-8,-109),q.p(9,-110)]
    q.o+=''.join(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{4*s:.1f}" fill="#f6f0e1"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{2.1*s:.1f}" fill="#2b2622"/>' for c in X); q.K([(-9,-98),(-3,-92),(5,-92),(11,-99)],'#f1dca6',3.2)
class U(F): # pranie: ubrania z większych kawałków
    jed=48
    def grunt(s,*a): s.jed=20; super().grunt(*a); s.jed=48; return s
    def koszulka(s,k,m=1): s.P([(-9,0),(-24,10),(-19,24),(-10,18)],kol(k,-10)).P([(9,0),(24,10),(19,24),(10,18)],kol(k,-10)); return s.P([(-11,0),(11,0),(13,44),(-13,45)],k)
    def spodnie(s,k,m=1): s.P([(-14,12),(-1,12),(-5,48),(-18,46)],k).P([(1,12),(14,12),(18,46),(6,48)],kol(k,10)); return s.P([(-14,0),(14,0),(15,17),(-15,17)],kol(k,-8))
    def sukienka(s,k,m=1): s.P([(-9,16),(9,16),(23,48),(-23,49)],k); return s.P([(-9,0),(9,0),(10,20),(-10,20)],kol(k,-14))
    def skarpeta(s,k,m=1): s.P([(-7,0),(7,0),(7,24),(-7,24)],k); return s.P([(-7,18),(7,18),(19,27),(16,35),(-7,34)],kol(k,-12))
# lato 1: duży słonecznik i pranie na sznurku, słońce
def l1():
    q=U(1,511); q.raw(tl('#e6cf98')).grunt(OL2,186); q.slonce(150,36,20,RE,9)
    q.pranie(16,232,112,206,(('koszulka',RE),('spodnie',BZ),('sukienka',SN),('skarpeta',RE))); q.at(0,0); slonD(q,300,210,1.06,4); return data(q,'8',14,10,84,76).o
# lato 2: pranie rozwieszone między dwoma słonecznikami
def l2():
    q=U(1,537); q.raw(tl('#eadcb4')).grunt(OL3,186); slonD(q,52,210,1.18,-4); q.at(0,0).chm(150,40,SN)
    slonD(q,322,212,.86,5,10); q.pranie(78,302,124,204,(('sukienka',RE),('skarpeta',MA),('koszulka',SN),('spodnie',BZ)),0); return data(q,'16',236,8,120,76).o
def jezD(q,x,y,s,m=1,jab=1): # jeż: kolce z całych trójkątnych papierków, pyszczek gładki
    q.at(x,y,s,0,m)
    for r0,r1,n,kk in ((40,66,11,(CK2,BZ)),(26,51,9,('#8a5a34',BZ)),(10,37,7,(CK2,'#8a5a34'))):
        for i in range(n):
            t=math.pi*(1.0-(i+.35)/n*.97); u=(math.cos(t),-math.sin(t)); v=(-u[1],u[0]); q.darty([q.p(8+u[0]*r0+v[0]*8.500,-2+u[1]*r0*.9+v[1]*8.500),q.p(8+u[0]*(r1+q.R.uniform(-2,3)),-2+u[1]*r1*.9),q.p(8+u[0]*r0-v[0]*8.500,-2+u[1]*r0*.9-v[1]*8.500)],kol(kk[i%2],q.R.choice((-6,0,8))))
    q.P([(-28,3),(-26,-30),(-44,-27),(-66,-11),(-69,-2),(-58,4)],KE,j=.8) if 0 else q.darty([q.p(*c) for c in ((-26,3),(-24,-32),(-44,-28),(-67,-11),(-70,-2),(-58,4))],'#e8d6ae')
    q.darty([q.p(*c) for c in ((-12,4),(-12,-14),(14,-20),(44,-14),(56,4))],BZ)
    q.C(-70,-6,6.5,CK2); c=q.p(-43,-15); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{4.4*s:.1f}" fill="#f6f0e1"/><circle cx="{c[0]-m*.8:.1f}" cy="{c[1]:.1f}" r="{2.5*s:.1f}" fill="#2b2622"/>'; q.K([(-62,-1),(-54,2),(-46,-2)],RE,2.6)
    q.S(-10,3,-11,11,8,'#e8d6ae').S(36,3,37,11,8,'#e8d6ae')
    if jab: q.darty([q.p(24+math.cos(i*.7)*14,-62+math.sin(i*.7)*13) for i in range(9)],RE).S(24,-73,27,-82,3.4,BZ).P([(26,-78),(38,-87),(41,-76)],OL2)
def grzD(q,x,y,s,k,a=0): q.at(x,y,s,a).P([(-7,0),(-6,-22),(7,-22),(9,0)],KE).darty([q.p(math.cos(i*math.pi/7)*22,-18-math.sin(i*math.pi/7)*20) for i in range(8)],k); [q.C(a1,b,3.6,SN) for a1,b in ((-10,-24),(3,-31),(12,-23))]
def lisD(q,x,y,s,k,a): q.at(x,y,s,a).S(9,0,19,3,2.4,BZ); q.darty([q.p(*c) for c in ((-13,1),(-7,-9),(3,-10),(12,0),(4,9),(-7,8))],k)
# jesień 1: jeżyk z jabłkiem, muchomory, lecą liście
def j1():
    q=F(1,613); q.raw(tl('#e2d2ae')).grunt('#8d5c32',184); jezD(q,118,198,1.3); grzD(q,246,204,1.5,RE,-4); grzD(q,296,206,1.05,MA,5); grzD(q,340,204,1.3,RE,3)
    for x,y,k,a in ((36,38,RE,20),(84,70,MD,-40),(150,28,MA,60),(196,74,RE,190),(212,128,MD,30),(40,112,MA,80)): lisD(q,x,y,1.25,k,a)
    q.at(0,0); return data(q,'4',262,10,88,80).o
# jesień 2: mama jeż z małym pod jesiennym drzewem
def j2():
    q=F(1,644); q.raw(tl('#d8c199')).grunt('#a06a38',184)
    q.at(302,204,1.08).S(-4,-62,-40,-92,9,BZ).S(5,-64,34,-94,9,BZ).P([(-15,2),(-9,-84),(9,-85),(16,2)],BZ); 
    for i,(x,y) in enumerate(((-46,-96),(-30,-110),(-52,-114),(-14,-122),(4,-134),(-32,-130),(20,-120),(36,-106),(38,-128),(0,-106),(-14,-142),(20,-142),(-40,-80),(40,-86),(14,-98),(-18,-98))): lisD(q,*[round(c,1) for c in F.p(q.at(302,204,1.08),x,y)],1.15,(RE,MD,MA,'#8a5a34')[i%4],i*47)
    jezD(q,96,200,1.1); jezD(q,212,205,.72,1,0)
    for x,y,k,a in ((178,40,RE,20),(214,120,MD,-40),(262,212,RE,190),(176,212,MD,10),(172,110,MA,70)): lisD(q,x,y,1.1,k,a)
    q.at(0,0); return data(q,'27',14,10).o
WAR=[('W1','Wiosna','jabłoń, ptaszek i tulipany',w1),('L1','Lato','słonecznik i pranie na sznurku',l1),('J1','Jesień','jeżyk z jabłkiem i muchomory',j1),('W2','Wiosna','drzewo z listków i budka dla ptaków',w2),('L2','Lato','pranie między słonecznikami',l2),('J2','Jesień','mama jeż z małym pod drzewem',j2)]
CX='''.vP .qms{background:#9a3f2b;margin:0}.vP .qms b{font:700 19px/36px Oswald!important;letter-spacing:1px;text-transform:uppercase}.vP .qgr>b{font:600 13px/26px Oswald!important;text-transform:uppercase}.vP .qd em{font:500 15.500px/18px Oswald!important}.vP .vd{font:600 19px/33px Oswald;gap:8px;padding:0}.wwr .v>svg{width:100%;height:auto}
.uk{display:grid;grid-template-columns:420px 1fr;gap:18px;padding:18px;width:1800px;box-sizing:border-box;background:#8a857c;align-items:start}.uk .fon{width:420px;box-sizing:border-box;padding:14px 12px 16px}.wwr{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.wwr .fon{width:auto;padding:12px}.wwr .op{min-height:18px;margin-bottom:9px}.wwr .v{box-shadow:0 2px 5px rgba(0,0,0,.5)}'''
def scen(f,w): return f'<svg viewBox="0 0 370 {H5}" width="{w}" height="{w*H5/370:.0f}" style="display:block">{f()}</svg>'
if __name__=='__main__':
    d=inf('zd').replace('</div>','<p class="zr">364. dzień roku</p></div>')
    kal=f'<div class="v vP">{tas(-20,-4,-38)}{tas(328,-4,38)}{scen(zima,370)}<div class="vd"><b>środa</b>30 grudnia</div>{strz(G)}{siatka()}{d}<u class="vst"></u></div>'
    b=f'<div class="ark2 uk"><div class="fon sme m5x"><div class="nag"><i>20F</i>Zima, wybrana</div><div class="op">nowa data i zwykła czcionka</div><div class="kar">{kal}</div></div><div class="wwr">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="v">{scen(f,408)}<u class="vst s"></u></div></div>' for k,n,o,f in WAR)+'</div></div>'
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{CX}.vst.s{{background:linear-gradient(90deg,rgba(140,95,45,.3),transparent 6% 94%,rgba(140,95,45,.3)),url(papier.png) 0 0/300px,#fbf3e0}}.vst.s:before{{display:none}}</style>{DEF}{b}')
