# Kalendarz 20F–20J: prace pięciolatków. Zima: bałwanek i sanki, wiosna: drzewo, lato: słonecznik i pranie, jesień: jeżyk
import math,random,sys
from kalend4 import *
FM=''.join(f"@font-face{{font-family:Mali;font-weight:700;src:url(node_modules/@fontsource/mali/files/mali-{x}-700-normal.woff2);unicode-range:{r}}}" for x,r in (('latin','U+0000-00FF,U+2000-206F'),('latin-ext','U+0100-02FF')))
MA='#c26a2a'
def kol(k,d):
    c=[int(k[i:i+2],16) for i in (1,3,5)]; return '#'+''.join(f'{max(0,min(255,int(v+d))):02x}' for v in c)
def wew(x,y,P):
    r=False;j=len(P)-1
    for i in range(len(P)):
        a,b=P[i],P[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: r=not r
        j=i
    return r
pd=lambda P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
class Q: # jedna praca: st 1 wydzieranka, 2 nożyczki, 3 kółka i trójkąty, 4 papier i kredki, 5 wata, guziki, włóczka
    def __init__(s,st,seed): s.st=st; s.R=random.Random(seed); s.at(0,0); s.o=''
    def at(s,x,y,sk=1,a=0,m=1): s.t=(x,y,sk,math.radians(a),m); return s
    def p(s,x,y):
        X,Y,k,a,m=s.t; x*=m; return (X+k*(x*math.cos(a)-y*math.sin(a)),Y+k*(x*math.sin(a)+y*math.cos(a)))
    def raw(s,x): s.o+=x; return s
    def P(s,L,k,mat=0,j=None): # wycięty kształt
        st,R=s.st,s.R; W=[s.p(*q) for q in L]
        jj={1:1.2,2:2.1,3:0,4:1.7,5:1.2}[st] if j is None else j
        W=[(x+R.uniform(-jj,jj),y+R.uniform(-jj,jj)) for x,y in W]
        if st==1: return s.moz(W,k)
        if st==5 and mat:
            i=f'm{R.randint(0,10**9)}'; x0=min(x for x,_ in W);y0=min(y for _,y in W)
            wz={1:''.join(f'<path d="M{x0-5+i2*7:.0f} {y0-9:.0f}v90M{x0-9:.0f} {y0-5+i2*7:.0f}h90" stroke="#f3e6c4" stroke-width="2.200" opacity=".7"/>' for i2 in range(13)),2:''.join(f'<path d="M{x0-9:.0f} {y0+i2*7:.0f}h90" stroke="#2b2622" stroke-width="2.400" opacity=".6"/>' for i2 in range(13)),3:''.join(f'<circle cx="{x0+4+(i2%8)*8+(i2//8%2)*4:.0f}" cy="{y0+4+i2//8*7:.0f}" r="1.800" fill="{RE}"/>' for i2 in range(80))}[mat]
            s.o+=f'<g filter="url(#dci)"><path d="{pd(W)}" fill="{k}"/><clipPath id="{i}"><path d="{pd(W)}"/></clipPath><g clip-path="url(#{i})">{wz}</g><path d="{pd(W)}" fill="none" stroke="{kol(k,-45)}" stroke-width=".9" stroke-dasharray="1.500 1.200"/></g>'; return s
        s.o+=f'<g filter="url(#dci)"><path d="{pd(W)}" fill="{k}" stroke-linejoin="round"/><path d="{pd(W)}" fill="none" stroke="{kol(k,22)}" stroke-width=".8" opacity=".7"/></g>'; return s
    def moz(s,W,k,g=8.5):
        R=s.R; x0,x1=min(x for x,_ in W),max(x for x,_ in W); y0,y1=min(y for _,y in W),max(y for _,y in W); o=''; L=[]
        if min(x1-x0,y1-y0)<13: g=5.5
        y=y0
        while y<=y1+g*.4:
            x=x0
            while x<=x1+g*.4:
                a,b=x+R.uniform(-.3,.3)*g,y+R.uniform(-.3,.3)*g
                if wew(a,b,W): L.append((a,b))
                x+=g*.86
            y+=g*.82
        if not L: L=[(sum(x for x,_ in W)/len(W),sum(y for _,y in W)/len(W))]
        R.shuffle(L)
        for a,b in L:
            n=R.randint(4,6); q=R.uniform(0,6.28); T=[(a+math.cos(q+i*6.283/n)*g*R.uniform(.55,.88),b+math.sin(q+i*6.283/n)*g*R.uniform(.5,.82)) for i in range(n)]
            o+=f'<path d="{pd(T)}" fill="{kol(k,R.choice((-20,-10,0,6,14)))}"/>'
        s.o+=f'<path d="{pd(W)}" fill="{kol(k,-14)}" opacity=".55"/><g stroke="#f4ead2" stroke-width=".85" stroke-linejoin="round" filter="url(#dci)">{o}</g><path d="{pd([(x+1.500,y-1) for x,y in W])}" fill="none" stroke="#4a4238" stroke-width=".8" opacity=".55"/>'; return s
    def C(s,x,y,r,k,rx=1,mat=0): # kółko, u dziecka nigdy równe
        st,R=s.st,s.R; n={1:22,2:R.randint(9,11),3:48,4:12,5:18}[st]
        if r<7: n=min(n,9)
        X=s.p(x,y); rr=r*s.t[2]
        if st==5 and k==SN and r>9: # wata
            b=''.join(f'<circle cx="{X[0]+math.cos(i*.7)*rr*.72*R.uniform(.8,1.1):.1f}" cy="{X[1]+math.sin(i*.7)*rr*.72*R.uniform(.8,1.1):.1f}" r="{rr*R.uniform(.3,.42):.1f}"/>' for i in range(9)); s.o+=f'<g filter="url(#dwa)" fill="#f8f3e6">{b}<circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="{rr*.8:.1f}"/></g>'; return s
        e={1:.05,2:.075,3:0,4:.07,5:.05}[st]; f=R.uniform(0,6)
        L=[(x+math.cos(f+i*6.2832/n)*r*rx*(1+R.uniform(-e,e)),y+math.sin(f+i*6.2832/n)*r*(1+R.uniform(-e,e))) for i in range(n)]
        s.P(L,k,mat,j=0 if st==3 else .6)
        if st==3 and r>11: a,b=s.p(x-r*.96,y+r*.12),s.p(x+r*.96,y-r*.12); s.o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="#3a2413" stroke-width=".9" opacity=".28"/><path d="M{a[0]:.1f} {a[1]+1:.1f}L{b[0]:.1f} {b[1]+1:.1f}" stroke="#fff" stroke-width=".8" opacity=".3"/>'
        return s
    def S(s,x1,y1,x2,y2,w,k): # pasek papieru, patyk albo kredka
        if s.st==4: return s.K([(x1,y1),((x1+x2)/2+s.R.uniform(-2,2),(y1+y2)/2+s.R.uniform(-2,2)),(x2,y2)],k,w*.9)
        d=math.hypot(x2-x1,y2-y1) or 1; a,b=-(y2-y1)/d*w/2,(x2-x1)/d*w/2
        if s.st==5:
            A,B=s.p(x1,y1),s.p(x2,y2); ww=w*s.t[2]; s.o+=f'<g filter="url(#dcu)" stroke-linecap="round"><path d="M{A[0]:.1f} {A[1]:.1f}L{B[0]:.1f} {B[1]:.1f}" stroke="{kol(k,-28)}" stroke-width="{ww:.1f}"/><path d="M{A[0]-.8:.1f} {A[1]-.8:.1f}L{B[0]-.8:.1f} {B[1]-.8:.1f}" stroke="{kol(k,28)}" stroke-width="{ww*.42:.1f}"/></g>'; return s
        L=[(x1+a,y1+b),(x2+a,y2+b),(x2-a,y2-b),(x1-a,y1-b)]
        if s.st==1 and w*s.t[2]<11:
            W=[s.p(*q) for q in L]; W=[(x+s.R.uniform(-1,1),y+s.R.uniform(-1,1)) for x,y in W]; s.o+=f'<g filter="url(#dci)"><path d="{pd(W)}" fill="{k}" stroke="#f4ead2" stroke-width="1.100" filter="url(#vwz)"/></g>'; return s
        return s.P(L,k)
    def K(s,L,k,w=3,pl=0): # kredka (w 5 włóczka)
        W=[s.p(*q) for q in L]; d=f'M{W[0][0]:.1f} {W[0][1]:.1f}'+''.join(f'Q{W[i][0]:.1f} {W[i][1]:.1f} {(W[i][0]+W[i+1][0])/2 if i<len(W)-2 else W[i+1][0]:.1f} {(W[i][1]+W[i+1][1])/2 if i<len(W)-2 else W[i+1][1]:.1f}' for i in range(1,len(W)-1))+(f'L{W[-1][0]:.1f} {W[-1][1]:.1f}' if len(W)==2 else ''); w*=s.t[2]
        if s.st==5: s.o+=f'<g filter="url(#dcu)" fill="none"><path d="{d}" stroke="{k}" stroke-width="{max(w,2.600):.1f}" stroke-linecap="round"/><path d="{d}" stroke="{kol(k,50)}" stroke-width="{max(w,2.600)*.6:.1f}" stroke-dasharray="1.400 2.200"/></g>'
        else: s.o+=f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" filter="url(#dkr)"/>'
        return s
    def baz(s,x0,x1,y0,y1,k,w=3,g=5,op=.8): # bazgranie kredką tam i z powrotem
        R=s.R; x=x0; L=[]; i=0
        while x<x1: L.append((x+R.uniform(-3,3),(y0 if i%2 else y1)+R.uniform(-5,5))); x+=g*R.uniform(.6,1.3); i+=1
        s.o+=f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a,b in L)}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" opacity="{op}" filter="url(#dkr)"/>'; return s
    def oko(s,x,y,r=3):
        X=s.p(x,y); r*=s.t[2]
        if s.st==5: s.o+=f'<g filter="url(#dci)"><circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="{r*1.5:.1f}" fill="#2b2622"/><circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="{r*1.05:.1f}" fill="none" stroke="#6d6254" stroke-width=".7"/>'+''.join(f'<circle cx="{X[0]+a*r*.42:.1f}" cy="{X[1]+b*r*.42:.1f}" r="{r*.2:.1f}" fill="#d9ccb0"/>' for a in (-1,1) for b in (-1,1))+'</g>'
        elif s.st==3: s.o+=f'<circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="{r*1.5:.1f}" fill="#f6f0e1"/><circle cx="{X[0]+.6:.1f}" cy="{X[1]:.1f}" r="{r*.8:.1f}" fill="#2b2622"/>'
        else: s.o+=f'<circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="{r:.1f}" fill="#2b2622" filter="url(#dkr)"/>'
        return s
    def usm(s,x,y,w,k=RE,h=6): return s.K([(x-w,y),(x-w*.4,y+h),(x+w*.4,y+h),(x+w,y-1)],k,2.600)
    # --- postacie
    def balwan(s,trzy=0,kap=0):
        s.S(-28,-44,-62,-66,5.5,BZ).S(-52,-60,-56,-78,4,BZ).S(-54,-61,-70,-60,4,BZ).S(30,-44,62,-70,5.5,BZ).S(53,-62,58,-80,4,BZ).S(54,-63,72,-64,4,BZ)
        s.C(0,-32,36,SN,1.06); d=0
        if trzy: s.C(4,-78,25,SN); d=36
        s.at(*((s.p(0,-d)+(s.t[2],math.degrees(s.t[3]),s.t[4])))) if d else 0
        s.C(5,-84,24,SN)
        if kap==1: s.P([(-20,-100),(-8,-108),(10,-111),(28,-102),(20,-128),(-10,-126)],RE).C(6,-128,7,MD) # garnek z pomponem
        elif kap==2: s.P([(-18,-99),(30,-104),(12,-144)],MD).C(12,-144,6,RE)
        else: s.P([(-14,-100),(24,-104),(22,-132),(-10,-129)],CK2).P([(-26,-98),(35,-104),(35,-110),(-27,-105)],CK2).P([(-13,-106),(23,-110),(23,-115),(-12,-111)],RE)
        s.P([(-19,-68),(27,-70),(28,-60),(-18,-57)],RE,1).P([(14,-64),(27,-64),(31,-36),(17,-34)],RE,1)
        s.P([(5,-87),(34,-78),(5,-77)],MA).oko(-5,-91,2.8).oko(15,-93,3.4).usm(5,-73,9,CK2,5)
        if d: s.at(*((s.p(0,d)+(s.t[2],math.degrees(s.t[3]),s.t[4]))))
        for b in (-42,-29,-16): s.oko(s.R.uniform(-3,3),b,2.8)
        return s
    def sanki(s,sz=1):
        s.S(-38,-27,-40,-5,6,BZ).S(2,-27,0,-5,6,BZ).S(38,-28,36,-5,6,BZ).S(-60,-3,50,-3,7.5,RE).S(48,-4,68,-20,7.5,RE).S(68,-18,62,-36,7,RE)
        s.S(-56,-31,52,-33,10,MD); s.S(-54,-40,50,-42,7,'#b5803a')
        if sz: s.K([(63,-34),(84,-10),(104,-20),(122,-8)],CK2,2.4)
        return s
    def kw(s,k,h=26): # kwiatek
        s.S(0,0,1,-h,3.5,OL2); s.P([(0,-6),(11,-15),(13,-6)],OL2)
        for i in range(5): s.C(1+math.cos(i*1.257)*7,-h-4+math.sin(i*1.257)*7,5.2,k)
        return s.C(1,-h-4,4.4,MD if k!=MD else BZ)
    def ptak(s,k=RE): s.P([(14,-10),(30,-18),(29,-4)],CK2).C(4,-10,13,k,1.15).C(-9,-20,8,k).P([(-15,-23),(-27,-18),(-15,-16)],MD).P([(0,-14),(15,-12),(6,-3)],MD).oko(-10,-22,1.8); return s
    def drzewo(s,g=0):
        s.S(-4,-52,-36,-86,8,BZ).S(5,-56,34,-90,8,BZ).P([(-15,2),(-10,-72),(11,-73),(17,2)],BZ)
        if g==0: # chmury liści
            for x,y,r,k in ((-32,-104,27,OL2),(32,-108,28,OL3),(0,-134,28,OL2),(0,-100,24,OL3)): s.C(x,y,r,k)
            K0=((-40,-110),(-22,-92),(-4,-140),(14,-124),(38,-116),(26,-94),(-14,-114),(4,-98),(-34,-90),(46,-100))
        elif g==1: s.C(2,-112,52,OL2,1.12); K0=((-36,-120),(-18,-92),(-8,-142),(20,-134),(42,-116),(26,-90),(-2,-112),(-44,-98),(12,-104))
        else: # pojedyncze listki
            K0=[]; 
            for i in range(26): a=i*2.4; r=8+i*1.75; x,y=math.cos(a)*r*1.15,-110+math.sin(a)*r*.82; (s.C(x,y,8,(OL2,OL3)[i%2],1.3) if i%3 else K0.append((x,y)))
        for x,y in K0:
            f=s.R.uniform(0,6); [s.C(x+math.cos(f+i*1.257)*4.6,y+math.sin(f+i*1.257)*4.6,3.7,SN) for i in range(5)]; s.C(x,y,2.6,MD)
        return s
    def slon(s,tw=1,n=12):
        s.S(0,2,1,-80,6.5,OL2).P([(1,-22),(18,-42),(42,-38),(26,-18)],OL3).P([(0,-34),(-16,-54),(-40,-52),(-24,-32)],OL2)
        for i in range(n):
            a=i*6.283/n+s.R.uniform(-.1,.1); r=s.R.uniform(37,45); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0])
            if s.st==3: s.C(1+u[0]*29,-104+u[1]*29,11,(MD,'#d9ae55')[i%2])
            else: s.P([(1+u[0]*17+v[0]*8,-104+u[1]*17+v[1]*8),(1+u[0]*32+v[0]*8,-104+u[1]*32+v[1]*8),(1+u[0]*r,-104+u[1]*r),(1+u[0]*32-v[0]*8,-104+u[1]*32-v[1]*8),(1+u[0]*17-v[0]*8,-104+u[1]*17-v[1]*8)],(MD,'#d9ae55')[i%2])
        s.C(1,-104,22,BZ)
        if s.st==5:
            X=s.p(1,-104); s.o+='<g filter="url(#dci)">'+''.join(f'<ellipse cx="{X[0]+math.cos(i*2.4)*3.1*math.sqrt(i)*s.t[2]:.1f}" cy="{X[1]+math.sin(i*2.4)*3.1*math.sqrt(i)*s.t[2]:.1f}" rx="2.600" ry="1.500" transform="rotate({i*137} {X[0]+math.cos(i*2.4)*3.1*math.sqrt(i)*s.t[2]:.1f} {X[1]+math.sin(i*2.4)*3.1*math.sqrt(i)*s.t[2]:.1f})" fill="{("#2b2622","#4a3526","#8a7a62")[i%3]}"/>' for i in range(46))+'</g>'
        elif tw: s.oko(-7,-109,2.6).oko(9,-110,2.6).usm(1,-98,9,'#e9c98a',7)
        return s
    def koszulka(s,k,m=1): return s.P([(-10,0),(10,0),(24,10),(18,22),(11,17),(12,42),(-12,43),(-11,17),(-18,22),(-24,11)],k,m)
    def spodnie(s,k,m=2): return s.P([(-13,0),(13,0),(17,44),(5,45),(0,16),(-5,45),(-17,43)],k,m)
    def skarpeta(s,k,m=2): return s.P([(-6,0),(6,0),(6,20),(16,25),(14,33),(-6,32)],k,m)
    def sukienka(s,k,m=3): return s.P([(-8,0),(8,0),(9,14),(20,44),(-20,45),(-9,14)],k,m)
    def pranie(s,x1,x2,y,h,rz,sl=1): # sznur ze zwisem, ubrania, klamerki
        if sl: s.at(0,0).S(x1,h,x1+2,y-8,7,BZ).S(x2,h,x2-2,y-8,7,BZ)
        n=len(rz); f=lambda t:(x1+(x2-x1)*t,y+math.sin(t*3.1416)*11); s.at(0,0).K([f(i/8) for i in range(9)],CK2,2.6)
        for i,(co,k) in enumerate(rz):
            x,yy=f((i+.75)/(n+.5)); s.at(x,yy,.98,s.R.uniform(-7,7)); getattr(s,co)(k)
            for d in ((-7,7) if co!='skarpeta' else (0,)): s.S(d,-6,d,6,3.6,MD if k!=MD else BZ)
        return s.at(0,0)
    def jez(s,rz=2,jab=1,buz=1):
        n=11 if s.st<4 else 15
        for q in range(rz):
            r=54-q*13
            for i in range(n-q*2):
                a=math.pi*(1.02-(i+.5)/(n-q*2)*.98); u=(math.cos(a),-math.sin(a)); v=(-u[1],u[0]); e=r+s.R.uniform(12,19)
                if s.st in (4,5): s.S(6+u[0]*(r-16),-4+u[1]*(r-16)*.92,6+u[0]*e,-4+u[1]*e*.92,4.6 if s.st==4 else 3.6,(CK2,BZ,'#8a5a34')[(i+q)%3])
                else: s.P([(6+u[0]*(r-9)+v[0]*8,-4+u[1]*(r-9)*.92+v[1]*8),(6+u[0]*e,-4+u[1]*e*.92),(6+u[0]*(r-9)-v[0]*8,-4+u[1]*(r-9)*.92-v[1]*8)],(CK2,BZ,'#8a5a34')[(i+q)%3])
        r=34 if rz==2 else 46
        s.P([(6+math.cos(i*math.pi/12)*(r+6),2-math.sin(i*math.pi/12)*r) for i in range(13)],BZ)
        s.P([(-26,2),(-24,-27),(-42,-24),(-64,-9),(-66,-2),(-58,3)],KE).C(-66,-6,5.5,CK2).oko(-41,-15,2.9).K([(-60,0),(-52,2),(-45,-2)],RE,2.2)
        s.S(-14,2,-15,10,7,KE).S(26,2,27,10,7,KE)
        if jab: s.C(18,-58,12,RE).S(18,-68,21,-76,2.6,BZ).P([(20,-72),(30,-80),(33,-71)],OL2)
        return s
    def grzyb(s,k=RE): s.P([(-6,0),(-5,-20),(6,-20),(8,0)],KE); s.P([(math.cos(i*math.pi/9)*19,-17-math.sin(i*math.pi/9)*18) for i in range(10)],k); [s.C(a,b,3,SN if s.st!=5 else '#f3ead4') for a,b in ((-8,-23),(3,-29),(10,-22))]; return s
    def lisc(s,k): return s.P([(-9,1),(-4,-7),(5,-7),(11,0),(4,6),(-4,6)],k).S(10,0,17,3,1.8,BZ)
    def slonce(s,x,y,r,k=MD,n=9,a0=0,a1=6.283):
        for i in range(n): a=a0+(a1-a0)*i/(n if a1-a0>6 else n-1); s.S(x+math.cos(a)*(r+5),y+math.sin(a)*(r+5),x+math.cos(a)*(r+s.R.uniform(15,23)),y+math.sin(a)*(r+18),4.500,k)
        return s.C(x,y,r,k)
    def chm(s,x,y,k=KE): return s.C(x,y,11,k,1.3).C(x+15,y-5,13,k).C(x+31,y+1,10,k,1.3)
    def snieg(s,n=26,h=165):
        X=''
        for i in range(n):
            x,y=s.R.uniform(6,364),s.R.uniform(6,h); r=s.R.uniform(2,3.6)
            if s.st==4: X+=f'<path d="M{x-4:.0f} {y:.0f}h8M{x:.0f} {y-4:.0f}v8" stroke="{SN}" stroke-width="2.200" stroke-linecap="round"/>'
            elif s.st==5: X+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*1.35:.1f}" fill="#f8f3e6" filter="url(#dwa)"/>'
            else:
                n2=9 if s.st==3 else 5; X+=f'<path d="{pd([(x+math.cos(j*6.283/n2)*r,y+math.sin(j*6.283/n2)*r*s.R.uniform(.7,1.2)) for j in range(n2)])}" fill="{SN}"/>'
        s.o+=f'<g filter="url(#{"dkr" if s.st==4 else "vcn"})">{X}</g>'; return s
    def grunt(s,k,y=176,h=220,f=7):
        L=[(-6,h+6)]+[(x,y+math.sin(x/52+s.R.uniform(-.3,.3))*f+s.R.uniform(-2,2)) for x in range(-6,390,22)]+[(380,h+6)]
        if s.st==5 and k==SN: s.o+=f'<g filter="url(#dwa)" fill="#f8f3e6"><path d="{pd(L)}"/>'+''.join(f'<circle cx="{x}" cy="{y+s.R.uniform(0,8):.0f}" r="{s.R.uniform(9,15):.0f}"/>' for x in range(0,380,16))+'</g>'; return s
        return s.at(0,0).P(L,k)
    def cyf(s,t,x,y,fs,kk,tryb='kred',rot=8): # litery i cyfry pisane przez dziecko
        sz={'Ś':.62,'R':.62,'O':.7,'D':.68,'A':.66,'3':.6,'0':.64,'I':.32,'E':.58,'K':.62,'N':.68,'T':.58,'C':.62,'W':.86,'L':.54,'B':.62,'P':.6,'Z':.62}; w=[sz.get(c,.62)*fs for c in t]; X=x-sum(w)/2; o=''
        for i,c in enumerate(t):
            f=fs*s.R.uniform(.9,1.1); yy=y+s.R.uniform(-.05,.05)*fs; cx=X+w[i]/2; k=kk[i%len(kk)]; X+=w[i]
            o+=f'<text x="{cx:.1f}" y="{yy:.1f}" text-anchor="middle" transform="rotate({s.R.uniform(-rot,rot):.1f} {cx:.1f} {yy-fs*.35:.1f})" style="font:700 {f:.1f}px Mali" fill="{k}" stroke="{k}" stroke-width="{fs*(.055 if tryb!="wyc" else .02):.1f}" stroke-linejoin="round" paint-order="stroke">{c}</text>'
        s.o+=f'<g filter="url(#{"dkr" if tryb=="kred" else "dci"})">{o}</g>'; return s
