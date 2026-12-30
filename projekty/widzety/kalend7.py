# Kalendarz 20F: wiosna z bocianami (B1 gniazdo, B2 łąka), lato L2 bez buzi w słonecznikach
import kalend6 as K6
from kalend6 import *
BI,CZE='#f6f0e1','#a8402a'
def elp(cx,cy,rx,ry,a=0,n=14): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return [(cx+math.cos(i*6.283/n)*rx*c-math.sin(i*6.283/n)*ry*s,cy+math.cos(i*6.283/n)*rx*s+math.sin(i*6.283/n)*ry*c) for i in range(n)]
D=lambda q,L,k: q.darty([q.p(*c) for c in L],k)
def bocian(q,x,y,s,m=1,poza='stoi'):
    q.at(x,y,s,0,m); j=q.jed
    if poza=='jedna': q.S(6,-46,6,0,4.4,CZE).S(6,0,-6,1,3.6,CZE).S(14,-46,24,-26,4.4,CZE).S(24,-26,8,-22,4,CZE)
    elif poza!='leci': q.S(3,-46,1,0,4.4,CZE).S(1,0,-10,1,3.6,CZE).S(16,-46,19,0,4.4,CZE).S(19,0,8,1,3.6,CZE)
    if poza=='je':
        D(q,[(-16,-70),(-6,-54),(-36,-30),(-46,-36)],BI); D(q,elp(-44,-30,10,8,-40),BI); D(q,[(-51,-29),(-44,-22),(-66,4)],CZE); e=(-45,-32)
    elif poza=='klek': # klekocze, dziób do góry
        D(q,[(-17,-58),(2,-72),(-9,-104),(-21,-100)],BI); D(q,elp(-14,-107,10,8.5),BI); D(q,[(-20,-109),(-11,-115),(-26,-150)],CZE); D(q,[(-25,-109),(-20,-100),(-58,-130)],CZE); e=(-14,-107)
    else:
        D(q,[(-17,-58),(2,-72),(-13,-104),(-25,-100)],BI); D(q,elp(-20,-107,10,8.5),BI); D(q,[(-26,-112),(-26,-102),(-66,-97)],CZE); e=(-21,-109)
    D(q,elp(10,-60,32,18,14),BI)
    for a,b in ((-10,-66),(4,-72),(-4,-54),(10,-50),(22,-66),(34,-54)): D(q,[(a+q.R.uniform(-9,-6),b-5),(a+7,b-7),(a+9,b+4),(a-4,b+7)],kol(BI,q.R.choice((-4,-10,4))))
    D(q,[(2,-66),(26,-64),(54,-46),(50,-38),(32,-42),(12,-48)],CK2); D(q,[(0,-68),(22,-68),(30,-56),(10,-52)],BI)
    c=q.p(*e); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{2.3*s:.1f}" fill="#2b2622"/>'
def bocianL(q,x,y,s,a=0): # w locie
    q.at(x,y,s,a); q.S(30,2,66,8,4,CZE).S(28,6,62,14,4,CZE)
    D(q,[(4,-4),(-10,-26),(8,-54),(36,-60),(26,-30),(24,-4)],BI); D(q,[(-2,-40),(8,-54),(24,-74),(30,-62),(46,-70),(40,-56),(52,-54),(34,-42),(26,-30),(8,-34)],CK2)
    D(q,elp(8,0,30,11,4),BI); D(q,[(-18,-7),(-18,4),(-50,0),(-50,-7)],BI); D(q,elp(-52,-4,9,7),BI); D(q,[(-58,-8),(-58,0),(-88,-1)],CZE)
    D(q,[(-2,2),(20,2),(30,30),(8,40)],BI); D(q,[(7,24),(28,20),(36,46),(24,44),(18,54),(8,44)],CK2)
    c=q.p(-54,-5); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{2.2*s:.1f}" fill="#2b2622"/>'
def drzewko(q,x,y,s):
    q.at(x,y,s).S(-6,-52,-36,-84,9,BZ).S(6,-56,34,-88,9,BZ).P([(-14,2),(-9,-72),(10,-73),(16,2)],BZ)
    for a,b,r,k in ((-32,-98,26,OL3),(32,-102,27,OL2),(0,-124,28,OL3),(0,-94,23,OL2)): q.C(a,b,r,k)
    kwiecie(q,((-42,-102),(-20,-84),(-6,-134),(18,-114),(40,-108),(24,-86),(-18,-112)))
