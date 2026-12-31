# Kwity i bilety, nowe komplety: Meldunek 362x180 i Dyscyplina 264x180 (margines 6)
import zeszyt
from zeszyt import *
q=5
def ss(rng,w,h,s): a=G(rng.standard_normal((h,w)),s,mode='nearest'); return (a-a.mean())/a.std()
def arkusz(w,h,maska,baza,brud,seed,zg=(),plamy=(),st=.9,grub=0,gil=None,pasy=()):
    """papier: maska(draw) rysuje kształt w pikselach q; zg: zgięcia ('x'|'y',pozycja), pasy: (x0,y0,x1,y1,kolor,krycie) druk"""
    rng=np.random.default_rng(seed); W2,H2=int(w*q),int(h*q); y,x=np.mgrid[0:H2,0:W2]; x=(x+.5)/q; y=(y+.5)/q
    M=Image.new('L',(W2*2,H2*2),0); maska(ImageDraw.Draw(M),q*2); M=M.resize((W2,H2),Image.LANCZOS); m=np.asarray(M,float)/255; d=DT(np.pad(m>.5,1))[1:-1,1:-1]/q
    k=np.ones((H2,W2,3))*np.array(baza,float); k*=(1+.016*ss(rng,W2,H2,.8)+.02*ss(rng,W2,H2,2.5)+.018*ss(rng,W2,H2,q*9))[...,None]
    f=Image.new('L',(W2,H2),0); df=ImageDraw.Draw(f) # włókna
    for _ in range(int(w*h/42)): a,b,l,o=rng.random()*W2,rng.random()*H2,rng.uniform(4,16),rng.random()*6.3; df.line((a,b,a+l*math.cos(o),b+l*math.sin(o)),fill=int(rng.uniform(25,85)))
    f=np.asarray(f.filter(ImageFilter.GaussianBlur(.5)),float)[...,None]/255; k=k*(1-f*.5)+np.array(brud,float)*f*.5
    zu=np.clip(.80+.20*ss(rng,W2,H2,1.1)+.10*ss(rng,W2,H2,q*2),.25,1) # nierówny druk
    if gil:
        im=Image.new('L',(W2*2,H2*2),0); dg=ImageDraw.Draw(im); c,(gx0,gy0,gx1,gy1),al=gil
        for j in range(16): dg.line([((X)*q*2,((gy0+gy1)/2+(gy1-gy0)*.46*math.sin(X/17+j*.39)*math.cos(X/61+j*.2))*q*2) for X in np.arange(gx0,gx1,.8)],fill=255,width=3)
        g=np.asarray(im.resize((W2,H2),Image.LANCZOS),float)/255*zu*al; k=k*(1-g[...,None])+np.array(c,float)*g[...,None]
    for (a,b,c,e,kol,al) in pasy: g=((x>=a)&(x<=c)&(y>=b)&(y<=e))*np.clip(al*(.55+.55*zu),0,1); k=k*(1-g[...,None])+np.array(kol,float)*g[...,None]
    for (o,p,s) in zg:
        l=(x-p if o=='x' else y-p)+.3*np.sin((y if o=='x' else x)/11)+.12*ss(rng,W2,H2,3); k*=(1-.24*s*np.exp(-((l-.3)/.38)**2)+.12*s*np.exp(-((l+.4)/.4)**2))[...,None]; wy=(np.exp(-(l/.5)**2)*np.clip(ss(rng,W2,H2,4)*.6-.2,0,1)*s*.7)[...,None]; k=k*(1-wy)+np.array((250,244,230.))*wy
    for (a,b,r) in plamy: u=np.hypot(x-a,y-b)+1.0*ss(rng,W2,H2,q*3); g=(.10*(u<r)+.20*np.exp(-((u-r)/.9)**2))[...,None]; k=k*(1-g)+np.array(brud,float)*g
    e=np.clip(1-d/9,0,1)**1.6*np.clip(.6+.35*ss(rng,W2,H2,q*3),0,1)*st*.5; k=k*(1-e[...,None])+np.array(brud,float)*e[...,None]
    r=np.clip(1-d/(1.1+.7*np.clip(ss(rng,W2,H2,q*1.5),0,3)),0,1)*np.clip(ss(rng,W2,H2,q*2)*.7+.25,0,1)*st; k=k*(1-.55*r[...,None])+np.array((248,241,226.))*.55*r[...,None]
    gy,gx=np.gradient(G(m,1.2)); k*=np.clip(1-(gx*.5+gy*.9)*.9,.7,1.15)[...,None]
    return Image.fromarray(np.dstack([np.clip(k,0,255),m*255]).astype('uint8'),'RGBA')
