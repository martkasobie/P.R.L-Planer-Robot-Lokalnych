import re
import bud
from bud import *
P=lambda kat,r:(math.sin(math.radians(kat))*r,-math.cos(math.radians(kat))*r)
def pole(a,b,r,kol,op=1):
    x,y=P(a,r);u,v=P(b,r); return f'<path d="M0 0L{x:.1f} {y:.1f}A{r} {r} 0 {1 if b-a>180 else 0} 1 {u:.1f} {v:.1f}Z" fill="{kol}" opacity="{op}"/>'
def kreski(R,kol,dl=6,dk=3,co=1): return ''.join(f'<path d="M0 -{R-3}V-{R-3-(dl if a%5==0 else dk)}" transform="rotate({a*6})" stroke="{kol}" stroke-width="{1.8 if a%5==0 else .7}"/>' for a in range(0,60,co))
def liczby(R,kol,fs,lst,krok=30,font='Oswald'):
    return ''.join(f'<text x="{P(i*krok,R)[0]:.1f}" y="{P(i*krok,R)[1]+fs*.36:.1f}" text-anchor="middle" font-family="{font}" font-weight="700" font-size="{fs}" fill="{kol}">{n}</text>' for i,n in lst)
def reka(kat,d,s,kol): return f'<path d="M-{s*.5} 1Q0 {s*.6} {s*.5} 1L{s*.34} -{d}Q0 -{d+3} -{s*.34} -{d}Z" transform="rotate({kat})" fill="{kol}"/>'
def rece(R,kol,sek='#b02418',al=None):
    g,m=(20%12+50/60)*30,300; o=''
    if al is not None: o+=f'<path d="M-1.200 0L-1.200 -{R*.45:.1f}L-3.500 -{R*.5:.1f}L0 -{R*.6:.1f}L3.500 -{R*.5:.1f}L1.200 -{R*.45:.1f}V0Z" transform="rotate({al})" fill="#b02418"/>'
    return o+reka(g,R*.47,R*.095,kol)+reka(m,R*.72,R*.07,kol)+f'<path d="M0 {R*.2:.1f}V-{R*.82:.1f}" transform="rotate(200)" stroke="{sek}" stroke-width="1.100"/><circle r="{R*.065:.1f}" fill="{kol}"/><circle r="{R*.028:.1f}" fill="#cda24e"/>'
def tar(cx,cy,R,wn,tlo='url(#tarcz)',ram='url(#mss)',gr=6):
    q=R+gr+2
    return f'<svg style="left:{cx-q}px;top:{cy-q}px;width:{2*q}px;height:{2*q}px;filter:drop-shadow(0 2px 2px rgba(0,0,0,.5))" viewBox="-{q} -{q} {2*q} {2*q}"><circle r="{R+gr}" fill="{ram}"/><circle r="{R+2}" fill="#1c150c"/><circle r="{R}" fill="{tlo}"/>{wn}<path d="M-{R*.8:.1f} -{R*.35:.1f}A{R*.87:.1f} {R*.87:.1f} 0 0 1 {R*.35:.1f} -{R*.8:.1f}A{R*1.25:.1f} {R*1.25:.1f} 0 0 0 -{R*.8:.1f} -{R*.35:.1f}Z" fill="#fff" opacity=".16"/></svg>'
def cyf(x,y,w,s,fs,kol): return f'<div class="t cyf" style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;line-height:{fs*1.1:.1f}px;color:{kol}">{s}</div>'
G12=[(i,i or 12) for i in range(12)]
# B5 bez drzemki
def b5n(r):
    o=b5(r); i=o.index('<div',o.index('START</div><div')) if 0 else None
    o=re.sub(r'<div class="el? ?klaw5.*?</div></div>|<div class="klaw5.*?</div></div>','',o)
    assert 'DRZEMKA' not in o, o[:2500]
    prz=lambda x,w,tx,kl='': el(x,99,w,24,'klaw5 '+kl,'',f'<div class="t os b" style="left:0;top:4px;width:{w}px;text-align:center;font-size:11px;letter-spacing:1.2px;color:inherit">{tx}</div>')
    return o+prz(9,117,'START','cz' if not r else 'wc')+prz(136,117,'STOP')
# B6 dwie tarcze w orzechu
def b6(r):
    L=tar(68,65,51,kreski(51,'#2a2017')+liczby(37,'#2a2017',11,G12)+rece(51,'#1c1712',al=270))
    m=''.join(f'' for _ in ())
    pr=(pole(0,180,48,'#a82a1e',1 if r else .26))+'<circle r="27" fill="#171310"/>'+kreski(51,'#2a2017',6,3)
    li=''.join(f'<text x="{P(n*6,37)[0]:.1f}" y="{P(n*6,37)[1]+3.6:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="9.5" fill="{"#fff3dc" if r and 0<n<30 else "#2a2017"}">{n}</text>' for n in range(0,60,5))
    o=kart(0,0,W_,H_,'fornir','',0,'','border-radius:14px')+L+tar(194,65,51,pr+li)
    o+=cyf(164,55.5,60,'24:55' if r else '30:00',17,'#ffefd2' if r else '#8d8475')+lampka(131,21,r,4)+t(116,28,'w toku' if r else 'stoi','os','font-size:8.5px;width:30px;text-align:center;color:#ead9b8')
    o+=el(10,129,242,40,'plyt')+t(20,131,'Spacer' if r else 'Czytam książkę','os b','font-size:14.5px;color:#221c15')+t(20,150,'potem 21:00 Czytam książkę' if r else 'o 21:00 • 30 min','cp','font-size:11.5px;color:#3a3022')+t(212,131,'1 z 3','os b','font-size:14px;color:#8c1c1c')
    return o