def b1(): # gniazdo na słupie
    q=F(1,711); q.raw(tl('#cfc09a')).grunt(OL3,186); drzewko(q,304,208,.76)
    q.at(0,0); D(q,[(112,206),(115,140),(131,140),(134,206)],BZ)
    bocian(q,136,134,.86,1,'klek'); bocian(q,92,134,.8,-1,'stoi') if 0 else None
    for x,m in ((82,1),(172,-1)): # bocianiątka
        q.at(x,128,.62,0,m); D(q,[(-8,4),(-10,-22),(6,-24),(12,4)],BI); D(q,elp(-3,-28,12,10.5),BI); D(q,[(-11,-34),(-12,-24),(-36,-36)],CK2); c=q.p(-5,-30); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2" fill="#2b2622"/>'
    q.at(0,0); R=random.Random(8)
    for i in range(34):
        t=R.uniform(-1,1); yy=R.uniform(122,146); w=56-(yy-122)*.75; cx=123+t*w*.62; l=R.uniform(16,30); a=R.uniform(-.38,.38); q.S(cx-math.cos(a)*l,yy-math.sin(a)*l,cx+math.cos(a)*l,yy+math.sin(a)*l,R.uniform(4,6),R.choice((BZ,'#8a5a34','#a9742a','#57402a')))
    tulip2(q,34,208,1.1,RE,-4); tulip2(q,72,209,1,MD,3); tulip2(q,186,209,1.05,RE,4); tulip2(q,226,208,1.1,MA,-3)
    q.at(0,0); return data(q,'12').o
def b2(): # bociany na łące
    q=F(1,733); q.raw(tl('#d3c49e')).grunt(OL2,182); q.slonce(356,14,24,MD,5,1.7,3.1)
    bocianL(q,214,44,.56,-8); bocian(q,296,204,1.06,1,'jedna'); bocian(q,136,204,1.08,1,'je')
    kwiatd(q,34,208,1.15,RE,-5); kwiatd(q,342,209,1.05,RE,3)
    q.at(212,208,1.15); D(q,elp(0,-7,13,8.5),'#6a6a38'); D(q,elp(-6,-16,5,5),'#6a6a38'); D(q,elp(6,-16,5,5),'#6a6a38'); D(q,[(-13,-4),(-19,2),(-8,2)],'#6a6a38'); D(q,[(13,-4),(19,2),(8,2)],'#6a6a38')
    for a in (-6,6): c=q.p(a,-16.500); q.o+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.800" fill="#f6f0e1"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="1.400" fill="#2b2622"/>'
    q.at(0,0); return data(q,'25',14,10,116,76).o
def slonN(q,x,y,s,a=0,n=11): # słonecznik bez buzi, środek z pestek
    q.at(x,y,s,a).S(0,2,1,-80,7.5,OL2).P([(1,-20),(20,-44),(46,-40),(28,-16)],OL3).P([(0,-32),(-18,-54),(-44,-52),(-26,-28)],OL2)
    for i in range(n):
        t=i*6.283/n+q.R.uniform(-.08,.08); r=q.R.uniform(40,48); u=(math.cos(t),math.sin(t)); v=(-u[1],u[0]); q.darty([q.p(1+u[0]*g1+v[0]*b,-104+u[1]*g1+v[1]*b) for g1,b in ((15,8),(32,10),(r,1),(32,-10),(15,-8))],(MD,'#dcb158','#bd8a30')[i%3])
    je=q.jed; q.jed=28; q.C(1,-104,24,BZ); q.jed=je
def l2n():
    K6.slonD,st=slonN,K6.slonD
    try: return K6.l2()
    finally: K6.slonD=st
WB=[('B1','Wiosna','bocian klekocze w gnieździe, obok małe i kwitnące drzewo',b1),('B2','Wiosna','bociany na łące, żabka, jeden odlatuje',b2),('L2','Lato','bez buzi, sam środek z pestek',l2n)]
if __name__=='__main__':
    b='<div class="ark2 uk" style="grid-template-columns:1fr"><div class="wwr">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="v">{scen(f,564)}<u class="vst s"></u></div></div>' for k,n,o,f in WB)+'</div></div>'
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{CX}.vst.s{{background:linear-gradient(90deg,rgba(140,95,45,.3),transparent 6% 94%,rgba(140,95,45,.3)),url(papier.png) 0 0/300px,#fbf3e0}}.vst.s:before{{display:none}}</style>{DEF}{b}')
