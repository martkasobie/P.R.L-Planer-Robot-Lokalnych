# Kalendarz 20A–20E: wydzieranka z przedszkola, scena zmienia się z porą roku (Z zima, W wiosna, L lato, J jesień), postarzona
import math,random
from kalend3 import *
RE,CK2,MD,KE,OL2,OL3,BZ,SN='#9a3f2b','#2b2622','#c9973f','#efe2c2','#7f7a45','#9c9558','#6e4a2c','#f6f0e1'
NIE={'Z':'#958b7b','W':'#e4d7b4','L':'#e2bd6c','J':'#d8c49a'}; ZIE={'Z':SN,'W':OL3,'L':OL2,'J':'#8d5c32'}; WZG={'Z':'#d9cfbb','W':'#b3a868','L':'#c79a3c','J':'#b87a34'}
def W(d,k,t='',e=1): return f'<g transform="{t}">'+(f'<g filter="url(#vwy)"><path d="{d}" fill="#f7efdc" stroke="#f7efdc" stroke-width="3"/></g>' if e else '')+f'<g filter="url(#vwz)"><path d="{d}" fill="{k}"/></g></g>'
ko=lambda r: f'M-{r} 0a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 -{2*r} 0'
tr=lambda x,y,s=1,a=0: f'translate({x} {y}) rotate({a}) scale({s})'
g=lambda t,s: f'<g transform="{t}">{s}</g>'
nx=lambda x,y,s,f,k,a='middle': f'<g filter="url(#vtx)">'+tx(x,y,s,f,k,a)+'</g>'
def konf(n,k,x0,x1,y0,y1,sd=3,r=2.6): # krążki z dziurkacza
    R=random.Random(sd); return '<g filter="url(#vcn)">'+''.join(f'<circle cx="{R.uniform(x0,x1):.0f}" cy="{R.uniform(y0,y1):.0f}" r="{R.uniform(r*.7,r*1.25):.1f}" fill="{k if isinstance(k,str) else R.choice(k)}"/>' for _ in range(n))+'</g>'
def slon(x,y,r,k=MD): return ''.join(W(f'M-4 -{r+4}L4 -{r+5}L1 -{r+15}Z',k,tr(x,y,1,i*30+8)) for i in range(12))+W(ko(r),k,tr(x,y))
chm=lambda x,y,s,k=KE: W('M-26 6C-32 -4 -20 -12 -12 -8C-8 -20 10 -20 12 -8C24 -12 30 2 22 8Z',k,tr(x,y,s))
def jodla(x,y,s,p):
    k='#57532f' if p!='J' else '#4f4a2c'; o=W('M-4 0V-14H4V0Z',BZ)
    for yy,w,h in ((-10,24,24),(-26,19,22),(-41,13,22)):
        o+=W(f'M-{w} {yy}L0 {yy-h}L{w} {yy}Z',k)
        if p=='Z': o+=W(f'M-{w*.52:.0f} {yy-h*.52:.0f}L0 {yy-h-2}L{w*.52:.0f} {yy-h*.5:.0f}L{w*.2:.0f} {yy-h*.42:.0f}L-{w*.15:.0f} {yy-h*.3:.0f}Z',SN,e=0)
    return g(tr(x,y,s),o)
