from final import *
import math
W_,H_=262,178
FF=''.join(f"@font-face{{font-family:{n};font-weight:{g};src:url(node_modules/@fontsource/{k}/files/{k}-latin-{g}-normal.woff2)}}" for n,k,g in (('RC','roboto-condensed',700),('DM','roboto-mono',700)))
def lampka(x,y,on,r=4,kol='#ff5a38'): return f'<div style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;background:{"radial-gradient(circle at 40% 35%,#fff2dc,"+kol+" 55%,#a51f0e)" if on else "radial-gradient(circle at 40% 35%,#7a4a42,#3a1512)"};box-shadow:{"0 0 9px 3px "+kol+"99," if on else ""}0 0 0 1.5px rgba(0,0,0,.55)"></div>'
def wiersz(x,y,g,n,z=False,fs=11.5,kol='#1f1b18',st=''): return t(x,y,f'<b>{g}</b> {"<s>"+n+"</s>" if z else n}','cp',f'font-size:{fs}px;color:{kol if not z else "#7d7365"};{st}')
# 1 ------------------- klapkowy
def b1(r):
    a,b=('24','55') if r else ('20','50')
    kl=lambda x,s: f'<div class="kl" style="left:{x}px;top:20px"><div class="kc">{s}</div><div class="kg"></div><div class="kd"></div><div class="ks"></div></div>'
    o=kart(0,0,W_,H_,'fornir','',0,'','border-radius:13px')+el(8,9,246,107,'czolo')+kl(16,a)+kl(115,b)
    o+=lampka(232,35,r)+t(214,43,'w toku' if r else 'stoi','os','font-size:9px;width:36px;text-align:center;color:#cfc3a8;letter-spacing:.5px')+lampka(232,76,True,3,'#ffb84a')+t(214,83,'budzik<br>21:00','os','font-size:9px;line-height:1.3;width:36px;text-align:center;color:#cfc3a8;letter-spacing:.5px')
    o+=el(10,123,242,46,'plyt')+t(20,127,'Spacer' if r else 'Czytam książkę','os b','font-size:15px;color:#221c15')+t(20,148,'23:50 zostało jeszcze: czytanie'if 0 else ('potem 21:00 Czytam książkę' if r else 'o 21:00 • 30 min'),'cp','font-size:11.5px;color:#3a3022')+t(206,127,'1 z 3','os b','font-size:14px;color:#8c1c1c')
    return o
# 2 ------------------- radiobudzik
def b2(r):
    s='24:55' if r else '20:50'; sk=lambda h: 14+(h-6)/18*146
    o=kart(0,0,W_,H_,'fornir ciem','',0,'','border-radius:7px')+el(8,8,246,82,'dymne')+f'<div class="led" style="left:16px;top:14px">{s}</div>'+el(8,8,246,82,'raster')
    o+=t(214,18,'BUDZIK','os','font-size:8.5px;letter-spacing:.8px;color:#b98a78')+lampka(206,24,True,3)+t(214,34,'MINUTNIK','os','font-size:8.5px;letter-spacing:.6px;color:#b98a78')+lampka(206,40,r,3)+t(204,62,'1 z 3','os b','font-size:13px;color:#ff6a48;text-shadow:0 0 6px #ff3a18')
    sv_=''.join(f'<path d="M{sk(h):.1f} {22 if h%3 else 18}V29" stroke="#3a2a18" stroke-width="{1 if h%3 else 1.6}"/>'+(f'<text x="{sk(h):.1f}" y="15" font-size="8.5" font-family="Oswald" text-anchor="middle" fill="#3a2a18">{h}</text>' if h%3==0 else '') for h in range(6,25))
    for h,z in ((7.5,1),(21,0),(23.8,0)): sv_+=f'<circle cx="{sk(h):.1f}" cy="33" r="2.8" fill="{"#8a7f6e" if z else "#a32020"}"/>'
    o+=el(8,97,176,38,'skala','',f'<svg style="left:0;top:0;width:176px;height:38px">{sv_}<path d="M{sk(20.83):.1f} 1V37" stroke="#d02418" stroke-width="2"/></svg>')
    o+=el(8,141,176,29,'pap etk','border-radius:2px',t(8,1.5,'Spacer – w toku' if r else '21:00 Czytam książkę','cp b','font-size:12px')+t(8,15,'potem 21:00 Czytam książkę' if r else 'potem 23:50 Spacer','cp','font-size:10px;color:#6d655a'))
    return o+el(192,97,62,73,'glosnik')
