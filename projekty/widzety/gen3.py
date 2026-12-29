g=open('gen.py').read(); g2=open('gen2.py').read()
exec(g[:g.index("CSS=F+")]); P1=P
exec(g2[:g2.index("def strona(")]) # pomocnicze + CSS z rozszerzeniami
Q=[]
# 3: dochodzi klawisz „+”
n,o,m,j,d=P1[2]
m=m.replace('style="left:218px;top:70px;transform:rotate(-10deg);font-size:24px','style="left:204px;top:72px;transform:rotate(-10deg);font-size:24px')+el(312,62,30,30,'klawisz','','+')
Q.append(('3','Maszynopis z kalką','pismo z maszyny, kalka i kopia pod spodem, „+” to klawisz',m,j,d))
# 6: pieczątka nie wchodzi na tekst, cieplejszy rachunek
n,o,m,j,d=P1[5]
i=m.index('<div class="pie'); k=m.index('</div>',i)+6; m=m[:i]+pieczec(262,60,'NA DZIŚ',-7,15,.72)+m[k:]
Q.append(('6','Kwity i bilety','kwit z odcinkiem, rachunek z baru mlecznego, skasowany bilet',m,j.replace('class="parag','class="parag ciep'),d))
# 10: Dyscyplina jako ta sama metalowa szafka
n,o,m,j,d=P1[9]
def szf(y,h,ot=False): return el(8,y,WD-16,h,'szf'+(' ot' if ot else ''))
d=szu(0,0,WD,HM,'')+dym(14,9,'dyscyplina','#8c1c1c',-.3,13.5)+dym(196,9,'1 z 3','#1f1b19',.4,13.5)
d+=szf(36,62,True)+el(16,43,140,48,'ramk')+el(20,47,132,40,'wnek')+beb(25,50,w=22,h=31)+ety(164,45,82,27,t(0,2,'Spacer','cp b','font-size:14px;width:74px;text-align:center'))+el(176,77,58,13,'uchw')
for y,tx,kl in ((101,'21:00 Czytam książkę','#fffaf0'),(136,'<s>07:30 Nauka</s>','#ddd0b4')):
    d+=szf(y,33)+el(16,y+4,184,25,'ramk')+el(19,y+7,178,19,'pap etk','background-color:'+kl,t(6,1,tx,'cp','font-size:13px'+(';color:#6d655a' if '<s>' in tx else '')))+el(208,y+9,38,14,'uchw')
Q.append(('10','Szafa kartotekowa','Dyscyplina to teraz te same metalowe szufladki i taśma co reszta',m,j,d))
# 10A w drewnie
def frontd(w,h,et,b=46): return el(0,h-b,w,b,'dszu fr2')+mos(16,h-b+9,w*.52,28,t(0,3,et,'cp b',f'font-size:13.5px;width:{w*.52-8:.0f}px;text-align:center'))+el(w-92,h-b+13,62,20,'musz')
boki=lambda w,h,y=26: el(0,y,9,h-y-20,'bok')+el(w-9,y,9,h-y-20,'bok')+el(0,y,w,h-y-10,'wnd')
m=boki(W,HM)+zakl(12,0,336,90,226,54,t(238,2,'ŚR','cp b','font-size:12px'),'#d9c9a4')+zakl(12,5,336,90,166,54,t(178,2,'WT','cp b','font-size:12px'),'#e2d4b4')+zakl(11,10,338,140,10,140,t(22,2,'PON. 28 GRUDNIA','cp b','font-size:12.5px;color:#8c1c1c')+''.join(t(16,27+i*20,f'<u class="kw"></u>{z}','cp','font-size:14.5px') for i,z in enumerate(ZAD))+t(16,88,'<b>obiad:</b> gulasz z kaszą','cp','font-size:13px;color:#8c1c1c')+t(214,67,WIE,'cp','font-size:13px;color:#6d655a')+t(214,88,'nawyki 1 z 3','cp','font-size:13px'),'#f3ead4')+frontd(W,HM,'SPRAWY BIEŻĄCE')+el(314,38,26,26,'kolko','','+')
j=boki(W,HJ)
for i,(a,b) in enumerate(zip(DN,OB)):
    zx=6+i*23.5; j+=zakl(11,i*26.5,338,90,zx,188,t(zx+14,1.5,f'<b style="display:inline-block;width:30px">{a}</b>{"<b>"+b+"</b>" if i==0 else b}','cp','font-size:14px;'+('color:#f7f1e3' if i==0 else '')),'#a32220' if i==0 else ['#f3ead4','#e6d8b8'][i%2])
