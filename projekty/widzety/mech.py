import math
from bud2 import P,pole,kreski,liczby,reka,CSS,CSSB,C2,D3,G12
def T(x,y,s,k='cp',fs=12,kol='#1f1b18',w=400,a='start',ex=''): return f'<text class="{k}" x="{x}" y="{y}" style="font-size:{fs}px;font-weight:{w};{"letter-spacing:.6px;" if k=="os" else ""}" text-anchor="{a}" fill="{kol}" {ex}>{s}</text>'
def C(x,y,s,fs,kol,ex=''): return f'<text x="{x}" y="{y}" style="font:700 {fs}px RO" text-anchor="middle" fill="{kol}" {ex}>{s}</text>'
def okno(x,y,w,h,s,fs,on,kol='#f6efdc',pod=''):
    return f'<rect x="{x-1.5}" y="{y-1.5}" width="{w+3}" height="{h+3}" rx="4.500" fill="url(#mos)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#14100d"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#cien)"/>'+C(x+w/2,y+h/2+fs*.36,s,fs,kol if on else '#94897a')+f'<path d="M{x+2} {y+1}H{x+w*.62}L{x+w*.45} {y+h*.5}H{x+2}Z" fill="#fff" opacity=".07"/>'
def kartka(x,y,w,h,rot=0,wn=''): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})" ><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="url(#pap)" filter="url(#c2)"/>{wn}</g>'
def tarcza(cx,cy,R,al=270,tlo='url(#tm)',kol='#241c14',num=12,sub=True):
    g,m=(20%12+50/60)*30,300
    o=f'<g transform="translate({cx} {cy})"><circle r="{R}" fill="{tlo}"/>{kreski(R,kol,5,2.5)}{liczby(R*.73,kol,num,G12)}'
    w=f'<path d="M-1.100 4V-{R*.42:.1f}L-3.200 -{R*.47:.1f}L0 -{R*.57:.1f}L3.200 -{R*.47:.1f}L1.100 -{R*.42:.1f}V4Z" transform="rotate({al})" fill="#b02418"/>'
    # wskazówki z okienkiem jak w starych budzikach
    def wh(k,d,s): return f'<g transform="rotate({k})"><path d="M-{s*.5} 8L-{s*.42} -{d*.55:.1f}L-{s} -{d*.7:.1f}L0 -{d}L{s} -{d*.7:.1f}L{s*.42} -{d*.55:.1f}L{s*.5} 8Z" fill="{kol}"/><path d="M0 -{d*.62:.1f}L-{s*.45} -{d*.71:.1f}L0 -{d*.9:.1f}L{s*.45} -{d*.71:.1f}Z" fill="#b9d08a"/></g>'
    o+=f'<g filter="url(#c1)">{w}{wh(g,R*.52,3.6)}{wh(m,R*.78,3)}</g><path d="M0 {R*.2:.1f}V-{R*.8:.1f}" transform="rotate(200)" stroke="{kol}" stroke-width=".9"/><circle r="{R*.07:.1f}" fill="url(#mos)" stroke="{kol}" stroke-width=".6"/>'
    return o+f'<circle r="{R}" fill="url(#szk)"/><circle r="{R}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="2"/></g>'
# --- nakręcane budziki
def n1(r):
    cx,cy=82,102; o=''
    for s in (-1,1): o+=f'<path d="M{cx+s*34} {cy+48}L{cx+s*52} {cy+73}" stroke="url(#mos)" stroke-width="7" stroke-linecap="round"/><circle cx="{cx+s*52}" cy="{cy+72}" r="4.500" fill="#2a1a0c"/>'
    o+=f'<path d="M{cx-20} 30C{cx-20} -4 {cx+20} -4 {cx+20} 30" fill="none" stroke="#5c4216" stroke-width="6"/><path d="M{cx-20} 30C{cx-20} -4 {cx+20} -4 {cx+20} 30" fill="none" stroke="#e0bd6a" stroke-width="2.500"/>'
    o+=f'<path d="M{cx} 46V22" stroke="#3a2a10" stroke-width="3"/><rect x="{cx-8}" y="15" width="16" height="9" rx="3" fill="url(#mos)" stroke="#3a2a10" stroke-width=".7"/>'
    for s in (-1,1): o+=f'<g transform="translate({cx+s*37} 41) rotate({s*32})"><path d="M0 0V12" stroke="#3a2a10" stroke-width="4"/><path d="M-25 2C-25 -29 25 -29 25 2Z" fill="url(#dzw)" stroke="#5c4216" stroke-width=".8"/><path d="M-25 2H25" stroke="#4a3410" stroke-width="2.500"/><path d="M-15 -8C-13 -17 -6 -20 0 -20" stroke="#fff6d8" stroke-width="2.500" fill="none" opacity=".75" stroke-linecap="round"/><circle cy="-22" r="3" fill="url(#mos)" stroke="#5c4216" stroke-width=".6"/></g>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="62" fill="url(#wisn)" filter="url(#c2)"/><circle cx="{cx}" cy="{cy}" r="54.500" fill="url(#mos)"/><circle cx="{cx}" cy="{cy}" r="51.500" fill="#2a1c0a"/><path d="M{cx-52} {cy-22}A57 57 0 0 1 {cx-20} {cy-54}" stroke="#fff" stroke-width="3" opacity=".35" fill="none" stroke-linecap="round"/>'+tarcza(cx,cy,50,num=12.5)
    k=f'<circle cx="207" cy="33" r="5" fill="#2a1a0c"/><circle cx="207" cy="33" r="5" fill="none" stroke="url(#mos)" stroke-width="2.500"/>'
    k+=okno(163,45,88,34,'24:55' if r else '30:00',28,r)
    k+=T(207,96,'zostało' if r else 'nastawiony','os',9.5,'#7a6a50',500,'middle')+(T(207,117,'Spacer','cp',15,w=700,a='middle')+T(207,132,'potem 21:00','cp',11,'#6d5c44',a='middle') if r else T(207,115,'Czytam','cp',14,w=700,a='middle')+T(207,130,'książkę 21:00','cp',11.5,'#3a3022',a='middle'))+T(207,153,'1 z 3','os',14,'#8c1c1c',700,'middle')
    return o+f'<path d="M{cx+19} 14C150 6 190 8 207 33" stroke="#cbb68c" stroke-width="1.600" fill="none"/>'+kartka(156,22,102,140,1.5,k)
def n2(r):
    sz=lambda x,y,w,h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="none" stroke="#d9b98a" stroke-width="1.100" stroke-dasharray="4 2.800" opacity=".8"/>'
    o='<g filter="url(#c2)"><rect x="1" y="3" width="133" height="170" rx="11" fill="url(#skor)"/><rect x="132" y="3" width="129" height="170" rx="11" fill="url(#skor)"/></g><rect x="1" y="3" width="260" height="170" rx="11" filter="url(#skora)" opacity=".55" fill="#6b3a1e"/><rect x="1" y="3" width="260" height="170" rx="11" fill="url(#polsk)"/><rect x="127" y="3" width="10" height="170" fill="url(#zaw)"/>'+sz(6,8,119,160)+sz(139,8,117,160)
    for y in (30,146): o+=f'<rect x="126" y="{y-9}" width="12" height="18" rx="2" fill="url(#mos)" stroke="#4a3410" stroke-width=".6"/><path d="M132 {y-9}V{y+9}" stroke="#4a3410" stroke-width=".8"/>'
    o+='<rect x="12" y="34" width="107" height="107" rx="17" fill="url(#mos)" filter="url(#c1)"/><rect x="15" y="37" width="101" height="101" rx="14" fill="#241a10"/>'+tarcza(65.5,87.5,48,num=12,tlo='url(#tz)',kol='#f3e6c4')
    o+=T(65.5,26,'P.R.L.','os',11,'#e0bd6a',700,'middle')+T(65.5,157,'17 kamieni','os',8.5,'#e0bd6a',500,'middle')
    o+='<rect x="146" y="15" width="103" height="146" rx="4" fill="url(#pap)"/><rect x="146" y="15" width="103" height="146" rx="4" fill="none" stroke="#000" stroke-opacity=".45" stroke-width="1.500"/>'
    for x,y,a in ((146,15,0),(249,15,90),(249,161,180),(146,161,270)): o+=f'<path d="M-1 -1H19L-1 19Z" transform="translate({x} {y}) rotate({a})" fill="url(#skor)" stroke="#2c1408" stroke-width=".8"/>'
    o+=T(197.5,34,'Dyscyplina','os',11.5,'#8c1c1c',700,'middle')+okno(154,42,87,34,'24:55' if r else '30:00',28,r)
    o+=(T(197.5,99,'Spacer','cp',15,w=700,a='middle')+T(197.5,113,'w toku','cp',11.5,'#6d5c44',a='middle')+T(197.5,129,'potem 21:00','cp',11,'#6d5c44',a='middle') if r else T(197.5,97,'Czytam','cp',14.5,w=700,a='middle')+T(197.5,112,'książkę','cp',14.5,w=700,a='middle')+T(197.5,128,'o 21:00','cp',11.5,'#6d5c44',a='middle'))
    return o+T(197.5,150,'1 z 3','os',14,'#3a2c1a',700,'middle')
def n3(r):
    cx,cy=70,96; o='<rect x="0" y="163" width="262" height="14" rx="2" fill="url(#drew)" filter="url(#c1)"/><path d="M0 164H262" stroke="#ffe0b0" stroke-opacity=".35"/><ellipse cx="70" cy="164" rx="52" ry="3" fill="#000" opacity=".45"/>'
    for s in (-1,1): o+=f'<path d="M{cx+s*28-5} {cy+50}H{cx+s*28+5}L{cx+s*36+2} 163H{cx+s*36-3}Z" fill="url(#mos)" stroke="#4a3410" stroke-width=".5"/>'
    o+=f'<rect x="{cx-4}" y="24" width="8" height="14" fill="#8a6a2a"/><rect x="{cx-11}" y="17" width="22" height="10" rx="4" fill="url(#mos)" stroke="#4a3410" stroke-width=".6"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="63" fill="url(#muszt)" filter="url(#c2)"/><circle cx="{cx}" cy="{cy}" r="55" fill="url(#chr)"/><circle cx="{cx}" cy="{cy}" r="52" fill="#241a10"/><path d="M{cx-54} {cy-22}A59 59 0 0 1 {cx-20} {cy-55}" stroke="#fff" stroke-width="3" opacity=".4" fill="none" stroke-linecap="round"/>'+tarcza(cx,cy,50.5,num=12.5)
    def ks(x,y,w,h,f,wn): return f'<g filter="url(#c1)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{f}"/></g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#grz)"/>'+''.join(f'<path d="M{q} {y}V{y+h}" stroke="#e0bd6a" stroke-width="1.300" opacity=".85"/>' for q in (x+6,x+w-6))+wn
    o+=ks(138,130,122,33,'#7c1c18',T(149,144.5,'Spacer' if r else 'Czytam książkę','os',13,'#f3e6c4',700)+T(149,157.5,'w toku' if r else 'o 21:00 • 30 min','cp',10.5,'#e9cfa2'))
    o+=ks(144,104,114,26,'#4d5a30',T(154,121,'21:00 Czytam…' if r else '23:50 Spacer','cp',11.5,'#f1ead0',700))
    o+=ks(140,80,112,24,'#8a5a1e',T(196,97,'1 z 3','os',13.5,'#fbeecb',700,'middle'))
    o+=ks(146,34,110,46,'#33241b','')+okno(157,40,88,34,'24:55' if r else '30:00',28,r)
    return o
# --- minutniki kuchenne
def karta(x,y,w,h,r,rot=0,gora=''):
    m=x+w/2
    k=gora+okno(x+7,y+11,w-14,34,'24:55' if r else '20:50',28 if w>95 else 26,1,'#ffb05a' if r else '#f6efdc')+T(m,y+58,'zostało' if r else 'jest godzina','os',9.5,'#7a6a50',500,'middle')
    k+=(T(m,y+78,'Spacer','cp',15,w=700,a='middle')+T(m,y+93,'potem 21:00','cp',11,'#6d5c44',a='middle') if r else T(m,y+76,'Czytam','cp',14,w=700,a='middle')+T(m,y+91,'książkę 21:00','cp',11.5 if w>98 else 10.5,'#3a3022',a='middle'))
    return kartka(x,y,w,h,rot,k+T(m,y+h-10,'1 z 3','os',14,'#8c1c1c',700,'middle'))
def k1(r):
    v=25 if r else 0; cx,cy=80,90
    o='<rect width="262" height="176" y="1" rx="12" fill="url(#lod)" filter="url(#c2)"/><rect x="3" y="4" width="256" height="170" rx="10" fill="none" stroke="#fff" stroke-opacity=".5"/><ellipse cx="84" cy="98" rx="74" ry="73" fill="#000" opacity=".28" filter="url(#roz)"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="74" fill="url(#chr)"/><circle cx="{cx}" cy="{cy}" r="69" fill="#8c1f1a"/><circle cx="{cx}" cy="{cy}" r="69" fill="url(#wyp)"/>'
    o+=f'<g transform="translate({cx} {cy})"><g transform="rotate({-v*6})"><circle r="59" fill="url(#tm)"/>{kreski(59,"#241c14",8,4)}'+''.join(f'<text transform="rotate({n*6}) translate(0 -38.500)" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="12.500" fill="#241c14">{n}</text>' for n in range(0,60,5))+'</g><circle r="59" fill="url(#szk)"/>'
    o+=f'<circle r="33" fill="#000" opacity=".35" cy="4" filter="url(#roz)"/><g transform="rotate({-v*6})"><circle r="31" fill="url(#czk)"/>{"".join(f"<path d=\'M0 -31V-27\' stroke=\'#000\' stroke-width=\'2\' opacity=\'.5\' transform=\'rotate({a})\'/>" for a in range(0,360,12))}<rect x="-8" y="-29" width="16" height="58" rx="7" fill="url(#uch)"/><rect x="-1.500" y="-27" width="3" height="16" rx="1.500" fill="#f3e6c4"/></g></g>'
    o+=f'<path d="M{cx-7} {cy-71}H{cx+7}L{cx} {cy-57}Z" fill="#f3e6c4" stroke="#241c14" stroke-width=".7"/>'
    mag='<circle cx="207" cy="22" r="8" fill="url(#czk)" filter="url(#c1)"/>'
    return o+karta(160,22,96,138,r,-1.5)+mag
def pas(cx,cy,rx,h,v,kol='#241c14',fs=13):
    o=''
    for n in range(0,60):
        th=((n-v+30)%60-30)*6
        if abs(th)>76: continue
        s,c=math.sin(math.radians(th)),math.cos(math.radians(th)); x=cx+rx*s; dy=5*c
        o+=f'<path d="M{x:.1f} {cy+dy+h-1:.1f}v-{6 if n%5==0 else 3.5}" stroke="{kol}" stroke-width="{(1.7 if n%5==0 else .8)*max(c,.4):.2f}"/>'
        if n%5==0: o+=f'<text transform="translate({x:.1f} {cy+dy+h-9:.1f}) scale({max(c,.25):.2f} 1)" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{kol}">{n}</text>'
    return o
def krata(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#efe6d0" filter="url(#c1)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="url(#krt)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="url(#wyp2)"/>'
def k2(r):
    v=25 if r else 0; cx=78
    o=krata(0,104,262,72)+'<ellipse cx="80" cy="164" rx="50" ry="7" fill="#000" opacity=".5" filter="url(#roz)"/>'
    o+=f'<path d="M{cx-62} 98C{cx-60} 146 {cx-34} 167 {cx} 167S{cx+60} 146 {cx+62} 98Z" fill="url(#jaj2)"/>'
    o+=f'<path d="M{cx-62} 97C{cx-58} 36 {cx-30} 5 {cx} 5S{cx+58} 36 {cx+62} 97Q{cx} 109 {cx-62} 97Z" fill="url(#jaj)"/>'
    o+=f'<path d="M{cx-62} 97Q{cx} 109 {cx+62} 97" stroke="#5a4326" stroke-width="2" fill="none"/><path d="M{cx-62} 99.500Q{cx} 111.500 {cx+62} 99.500" stroke="#fff" stroke-width="1" fill="none" opacity=".7"/>'+pas(cx,72,60,25,v)
    o+=f'<path d="M{cx-37} 58C{cx-34} 36 {cx-22} 20 {cx-10} 15" stroke="#fff" stroke-width="7" opacity=".75" fill="none" stroke-linecap="round"/><path d="M{cx-7} 121H{cx+7}L{cx} 107Z" fill="#a82a1e"/>'+T(cx,136,'minut','os',9.5,'#6d5230',500,'middle')
    return o+karta(156,14,100,142,r,1.5)
def k3(r):
    v=25 if r else 0; cx,b=80,98
    o='<path d="M14 4H248Q261 4 261 17V160Q261 173 248 173H14Q1 173 1 160V17Q1 4 14 4Z" fill="url(#deska)" filter="url(#c2)"/><path d="M8 7Q10 5 14 5H248Q254 5 258 10" fill="none" stroke="#ffe6b8" stroke-opacity=".5"/>'
    o+=''.join(f'<path d="M{x} {y}l{d} {d*.18:.1f}" stroke="#3a2210" stroke-width=".8" opacity=".35"/>' for x,y,d in ((20,24,40),(96,160,46),(120,20,30),(14,140,30),(60,16,24)))
    o+='<ellipse cx="82" cy="154" rx="62" ry="9" fill="#000" opacity=".5" filter="url(#roz)"/>'
    o+=f'<path d="M{cx-70} {b}C{cx-68} 138 {cx-40} 156 {cx} 155S{cx+68} 138 {cx+70} {b}Z" fill="url(#pom2)"/>'
    o+=f'<path d="M{cx-70} {b-1}C{cx-74} 52 {cx-48} 30 {cx-22} 32C{cx-10} 33 {cx-6} 37 {cx} 37S{cx+10} 33 {cx+22} 32C{cx+48} 30 {cx+74} 52 {cx+70} {b-1}Q{cx} {b+12} {cx-70} {b-1}Z" fill="url(#pom)"/>'
    o+=f'<path d="M{cx-30} 36C{cx-46} 52 {cx-48} 66 {cx-46} 76M{cx+30} 36C{cx+46} 52 {cx+48} 66 {cx+46} 76" stroke="#5e0f0a" stroke-width="3" opacity=".25" fill="none"/>'
    o+=f'<path d="M{cx-70} {b-1}Q{cx} {b+12} {cx+70} {b-1}" stroke="#3a0805" stroke-width="2" fill="none"/>'+pas(cx,72,68,26,v,'#fff3dc',13.5)
    o+=f'<path d="M{cx-57} 72C{cx-55} 54 {cx-44} 43 {cx-32} 40" stroke="#fff" stroke-width="6" opacity=".6" fill="none" stroke-linecap="round"/>'
    o+=f'<g filter="url(#c1)">'+''.join(f'<path d="M0 0C6 -7 20 -8 {l} {q}C18 5 7 6 0 0Z" transform="translate({cx} 37) rotate({a}) scale(1 .8)" fill="url(#lis)"/>' for a,l,q in ((8,36,4),(48,28,6),(100,22,4),(150,28,-2),(178,36,-5),(235,18,0),(305,18,0)))+f'<path d="M{cx-4} 38C{cx-4} 26 {cx-1} 18 {cx+8} 12L{cx+13} 17C{cx+6} 22 {cx+5} 30 {cx+5} 38Z" fill="#59692f"/></g>'
    o+=f'<path d="M{cx-7} {b+22}H{cx+7}L{cx} {b+8}Z" fill="#f3e6c4"/>'+T(cx,b+38,'minut','os',9.5,'#f0c9a8',500,'middle')
    return o+karta(158,20,96,140,r)
def k4(r):
    v=25 if r else 0; X,Y=131,122; kat=lambda n:-78+n*2.6
    o='<path d="M30 172L22 176H50L46 172ZM216 172L212 176H240L232 172Z" fill="#241a10"/><path d="M10 172Q2 172 3 162L12 74C18 26 66 3 131 3S244 26 250 74L259 162Q260 172 252 172Z" fill="url(#pist)" filter="url(#c2)"/><path d="M17 74C24 32 68 9 131 9S238 32 245 74" fill="none" stroke="#fff" stroke-width="2.500" opacity=".5"/>'
    lx,ly=P(kat(0)-7,101); px,py=P(kat(60)+7,101); a,b_=P(kat(0)-7,58); c,d=P(kat(60)+7,58)
    sc=lambda R1,R2,f: (lambda q:f'<path d="M{X+q[0][0]:.1f} {Y+q[0][1]:.1f}A{R1} {R1} 0 0 1 {X+q[1][0]:.1f} {Y+q[1][1]:.1f}L{X+q[2][0]:.1f} {Y+q[2][1]:.1f}A{R2} {R2} 0 0 0 {X+q[3][0]:.1f} {Y+q[3][1]:.1f}Z" {f}/>')((P(kat(0)-7,R1),P(kat(60)+7,R1),P(kat(60)+7,R2),P(kat(0)-7,R2)))
    o+=sc(105,55,'fill="url(#chr)" stroke="#3a3020" stroke-width=".6"')+sc(102,58,'fill="#f4e4b8"')+sc(102,58,'fill="url(#cien2)"')
    if r:
        p=[P(kat(0),66),P(kat(v),66)]; o+=f'<path d="M{X+p[0][0]:.1f} {Y+p[0][1]:.1f}A66 66 0 0 1 {X+p[1][0]:.1f} {Y+p[1][1]:.1f}" stroke="#a82a1e" stroke-width="7" fill="none"/>'
    for n in range(0,61): 
        o+=f'<path d="M0 -99V-{91 if n%5==0 else 95}" transform="translate({X} {Y}) rotate({kat(n)})" stroke="#241c14" stroke-width="{1.7 if n%5==0 else .7}"/>'
        if n%5==0: q=P(kat(n),81.5); o+=f'<text x="{X+q[0]:.1f}" y="{Y+q[1]+4.6:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="13" fill="#241c14">{n}</text>'
    o+=f'<path d="M-3.500 -52L-1 -97H1L3.500 -52Z" transform="translate({X} {Y}) rotate({kat(v)})" fill="#8c1c1c" filter="url(#c1)"/>'
    o+=okno(83,79,96,40,'24:55' if r else '20:50',34,1,'#ffb05a' if r else '#f6efdc')
    for s in (-1,1): o+=f'<g transform="translate({131+s*96} 142)"><circle r="19" fill="#000" opacity=".35" cy="3" filter="url(#roz)"/><circle r="18" fill="url(#czk)"/><rect x="-4.500" y="-17" width="9" height="34" rx="4" fill="url(#uch)" transform="rotate({(kat(v)+20) if s<0 else 0})"/></g>'
    o+='<rect x="60" y="127" width="142" height="38" rx="4" fill="url(#pap)"/><rect x="60" y="127" width="142" height="38" rx="4" fill="none" stroke="#000" stroke-opacity=".35"/>'
    return o+T(68,142,'Spacer' if r else 'Czytam książkę','cp',11.5 if not r else 14,w=700)+T(68,157,'potem 21:00' if r else 'o 21:00','cp',11.5,'#6d5c44')+T(195,159,'1 z 3','os',13.5,'#8c1c1c',700,'end')
rg=lambda i,s,c='cx=".36" cy=".28" r=".8"': f'<radialGradient id="{i}" {c}>'+''.join(f'<stop offset="{o}" stop-color="{k}"/>' for o,k in s)+'</radialGradient>'
lg=lambda i,s,c='x1="0" y1="0" x2="0" y2="1"': f'<linearGradient id="{i}" {c}>'+''.join(f'<stop offset="{o}" stop-color="{k}"'+(f' stop-opacity="{q[0]}"' if q else '')+'/>' for o,k,*q in s)+'</linearGradient>'
DM='<svg style="position:absolute;width:0;height:0"><defs>'+rg('tm',((0,'#fffaea'),(.75,'#f5e9ca'),(1,'#d6c193')),'cx=".45" cy=".4" r=".62"')+rg('tz',((0,'#4a4034'),(1,'#1a1510')))+rg('wisn',((0,'#d2564a'),(.35,'#97241c'),(.8,'#5c100c'),(1,'#380806')))+rg('muszt',((0,'#f3d58a'),(.35,'#cf9a34'),(.8,'#8f6114'),(1,'#5c3c08')))+rg('dzw',((0,'#fff3c4'),(.3,'#deb858'),(.75,'#94702a'),(1,'#5a4012')),'cx=".35" cy=".25" r=".9"')+rg('czk',((0,'#5e534a'),(.5,'#2a231e'),(1,'#0f0c0a')))+rg('jaj',((0,'#fffdf2'),(.45,'#f3e4c0'),(.85,'#cfae78'),(1,'#a07e4a')),'cx=".35" cy=".35" r=".8"')+rg('jaj2',((0,'#e9d2a0'),(.6,'#c39f64'),(1,'#7d5c2e')),'cx=".38" cy=".1" r=".95"')+rg('pom',((0,'#f0674a'),(.4,'#c92f1c'),(.85,'#8a150c'),(1,'#5e0c07')),'cx=".34" cy=".3" r=".8"')+rg('pom2',((0,'#c22c1a'),(.6,'#8a160d'),(1,'#470805')),'cx=".38" cy=".05" r=".95"')+rg('lis',((0,'#8fa050'),(1,'#46561f')))+rg('szk',((0,'#fff'),(1,'#fff')),'cx=".5" cy=".5"').replace('stop-color="#fff"/><stop offset="1" stop-color="#fff"','stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#3a2408" stop-opacity=".16"')
DM+=lg('mos',((0,'#f3dc9a'),(.45,'#b98f3e'),(.55,'#8f6a26'),(1,'#d4ae5c')),'x1="0" y1="0" x2="1" y2="1"')+lg('chr',((0,'#f4f0e6'),(.4,'#a39c8e'),(.55,'#6e675b'),(1,'#d6d0c2')),'x1="0" y1="0" x2="1" y2="1"')+lg('cien',((0,'#000',.6),(.35,'#000',0)))+lg('cien2',((0,'#5a3c10',.35),(.5,'#5a3c10',0)))+lg('uch',((0,'#75685c'),(.5,'#3a312a'),(1,'#15110e')),'x1="0" y1="0" x2="1" y2="0"')+lg('polsk',((0,'#ffe0b8',.22),(.3,'#ffe0b8',0),(1,'#000',.35)))+lg('zaw',((0,'#000',.1),(.5,'#000',.65),(1,'#000',.1)),'x1="0" y1="0" x2="1" y2="0"')+lg('skor',((0,'#8a4e2a'),(1,'#5a2c14')))+lg('drew',((0,'#8a5c34'),(1,'#4a2c14')))+lg('grz',((0,'#fff',.25),(.25,'#fff',.02),(.8,'#000',.1),(1,'#000',.45)))+lg('lod',((0,'#f6eed8'),(.6,'#e6d9b8'),(1,'#c9b88e')))+lg('pist',((0,'#c3cb94'),(.45,'#97a366'),(1,'#5d6a38')))+lg('deska',((0,'#c99a5e'),(.5,'#b58248'),(1,'#93622e')))+lg('wyp',((0,'#fff',.35),(.4,'#fff',0),(1,'#000',.45)),'x1="0" y1="0" x2="1" y2="1"')+lg('wyp2',((0,'#000',0),(1,'#3a2408',.35)))
DM+='<pattern id="pap" width="300" height="300" patternUnits="userSpaceOnUse"><rect width="300" height="300" fill="#f1e8d2"/><image href="papier.png" width="300" height="300" preserveAspectRatio="xMidYMid slice" style="mix-blend-mode:multiply" opacity=".7"/></pattern><pattern id="krt" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M12 0H24V12H12ZM0 12H12V24H0Z" fill="#bd7f52"/><path d="M0 0H12V12H0Z" fill="#8a2416"/></pattern>'
DM+='<filter id="c1" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="0" dy="1.200" stdDeviation="1" flood-opacity=".5"/></filter><filter id="c2" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="0" dy="2.500" stdDeviation="2.200" flood-opacity=".6"/></filter><filter id="roz" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3"/></filter><filter id="skora"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" result="n"/><feDiffuseLighting in="n" surfaceScale="1.300" lighting-color="#b07a50"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter></defs></svg>'
A=[('N1','Budzik z dzwonkami','wiśniowa emalia, mosiężne dzwonki, kartka na sznurku',n1),('N2','Budzik podróżny','rozkładane skórzane etui, w środku karteczka z nawykiem',n2),('N3','Budzik na półce','musztardowy, a nawyki są na grzbietach książek',n3)]
K=[('K1','Minutnik na lodówce','duże pokrętło, przy strzałce widać minuty do końca',k1),('K2','Minutnik jajko','skręca się w połowie, stoi na obrusie w kratę',k2),('K3','Minutnik pomidor','na desce do krojenia, minuty na obwodzie',k3),('K4','Minutnik stołowy','pistacjowy, wskazówka na łuku i największe cyfry',k4)]
ka=lambda L,s0:''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Minutnik stoi","Minutnik odlicza"][r]}</div><div class="pow"><svg class="mv" viewBox="0 0 262 178">{f(r)}</svg></div>' for r in (0,1))+'</div>' for k,n,o,f in L)
open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1456px;box-sizing:border-box}}.ark2 .fon{{width:344px;box-sizing:border-box}}.mv{{position:absolute;left:0;top:0;width:318px;height:216px;overflow:visible}}.tyt{{width:100%;font:700 26px Oswald;color:#231d17;text-align:center;letter-spacing:1px}}</style>{DM}<div class="ark2"><div class="tyt">Nakręcane budziki</div>{ka(A,0)}<div class="tyt">Minutniki kuchenne</div>{ka(K,0)}</div>')