# 3 ------------------- tarczowy
def b3(r):
    R_=72; c=84; h,mi=20,50; ah=(h%12+mi/60)*30; am=mi*6; al=(21%12)*30
    k=''.join(f'<path d="M0 -{R_-7}V-{R_-(13 if a%5==0 else 10)}" transform="rotate({a*6})" stroke="#2a2017" stroke-width="{2 if a%5==0 else .8}"/>' for a in range(60))
    k+=''.join(f'<text x="{math.sin(math.radians(a*30))*(R_-22):.1f}" y="{-math.cos(math.radians(a*30))*(R_-22)+4.5:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="13" fill="#2a2017">{a}</text>' for a in range(1,13) if not (a in (5,6,7)))
    wsk=lambda kat,d,s,kol: f'<path d="M-{s/2} 9L-{s*.36} -{d}Q0 -{d+4} {s*.36} -{d}L{s/2} 9Z" transform="rotate({kat})" fill="{kol}"/>'
    o=kart(0,8,W_,162,'bake','',0,'','border-radius:30px')+el(30,166,26,9,'noga')+el(206,166,26,9,'noga')
    o+=f'<svg style="left:{c-80}px;top:{90-80}px;width:160px;height:160px" viewBox="-80 -80 160 160"><circle r="78" fill="url(#mss)"/><circle r="75" fill="#3a2c14"/><circle r="{R_}" fill="url(#tarcz)"/>{k}<path d="M0 8L-1.300 -40L-5 -44L0 -55L5 -44L1.300 -40Z" transform="rotate({al})" fill="#b02418"/>{wsk(ah,34,7,"#1c1712")}{wsk(am,52,5,"#1c1712")}<path d="M0 14V-60" transform="rotate(200)" stroke="#b02418" stroke-width="1.200"/><circle r="5" fill="#1c1712"/><circle r="2" fill="#cda24e"/></svg>'
    o+=el(c-29,116,58,22,'okienko','',f'<div class="t" style="left:0;top:1.5px;width:58px;text-align:center;font:700 17px/19px DM;color:{"#f4efe2" if r else "#8a8276"};">{"24:55" if r else "30:00"}</div>')
    x=172
    o+=t(x,28,'DYSCYPLINA','os b','font-size:12.5px;letter-spacing:.8px;color:#8c1c1c')+el(x,46,74,1,'','background:#a08c66')+t(x,51,'Spacer' if r else 'Czytam…','cp b','font-size:14px')+t(x,68,'w toku' if r else 'o 21:00','cp','font-size:11.5px;color:#6d5c44')+t(x,89,'1 z 3','os b','font-size:15px;color:#3a2c1a')
    o+=f'<svg style="left:174px;top:116px;width:70px;height:42px;filter:drop-shadow(0 3px 2px rgba(0,0,0,.45))" viewBox="0 0 70 42"><circle cx="16" cy="18" r="13.500" fill="url(#zr)"/><circle cx="16" cy="18" r="9" fill="url(#mrs)"/><path d="M16 10V18" stroke="#2a1f0c" stroke-width="2"/><circle cx="52" cy="18" r="13.500" fill="url(#zr)"/><circle cx="52" cy="18" r="9" fill="{"#a32020" if r else "#5a2a24"}"/></svg>'+t(174,149,'NASTAW','os','font-size:7.5px;width:32px;text-align:center;letter-spacing:.5px;color:#5c4a30')+t(210,149,'STOP','os','font-size:7.5px;width:32px;text-align:center;letter-spacing:.5px;color:#5c4a30')
    return o
