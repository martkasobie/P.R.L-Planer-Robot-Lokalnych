# Kalendarz: 6–10 ludowe i słowiańskie, 11–15 typowe z czasów PRL (te same funkcje i dane co w kalend.py)
import math,random,sys
from kalend import *
from okladki import DK
CZ,CE,MI,KR,BR='#1c1917','#a3301c','#d9a03c','#f1e8d2','#6b4426'
G='Grudzień 2026'
inf=lambda k='',s=1: f'<div class="zin {k}"><p><small>Wezwania dziś</small><b>1, Dentysta</b></p><p><small>Najbliższe święto</small><b>Nowy Rok, 2 dni</b></p>'+('<p><small>Wschód</small><b>7:45</b></p><p><small>Zachód</small><b>15:31</b></p>' if s else '')+('<p class="zr">364. dzień roku</p>' if k=='zc' else '')+'</div>'
lis=lambda x,y,a,l=16,k=CZ,w=5: f'<path d="M0 0C{l*.3} -{w} {l*.75} -{w} {l} 0C{l*.75} {w} {l*.3} {w} 0 0Z" transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})" fill="{k}"/>'
def kwiat(x,y,r,ko,n=8): # warstwowy kwiat z papieru
    o=''
    for i,k in enumerate(ko):
        q=r*(1-.27*i); pl=''.join(f'<circle cx="{math.cos(2*math.pi*j/n)*q*.68:.1f}" cy="{math.sin(2*math.pi*j/n)*q*.68:.1f}" r="{q*.34:.1f}"/>' for j in range(n))
        o+=f'<g fill="{k}" filter="url(#zpp)">{pl}<circle r="{q*.72:.1f}"/></g>'
    return f'<g transform="translate({x} {y})">{o}</g>'
def kogut():
    o=''
    for i,(d,k) in enumerate((('M30 62C4 60 -6 40 2 18C8 34 18 44 36 50Z',CZ),('M30 58C10 50 4 30 16 8C18 28 26 40 40 48Z',CE),('M34 54C20 42 18 24 32 6C32 24 36 36 46 46Z',CZ),('M38 52C30 38 32 24 46 12C42 28 44 38 50 46Z',MI))): o+=f'<path d="{d}" fill="{k}" filter="url(#zpp)"/>'
    o+='<g filter="url(#zpp)"><path d="M26 62C30 46 44 52 54 50C64 48 64 34 68 24C71 15 83 13 88 21C90 25 90 28 89 30L99 35L88 38C91 58 84 78 64 84C42 90 22 82 26 62Z" fill="#1c1917"/><path d="M56 83l-3 17h-8v3h22v-3h-7l3 -17zM68 82l3 18h-6v3h20v-3h-8l-4 -20z" fill="#1c1917"/></g>'
    o+=f'<path d="M69 18C66 10 72 7 75 12C75 4 83 4 83 12C87 7 93 12 88 20C82 14 74 14 69 18Z" fill="{CE}" filter="url(#zpp)"/><path d="M87 38C94 42 92 52 87 52C83 50 83 43 87 38Z" fill="{CE}"/><circle cx="80" cy="24" r="3" fill="{KR}"/><circle cx="80.500" cy="24" r="1.300" fill="{CZ}"/>'
    o+=f'<path d="M34 64C44 54 60 58 66 66C58 80 40 80 34 64Z" fill="{MI}" filter="url(#zpp)"/><path d="M40 65C47 59 56 61 60 67C54 75 44 75 40 65Z" fill="{CE}"/>'+''.join(f'<circle cx="{44+i*5.5}" cy="67" r="1.500" fill="{KR}"/>' for i in range(3))+''.join(f'<path d="M{66+i*1.5} {36+i*6}q8 4 17 0" stroke="{MI if i%2 else KR}" stroke-width="2" fill="none"/>' for i in range(4))
    return o
# 6 wycinanka łowicka
def z6():
    c=185; o='<g filter="url(#zpp)"><path d="M14 146Q185 128 356 146V154Q185 138 14 154Z" fill="#1c1917"/></g>'
    for s in (1,-1):
        o+=f'<g transform="translate({c} 0) scale({s} 1)"><g transform="translate(-170 36) scale(1.030)">{kogut()}</g>'
        for x,y,a,k in ((-60,136,-28,CZ),(-50,128,-62,CE),(-74,141,-12,CZ),(-48,142,-8,MI)): o+=lis(x,y,a+180,20,k,5.5)
        o+=kwiat(-158,24,12,(CE,MI,CZ))+'</g>'
    o+=kwiat(c,72,64,(CZ,),16)+f'<circle cx="{c}" cy="72" r="50" fill="{CE}" filter="url(#zpp)"/><circle cx="{c}" cy="72" r="45" fill="{MI}"/>'+''.join(f'<path d="M0 -44l4 6l-4 4l-4 -4z" transform="translate({c} 72) rotate({i*15})" fill="{CZ}"/>' for i in range(24))+f'<circle cx="{c}" cy="72" r="35" fill="{KR}" filter="url(#zpp)"/>'
    o+=T(c,86,'30','os',38,CZ,700,'middle')+T(c,100,'środa','cp',10.5,CE,700,'middle')
    zab=''.join(f'<path d="M{i*18.5+.5:.1f} 0h18.500v5q-9.250 13 -18.500 0z" fill="{CZ}"/><circle cx="{i*18.5+9.75:.1f}" cy="5.500" r="2.200" fill="{MI if i%2 else CE}"/>' for i in range(20))
    return '<div class="z6">'+sv(370,14,f'<g filter="url(#zpp)">{zab}</g>')+sv(370,158,o)+strz(G)+inf('zc')+siatka()+sv(370,14,f'<g filter="url(#zpp)" transform="translate(0 14) scale(1 -1)">{zab}</g>')+'</div>'
