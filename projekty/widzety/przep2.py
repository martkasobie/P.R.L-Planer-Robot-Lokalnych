# Przepustki ze spinaczem i agrafką: 5 wydań
import przep
from przep import *
def spinacz(x,y,rot=0,k=1.0,kol=('#5f5a53','#b9b3a7'),rdza=0):
    d='M10 13V31a3.500 3.500 0 0 1-7 0V8a5.500 5.500 0 0 1 11 0V34a7.500 7.500 0 0 1-15 0V13'
    t=f'translate({x} {y}) rotate({rot}) scale({k}) translate(-6.500 -3)'
    o=f'<path d="{d}" transform="translate(1.200 1.800) {t}" fill="none" stroke="#2a1c0c" stroke-width="2.400" opacity=".22"/>'
    if rdza: o+=f'<path d="{d}" transform="{t}" fill="none" stroke="#8a4a18" stroke-width="5" opacity=".2"/>'
    return o+f'<g transform="{t}" fill="none" stroke-linecap="round"><path d="{d}" stroke="{kol[0]}" stroke-width="2.300"/><path d="{d}" stroke="{kol[1]}" stroke-width=".9"/></g>'
def agrafka(x,y,rot=0,k=1.0,a=16,b=50): # a..b: odcinek igły schowany pod papierem
    g,j='#5f5a53','#bdb7ab'
    dr=lambda d,w=2.2: f'<path d="{d}" stroke="{g}" stroke-width="{w}"/><path d="{d}" stroke="{j}" stroke-width="{w*.4:.1f}"/>'
    o=f'<g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-34 -6)" fill="none" stroke-linecap="round"><path d="M10 2.500H60M10 12H{a}M{b} 12H58" stroke="#2a1c0c" stroke-width="2.500" opacity=".2" transform="translate(1 2)"/>'
    o+=dr('M8 1.500H58C66 1.500 69 4 69 7A4.200 4.200 0 1 1 64.800 2.800')+dr(f'M8 11H{a}',1.9)+dr(f'M{b} 11H62',1.9)
    o+=f'<ellipse cx="{a}" cy="11" rx="2" ry="1.500" fill="#3a2a16" opacity=".7"/><ellipse cx="{b}" cy="11" rx="2" ry="1.500" fill="#3a2a16" opacity=".7"/>'
    return o+f'<path d="M12 -1.500H3Q-2 -1.500 -2 6T3 13.500H10Q13 13.500 13 10.500T9.500 7.500Q8 6 9.500 4.500T13 1.500T12 -1.500Z" fill="#9c968a" stroke="{g}" stroke-width="1"/><path d="M1 2Q0 6 1 10" stroke="#e0dace" stroke-width="1"/></g>'
def q1(e): # karta w linie, zdjęcie na spinaczu
    X,Y,W,H=26,22,320,190
    o=''.join(f'<path d="M{X} {Y+64+i*21}H{X+W}" stroke="#6d6250" stroke-width=".6" opacity=".45"/>' for i in range(6))+f'<path d="M{X} {Y+43}H{X+W}" stroke="{CZ}" stroke-width="1.100" opacity=".8"/>'
    o+=T(X+126,Y+34,'PRZEPUSTKA','os',19,K,700)+T(X+W-16,Y+33,'Nr 00363','cp',11.5,CZ,700,'end')
    for i,(a,b) in enumerate((('imię i nazwisko',NI),('wstęp','wszystkie wydziały'),('wydano','29 grudnia 2026'))): o+=T(X+126,Y+60+i*42,a,'cp',9,'#5f5240')+T(X+128,Y+81+i*42,b,'cp',14 if i<1 else 12.5,K,700 if i<1 else 400)
    if e: o+=okrag(X+284,Y+150,22,'PLANER ROBÓT LOKALNYCH •','P.R.L.',10,.6)
    return karton('q1'+str(e),X,Y,W,H,'#e9dec5',o,1,-.6)+fot(e,X+20,Y+6,90,122,-2.5,4)+spinacz(X+36,Y-4,-4,1.05)
def q2(e): # plakietka na agrafce
    X,Y,W,H=56,16,260,196
    o=fot(e,X+18,Y+48,88,118)+T(X+120,Y+66,'PRZEPUSTKA','os',20,CZ,700)+f'<path d="M{X+120} {Y+73}H{X+W-16}" stroke="{CZ}" stroke-width="1.300"/>'
    o+=T(X+120,Y+92,'obywatelka','cp',9,'#5f5240')+T(X+120,Y+108,NI,'cp',14,K,700)+T(X+120,Y+154,'363','os',42,K,700)+T(X+190,Y+140,'wydział','cp',9,'#5f5240')+T(X+190,Y+153,'każdy','cp',12.5,K,700)
    o+=T(X+18,Y+184,'nosić w widocznym miejscu','cp',10,'#5f5240')
    if e: o+=stp(X+214,Y+178,'29.XII',-6,12)
    return karton('q2'+str(e),X,Y,W,H,'#e6dabd',o,3,-1,12)+agrafka(X+W/2,Y+20,-2,1.35,17,49)
