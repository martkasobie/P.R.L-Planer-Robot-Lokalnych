# Notatnik archiwalny, ekran po wejściu: 5 pomysłów (393x852)
import kwity, zeszyt
from telegram3 import *
import telegram3
kwity.q=3
RP='/home/claude/p.r.l-planer-robot-lokalnych/'
N=(('Lista na działkę','28 XII','#ogród','grabie, sznurek, nasiona rzodkiewki'),('Numer sprawy w urzędzie','25 XII','#ważne #urząd','GK.6220.14, pokój 12, pani Halina'),('Pomysł na prezent dla mamy','22 XII','#rodzina','szal wełniany albo herbata z cytryną'),('Ogórki małosolne','19 XII','#przetwory','koper, czosnek, łyżka soli na litr'),('Wymiary okna w kuchni','16 XII','#remont','120 na 145, karnisz 160'),('Książki do przeczytania','13 XII','','Lalka, Zły, Solaris'),('Naprawa odkurzacza','9 XII','#dom','punkt przy dworcu, do 16'))
FO=(('WSZYSTKIE AKTA',26),('GŁÓWNE AKTA',9),('DOM I OGRÓD',7),('PRZEPISY',6),('URZĘDY',4))
KRF=(222,206,170); CREM=(240,231,208)
def zdj_(p,box=None,skala=1): 
    i=Image.open(RP+p).convert('RGBA'); i=i.crop(box) if box else i; return i.resize((int(i.width*skala),int(i.height*skala)),Image.LANCZOS) if skala!=1 else i
