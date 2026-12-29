# Okienko "Fotografia" na stronie Dziś: 4 pomysły (372x236)
import math,random
from mech import T,CSS,CSSB,C2,D3,DM,lg,rg
from meld import DN,sr
NI='Anna Kowalska'
def osoba(x,y,w,h,ex=''): # rysunkowy portret zamiast prawdziwego zdjęcia
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 100 130" preserveAspectRatio="xMidYMid slice" {ex}><rect width="100" height="130" fill="url(#fbg)"/><path d="M26 58C20 22 36 13 51 13S81 24 75 60C74 74 78 80 73 87L62 84H38L28 88C23 80 27 72 26 58Z" fill="#2c2620"/><path d="M42 74H60V94H42Z" fill="#b9ad99"/><path d="M42 80C47 87 55 87 60 80V90H42Z" fill="#8f8371" opacity=".7"/><path d="M34 50C33 71 42 82 51 82S69 71 68 50C67 36 60 31 51 31S35 36 34 50Z" fill="#d6cbb7"/><path d="M33 55C31 36 42 30 55 30C48 38 40 42 33 55ZM69 55C71 40 64 31 54 30C60 37 66 43 69 55Z" fill="#2c2620"/><path d="M40 51Q44 48.500 47.500 51M55 51Q59 48.500 62.500 51" stroke="#3a3229" stroke-width="1.500" fill="none"/><circle cx="44" cy="55" r="1.600" fill="#2a231c"/><circle cx="59" cy="55" r="1.600" fill="#2a231c"/><path d="M51 56L49.500 64H53" stroke="#8f8371" stroke-width="1.200" fill="none"/><path d="M45.500 70.500Q51.500 75 57.500 70.500Q51.500 72 45.500 70.500Z" fill="#6d5c4c" stroke="#6d5c4c" stroke-width=".8"/><path d="M4 130C6 103 24 97 41 91L51 101L61 91C78 97 95 103 97 130Z" fill="#4a4238"/><path d="M41 90L36 97L47 109L51 101ZM61 90L66 97L55 109L51 101Z" fill="#efe7d6"/><rect width="100" height="130" fill="url(#fwi)"/></svg>'
def puste(x,y,w,h,tl='#cfc6b8',k='#4a433a',n='FOTOGRAFIA'):
    m=x+w/2
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{tl}"/><g transform="translate({m} {y+h*.4}) scale({w/100})" fill="none" stroke="{k}" stroke-width="1.300" stroke-dasharray="3 2.500" opacity=".55"><path d="M-17 -8C-17 -27 17 -27 17 -8C17 8 8 17 0 17S-17 8 -17 -8ZM-36 44C-34 26 -20 24 -9 20M36 44C34 26 20 24 9 20"/></g>'+T(m,y+h-19,n,'os',11,k,700,'middle')+T(m,y+h-7,'(kliknij)','cp',9.5,k,400,'middle')
def zdj(e,x,y,w,h,**k): return osoba(x,y,w,h) if e else puste(x,y,w,h,**k)
def okrag(x,y,r,gora,sr_,rot=-14,op=.8):
    i=f'o{abs(hash((x,y,r)))%9999}'
    return f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}" fill="none" stroke="#1c1917"><circle r="{r}" stroke-width="1.800"/><circle r="{r*.66:.1f}" stroke-width=".9"/><path id="{i}" d="M0 {r*.74:.1f}A{r*.74:.1f} {r*.74:.1f} 0 1 1 .1 {r*.74:.1f}" stroke="none"/><text style="font:700 {r*.2:.1f}px Oswald;letter-spacing:.7px" fill="#1c1917" stroke="none"><textPath href="#{i}" startOffset="50%" text-anchor="middle">{gora}</textPath></text>'+T(0,r*.13,sr_,'os',round(r*.4,1),'#1c1917',700,'middle','stroke="none"')+'</g>'
def gil(cx,cy,n,a,b,kol='#8c3a24',op=.16): 
    return f'<g fill="none" stroke="{kol}" stroke-width=".6" opacity="{op}" transform="translate({cx} {cy})">'+''.join(f'<ellipse rx="{a}" ry="{b}" transform="rotate({i*180/n:.1f})"/>' for i in range(n))+'</g>'