def drzewo(x,y,s,p):
    o=W('M-14 4C-8 -34 -12 -54 -24 -70L-54 -86L-50 -94L-24 -84L-30 -122L-21 -124L-12 -84L4 -110L-2 -140L7 -142L14 -114L34 -130L40 -123L16 -98L6 -68C8 -58 10 -52 12 -50L46 -70L51 -62L16 -36C14 -24 16 -10 20 4Z',CK2 if p in 'ZW' else BZ)
    if p=='Z':
        for a,b,w,r in ((-40,-93,22,24),(-27,-125,9,-5),(3,-143,9,0),(27,-130,20,-38),(32,-68,24,-30),(-6,-94,14,-50)): o+=W(f'M-{w/2} 2Q0 -9 {w/2} 1Q0 5 -{w/2} 2Z',SN,tr(a,b,1,r))
    if p=='W':
        R=random.Random(5)
        for a,b in ((-52,-92),(-38,-88),(-28,-122),(-22,-104),(4,-140),(8,-122),(36,-127),(24,-112),(48,-68),(30,-58),(-12,-90),(-40,-78)):
            o+=W('M0 0C5 -7 12 -6 14 0C10 5 4 5 0 0Z',R.choice((OL2,OL3)),tr(a,b,.9,R.randint(0,360)))
            if R.random()<.75: o+=W(ko(5),R.choice((SN,'#e8c878')),tr(a+R.randint(-7,7),b+R.randint(-7,5)))
    if p=='L':
        for a,b,r,k in ((-34,-92,30,OL2),(30,-96,31,OL2),(-2,-122,34,OL3),(-4,-88,26,OL3),(34,-66,18,OL2)): o+=W(ko(r),k,tr(a,b))
        for a,b in ((-44,-96),(-22,-78),(-8,-128),(18,-110),(38,-88),(6,-92),(-26,-110)): o+=W(ko(5.5),RE,tr(a,b))
    if p=='J':
        R=random.Random(9)
        for i in range(34):
            a=R.uniform(0,6.28);r=R.uniform(8,56); o+=W('M-7 1C-4 -8 5 -8 8 0C4 7 -4 7 -7 1Z',R.choice((RE,MD,'#b86a2c','#7a4a2a',MD)),tr(round(-2+math.cos(a)*r*1.05),round(-94+math.sin(a)*r*.8),1,R.randint(0,360)))
        for a,b in ((-44,6),(-26,8),(34,5),(50,9),(-58,-20),(56,-24)): o+=W('M-7 1C-4 -8 5 -8 8 0C4 7 -4 7 -7 1Z',R.choice((RE,MD)),tr(a,b,1,R.randint(0,360)))
    return g(tr(x,y,s),o)
def domek(x,y,s,p):
    o=W('M14 -52V-78H24V-46Z',BZ)+W('M-30 0V-36H30V0Z',KE if p!='Z' else MD)+W('M-38 -34L0 -66L38 -34Z',RE)
    if p=='Z': o+=W('M-36 -38L0 -69L36 -38L26 -40L16 -46L6 -44L-6 -50L-16 -44L-26 -42Z',SN)+W('M12 -80H26V-75H12Z',SN,e=0)
    o+=W('M-6 0V-22H8V0Z',CK2,e=0)+W('M-24 -14V-27H-12V-14Z',MD if p!='Z' else '#f1d58f',e=0)+W('M15 -14V-27H26V-14Z',MD if p!='Z' else '#f1d58f',e=0)
    if p in 'ZJ': o+=W('M18 -82C12 -94 26 -98 22 -108C20 -118 36 -122 44 -118C36 -112 34 -108 34 -102C34 -92 24 -92 26 -82Z','#c9bfab' if p=='Z' else '#9f9483')
    return g(tr(x,y,s),o)
def balwan(x,y,s,d=None):
    o=W('M-44 -52L-74 -78L-70 -82L-60 -74L-60 -86L-55 -86L-53 -68L-40 -57Z',BZ)+W('M44 -52L76 -72L74 -77L62 -70L64 -82L59 -83L54 -66L41 -58Z',BZ)
    o+=W(ko(46),SN,tr(0,-40))+W(ko(27),SN,tr(0,-104))
    o+=W('M-24 -84C-8 -76 10 -76 25 -85L27 -77C20 -74 16 -72 14 -71L17 -57L6 -55L4 -69C-8 -69 -18 -72 -26 -76Z',RE)+''.join(W('M0 0h12v4h-12z',MD,tr(a,b,1,r),0) for a,b,r in ((4,-63,-12),))
    o+=W('M-22 -124L-20 -130L-15 -130L-17 -152L15 -154L16 -131L21 -131L22 -125Z',CK2)+W('M-17 -138L16 -139L16 -132L-16 -131Z',RE,e=0)
    o+=''.join(W(ko(3),CK2,tr(a,b),0) for a,b in ((-9,-110),(9,-110)))+W('M-3 -105L22 -100L-3 -97Z','#c26a2a')+''.join(W(ko(1.6),CK2,tr(a,b),0) for a,b in ((-9,-92),(-3,-89),(4,-89),(10,-92)))
    return g(tr(x,y,s),o+(nx(0,-11,d,'400 50px Brus',RE) if d else ''))