def pros(w,h,r=2): return lambda d,s: d.rounded_rectangle((0,0,w*s,h*s),r*s,fill=255)
def ar(k,x,y,w,h,c,seed,f='pc',ms=None,br=(128,90,50),ex='',**e): return pl(k,lambda: arkusz(w,h,ms or pros(w,h),c,br,seed,**e),x,y,w,h,f,ex)
def deski(w,h,c=(92,58,34),seed=4,n=3): # drewno: deski poziome
    rng=np.random.default_rng(seed); W2,H2=int(w*2),int(h*2); y,x=np.mgrid[0:H2,0:W2]/2.; f=G(rng.standard_normal((H2,W2)),(3,90)); f/=f.std(); g=G(rng.standard_normal((H2,W2)),(.8,26)); g/=g.std(); d=h/n; nr=(y//d).astype(int); u=np.sin((y+f*5+nr*31)*.33)*.45+.3*f+.32*g; od=np.array([rng.uniform(.86,1.1) for _ in range(n+1)])[nr]; sz=np.minimum(y%d,d-y%d)
    k=np.array(c,float)*((1+.17*u)*od*(1-.6*np.clip(1-sz/1.6,0,1))+.06*np.clip(1-np.abs(y%d-2.6)/.8,0,1))[...,None]; r=np.hypot((x-w/2)/w,(y-h*.38)/h); k*=(1.18-.75*np.clip(r-.1,0,1))[...,None]; return Image.fromarray(np.clip(k,0,255).astype('uint8'))
def blacha(w,h,seed=6,c=(74,71,66)):
    rng=np.random.default_rng(seed); W2,H2=int(w*2),int(h*2); y,x=np.mgrid[0:H2,0:W2]/2.; k=np.array(c,float)*(1+.05*ss(rng,W2,H2,1)+.07*ss(rng,W2,H2,18)+.07*ss(rng,W2,H2,60))[...,None]; return Image.fromarray(np.clip(k,0,255).astype('uint8'))
def dymo(x,y,s,fs=12,c='#7c1b15',a='start',kol='#f4ead4',ls=1.6,h=None):
    w=len(s)*(fs*.47+ls)+16; h=h or fs*1.9; x=x-w/2 if a=='middle' else x-w if a=='end' else x
    return f'<g filter="url(#pc)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.500" fill="{c}"/><rect x="{x}" y="{y}" width="{w}" height="{h*.45}" rx="1.500" fill="#fff" opacity=".09"/></g>'+O(x+w/2+ls/2,y+h/2+fs*.36,s,fs,kol,'middle',700,ls)
def okucie(x,y,w,h,k,c=CREM,mos='zlt'): # metalowa ramka na etykietę
    return f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="4" fill="url(#{mos})" stroke="#1d140a" stroke-width=".7" filter="url(#pc)"/><rect x="{x-1.5}" y="{y-1.5}" width="{w+3}" height="{h+3}" rx="1.500" fill="#1d140a"/>'+ar(k,x,y,w,h,c,int(x+y),'zad')+f'<path d="M{x} {y}H{x+w}V{y+4}H{x}Z" fill="#000" opacity=".18"/>'
def lupa(x,y,k=BR,s=1): return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{k}" stroke-width="1.800" stroke-linecap="round"><circle r="5"/><path d="M3.700 3.700L8 8"/></g>'
def spinacz(x,y,ro=0,s=1): sp='M0 0V-17C0 -23.500 9 -23.500 9 -17V7C9 15.500 -3.500 15.500 -3.500 7V-12'; return f'<g transform="translate({x} {y}) rotate({ro}) scale({s})" fill="none" stroke-linecap="round"><path d="{sp}" stroke="#1a100a" stroke-width="2.200" opacity=".35" transform="translate(.7 1.100)"/><path d="{sp}" stroke="#5f584e" stroke-width="1.900"/><path d="{sp}" stroke="#cfc9bc" stroke-width="1.050"/></g>'
def ol(t): return f'<g filter="url(#olo)">{t}</g>'
def reczne(x,y,s,fs,k='#a3231b',a='start',ro=0,gr=.55): return f'<text x="{x}" y="{y}" text-anchor="{a}" transform="rotate({ro} {x} {y})" style="font-family:GRA,GRAE;font-size:{fs}px" fill="{k}" stroke="{k}" stroke-width="{gr}">{s}</text>'
def plo(x,y,s=.5,k='#a3231b'):
    q_=lambda d,w: f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) scale({s}) translate(-320.500 -83.500)">'+q_('M297 84C296 66 311 58 324 60C340 62 348 75 344 90C340 105 323 110 310 104C299 99 294 86 301 73C305 66 312 62 321 61',3)+q_('M307 84.500C313 83 326 84.500 334 83',4.4)+q_('M320.500 70.500C319.500 78 321.500 90 320 97.500',4.4)+'</g>'
