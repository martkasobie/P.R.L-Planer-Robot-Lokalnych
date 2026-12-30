# Kalendarz 16–21: makatka cepeliowska (2), haft czerwono-czarny, polska szkoła plakatu (2), zeszyt szkolny z wycinanką
import math,random
import kalend2 as K
from kalend2 import *
FY=''.join(f"@font-face{{font-family:{n};src:url(node_modules/@fontsource/{k}/files/{k}-{x}-400-normal.woff2);unicode-range:{r}}}" for n,k in (('Brus','caveat-brush'),('Bah','bahiana')) for x,r in (('latin','U+0000-00FF,U+2000-206F'),('latin-ext','U+0100-02FF')))+"@font-face{font-family:Szk;src:url(node_modules/@fontsource/playwrite-pl/files/playwrite-pl-latin-400-normal.woff2)}@font-face{font-family:Szk;src:url(node_modules/@fontsource/playwrite-pl/files/playwrite-pl-latin-300-normal.woff2);font-weight:300}"
RD='#a3301c'
tx=lambda x,y,s,f,k,a='middle',e='': f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{f}" fill="{k}" {e}>{s}</text>'
# 16 makatka kuchenna: wyszywana jedną nitką, z sentencją
def ptak(k): # kontur haftowany ściegiem sznureczkowym
    a='M4 40C14 30 26 34 34 24C38 12 52 8 60 16L70 20L61 24C62 42 48 56 30 54C18 54 10 48 4 40Z'
    b='M4 40L-16 34M6 43L-16 44M10 47L-13 54M24 38C32 30 44 32 48 40C40 48 30 48 24 38ZM30 40C35 37 40 37 43 40M34 54L32 64M42 52L43 63'
    return f'<path d="{a}" fill="url(#ysat)" opacity=".28"/><path d="{a}{b}" fill="none" stroke="{k}" stroke-width="2.300" stroke-linejoin="round" stroke-linecap="round"/><path d="{a}{b}" fill="none" stroke="#e8a184" stroke-width=".8" stroke-dasharray="2 2.400" opacity=".75"/><circle cx="54" cy="19" r="1.900" fill="{k}"/>'