H5=220
NI={'Z':'#8d8474','W':'#e6d9b6','L':'#e3c077','J':'#d9c59b'}; GR={'Z':SN,'W':OL3,'L':OL2,'J':'#8d5c32'}
tl=lambda k: f'<rect width="370" height="{H5}" fill="{k}"/>'
# F wydzieranka: kształty wyklejone skrawkami, spod nich widać ołówek
def rF(p):
    q=Q(1,41+ord(p)); q.raw(tl({'Z':'#b3a994','W':'#eadfc2','L':'#ead7a6','J':'#e2d2ae'}[p])).grunt(GR[p],180)
    if p=='Z': q.snieg(24).at(92,194,1.13,-3).balwan().at(222,196,1.05,2).sanki()
    if p=='W': q.at(104,196,1.12,2).drzewo(); [q.at(x,198,1).kw(k) for x,k in ((206,RE),(242,MD),(278,KE),(318,RE))]; q.at(214,120,1.1).ptak()
    if p=='L': q.at(66,202,1.16,-4).slon(); q.pranie(142,356,112,196,(('koszulka',RE),('spodnie',BZ),('sukienka',KE),('skarpeta',MD)))
    if p=='J': q.at(150,194,1.42).jez(); q.at(286,198,1.25,4).grzyb(); q.at(328,200,.9,-6).grzyb(MD); [q.at(x,y,1.1,a).lisc(k) for x,y,a,k in ((40,56,20,RE),(80,30,-40,MD),(28,112,70,MA),(210,44,200,MD),(46,204,0,MA))]
    return q.at(0,0).P([(232,12),(354,8),(357,82),(229,86)],KE,j=2).cyf('30',294,71,66,(RE,RE)).cyf('ŚRODA',294,112 if p in 'J' else 0,0.1,(CK2,)).o