kropki=lambda x,y,k='#5a4933': ''.join(f'<circle cx="{x}" cy="{y+i*5.5}" r="1.700" fill="{k}"/>' for i in (-1,0,1))
stan=lambda k='#e9dfca': O(26,30,'22:37',13,k,w=500)+f'<rect x="342" y="20" width="22" height="11" rx="2.500" fill="none" stroke="{k}"/><rect x="344" y="22" width="15" height="7" rx="1" fill="{k}"/>'
# ---------------------------------------------------- 1 wysunięta szuflada
PIN=1 # który wiersz jest przypięty
def e1(wtyk=None):
    o=IM(img('bl',lambda: blacha(393,852,c=(44,42,39))),0,0,393,852)+'<rect width="393" height="852" fill="url(#gl)"/>'+stan()
    o+=dymo(16,56,'WYJŚCIE',12)+okucie(146,57,226,24,'e1s',mos='stl')+lupa(160,67)+M(176,73.5,'szukaj w aktach',13,BR,w=400)
    kol=((168,142,96),(204,186,142),(150,118,76),(196,172,122),(214,196,154)); ta=(238,128,22,232,24)
    for i,(j,y) in enumerate(zip((4,3,2,1,0),(128,196,264,332,400))):
        H_=852-y; tx=ta[i]; W_=373
        if wtyk and wtyk[0]==j: o+=wtyk[1](y)
        def ms(d,s,tx=tx,H_=H_): d.polygon([(a*s,b*s) for a,b in ((0,26),(tx-8,26),(tx+2,0),(tx+126,0),(tx+136,26),(W_,26),(W_,H_),(0,H_))],fill=255)
        for z,dy in ((1,17),(2,13)): o+=ar(f'e1k{i}{z}',16+z*5,y+dy,W_-22-z*3,60,(238,230,208),200+i*3+z,'ws',ex=f'transform="rotate({(-.5,.4)[z-1]} 196 {y})"')
        o+=ar(f'e1t{i}',10,y,W_,H_,kol[i],210+i,'wn',ms,st=.9)+(f'<rect x="10" y="{y+40}" width="373" height="60" fill="url(#cd)" opacity=".55"/>' if j else '')
        o+=ar(f'e1l{i}',10+tx+12,y+5,104,19,CREM,220+i,'ws')+M(10+tx+64,y+18.6,FO[j][0] if j else 'WSZYSTKIE',12.5,CZ,'middle')
        if j: o+=O(26 if tx>60 else 365,y+48,f'{FO[j][1]} akt',12,'#3a2a18','start' if tx>60 else 'end',500,.6)
    o+=ar('e1p',30,452,333,262,CREM,231,'wn',zg=(('y',130,.5),),st=1)
    o+=M(46,477,'OSTATNIO WŁOŻONE',13.5,KR)+O(347,477,'26 akt',12,BR,'end',500,.6)+L(46,484,347,484,CZ,1)
    for i,n in enumerate(N[:4]): y=508+i*44; o+=M(46,y,n[0],14.5)+M(46,y+15,n[1]+'  '+n[2],11,BR,w=400)+kropki(344,y+2)+(L(46,y+24,347,y+24,BR,.6,'1 2') if i<3 else '')
    o+=spinacz(318,508+PIN*44,3,.8)+f'<image href="{uri(img("golab",lambda: zdj_("wszystkieakta.png")))}" x="292" y="371" width="78" height="78" filter="url(#ws)"/>'
    o+=f'<g filter="url(#wn)"><image href="{uri(img("front",lambda: zdj_("grafika/szuflada.webp",(0,150,1112,552))))}" x="-4" y="700" width="401" height="156" preserveAspectRatio="none"/></g>'
    return o+dymo(196.5,808,'+  ZAŁÓŻ NOWE AKTA',14,a='middle',h=30)
# ---------------------------------------------------- 2 segregator
def marmur(w,h):
    rng=np.random.default_rng(8); W2,H2=int(w*2),int(h*2); a=ss(rng,W2,H2,5); b=ss(rng,W2,H2,11); v=np.exp(-(a/.13)**2)+.7*np.exp(-(b/.09)**2)+.5*np.clip(ss(rng,W2,H2,2.2)-1.5,0,1); k=np.array((38,35,33.))+np.array((116,108,98.))*np.clip(v,0,1)[...,None]; return Image.fromarray(np.clip(k,0,255).astype('uint8'))