def ptaszek(x,y,s,d=None): # wiosenny ptak na gałązce, ma datę na brzuchu
    o=W('M-86 6C-40 0 40 4 90 -8L91 -1C40 12 -40 9 -86 14Z',BZ)+W('M40 -34L88 -58L84 -44L96 -38L82 -32L84 -20L42 -22Z',CK2)
    o+=W('M-58 -70C-54 -104 -10 -110 4 -88C40 -86 62 -56 52 -28C40 0 -8 8 -34 -8C-56 -22 -62 -46 -58 -70Z',RE)+W('M-38 -44C-34 -68 14 -70 26 -44C28 -16 0 -6 -14 -8C-32 -12 -40 -28 -38 -44Z',KE)
    o+=W('M-56 -82L-82 -74L-55 -68Z',MD)+W(ko(6),KE,tr(-38,-84),0)+W(ko(3),CK2,tr(-39,-84),0)+W('M-14 -2v10h4v-10zM10 -2v9h4v-9z',MD,e=0)
    for a,b,r,k in ((-72,2,200,OL2),(-60,14,120,OL3),(66,-8,-50,OL2),(78,6,60,OL3),(34,10,80,OL2)): o+=W('M0 0C7 -9 18 -8 22 0C16 8 6 7 0 0Z',k,tr(a,b,1,r))
    for a,b in ((-80,-6),(56,14),(84,-16)): o+=W(ko(7),SN,tr(a,b))+W(ko(2.5),MD,tr(a,b),0)
    return g(tr(x,y,s),o+(nx(-6,-22,d,'400 46px Brus',RE) if d else ''))
def slonecz(x,y,s,d=None):
    o=W('M-5 60C-2 20 -2 -10 -4 -60L4 -60C6 -10 6 20 6 60Z',OL2)+W('M2 40C18 14 44 14 60 26C44 48 20 50 2 40Z',OL3)+W('M-2 26C-16 6 -40 4 -56 14C-42 36 -20 38 -2 26Z',OL2)
    o+=''.join(W('M-10 -36C-12 -58 -4 -70 0 -76C6 -70 12 -58 10 -36Z',(MD,'#d9ae55')[i%2],tr(0,-76,1,i*25.7)) for i in range(14))+W(ko(42),BZ,tr(0,-76))
    return g(tr(x,y,s),o+(nx(0,-59,d,'400 50px Brus','#f1dca6') if d else ''))
def jez(x,y,s,d=None):
    R=random.Random(4); o=''
    for i in range(15):
        a=math.radians(8+i*11.8); o+=W('M-9 0L0 -26L9 0Z',(BZ,CK2,'#8a5a34')[i%3],tr(round(10-math.cos(a)*62),round(-22-math.sin(a)*48),1,round(-82+i*11.8)))
    o+=W('M-52 0C-60 -52 -20 -76 14 -72C56 -68 78 -36 74 0Z',BZ)+W('M-34 2C-44 -26 -66 -20 -92 -6C-96 0 -90 4 -84 4Z',KE)+W(ko(5),CK2,tr(-92,-3),0)+W(ko(3),CK2,tr(-62,-14),0)
    o+=W(ko(15),RE,tr(44,-88))+W('M0 0C4 -8 12 -8 15 -3C10 3 4 4 0 0Z',OL2,tr(45,-102))+W('M-7 1C-4 -8 5 -8 8 0C4 7 -4 7 -7 1Z',MD,tr(-20,-86,1.7,-20))
    o+=W('M-40 0h16v7h-16zM40 0h16v7h-16z',KE)
    return g(tr(x,y,s),o+(nx(14,-14,d,'400 52px Brus','#f1dca6') if d else ''))