linia=lambda x,y,w,et,v,b=700,fs=12.5: T(x,y,et,'os',8,'#6d5c44',500)+T(x,y+14.5,v,'cp',fs,'#1f1b18',b)+f'<path d="M{x} {y+18.5}h{w}" stroke="#6d5c44" stroke-width=".8" stroke-dasharray="1.500 2"/>'
def f1(e):
    o='<g transform="rotate(-1 186 118)"><rect x="6" y="9" width="360" height="219" rx="7" fill="url(#plo)" filter="url(#c2)"/><rect x="6" y="9" width="360" height="219" rx="7" filter="url(#sukc)" opacity=".5"/><path d="M186 9V228" stroke="#2a0705" stroke-width="5" opacity=".7"/>'
    o+='<path d="M13 15H183V222H13Q11 222 11 219V18Q11 15 13 15Z" fill="url(#pap)"/><path d="M189 15H359Q361 15 361 18V219Q361 222 359 222H189Z" fill="url(#pap)"/>'
    o+='<clipPath id="l1"><path d="M13 15H183V222H13Z"/></clipPath><clipPath id="l2"><path d="M189 15H359V222H189Z"/></clipPath><g clip-path="url(#l1)">'+gil(98,125,18,96,34)+'</g><g clip-path="url(#l2)">'+gil(274,150,18,96,34)+'</g>'
    o+='<rect x="150" y="15" width="33" height="207" fill="url(#zgl)"/><rect x="189" y="15" width="33" height="207" fill="url(#zgp)"/>'
    o+=T(97,37,'LEGITYMACJA','os',17,'#8c1c1c',700,'middle')+T(97,49,'Planer Robót Lokalnych','cp',9.5,'#3a3022',400,'middle')
    o+='<rect x="48" y="57" width="98" height="126" fill="#f7f1e2" filter="url(#c1)"/>'+zdj(e,52,61,90,118)
    if e: o+=okrag(142,170,29,'PLANER ROBÓT LOKALNYCH •','P.R.L.')
    o+=T(48 if e else 97,209,'Nr 000363','cp',12,'#a32020',700,'start' if e else 'middle')
    o+=linia(203,34,146,'Obywatelka',NI,700,13.5)+linia(203,71,146,'Stanowisko','planistka',700)+linia(203,108,146,'Wydziały','ogólny, domowy',700)+linia(203,145,146,'Wydano dnia','29 grudnia 2026',700)
    o+=T(203,184,'Ważna','os',8,'#6d5c44',500)+T(203,199,'bezterminowo','cp',10.5)
    if e: o+='<path d="M286 200C290 184 297 184 294 197C292 206 303 190 305 193C307 197 300 203 308 199C314 196 313 191 317 193C321 196 316 203 324 198C330 194 334 196 346 193" fill="none" stroke="#1f1b18" stroke-width="1.200" stroke-linecap="round"/>'
    return o+'<path d="M284 206H350" stroke="#6d5c44" stroke-width=".7"/>'+T(317,214,'podpis','os',7,'#6d5c44',500,'middle')+'</g>'
def zabki(x,y,w,h,k=5.2,g=1.5):
    p=[]; random.seed(3)
    nx,ny=round(w/k),round(h/k)
    f=lambda i: g if i%2 else 0
    for i in range(nx): p.append((x+w*i/nx,y+f(i)))
    for i in range(ny): p.append((x+w-f(i),y+h*i/ny))
    for i in range(nx): p.append((x+w-w*i/nx,y+h-f(i)))
    for i in range(ny): p.append((x+f(i),y+h-h*i/ny))
    return 'M'+'L'.join(f'{a+random.uniform(-.4,.4):.1f} {b+random.uniform(-.4,.4):.1f}' for a,b in p)+'Z'