def e2():
    o=IM(img('marm',lambda: marmur(393,852)),0,0,393,852)+'<rect width="393" height="852" fill="#1a1613" opacity=".35"/>'+stan()
    za=((124,30,23),(196,160,92),(150,116,72),(112,100,84),(176,148,108)); NA=('WSZYSTKIE','GŁÓWNE','DOM','PRZEPISY','URZĘDY')
    for i in (4,3,2,1,0):
        y=112+i*112; o+=ar(f'e2z{i}',330,y,56,106,za[i],240+i,'wn',lambda d,s: d.rounded_rectangle((-20*s,0,56*s,106*s),9*s,fill=255),st=.7)+O(0,0,NA[i],13,'#f4ead4' if i in (0,3) else '#241a10','middle',700,1.2,f'transform="translate(368 {y+53}) rotate(90)"')
    o+=ar('e2z9',330,672,56,62,CREM,249,'wn',lambda d,s: d.rounded_rectangle((-20*s,0,56*s,62*s),9*s,fill=255),st=.7)+ol(plo(371,703,.46))
    def ms(d,s):
        d.rounded_rectangle((0,0,344*s,756*s),4*s,fill=255)
        for y in (150,560): d.ellipse((13*s,(y-6)*s,25*s,(y+6)*s),fill=0)
    for z in (2,1): o+=ar(f'e2p{z}',10+z*2,52+z*3,344,756,(226,214,188),250+z,'ws',ms)
    o+=ar('e2p0',10,50,344,756,(240,232,212),252,'wn',ms,zg=(('y',378,.5),),st=1)
    for y in (200,610): o+=f'<g filter="url(#wn)"><path d="M-6 {y+3}C4 {y-24} 30 {y-22} 29 {y+2}" stroke="#2a241c" stroke-width="8" fill="none"/><path d="M-6 {y+3}C4 {y-24} 30 {y-22} 29 {y+2}" stroke="url(#stl)" stroke-width="6.500" fill="none"/><path d="M-5 {y}C6 {y-24} 28 {y-22} 27.500 {y-2}" stroke="#fff" stroke-width="1.300" opacity=".55" fill="none"/></g>'
    t=O(48,84,'NOTATNIK ARCHIWALNY',19,CZ,ls=.8)+O(48,99,'SPIS TREŚCI • 26 AKT',9.5,BR,w=500,ls=1)+L(48,108,338,108,s=1.6)+L(48,111,338,111,s=.5)+''.join(L(48,226+i*66,338,226+i*66,'#9a8a72',.7) for i in range(7))+L(48,146,338,146,'#9a8a72',.9); o+=DR(t)
    o+=lupa(56,126)+M(73,132,'szukaj w aktach',13.5,BR,w=400)
    for i,n in enumerate(N): y=177+i*66; o+=M(48,y,n[0],15.5)+M(48,y+17,n[3][:31]+('…' if len(n[3])>31 else ''),12,'#4a3c2c',w=400)+M(48,y+34,n[1]+('  '+n[2] if n[2] else ''),11,BR,w=400)+kropki(331,y+10)
    o+=spinacz(306,188+PIN*66,3,1.1)
    o+=ar('e2n',48,694,278,46,CREM,260,'pc',ex='transform="rotate(-.6 187 717)"')+ol(plo(73,717,.62)+reczne(100,723,'załóż nowe akta',23))
    return o+dymo(40,762,'WYJŚCIE',13)+O(338,780,'STR. 1 Z 4',11,BR,'end',500,.8)