# B7 kula na nóżce
def b7(r):
    w=kreski(58,'#efe3c4',7,3)+liczby(42,'#f4e8c8',13.5,G12)+rece(58,'#f7edd2','#e0452e',al=270)
    o=el(48,158,78,14,'stop7')+el(70,146,34,16,'szyj7')+el(5,3,164,152,'kula')+tar(87,78,58,w,'url(#czar)','url(#mrs)',7)
    o+=el(172,14,86,138,'pap kar7','',t(9,7,'DYSCYPLINA','os b','font-size:10.5px;letter-spacing:.7px;color:#8c1c1c')+el(8,25,70,30,'okienko')+cyf(8,28.5,70,'24:55' if r else '30:00',22,'#f4efe2' if r else '#8a8276')+t(9,61,'Spacer' if r else 'Czytam<br>książkę','cp b','font-size:12.5px;line-height:1.15')+t(9,77 if r else 91,'w toku' if r else 'o 21:00','cp','font-size:11px;color:#6d5c44')+(t(9,95,'potem 21:00','cp','font-size:10px;color:#6d5c44') if r else '')+t(9,112,'1 z 3','os b','font-size:14px;color:#3a2c1a'))
    return o+lampka(243,133,r,4.5)
# B8 pulpit: duża tarcza i dwie małe
def b8(r):
    w=(pole(270,450,61-10,'#c23a28',.42) if r else '')+kreski(61,'#2a2017',7,3.5)+liczby(44,'#2a2017',14,G12)+rece(61,'#1c1712',al=None if r else 270)
    o=kart(0,10,W_,158,'bakcz','',0,'','border-radius:22px')
    o+=tar(35,54,25,'','#12100e','url(#mss)',4)+tar(227,54,25,kreski(27,'#8a7038',3,0,5) if 0 else '','url(#tarcz)','url(#mss)',4)
    o+=cyf(7,45.5,56,'24:55' if r else '30:00',16,'#ff9a4a' if r else '#77695a')+t(200,42,'1 z 3','os b','font-size:16px;width:54px;text-align:center;color:#8c1c1c;z-index:9')
    o+=t(7,88,'MINUTNIK','os','font-size:8.5px;width:56px;text-align:center;letter-spacing:.7px;color:#cfc3a8')+t(199,88,'WYKONANE','os','font-size:8.5px;width:56px;text-align:center;letter-spacing:.7px;color:#cfc3a8')
    o+=el(9,118,244,42,'pap etk8','',t(9,4,'Spacer' if r else 'Czytam','cp b','font-size:12.5px;line-height:1.2')+t(9,21,'w toku' if r else 'książkę','cp'+('' if r else ' b'),'font-size:'+('11.5px;color:#6d5c44' if r else '12.5px;line-height:1.2'))+t(187,4,'potem' if r else 'o 21:00','cp'+('' if r else ' b'),'font-size:12px')+t(187,21,'21:00' if r else '30 min','cp'+(' b' if r else ''),'font-size:12px'))
    return o+tar(131,87,61,w,gr=7)
C2='''@font-face{font-family:RO;font-weight:700;src:url(node_modules/@fontsource/roboto/files/roboto-latin-700-normal.woff2)}
.led{font:700 66px/70px RO!important;letter-spacing:1px!important;left:20px!important}.vfd{font:700 66px/68px RO!important;letter-spacing:1px!important;left:22px!important}
.w .t.cyf{font-family:RO;font-weight:700;text-align:center;z-index:9;white-space:nowrap}
.kula{border-radius:50%;background:radial-gradient(circle at 34% 22%,#a9b07c,#5f6b3c 34%,#3c4626 66%,#1c2210);box-shadow:inset -5px -9px 16px rgba(0,0,0,.45)}.stop7{border-radius:50%/60% 60% 40% 40%;background:linear-gradient(#6f7a48,#252c15);box-shadow:0 4px 6px rgba(0,0,0,.6)}.szyj7{background:linear-gradient(90deg,#20270f,#5c683a 40%,#1b210e)}
.kar7{border-radius:5px;box-shadow:0 2px 4px rgba(0,0,0,.6)}
.bakcz{background:linear-gradient(172deg,rgba(255,225,190,.28),transparent 26%,rgba(0,0,0,.4)),url(papier.png),#4a3026;background-blend-mode:normal,multiply,normal;box-shadow:inset 0 2px 2px rgba(255,225,190,.35),inset 0 -6px 9px rgba(0,0,0,.55),0 3px 6px rgba(0,0,0,.6)}.etk8{border-radius:5px;box-shadow:inset 0 1px 3px rgba(80,50,20,.5)}'''
D3=DEF2.replace('</defs>','<radialGradient id="czar" cx=".42" cy=".35"><stop offset="0" stop-color="#3b3530"/><stop offset="1" stop-color="#14110f"/></radialGradient></defs>')
Z=[('B2','Radiobudzik','zostaje, bez zmian w układzie',b2),('B5','Świecące cyfry','zostaje, bez drzemki: duże klawisze Start i Stop',b5n),('B6','Dwie tarcze','po lewej zegar, po prawej okrągły minutnik z czerwonym polem',b6),('B7','Budzik kula','okrągły, oliwkowy, na nóżce, obok kartka z nawykiem',b7),('B8','Pulpit','duża tarcza w środku, po bokach dwa małe okrągłe wskaźniki',b8)]
open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}</style>{D3}<div class="arkusz">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="st">Minutnik stoi: aktualna godzina</div><div class="pow"><div class="w">{f(0)}</div></div><div class="st">Minutnik odlicza</div><div class="pow"><div class="w">{f(1)}</div></div></div>' for k,n,o,f in Z)+'</div>')