def kw16(x,y,r): return f'<g transform="translate({x} {y})">'+''.join(f'<path d="M0 -{r*.3:.1f}C-{r*.5:.1f} -{r*.6:.1f} -{r*.36:.1f} -{r:.1f} 0 -{r}C{r*.36:.1f} -{r:.1f} {r*.5:.1f} -{r*.6:.1f} 0 -{r*.3:.1f}Z" transform="rotate({i*72})" fill="url(#ysat)" stroke="{RD}" stroke-width="1"/>' for i in range(5))+f'<circle r="{r*.26:.1f}" fill="{MI}" stroke="{RD}" stroke-width=".8"/></g>'
def ga(d,L): # gałązka z listkami
    return f'<path d="{d}" fill="none" stroke="{RD}" stroke-width="1.900" stroke-linecap="round"/>'+''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0C4 -5 10 -5 14 0C10 5 4 5 0 0Z" fill="url(#ysat)" stroke="{RD}" stroke-width=".9"/></g>' for x,y,a in L)
def y16():
    c=185
    dr='<g filter="url(#c1)"><rect x="-2" y="5" width="374" height="9" rx="4.500" fill="#8f6034"/></g><rect x="-2" y="5" width="374" height="9" rx="4.500" fill="url(#rolk)"/><circle cx="-1" cy="9.500" r="6.500" fill="#7a4e28"/><circle cx="371" cy="9.500" r="6.500" fill="#7a4e28"/>'+''.join(f'<path d="M{x} 2h22v24h-22z" fill="#efe6cf" stroke="#b9a77e" stroke-width=".7"/><path d="M{x+3} 2v22M{x+19} 2v22" stroke="{RD}" stroke-width="1" stroke-dasharray="3 2"/>' for x in (22,100,248,326))
    o=f'<path id="yluk" d="M14 92Q185 -30 356 92" fill="none"/><text style="font:400 14.500px Szk" fill="{RD}" stroke="{RD}" stroke-width=".5" text-anchor="middle"><textPath href="#yluk" startOffset="50%">Gdzie plan i zgoda, tam czasu nie szkoda</textPath></text>'
    for s in (1,-1):
        o+=f'<g transform="translate({c} 0) scale({s} 1)"><g transform="translate(-142 70)">{ptak(RD)}</g>'+ga('M-54 138C-84 146 -116 146 -150 136M-150 136C-162 130 -166 118 -160 108',((-76,143,200),(-92,145,150),(-108,146,205),(-126,143,160),(-158,122,120),(-164,116,20)))+kw16(-160,102,12)+kw16(-60,138,10)+'</g>'
    o+=ga('M150 140Q185 152 220 140',((168,146,150),(202,146,30)))+kw16(185,146,9)
    o+=f'<text x="{c}" y="113" text-anchor="middle" style="font:700 60px Old" fill="url(#ysat)" stroke="{RD}" stroke-width="1.500">30</text>'+tx(c,131,'środa','400 12px Szk',RD)
    zb=''.join(f'<path d="M{i*18.5:.1f} 0q9.250 17 18.500 0" fill="#efe6cf" stroke="{RD}" stroke-width="2"/><path d="M{i*18.5+9.25:.1f} 1v6M{i*18.5+4.6:.1f} 0l1 5M{i*18.5+13.9:.1f} 0l-1 5" stroke="{RD}" stroke-width="1"/>' for i in range(20))
    return sv(370,22,dr)+'<div class="y16">'+sv(370,158,o)+strz(G)+inf('zc')+siatka()+'</div>'+sv(370,13,zb)
# 17 makatka z sukna i filcu
def fi(d,k,t='',st='#f1e3bf',sk=.9): return f'<g transform="{t}"><g filter="url(#yfi)"><path d="{d}" fill="{k}"/></g><path d="{d}" fill="none" stroke="{st}" stroke-width=".9" stroke-dasharray="2.600 2.200" transform="scale({sk})" opacity=".85"/></g>'
def y17():
    c=185; o=''
    zi='M0 0C-13 -6 -15 -22 0 -32C15 -22 13 -6 0 0Z'
    # drzewo życia
    br=lambda d,w: f'<g filter="url(#yfi)"><path d="{d}" fill="none" stroke="#c98a2c" stroke-width="{w}" stroke-linecap="round"/></g><path d="{d}" fill="none" stroke="#f1e3bf" stroke-width=".9" stroke-dasharray="2.600 2.200"/>'
    o+=fi('M-5 48L-4 0H4L5 48Z','#c98a2c','translate(185 98)')
    for s in (1,-1):
        q=br('M0 140C-40 142 -70 118 -73 74M-40 134C-84 140 -126 126 -138 92',7)
        for x,y,a,sc,k in ((-73,74,-6,1,RD),(-138,92,-22,.95,MI),(-100,130,-14,.72,'#efe3c6'),(-64,106,55,.6,'#efe3c6'),(-34,138,-165,.36,MI),(-74,135,-170,.42,RD),(-128,113,-95,.6,RD)): q+=fi(zi,k,f'translate({x} {y}) rotate({a}) scale({sc})','#3a2015' if k!=RD else '#f1e3bf')
        # ptaszek
        q+=f'<g transform="translate(-150 28)">'+fi('M0 18C6 6 18 10 24 4C28 -6 42 -8 46 2L55 6L46 9C46 24 34 34 20 32C8 32 2 26 0 18Z','#efe3c6','','#a3301c',1)+fi('M12 17C18 10 28 12 32 18C27 25 17 25 12 17Z',RD,'','#f1e3bf',1)+fi('M2 18L-14 8L-12 20L-18 28L4 26Z',MI,'','#3a2015',1)+'<circle cx="40" cy="3" r="1.800" fill="#1c1917"/><path d="M18 32v9M25 31v9" stroke="#c98a2c" stroke-width="2"/></g>'
        o+=f'<g transform="translate({c} 0) scale({s} 1)">{q}</g>'
    ko=lambda r: f'M-{r} 0a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 -{2*r} 0'
    zb='M'+'L'.join(f'{math.cos(i*math.pi/24)*(52 if i%2 else 45):.1f} {math.sin(i*math.pi/24)*(52 if i%2 else 45):.1f}' for i in range(48))+'Z'
    o+=fi(zb,RD,f'translate({c} 62)')+fi(ko(40),MI,f'translate({c} 62)','#3a2015')+fi(ko(34),'#efe3c6',f'translate({c} 62)',RD)+T(c,74,'30','os',36,CZ,700,'middle')+T(c,88,'środa','cp',10.5,RD,700,'middle')
    dr='<g filter="url(#c1)"><rect x="-4" y="4" width="378" height="10" rx="5" fill="#a87443"/></g><rect x="-4" y="4" width="378" height="10" rx="5" fill="url(#rolk)"/>'
    pm=lambda x,k: f'<path d="M{x} 0v9" stroke="#efe3c6" stroke-width="1.600"/><g transform="translate({x} 17)"><circle r="8.500" fill="#000" opacity=".25" cy="2"/>'+''.join(f'<path d="M0 0L{math.cos(i*.42)*9:.1f} {math.sin(i*.42)*9:.1f}" stroke="{k}" stroke-width="3.200" stroke-linecap="round"/>' for i in range(15))+''.join(f'<path d="M{math.cos(i*.9)*3:.1f} {math.sin(i*.9)*3:.1f}L{math.cos(i*.9)*8:.1f} {math.sin(i*.9)*8:.1f}" stroke="#fff" opacity=".2" stroke-width="1"/>' for i in range(7))+'</g>'
    return sv(370,12,dr)+'<div class="y17">'+sv(370,150,o)+'<div class="y17k">'+strz(G)+inf('zc')+siatka()+'</div></div>'+sv(370,30,''.join(pm(21+i*41,(RD,MI,'#efe3c6')[i%3]) for i in range(9)))
# 18 haft czerwono-czarny, wszystko z krzyżyków
P5={'G':('01110','10001','10000','10111','10001','10001','01110'),'R':('11110','10001','10001','11110','10100','10010','10001'),'U':('10001','10001','10001','10001','10001','10001','01110'),'D':('11110','10001','10001','10001','10001','10001','11110'),'Z':('11111','00001','00010','00100','01000','10000','11111'),'I':('111','010','010','010','010','010','111'),'E':('11111','10000','10000','11110','10000','10000','11111'),'N':('10001','11001','10101','10011','10001','10001','10001'),'Ń':('10001','11001','10101','10011','10001','10001','10001')}
def nap(s): # napis pikselowy
    L=[];x=0
    for z in s:
        L+=[(x+i,j) for j,r in enumerate(P5[z]) for i,v in enumerate(r) if v=='1']
        if z=='Ń': L+=[(x+2,-2),(x+3,-3)]
        x+=len(P5[z][0])+1
    return L,x-1
KU=['.....XX.........','....XXXX........','...XXoXX........','.XXXXXXX........','....XXXX......X.','....XXXXX....XX.','....XXXXXX..XXX.','...XXXooXXXXXXX.','...XXooooXXXXX..','...XXXooXXXXX...','....XXXXXXXX....','.....XXXXXX.....','.......XX.......','.......XX.......','......XXXX......']
def y18():
    g=3.36; n=110; o=''; Cz='#231c18'
    def zak(y,od=0):
        A=[];B=[]
        for i in range(n):
            m=i%10; h=min(m,10-m)
            A+=[(i,y+(5-q if od else q)) for q in range(0,h+1)]
            if h>=4: B.append((i,y+(3 if od else 2)))
        return [a for a in A if a not in set(B)],B
    A,B=zak(0); o+=kx(A,RD,g,.4,3)+kx([(i,7) for i in range(n) if i%2==0],Cz,g,.4,3)
    for s in (0,1):
        X=[(j,r) for r,l in enumerate(KU) for j,v in enumerate(l) if v=='X'];O=[(j,r) for r,l in enumerate(KU) for j,v in enumerate(l) if v=='o']
        f=lambda L: [((26+(15-a) if s==0 else 68+a),b+14) for a,b in L]
        o+=kx(f(X),RD,g,.4,3)+kx(f(O),Cz,g,.4,3)
        c=12 if s==0 else 97
        W,Z=roz(c,23); o+=kx(W,Cz,g,.4,3)+kx(Z,RD,g,.4,3)
    for q,z in enumerate('30'): o+=kx([(i,j) for j,r in enumerate(CY[z]) for i,v in enumerate(r) if v=='1'],Cz,5.2,149+q*39,44)
    L,w=nap('GRUDZIEŃ'); gg=2.9; o+=kx(L,RD,gg,185-w*gg/2,117)
    o+='<path d="M22 119l-7 8l7 8M348 119l7 8l-7 8" fill="none" stroke="#231c18" stroke-width="2.600"/>'+T(185,157,'2026, środa','cp',12.5,Cz,700,'middle')
    A,B=zak(2,1); d=kx(A,RD,g,.4,2)+kx([(i,0) for i in range(n) if i%2==0],Cz,g,.4,2)
    return '<div class="y18">'+sv(370,164,o)+inf('zc')+siatka('y18s')+sv(370,30,d)+'</div>'
# 19 plakat malarski: słońce i księżyc w jednej twarzy
def y19():
    random.seed(7); o='<rect width="370" height="214" fill="#1f1a17"/><g filter="url(#ypl)"><path d="M-10 -10H112C118 60 108 150 114 230H-10Z" fill="#d9a03c"/>'
    o+=''.join(f'<path d="M{random.randint(-20,30)} {random.randint(0,214)}q30 {random.randint(-8,8)} {random.randint(50,75)} {random.randint(-6,6)}" stroke="{random.choice(("#e3b155","#cf9330","#e8bd6a"))}" stroke-width="{random.randint(6,15)}" fill="none" opacity=".6" stroke-linecap="round"/>' for _ in range(20))
    for i in range(11):
        a=math.radians(98+i*16.4); r=78; l=(26,17)[i%2]
        o+=f'<path d="M{112+math.cos(a)*r:.0f} {107-math.sin(a)*r:.0f}L{112+math.cos(a)*(r+l):.0f} {107-math.sin(a)*(r+l):.0f}" stroke="{(RD,"#1f1a17")[i%2]}" stroke-width="{(10,6)[i%2]}" stroke-linecap="round"/>'
    # lewa połowa słońce, prawa księżyc; granica to profil nosa
    pr='C104 62 114 78 108 92L124 118L110 124C116 132 108 138 112 146C106 156 112 164 112 176'
    o+=f'<path d="M112 38{pr}A69 69 0 0 1 112 38Z" fill="{RD}"/><path d="M112 38{pr}A69 69 0 0 0 112 38Z" fill="#f1e3bf"/>'
    o+='<path d="M62 88q15 -13 32 0q-16 11 -32 0z" fill="#f1e3bf"/><circle cx="79" cy="88" r="5" fill="#1f1a17"/><path d="M56 74q20 -16 42 -4" stroke="#1f1a17" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M126 92q15 11 32 0" stroke="#1f1a17" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M130 99l-3 6M142 102v7M154 99l3 6" stroke="#1f1a17" stroke-width="3" stroke-linecap="round"/>'
    o+=f'<path d="M84 142q14 13 27 6" stroke="#f1e3bf" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M113 148q14 4 25 -7" stroke="{RD}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="66" cy="122" r="9" fill="#d9a03c"/><circle cx="153" cy="126" r="8" fill="#dcc48c"/>'
    for x,y,r in ((196,30,4),(346,26,5),(186,60,2.500),(352,120,3)): o+=f'<path d="M{x-r*2} {y}H{x+r*2}M{x} {y-r*2}V{y+r*2}" stroke="#d9a03c" stroke-width="{r*.8}" stroke-linecap="round"/>'
    o+=tx(276,86,'30','400 98px Brus','#f1e3bf')+tx(276,124,'środa','400 38px Brus','#d9a03c')+'</g>'
    for i,(a,b) in enumerate((('wschód','7:45'),('zachód','15:31'),('dzień roku','364.'))): o+=tx(220,152+i*20,a,'400 17px Brus','#f1e3bf','start')+tx(334,152+i*20,b,'400 19px Brus','#f1e3bf','end')
    return '<div class="y19">'+sv(370,214,o).replace('overflow:visible','overflow:hidden')+strz(G)+siatka()+inf('zd',0)+'</div>'
# 20 plakat z wydzieranego papieru
def y20():
    random.seed(11)
    def wyd(d,k,t=''): return f'<g transform="{t}"><g filter="url(#ywy)"><path d="{d}" fill="#f7efdc" stroke="#f7efdc" stroke-width="3.500"/></g><g filter="url(#ywz)"><path d="{d}" fill="{k}"/></g></g>'
    o='<rect width="370" height="214" fill="#e9dcbc"/>'+wyd('M-10 158L70 150L150 160L240 148L380 158V230H-10Z','#c98a2c')
    o+=wyd('M196 88a72 72 0 1 1 144 0a72 72 0 1 1 -144 0Z',RD)
    # czarne drzewo bez liści, dwanaście kart na gałęziach
    o+=wyd('M96 176C100 140 96 122 84 104L52 88L56 80L84 92L78 52L87 50L96 92L112 66L106 34L115 32L122 62L142 44L148 51L124 78L112 106C116 116 118 122 120 124L156 104L161 112L124 138C122 150 124 164 128 176Z','#1f1a17')
    for i,(x,y) in enumerate(((44,74),(66,92),(76,38),(92,56),(104,20),(124,40),(150,34),(146,60),(168,98),(150,124),(44,102),(128,92))):
        k=RD if i==11 else ('#f7efdc' if i%3==0 else MI if i%3==1 else '#7a4a2a')
        o+=wyd('M-7 -8L7 -9L8 8L-7 9Z',k,f'translate({x} {y}) rotate({(i*37)%40-20}) scale(.92)')
    o+=wyd('M224 128L222 52L258 50L260 64L282 48L318 50L320 126L286 128L262 118L258 128Z','#1f1a17','translate(-3 0)')
    o+=f'<g filter="url(#ywz)">'+tx(267,120,'30','400 88px Bah','#f1e3bf')+'</g>'
    o+=wyd('M14 178L176 172L178 204L16 208Z','#1f1a17')+wyd('M202 174L352 178L350 206L204 202Z','#f7efdc')+tx(97,201,'GRUDZIEŃ','400 31px Bah','#f1e3bf')+tx(277,200,'ŚRODA','400 31px Bah',RD)
    return '<div class="y20">'+sv(370,214,o).replace('overflow:visible','overflow:hidden')+strz(G)+siatka()+inf('zd').replace('</div>','<p class="zr">364. dzień roku</p></div>')+'</div>'
# 21 zeszyt szkolny z wycinanką z papieru kolorowego
def y21():
    kol=lambda s,k: f'<g filter="url(#zpp)" fill="{k}">{s}</g>'
    lis8=lambda r,w,t=0: ''.join(f'<path d="M0 -4C-{w} -{r*.4:.0f} -{w*.7:.1f} -{r*.8:.0f} 0 -{r}C{w*.7:.1f} -{r*.8:.0f} {w} -{r*.4:.0f} 0 -4Z" transform="rotate({i*45+t})"/>' for i in range(8))
    gw=lambda x,y,s,a: f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'+kol(lis8(46,15),RD)+kol(lis8(37,10,22.5),CZ)+kol(lis8(29,9),MI)+kol('<circle r="10"/>',KR)+kol('<circle r="5"/>',RD)+'</g>'
    pt=f'<g transform="translate(236 26) scale(.8)">'+kol('<path d="M60 40C56 22 74 16 80 26C96 44 86 74 58 76C36 78 20 64 4 66L10 56L-4 50L10 46L2 36C22 38 34 50 48 48C56 48 60 46 60 40Z"/>',CZ)+kol('<path d="M36 56C48 50 62 54 68 62C58 70 44 68 36 56Z"/>',RD)+kol('<path d="M44 58C51 55 58 57 62 62C56 66 49 64 44 58Z"/>',MI)+kol('<path d="M83 27l14 3l-13 5z"/>',MI)+f'<circle cx="74" cy="29" r="2.600" fill="{KR}"/>'+kol('<path d="M54 75l-3 16h5l3 -16zM66 74l1 16h5l-1 -17z"/>',RD)+'</g>'
    o=f'<path d="M44 0V170" stroke="{RD}" stroke-width="1.100" opacity=".8"/>'+gw(306,44,.0001,0)
    o+=tx(56,26,'30 grudnia, środa','300 13.500px Szk','#25211f','start')+'<path d="M57 33H184" stroke="#25211f" stroke-width="1"/>'+tx(56,58,'Wezwania dziś: 1, Dentysta','300 11.500px Szk','#25211f','start')+tx(56,82,'Nowy Rok za 2 dni','300 11.500px Szk','#25211f','start')+tx(56,106,'Wschód 7:45, zachód 15:31','300 11.500px Szk','#25211f','start')+tx(56,130,'364. dzień roku','300 11.500px Szk','#25211f','start')
    o+=gw(298,98,.98,6)+'<g transform="translate(5 -26)">'+pt+'</g>'
    o+=kol(lis8(16,6),MI).replace('<g ','<g transform="translate(22 30)" ',1)+kol('<circle r="4"/>',CZ).replace('<g ','<g transform="translate(22 30)" ',1)
    return '<div class="y21"><div class="y21k">'+sv(348,146,o)+strz(G)+siatka()+'</div></div>'
CY3='''.y16,.y17k,.y18,.y21k{color:#1c1917}
.y16{background:url(juta.png) 0 0/220px,#efe6cf;background-blend-mode:soft-light;box-shadow:0 2px 5px rgba(50,35,15,.35);border:solid #a3301c;border-width:0 2px;margin-top:-1px}.y16 .qms{background:none;color:#a3301c}.y16 .qms b{font:400 17px/30px Szk;text-transform:none;letter-spacing:0;-webkit-text-stroke:.4px #a3301c}.y16 .zc{border-color:#a3301c;border-style:dashed}.y16 .zc p{border-color:#cf9a80!important}.y16 .qgr>b{border-bottom:2px solid #a3301c;font:700 14px/24px Old;text-transform:none}.y16 .qd em{font:700 16px/18px Old}.y16 .qd{border-color:#d6b98f}
.y17{background:#3a2015;background-image:radial-gradient(rgba(255,255,255,.05) 25%,transparent 30%),radial-gradient(rgba(0,0,0,.18) 25%,transparent 30%);background-size:3px 3px,5px 5px;box-shadow:0 3px 6px rgba(40,20,8,.5);padding-bottom:10px;margin-top:-2px}.y17k{margin:4px 10px 0;background:#efe4c8;background-image:radial-gradient(rgba(120,85,40,.12) 25%,transparent 30%);background-size:3px 3px;outline:1.500px dashed #a3301c;outline-offset:-5px;padding:6px 3px 4px;box-shadow:0 1px 3px rgba(0,0,0,.6)}.y17k .qms{background:none;color:#1c1917}.y17k .qms b{color:#8c1c1c}
.y18{background:url(juta.png) 0 0/220px,#f0e8d3;background-blend-mode:soft-light;box-shadow:0 2px 5px rgba(50,35,15,.45)}.y18 .zc{border-color:#231c18;border-width:2px 0;border-style:dotted}.y18 .qgr>b{border-bottom:2px dotted #a3301c}.y18 .qd{border-right:1px dotted #a3301c;border-bottom:1px dotted #a3301c}
.y19{background:#f1e6cb;box-shadow:0 3px 6px rgba(50,35,15,.45)}.y19 .qms{background:#a3301c;color:#f1e3bf}.y19 .qms b,.y19 .qgr>b{font:400 24px Brus;letter-spacing:.5px;text-transform:none}.y19 .qgr>b{font-size:18px;line-height:25px}.y19 .qd em{font:400 20px/21px Brus}.y19 .qd{border-right:0;border-color:#c9b07c}.y19 .zd{background:#d9a03c;border-color:#1f1a17}.y19 .zd p{border-color:#1f1a17!important}.y19 .zd small{color:#3a2a18}
.y20{background:#f1e6cb;box-shadow:0 3px 6px rgba(50,35,15,.45)}.y20 .qms{background:#a3301c}.y20 .qms b{font:400 25px Bah;letter-spacing:1.500px}.y20 .qgr>b{font:400 20px/26px Bah;letter-spacing:.8px}.y20 .qd em{font:400 21px/21px Bah;letter-spacing:.5px}.y20 .qd{border-right:0}
.y20 .zr{grid-column:1/-1;font-size:11.500px;color:#5f5240;padding:2px 0 3px}.y21{background:#6b4426;background-image:repeating-linear-gradient(0deg,rgba(0,0,0,.14) 0 1px,transparent 1px 3px);padding:3px 5px 5px 15px;border-radius:3px 7px 7px 3px;box-shadow:0 3px 6px rgba(50,35,15,.5)}.y21k{background:repeating-linear-gradient(0deg,#dbd1b8 0 1px,transparent 1px 12px),repeating-linear-gradient(90deg,#dbd1b8 0 1px,transparent 1px 12px),#f6f0df;box-shadow:1px 1px 0 #d9cdb2,2px 2px 0 #f4eddb,inset 9px 0 9px -7px rgba(60,40,15,.45);border-radius:0 5px 5px 0;padding-bottom:3px}.y21 .qms{background:none;color:#a3301c}.y21 .qms b{font:400 16px/30px Szk;text-transform:none;letter-spacing:0;border-bottom:1.500px solid #a3301c}.y21 .qgr>b{font:400 11.500px/27px Szk;text-transform:none;border-bottom:1.500px solid #25211f}.y21 .qd em{font:400 12.500px/20px Szk;color:#25211f}.y21 .qwe em{color:#a3301c!important}.y21 .qd{border-color:#8a7a5c;padding-left:3px}.y21 .qd i,.y17k .qd i,.y16 .qd i{font-size:8.800px;letter-spacing:-.6px}.y21 .qol{left:-4px;top:-2px}'''
DZ3='<svg style="position:absolute;width:0;height:0"><defs><pattern id="ysat" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(28)"><rect width="3" height="3" fill="#a3301c"/><path d="M0 .7H3" stroke="#cf6a48" stroke-width=".9"/><path d="M0 2.500H3" stroke="#741d10" stroke-width=".5"/></pattern><filter id="yfi" x="-20%" y="-20%" width="140%" height="150%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.600" result="d"/><feDropShadow in="d" dx=".8" dy="1.800" stdDeviation="1" flood-color="#000" flood-opacity=".55"/></filter><filter id="ypl" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.500"/></filter><filter id="ywy" x="-15%" y="-15%" width="130%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".14" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feDropShadow in="d" dx=".8" dy="1.600" stdDeviation="1" flood-color="#2a1c0c" flood-opacity=".5"/></filter><filter id="ywz" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency=".12" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.500"/></filter></defs></svg>'
L=[('16','Makatka kuchenna','wyszywana jedną nitką, z sentencją',y16),('17','Makatka z filcu','naszywane drzewo, ptaki i pompony',y17),('18','Haft czerwono-czarny','nawet miesiąc wyszyty krzyżykami',y18),('19','Plakat malowany','słońce i księżyc w jednej twarzy, litery pędzlem',y19),('20','Plakat z wydzieranki','drzewo z 12 miesiącami z dartego papieru',y20),('21','Zeszyt z wycinanką','w kratkę, z naklejonym papierem kolorowym',y21)]
if __name__=='__main__':
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}{CK}{CZ2}{FY}{CY3}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px;margin-bottom:9px}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DZ}{DZ2}{DZ3}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar">{f()}</div></div>' for k,n,o,f in L)+'</div>')