def f2(e):
    o='<rect x="4" y="6" width="364" height="224" rx="3" fill="url(#alb)" filter="url(#c2)"/><rect x="4" y="6" width="364" height="224" rx="3" filter="url(#kart)" opacity=".35"/><rect x="4" y="6" width="26" height="224" fill="url(#zgp)" opacity=".9"/><path d="M25 6V230" stroke="#000" stroke-width="1.200" opacity=".5"/><path d="M26.500 6V230" stroke="#fff" stroke-width=".7" opacity=".12"/>'
    for y in (52,118,184): o+=f'<circle cx="15" cy="{y}" r="3" fill="#0c0a09"/><path d="M15 {y-28}V{y+28}" stroke="#8c1c1c" stroke-width="1.600"/>' if 0 else f'<circle cx="14.500" cy="{y}" r="3.500" fill="#0c0a09"/>'
    o+='<path d="M14.500 6V230" stroke="#a3261c" stroke-width="2.200" stroke-dasharray="7 .8"/>'
    X,Y,W,H=52,20,146,192
    o+=f'<g transform="rotate(-2 {X+W/2} {Y+H/2})">'
    if e: o+=f'<path d="{zabki(X,Y,W,H)}" fill="#f4ecd9" filter="url(#c2)"/>'+osoba(X+9,Y+9,W-18,H-18)+f'<path d="M{X+W-34} {Y+3}C{X+W-26} {Y+18} {X+W-16} {Y+24} {X+W-3} {Y+31}" stroke="#fff" stroke-width=".8" opacity=".7" fill="none"/>'
    else: o+=f'<rect x="{X+3}" y="{Y+3}" width="{W-6}" height="{H-6}" fill="#000" opacity=".18"/><rect x="{X+3}" y="{Y+3}" width="{W-6}" height="{H-6}" fill="none" stroke="#cfc3a8" stroke-width="1" stroke-dasharray="4 3" opacity=".6"/>'+puste(X+18,Y+16,W-36,H-32,'none','#d8ccb2','WKLEJ ZDJĘCIE')
    for a,b,r in ((X-3,Y-3,0),(X+W+3,Y-3,90),(X+W+3,Y+H+3,180),(X-3,Y+H+3,270)): o+=f'<g transform="translate({a} {b}) rotate({r})" filter="url(#c1)"><path d="M0 0H25L0 25Z" fill="#bfa67a"/><path d="M0 0H25L20 5H5V20L0 25Z" fill="#8f7649" opacity=".55"/></g>'
    o+='</g>'
    K='#ece2cc'
    o+=T(222,62,NI,'cp',14.5,K,700)+'<path d="M222 69C250 66 300 71 342 67" stroke="#ece2cc" stroke-width="1" fill="none" opacity=".6"/>'+T(222,86,'grudzień 2026','cp',12,'#cfc3a8')
    o+='<g transform="rotate(3 286 160)"><path d="M226 126H346V196H226Z" fill="url(#pap)" filter="url(#c1)"/><path d="M226 126H346M226 196H346" stroke="#1f1b18" stroke-width="0"/>'+T(286,144,'ZAKŁAD FOTOGRAFICZNY','os',9,'#8c1c1c',700,'middle')+'<path d="M236 149H336" stroke="#1f1b18" stroke-width=".8"/>'+T(236,163,'portret','cp',10.5)+T(336,163,'1 szt.','cp',10.5,a='end')+T(236,177,'retusz','cp',10.5)+T(336,177,'zbędny','cp',10.5,a='end')+T(286,190,'odebrano' if e else 'do odbioru','os',9.5,'#1f1b18',700,'middle')+'</g>'
    return o