# G nożyczki: krzywo wycięte z papieru kolorowego
def rG(p):
    q=Q(2,9+ord(p)); q.raw(tl(NI[p]))
    if p!='Z': q.slonce({'W':342,'L':176,'J':200}[p],{'W':24,'L':38,'J':34}[p],{'W':24,'L':20,'J':24}[p],MD if p!='L' else RE,9)
    else: q.chm(196,34,'#c4b9a4')
    q.at(0,0).grunt(GR[p],178)
    if p=='Z': q.snieg(26).at(278,200,1.2,5).balwan(kap=1).at(96,202,1.12,-4).sanki()
    if p=='W': q.at(262,198,1.2,-3).drzewo(1); [q.at(x,204,1.15,a).kw(k) for x,k,a in ((30,MD,-6),(70,RE,5),(112,KE,-3),(154,RE,6))]; q.at(178,122,1.15,0).ptak(MA)
    if p=='L': q.pranie(16,232,120,204,(('sukienka',KE),('skarpeta',RE),('koszulka',BZ),('spodnie',RE))).at(302,206,1.26,5).slon(n=10)
    if p=='J': q.at(236,198,1.45,0,-1).jez(); q.at(60,204,1.5,-5).grzyb(); q.at(110,206,1,6).grzyb(MD); [q.at(x,y,1.3,a).lisc(k) for x,y,a,k in ((330,40,20,RE),(280,28,-40,MA),(350,96,70,MD),(212,74,200,RE))]
    q.at(0,0).P([(10,12),(62,8),(60,78),(12,82)],CK2,j=2.5).P([(66,14),(116,10),(120,80),(67,79)],RE,j=2.5).cyf('3',36,68,60,('#f1dca6',),'wyc').cyf('0',93,68,60,('#f1dca6',),'wyc')
    return q.cyf('środa'.upper(),176 if p!='J' else 100,34 if p not in 'ZJ' else 0,.1,(CK2,)).o