# ---------------------------------------------------- 3 katalog z kartami
def e3():
    o=IM(img('des',lambda: deski(393,852,(98,60,34),5,4)),0,0,393,852)+stan()+f'<rect x="18" y="126" width="357" height="640" rx="4" fill="#150c06" filter="url(#wn)"/><rect x="18" y="126" width="357" height="640" rx="4" fill="none" stroke="#c08a50" stroke-opacity=".25" stroke-width="1.500"/>'
    o+=okucie(24,56,220,36,'e3e')+M(134,71,'NOTATNIK',13.5,CZ,'middle')+M(134,86,'ARCHIWALNY  A–Ż',13.5,CZ,'middle')+f'<g filter="url(#wn)"><circle cx="312" cy="74" r="20" fill="url(#zlt)" stroke="#2a1a0c"/><circle cx="312" cy="74" r="14.500" fill="url(#zet)" stroke="#5c431b" stroke-width=".7"/></g>'+lupa(310.5,72.5,'#3a2610',1.15)
    NA=(('WSZYSTKIE',26),('GŁÓWNE',118),('DOM',196),('PRZEPISY',252)); 
    for i in (3,2,1,0):
        n_,x=NA[i]; w=len(n_)*8.2+18; o+=ar(f'e3z{i}',x,136,w,40,((124,30,23),(206,186,142),(190,164,116),(206,186,142))[i],270+i,'ws',lambda d,s,w=w: d.polygon([(a*s,b*s) for a,b in ((0,40),(5,0),(w-5,0),(w,40))],fill=255))+M(x+w/2,152,n_,13,'#f4ead4' if i==0 else CZ,'middle')
    o+=ar('e3zz',334,136,32,40,CREM,279,'ws')+M(350,153,'…',15,CZ,'middle')
    for i,n in enumerate(N[:6]):
        y=162+i*82; h=852-y if 0 else 600-(i*82)+(0); h=766-y-(0); x=26+(i%2)*2; ro=(-.3,.25,-.15,.35,-.25,.1)[i]
        def ms(d,s,h=h): d.rounded_rectangle((0,0,339*s,h*s),3*s,fill=255)
        o+=f'<g transform="rotate({ro} 196 {y})">'+ar(f'e3k{i}',x,y,339,h,((238,228,202),(232,218,186),(242,234,212))[i%3],280+i,'wn',ms,st=.9)+L(x+8,y+30,x+331,y+30,KR,.9)+L(x+58,y+6,x+58,y+78,KR,.9)+''.join(L(x+8,y+30+k*17,x+331,y+30+k*17,'#a89a80',.5) for k in (1,2))
        o+=M(x+66,y+23,n[0],15)+M(x+66,y+43.5,(n[3] if len(n[3])<34 else n[3][:32]+'…'),11.5,'#4a3c2c',w=400)+M(x+66,y+60.5,n[2] or 'bez działu',11,BR,w=400)+reczne(x+33,y+23,n[1].split()[0],21,CZ,'middle',-3,.4)+M(x+33,y+44,n[1].split()[1],11.5,BR,'middle',400)+kropki(x+323,y+15)+'</g>'
    o+=f'<path d="M314 243L330 243L330 274L322 267L314 274Z" fill="{KR}" filter="url(#ws)" transform="translate(0 {(PIN-1)*82})"/>'
    y=662; o+=ar('e3n',24,y,345,104,(244,237,217),291,'wn',lambda d,s: (d.rounded_rectangle((0,0,345*s,104*s),3*s,fill=255),d.ellipse((163*s,68*s,181*s,86*s),fill=0)))+L(32,y+30,361,y+30,KR,.9)+ol(plo(56,y+26-9,.0)+plo(60,y+50,.62)+reczne(88,y+57,'nowa karta',25))
    o+=f'<g filter="url(#wn)"><rect x="6" y="735" width="381" height="8" rx="4" fill="url(#kor)"/><circle cx="14" cy="739" r="9" fill="url(#zlt)" stroke="#2a1a0c" stroke-width=".7"/><circle cx="379" cy="739" r="9" fill="url(#zlt)" stroke="#2a1a0c" stroke-width=".7"/></g>'
    return o+okucie(138,790,117,28,'e3w')+M(196.5,809,'WYJŚCIE',15,KR,'middle')