def f3(e):
    y0,H=26,186
    o='<g transform="rotate(-1.500 186 118)"><path d="M-2 26L4 30L0 40L5 60L1 90L4 130L0 170L4 200L-2 212H372L368 200L373 170L369 130L373 90L368 60L372 26Z" fill="#17110d" filter="url(#c2)"/><path d="M0 26H372V212H0Z" fill="url(#fil)" opacity=".5"/>'
    for i in range(18):
        for y in (32,193): o+=f'<rect x="{8+i*20.6:.1f}" y="{y}" width="10" height="13" rx="2.500" fill="#d8cbb8"/><rect x="{8+i*20.6:.1f}" y="{y}" width="10" height="3" rx="1.500" fill="#000" opacity=".3"/>'
    for i,(x,n) in enumerate(((-66,28),(121,29),(308,30))):
        o+=f'<clipPath id="kl{i}{e}"><rect x="{max(x,5)}" y="59" width="{min(x+130,367)-max(x,5)}" height="121" rx="3"/></clipPath><g clip-path="url(#kl{i}{e})">'
        if i==1: o+=zdj(e,x,59,130,121)
        else: o+=(osoba(x,59,130,121)+f'<rect x="{x}" y="59" width="130" height="121" fill="#1a120b" opacity=".62"/>') if e else f'<rect x="{x}" y="59" width="130" height="121" fill="#3a2f26"/>'
        o+='</g>'
        o+=T((30,98,322)[i],56,str(n),'os',9.5,'#e0a04a',700,('start','end','start')[i])+(T(264,56,'29A','os',9.5,'#e0a04a',500) if i==1 else '')
    o+=T(40,190.5,'P.R.L. FILM','os',8.5,'#e0a04a',500)+T(270,190.5,'BEZPIECZNY','os',8.5,'#e0a04a',500)
    return o+'<path d="M114 55C150 50 220 53 257 52C262 90 260 150 258 187C215 190 150 187 115 189C111 150 113 90 116 50" fill="none" stroke="#c0281c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".88" filter="url(#kred)"/></g>'
def f4(e):
    X,Y,W,H=36,44,300,182
    o='<path d="M172 0H200L198 50H174Z" fill="url(#pask)"/><path d="M176 2V48M196 2V48" stroke="#d9c8a8" stroke-width=".8" stroke-dasharray="3 2" opacity=".6"/>'
    o+='<rect x="164" y="-4" width="44" height="13" rx="3" fill="url(#chr)" filter="url(#c1)"/><path d="M168 9L172 13H200L204 9Z" fill="#6e675b"/>'
    o+=f'<g filter="url(#c2)"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="12" fill="#efe6d2"/></g><rect x="{X+7}" y="{Y+7}" width="{W-14}" height="{H-14}" rx="6" fill="url(#pap)"/>'
    o+=f'<clipPath id="pp"><rect x="{X+7}" y="{Y+7}" width="{W-14}" height="{H-14}" rx="6"/></clipPath><g clip-path="url(#pp)"><rect x="{X+7}" y="{Y+7}" width="{W-14}" height="38" fill="url(#czw)"/>{gil(260,170,16,90,28,op=.13)}<path d="M{X+W-7} {Y+H-40}L{X+W-62} {Y+H-7}H{X+W-7}Z" fill="#8c1c1c"/></g>'
    o+=f'<rect x="166" y="{Y+5}" width="40" height="9" rx="4.500" fill="#1a1512"/><path d="M174 {Y+3}H198L197 {Y+15}Q186 {Y+20} 175 {Y+15}Z" fill="url(#pask)"/><circle cx="186" cy="{Y-10}" r="5" fill="url(#chr)" stroke="#3a3228" stroke-width=".6"/>'
    o+=T(X+18,Y+35,'PRZEPUSTKA','os',18,'#f6ecd2',700)+T(X+W-18,Y+34,'STAŁA','os',12,'#f6ecd2',500,'end')
    o+=f'<rect x="{X+16}" y="{Y+53}" width="88" height="113" fill="#f7f1e2" filter="url(#c1)"/>'+zdj(e,X+19,Y+56,82,107)
    x=X+118
    o+=linia(x,Y+62,164,'Obywatelka',NI,700,14)+linia(x,Y+98,164,'Wstęp na wydziały','wszystkie',700,12.5)
    o+=T(x,Y+134,'Numer','os',8,'#6d5c44',500)+T(x,Y+159,'00363','os',24,'#1f1b18',700)
    if e: o+=okrag(X+218,Y+138,26,'KONTROLA WEJŚĆ • P.R.L. •','29.XII',12,.78)
    # folia
    return o+f'<path d="M{X+12} {Y}H{X+120}L{X+50} {Y+H}H{X+12}Q{X} {Y+H} {X} {Y+H-12}V{Y+12}Q{X} {Y} {X+12} {Y}Z" fill="#fff" opacity=".1"/><path d="M{X+150} {Y}H{X+176}L{X+106} {Y+H}H{X+80}Z" fill="#fff" opacity=".1"/><rect x="{X+.8}" y="{Y+.8}" width="{W-1.6}" height="{H-1.6}" rx="11.500" fill="none" stroke="#fff" stroke-width="1.200" opacity=".7"/><rect x="{X+4}" y="{Y+4}" width="{W-8}" height="{H-8}" rx="9" fill="none" stroke="#7a6a50" stroke-width=".6" opacity=".5"/>'