# H kółka, kwadraty i trójkąty
def rH(p):
    q=Q(3,3+ord(p)); q.raw(tl('#c7a878')).raw('<g stroke="#8f6f42" stroke-width=".7" opacity=".35">'+''.join(f'<path d="M0 {i*7}H370"/>' for i in range(32))+'</g>')
    q.grunt(GR[p],182,f=4)
    if p=='Z': q.snieg(22).at(146,204,1.32,-2).sanki(1).at(140,154,.9,4).balwan(kap=2)
    if p=='W': q.slonce(34,34,17,MD,8).at(86,200,1,-2).drzewo(1).at(196,202,.78,3).drzewo(0); [q.at(x,206,.9).kw(k) for x,k in ((26,RE),(140,KE),(246,RE))]
    if p=='L': q.pranie(104,256,96,204,(('koszulka',KE),('spodnie',BZ),('sukienka',RE))); q.at(50,208,1.14,-3).slon(n=10)
    if p=='J': q.at(98,196,1.12).jez(); q.at(196,198,.58).jez(jab=0); q.at(256,200,.44).jez(jab=0); [q.at(x,y,1.2,a).lisc(k) for x,y,a,k in ((40,40,20,RE),(120,30,-40,MD),(190,62,70,MA),(230,110,20,RE))]
    q.at(0,0).C(316,58,46,KE).cyf('30',316,79,58,(RE,CK2),rot=5)
    for i,c in enumerate('ŚRODA'): q.P([(275+i*17,116),(291+i*17,115),(292+i*17,137),(276+i*17,138)],(RE,MD,CK2,MA,BZ)[i],j=1.4)
    for i,c in enumerate('ŚRODA'): q.cyf(c,283.5+i*17,134,18,('#f6ead0',),'wyc',rot=6)
    return q.o