KR='#96201a'; CZ='#211b16'; BR='#5a4933'
def O(x,y,s,fs,kol=CZ,a='start',w=700,ls=0,ex=''): return f'<text class="os" x="{x}" y="{y}" style="font-size:{fs}px;font-weight:{w};letter-spacing:{ls}px" text-anchor="{a}" fill="{kol}" {ex}>{s}</text>'
def M(x,y,s,fs,kol=CZ,a='start',w=700,ex=''): return f'<text class="cp" x="{x}" y="{y}" style="font-size:{fs}px;font-weight:{w}" text-anchor="{a}" fill="{kol}" {ex}>{s}</text>'
def S_(x,y,s,fs,kol=CZ,a='start',ls=0,ex=''): return f'<text x="{x}" y="{y}" style="font:700 {fs}px \'Old Standard TT\';letter-spacing:{ls}px" text-anchor="{a}" fill="{kol}" {ex}>{s}</text>'
def DR(t): # drobny druk zostaje prawie cały, duży jest bardziej starty
    import re
    cz=re.findall(r'<text.*?</text>|<path.*?/>|<rect.*?/>|<g .*?</g>',t,flags=re.S); mal=lambda c: '<text' in c and float(re.search(r'font-size:([\d.]+)|700 ([\d.]+)px',c).group(1) or 99)<11
    return '<g filter="url(#drm)">'+''.join(c for c in cz if mal(c))+'</g><g filter="url(#drk)">'+''.join(c for c in cz if not mal(c))+'</g>'
def L(x1,y1,x2,y2,kol=CZ,s=.8,d=''): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{kol}" stroke-width="{s}" fill="none" {f"stroke-dasharray=\"{d}\"" if d else ""}/>'
def kw(x,y,b=11,kol=CZ): return f'<rect x="{x}" y="{y}" width="{b}" height="{b}" fill="none" stroke="{kol}" stroke-width="1.200"/>'
def plus(x,y,r=15,styl='cz'):
    ob={'cz':('url(#zlt)','url(#emC)','#fbf1dc'),'mo':('url(#kor)','url(#zet)','#7d1712'),'ba':('url(#stl)','url(#emB)','#f6ecd4')}[styl]; a=r*.42
    o=f'<g transform="translate({x} {y})"><circle r="{r}" fill="{ob[0]}" filter="url(#pc)" stroke="#2a1a0c" stroke-width=".5"/><circle r="{r*.86}" fill="{ob[1]}" stroke="#1d0d06" stroke-opacity=".55" stroke-width=".7"/>'
    if styl=='mo': o+=''.join(f'<circle r=".75" cy="-{r*.74:.1f}" transform="rotate({i*18})" fill="#5c431b" opacity=".75"/>' for i in range(20))+f'<circle r="{r*.62}" fill="none" stroke="#5c431b" stroke-width=".6" opacity=".7"/>'
    o+=f'<path d="M-{a} .7H{a}M0 {-a+.7}V{a+.7}" stroke="#000" stroke-opacity=".4" stroke-width="{r*.2}" stroke-linecap="round"/><path d="M-{a} 0H{a}M0 -{a}V{a}" stroke="{ob[2]}" stroke-width="{r*.2}" stroke-linecap="round"/>'
    return o+(f'<path d="M-{r*.6} -{r*.28}A{r*.68} {r*.68} 0 0 1 {r*.1} -{r*.66}" stroke="#fff" stroke-width="{r*.09}" opacity=".45" fill="none" stroke-linecap="round"/>' if styl!='mo' else '')+'</g>'
