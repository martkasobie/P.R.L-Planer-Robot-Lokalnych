# Okładki zeszytu z przepisami (P1, ekran 1): 5 wyblakłych, ludowych
import math,random
from notat import *
from przep import DP
CE,MI,OL,BR,CI='#99411f','#cb9640','#7d7443','#7a5a3a','#3a2c20'
def okl(id,h,kol,wn,tek='t_karton',top=.75,grz=None,plam=1,przet=1):
    p=f'M9 4H352Q360 4 360 12V{h-16}Q360 {h-8} 352 {h-8}H9Q5 {h-8} 5 {h-12}V8Q5 4 9 4Z'
    o=f'<g filter="url(#c2)"><path d="M11 9H362Q366 9 366 14V{h-8}Q366 {h-3} 361 {h-3}H11Z" fill="#e4d8bb"/></g>'+''.join(f'<path d="M14 {h-7+i*1.7:.1f}H363" stroke="#a99b7c" stroke-width=".5"/>' for i in range(3))
    o+=f'<clipPath id="ok{id}"><path d="{p}"/></clipPath><path d="{p}" fill="{kol}"/><g clip-path="url(#ok{id})"><rect width="370" height="{h}" fill="{kol}"/><rect width="370" height="{h}" fill="url(#{tek})" style="{EL}" opacity="{top}"/>'
    if grz: o+=f'<rect width="34" height="{h}" fill="{grz}"/><rect width="34" height="{h}" fill="url(#jut)"/><path d="M34 0V{h}" stroke="#000" stroke-width="1.500" opacity=".3"/>'
    o+=wn+f'<rect width="370" height="{h}" fill="url(#slon)"/><rect width="370" height="{h}" filter="url(#bp{plam})" opacity=".42" style="{EL}"/><rect width="370" height="{h}" filter="url(#pyl)" opacity=".3"/><path d="{p}" fill="none" stroke="#f3ead4" stroke-width="{3.4*przet}" opacity=".55" filter="url(#przt)"/><path d="M{40 if grz else 16} 0V{h}" stroke="#2a1c0c" stroke-width="4" opacity=".09"/><path d="M360 {h-34}L336 {h-8}" stroke="#4a3216" stroke-width=".8" opacity=".35"/><path d="M361 {h-33}L337 {h-7}" stroke="#fff" stroke-width=".8" opacity=".35"/></g>'
    return o
# --- klocki roślinne
def kw(x,y,r,k,n=8,rot=0,ex=''): # kwiat z warstw: płatki jako kółka na obwodzie
    o=f'<g transform="translate({x} {y}) rotate({rot})" {ex}>'
    for q,c in enumerate(k):
        R=r*(1-q*.27); pr=R*math.sin(math.pi/n)*1.12
        o+=f'<g fill="{c}">'+''.join(f'<circle cx="{math.cos(2*math.pi*i/n)*(R-pr):.1f}" cy="{math.sin(2*math.pi*i/n)*(R-pr):.1f}" r="{max(pr,.1):.1f}"/>' for i in range(n))+f'<circle r="{max(R-pr,1):.1f}"/></g>'
    return o+'</g>'
def lis(x,y,d,rot,k,z=1,s=.34): # liść ząbkowany
    n=6; L=[]; P_=[]
    for i in range(n+1):
        t=i/n; w=math.sin(math.pi*min(t*1.02,1))**.8*d*s if 0<t<1 else 0
        L.append((t*d,-w)); 
        if z and 0<i<n: L.append((t*d+d*.03,-w*.62))
    P_=[(a,-b) for a,b in reversed(L)]
    return f'<path transform="translate({x} {y}) rotate({rot})" d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in L+P_)+f'Z" fill="{k}"/>'
def kogut(x,y,s,k1,k2,k3,odw=0):
    return f'<g transform="translate({x} {y}) scale({-s if odw else s} {s})"><g fill="{k3}"><path d="M13 27C3 25 -5 17 -3 4C1 13 8 17 15 21Z"/></g><path d="M12 30C-1 31 -11 25 -13 12C-6 21 3 25 13 25Z" fill="{k2}"/><path d="M12 34C1 40 -9 38 -15 27C-6 33 4 33 13 30Z" fill="{k1}"/><path d="M22 41L20 52M20 52l-4 1M20 52l4 1M28 40L28 52M28 52l-4 1M28 52l4 1" stroke="{k3}" stroke-width="1.800" fill="none"/><path d="M32 8C30 2 34 0 35 4C36 -1 40 0 39 4C42 2 43 6 40 9Z" fill="{k1}"/><path d="M9 30C9 22 17 19 24 23C28 18 27 10 32 7C38 4 42 9 40.500 14L46 16.500L40.500 18.500C41 29 38 41 26 42.500C15 43.500 9 38 9 30Z" fill="{k3}"/><ellipse cx="41" cy="21.500" rx="2" ry="3.200" fill="{k1}"/><path d="M15 30C19 25 28 26 32 32C26 38.500 17 37.500 15 30Z" fill="{k2}"/><path d="M18 30.500C21 28 26 28.500 28.500 32C25 34.800 19.500 34.500 18 30.500Z" fill="{k1}"/><path d="M28 21C31 23 35 23 38 21M27 24.500C31 27 36 27 39 24.500" stroke="{k2}" stroke-width="1.500" fill="none"/><circle cx="36" cy="11.500" r="1.300" fill="#efe6d0"/></g>'