def q3(e): # przepustka dzienna: czerwony spinacz
    X,Y,W,H=26,20,320,190
    o=T(X+20,Y+36,'PRZEPUSTKA DZIENNA','os',18,K,700)+f'<path d="M{X+20} {Y+44}H{X+196}" stroke="{K}" stroke-width="1.300"/>'
    o+=T(X+20,Y+100,'29','os',50,CZ,700)+T(X+78,Y+78,'grudnia','cp',14,K,700)+T(X+78,Y+97,'wtorek','cp',13,'#5f5240')
    o+=wpis(X+20,Y+122,176,'dla',NI,14)+T(X+20,Y+173,'Nr 00363 • ważna do północy','cp',10,'#5f5240')
    if e: o+=stp(X+252,Y+160,'WEJŚCIE',-6,14)
    return karton('q3'+str(e),X,Y,W,H,'#d9c08a',o,2,.6,brud=.26)+fot(e,X+214,Y+8,88,120,2.5,4)+spinacz(X+288,Y+1,4,1.05,('#8c1f18','#d0594c'))
def q4(e): # zdjęcie przypięte agrafką w poprzek
    X,Y,W,H=30,14,312,200
    o=f'<rect x="{X+8}" y="{Y+8}" width="{W-16}" height="{H-16}" fill="none" stroke="#4a4334" stroke-width=".9"/><rect x="{X+11}" y="{Y+11}" width="{W-22}" height="{H-22}" fill="none" stroke="#4a4334" stroke-width=".5"/>'
    o+=T(X+128,Y+42,'PRZEPUSTKA','cp',20,K,700)+T(X+128,Y+58,'Planer Robót Lokalnych','cp',10,'#4a4334')
    o+=wpis(X+128,Y+80,164,'okaziciel(ka)'.replace('okaziciel(ka)','okazicielka'),NI,14)+wpis(X+128,Y+114,164,'funkcja','planistka',12.5,400)+T(X+128,Y+176,'№ 00363','cp',17,'#7c1f18',700)
    if e: o+=okrag(X+264,Y+164,23,'PLANER ROBÓT LOKALNYCH •','P.R.L.',-10,.62)
    return karton('q4'+str(e),X,Y,W,H,'#c9c4a4',o,5,.5,4,.3)+fot(e,X+24,Y+34,86,116,-3,5)+agrafka(X+64,Y+32,-12,1.15,15,51)
def q5(e): # dwie kartki spięte starym spinaczem
    X,Y,W,H=22,28,300,180
    t=f'<g transform="rotate(3.500 200 110)"><rect x="{X+36}" y="{Y-10}" width="296" height="{H-2}" fill="#cbb994" filter="url(#c1)"/>'+'</g>'
    o=fot(e,X+18,Y+22,84,112)+T(X+116,Y+38,'PRZEPUSTKA','os',20,K,700)+T(X+116,Y+53,'z odpisem do akt','cp',10,'#5f5240')
    o+=wpis(X+116,Y+76,166,'wystawiona na',NI,14)+wpis(X+116,Y+110,166,'dnia','29.XII.2026 r.',12.5,400)+T(X+18,Y+160,'Nr 00363','cp',15,CZ,700)
    if e: o+=stp(X+236,Y+158,'WAŻNA',-5,14)
    return t+karton('q5'+str(e),X,Y,W,H,'#ece2ca',o,4,-1,4,.32)+spinacz(X+W-44,Y-9,7,1.3,('#6d4a1c','#b98a45'),1)
L=[('S1','Karta ze spinaczem','kartoteka w linie, zdjęcie wpięte pod spinacz',q1),('S2','Plakietka na agrafce','jak do ubrania, z dużym numerem',q2),('S3','Przepustka dzienna','data zmienia się codziennie, czerwony spinacz',q3),('S4','Zdjęcie na agrafce','oliwkowy karton, zdjęcie przypięte na skos',q4),('S5','Z odpisem','dwie kartki spięte starym, rdzewiejącym spinaczem',q5)]
if __name__=='__main__': open('bud.html','w').write(ark(L))
