# Przepustka: 5 prostych wydań bez paska, lekko przybrudzone (372x222)
from foto import *
from mech import CSS
K='#26201b'; CZ='#8f2a22'
def karton(i,x,y,w,h,kol,wn,seed,rot=0,r=5,brud=.3,zag=''):
    p=f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r-3}Q{x+w-1} {y+h} {x+w-r-4} {y+h}H{x+r+1}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
    return f'<clipPath id="kp{i}"><path d="{p}"/></clipPath><g transform="rotate({rot} {x+w/2} {y+h/2})"><path d="{p}" fill="{kol}" filter="url(#c1)"/><g clip-path="url(#kp{i})">{wn}<rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#bp{seed})" opacity="{brud}" style="mix-blend-mode:multiply"/><rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#pyl)" opacity=".28"/><path d="{p}" fill="none" stroke="#6b4c26" stroke-width="7" opacity=".13"/><path d="{p}" fill="none" stroke="#fbf5e6" stroke-width="1.600" opacity=".55"/>{zag}</g></g>'
def fot(e,x,y,w,h,rot=0,ram=3): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x-ram}" y="{y-ram}" width="{w+2*ram}" height="{h+2*ram}" fill="#efe7d3" stroke="#8a7a5e" stroke-width=".6"/>'+(osoba(x,y,w,h) if e else puste(x,y,w,h,'#d3c8b2'))+'</g>'
zgi=lambda x1,y1,x2,y2: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#5a4326" stroke-width=".8" opacity=".3"/><path d="M{x1+1} {y1}L{x2+1} {y2}" stroke="#fff" stroke-width=".8" opacity=".28"/>'
wpis=lambda x,y,w,et,v,fs=13,b=700: T(x,y,et,'cp',9,'#5f5240')+T(x+2,y+15,v,'cp',fs,K,b)+f'<path d="M{x} {y+19}h{w}" stroke="{K}" stroke-width=".7" opacity=".6"/>'
def szwy(x,y,a): return f'<g transform="translate({x} {y}) rotate({a})"><path d="M-8 1.500H8" stroke="#7a4a20" stroke-width="2.500" opacity=".35"/><path d="M-8 0H8" stroke="#6f6a62" stroke-width="1.700" stroke-linecap="round"/></g>'
def p1(e):
    X,Y,W,H=26,14,320,196
    o=f'<rect x="{X+9}" y="{Y+9}" width="{W-18}" height="{H-18}" fill="none" stroke="{K}" stroke-width="1.300"/>'
    o+=T(X+126,Y+40,'PRZEPUSTKA','os',23,K,700)+T(X+126,Y+55,'stała, na wszystkie wydziały','cp',10,'#5f5240')
    o+=wpis(X+126,Y+78,176,'imię i nazwisko',NI,14)+wpis(X+126,Y+112,176,'wydana','29 grudnia 2026',12.5,400)
    o+=T(X+126,Y+170,'Nr 00363','cp',19,CZ,700)
    o+=fot(e,X+22,Y+25,88,116)+T(X+66,Y+168,'P.R.L.','os',15,K,700,'middle')
    if e: o+=okrag(X+258,Y+158,24,'PLANER ROBÓT LOKALNYCH •','P.R.L.',10,.62)
    return karton('1'+str(e),X,Y,W,H,'#e8dcc0',o,1,-.8,zag=zgi(X+118,Y,X+117,Y+H))