# 7 haft krzyżykowy
CY={'3':('0111110','1100011','0000011','0000011','0011110','0000011','0000011','0000011','1100011','0111110'),'0':('0111110','1100011','1100011','1100011','1100011','1100011','1100011','1100011','1100011','0111110')}
kx=lambda L,k,g,x0=0,y0=0: f'<path d="{"".join(f"M{x0+i*g:.1f} {y0+j*g:.1f}l{g-.8:.1f} {g-.8:.1f}m0 -{g-.8:.1f}l-{g-.8:.1f} {g-.8:.1f}" for i,j in L)}" stroke="{k}" stroke-width="{g*.4:.2f}" stroke-linecap="round" fill="none"/>'
def roz(cx,cy):
    W=[];Z=[]
    for a in range(-8,9):
        for b in range(-8,9):
            u,v=sorted((abs(a),abs(b)),reverse=True)
            if 1<=v<=3 and u>v and u-v<=4: W.append((cx+a,cy+b))
    Z=[(cx+a,cy+b) for a,b in ((0,0),(4,4),(-4,4),(4,-4),(-4,-4),(5,5),(-5,5),(5,-5),(-5,-5))]
    return W,Z
def szlak(n,y=0):
    A=[(i,y+[0,1,2,3,2,1][i%6]) for i in range(n)]; B=[(i,y+[3,2,1,0,1,2][i%6]) for i in range(n)]
    return A,B,[(i,y+1+d) for i in range(n) if i%6 in(0,) for d in (0,1)]
def z7():
    g=3.7; n=96; o=''
    for y in (0,):
        A,B,C=szlak(n); o+=kx(A,CE,g,8,8)+kx(B,'#97401f',g,8,8)+kx(C,'#b98d45',g,8,8)
    for c in (14,81): W,Z=roz(c,19); o+=kx(W,CE,g,8,8)+kx(Z,'#b98d45',g,8,8)
    for c in (29,66):
        S=[(c,q) for q in range(12,28)]+[(c+s*q,24-q) for s in(1,-1) for q in range(1,5)]+[(c+s*q,18-q) for s in(1,-1) for q in range(1,4)]; K=[(c+a,10+b) for a in(-1,0,1) for b in(-1,0,1) if abs(a)+abs(b)<2]+[(c+s*5,18+d) for s in(1,-1) for d in(0,1)]+[(c+s*4,13+d) for s in(1,-1) for d in(0,1)]
        o+=kx(S,'#5f4a2c',g,8,8)+kx(K,'#c98a2c',g,8,8)
    for q,z in enumerate('30'):
        o+=kx([(i,j) for j,r in enumerate(CY[z]) for i,v in enumerate(r) if v=='1'],CZ,5.6,142+q*46,36)
    o+=T(185,111,'ŚRODA','os',14,'#8c1c1c',700,'middle')
    A,B,C=szlak(n); d=kx(A,CE,g,8,4)+kx(B,'#97401f',g,8,4)+kx(C,'#b98d45',g,8,4)
    return '<div class="z7">'+sv(370,122,o)+strz(G)+inf('zc')+siatka()+sv(370,24,d)+'</div>'
# 8 malowana skrzynia
def malw(x,y,r,a=CE,b='#c9573a'):
    return f'<g transform="translate({x} {y})">'+''.join(f'<ellipse cx="0" cy="-{r*.62:.1f}" rx="{r*.44:.1f}" ry="{r*.46:.1f}" transform="rotate({i*60})" fill="{a}"/><path d="M-{r*.26:.1f} -{r*.72:.1f}Q0 -{r*1.08:.1f} {r*.26:.1f} -{r*.72:.1f}" transform="rotate({i*60})" stroke="{KR}" stroke-width="{r*.1:.1f}" fill="none" stroke-linecap="round" opacity=".85"/>' for i in range(6))+f'<circle r="{r*.42:.1f}" fill="{MI}"/><circle r="{r*.2:.1f}" fill="#4a2010"/>'+''.join(f'<circle cx="{math.cos(i*.785)*r*.31:.1f}" cy="{math.sin(i*.785)*r*.31:.1f}" r="{r*.05:.1f}" fill="#4a2010"/>' for i in range(8))+'</g>'