# I papier i kredki świecowe
def rI(p):
    q=Q(4,77+ord(p)); q.raw(tl('#efe4c8')).baz(-4,376,-6,24,{'Z':'#8d8474','W':'#c9b98c','L':'#d0a24a','J':'#a98f68'}[p],4,6,.75)
    q.baz(-4,376,184,224,{'Z':'#b9ad99','W':OL3,'L':OL2,'J':'#a06a38'}[p],4,4.5,.8)
    if p!='Z': q.slonce(364 if p!='W' else 6,8,34,MD,7,1.75 if p!='W' else .1,2.9 if p!='W' else 1.45)
    if p=='Z':
        q.raw(f'<g filter="url(#dkr)">'+''.join(f'<path d="M{x} {y}h8M{x+4} {y-4}v8M{x+1} {y-3}l6 6M{x+7} {y-3}l-6 6" stroke="#8d8474" stroke-width="1.800" stroke-linecap="round"/>' for x,y in ((28,60),(140,96),(206,112),(334,58),(300,96),(20,112),(166,146),(350,120)))+'</g>')
        q.at(84,200,1.1,4).balwan(trzy=0,kap=0).K([(-40,-20),(-44,-50),(-30,-68),(0,-72),(32,-66),(44,-40),(38,-8),(10,6),(-26,2),(-42,-22)],'#8d8474',2.4); q.at(262,200,1.2,-4).sanki()
    if p=='W': q.at(298,200,1.08,3).drzewo(1); q.at(298,200,1.08,3).K([(-54,-96),(-52,-140),(-10,-170),(40,-160),(66,-120),(50,-76),(0,-58),(-48,-76),(-54,-100)],OL2,3); [q.at(x,204,1.2).kw(k) for x,k in ((60,RE),(104,MD),(150,RE))]; q.at(92,128,1.1).ptak(BZ)
    if p=='L': q.at(48,206,1.12,-4).slon(); q.at(322,206,1.2,4).slon(); q.pranie(78,292,122,204,(('koszulka',RE),('sukienka',MD),('spodnie',BZ),('skarpeta',RE)),0)
    if p=='J': q.at(196,196,1.5,-2).jez(rz=2); q.at(48,202,1.4,-4).grzyb(); [q.at(x,y,1.3,a).lisc(k) for x,y,a,k in ((40,66,20,RE),(66,116,-40,MD),(330,108,70,MA),(338,190,20,RE))]
    q.at(0,0).cyf('30',185,80,78,(RE,MA) if p not in 'L' else (RE,CK2)); return q.o