BOH={'Z':balwan,'W':ptaszek,'L':slonecz,'J':jez}
def tlo4(p,h=214,ho=150): return f'<rect width="370" height="{h}" fill="{NIE[p]}"/>'+W(f'M-10 {ho+6}C50 {ho-28} 110 {ho-20} 170 {ho+2}S300 {ho-34} 380 {ho-8}V{h+10}H-10Z',WZG[p])
grunt=lambda p,ho=170,h=214: W(f'M-10 {ho}C70 {ho-10} 130 {ho+8} 200 {ho}S320 {ho-10} 380 {ho+2}V{h+10}H-10Z',ZIE[p])
def opad(p,sd=3,h=205):
    if p=='Z': return konf(46,SN,4,366,4,h,sd)
    if p=='J': return ''.join(W('M-7 1C-4 -8 5 -8 8 0C4 7 -4 7 -7 1Z',k,tr(x,y,.85,a)) for x,y,a,k in ((160,40,20,RE),(192,150,70,MD),(20,60,-30,MD),(178,96,140,'#b86a2c')))
    return ''
kar30=lambda x,y,p,s=1: W('M-46 38L-49 -37L-10 -39L-8 -26L12 -40L48 -38L50 37L16 40L-8 31L-14 38Z',CK2,tr(x,y,s,-2))+nx(x,y+27*s,'30',f'400 {76*s:.0f}px Brus','#f1dca6')
pasek=lambda x,y,s,k,kt,w=74,fs=27: W(f'M-{w} -14L{w-3} -17L{w} 15L-{w-3} 17Z',k,tr(x,y,1,-1))+nx(x,y+9,s,f'400 {fs}px Brus',kt)
# A plakat z drzewem
def sA(p):
    o=tlo4(p)+(chm(140,34,.8) if p in 'WL' else '')
    o+=(slon(288,82,62) if p=='L' else W(ko(66),RE,tr(284,82)))+jodla(214,164,.62,p)+grunt(p)+drzewo(86,176,1.02,p)+opad(p)
    if p=='Z': o+=balwan(164,192,.38)
    if p=='W': o+=''.join(W('M0 0L-2 -14H2ZM-7 -12L-8 -24L-3 -19L0 -26L4 -19L8 -24L7 -12Z',k,tr(x,y,.85)) for x,y,k in ((152,192,RE),(170,196,MD),(188,190,RE)))
    if p=='L': o+=slonecz(172,176,.3)+slonecz(192,182,.24)
    if p=='J': o+=jez(176,194,.3)
    return o+kar30(284,82,p)+pasek(284,186,'ŚRODA',RE if p!='L' else KE,KE if p!='L' else RE)