def tulip(x,y,a,s=1): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 0C-12 -4 -11 -18 -8 -24L-3 -16L0 -26L3 -16L8 -24C11 -18 12 -4 0 0Z" fill="{MI}"/><path d="M0 -2C-5 -6 -4 -14 0 -20C4 -14 5 -6 0 -2Z" fill="{CE}"/><path d="M-7 -8Q-8 -14 -6 -19" stroke="{KR}" stroke-width="1.200" fill="none"/></g>'
def z8():
    c=185; o=''
    for s in (1,-1):
        q=f'<path d="M-46 74C-80 96 -112 92 -140 62M-70 87C-84 66 -92 48 -86 28M-112 85C-130 98 -148 98 -162 92M-140 62C-152 46 -160 38 -158 26" fill="none" stroke="#b9a26a" stroke-width="2.200" stroke-linecap="round"/>'
        for x,y,a in ((-60,82,200),(-78,74,150),(-88,55,200),(-90,44,-10),(-98,91,120),(-124,78,60),(-128,72,190),(-148,49,210),(-152,42,-10),(-134,95,215),(-60,82,110),(-104,92,250)): q+=lis(x,y,a,15,'#b9a26a',4)
        q+=malw(-116,58,21)+malw(-72,36,0.01)+tulip(-86,30,-8,1)+tulip(-158,28,-14,.95)+malw(-160,92,11,MI,KR)+malw(-88,100,9,KR)
        o+=f'<g transform="translate({c} 0) scale({s} 1)">{q}</g>'
    o+=f'<circle cx="{c}" cy="62" r="50" fill="#2c130b"/><circle cx="{c}" cy="62" r="47" fill="{MI}"/><circle cx="{c}" cy="62" r="42" fill="#efe3c6"/>'+''.join(f'<circle cx="{c+math.cos(i*math.pi/14)*44.5:.1f}" cy="{62+math.sin(i*math.pi/14)*44.5:.1f}" r="1.500" fill="{CE}"/>' for i in range(28))
    o+=f'<text x="{c}" y="74" text-anchor="middle" style="font:700 46px Old" fill="{CZ}">30</text>'+T(c,89,'ŚRODA','os',11.5,'#8c1c1c',700,'middle')
    return '<div class="z8">'+sv(350,118,f'<g transform="translate(-10 0)">{o}</g>')+'<div class="z8k">'+strz(G)+inf('zc')+siatka()+'</div></div>'
# 9 koło roku, rzeźbione w drewnie
MS=['STY','LUT','MAR','KWI','MAJ','CZE','LIP','SIE','WRZ','PAŹ','LIS','GRU']
def z9():
    c,y=185,122; o=f'<circle cx="{c}" cy="{y}" r="116" fill="url(#zdr)"/><circle cx="{c}" cy="{y}" r="116" fill="none" stroke="#3a2413" stroke-width="2.500"/><circle cx="{c}" cy="{y}" r="113.500" fill="none" stroke="#f0d6a2" stroke-width="1" opacity=".6"/>'
    ry=lambda d,w=2.4,k='#3a2413': f'<path d="{d}" fill="none" stroke="#f3dcae" stroke-width="{w}" opacity=".55" transform="translate(.9 1.100)"/><path d="{d}" fill="none" stroke="{k}" stroke-width="{w}"/>'
    p=lambda r,a: (c+math.sin(math.radians(a))*r,y-math.cos(math.radians(a))*r)
    ok=lambda r: f'M{c-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 -{2*r} 0'
    a1,a2=p(112,-15),p(112,15); b1,b2=p(86,15),p(86,-15)
    o+=f'<path d="M{a1[0]:.1f} {a1[1]:.1f}A112 112 0 0 1 {a2[0]:.1f} {a2[1]:.1f}L{b1[0]:.1f} {b1[1]:.1f}A86 86 0 0 0 {b2[0]:.1f} {b2[1]:.1f}Z" fill="#8c2a18"/>'
    o+=ry(ok(86),2.6)
    for i in range(12):
        q=p(86,i*30+15); r=p(112,i*30+15); o+=ry(f'M{q[0]:.1f} {q[1]:.1f}L{r[0]:.1f} {r[1]:.1f}',1.6)
        a=(i+1)*30; t=p(99,a); rot=a if a<=90 or a>=270 else a+180
        o+=f'<g transform="translate({t[0]:.1f} {t[1]:.1f}) rotate({rot})">'+T(0,5,MS[i],'os',14,'#f6ead0' if i==11 else '#2e1b0d',700,'middle')+'</g>'
    # rozeta sześcioramienna
    R=80
    for i in range(6):
        e=p(R,i*60); o+=f'<path d="M{c} {y}A{R} {R} 0 0 1 {e[0]:.1f} {e[1]:.1f}A{R} {R} 0 0 1 {c} {y}Z" fill="#5a3820"/><path d="M{c} {y}A{R} {R} 0 0 1 {e[0]:.1f} {e[1]:.1f}L{c} {y}Z" fill="#8a5f36"/><path d="M{c} {y}A{R} {R} 0 0 1 {e[0]:.1f} {e[1]:.1f}" stroke="#f3dcae" stroke-width="1" fill="none" opacity=".6"/>'
        m=p(66,i*60+30); o+=f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="6" fill="#5a3820"/><circle cx="{m[0]:.1f}" cy="{m[1]+1:.1f}" r="4" fill="#a87a48"/>'
    o+=f'<circle cx="{c}" cy="{y+1.5}" r="43" fill="#000" opacity=".35"/><circle cx="{c}" cy="{y}" r="42" fill="#efe0bb"/><circle cx="{c}" cy="{y}" r="38" fill="none" stroke="#8c2a18" stroke-width="1.600"/>'+''.join(f'<path d="M0 -41l2.200 4h-4.400z" transform="translate({c} {y}) rotate({i*15})" fill="#8c2a18"/>' for i in range(24))
    o+=f'<text x="{c}" y="{y+11}" text-anchor="middle" style="font:700 42px Old" fill="{CZ}">30</text>'+T(c,y+25,'ŚRODA','os',11,'#8c1c1c',700,'middle')
    # słońce po lewej, księżyc po prawej
    pro=''.join(f'<path d="M0 -15L2.800 -23L0 -26L-2.800 -23Z" transform="rotate({i*30})" fill="#3a2413"/>' for i in range(12))
    o+=f'<g transform="translate(36 40)">{pro}<circle r="13" fill="{MI}" stroke="#3a2413" stroke-width="2"/></g>'+T(36,84,'wschód','cp',11.5,'#2e1b0d',700,'middle')+T(36,101,'7:45','os',16,'#2e1b0d',700,'middle')
    o+=f'<g transform="translate(334 40)"><path d="M6 -19A19 19 0 1 0 14 13A16 16 0 0 1 6 -19Z" fill="#e6d2a0" stroke="#3a2413" stroke-width="2"/></g>'+T(334,84,'zachód','cp',11.5,'#2e1b0d',700,'middle')+T(334,101,'15:31','os',16,'#2e1b0d',700,'middle')
    for x in (30,340):
        o+=f'<g transform="translate({x} 206)">'+''.join(f'<path d="M0 0L4 -10L0 -20L-4 -10Z" transform="rotate({i*45})" fill="{"#5a3820" if i%2 else "#8c2a18"}"/>' for i in range(8))+'</g>'
    return '<div class="z9">'+sv(370,244,o)+'<div class="z9k">'+strz(G)+inf('zc',0)+siatka()+'</div></div>'