# 4 ------------------- rolkowy, pomarańczowy
def b4(r):
    s='24:55' if r else '20:50'
    ro=''.join(f'<div class="rol{" cz" if r and i>2 else ""}" style="left:{8+i*31-(4 if i>2 else 0)-(0 if i<2 else 0)}px;width:{29 if c!=":" else 20}px">{"" if c!=":" else ""}<span>{c}</span></div>' if 1 else '' for i,c in enumerate(s))
    x=9; ro=''
    for i,c in enumerate(s):
        w=29 if c!=':' else 13; ro+=f'<div class="rol{" cz" if r and i>2 else ""}{" dw" if c==":" else ""}" style="left:{x}px;width:{w}px"><span>{c}</span></div>'; x+=w+2
    o=kart(2,4,258,152,'pomar','',0,'','border-radius:46px 46px 34px 34px')+el(52,154,30,16,'stopa')+el(180,154,30,16,'stopa')
    o+=el(28,20,206,72,'obw')+el(36,27,152,58,'studnia','',ro+'<div class="szklo"></div>')+f'<div style="left:196px;top:27px;width:30px;height:58px" class="pokr"></div>'
    o+=el(36,101,190,42,'pap nalep','',t(10,4,'Spacer – w toku' if r else 'Czytam książkę','cp b','font-size:13px')+t(10,22,'potem 21:00 Czytam…' if r else 'o 21:00 • 30 min','cp','font-size:11.5px;color:#6d655a')+t(150,4,'1/3','os b','font-size:15px;color:#8c1c1c'))+lampka(18,60,r,4)
    return o
# 5 ------------------- cyfry świecące
def b5(r):
    s='24:55' if r else '20:50'
    prz=lambda x,w,tx,kl='': el(x,99,w,24,'klaw5 '+kl,'',f'<div class="t os b" style="left:0;top:5px;width:{w}px;text-align:center;font-size:9.5px;letter-spacing:.8px;color:inherit">{tx}</div>')
    o=kart(0,0,W_,H_,'cynk5','',0,'','border-radius:6px')+el(9,9,244,82,'szyba')+f'<div class="vfd" style="left:20px;top:17px">{s}</div>'+el(9,9,244,82,'siat')
    o+=f'<div class="t os b vf" style="left:214px;top:18px;font-size:11px">{"MIN" if r else "GODZ"}</div><div class="t os b vf" style="left:214px;top:38px;font-size:11px;opacity:{1 if r else .25}">START</div><div class="t os b vf" style="left:214px;top:62px;font-size:13px">1 / 3</div>'
    o+=prz(9,98,'DRZEMKA')+prz(113,66,'START','cz' if not r else 'wc')+prz(185,68,'STOP')
    k='#cfc3a8'
    o+=dym(9,130,'Spacer • w toku' if r else '21:00 czytam książkę','#8c1c1c',0,11.5)+dym(9,152,'potem 21:00 czytam książkę' if r else 'potem 23:50 spacer','#1f1b19',0,11.5)
    return o