# B krajobraz z domkiem
def sB(p):
    o=tlo4(p,214,132)+(W(ko(20),'#e9dcb8',tr(330,36)) if p=='Z' else slon(326,40,19 if p!='J' else 15,MD if p!='L' else RE))+(chm(216,34,.9) if p!='Z' else chm(238,30,.85,'#b9ad99'))
    o+=jodla(40,150,.9,p)+jodla(76,156,.7,p)+W('M-10 162C70 140 140 150 210 160S330 150 380 156V230H-10Z',ZIE[p])
    o+=domek(150,170,1,p)+drzewo(300,184,.74,p)+jodla(212,164,.6,p)
    pl=''.join(W('M-3 0V-22L0 -27L4 -22V0Z',BZ if p!='W' else KE,tr(18+i*15,204)) for i in range(6)); o+=pl+W('M10 192H102V196H10Z',BZ if p!='W' else KE)
    if p=='Z': o+=balwan(238,206,.34)+opad(p,8)
    if p=='W': o+=ptaszek(236,190,.28)+konf(16,(SN,MD,RE),120,360,186,210,2,3)
    if p=='L': o+=''.join(slonecz(x,y,.26) for x,y in ((214,190),(232,196),(250,190)))
    if p=='J': o+=jez(238,204,.3)+opad(p)
    return o+W('M-34 24L-36 -25L34 -27L37 23L4 27Z',KE,tr(58,48,1,-4))+nx(57,65,'30','400 52px Brus',RE)+pasek(142,46,'środa',CK2,'#f1dca6',40,24)
# C zegar pór roku
PO=[('Z','ZIMA'),('W','WIOSNA'),('L','LATO'),('J','JESIEŃ')]
def sC(p):
    cx,cy,R=185,134,122; o='<rect width="370" height="268" fill="#cdbb93"/>'+W(ko(R+7),CK2,tr(cx,cy))
    for i,(q,n) in enumerate(PO):
        a=-90+i*90; pt=lambda r,d: (r*math.cos(math.radians(a+d-90)),r*math.sin(math.radians(a+d-90)))
        A,B=pt(R,1.500),pt(R,88.500); k={'Z':'#958b7b','W':'#e4d7b4','L':'#dfb355','J':'#b87a34'}[q]
        o+=W(f'M{pt(5,45)[0]:.0f} {pt(5,45)[1]:.0f}L{A[0]:.0f} {A[1]:.0f}A{R} {R} 0 0 1 {B[0]:.0f} {B[1]:.0f}Z',k,tr(cx,cy))
    f='<g opacity="{}">{}</g>'
    e={'Z':konf(20,SN,90,178,30,122,4,2.4)+balwan(108,120,.44)+jodla(162,72,.6,'Z'),
       'W':ptaszek(246,92,.42)+''.join(W('M0 0L-2 -14H2ZM-7 -12L-8 -24L-3 -19L0 -26L4 -19L8 -24L7 -12Z',k,tr(x,y,.8)) for x,y,k in ((208,124,RE),(222,126,MD))),
       'L':slon(279,170,12,RE)+slonecz(232,206,.42),'J':drzewo(140,214,.5,'J')+jez(118,196,.26)}
    for q,_ in PO: o+=f.format(1 if q==p else .8,e[q])
    for (x,y,r),(q,n) in zip(((84,66,-48),(286,66,48),(290,206,-46),(80,206,46)),PO): pass
    i='ZWLJ'.index(p); o+=g(f'translate({cx} {cy}) rotate({-45+i*90})',W('M-7 14L-4.500 -40L-14 -38L0 -64L14 -40L4.500 -40L7 14Z',RE))+f'<circle cx="{cx}" cy="{cy+1.5}" r="8" fill="#000" opacity=".35"/><circle cx="{cx}" cy="{cy}" r="7.500" fill="{MD}" stroke="#6e4a2c"/><circle cx="{cx-2}" cy="{cy-2}" r="2" fill="#fff" opacity=".6"/>'
    o+=W('M-34 26L-36 -27L34 -29L37 25L4 29Z',KE,tr(40,38,1,-4))+nx(39,56,'30','400 54px Brus',RE)+W('M-34 13L-33 -14L33 -15L34 14Z',CK2,tr(332,26,1,3))+nx(332,34,'środa','400 24px Brus','#f1dca6')
    o+=W('M-32 19L-33 -20L31 -21L33 20Z',KE,tr(38,240,1,2))+tx(38,236,'wschód','400 15px Brus',CK2)+tx(38,253,'7:45','400 18px Brus',RE)+W('M-32 19L-33 -20L31 -21L33 20Z',KE,tr(332,240,1,-2))+tx(332,236,'zachód','400 15px Brus',CK2)+tx(332,253,'15:31','400 18px Brus',RE)
    return o