# 10 kilim
def z10():
    st=[(CE,14),(CZ,5),(MI,7),('#6b4426',12),(KR,3),(CE,9),(CZ,12),('#c98a2c',5),(CE,5),('#4a2a1a',14),(MI,3),(KR,6)]
    pas=lambda w: '' 
    o='';x=0;i=0
    while x<370: k,w=st[i%12]; o+=f'<rect x="{x}" y="10" width="{w+.4}" height="118" fill="{k}"/>'; x+=w; i+=1
    fr=''.join(f'<path d="M{3+j*7.3:.1f} 12q{(-1)**j} -6 {(-1)**(j//2)*1.5} -11" stroke="{("#b99a62","#8f6f42")[j%2]}" stroke-width="2.600" stroke-linecap="round"/>' for j in range(51))
    def romb(cx,cy,n,k,s=4.4): # schodkowy romb tkacki
        return ''.join(f'<rect x="{cx-(n-abs(j))*s-s/2:.1f}" y="{cy+j*s-s/2:.1f}" width="{(2*(n-abs(j))+1)*s:.1f}" height="{s+.3}" fill="{k}"/>' for j in range(-n,n+1))
    o+=f'<rect x="0" y="26" width="370" height="86" fill="#2a1712"/><rect x="0" y="29" width="370" height="3" fill="{MI}"/><rect x="0" y="106" width="370" height="3" fill="{MI}"/>'
    for cx in (30,86,284,340): o+=romb(cx,69,6,CE)+romb(cx,69,4,'#2a1712')+romb(cx,69,3,MI)+romb(cx,69,1,CE)
    for cx in (58,312): o+=''.join(romb(cx,q,2,'#e2d3ac',3.2) for q in (44,94))
    o+=romb(185,69,16,MI,4.4).replace('<rect','<rect clip-path="url(#zkl)"')+romb(185,69,14,'#8c1c1c').replace('<rect','<rect clip-path="url(#zkl)"')+f'<rect x="143" y="36" width="84" height="66" fill="{KR}"/>'
    o+=T(185,82,'30','os',44,CZ,700,'middle')+T(185,97,'środa','cp',11,'#8c1c1c',700,'middle')
    o+='<rect x="0" y="10" width="370" height="118" fill="url(#zsp)"/>'
    d='';x=0;i=0
    while x<370: k,w=st[i%12]; d+=f'<rect x="{x}" y="0" width="{w+.4}" height="16" fill="{k}"/>'; x+=w; i+=1
    return '<div class="z10">'+sv(370,128,'<clipPath id="zkl"><rect x="116" y="32" width="138" height="74"/></clipPath>'+fr+o)+'<div class="z10k">'+strz(G)+inf('zc')+siatka()+'</div>'+sv(370,28,d+'<rect width="370" height="16" fill="url(#zsp)"/>'+f'<g transform="translate(0 28) scale(1 -1)">{fr}</g>')+'</div>'