def bebny(x,y,s,kr=18,h=30):
    o=f'<rect x="{x-3}" y="{y-3}" width="{kr*len(s)+4.5}" height="{h+6}" rx="3" fill="#1c1917" filter="url(#pc)"/><rect x="{x-2.5}" y="{y-2.5}" width="{kr*len(s)+3.5}" height="{h+5}" rx="3" fill="none" stroke="#6b645b"/>'
    for i,z in enumerate(s): c='url(#bcz)' if i>=len(s)-2 else 'url(#bsz)' if z==':' else 'url(#bbi)'; o+=f'<rect x="{x+i*kr}" y="{y}" width="{kr-1.5}" height="{h}" rx="1" fill="{c}"/>'+M(x+i*kr+(kr-1.5)/2,y+h/2+kr*.52,z,kr*1.62,'#f7f1e3' if i>=len(s)-2 else '#1c1917','middle')
    return o
DK='''<svg width="0" height="0" style="position:absolute"><defs><filter id="drk" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.3 2.2" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
<filter id="drm" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.75" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter><filter id="ste" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="3" seed="3" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.6 2.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
<radialGradient id="emC" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#c43a2e"/><stop offset=".55" stop-color="#97201a"/><stop offset="1" stop-color="#5a0f0c"/></radialGradient><radialGradient id="emB" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#5a5049"/><stop offset=".5" stop-color="#2a2420"/><stop offset="1" stop-color="#0f0c0a"/></radialGradient><radialGradient id="zet" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#ecd69a"/><stop offset=".5" stop-color="#bb9650"/><stop offset="1" stop-color="#6d4f22"/></radialGradient>
<linearGradient id="bbi" x2="0" y2="1"><stop offset="0" stop-color="#8d8675"/><stop offset=".32" stop-color="#f7f1e3"/><stop offset=".5" stop-color="#fffaf0"/><stop offset=".68" stop-color="#efe7d4"/><stop offset="1" stop-color="#8d8675"/></linearGradient><linearGradient id="bsz" x2="0" y2="1"><stop offset="0" stop-color="#5f594c"/><stop offset=".32" stop-color="#c9c1ae"/><stop offset=".5" stop-color="#d6cebb"/><stop offset=".68" stop-color="#beb59f"/><stop offset="1" stop-color="#5f594c"/></linearGradient><linearGradient id="bcz" x2="0" y2="1"><stop offset="0" stop-color="#470d0d"/><stop offset=".32" stop-color="#94211f"/><stop offset=".5" stop-color="#a32826"/><stop offset=".68" stop-color="#8c1c1c"/><stop offset="1" stop-color="#470d0d"/></linearGradient></defs></svg>'''
def pl(k,im,x,y,w,h,f='pc',ex=''): return f'<g filter="url(#{f})" {ex}>{IM(img(k,im),x,y,w,h)}</g>'
ZA=('Zadzwonić do urzędu','Odebrać paczkę','Podlać kwiaty')
def dziury(d,s,x,y0,y1,r=1.5,k=5.6):
    y=y0
    while y<y1: d.ellipse(((x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s),fill=0); y+=k
# ---------- 1: kwit bagażowy i kartonowy bilet kolejowy
def a1():
    def ms(d,s): d.polygon([(X*s,Y*s) for X,Y in ((4,0),(338,0),(362,24),(362,156),(338,180),(4,180),(0,176),(0,4))],fill=255); dziury(d,s,278,4,178); d.ellipse((332*s,18*s,346*s,32*s),fill=0)
    o=f'<path d="M339 25C352 6 372 10 364 -4M339 25C356 14 376 22 369 2" stroke="#3a2614" stroke-width="2.200" fill="none" opacity=".35" transform="translate(1 1.500)"/>'
    o=pl('a1',lambda: arkusz(362,180,ms,(224,204,166),(122,82,42),3,(('x',128,.8),),((245,128,17),),1.1,gil=((150,96,60),(4,8,272,172),.20)),0,0,362,180)
    t=f'<rect x="9" y="9" width="261" height="162" fill="none" stroke="{CZ}" stroke-width="1.600"/><rect x="12" y="12" width="255" height="156" fill="none" stroke="{CZ}" stroke-width=".5"/>'
    t+=O(20,33,'KWIT BAGAŻOWY',19,ls=1.2)+O(20,43.5,'PRZECHOWALNIA SPRAW NA DZIŚ',7,BR,w=500,ls=.9)+L(12,49,267,49,s=1.2)+L(12,51,267,51,s=.4)
    t+=L(12,130,267,130,s=.8)+L(182,130,182,168,s=.8)+O(20,142,'OBIAD',7.5,BR,w=500,ls=.8)+O(190,142,'NAWYKI',7.5,BR,w=500,ls=.8)+''.join(L(20,73+i*23,260,73+i*23,BR,.7,'1 2') for i in range(3))
    t+=O(319,56,'ODCINEK',10,ls=1)+L(290,61,350,61,s=.8)+O(319,151,'DOPISZ',9,KR,'middle',ls=1)
    t=t.replace(O(319,56,'ODCINEK',10,ls=1),O(319,56,'ODCINEK',10,a='middle',ls=1)); o+=DR(t)
    o+=M(258,33,'№ 0365',14,KR,'end')+''.join(kw(21,59+i*23)+M(38,69+i*23,z,14.5,w=400) for i,z in enumerate(ZA))+M(260,115,'i jeszcze 2',11,BR,'end',400)
    o+=M(20,159,'Gulasz z kaszą',14.5,KR)+M(190,159,'1 z 3',14.5)+O(319,82,'31 XII',17,KR,'middle')
    o+=f'<circle cx="339" cy="25" r="9" fill="none" stroke="#8a5a2c" stroke-width="4.400" filter="url(#ws)"/><circle cx="339" cy="25" r="9" fill="none" stroke="#b98a52" stroke-width="1" opacity=".6"/>'
    sn='M339 25C342 8 356 0 361 5C368 12 352 18 339 25M357 4.500L352 -5M357 4.500L364 -3'; o+=f'<path d="{sn}" stroke="#1a0e06" stroke-width="2.600" fill="none" opacity=".35" transform="translate(1 1.400)"/><path d="{sn}" stroke="#a88a5c" stroke-width="2.200" fill="none"/><path d="{sn}" stroke="#6d5230" stroke-width="2.200" fill="none" stroke-dasharray=".8 1.500"/>'
    return o+plus(319,119,17)
def a2(r=1):
    def ms(d,s): d.rounded_rectangle((0,0,264*s,180*s),4*s,fill=255); d.polygon([(X*s,Y*s) for X,Y in ((158,181),(167,163),(176,181))],fill=0); d.ellipse((222*s,8*s,236*s,22*s),fill=0) if 0 else None
    o=''.join(pl(f'a2k{i}',lambda c=c: arkusz(264,180,ms,c,(70,48,28),40+i,st=.6),0,g,264,180) for i,(g,c) in enumerate(((2.4,(120,96,70)),(1.2,(168,142,108)))))
    o+=IM(img('a2',lambda: arkusz(264,180,ms,(216,192,150),(112,72,36),9,(('x',167,.7),),(),1.3,pasy=((0,60,264,107,(128,28,22),.97),))),0,0,264,180)
    t=O(132,22,'P.R.L. • BILET KOLEJOWY',14.5,a='middle',ls=1.2)+L(26,28,238,28,s=1)+O(132,40,'NA PRZEJAZD PRZEZ DZISIEJSZE NAWYKI',7.5,BR,'middle',500,.8)
    t+=O(26,54,'KLASA 2',10,ls=.8)+O(238,54,'POCIĄG OSOBOWY',10,a='end',ls=.8)+L(26,146,238,146,s=.8)+O(26,158,'PRZEJAZDY',7.5,BR,w=500,ls=.8)
    t+=''.join(O(0,0,'0365',12,KR,'middle',ls=2,ex=f'transform="translate({x} 90) rotate({a})"') for x,a in ())
    o+=DR(t)+bebny(30,68.5,'24:55')
    o+=O(130,84,'Czytam książkę',15.5,'#fbf0d8')+M(130,99,'w toku',12,'#f1d9b8',w=400)+M(26,124,'21:30 Spacer',13.5,w=400)+M(26,140,'22:00 Gimnastyka',13.5,w=400)+M(26,171,'1 z 3',14,KR)
    return o+M(238,171,'0365',14,KR,'end')+M(238,124,'31 XII',12.5,BR,'end',400)
# ---------- 2: bloczek z baru mlecznego i bilet do kina
def b1():
    def ms(d,s):
        P=[(0,0),(362,0),(362,176)]; x=362
        rng=np.random.default_rng(4)
        while x>0: x-=3.4; P.append((max(x,0),176+rng.uniform(0,2.6)))
        d.polygon([(X*s,Y*s) for X,Y in P],fill=255)
    pr=lambda d,s: d.rectangle((0,0,362*s,176*s),fill=255); o=''
    for i,(dx,dy,ro,c) in enumerate(((2.5,3,1,(196,180,150)),(1,2,.55,(44,38,36)),(-1.5,1,-.45,(226,212,180)))): o+=pl(f'b1{i}',lambda c=c,i=i: arkusz(362,176,pr,c,(110,76,40),60+i,st=.7),dx,dy+2,357,174,ex=f'transform="rotate({ro} 181 10)"')
    o+=pl('b1',lambda: arkusz(362,180,ms,(238,228,202),(140,98,52),12,(('y',118,.6),),((304,142,15),),.9),0,0,362,180)
    def grz(d,s): d.rounded_rectangle((0,0,366*s,17*s),2*s,fill=255)
    o+=pl('b1g',lambda: arkusz(366,17,grz,(104,42,32),(40,18,10),14,st=.9),-2,-3,366,17)
    for x in (70,292): o+=f'<g filter="url(#ws)"><path d="M{x-9} 5.500H{x+9}" stroke="#55504a" stroke-width="3.200" stroke-linecap="round"/><path d="M{x-9} 5H{x+9}" stroke="#d6d0c4" stroke-width="1.800" stroke-linecap="round"/></g>'
    l='#8f4a35'; t=O(12,37,'RACHUNEK',19,l,ls=2)+O(116,29,'BAR MLECZNY',8.5,l,ls=.8)+O(116,38.5,'„POD PLANEREM”',8.5,l,w=500,ls=.6)+L(12,46,284,46,l,1.4)+L(12,58,284,58,l,.7)
    t+=O(24,55,'LP.',7.5,l,'middle',500,.4)+O(42,55,'WYSZCZEGÓLNIENIE',7.5,l,w=500,ls=.8)+''.join(L(12,58+22*(i+1),284,58+22*(i+1),l,.7) for i in range(4))+L(12,168,284,168,l,1.4)
    t+=L(36,46,36,146,l,.7)+L(12,46,12,168,l,.7)+L(284,46,284,168,l,.7)+L(200,146,200,168,l,.7)+O(325,74,'DATA',7.5,l,'middle',500,.8)+L(298,97,352,97,l,.7)+O(325,155,'DOPISZ',9,KR,'middle',ls=1); o+=DR(t)
    o+=M(284,37,'№ 0365',13.5,KR,'end')+''.join(M(24,74+i*22,f'{i+1}.',13,a='middle',w=400)+M(42,74+i*22,z,14.5,w=400) for i,z in enumerate(ZA))+M(24,140,'+',13,BR,'middle',400)+M(42,140,'i jeszcze 2',12.5,BR,w=400)
    o+=M(18,162,'Gulasz z kaszą',14,KR)+M(207,162,'nawyki 1/3',11.5)+O(325,92,'31 XII',16,CZ,'middle')
    return o+plus(325,123,18,'mo')
def b2(r=1):
    def ms(d,s):
        rng=np.random.default_rng(8); P=[(0,0),(262,0)]+[(262-abs(rng.normal(0,.7))-(1.3 if i%2 else 0),i*3) for i in range(61)]+[(0,180)]; d.polygon([(X*s,Y*s) for X,Y in P],fill=255); dziury(d,s,204,3,180,1.4,5.4)
        for y in range(6,180,12): d.ellipse((-3*s,(y-3)*s,3*s,(y+3)*s),fill=0)
        d.ellipse((214*s,92*s,230*s,108*s),fill=0)
    o=pl('b2',lambda: arkusz(264,180,ms,(214,176,104),(118,72,30),21,(('x',102,.9),),((60,150,14),),1.1,gil=((150,84,40),(8,52,200,104),.22),pasy=((8,8,198,36,(104,28,22),.95),)),0,0,264,180)
    t=S_(103,28.5,'KINO DYSCYPLINA',17.5,'#f3e2ba','middle',.6)+f'<rect x="8" y="42" width="190" height="130" fill="none" stroke="{CZ}" stroke-width="1.300"/><rect x="10.500" y="44.500" width="185" height="125" fill="none" stroke="{CZ}" stroke-width=".45"/>'
    t+=O(16,56,'SEANS',8,BR,w=500,ls=1)+L(10.5,103,195.5,103,s=.7)+L(10.5,146,195.5,146,s=.7)+L(120,44.5,120,103,s=.7)+O(128,56,'FILM',8,BR,w=500,ls=1)+O(16,157,'OBEJRZANE',7.5,BR,w=500,ls=.8)
    t+=O(0,0,'KONTROLA',14,CZ,'middle',ls=2.2,ex='transform="translate(250 90) rotate(-90)"')+O(0,0,'BILET WSTĘPU',8,BR,'middle',500,1.2,'transform="translate(225 50) rotate(-90)"'); o+=DR(t)
    o+=M(65,91,'24:55',33,CZ,'middle')+M(128,76,'Czytam',14.5)+M(128,91,'książkę',14.5)
    o+=M(16,120,'21:30 Spacer',13,w=400)+M(16,137,'22:00 Gimnastyka',13,w=400)+M(74,162,'1 z 3',14,KR)+M(190,162,'31 XII',12,CZ,'end',400)
    return o+O(0,0,'0365',13,KR,'middle',ls=1.5,ex='transform="translate(226 150) rotate(-90)"')
# ---------- 3: telegram i pasek biletów autobusowych
def c1():
    pr=lambda d,s: d.rounded_rectangle((0,0,362*s,180*s),1.5*s,fill=255)
    o=pl('c1',lambda: arkusz(362,180,pr,(222,211,186),(128,92,54),31,(('x',181,1),('y',92,.8)),(),1.1),0,0,362,180)
    l='#3a2f25'; t=S_(14,33,'TELEGRAM',22,l,ls=1.6)+O(184,20,'NADANO DNIA',7,BR,w=500,ls=.7)+O(262,20,'NUMER',7,BR,w=500,ls=.7)+L(176,10,176,40,l,.7)+L(254,10,254,40,l,.7)+L(12,41,350,41,l,1.8)+L(12,43.5,350,43.5,l,.5)
    t+=L(12,133,350,133,l,.7)+O(14,144,'STOŁÓWKA DONOSI',7,BR,w=500,ls=.7)+O(196,144,'NAWYKI',7,BR,w=500,ls=.7)+L(188,133,188,170,l,.7)+L(264,133,264,170,l,.7)+L(12,170,350,170,l,1.2)+O(306,156,'DOPISZ',10.5,KR,ls=1); o+=DR(t)
    ps=lambda d,s: d.polygon([(X*s,Y*s) for X,Y in ((.6,0),(259,.4),(260,19.6),(0,20))],fill=255); TX=('ZADZWONIĆ DO URZĘDU','ODEBRAĆ PACZKĘ','PODLAĆ KWIATY','I JESZCZE 2 SPRAWY')
    for i,z in enumerate(TX):
        w=len(z)*9.05+16; x=(14,18,13,17)[i]; y=48+i*20.6; ro=(-.5,.4,-.25,.5)[i]
        o+=f'<g transform="rotate({ro} {x} {y})">'+pl(f'c1p{i}',lambda i=i,w=w: arkusz(w,17.5,lambda d,s: d.polygon([(X*s,Y*s) for X,Y in ((.8,0),(w-.4,.3),(w,17.2),(0,17.5))],fill=255),(240,232,210),(150,112,66),70+i,st=.5),x,y,w,17.5,'ws')+M(x+8,y+13,z,15 if i<3 else 13,CZ if i<3 else BR,w=700 if i<3 else 400)+'</g>'
    st=f'<g transform="translate(309 86) rotate(-11)" fill="none" stroke="{CZ}"><circle r="30" stroke-width="2"/><circle r="19.500" stroke-width="1"/><path d="M-29 -7H29M-29 7H29" stroke-width="1.200"/></g><g transform="translate(309 86) rotate(-11)"><path id="lk" d="M-22.500 0A22.500 22.500 0 0 1 22.500 0" fill="none"/><text class="os" style="font-size:7.500px;font-weight:700;letter-spacing:1px" fill="{CZ}" text-anchor="middle"><textPath href="#lk" startOffset="50%">P.R.L. POCZTA</textPath></text>{O(0,4.6,"31.XII.26",12,CZ,"middle")}{O(0,16.500,"★",7,CZ,"middle")}</g>'
    o+=f'<g filter="url(#ste)" opacity=".86">{st}</g>'+M(184,35,'31 XII',14)+M(262,35,'0365',14.5,KR)+M(14,162,'Gulasz z kaszą',14.5,KR)+M(196,162,'1 z 3',14.5)
    return o+plus(285,151.5,14.5,'cz')
def c2(r=1):
    X=((0,138),(138,63),(201,63))
    def ms(d,s):
        d.rectangle((0,0,264*s,180*s),fill=255); dziury(d,s,138,2.8,180,1.4,5.8); dziury(d,s,201,2.8,180,1.4,5.8); dziury(d,s,0,2.8,180,1.4,5.8); dziury(d,s,264,2.8,180,1.4,5.8)
        for a,b in ((214,116),(224,116),(234,122),(219,126),(229,133),(214,136)): d.ellipse(((a-2.6)*s,(b-2.6)*s,(a+2.6)*s,(b+2.6)*s),fill=0)
    o=pl('c2',lambda: arkusz(264,180,ms,(228,214,184),(130,92,50),41,(('x',70,.6),),(),1.0,gil=((168,84,52),(6,6,258,174),.17),pasy=((7,8,131,30,(124,27,21),.97),(145,8,194,30,(84,67,48),.92),(208,8,257,30,(84,67,48),.92))),0,0,264,180)
    t=O(69,24,'BILET DYSCYPLINY',13,'#f6ead0','middle',ls=.8)+O(169.5,23.5,'BILET',11,'#f6ead0','middle',ls=1)+O(232.5,23.5,'BILET',11,'#f6ead0','middle',ls=1)
    for x,w in ((7,124),(145,49),(208,49)): t+=f'<rect x="{x}" y="8" width="{w}" height="164" fill="none" stroke="{CZ}" stroke-width="1"/>'
    t+=L(7,84,131,84,s=.7)+L(7,134,131,134,s=.7)+O(14,44,'POZOSTAŁO',7.5,BR,w=500,ls=.9)+O(14,146,'SKASOWANO',7.5,BR,w=500,ls=.9)+O(124,146,'SERIA',7.5,BR,'end',500,.9)
    t+=''.join(O(x,166,'KASOWAĆ',6.5,BR,'middle',500,.6)+L(x-19,157,x+19,157,s=.6) for x in (169.5,232.5)); o+=DR(t)
    o+=f'<text x="69" y="77" text-anchor="middle" style="font:700 34px RO" fill="{KR}">24:55</text>'+M(69,103,'Czytam',15,a='middle')+M(69,118,'książkę',15,a='middle')+M(14,164,'1 z 3',15,KR)+M(124,164,'0365',14,KR,'end')
    o+=O(169.5,52,'21:30',16,CZ,'middle')+O(169.5,78,'Spacer',11.5,CZ,'middle',500)+O(232.5,52,'7:30',16,BR,'middle')+O(232.5,78,'Nauka',11.5,BR,'middle',500)
    return o
KOM=(('1  Kwit bagażowy i kartonowy bilet kolejowy',a1,a2),('2  Rachunek z baru mlecznego i bilet do kina',b1,b2),('3  Telegram i pasek biletów autobusowych',c1,c2))
def zdj(plik):
    import subprocess,time
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1); k=1.75
    try:
        sv=lambda f,w: f'<svg viewBox="-6 -8 {w} 196" width="{w*k}" height="{196*k}" style="overflow:visible">{f()}</svg>'
        kom=''.join(f'<div><b>{t}</b><div class="p">{sv(f,374)}{sv(g,276)}</div></div>' for t,f,g in KOM)
        open('/home/claude/wid/_kw.html','w').write(f"<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}{FN}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}body{{margin:0;background:#8a857c}}#o{{padding:26px 30px 20px;width:max-content}}#o b{{display:block;font:700 30px Os,Oswald;color:#f6efde;margin:4px 0 8px}}.p{{display:flex;gap:26px;margin-bottom:12px}}</style>{D3}{mech.DM}{DE}{DEZ}{DK}<div id=o>{kom}</div>")
        with sync_playwright() as p: b=p.chromium.launch(); g=b.new_page(viewport={'width':1300,'height':1400},device_scale_factor=1.6); g.goto('http://localhost:8790/_kw.html'); g.wait_for_timeout(2000); g.locator('#o').screenshot(path=plik); b.close()
    finally: srv.kill()
if __name__=='__main__': zdj('/home/claude/Kwity i bilety - 3 nowe komplety.png')