# D bohater pory roku, data na brzuchu
def sD(p):
    o=tlo4(p,214,160)+grunt(p,182)+(chm(46,30,.7,'#b9ad99' if p=='Z' else KE))+opad(p,12)
    o+={'Z':balwan(106,200,1.12,'30'),'W':ptaszek(108,150,1.12,'30')+'','L':slonecz(108,150,1.08,'30'),'J':jez(112,192,1,'30')}[p]
    if p=='W': o+=W('M-6 60C-4 20 -8 -10 -20 -40L-12 -42C0 -14 4 20 8 60Z',BZ,tr(38,166))
    for i,(a,b) in enumerate((('środa','30 grudnia'),)): o+=W('M-78 25L-80 -27L76 -29L79 26L10 30Z',CK2 if p!='J' else CK2,tr(278,48,1,2))+nx(278,62,'środa','400 46px Brus','#f1dca6')
    for i,(a,b) in enumerate((('wschód','7:45'),('zachód','15:31'),('dzień','364.'))): y=102+i*31; o+=W('M-72 12L-74 -13L70 -14L73 13Z',KE,tr(284,y,1,(-1)**i*1.2))+tx(220,y+6,a,'400 18px Brus',CK2,'start')+tx(348,y+6,b,'400 20px Brus',RE,'end')
    return o
# E okno przedszkola
def sE(p):
    w=f'<rect x="20" y="14" width="330" height="170" fill="{NIE[p]}"/>'+g('translate(0 -8)',W('M-10 146C50 118 120 124 180 144S300 112 380 136V230H-10Z',WZG[p])+domek(104,150,.62,p)+W('M-10 156C70 140 140 158 210 150S330 146 380 156V230H-10Z',ZIE[p])+drzewo(292,180,.84,p)+jodla(250,164,.6,p))+(slon(196,48,15) if p in 'WL' else W(ko(15),'#e9dcb8',tr(202,42)) if p=='Z' else chm(196,40,.7,'#9f9483'))+(balwan(212,172,.36) if p=='Z' else jez(210,172,.28) if p=='J' else '')+opad(p,21,170)
    o=f'<rect width="370" height="222" fill="#cdbb93"/><clipPath id="vok{p}"><rect x="20" y="14" width="330" height="170"/></clipPath><g clip-path="url(#vok{p})">{w}</g>'
    for d in ('M8 4H362V20H8Z','M8 4H22V192H8Z','M348 4H362V192H348Z','M179 14H191V186H179Z','M18 88H352V97H18Z'): o+=W(d,BZ)
    o+=W('M0 182H370V200H0Z','#8a5f38')
    # firanka w kratkę
    zs=lambda s: g(f'translate({0 if s>0 else 370} 0) scale({s} 1)',W('M2 2H128C120 34 86 48 62 60C40 72 30 100 26 128L2 130Z',KE)+'<clipPath id="vfi"><path d="M2 2H128C120 34 86 48 62 60C40 72 30 100 26 128L2 130Z"/></clipPath><g clip-path="url(#vfi)" opacity=".75">'+''.join(f'<path d="M{i*13} 0V130M0 {i*13}H130" stroke="#a9742a" stroke-width="5" opacity=".6"/>' for i in range(11))+'</g>')
    o+=zs(1)+zs(-1)
    o+=kar30(185,58,p,.78)+pasek(185,112,'środa',KE,RE,44,24)
    y=184
    if p=='Z': o+=g(tr(52,y,1),W('M-18 0L-20 -28H18L16 0Z',RE)+W('M16 -22C30 -24 30 -6 15 -6L16 -11C22 -11 22 -18 16 -17Z',RE)+W('M-8 -34C-14 -44 0 -46 -6 -58L-1 -58C6 -46 -6 -44 -2 -34ZM6 -34C1 -42 12 -46 7 -54L12 -54C18 -46 6 -42 11 -34Z',KE,e=0))
    if p=='W': o+=g(tr(66,y),W('M-14 0L-18 -30H16L13 0Z',MD)+''.join(W(f'M-2 -28L{a} -76L{a+4} -76L3 -28Z',BZ)+''.join(W(ko(4.2),SN,tr(a*q+2,-28-48*q)) for q in (.45,.7,.95)) for a in (-20,-2,18)))
    if p=='L': o+=g(tr(66,y),slonecz(-10,-34,.42)+slonecz(14,-26,.36)+W('M-16 0L-19 -28H17L15 0Z',KE))
    if p=='J': o+=g(tr(62,y),W(ko(13),RE,tr(-12,-12))+W(ko(13),MD,tr(14,-12))+W(ko(13),RE,tr(2,-33))+W('M0 0C4 -8 12 -8 15 -3C10 3 4 4 0 0Z',OL2,tr(3,-46)))
    o+=g(tr(314,y),W('M-20 0C-24 -20 -12 -26 -6 -30L-10 -44L-2 -38L8 -38L15 -45L12 -28C24 -20 24 -6 20 0Z',CK2)+W('M18 -4C36 -6 38 -26 30 -34L35 -36C46 -22 40 2 18 1Z',CK2)+f'<circle cx="-2" cy="-31" r="1.700" fill="{MD}"/><circle cx="6" cy="-31" r="1.700" fill="{MD}"/>')
    return o