# ---------------------------------------------------- 4 teczka wiązana
def e4():
    o=IM(img('bl4',lambda: blacha(393,852,9,(58,50,42))),0,0,393,852)+stan()
    zt=((150,120,80),(204,184,140),(172,146,100),(196,170,124)); NA=(('URZĘDY',290),('PRZEPISY',196),('DOM',134),('GŁÓWNE',46))
    for i,(n_,x) in enumerate(NA): w=len(n_)*8+20; o+=ar(f'e4z{i}',8+i*2,50+i*7,377-i*4,300,zt[i],300+i,'wn',lambda d,s,x=x-8-i*2,w=w: d.polygon([(a*s,b*s) for a,b in ((0,22),(x-6,22),(x,0),(x+w,0),(x+w+6,22),(400,22),(400,300),(0,300))],fill=255))+M(x+w/2,65+i*7,n_,12.5,CZ,'middle')
    o+=ar('e4o',4,96,385,748,(178,150,108),310,'wn',st=1.2,zg=(('x',14,.7),))
    for y in (300,): # tasiemki
        o+=f'<g filter="url(#ws)"><path d="M0 {y}C40 {y-10} 20 {y+14} 52 {y+4}" stroke="#c9b48a" stroke-width="8" fill="none"/></g>' if 0 else ''
    o+=ar('e4a',20,112,353,640,(241,233,213),311,'wn',zg=(('y',318,.7),('x',176,.6)),plamy=((280,560,30),),st=1.1)
    kl=lambda y: y; t=O(36,146,'NOTATNIK ARCHIWALNY',21,CZ,ls=.8)+O(36,162,'WYKAZ AKT W TECZCE „WSZYSTKIE”',9.5,BR,w=500,ls=.9)+f'<rect x="34" y="204" width="325" height="424" fill="none" stroke="{CZ}" stroke-width="1.500"/>'+L(34,224,359,224,s=1)+L(64,204,64,628,s=.7)+L(300,204,300,628,s=.7)+''.join(L(34,224+i*57.7,359,224+i*57.7,s=.6) for i in range(1,7))
    t+=O(49,218,'LP.',9.5,BR,'middle',500,.5)+O(74,218,'TYTUŁ I TREŚĆ',9.5,BR,w=500,ls=.9)+O(329,218,'DATA',9.5,BR,'middle',500,.9); o+=DR(t)
    o+=lupa(44,184)+M(60,190,'szukaj w aktach',13.5,BR,w=400)+L(36,196,240,196,BR,.7,'1 2')
    for i,n in enumerate(N): y=246+i*57.7; o+=M(49,y+4,f'{i+1}.',13.5,a='middle',w=400)+M(72,y,(n[0] if len(n[0])<25 else n[0][:23]+'…'),14.8)+M(72,y+15,n[3][:30]+('…' if len(n[3])>30 else ''),11.3,'#4a3c2c',w=400)+M(72,y+28,n[2],10.5,BR,w=400)+M(329,y,n[1].split()[0],16,a='middle')+M(329,y+13,n[1].split()[1],11,BR,'middle',400)+f'<g transform="translate(329 {y+24}) rotate(90)">{kropki(0,0)}</g>'
    o+=ol(f'<path transform="translate(0 {(PIN-1)*57.7})" d="M70 308.500C120 306.500 220 307.500 280 306" stroke="#a3231b" stroke-width="1.700" fill="none" stroke-linecap="round"/><path d="M289 291l3.200 7.200 7.600.6-5.800 5 1.900 7.400-6.900-4-6.500 4.200 1.700-7.600-5.800-4.900 7.700-.8Z" transform="translate(-6 -6) scale(1)" fill="none" stroke="#a3231b" stroke-width="0"/>')
    o+=f'<g filter="url(#ste)" opacity=".85"><g transform="translate(300 174) rotate(-8)"><rect x="-52" y="-15" width="104" height="28" fill="none" stroke="{CZ}" stroke-width="2.200"/><rect x="-48.500" y="-11.500" width="97" height="21" fill="none" stroke="{CZ}" stroke-width=".7"/>{O(0,5.5,"ARCHIWUM",16,CZ,"middle",700,1.5)}</g></g>'
    o+=ol(plo(60,690,.72)+reczne(94,698,'załóż nowe akta',27,ro=-1)+'<path d="M94 707C150 704 220 706 268 702" stroke="#a3231b" stroke-width="2" fill="none" stroke-linecap="round"/>')
    # tasiemka przez dół teczki, wyjście na naklejce
    o+=f'<g filter="url(#wn)"><path d="M-6 792C90 786 150 800 188 793C240 786 330 800 400 790" stroke="#8f7a54" stroke-width="13" fill="none"/><path d="M-6 792C90 786 150 800 188 793C240 786 330 800 400 790" stroke="#d2bf96" stroke-width="11" fill="none"/><path d="M-6 789C90 783 150 797 188 790C240 783 330 797 400 787" stroke="#fff" stroke-width="1" opacity=".3" stroke-dasharray="1 1.500" fill="none"/></g>'
    return o+ar('e4w',137,772,119,42,(124,30,23),320,'wn',st=.7,ex='transform="rotate(-1.500 196 793)"')+f'<g transform="rotate(-1.500 196 793)"><rect x="142" y="777" width="109" height="32" fill="none" stroke="#f3e4c2" stroke-width=".9"/>{O(196.5,799,"WYJŚCIE",17,"#f3e4c2","middle",700,1.6)}</g>'
