# Meldunek dnia: 4 pomysły (374x192): D1 kasownik, D2 gazetka ścienna, D3 tablica odjazdów, D4 telewizor
import math,random
from mech import T,C,okno,kartka,CSS,CSSB,C2,D3,DM,lg,rg,reka
from bud2 import kreski,liczby,P
ZA=['Zadzwonić do urzędu','Odebrać paczkę','Podlać kwiaty']
def plus(x,y,r,kol='url(#wisn)',ob='url(#chr)'): return f'<circle cx="{x}" cy="{y}" r="{r+3}" fill="{ob}" filter="url(#c1)"/><circle cx="{x}" cy="{y}" r="{r}" fill="{kol}"/><path d="M{x-r*.42} {y}H{x+r*.42}M{x} {y-r*.42}V{y+r*.42}" stroke="#fbeecb" stroke-width="{r*.17:.1f}" stroke-linecap="round"/>'
kw=lambda x,y,z=0: f'<rect x="{x}" y="{y-9}" width="9" height="9" fill="none" stroke="#1f1b18" stroke-width="1.100"/>'+(f'<path d="M{x-1} {y-10}l11 11m0 -11l-11 11" stroke="#1f1b18" stroke-width="1.400"/>' if z else '')
sr=lambda x,y,a=30: f'<g transform="translate({x} {y}) rotate({a})"><circle r="3.600" fill="url(#mos)" stroke="#3a2a10" stroke-width=".5"/><path d="M-2.600 0H2.600" stroke="#3a2a10" stroke-width="1"/></g>'
def stemp(x,y,s,rot,fs=17):
    w=len(s)*fs*.56+14
    return f'<g transform="translate({x} {y}) rotate({rot})" opacity=".82"><rect x="{-w/2}" y="{-fs*.78}" width="{w}" height="{fs*1.55}" rx="2" fill="none" stroke="#1c1917" stroke-width="2"/>'+T(0,fs*.36,s,'os',fs,'#1c1917',700,'middle')+'</g>'
def d1(e):
    X=128
    zz='L'.join(f'{371 if i%2 else 366} {22+i*4.95:.1f}' for i in range(32))
    o=f'<path d="M{X-6} 22H366L{zz}L366 175.500H{X-6}Z" fill="url(#pap)" filter="url(#c2)"/><g clip-path="url(#kb)">'
    for k in range(9): o+='<path d="M'+'L'.join(f'{X+q*4} {98+math.sin(q/7+k*.42)*(58-k*3):.1f}' for q in range(62))+'" fill="none" stroke="#b5823c" stroke-width=".7" opacity=".33"/>'
    o+='</g>'
    o+=T(X+14,46,'BILET NA DZIŚ','os',18,'#1f1b18',700)+T(357,45,'№ 000363','cp',12.5,'#a32020',700,'end')
    if e: o+=T(X+14,78,'Kolejka pusta.','cp',16,w=700)+T(X+14,100,'Czysto!','cp',16,w=700)+stemp(309,104,'SKASOWANO',-7,14)
    else:
        for i,z in enumerate(ZA): o+=kw(X+15,73+i*20.5)+T(X+31,73+i*20.5,z,'cp',14.5)+f'<path d="M{X+14} {78+i*20.5}H357" stroke="#6d5c44" stroke-width=".7" stroke-dasharray="1.500 2"/>'
        o+=T(357,114,'i jeszcze 2','cp',11.5,'#6d655a',a='end')
    o+=T(X+14,139,'OBIAD','os',9.5,'#3a3022',500)+T(X+14,158,'Gulasz z kaszą','cp',14,'#a32020',700)+T(289,139,'NAWYKI','os',9.5,'#3a3022',500)
    for i in range(3):
        x=297+i*23; b=i<(3 if e else 1)
        o+=f'<circle cx="{x}" cy="154" r="8.500" fill="{"#231d19" if b else "none"}" stroke="{"#8a7a5a" if b else "#1f1b18"}" stroke-width="1"/>'+(f'<path d="M{x-8} 151A8.500 8.500 0 0 1 {x+8} 151" stroke="#000" stroke-width="2" fill="none" opacity=".6"/>' if b else T(x,158,str(i+1),'os',11,'#1f1b18',500,'middle'))
    # korpus
    o+=f'<path d="M{X} 12V186" stroke="#000" stroke-width="10" opacity=".3" filter="url(#roz)"/><rect x="2" y="4" width="{X-2}" height="184" rx="13" fill="url(#zol)" filter="url(#c2)"/><rect x="5" y="7" width="{X-8}" height="178" rx="11" fill="none" stroke="#fff3c4" stroke-width="1.500" opacity=".45"/><rect x="{X-13}" y="16" width="13" height="164" rx="3" fill="#1c1612"/><rect x="{X-11}" y="16" width="3" height="164" fill="#5a4a30" opacity=".6"/><path d="M{X-13} 16h-5v164h5" fill="none" stroke="url(#chr)" stroke-width="3"/>'
    o+=sr(15,17,20)+sr(100,17,70)+sr(15,175,-30)+sr(100,175,110)
    o+='<rect x="24" y="14" width="68" height="17" rx="2.500" fill="#1f1a16"/>'+T(58,27,'KASOWNIK','os',11.5,'#f3e6c4',700,'middle')
    o+='<rect x="13" y="39" width="90" height="39" rx="5" fill="url(#chr)"/><rect x="16" y="42" width="84" height="33" rx="3" fill="#0f0c0a"/>'
    for x,w,s in ((18,36,'29'),(56,42,'XII')): o+=f'<rect x="{x}" y="44" width="{w}" height="29" fill="url(#beb)"/>'+f'<text x="{x+w/2}" y="66" text-anchor="middle" style="font:700 20px Oswald" fill="#1f1b18">{s}</text>'
    o+=T(58,92,'WTOREK','os',10.5,'#3a2608',700,'middle')
    # dźwignia z czerwoną gałką
    o+='<rect x="51" y="99" width="14" height="64" rx="7" fill="#2a1d0c"/><rect x="55" y="112" width="6" height="40" fill="url(#chr)"/>'+plus(58,128,19)+T(58,172,'DOPISZ','os',10.5,'#3a2608',700,'middle').replace('y="172"','y="179"')
    return o