def karta(kl,f,h,s2,ex=''):
    vb=lambda p,w: f'<svg viewBox="0 0 370 {h}" width="{w}" height="{w*h/370:.0f}" style="display:block">{f(p)}</svg>'
    d=inf('zd').replace('</div>','<p class="zr">364. dzień roku</p></div>') if s2==2 else inf('zd',0) if s2==0 else inf('zd',0).replace('</div>','<p class="zr">364. dzień roku</p></div>')
    return f'<div class="v {kl}">{ex}{vb("Z",370)}{strz(G)}{siatka()}{d}<u class="vst"></u></div><div class="vpo">'+''.join(f'<div>{vb(p,118)}<span>{n}</span></div>' for p,n in (('W','wiosna'),('L','lato'),('J','jesień')))+'</div>'
tas=lambda x,y,a: f'<i class="vta" style="left:{x}px;top:{y}px;transform:rotate({a}deg)"></i>'
pin=lambda x,y: f'<i class="vpi" style="left:{x}px;top:{y}px"></i>'
CV='''.v{position:relative;background:#eee0bd;box-shadow:0 2px 5px rgba(50,35,15,.45)}.v>svg{position:relative}
.vst{position:absolute;inset:0;z-index:5;pointer-events:none;mix-blend-mode:multiply;background:radial-gradient(ellipse at 74% 78%,rgba(150,105,50,.07) 0 5%,rgba(150,105,50,.17) 6%,transparent 7.300%),radial-gradient(ellipse at 9% 93%,rgba(150,105,50,.28),transparent 17%),radial-gradient(ellipse at 97% 4%,rgba(150,105,50,.3),transparent 15%),linear-gradient(90deg,rgba(140,95,45,.32),transparent 7% 93%,rgba(140,95,45,.32)),linear-gradient(0deg,rgba(140,95,45,.34),transparent 5% 96%,rgba(140,95,45,.26)),url(papier.png) 0 0/300px,#fbf3e0}
.vst:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent 49.6%,rgba(90,60,30,.17) 49.95%,transparent 50.4%),linear-gradient(0deg,transparent 49.75%,rgba(90,60,30,.15) 49.95%,transparent 50.250%)}
.v .qms{background:#9a3f2b;color:#f1e3bf}.v .qms b{font:400 25px Brus;text-transform:none;letter-spacing:.5px}.v .qgr>b{font:400 18px/25px Brus;text-transform:none;border-color:#2b2622}.v .qd em{font:400 20px/21px Brus;color:#2b2622}.v .qwe,.v .qwe em{color:#9a3f2b!important}.v .qd{border-right:0;border-color:#c2ab7c}.v .zd{background:#dfcb9c;border-color:#a08a5c}.v .zd p{border-color:#a08a5c!important}.v .zr{grid-column:1/-1;border-left:0!important;border-top:1px solid #a08a5c;font-size:11.500px;color:#4a3d2a;padding:2px 0 3px}.v .zd small{color:#4a3d2a}.v .qd .qsw{background:#dcbd7c}
.vpo{display:grid;grid-template-columns:repeat(3,118px);gap:8px;margin-top:13px}.vpo div{background:#eee0bd;padding:0;box-shadow:0 1px 3px rgba(50,35,15,.45);position:relative}.vpo svg{filter:sepia(.18)}.vpo span{display:block;font:400 16px/21px Brus;text-align:center;color:#2b2622}
.vta{position:absolute;width:62px;height:20px;z-index:7;background:rgba(214,178,98,.72);box-shadow:0 1px 2px rgba(50,35,15,.3);border:solid rgba(150,110,50,.25);border-width:0 1px}.vpi{position:absolute;width:11px;height:11px;border-radius:50%;z-index:7;background:radial-gradient(circle at 35% 30%,#d9704f,#9a3f2b 50%,#5a1c10);box-shadow:1px 3px 3px rgba(40,20,8,.5)}
.vB .qms{background:none;color:#2b2622;border-bottom:2px solid #9a3f2b;margin:0 8px}.vC .qms{background:#2b2622}.vD{border-radius:14px}.vD>svg:first-child{border-radius:14px 14px 0 0}.vD .vst{border-radius:14px}.vD .zd{border-radius:0 0 14px 14px}.vD{outline:7px solid #a87f4d;outline-offset:-1px;margin:7px}.vD>svg:first-of-type{width:356px;height:206px}.vD .qms{background:#c9973f;color:#2b2622}.vE .qms{background:#6e4a2c}'''
DV='<svg style="position:absolute;width:0;height:0"><defs><filter id="vwy" x="-25%" y="-25%" width="150%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".16" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" result="d"/><feDropShadow in="d" dx=".7" dy="1.400" stdDeviation=".8" flood-color="#2a1c0c" flood-opacity=".5"/></filter><filter id="vwz" x="-25%" y="-25%" width="150%" height="150%"><feTurbulence type="fractalNoise" baseFrequency=".14" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.600"/></filter><filter id="vtx" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.600"/></filter><filter id="vcn"><feDropShadow dx=".4" dy=".9" stdDeviation=".4" flood-color="#2a1c0c" flood-opacity=".5"/></filter></defs></svg>'
L=[('20A','Plakat z drzewem','Twoje drzewo, przyklejone pożółkłą taśmą',lambda: karta('vA',sA,214,2,tas(-20,-4,-38)+tas(328,-4,38))),
('20B','Krajobraz z domkiem','obrazek przypięty pinezkami',lambda: karta('vB',sB,214,2,pin(5,5)+pin(354,5))),
('20C','Zegar pór roku','strzałka przesuwa się na kolejną porę',lambda: karta('vC',sC,268,1)),
('20D','Bohater pory roku','bałwan, ptak, słonecznik i jeż z datą na brzuchu',lambda: karta('vD',sD,214,0)),
('20E','Okno przedszkola','za szybą zmienia się pora roku',lambda: karta('vE',sE,196,2))]
if __name__=='__main__':
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}{CK}{CZ2}{FY}{CV}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px;margin-bottom:9px}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DZ}{DZ2}{DZ3}{DV}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar">{f()}</div></div>' for k,n,o,f in L)+'</div>')