CSSB=FF+'''
.arkusz{grid-template-columns:repeat(5,344px);gap:16px;padding:16px;width:1816px}.fon{height:auto;padding:14px 13px 18px}.fon .w{margin:0}.st{color:#cfc3a8;font:500 12px Oswald;letter-spacing:1px;margin:12px 0 7px;text-transform:uppercase}.pow{width:318px;height:216px;position:relative}.pow>.w{position:absolute;left:0;top:0;transform:scale(1.2138);transform-origin:0 0;width:262px;height:178px}
.fornir{background:linear-gradient(rgba(255,235,205,.08),transparent 40%,rgba(0,0,0,.3)),url(orzech.png) -20px -140px/560px,#87603b;background-blend-mode:normal,multiply,normal;box-shadow:inset 0 0 0 1px rgba(20,10,4,.7),inset 0 1.500px 0 1px rgba(255,225,180,.2),inset 0 -5px 8px rgba(0,0,0,.45)}.fornir.ciem{background-color:#694628;background-position:0 0,-120px -300px}
.czolo{background:#14110f;border-radius:7px;box-shadow:inset 0 3px 8px #000,0 1px 0 rgba(255,225,180,.18)}
.kl{width:94px;height:86px}.kl .kc{inset:0;background:linear-gradient(#35312e,#292523 49%,#1d1a18 51%,#2b2724);border-radius:6px;color:#efe7d4;font:700 84px/87px RC;text-align:center;letter-spacing:-.5px;box-shadow:0 2px 3px #000}.kg{left:0;right:0;top:0;height:43px;background:linear-gradient(rgba(255,255,255,.05),rgba(0,0,0,.22));border-radius:6px 6px 0 0}.kd{left:0;right:0;top:41.500px;height:3px;background:#0a0807;box-shadow:0 1px 0 rgba(255,255,255,.13)}.ks{left:-1px;right:-1px;top:36px;height:14px;background:linear-gradient(90deg,#57524c 0 4px,transparent 4px 92px,#57524c 92px)}
.plyt{background:linear-gradient(rgba(255,255,255,.18),rgba(0,0,0,.1)),url(stal.png),#b8a988;background-blend-mode:normal,multiply,normal;border-radius:4px;box-shadow:0 1px 2px rgba(0,0,0,.6),inset 0 0 0 1px rgba(60,45,20,.5)}
.dymne{background:linear-gradient(165deg,#3a1613,#1c0a09 50%,#120605);border-radius:5px;box-shadow:inset 0 2px 7px #000,0 1px 0 rgba(255,225,180,.18)}.led{font:700 60px/70px DM;color:#ff4a26;-webkit-text-stroke:0;text-shadow:0 0 12px rgba(255,60,20,.75);letter-spacing:0;white-space:nowrap}
.raster{border-radius:5px;background:repeating-linear-gradient(rgba(18,6,5,.62) 0 1px,transparent 1px 3.500px),repeating-linear-gradient(90deg,rgba(18,6,5,.62) 0 1px,transparent 1px 3.500px),linear-gradient(115deg,transparent 60%,rgba(255,220,200,.06) 61% 76%,transparent 77%)}
.skala{background:linear-gradient(#f6e3b0,#e6c98a);border-radius:3px;box-shadow:inset 0 1px 4px rgba(80,40,0,.6),0 0 9px rgba(255,200,110,.28)}.glosnik{background:repeating-linear-gradient(#0f0c0a 0 3px,#4a3a2a 3px 6px);border-radius:4px;box-shadow:inset 0 2px 5px rgba(0,0,0,.8),0 1px 0 rgba(255,225,180,.2)}
.bake{background:linear-gradient(170deg,rgba(255,255,255,.35),transparent 40%,rgba(90,60,20,.28)),url(papier.png),#e3d3ae;background-blend-mode:normal,multiply,normal;box-shadow:inset 0 3px 4px rgba(255,255,255,.6),inset 0 -7px 10px rgba(90,60,20,.4)}.noga{background:linear-gradient(#5a4a30,#2a2014);border-radius:0 0 6px 6px}.okienko{background:#171310;border-radius:3px;box-shadow:inset 0 2px 4px #000,0 0 0 1.500px #8a7038}
.w .okienko{z-index:6}
.pomar{background:linear-gradient(170deg,rgba(255,235,200,.3),transparent 35%,rgba(80,20,0,.35)),url(papier.png),#c9591f;background-blend-mode:normal,multiply,normal;box-shadow:inset 0 4px 5px rgba(255,220,180,.4),inset 0 -8px 12px rgba(80,20,0,.45)}.stopa{background:linear-gradient(#6d2c0c,#3a1505);border-radius:0 0 8px 8px}.obw{background:linear-gradient(#efe5cd,#cbbd9c);border-radius:20px;box-shadow:0 2px 3px rgba(60,15,0,.5),inset 0 1px 0 #fff}.studnia{background:#0e0b0a;border-radius:9px;box-shadow:inset 0 3px 7px #000;overflow:hidden}
.rol{top:4px;height:50px;background:linear-gradient(#070605,#2f2b28 28%,#3f3a36 50%,#2a2623 72%,#070605);color:#f4efe2;text-align:center;font:700 45px/51px RC;border-radius:2px}.rol.cz{background:linear-gradient(#2a0605,#8a1d1a 28%,#a82a26 50%,#7c1917 72%,#2a0605)}.rol.dw{background:none;color:#cfc3a8}.rol span{display:block}.szklo{left:0;right:0;top:0;bottom:0;background:linear-gradient(rgba(255,255,255,.2),transparent 24% 82%,rgba(255,255,255,.07))}
.pokr{background:repeating-linear-gradient(#1c1917 0 2.500px,#5a534b 2.500px 5px);border-radius:7px;box-shadow:inset 0 9px 8px rgba(0,0,0,.6),inset 0 -9px 8px rgba(0,0,0,.6),0 0 0 1.500px #8a7f6a}.nalep{border-radius:8px;box-shadow:0 1px 2px rgba(60,15,0,.6)}
.cynk5{background:linear-gradient(rgba(255,240,220,.16),rgba(0,0,0,.12)),url(me_cynk.png);box-shadow:inset 0 0 0 1px rgba(255,240,220,.2),inset 0 -4px 7px rgba(0,0,0,.4)}.szyba{background:linear-gradient(160deg,#1b2012,#0d1008);border-radius:4px;box-shadow:inset 0 2px 7px #000,0 0 0 2px #2a2724}.vfd{font:700 60px/68px DM;color:#d3f58a;-webkit-text-stroke:0;text-shadow:0 0 12px rgba(180,240,90,.7);white-space:nowrap}.vf{color:#c4e87c;text-shadow:0 0 6px rgba(180,240,90,.7);letter-spacing:.6px}.siat{border-radius:4px;background:repeating-linear-gradient(60deg,rgba(10,14,6,.34) 0 .8px,transparent .8px 3.200px),repeating-linear-gradient(-60deg,rgba(10,14,6,.34) 0 .8px,transparent .8px 3.200px),linear-gradient(112deg,transparent 55%,rgba(255,255,230,.07) 56% 72%,transparent 73%)}
.klaw5{background:linear-gradient(#efe5cd,#b9ab8a);border-radius:3px;color:#1f1b18;box-shadow:0 3px 0 #57503f,0 4px 4px rgba(0,0,0,.6)}.klaw5.cz{background:linear-gradient(#b5322b,#7c1917);color:#f4efe2}.klaw5.wc{background:linear-gradient(#7c1917,#93231e);color:#f0d9c8;transform:translateY(2px);box-shadow:0 1px 0 #57503f,inset 0 2px 3px rgba(0,0,0,.5)}.w .t{z-index:3}'''
DEF2=DEF.replace('</defs>','<radialGradient id="tarcz" cx=".45" cy=".4"><stop offset="0" stop-color="#fff3cf"/><stop offset=".7" stop-color="#f4dfa8"/><stop offset="1" stop-color="#d3b06a"/></radialGradient></defs>')
Z=[('B1','Budzik klapkowy','duże klapki jak na dworcowej tablicy, obudowa z orzecha',b1),('B2','Radiobudzik','czerwone cyfry, a na skali radia godziny nawyków',b2),('B3','Budzik tarczowy','podświetlana tarcza, czerwona wskazówka na godzinie nawyku',b3),('B4','Budzik rolkowy','pomarańczowy plastik, cyfry na czarnych rolkach',b4),('B5','Świecące cyfry','zielonożółty wyświetlacz i klawisze maszynowe',b5)]
open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}</style>{DEF2}<div class="arkusz">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="st">Minutnik stoi: aktualna godzina</div><div class="pow"><div class="w">{f(0)}</div></div><div class="st">Minutnik odlicza</div><div class="pow"><div class="w">{f(1)}</div></div></div>' for k,n,o,f in Z)+'</div>')