def p2(e):
    X,Y,W,H=26,14,320,196
    o=f'<path d="M{X+W-92} {Y}H{X+W-44}L{X+W} {Y+0}V{Y+44}L{X+W-152+0} {Y+H}H{X+W-240}Z" fill="{CZ}" opacity="0"/><path d="M{X+W-66} {Y}H{X+W-26}L{X+W-134} {Y+H}H{X+W-174}Z" fill="{CZ}" opacity=".88"/>'
    o+=T(X+118,Y+36,'PRZEPUSTKA','os',19,K,700)+f'<rect x="{X+118}" y="{Y+58}" width="186" height="38" fill="#eee4cc"/><rect x="{X+118}" y="{Y+58}" width="186" height="38" fill="none" stroke="{K}" stroke-width=".8"/>'+T(X+124,Y+69,'obywatelka','cp',8.5,'#5f5240')+T(X+124,Y+87,NI,'cp',15,K,700)
    o+=f'<rect x="{X+118}" y="{Y+104}" width="90" height="38" fill="#eee4cc" stroke="{K}" stroke-width=".8"/><rect x="{X+214}" y="{Y+104}" width="90" height="38" fill="#eee4cc" stroke="{K}" stroke-width=".8"/>'+T(X+124,Y+115,'numer','cp',8.5,'#5f5240')+T(X+124,Y+134,'00363','cp',16,CZ,700)+T(X+220,Y+115,'ważna do','cp',8.5,'#5f5240')+T(X+220,Y+133,'odwołania','cp',12.5,K,700)
    o+=T(X+20,Y+178,'wejście na teren','cp',10.5,'#5f5240')+fot(e,X+20,Y+24,84,112)
    if e: o+=stp(X+262,Y+170,'WAŻNA',-6)
    return karton('2'+str(e),X,Y,W,H,'#ded3b8',o,2,.6,zag=zgi(X,Y+150,X+W,Y+148))
def stp(x,y,s,rot,fs=16):
    w=len(s)*fs*.6+14
    return f'<g transform="translate({x} {y}) rotate({rot})" opacity=".68"><rect x="{-w/2}" y="{-fs*.8}" width="{w}" height="{fs*1.6}" fill="none" stroke="#1c1917" stroke-width="1.800"/>'+T(0,fs*.37,s,'os',fs,'#1c1917',700,'middle')+'</g>'
def p3(e):
    X,Y,W,H=106,2,160,220
    o=f'<rect x="{X}" y="{Y}" width="{W}" height="30" fill="{CZ}" opacity=".9"/><circle cx="{X+W/2}" cy="{Y+15}" r="0"/>'+T(X+W/2,Y+22,'PRZEPUSTKA','os',17,'#efe5cd',700,'middle')
    o+=fot(e,X+41,Y+41,78,100)+T(X+W/2,Y+163,NI,'cp',14,K,700,'middle')+f'<path d="M{X+16} {Y+169}H{X+W-16}" stroke="{K}" stroke-width=".7" opacity=".6"/>'+T(X+W/2,Y+181,'planistka','cp',10.5,'#5f5240',400,'middle')+T(X+W/2,Y+209,'00363','os',24,K,700,'middle')
    if e: o+=okrag(X+130,Y+121,20,'KONTROLA WEJŚĆ • P.R.L. •','29.XII',12,.62)
    return karton('3'+str(e),X,Y,W,H,'#e6d9ba',o,3,-1.4,7,zag=zgi(X,Y+148,X+W,Y+150))
def p4(e):
    X,Y,W,H=26,14,320,196
    o=T(X+124,Y+38,'PRZEPUSTKA','cp',21,K,700,ex='style="letter-spacing:2px"' if 0 else '')+f'<path d="M{X+124} {Y+45}H{X+296}M{X+124} {Y+48}H{X+296}" stroke="{K}" stroke-width=".9"/>'
    for i,(a,b) in enumerate((('nazwisko:',NI),('funkcja:','planistka'),('wydział:','wszystkie'),('ważna:','do odwołania'))): o+=T(X+124,Y+72+i*21,a,'cp',10,'#4a3820')+T(X+194,Y+72+i*21,b,'cp',12.5,K,700)+f'<path d="M{X+192} {Y+76+i*21}H{X+300}" stroke="{K}" stroke-width=".6" stroke-dasharray="1.500 2" opacity=".7"/>'
    o+=T(X+124,Y+174,'№ 00363','cp',17,'#7c1f18',700)+fot(e,X+22,Y+30,84,112,-2)+szwy(X+38,Y+30,-35)+szwy(X+92,Y+29,30)+T(X+66,Y+172,'29.XII.26','cp',12,K,400,'middle')
    if e: o+=okrag(X+276,Y+164,23,'PLANER ROBÓT LOKALNYCH •','P.R.L.',-12,.66)
    return karton('4'+str(e),X,Y,W,H,'#c3a679',o,4,.7,4,.28,zag=zgi(X+115,Y,X+117,Y+H))