def lustro(cx,s): return s+f'<g transform="translate({2*cx} 0) scale(-1 1)">{s}</g>'
def sz(s,x,y,f,fs,k,w=400,ls=0,a='middle',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {fs}px {f};letter-spacing:{ls}px" fill="{k}" {ex}>{s}</text>'
# 1 zasuszony kwiat na wyblakłym zeszycie
def q1():
    h=170; m='#9a4a1e'
    pl=lambda r,o: f'<path transform="rotate({r})" d="M0 0C-16 -7 -19 -25 -8 -31C-2 -33 3 -28 6 -31C18 -27 17 -8 0 0Z" fill="{m}" opacity="{o}"/>'
    z='<path d="M196 12H352V74H196Z" fill="#fff6dc" opacity=".13"/>'
    kwt=f'<g transform="translate(296 62) rotate(12) scale(1.050)"><path d="M0 4C4 34 -4 60 -14 92" stroke="#6b6338" stroke-width="2.200" fill="none"/>'+lis(-1,34,30,28,'#7d7746')+lis(0,50,34,150,'#6f6a3e')+lis(-6,68,24,40,'#858050')+pl(-8,.72)+pl(66,.62)+pl(140,.7)+pl(212,.6)+pl(286,.66)+''.join(f'<path d="M0 0L{math.cos(a)*22:.1f} {math.sin(a)*22:.1f}" stroke="#6d3a20" stroke-width=".6" opacity=".4"/>' for a in [i*.52 for i in range(12)])+'<circle r="6.500" fill="#4a3a22"/>'+''.join(f'<circle cx="{math.cos(i*.7)*9:.1f}" cy="{math.sin(i*.7)*9:.1f}" r="1.200" fill="#3a2c18"/>' for i in range(9))+'</g>'
    tas='<g transform="rotate(-24 290 118)"><rect x="264" y="111" width="46" height="14" fill="#e2cf9a" opacity=".78"/></g>'
    et='<g transform="rotate(-1.200 134 86)"><rect x="52" y="42" width="164" height="84" fill="url(#pap)" filter="url(#c1)"/><rect x="57" y="47" width="154" height="74" fill="none" stroke="#8a6a44" stroke-width="1"/>'+sz('Przepisy',134,80,'Cav',35,'#4a3422',700)+'<path d="M72 90H196M72 110H196" stroke="#8a6a44" stroke-width=".8"/>'+sz('zeszyt w kratkę • 4 szt.'.replace('4 szt.','4 przepisy'),134,104,'Courier',8.4,'#5a4632')+'</g>'
    return SV(h,okl('q1',h,'#c2a473',z+et+kwt+tas,'t_karton',.8,'#6b4426',3)+'</g>'[:0])
# 2 wycinanka łowicka
def q2():
    h=176; c=182
    l=kogut(64,56,1.12,CE,MI,CI)
    l+=lis(166,118,36,196,OL)+lis(160,100,32,214,OL)+lis(168,84,26,232,MI)
    l+=kw(140,136,14,(CI,CE,MI),8)+lis(126,140,22,176,OL)+kw(98,134,10,(CI,MI,CE),7)+lis(86,138,20,184,OL)
    l+=lis(44,118,24,-70,OL)+kw(38,42,12,(CI,OL,MI),7)+lis(47,48,20,38,OL)+lis(30,54,20,112,OL)+kw(42,132,11,(CI,CE,MI),8)
    s=lustro(c,l)+f'<path d="M{c} 122V92" stroke="{CI}" stroke-width="4"/>'+kw(c,66,33,(CI,CE,MI,CI),12)+kw(c,128,17,(CI,OL,MI),9)
    z=''.join(f'<path d="M{i*11+3} 4l5.500 8 5.500 -8Z" fill="{CE}"/><path d="M{i*11+3} {h-8}l5.500 -8 5.500 8Z" fill="{CE}"/>' for i in range(33))
    return SV(h+20,okl('q2',h,'#e9ddc0',z+s,'t_karton',.6,None,2)+f'<g transform="translate(0 {h-7})"><path d="M66 0H298L290 13L298 27H66L74 13Z" fill="#3a2c20" filter="url(#c1)"/>'+sz('Zeszyt z przepisami',182,19,'Old',17.5,'#efe3c6',700)+'</g>')
# 3 haft krzyżykowy na lnie
def q3():
    h=172; g=3.7; o=''
    def x(i,j,k): a,b=9+i*g,8+j*g; return f'M{a:.1f} {b:.1f}l{g-.7:.1f} {g-.7:.1f}m0 -{g-.7:.1f}l-{g-.7:.1f} {g-.7:.1f}'
    W=[];Z=[];O=[]
    def gw(cx,cy):
        for a in range(-8,9):
            for b in range(-8,9):
                u,v=sorted((abs(a),abs(b)),reverse=True)
                if 1<=v<=3 and u>v and u-v<=4: W.append((cx+a,cy+b))
        for a,b in ((0,0),(4,4),(-4,4),(4,-4),(-4,-4),(5,5),(-5,5),(5,-5),(-5,-5)): Z.append((cx+a,cy+b))
        for d in (0,): 
            for a,b in ((8,0),(-8,0)): O.append((cx+a,cy+b))
    for r in (0,1):
        cy=9 if r==0 else 32
        for q in range(5): gw(9+q*19,cy) if (q!=2 or 1) and r==0 else None
    for i in range(95):
        O.append((i,[0,1,2,1][i%4]+18)) ; 
        W.append((i,40)); Z.append((i,38)) if i%2 else None
    for q in range(9):
        c=5+q*11-1
        for a,b in ((0,-2),(-1,-1),(1,-1),(-2,0),(2,0),(-1,1),(1,1),(0,2)): W.append((c+a,33+b+1-1)) if 0 else None
    pt=lambda L,k: f'<path d="{"".join(x(i,j,0) for i,j in L if 0<=i<95 and j<43)}" stroke="{k}" stroke-width="1.450" fill="none"/>'
    s='<rect width="370" height="200" fill="url(#len)"/>'+pt(W,'#97401f')+pt(Z,'#b98d45')+pt(O,'#6f683c')
    s+=sz('Przepisy',182,130,'Cav',46,'#8a3a1c',700,1,ex='stroke="#8a3a1c" stroke-width=".4"')+f'<path d="M112 134C150 141 214 141 254 133" stroke="#8a3a1c" stroke-width="1.600" stroke-dasharray="4 2.500" fill="none"/>'
    return SV(h,okl('q3',h,'#d9caa6',s,'t_karton',.35,None,5))
# 4 malowane kwiaty jak na chacie w Zalipiu
def q4():
    h=172; random.seed(8)
    def pk(x,y,r,k,k2,n=10,rot=0): # pędzlem: płatki, kropki
        return f'<g transform="translate({x} {y}) rotate({rot})">'+''.join(f'<path transform="rotate({360/n*i})" d="M0 -{r*.28:.1f}C-{r*.3:.1f} -{r*.6:.1f} -{r*.2:.1f} -{r} 0 -{r}S{r*.3:.1f} -{r*.6:.1f} 0 -{r*.28:.1f}Z" fill="{k}" opacity="{random.uniform(.78,1):.2f}"/>' for i in range(n))+f'<circle r="{r*.33:.1f}" fill="{k2}"/><circle r="{r*.14:.1f}" fill="{CI}"/>'+''.join(f'<circle cx="{math.cos(6.283*i/n+.3)*r*1.16:.1f}" cy="{math.sin(6.283*i/n+.3)*r*1.16:.1f}" r="1.300" fill="{k2}"/>' for i in range(n))+'</g>'
    ls=lambda x,y,d,r,k=OL: lis(x,y,d,r,k,0,.24)+f'<path transform="translate({x} {y}) rotate({r})" d="M2 0H{d*.8:.0f}" stroke="#efe6d0" stroke-width=".8" opacity=".6"/>'
    ga=lambda d: f'<path d="{d}" stroke="#6f683c" stroke-width="2" fill="none" stroke-linecap="round"/>'
    l=ga('M22 150C40 130 44 96 62 74S94 40 126 30')+ga('M22 150C56 146 88 150 124 144')
    l+=''.join(ls(*a) for a in ((34,134,24,-150),(44,116,24,-10),(50,96,24,-160),(66,70,24,-120),(80,56,24,30),(98,44,22,-100),(112,36,22,38),(70,147,22,-50),(92,149,22,-120),(110,146,22,-40)))
    l+=pk(47,128,25,CE,MI,11)+pk(70,80,18,MI,CE,9,12)+pk(100,41,14,CE,MI,9)+pk(98,142,13,BR,MI,9)+pk(126,28,7,MI,CE,7)+pk(126,144,7,CE,MI,7)
    s=lustro(182,l)+sz('Zeszyt',182,82,'Play',30,'#4a3422',700,0,ex='font-style="italic"')+sz('z przepisami',182,108,'Play',24,'#4a3422',700,0,ex='font-style="italic"')+sz('4 przepisy',182,128,'Courier',11,'#7a5a3a')
    return SV(h,okl('q4',h,'#ece2c8',s,'t_karton',.55,None,4))
# 5 rozeta góralska tłoczona na starej oprawie
def q5():
    h=170; cx,cy,R=94,81,52
    pt=lambda r:''.join(f'<path transform="rotate({a}) translate(0 0)" d="M0 0A{r} {r} 0 0 1 0 -{r}A{r} {r} 0 0 1 0 0Z"/>' for a in range(0,360,60))
    luk=''.join(f'<path transform="rotate({a})" d="M0 -{R-6}A{R-6} {R-6} 0 0 1 {math.sin(math.radians(60))*(R-6):.1f} -{math.cos(math.radians(60))*(R-6):.1f}A{R-6} {R-6} 0 0 1 0 -{R-6}Z"/>' for a in range(0,360,60))
    ro=f'<circle r="{R}" /><circle r="{R-4}"/>'
    zb=''.join(f'<path transform="rotate({a})" d="M-2.600 -{R+1}L0 -{R+7}L2.600 -{R+1}Z"/>' for a in range(0,360,9))
    zl='#cdb27a'
    s='<rect x="13" y="11" width="339" height="143" rx="3" fill="none" stroke="#2a180c" stroke-width="1.600" opacity=".5"/><rect x="14.200" y="12.200" width="339" height="143" rx="3" fill="none" stroke="#f0d9b0" stroke-width=".7" opacity=".4"/>'
    for dx,dy,k,op in ((0,0,'#2a180c',.62),(1.1,1.2,'#f0d9b0',.36)): s+=f'<g transform="translate({cx+dx} {cy+dy})" fill="none" stroke="{k}" stroke-width="1.500" opacity="{op}">{ro}{pt(R-6)}{luk}{zb}</g>'
    s+=f'<g transform="translate({cx} {cy})" fill="{zl}" opacity=".62">{pt(R-8)}{zb}</g>'
    for dy,k,op in ((1.2,'#1c0f06',.6),(0,zl,.95)): s+=sz('Zeszyt',258,74+dy,'Play',33,k,900,.3,ex=f'opacity="{op}"')+sz('z przepisami',258,104+dy,'Play',24,k,700,.2,ex=f'opacity="{op}"')
    s+=''.join(f'<path transform="translate({208+i*12.5} 124)" d="M0 0L5 -5L10 0L5 5Z" fill="{zl}" opacity=".7"/>' for i in range(8))
    return SV(h,okl('q5',h,'#8a5c3a',s,'t_mlot2',.9,None,1))
DK='<svg style="position:absolute;width:0;height:0"><defs>'+lg('slon',((0,'#fff4d6',.34),(.35,'#fff4d6',.1),(1,'#3a2408',.16)),'x1="1" y1="0" x2="0" y2="1"')+'<filter id="przt" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".12" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter><pattern id="len" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 1H4M0 3H4" stroke="#8a7348" stroke-width=".7" opacity=".32"/><path d="M1 0V4M3 0V4" stroke="#fff6dc" stroke-width=".7" opacity=".4"/></pattern></defs></svg>'
L=[('1','Zasuszony kwiat','spłowiała od słońca okładka, mak przyklejony taśmą',q1),('2','Wycinanka z kogutami','papierowa wycinanka jak z Łowicza, przygaszone kolory',q2),('3','Haft na lnie','okładka obszyta płótnem, gwiazdy haftowane krzyżykiem',q3),('4','Malowane kwiaty','kwiaty pędzlem jak na chatach w Zalipiu',q4),('5','Góralska rozeta','stara brązowa oprawa z tłoczonym wzorem z Podhala',q5)]
if __name__=='__main__':
    from przepisy import CP
    kaf=lambda k,n,o,f:(lambda q:f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar"><svg viewBox="0 0 370 {q[0]}" width="370" height="{q[0]}" style="overflow:visible;display:block">{q[1]}</svg></div></div>')(f())
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:34px;margin-bottom:9px}}.kar{{padding:16px 13px 20px}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}<div class="ark2">{"".join(kaf(*x) for x in L)}</div>')