j+=frontd(W,HJ,'JADŁOSPIS • TYDZ. 53',52)
d=boki(WD,HM)+zakl(12,0,238,90,148,60,t(164,2,'21:00','cp b','font-size:12px'),'#dccca6')+zakl(11,6,240,140,8,112,t(18,2,'DYSCYPLINA','cp b','font-size:12.5px;color:#8c1c1c')+t(130,30,'Spacer','cp b','font-size:15.5px')+t(130,49,'w toku','cp','font-size:12px;color:#6d655a')+t(12,72,'<u class="kw"></u>21:00 Czytam książkę','cp','font-size:13.5px')+t(12,93,'<u class="kw x"></u><s>07:30 Nauka</s>','cp','font-size:13.5px;color:#6d655a'),'#f3ead4')+beb(22,32,w=20,h=29)+frontd(WD,HM,'WYKONANO 1 Z 3',42)
Q.append(('10A','Drewniana szuflada','fiszki z zakładkami w drewnianej szufladzie z mosiądzem',m,j,d))
# strona wyboru w aplikacji
mini=lambda x,y,q,on: f'<div class="mn{" on" if on else ""}" style="left:{x}px;top:{y}px"><div class="sk">{q[3]}</div><b>{q[1]}</b></div>'
wyb=f'''<div class="fon apk"><div class="nag" style="padding:0 2px"><i>WYBÓR</i>w ustawieniach Telefon</div><div class="op">tak wyglądałby wybór stylu w aplikacji, propozycja</div>
<div class="gor"><b>TELEFON</b><span>poniedziałek, 28 grudnia</span></div><div class="w kr2"><div class="ty">WYGLĄD WIDŻETÓW</div>{mini(12,40,Q[0],1)}{mini(172,40,Q[1],0)}{mini(12,154,Q[2],0)}{mini(172,154,Q[3],0)}
<div class="ln" style="top:270px"></div><div class="ty2" style="top:280px">Albo każdy widżet osobno</div>'''+''.join(f'<div class="wr" style="top:{306+i*42}px"><b>{a}</b><span>{b}<i>▾</i></span></div>' for i,(a,b) in enumerate([('Meldunek dnia','Maszynopis z kalką'),('Jadłospis','Kwity i bilety'),('Dyscyplina','Drewniana szuflada')]))+'<div class="ln" style="top:438px"></div><div class="ty2" style="top:449px">Dodaj na ekran główny</div><div class="gz" style="left:12px;top:474px">MELDUNEK DNIA</div><div class="gz" style="left:128px;top:474px">JADŁOSPIS</div><div class="gz" style="left:216px;top:474px">DYSCYPLINA</div></div></div>'
CSS+='''
.ciep{background-color:#f6ecd4!important;background-image:linear-gradient(90deg,rgba(90,60,20,.12),transparent 12% 88%,rgba(90,60,20,.12)),url(papier.png)!important}
.fr2~.mosi{z-index:4}.fr2~.etk{z-index:5}
.wnek{background:#14110f;box-shadow:inset 0 2px 5px #000;z-index:3}
.fr2{border-radius:2px 2px 5px 5px;box-shadow:0 0 0 1.4px #2f1b0b,0 -3px 6px rgba(0,0,0,.45),0 4px 6px rgba(0,0,0,.5),inset 0 1.5px 0 rgba(255,225,180,.65),inset 0 -2px 3px rgba(0,0,0,.4);z-index:3}
.bok{background:linear-gradient(90deg,rgba(255,225,180,.35),rgba(0,0,0,.25)),url(drewno.png) 30px 200px,#8f5f35;background-blend-mode:multiply;border-radius:2px 2px 0 0;box-shadow:0 0 0 1px #2f1b0b;z-index:1}.wnd{background:linear-gradient(#1f130a,#3a2413)}
.musz{background:radial-gradient(90% 120% at 50% 0,#fff0c4,#c79c48 45%,#7a5a22);border-radius:4px 4px 16px 16px;box-shadow:0 4px 4px rgba(0,0,0,.6),inset 0 -5px 6px rgba(70,45,10,.55),inset 0 1px 0 rgba(255,245,215,.8);z-index:4}
.gor{background:#8c1c1c;color:#f1ebdd;padding:9px 14px 8px;box-shadow:0 2px 5px rgba(0,0,0,.4)}.gor b{display:block;font:700 18px/1.1 Oswald;letter-spacing:1px}.gor span{font:400 11.5px Courier}
.w.kr2{height:526px;background:linear-gradient(135deg,rgba(255,255,255,.2),transparent),url(papier.png),#f4efe2;background-blend-mode:multiply;border:1px solid #a89f88;margin:12px 0 0;width:336px;left:12px}
.kr2 .ty{left:0;right:0;top:10px;text-align:center;font:700 16px Oswald;letter-spacing:1.5px;color:#1c1917}.ty2{left:12px;font:500 13.5px Oswald;letter-spacing:.5px;color:#8c1c1c;text-transform:uppercase}.ln{left:12px;right:12px;border-top:1px dashed #a89f88}
.mn{width:152px;height:106px;border:1.5px solid #a89f88;background:#3a3430;overflow:hidden;border-radius:3px}.mn.on{border:3px solid #8c1c1c}.mn .sk{left:7px;top:7px;width:360px;height:178px;transform:scale(.385);transform-origin:0 0}.mn.on .sk{left:5.5px;top:5.5px}.kr2 .mn>b{position:absolute!important;left:0;right:0;bottom:0;background:#f4efe2;color:#1c1917;font:500 12.5px/24px Oswald;text-align:center;letter-spacing:.3px;z-index:9}.mn.on>b{background:#8c1c1c!important;color:#f7f1e3!important}
.wr{left:12px;right:12px;height:36px}.wr>b{position:absolute!important;left:0;top:7px;font:500 14px Oswald;color:#1c1917}.wr>span{position:absolute!important;right:0;top:2px;width:186px;height:31px;border:1px solid #8a7f6e;background:#fffaf0;font:400 12.5px/31px Courier;padding-left:8px;color:#1c1917}.wr i{position:absolute!important;right:8px;top:0;font-style:normal;color:#8c1c1c}
.gz{background:#1c1917;color:#f1ebdd;font:500 12px Oswald;letter-spacing:.6px;padding:7px 9px}'''
def strona(z): return f'<!doctype html><meta charset=utf8><style>{CSS}</style><svg width=0 height=0 style="position:absolute"><defs><radialGradient id="sr" cx=".35" cy=".3"><stop offset="0" stop-color="#efe9dc"/><stop offset="1" stop-color="#6d6861"/></radialGradient></defs></svg><div class="arkusz">'+''.join(f'<div class="fon"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="w" style="height:{HM}px">{m}</div><div class="w" style="height:{HJ}px">{j}</div><div class="w" style="height:{HM}px">{d}<div class="ap"><img src="icon-512.png"><span>P.R.L.</span></div></div></div>' for (k,n,o,m,j,d) in z)+wyb+'</div>'
h=strona(Q); open('a.html','w').write(h); open('b.html','w').write('x')
for tg in ('b','s','u','span'): assert h.count('<'+tg+'>')+h.count('<'+tg+' ')==h.count('</'+tg+'>'),tg