def d2(e):
    random.seed(5)
    o='<rect x="1" y="1" width="372" height="190" rx="4" fill="url(#drw)" filter="url(#c2)"/><path d="M1 1L11 11M373 1L363 11M1 191L11 181M373 191L363 181" stroke="#2a160a" stroke-width="1" opacity=".7"/><rect x="11" y="11" width="352" height="170" fill="#56643a"/><rect x="11" y="11" width="352" height="170" filter="url(#sukno)" opacity=".5"/><rect x="11" y="11" width="352" height="170" fill="url(#cienr)"/>'
    x=21
    for i,c in enumerate('MELDUNEK DNIA'):
        if c==' ': x+=9; continue
        w=9.5 if c=='I' else 18; r=random.uniform(-7,7); y=random.uniform(-1.5,1.5); f,k=[('#f1e8d2','#1f1b18'),('#a3261c','#f6ecd2'),('#d9a63c','#1f1b18'),('#f1e8d2','#a3261c')][(i*3+i//4)%4]
        a=[random.uniform(-1.2,1.2) for _ in range(8)]
        o+=f'<g transform="translate({x+w/2:.1f} {32+y:.1f}) rotate({r:.1f})" filter="url(#c1)"><path d="M{-w/2+a[0]:.1f} {-12+a[1]:.1f}L{w/2+a[2]:.1f} {-12+a[3]:.1f}L{w/2+a[4]:.1f} {12+a[5]:.1f}L{-w/2+a[6]:.1f} {12+a[7]:.1f}Z" fill="{f}"/><text y="7" text-anchor="middle" style="font:700 18px Oswald" fill="{k}">{c}</text></g>'; x+=w+1.6
    pin=lambda x,y,k='#a3261c': f'<ellipse cx="{x+2}" cy="{y+4}" rx="4.500" ry="2.500" fill="#000" opacity=".35"/><circle cx="{x}" cy="{y}" r="4.600" fill="{k}"/><circle cx="{x-1.400}" cy="{y-1.600}" r="1.500" fill="#fff" opacity=".6"/>'
    o+=kartka(281,19,74,26,2.5,T(318,36.5,'wt. 29.XII','cp',11.5,w=700,a='middle'))+pin(318,20,'#d9a63c')
    if e: k=T(126,100,'Kolejka pusta.','cp',17,w=700,a='middle')+T(126,122,'Czysto!','cp',17,w=700,a='middle')+f'<path d="M66 134C96 128 150 138 188 131" stroke="#a3261c" stroke-width="2" fill="none" stroke-linecap="round"/>'
    else:
        k=T(43,77,'Czyn społeczny','os',13,'#a3261c',700)+''.join(kw(35,99+i*20)+T(50,99+i*20,z,'cp',14.2) for i,z in enumerate(ZA))+T(218,163,'i jeszcze 2','cp',11.5,'#6d655a',a='end')
    o+=kartka(22,57,206,114,-.8,k)+pin(30,64)+pin(219,62)
    o+=kartka(239,56,116,51,1.8,T(297,75,'Stołówka','os',12,'#a3261c',700,'middle')+T(297,94,'Gulasz z kaszą','cp',12,w=700,a='middle'))+pin(297,58)
    nn=3 if e else 1
    o+=f'<g filter="url(#c1)" transform="rotate(-3 273 145)"><rect x="239" y="117" width="66" height="54" fill="#e0b95e"/>'+T(272,134,'Nawyki','os',12,'#1f1b18',700,'middle')
    for i in range(3):
        q=253+i*19.5; o+=f'<path d="M0 -8L2.200 -2.600L8 -2.300L3.500 1.300L5 7L0 3.800L-5 7L-3.500 1.300L-8 -2.300L-2.200 -2.600Z" transform="translate({q} 153)" fill="{"#a3261c" if i<nn else "none"}" stroke="{"#6d120c" if i<nn else "#6d4e14"}" stroke-width="1"/>'
    o+='</g>'+pin(272,118,'#f1e8d2')
    return o+f'<g filter="url(#c1)"><path d="'+'M'+'L'.join(f'{334+math.cos(a*math.pi/12)*(22 if a%2 else 19):.1f} {146+math.sin(a*math.pi/12)*(22 if a%2 else 19):.1f}' for a in range(24))+'Z" fill="#a3261c"/></g><circle cx="334" cy="146" r="14.500" fill="#f1e8d2"/><path d="M327 146H341M334 139V153" stroke="#a3261c" stroke-width="3" stroke-linecap="round"/>'
def d3(e):
    o='<rect x="1" y="2" width="372" height="188" rx="6" fill="url(#obd)" filter="url(#c2)"/><rect x="3" y="4" width="368" height="184" rx="5" fill="none" stroke="#fff" stroke-opacity=".16"/><rect x="8" y="9" width="358" height="25" rx="2" fill="url(#czw)"/>'
    o+=T(17,28,'ODJAZDY','os',17,'#f6ecd2',700)+T(357,27.5,'wtorek 29 grudnia','os',13,'#f6ecd2',500,'end')
    def kl(x,y,s,n,kol='#f4ecd8',cw=14,h=22,tl='klp'):
        r=''
        for i in range(n):
            c=s[i] if i<len(s) else ' '; q=x+i*cw
            r+=f'<rect x="{q}" y="{y}" width="{cw-1.4}" height="{h}" rx="1.500" fill="url(#{tl})"/>'+(f'<text x="{q+(cw-1.4)/2:.1f}" y="{y+h-5}" text-anchor="middle" style="font:700 16.500px RC,RCE" fill="{kol}">{c}</text>' if c!=' ' else '')+f'<path d="M{q} {y+h/2}h{cw-1.4}" stroke="#0a0806" stroke-width=".8" opacity=".8"/>'
        return r
    o+=T(11,46,'NR','os',8.5,'#b9ab8a',500)+T(31,46,'KIERUNEK','os',8.5,'#b9ab8a',500)
    R=['KOLEJKA PUSTA','CZYSTO!',''] if e else [z.upper() for z in ZA]
    for i,z in enumerate(R): o+=kl(10,50+i*25,'' if e else str(i+1),1,tl='klc')+kl(30,50+i*25,z,19)
    o+=T(11,136,'STOŁÓWKA DWORCOWA','os',8.5,'#b9ab8a',500)+(T(294,136,'opóźnione: jeszcze 2','os',9.5,'#e8705c',500,'end') if not e else '')+kl(10,140,'GULASZ Z KASZĄ',20,'#fbf3df',14.2,23,'klc')
    o+=T(11,179,'wykonane nawyki','os',11,'#cfc3a8',500)
    for i in range(3): o+=f'<circle cx="{104+i*14}" cy="175" r="4.500" fill="{"#c0342a" if i<(3 if e else 1) else "#2a2420"}" stroke="#8a4a40" stroke-width=".8"/>'
    o+=T(143,179,'3 z 3' if e else '1 z 3','os',11.5,'#f4ecd8',700)
    # stary zegar peronowy
    o+='<g transform="translate(333 78)"><circle r="33" fill="url(#obr)" filter="url(#c1)"/><g clip-path="url(#pier)"><rect x="-34" y="-34" width="68" height="68" filter="url(#rdza)" opacity=".85"/></g><circle r="32.300" fill="none" stroke="#d8c8a4" stroke-width=".8" opacity=".35"/><circle r="28.500" fill="#1a110a"/><circle r="27.500" fill="url(#pozol)"/>'
    o+=f'<g opacity=".88">{kreski(28,"#2e2013",5.5,2.5)}{liczby(16.8,"#2e2013",8,[(0,12),(3,3),(6,6),(9,9)])}</g>'
    o+='<g clip-path="url(#tcz)"><rect x="-28" y="-28" width="56" height="56" filter="url(#plam)" opacity=".8"/><path d="M-22 -16L-9 -5L-6 -7M-9 -5L-7 3" stroke="#4a3216" stroke-width=".5" fill="none" opacity=".55"/></g>'
    o+=f'<g filter="url(#c1)">{reka(20.98*30,13.5,3.6,"#2a1a0e")}{reka(60,20.5,2.8,"#2a1a0e")}</g><path d="M0 5V-18" stroke="#8c2a1a" stroke-width="1" transform="rotate(200)"/><circle r="2.300" fill="#6d3a1c" stroke="#2a1a0e" stroke-width=".6"/><circle r="27.500" fill="url(#brud)"/><path d="M-21 -12A24 24 0 0 1 -5 -23.500L-3 -19A20 20 0 0 0 -17 -9Z" fill="#fff" opacity=".13"/></g>'
    return o+plus(333,143,10.5)+T(333,170,'DOPISZ','os',9,'#cfc3a8',500,'middle')
def d4(e,k='sz'):
    o='<path d="M40 182L33 192H43L52 182ZM334 182L341 192H331L322 182Z" fill="#0f0d0c"/><rect x="1" y="1" width="372" height="183" rx="12" fill="url(#pl_'+k+')" filter="url(#c2)"/><rect x="1" y="1" width="372" height="183" rx="12" filter="url(#ziar)" opacity="'+('.16' if k=='sz' else '.07')+'"/><rect x="2.500" y="2.500" width="369" height="180" rx="11" fill="none" stroke="#fff" stroke-opacity=".22"/>'
    o+='<rect x="10" y="10" width="277" height="165" rx="20" fill="url(#chr)"/><rect x="11.500" y="11.500" width="274" height="162" rx="18.500" fill="#141110"/>'
    EK='M30 21Q148 15 267 21Q276 22 277 31Q281 92 277 154Q276 163 267 164Q148 170 30 164Q21 163 20 154Q16 92 20 31Q21 22 30 21Z'
    o+=f'<clipPath id="ek{e}"><path d="{EK}"/></clipPath><g clip-path="url(#ek{e})"><rect x="10" y="10" width="280" height="165" fill="url(#ekr)"/>'
    if e:
        o+=''.join(f'<path d="M{x} 10V175" stroke="#d8d2c2" stroke-width=".8" opacity=".45"/>' for x in range(20,290,18))+''.join(f'<path d="M10 {y}H290" stroke="#d8d2c2" stroke-width=".8" opacity=".45"/>' for y in range(20,175,18))
        o+='<clipPath id="kk"><circle cx="148" cy="92" r="64"/></clipPath><g clip-path="url(#kk)"><rect x="80" y="20" width="140" height="150" fill="#8d8678"/>'+''.join(f'<rect x="{84+i*21.4:.1f}" y="50" width="21.500" height="20" fill="{k}"/>' for i,k in enumerate(('#f0ebdc','#c5beae','#9c9484','#736b5d','#4a4339','#211c17')))+'<rect x="80" y="70" width="140" height="42" fill="#14100d"/>'+''.join(f'<rect x="{84+i*7}" y="112" width="3.500" height="20" fill="#ece6d6"/>' for i in range(20))+'</g><circle cx="148" cy="92" r="64" fill="none" stroke="#f0ebdc" stroke-width="2"/>'
        o+=T(148,88,'Kolejka pusta','os',15,'#f6f0e0',700,'middle')+T(148,105,'Czysto!','os',14,'#f6f0e0',500,'middle')+T(148,45,'P.R.L.','os',15,'#f6f0e0',700,'middle')
    else:
        o+=T(33,42,'MELDUNEK DNIA','os',16,'#fbf6e8',700)+T(265,41,'wt. 29.XII','os',12.5,'#d8d2c2',500,'end')+'<path d="M33 49H265" stroke="#fbf6e8" stroke-width="1.500" opacity=".8"/>'
        for i,z in enumerate(ZA): o+=f'<path d="M34 {61+i*21}l7 4.500l-7 4.500Z" fill="#fbf6e8"/>'+T(48,71+i*21,z,'cp',15,'#fbf6e8',700)
        o+=T(265,113,'i jeszcze 2','cp',11.5,'#d8d2c2',a='end')
    y=134 if e else 126
    o+=f'<rect x="10" y="{y}" width="280" height="24" fill="#f0ebdc"/><rect x="10" y="{y}" width="62" height="24" fill="#1c1713"/>'+T(33,y+16.5,'OBIAD','os',12,'#f6f0e0',700)+T(81,y+16.5,'Gulasz z kaszą','cp',14.5,'#1c1713',700)
    o+=f'<rect x="10" y="10" width="280" height="165" fill="url(#lin)"/><rect x="10" y="10" width="280" height="165" fill="url(#win)"/><path d="M20 18H150L70 100L16 120Z" fill="#fff" opacity=".07"/></g>'
    o+='<rect x="296" y="12" width="67" height="58" rx="4" fill="#000" opacity=".28"/>'+''.join(f'<rect x="300" y="{16+i*5.7:.1f}" width="59" height="3" rx="1.500" fill="#080706"/><path d="M301 {19.4+i*5.7:.1f}H358" stroke="#fff" stroke-width=".7" opacity=".2"/>' for i in range(9))
    o+=T(329.5,87,'NAWYKI','os',9,'#d8d2c2',500,'middle')+'<rect x="305.500" y="91.500" width="48" height="22" rx="3" fill="url(#chr)"/><rect x="307" y="93" width="45" height="19" rx="2" fill="#f0e6cc"/>'+T(329.5,107.5,'3 z 3' if e else '1 z 3','os',13,'#8c1c1c',700,'middle')
    # prostokątny klawisz
    o+='<rect x="310" y="129" width="39" height="24" rx="4" fill="#0b0908"/><rect x="312" y="130.500" width="35" height="20.500" rx="2.500" fill="#5c0f0b"/><rect x="312" y="130.500" width="35" height="18" rx="2.500" fill="url(#klw)"/><rect x="312.700" y="131.200" width="33.600" height="16.600" rx="2" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width=".8"/><path d="M324.500 139.500H334.500M329.500 134.500V144.500" stroke="#fbeecb" stroke-width="2.200" stroke-linecap="round"/>'
    return o+T(329.5,165,'DOPISZ','os',9,'#d8d2c2',500,'middle')
DN='<svg style="position:absolute;width:0;height:0"><defs>'+lg('zol',((0,'#f3cd6a'),(.35,'#dba436'),(.8,'#b17a1c'),(1,'#7d520c')),'x1="0" y1="0" x2=".5" y2="1"')+lg('beb',((0,'#8a8270'),(.3,'#f4ecd8'),(.65,'#f4ecd8'),(1,'#7a7260')))+lg('drw',((0,'#9a6234'),(1,'#5c3417')))+lg('obd',((0,'#4a433c'),(1,'#221e1a')))+lg('klp',((0,'#38322c'),(.49,'#2b2621'),(.51,'#1c1815'),(1,'#2a2520')))+rg('ekr',((0,'#7d7567'),(.55,'#4f493f'),(1,'#26221c')),'cx=".5" cy=".45" r=".7"')+rg('win',((0,'#000'),(1,'#000')),'cx=".5" cy=".5" r=".72"').replace('offset="0" stop-color="#000"','offset=".55" stop-color="#000" stop-opacity="0"').replace('offset="1" stop-color="#000"','offset="1" stop-color="#000" stop-opacity=".6"')+rg('cienr',((0,'#000'),(1,'#000')),'cx=".5" cy=".5" r=".75"').replace('offset="0" stop-color="#000"','offset=".5" stop-color="#000" stop-opacity="0"').replace('offset="1" stop-color="#000"','offset="1" stop-color="#000" stop-opacity=".45"')
DN+=lg('czw',((0,'#a82a22'),(.5,'#8c1c1c'),(1,'#701412')))+lg('klc',((0,'#a52a22'),(.49,'#8c1c1c'),(.51,'#6d1312'),(1,'#821a18')))+lg('klw',((0,'#c23a30'),(.5,'#a32020'),(1,'#7c1715')))+lg('pl_sz',((0,'#77716a'),(.12,'#5d5852'),(.7,'#47423d'),(1,'#2c2825')))+lg('pl_cz',((0,'#4a4541'),(.1,'#2b2825'),(.7,'#1f1c1a'),(1,'#100e0d')))+'<filter id="ziar"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" result="n"/><feColorMatrix values=".5 0 0 0 .2 .5 0 0 0 .18 .5 0 0 0 .16 0 0 0 0 1"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
DN+=rg('pozol',((0,'#f0dfae'),(.6,'#e0c585'),(1,'#b08a48')),'cx=".45" cy=".42" r=".62"')+rg('brud',((0,'#000'),(1,'#000')),'cx=".5" cy=".5" r=".5"').replace('offset="0" stop-color="#000"','offset=".62" stop-color="#3a2408" stop-opacity="0"').replace('offset="1" stop-color="#000"','offset="1" stop-color="#2a1806" stop-opacity=".6"')+lg('obr',((0,'#8f8472'),(.4,'#5c5142'),(.6,'#3a3026'),(1,'#6e604c')),'x1="0" y1="0" x2="1" y2="1"')
DN+='<clipPath id="tcz"><circle r="27.5"/></clipPath><clipPath id="pier"><path clip-rule="evenodd" d="M-33 0A33 33 0 1 1 33 0A33 33 0 1 1 -33 0ZM-28.500 0A28.500 28.500 0 1 0 28.500 0A28.500 28.500 0 1 0 -28.500 0Z"/></clipPath><filter id="rdza" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".13" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .22  0 0 0 0 .07  5 0 0 0 -2.6"/></filter><filter id="plam" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="4" seed="12"/><feColorMatrix values="0 0 0 0 .42  0 0 0 0 .24  0 0 0 0 .08  3.600 0 0 0 -1.95"/></filter>'
DN+='<pattern id="lin" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1.200" fill="#000" opacity=".2"/></pattern><pattern id="orz" width="560" height="560" patternUnits="userSpaceOnUse"><rect width="560" height="560" fill="#87603b"/><image href="orzech.png" width="560" height="560" preserveAspectRatio="xMidYMid slice" style="mix-blend-mode:multiply"/></pattern><clipPath id="kb"><rect x="128" y="22" width="238" height="153"/></clipPath><filter id="sukno"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" result="n"/><feDiffuseLighting in="n" surfaceScale="1.100" lighting-color="#8d9c62"><feDistantLight azimuth="225" elevation="60"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter></defs></svg>'
W={'D1':('D1','Kasownik autobusowy','bilet z zadaniami wystaje z kasownika, wykonane nawyki to wybite dziurki',d1),'D2':('D2','Gazetka ścienna','zielone sukno, litery wycięte z papieru, kartki na pinezkach',d2),'D3':('D3','Tablica odjazdów','czerwony pasek i czerwone klapki w kolorze aplikacji',d3),'D4a':('D4a','Telewizor, szary plastik','ciemnoszara obudowa, prostokątny czerwony klawisz',d4),'D4b':('D4b','Telewizor','czarny plastik, mały prostokątny klawisz',lambda e:d4(e,'cz'))}
def strona(lista):
    n=len(lista)
    return f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}@font-face{{font-family:RCE;font-weight:700;src:url(node_modules/@fontsource/roboto-condensed/files/roboto-condensed-latin-ext-700-normal.woff2)}}.ark2{{display:grid;grid-template-columns:repeat({n},406px);gap:16px;padding:16px;width:{n*422+16}px;box-sizing:border-box}}.ark2 .fon{{padding:14px 16px 20px}}.mm{{display:block;width:374px;height:192px;overflow:visible}}.ark2 .op{{min-height:34px}}</style>{D3}{DM}{DN}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Zadania na dziś","Kolejka pusta"][e]}</div><svg class="mm" viewBox="0 0 374 192">{f(e)}</svg>' for e in (0,1))+'</div>' for k,n,o,f in (W[q] for q in lista))+'</div>'
if __name__=='__main__':
    import sys
    open('bud.html','w').write(strona(sys.argv[1:] or list(W)))