DF='<svg style="position:absolute;width:0;height:0"><defs>'+rg('fbg',((0,'#e2d9c6'),(1,'#978b77')),'cx=".5" cy=".35" r=".8"')+rg('fwi',((0,'#000'),(1,'#000')),'cx=".5" cy=".45" r=".75"').replace('offset="0" stop-color="#000"','offset=".55" stop-color="#000" stop-opacity="0"').replace('offset="1" stop-color="#000"','offset="1" stop-color="#1a1008" stop-opacity=".5"')+lg('plo',((0,'#8c2018'),(1,'#5a100c')))+lg('alb',((0,'#403a35'),(1,'#2a2522')))+lg('pask',((0,'#6b3a20'),(.5,'#8a5030'),(1,'#5a2e18')),'x1="0" y1="0" x2="1" y2="0"')+lg('fil',((0,'#6d3a18',.5),(.5,'#2a1408',.1),(1,'#6d3a18',.5)))+lg('zgl',((0,'#3a2408',0),(1,'#3a2408',.38)),'x1="0" y1="0" x2="1" y2="0"')+lg('zgp',((0,'#3a2408',.42),(1,'#3a2408',0)),'x1="0" y1="0" x2="1" y2="0"')
DF+='<filter id="sukc"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" result="n"/><feDiffuseLighting in="n" surfaceScale="1" lighting-color="#b04a3a"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="kart"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="3" result="n"/><feDiffuseLighting in="n" surfaceScale=".9" lighting-color="#7a7067"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="kred" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.500"/></filter></defs></svg>'
L=[('F1','Legitymacja','otwarta książeczka, po dodaniu zdjęcia przybija się pieczęć i pojawia podpis',f1),('F2','Album rodzinny','czarna strona albumu, odbitka z ząbkami w papierowych narożnikach',f2),('F3','Klatka na kliszy','Twoje zdjęcie zakreślone czerwoną kredką, numer klatki to dzisiejszy dzień',f3),('F4','Przepustka zakładowa','karta w folii na skórzanym pasku z klipsem',f4)]
if __name__=='__main__':
    ark=lambda f,e: f'<div class="kar"><div class="han">„KRYZYS? TO TYLKO KOLEJNA OKAZJA!”</div><svg class="ff" viewBox="0 0 372 236">{f(e)}</svg><div class="prl">P.R.L</div><div class="lin"></div></div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(4,424px);gap:16px;padding:16px;width:1776px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 18px}}.ark2 .op{{min-height:34px}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px 12px;width:400px;box-sizing:border-box;border:1px solid #8a7f6e}}.han{{background:#8c1c1c;border:2px solid #2a2320;color:#efe5d5;font:500 15px Oswald;letter-spacing:.8px;text-align:center;padding:8px;transform:rotate(.4deg);margin-bottom:18px}}.ff{{display:block;width:372px;height:236px;overflow:visible}}.prl{{font:700 30px Oswald;color:#1c1917;margin-top:12px;line-height:34px}}.lin{{border-top:1px solid #8a7f6e;margin-top:6px}}</style>{D3}{DM}{DN}{DF}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Przed dodaniem zdjęcia","Po dodaniu zdjęcia"][e]}</div>{ark(f,e)}' for e in (0,1))+'</div>' for k,n,o,f in L)+'</div>')