# 11 zakładowy z obrazkiem
def z11():
    o='<rect width="370" height="152" fill="#e6cf98"/>'+''.join(f'<path d="M185 118L{185+math.cos(math.radians(a))*330:.0f} {118-math.sin(math.radians(a))*330:.0f}L{185+math.cos(math.radians(a+6))*330:.0f} {118-math.sin(math.radians(a+6))*330:.0f}Z" fill="#dcae52" opacity=".7"/>' for a in range(3,180,12))
    o+='<path d="M133 129a52 52 0 0 1 104 0z" fill="#a3301c"/>'
    for x,h,w in ((62,96,13),(88,112,14),(116,86,12)): o+=f'<path d="M{x} 130L{x+2.5} {130-h}H{x+w-2.5}L{x+w} 130Z" fill="#4a2a1a"/><path d="M{x+2.8} {133-h}h{w-5.6}v6h-{w-5.4}z" fill="#efe3c6"/><path d="M{x+w/2} {128-h}c4 -12 18 -8 22 -16c8 -4 20 4 34 -4" stroke="#8a7a62" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>'
    o+='<path d="M20 130V104L44 92V104L68 92V104L92 92V104L116 92V104L140 92V130Z" fill="#2a1f18"/><path d="M150 130V88H216V130Z" fill="#6b3a22"/>'+''.join(f'<rect x="{156+i*12}" y="{95+j*12}" width="8" height="7" fill="#e6cf98"/>' for i in range(5) for j in range(3))+''.join(f'<rect x="{28+i*14}" y="112" width="9" height="9" fill="#dcae52"/>' for i in range(8))
    o+='<g stroke="#2a1f18" fill="none" stroke-width="2.600"><path d="M262 130V34M274 130V34M262 34H274M262 46l12 12l-12 12l12 12l-12 12l12 12l-12 12"/><path d="M226 38H346M226 38l36 -14h12l72 14M268 14V38" stroke-width="2.200"/><path d="M330 38V66" stroke-width="1.400"/></g><rect x="318" y="66" width="24" height="14" fill="#8c1c1c"/><path d="M296 130V96H352V130Z" fill="#4a2a1a"/><path d="M302 104h44M302 113h44M302 122h44" stroke="#dcae52" stroke-width="2"/>'
    o+='<rect y="129" width="370" height="23" fill="#1c1917"/>'+T(185,145,'KALENDARZ ZAKŁADOWY','os',13.5,'#f1e8d2',700,'middle')+'<rect width="370" height="152" fill="url(#zra)" opacity=".5"/>'
    li='<g filter="url(#c1)"><rect x="-4" y="2" width="378" height="13" rx="2" fill="url(#uchm)"/></g><path d="M0 4.500H370" stroke="#fff" opacity=".35"/><path d="M178 3a7 6 0 0 1 14 0" fill="none" stroke="#2a251f" stroke-width="2.400"/>'
    return sv(370,14,li)+'<div class="z11">'+sv(370,152,o).replace('overflow:visible','overflow:hidden')+'<div class="z11d"><b>30</b><div>środa<small>364. dzień roku</small></div>'+'<p>wschód <b>7:45</b><br>zachód <b>15:31</b></p></div>'+strz(G)+siatka()+inf('zd',0)+'</div>'+sv(370,10,'<rect x="-4" y="0" width="378" height="9" rx="2" fill="url(#uchm)"/>')
# 12 wieczny, z drewnianych kostek
def z12():
    o='<path d="M14 118H356L366 132H4Z" fill="#000" opacity=".3" filter="url(#roz)"/>'
    def kl(x,y,w,h,s,fs,k,g=9): # klocek z bokiem i wierzchem
        return f'<path d="M{x} {y}l{g} -{g}h{w}l-{g} {g}z" fill="#ecd3a0"/><path d="M{x+w} {y}l{g} -{g}v{h}l-{g} {g}z" fill="#8f6a3c"/>'+tlo(x,y,w,h,'t_dab','#e6c88f',2,op=.2)+f'<rect x="{x+.7}" y="{y+.7}" width="{w-1.4}" height="{h-1.4}" rx="2" fill="none" stroke="#fff3d2" opacity=".55"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="none" stroke="#5a3d1c" stroke-width=".7"/>'+T(x+w/2,y+h/2+fs*.37,s,'os',fs,k,700,'middle')
    o+='<path d="M10 104l12 -12H360l-12 12z" fill="#5a2a18"/><path d="M348 104l12 -12v18l-12 14z" fill="#2e130a"/>'
    o+=kl(200,20,138,33,'ŚRODA',21,'#8c1c1c')+kl(200,62,138,36,'GRUDZIEŃ',20,CZ)+kl(108,24,76,74,'0',62,CZ,11)+kl(24,24,76,74,'3',62,CZ,11)
    o+=tlo(10,98,338,27,'t_dabz','#6b3420',2)+'<path d="M10 99H348" stroke="#f0c9a0" opacity=".5"/>'+T(179,116,'364. dzień roku','cp',12,'#f1e0be',700,'middle')
    return sv(370,134,o)+inf('zp')+'<div class="qpap z12">'+strz(G)+siatka()+'</div>'