# ---------------------------------------------------- 5 notatki na biurku
def e5():
    o=IM(img('biu',lambda: deski(393,852,(104,66,38),12,5)),0,0,393,852)+stan()
    o+=f'<image href="{uri(img("tabl",lambda: zdj_("grafika/szuflada.webp",(62,214,1050,376))))}" x="10" y="48" width="373" height="61" preserveAspectRatio="none" filter="url(#wn)"/>'
    x=12
    for i,(n_,c) in enumerate((('WSZYSTKIE','#7c1b15'),('GŁÓWNE','#2f2823'),('DOM','#2f2823'),('PRZEPISY','#2f2823'),('URZĘDY','#2f2823'))): w=len(n_)*(12*.47+1.2)+16; o+=dymo(x,122,n_,12,c,ls=1.2); x+=w+6
    kr_=lambda w,h,k,seed: pl(k,lambda: papier(w,h,dict(L='tnij',G='rwij',P='tnij',D='rwij'),'krata',seed,((('y',h*.5,1),)),None,.6)[0],0,0,w,h)
    P=((10,160,182,150,'krata',-1.6),(203,154,180,166,'masz',1.3),(12,322,178,156,'karta',1.1),(202,332,182,142,'linia',-1.2),(10,490,184,146,'szary',-.8),(204,486,178,152,'krata',1.6))
    for i,(x,y,w,h,typ,ro) in enumerate(P):
        n=N[i]; zeszyt_=typ in ('krata','linia')
        o+=f'<g transform="rotate({ro} {x+w/2} {y+h/2})">'
        if zeszyt_: o+=f'<g filter="url(#wn)">'+IM(img(f'e5n{i}',lambda: (setattr(zeszyt,'Q',4),papier(w,h,dict(L='tnij',G='rwij' if i==0 else 'tnij',P='tnij',D='rwij'),'krata' if typ=='krata' else ('l',19,44,22),40+i,(('y',h*.5,1),),None,.6)[0],setattr(zeszyt,'Q',8))[1]),x-3,y-3,w+6,h+6)+'</g>'
        else: o+=ar(f'e5n{i}',x,y,w,h,{'masz':(240,231,208),'karta':(226,206,162),'szary':(206,196,176)}[typ],330+i,'wn',zg=(('y',h*.55,.7),),st=1)
        sl=n[0].split(); l1=''; li=[]
        for s_ in sl:
            if len(l1)+len(s_)>(15 if not zeszyt_ else 16): li.append(l1.strip()); l1=''
            l1+=s_+' '
        li.append(l1.strip()); tr=n[3].split(); l1=''; lt=[]
        for s_ in tr:
            if len(l1)+len(s_)>(19 if not zeszyt_ else 21): lt.append(l1.strip()); l1=''
            l1+=s_+' '
        lt.append(l1.strip()); X=x+(14 if typ!='linia' else 30)
        if zeszyt_: kk='#241d16'; o+=''.join(reczne(X,y+33+k*21,s_,22,KR if k<9 else kk,gr=.6) for k,s_ in enumerate(li))+''.join(reczne(X,y+33+len(li)*21+k*18,s_,17,kk,gr=.35) for k,s_ in enumerate(lt[:3]))
        else: o+=''.join(M(X,y+31+k*18,s_,15.5) for k,s_ in enumerate(li))+''.join(M(X,y+36+len(li)*18+k*15,s_,12.3,'#3f3225',w=400) for k,s_ in enumerate(lt[:3]))
        o+=O(X,y+h-13,n[1],12,BR,w=500,ls=.5)+kropki(x+w-14,y+h-19)
        o+='</g>'
    px,py=((293,160),(103,328))[PIN-1]; o+=f'<g filter="url(#wn)"><circle cx="{px}" cy="{py}" r="7.500" fill="url(#emC)"/><circle cx="{px-2}" cy="{py-2.5}" r="2.200" fill="#fff" opacity=".5"/></g>'
    o+=ar('e5q',10,652,184,120,(238,228,202),350,'wn',ex='transform="rotate(1 102 700)"')+f'<g transform="rotate(1 102 700)">'+M(24,684,'Naprawa',15.5)+M(24,702,'odkurzacza',15.5)+M(24,722,'punkt przy dworcu',12.3,'#3f3225',w=400)+'</g>'
    o+=ar('e5p',206,652,176,120,(242,234,212),351,'wn',ex='transform="rotate(-1.300 294 700)"')+ol(plo(294,692,1.0)+reczne(294,746,'nowa notatka',22,a='middle',ro=-2))
    o+='<rect x="0" y="762" width="393" height="90" fill="url(#dn)"/>'
    return o+dymo(14,796,'WYJŚCIE',14,h=30)+okucie(150,800,222,23,'e5s')+lupa(163,809.5)+M(180,816.5,'szukaj w aktach',13.5,BR,w=400)