# J wata, guziki, włóczka, patyczki i szmatki na kartonie
def rJ(p):
    q=Q(5,23+ord(p)); q.raw(tl({'Z':'#4b4037','W':'#b99b69','L':'#c9a866','J':'#a98556'}[p])).raw(f'<rect width="370" height="{H5}" fill="url(#jut)" opacity=".5"/>').grunt(GR[p],180)
    if p=='Z': q.snieg(26).at(250,202,1.16,-3).balwan().at(96,204,1.1,3).sanki()
    if p=='W':
        q.slonce(40,112,15,MD,9); q.at(248,198,1.14).S(0,0,0,-70,13,BZ).S(-4,-52,-40,-92,7,BZ).S(5,-56,40,-96,7,BZ).S(0,-66,4,-130,6,BZ)
        X=q.R; L=[]
        for i in range(74): a=i*2.4; r=6.4*math.sqrt(i); L.append((248+math.cos(a)*r*1.18,76+math.sin(a)*r*.92,X.uniform(6.5,8.5),X.choice((OL2,OL3,OL3,'#8f8a52',SN)) if i%5 else SN))
        q.raw('<g filter="url(#dbi)">'+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{k}"/>' for x,y,r,k in L)+'</g>'); [q.at(x,206,1.15).kw(k) for x,k in ((60,RE),(100,KE),(142,RE))]
    if p=='L': q.pranie(20,236,108,204,(('spodnie',BZ),('koszulka',RE),('sukienka',KE),('skarpeta',MD))); q.at(302,206,1.22,3).slon()
    if p=='J': q.at(226,198,1.42).jez(); q.at(70,204,1.5).grzyb(); q.at(118,206,1.05,5).grzyb(MA); [q.at(x,y,1.3,a).lisc(k) for x,y,a,k in ((340,52,20,RE),(300,28,-40,MD),(150,96,70,RE),(40,118,20,MD))]
    q.at(0,0); q.st=2; q.P([(10,10),(122,7),(124,76),(12,79)],KE,j=1.5); q.st=5
    # cyfry z włóczki
    q.K([(24,24),(44,16),(60,26),(56,38),(40,42),(58,44),(64,58),(48,70),(24,62)],RE,6); q.K([(92,18),(76,24),(74,48),(82,68),(98,68),(110,50),(108,26),(96,17),(88,19)],RE,6)
    return q.o
CW='''.v .qms b{font:700 20px Mali}.vF .qms{background:none;color:#9a3f2b;border-bottom:2px solid #2b2622;margin:0 8px}.vG .qms{background:#2b2622}.vH .qms{background:#6e4a2c}.vI .qms{background:none;color:#2b2622;border-bottom:3px solid #c9973f;margin:0 8px}.vJ .qms{background:#9a3f2b}
.v .qgr>b{font:700 14px/25px Mali}.v .qd em{font:700 15.500px/20px Mali}.vJ .qd,.vJ .qgr>b{border-bottom-style:dashed}
.vd{display:flex;justify-content:center;gap:9px;font:700 17px/25px Mali;color:#2b2622;padding:3px 0 0}.vd b{color:#9a3f2b}.vF .zd,.vI .zd{background:none}
.vH{outline:6px solid #6e4a2c;outline-offset:-1px;margin:6px}.vH>svg{width:358px;height:213px}'''
DW='<svg style="position:absolute;width:0;height:0"><defs><filter id="dcu" filterUnits="userSpaceOnUse" x="-20" y="-20" width="420" height="270"><feDropShadow dx=".7" dy="1.300" stdDeviation=".7" flood-color="#2a1c0c" flood-opacity=".5"/></filter><filter id="dci" x="-15%" y="-15%" width="130%" height="140%"><feDropShadow dx=".7" dy="1.300" stdDeviation=".7" flood-color="#2a1c0c" flood-opacity=".5"/></filter><filter id="dkr" filterUnits="userSpaceOnUse" x="-20" y="-20" width="420" height="270"><feTurbulence type="fractalNoise" baseFrequency=".12" numOctaves="2" seed="3" result="a"/><feDisplacementMap in="SourceGraphic" in2="a" scale="2.600" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="6" result="b"/><feColorMatrix in="b" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 6.200" type="matrix" result="m"/><feComposite in="d" in2="m" operator="in"/></filter><filter id="dwa" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".07" numOctaves="4" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="11" result="d"/><feGaussianBlur in="d" stdDeviation=".7" result="e"/><feDiffuseLighting in="n" surfaceScale="2.600" lighting-color="#fffaf0" result="l"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting><feComposite in="l" in2="e" operator="in" result="g"/><feBlend in="g" in2="e" mode="multiply" result="h"/><feDropShadow in="h" dx=".8" dy="1.800" stdDeviation="1.300" flood-color="#1a1008" flood-opacity=".5"/></filter><filter id="dbi" x="-10%" y="-10%" width="120%" height="125%"><feTurbulence type="fractalNoise" baseFrequency=".2" numOctaves="3" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feDiffuseLighting in="n" surfaceScale="3" lighting-color="#fff8e8" result="l"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting><feComposite in="l" in2="d" operator="in" result="g"/><feBlend in="g" in2="d" mode="multiply" result="h"/><feDropShadow in="h" dx=".7" dy="1.500" stdDeviation=".9" flood-color="#1a1008" flood-opacity=".55"/></filter></defs></svg>'
def karta5(kl,f,ex='',dz=1):
    vb=lambda p,w: f'<svg viewBox="0 0 370 {H5}" width="{w}" height="{w*H5/370:.0f}" style="display:block">{f(p)}</svg>'
    d=inf('zd').replace('</div>','<p class="zr">364. dzień roku</p></div>')
    return f'<div class="v {kl}">{ex}{vb("Z",370)}'+('<div class="vd"><b>środa</b>30 grudnia</div>' if dz else '')+f'{strz(G)}{siatka()}{d}<u class="vst"></u></div><div class="vpo">'+''.join(f'<div>{vb(p,118)}<span>{n}</span></div>' for p,n in (('W','wiosna'),('L','lato'),('J','jesień')))+'</div>'
SC=[('20F','Wydzieranka ze skrawków','wyklejona dartym papierem po ołówku',rF,'vF',tas(-20,-4,-38)+tas(328,-4,38),1),('20G','Krzywo nożyczkami','papier kolorowy, każde kółko trochę inne',rG,'vG','',1),('20H','Kółka i trójkąty','bałwanek jedzie na sankach, na tekturze',rH,'vH','',0),('20I','Papier i kredki','wycięte, a reszta dorysowana świecówką',rI,'vI',pin(5,5)+pin(354,5),1),('20J','Wata, guziki i włóczka','śnieg z waty, oczy z guzików, sanki z patyczków',rJ,'vJ','',1)]
STY=f'{CSS}{CSSB}{C2}{CP}{CK}{CZ2}{FY}{FM}{CV}{CW}'; DEF=f'{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DZ}{DZ2}{DZ3}{DV}{DW}'
if __name__=='__main__':
    if sys.argv[1]=='a':
        b=f'.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px;margin-bottom:9px}}</style>{DEF}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar">{karta5(kl,f,ex,dz)}</div></div>' for k,n,o,f,kl,ex,dz in SC)+'</div>'
    else:
        o='<b></b>'+''.join(f'<b>{n}</b>' for n in ('Zima','Wiosna','Lato','Jesień'))+''.join(f'<i>{k}</i>'+''.join(f'<div class="v"><svg viewBox="0 0 370 {H5}" width="300" height="{300*H5/370:.0f}" style="display:block">{f(p)}</svg><u class="vst"></u></div>' for p in 'ZWLJ') for k,_,_,f,_,_,_ in SC)
        b=f'.ark2{{display:grid;grid-template-columns:52px repeat(4,300px);gap:14px;padding:18px;width:1344px;box-sizing:border-box;background:#3a3530;align-items:center}}.ark2>b{{font:700 22px Oswald;color:#f1e3bf;text-align:center}}.ark2>i{{font:700 19px/34px Oswald;font-style:normal!important;background:#8c1c1c;color:#f4ecd8;text-align:center;border-radius:3px}}.vst{{background:linear-gradient(90deg,rgba(140,95,45,.3),transparent 6% 94%,rgba(140,95,45,.3)),url(papier.png) 0 0/300px,#fbf3e0}}.vst:before{{display:none}}</style>{DEF}<div class="ark2">{o}</div>'
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{b}')