# 13 kieszonkowy
def z13():
    o='<rect width="370" height="124" fill="#efe3c6"/><path d="M0 0H150L118 124H0Z" fill="#8c1c1c"/><path d="M150 0h10L128 124h-10z" fill="#1c1917"/>'
    o+='<g transform="translate(66 66)"><path d="M-26 -34l-12 12M26 -34l12 12" stroke="#1c1917" stroke-width="9" stroke-linecap="round"/><path d="M-22 30l-9 13M22 30l9 13" stroke="#1c1917" stroke-width="6" stroke-linecap="round"/><circle r="39" fill="#1c1917"/><circle r="32" fill="#f1e8d2"/>'+''.join(f'<path d="M0 -29V-{23 if i%3 else 19}" transform="rotate({i*30})" stroke="#1c1917" stroke-width="{2 if i%3 else 3.6}"/>' for i in range(12))+'<path d="M0 0L-13 -11M0 0L4 -21" stroke="#1c1917" stroke-width="4" stroke-linecap="round"/><circle r="4" fill="#8c1c1c"/></g>'
    o+=T(260,30,'SZANUJ CZAS','os',19,'#8c1c1c',700,'middle')+T(260,47,'swój i cudzy','cp',12.5,CZ,700,'middle')+'<path d="M168 56H352" stroke="#1c1917" stroke-width="1.500"/>'+T(172,108,'30','os',52,CZ,700)+T(236,82,'ŚRODA','os',19,'#8c1c1c',700)+T(236,99,'364. dzień roku','cp',11,CZ)
    bl='<path d="M-10 124L120 0H190L60 124Z" fill="#fff" opacity=".13"/><path d="M250 124L370 10V60L302 124Z" fill="#fff" opacity=".1"/>'
    return '<div class="z13">'+sv(370,124,o+bl)+'</div><div class="z13 z13b">'+strz(G)+siatka()+inf('zd')+'</div>'
# 14 biurkowy na kółkach
def z14():
    o='<g filter="url(#c2)"><path d="M10 14Q10 6 18 6H352Q360 6 360 14L368 142Q368 152 358 152H12Q2 152 2 142Z" fill="#25201c"/></g><path d="M10 14Q10 6 18 6H352Q360 6 360 14L368 142Q368 152 358 152H12Q2 152 2 142Z" fill="url(#swc)"/><path d="M18 8H352" stroke="#fff" opacity=".28"/>'
    for i in range(4,-1,-1): o+=f'<rect x="{16-i}" y="{16+i*1.3:.1f}" width="164" height="122" rx="2" fill="{"#f4eddb" if i==0 else "#d9cdb2"}" stroke="#a89f88" stroke-width=".6"/><rect x="{190+i}" y="{16+i*1.3:.1f}" width="164" height="122" rx="2" fill="{"#f4eddb" if i==0 else "#d9cdb2"}" stroke="#a89f88" stroke-width=".6"/>'
    o+=T(94,36,'GRUDZIEŃ','os',14,CZ,700,'middle')+'<path d="M28 43H158" stroke="#1c1917" stroke-width="1.200"/>'+T(94,103,'30','os',62,'#8c1c1c',700,'middle')+T(94,125,'ŚRODA','os',16,CZ,700,'middle')
    for i,(a,b) in enumerate((('wezwania','1, Dentysta'),('święto','Nowy Rok'),('za','2 dni'),('wschód','7:45'),('zachód','15:31'),('dzień','364.'))):
        yy=33+i*19; o+=f'<path d="M206 {yy+4.5}H346" stroke="#cbbd9c"/>'+T(208,yy,a,'cp',11,'#5f5240')+T(345,yy,b,'cp',11.5,CZ,700,'end')
    for yy in (44,108):
        for x in (174,196): o+=f'<ellipse cx="{x}" cy="{yy}" rx="4" ry="3.400" fill="#2a251f"/>'
        o+=f'<path d="M174 {yy}C174 {yy-17} 196 {yy-17} 196 {yy}" fill="none" stroke="#2a251f" stroke-width="6.500"/><path d="M174 {yy}C174 {yy-17} 196 {yy-17} 196 {yy}" fill="none" stroke="#b9b1a2" stroke-width="4.600"/><path d="M175.500 {yy-3}C177 {yy-14} 193 {yy-14} 194.500 {yy-3}" fill="none" stroke="#fff" stroke-width="1.200" opacity=".8"/>'
    return sv(370,154,o)+'<div class="qpap z14">'+strz(G)+siatka()+'</div>'