DA='''<svg width="0" height="0" style="position:absolute"><defs><filter id="zad"><feOffset/></filter><linearGradient id="gl" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset=".2" stop-color="#000" stop-opacity="0"/></linearGradient><linearGradient id="cd" x2="0" y2="1"><stop offset="0" stop-color="#1a0f05" stop-opacity="0"/><stop offset="1" stop-color="#1a0f05" stop-opacity=".75"/></linearGradient><linearGradient id="dn" x2="0" y2="1"><stop offset="0" stop-color="#120904" stop-opacity="0"/><stop offset=".5" stop-color="#120904" stop-opacity=".72"/><stop offset="1" stop-color="#120904" stop-opacity=".9"/></linearGradient></defs></svg>'''
EK=(('1  Wysunięta szuflada',e1),('2  Segregator',e2),('3  Katalog z kartami',e3),('4  Teczka z wykazem',e4),('5  Notatki na biurku',e5))
def zdj5(plik,ek=EK,kol=3):
    import subprocess,time
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1)
    try:
        h=''.join(f'<div class="t"><b>{t}</b><svg viewBox="0 0 393 852" width="393" height="852" style="display:block;border-radius:26px;box-shadow:0 0 0 7px #17130f,0 10px 26px rgba(0,0,0,.5)">{f()}</svg></div>' for t,f in ek)
        open('/home/claude/wid/_ar.html','w').write(f"<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}{FN}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}body{{margin:0;background:#8a857c}}#o{{padding:24px 30px 34px;display:grid;grid-template-columns:repeat({kol},393px);gap:26px 38px;width:max-content}}.t b{{display:block;font:700 28px Os,Oswald;color:#f6efde;margin:0 0 14px}}</style>{D3}{mech.DM}{DE}{DEZ}{kwity.DK}{DA}<div id=o>{h}</div>")
        with sync_playwright() as p: b=p.chromium.launch(); g=b.new_page(viewport={'width':1400,'height':2000},device_scale_factor=1.5); g.goto('http://localhost:8790/_ar.html'); g.wait_for_timeout(2500); g.locator('#o').screenshot(path=plik); b.close()
    finally: srv.kill()
if __name__=='__main__': zdj5('/home/claude/Notatnik archiwalny - 5 pomyslow.png'); print(Image.open('/home/claude/Notatnik archiwalny - 5 pomyslow.png').size)