def p5(e):
    X,Y,W,H=16,14,340,196
    o=fot(e,X+18,Y+44,78,104)+T(X+18,Y+30,'PRZEPUSTKA','os',19,CZ,700)+T(X+226,Y+29,'Nr 00363','cp',13,K,700,'end')+f'<path d="M{X+18} {Y+36}H{X+226}" stroke="{CZ}" stroke-width="1.500"/>'
    o+=wpis(X+108,Y+56,118,'obywatelka',NI,13)+wpis(X+108,Y+90,118,'wstęp','wszystkie wydz.',12,400)+wpis(X+108,Y+124,118,'wydano','29.XII.1926'.replace('1926','2026'),12,400)
    o+=T(X+18,Y+174,'Okazać na żądanie planu.','cp',10.5,'#5f5240')
    o+=f'<path d="M{X+240} {Y}V{Y+H}" stroke="{K}" stroke-width="1.300" stroke-dasharray="1.500 4" stroke-linecap="round" opacity=".75"/>'+T(X+290,Y+24,'KONTROLA','os',11,K,700,'middle')
    for i,d in enumerate(('PN','WT','ŚR','CZ','PT','SB','ND')):
        y=Y+31+i*22; o+=f'<rect x="{X+252}" y="{y}" width="76" height="22" fill="none" stroke="{K}" stroke-width=".7" opacity=".7"/><path d="M{X+274} {y}v22" stroke="{K}" stroke-width=".7" opacity=".7"/>'+T(X+263,y+15,d,'os',10,K,500,'middle')
        if e and i<2: o+=f'<g transform="translate({X+301+i*2} {y+11}) rotate({-6+i*9})" opacity=".68"><rect x="-19" y="-7" width="38" height="14" fill="none" stroke="#1c1917" stroke-width="1.200"/>'+T(0,4.2,('28.XII','29.XII')[i],'os',10,'#1c1917',700,'middle')+'</g>'
    return karton('5'+str(e),X,Y,W,H,'#e4dac2',o,5,-.5,4,zag=zgi(X+100,Y,X+101,Y+H))
bf=lambda i,s,f,p: f'<filter id="bp{i}" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="4" seed="{s}"/><feColorMatrix values="0 0 0 0 .40  0 0 0 0 .27  0 0 0 0 .12  2.600 0 0 0 {p}"/></filter>'
DP='<svg style="position:absolute;width:0;height:0"><defs>'+bf(1,4,'.014 .02',-1.25)+bf(2,21,'.02 .012',-1.25)+bf(3,33,'.02',-1.25)+bf(4,8,'.018',-1.3)+bf(5,52,'.013 .018',-1.25)+'<filter id="pyl" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".32" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .17  0 0 0 0 .09  9 0 0 0 -6.300"/></filter></defs></svg>'
L=[('P1','Prosty kartonik','cienka ramka i czerwony numer, bez żadnego paska',p1),('P2','Ukośny pas','czerwony pas przez całą kartę, dane w okienkach',p2),('P3','Pionowa','wąska, zdjęcie w środku, duży numer na dole',p3),('P4','Tektura','pismo maszynowe, zdjęcie przypięte zszywkami',p4),('P5','Z kontrolą dni','odcinek z dniami, codziennie przybywa pieczątka',p5)]
def ark(lista,kol=3):
    return f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:{kol*440+16}px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 18px;width:424px;box-sizing:border-box}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px;width:400px;box-sizing:border-box;border:1px solid #8a7f6e}}.ff{{display:block;width:372px;height:224px;overflow:visible}}</style>{D3}{DM}{DN}{DF}{DP}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Przed dodaniem zdjęcia","Po dodaniu zdjęcia"][e]}</div><div class="kar"><svg class="ff" viewBox="0 0 372 224">{f(e)}</svg></div>' for e in (0,1))+'</div>' for k,n,o,f in lista)+'</div>'
if __name__=='__main__': open('bud.html','w').write(ark(L))