# 15 terminarz ze skaju
RZ='I II III IV V VI VII VIII IX X XI XII'.split()
def z15():
    zk='<div class="z15z">'+''.join(f'<i class="{"zak" if i==11 else ""}">{r}</i>' for i,r in enumerate(RZ))+'</div>'
    return '<div class="z15"><div class="z15s"><div class="z15g"><b>30</b><div>środa<small>364. dzień roku</small></div><p>wschód <b>7:45</b><br>zachód <b>15:31</b></p></div>'+strz(G)+siatka()+'<div class="z15l"><p><span>Wezwania dziś</span><b>1, Dentysta</b></p><p><span>Najbliższe święto</span><b>Nowy Rok, 2 dni</b></p></div>'+zk+'</div><div class="z15w"></div></div>'
CZ2='''.zin{display:grid;grid-template-columns:1fr 1fr}.zin p{padding:4px 8px 5px;text-align:center}.zin small{display:block;color:#5f5240}.zin b{font-size:13px;letter-spacing:-.3px;white-space:nowrap}
.zc{margin:0 7px 5px;border:solid #8a6a44;border-width:1px 0}.zc p:nth-child(even){border-left:1px solid #8a6a44}.zc p:nth-child(n+3){border-top:1px solid #cbb68c}
.zc .zr{grid-column:1/-1;border-left:0!important;border-top:1px solid #cbb68c;font-size:11.500px;color:#5f5240;padding:2px 0 1px}.zd{background:#e2d6bb;border-top:1px solid #a89f88}.zd p:nth-child(even){border-left:1px solid #a89f88}.zd p:nth-child(n+3){border-top:1px solid #a89f88}
.zp{background:#f1e8d2;border:1px solid #a89f88;margin-top:7px}.zp p:nth-child(even){border-left:1px solid #cbbd9c}.zp p:nth-child(n+3){border-top:1px solid #cbbd9c}
.z6,.z7,.z8k,.z9k,.z10k{color:#1c1917}.z6 .qms,.z7 .qms,.z8k .qms,.z9k .qms{background:none;color:#1c1917}.z6 .qms b,.z7 .qms b,.z8k .qms b,.z9k .qms b{font:700 23px/30px Old;text-transform:none;letter-spacing:0}.z6 .qd em,.z7 .qd em,.z8k .qd em,.z9k .qd em{font:700 16px/18px Old}.z6 .qgr>b,.z7 .qgr>b,.z8k .qgr>b,.z9k .qgr>b{font:700 14px/24px Old;text-transform:none}
.z6{background:url(papier.png) 0 0/300px,#f1e6cb;background-blend-mode:multiply;box-shadow:0 2px 5px rgba(50,35,15,.4)}
.z7{background:url(juta.png) 0 0/220px,#e6d9b8;background-blend-mode:soft-light;box-shadow:0 2px 5px rgba(50,35,15,.45);outline:1px dashed #9c8456;outline-offset:-4px}.z7 .qgr>b{border-bottom:2px dashed #97401f}.z7 .qd{border-right:1px dashed #a5834f;border-bottom:1px dashed #a5834f}.z7 .zc{border-style:dashed;border-color:#97401f}
.z8{background:url(dr_dabz.png) 0 0/400px,#7a3a24;background-blend-mode:multiply;padding:10px;border-radius:4px;box-shadow:0 3px 6px rgba(40,20,8,.55),inset 0 0 0 3px #2c130b,inset 0 0 0 5px #d9a03c}.z8k{background:url(papier.png) 0 0/300px,#f1e6cb;background-blend-mode:multiply;box-shadow:0 0 0 2px #2c130b,0 0 0 4px #d9a03c;margin:6px 4px 4px}
.z9{background:url(sosna.png) 0 0/420px,#d0a468;background-blend-mode:multiply;border-radius:4px;box-shadow:0 3px 6px rgba(40,20,8,.5),inset 0 0 0 1px #6b4426;padding:0 0 9px}.z9k{background:url(papier.png) 0 0/300px,#f1e6cb;background-blend-mode:multiply;margin:4px 9px 0;box-shadow:0 1px 3px rgba(40,20,8,.6)}
.z10k{background:#efe4c8;background-image:repeating-linear-gradient(0deg,rgba(90,60,25,.09) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(90,60,25,.06) 0 1px,transparent 1px 3px)}.z10k .zc{margin-top:0}.z10 .qms{background:#2a1712}
.z8k .qd i,.z9k .qd i,.z15 .qd i{font-size:8.800px;letter-spacing:-.6px}
.z11{background:#f4eddb;box-shadow:0 3px 6px rgba(50,35,15,.4)}.z11d,.z15g{display:flex;align-items:center;gap:11px;padding:6px 13px 7px}.z11d>b,.z15g>b{font:700 52px/54px Oswald;color:#8c1c1c}.z11d div,.z15g div{font:500 20px/24px Oswald;flex:1}.z11d small,.z15g small{display:block;font:400 11.500px/15px Courier;color:#5f5240}.z11d p,.z15g p{text-align:right;font-size:13px;line-height:20px}
.z12{margin-top:9px}.z14{margin-top:9px}.z12 .qms{background:#6b3420}.z14 .qms{background:#1c1917}
.z13{border-radius:15px;overflow:hidden;background:#f4eddb;box-shadow:0 2px 5px rgba(50,35,15,.45),inset 0 0 0 1px #1c1917;border:1px solid #6d6455}.z13b{margin-top:10px;position:relative}.z13b .qms{background:none;color:#8c1c1c;border-bottom:2px solid #1c1917;margin:3px 10px 0}.z13b:after{content:"";position:absolute;inset:0;z-index:0;background:linear-gradient(118deg,transparent 0 18%,rgba(255,255,255,.7) 18% 33%,transparent 33% 60%,rgba(255,255,255,.55) 60% 68%,transparent 68%);pointer-events:none}.z13b>*{position:relative;z-index:1}.z13b .zd{background:rgba(214,196,150,.45)}.z13b .qd{border-color:transparent}.z13b .qgr{padding:0 10px 6px}
.z15{background:#6a1a18;background-image:radial-gradient(rgba(0,0,0,.22) 18%,transparent 24%),radial-gradient(rgba(255,255,255,.07) 18%,transparent 24%);background-size:4px 4px;background-position:0 0,2px 2px;border-radius:9px;padding:10px 26px 12px 10px;position:relative;box-shadow:0 3px 7px rgba(40,15,8,.55),inset 0 1px 0 rgba(255,255,255,.25)}.z15:before{content:"";position:absolute;inset:4px;border:1px dashed #d8b98a;border-radius:6px;opacity:.6}.z15s{background:#f4eddb;position:relative;box-shadow:1px 1px 0 #d9cdb2,2px 2px 0 #f4eddb,3px 3px 0 #cbbd9c,4px 4px 3px rgba(0,0,0,.4)}.z15 .qms{background:none;color:#1c1917;border:solid #8c1c1c;border-width:2px 0 1px;margin:0 8px}.z15 .qgr{padding-bottom:6px}.z15 .qd i{font-size:8.400px}.z15z{position:absolute;left:100%;top:8px;bottom:8px;display:flex;flex-direction:column;gap:2px}.z15z i{flex:1;width:19px;background:#e2d6bb;font:700 10px Oswald;font-style:normal!important;display:flex;align-items:center;justify-content:center;border-radius:0 4px 4px 0;color:#3a2c18;box-shadow:1px 1px 2px rgba(0,0,0,.45)}.z15z .zak{background:#a3301c;color:#f4ecd8;width:22px}.z15l{padding:2px 12px 9px}.z15l p{display:flex;justify-content:space-between;border-bottom:1px solid #cbbd9c;padding:4px 0 2px;font-size:12.500px}.z15l span{color:#5f5240}
.z15w{position:absolute;left:52px;bottom:-9px;width:11px;height:20px;background:#d9a03c;clip-path:polygon(0 0,100% 0,100% 100%,50% 78%,0 100%);z-index:2}'''
DZ2='<svg style="position:absolute;width:0;height:0"><defs><filter id="zpp" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx=".6" dy="1.200" stdDeviation=".7" flood-color="#2a1c0c" flood-opacity=".5"/></filter><pattern id="zdr" width="420" height="420" patternUnits="userSpaceOnUse"><rect width="420" height="420" fill="#c99a5c"/><image href="sosna.png" width="420" height="420" preserveAspectRatio="none" style="mix-blend-mode:multiply"/></pattern><pattern id="zsp" width="4" height="3" patternUnits="userSpaceOnUse"><path d="M0 .5H4" stroke="#000" stroke-width="1" opacity=".2"/><path d="M0 2H4" stroke="#fff" stroke-width=".6" opacity=".1"/><path d="M.5 0V3" stroke="#000" stroke-width=".7" opacity=".13"/></pattern><pattern id="zra" width="4" height="4" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".6" fill="#3a2413" opacity=".45"/></pattern></defs></svg>'
A=[('6','Wycinanka łowicka','koguty i kwiaty jak z warstw papieru',z6),('7','Haft krzyżykowy','na lnie, do pary z zeszytem na przepisy',z7),('8','Malowana skrzynia','kwiaty malowane na starym drewnie',z8),('9','Słowiańskie koło roku','rozeta rzeźbiona w drewnie, wokół 12 miesięcy',z9),('10','Kilim','tkany pasiak z frędzlami',z10)]
B=[('11','Zakładowy z obrazkiem','ścienny, taki jak wisiał w biurze',z11),('12','Wieczny z kostek','drewniane klocki na biurko',z12),('13','Kieszonkowy','foliowany kartonik z hasłem, jak do portfela',z13),('14','Biurkowy na kółkach','kartki przekładane na metalowych kółkach',z14),('15','Terminarz ze skaju','bordowa okładka, z boku zakładki miesięcy',z15)]
if __name__=='__main__':
    X=A if sys.argv[1]=='a' else B
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}{CK}{CZ2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px;margin-bottom:9px}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DZ}{DZ2}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar">{f()}</div></div>' for k,n,o,f in X)+'</div>')
