import random,math,glob
R=random.Random(4)
F=''
for fam,k,gr in [('Oswald','oswald',[400,500,700]),('Courier','courier-prime',[400,700]),('Caveat','caveat',[500,700]),('Kalam','kalam',[400]),('Bebas','bebas-neue',[400]),('Szablon','saira-stencil-one',[400])]:
    for g in gr:
        for sub,z in [('latin-ext','U+0100-02FF'),('latin','U+0000-00FF,U+2000-206F,U+2190-2300')]:
            F+=f"@font-face{{font-family:{fam};font-weight:{g};src:url(node_modules/@fontsource/{k}/files/{k}-{sub}-{g}-normal.woff2);unicode-range:{z}}}"
ZAD=['Zadzwonić do urzędu','Odebrać paczkę','Podlać kwiaty']; WIE='i jeszcze 2'
DN=['PN','WT','ŚR','CZ','PT','SB','ND']; OB=['Gulasz z kaszą','Pomidorowa','Pierogi ruskie','Żurek','Placki','Leczo','Rosół']
def rwane(w,h,boki='b',ampl=4,krok=5):
    """wielokąt z rwanymi krawędziami"""
    p=[]
    def b(n,f):
        i=0
        while i<n: p.append(f(i,R.uniform(0,ampl))); i+=R.uniform(krok*.5,krok*1.4)
    b(w,lambda i,a:(i,a if 't' in boki else 0)); p.append((w,0)); b(h,lambda i,a:(w-(a if 'r' in boki else 0),i)); p.append((w,h)); b(w,lambda i,a:(w-i,h-(a if 'b' in boki else 0))); p.append((0,h)); b(h,lambda i,a:((a if 'l' in boki else 0),h-i))
    return 'polygon('+','.join(f'{x:.1f}px {y:.1f}px' for x,y in p)+')'
def zab(w,h,s=8,g=5,gora=False):
    p=[(0,0)]
    if gora:
        p=[]; x=0
        while x<w: p+=[(x,g),(x+s/2,0)]; x+=s
        p.append((w,g))
    else: p.append((w,0))
    p.append((w,h-g)); x=w
    while x>0: p+=[(x-s/2,h),(x-s,h-g)]; x-=s
    return 'polygon('+','.join(f'{max(0,min(w,x)):.1f}px {y:.1f}px' for x,y in p)+')'
def el(x,y,w,h,kl='',st='',tr=''): return f'<div class="{kl}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{tr}</div>'
def kart(x,y,w,h,kl,tr,rot=0,clip='',st=''): # papier z cieniem mimo wycięcia
    return f'<div class="ci" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="{kl} pel" style="{"clip-path:"+clip+";" if clip else ""}{st}">{tr}</div></div>'
def spinacz(x,y,rot=0,s=1,kol='#6f6a63'): return f'<svg style="left:{x}px;top:{y}px;width:{17*s}px;height:{46*s}px;transform:rotate({rot}deg)" viewBox="0 0 17 46"><g fill="none" stroke-linecap="round"><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" transform="translate(1.2,1.4)" stroke="rgba(0,0,0,.35)" stroke-width="2"/><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" stroke="{kol}" stroke-width="2.1" transform="translate(1,1)"/><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" stroke="#d8d3ca" stroke-width=".7" transform="translate(.6,.7)"/></g></svg>'
def pin(x,y,kol='#a32020'): return f'<svg style="left:{x-9}px;top:{y-9}px;width:24px;height:24px" viewBox="0 0 24 24"><ellipse cx="14" cy="15" rx="7" ry="5" fill="rgba(0,0,0,.38)"/><circle cx="9.5" cy="9.5" r="7" fill="{kol}"/><circle cx="9.5" cy="9.5" r="4" fill="rgba(0,0,0,.18)"/><circle cx="9" cy="8.6" r="3.7" fill="{kol}"/><ellipse cx="7.3" cy="6.8" rx="2" ry="1.3" fill="rgba(255,255,255,.65)"/></svg>'
def sruba(x,y,rot=20): return f'<svg style="left:{x-6}px;top:{y-6}px;width:13px;height:13px" viewBox="0 0 13 13"><circle cx="6.8" cy="7" r="5.6" fill="rgba(0,0,0,.4)"/><circle cx="6.2" cy="6.2" r="5.2" fill="url(#sr)"/><path d="M2.4 6.2H10" stroke="#3a3632" stroke-width="1.4" transform="rotate({rot} 6.2 6.2)"/></svg>'
def pieczec(x,y,t,rot=-8,roz=15,op=.82,kl='',ram=2.2): return f'<div class="pie {kl}" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);font-size:{roz}px;opacity:{op};border-width:{ram}px">{t}</div>'
def beb(x,y,t='24:55',w=22,h=32,kl=''): 
    o=''; po=False
    for c in t:
        if c==':': o+='<i>:</i>'; po=True
        else: o+=f'<b class="{"r" if po else ""}" style="width:{w}px;height:{h}px;font-size:{h*.72:.0f}px">{c}</b>'
    return f'<div class="beb {kl}" style="left:{x}px;top:{y}px">{o}</div>'
def t(x,y,txt,kl='',st=''): return f'<div class="t {kl}" style="left:{x}px;top:{y}px;{st}">{txt}</div>'
W,HM,HJ,WD=360,178,264,262
P=[]
# 1 ------------------------------------------------ TECZKA AKT
tabk=lambda w,h,a,b,g=18: f'polygon(0 {g}px,{a}px {g}px,{a+9}px 0,{b-9}px 0,{b}px {g}px,{w}px {g}px,{w}px {h}px,0 {h}px)'
m=kart(0,0,W,HM,'kar',t(26,3,'AKTA DNIA • PON. 28 XII','cp b','font-size:11.5px;color:#3a2a14'),0,tabk(W,HM,14,206))
m+=kart(12,26,322,140,'pap',''.join(t(16,14+i*22,f'<u class="kw"></u>{z}','cp','font-size:14.5px') for i,z in enumerate(ZAD))+t(16,80,'… '+WIE,'cp','font-size:13px;color:#6d655a')+t(16,112,'<b>obiad:</b> gulasz z kaszą','cp','font-size:12.5px;color:#8c1c1c')+t(222,112,'nawyki 1 z 3','cp','font-size:12.5px'),-.7)
m+=spinacz(286,8,6)+pieczec(196,84,'DO ZAŁATWIENIA',-9,13)+el(332,58,26,34,'zakl','','+')
j=kart(0,0,W,HJ,'kar',t(172,3,'JADŁOSPIS • TYDZ. 53','cp b','font-size:11.5px;color:#3a2a14'),0,tabk(W,HJ,158,344))
j+=kart(12,27,334,226,'pap',''.join(t(14,11+i*29,f'<b class="cp" style="display:inline-block;width:38px;color:#8c1c1c">{d}</b>{o}','cp','font-size:15.5px;width:300px;padding-bottom:4px;border-bottom:1px dotted #a89a80') for i,(d,o) in enumerate(zip(DN,OB))),.5)
j+='<svg class="ol" style="left:14px;top:27px;width:220px;height:42px" viewBox="0 0 220 42"><path d="M12 22C10 6 60 3 118 5S207 9 206 22 150 38 96 37 14 34 11 20C10 13 24 8 40 6" fill="none" stroke="#a32020" stroke-width="1.9" opacity=".8"/></svg>'+spinacz(318,14,5)
d=kart(0,0,WD,HM,'kar',t(24,3,'DYSCYPLINA','cp b','font-size:11.5px;color:#3a2a14'),0,tabk(WD,HM,12,122))
d+=kart(12,27,238,140,'pap',t(14,72,'<u class="kw"></u>21:00 Czytam książkę','cp','font-size:13.5px')+t(14,95,'<u class="kw x"></u><s>07:30 Nauka</s>','cp','font-size:13.5px;color:#6d655a')+t(142,20,'Spacer<br><span style="font-size:11px;color:#6d655a">w toku</span>','cp b','font-size:15px'),.6)+beb(24,42)+pieczec(166,132,'1 z 3',-6,14)
P.append(('Teczka akt','tekturowa teczka z zakładką, kartka pod spinaczem',m,j,d))
# 2 ------------------------------------------------ ZDZIERAK
def listek(x,y,w,h,g,s,dol,rot=0,akt=False,rs=52): return kart(x,y,w,h,'pap',f'<div class="zdr{" ak" if akt else ""}">{g}</div><div class="zdn" style="font-size:{rs}px">{s}</div><div class="zdd">{dol}</div>',rot,rwane(w,h,'b',4,6))
okuc=lambda w: el(0,0,w,15,'blacha','border-radius:3px')+el(8,4,7,7,'nit')+el(w-15,4,7,7,'nit')
m=el(5,10,120,164,'stos')+listek(4,8,120,162,'PONIEDZIAŁEK','28','GRUDZIEŃ 2026',0,True,86)+f'<div class="ci" style="left:0;top:0;width:128px;height:15px">{okuc(128)}</div>'
m+=kart(134,8,222,162,'pap',''.join(t(14,12+i*23,f'<u class="kw"></u>{z}','cp','font-size:14px') for i,z in enumerate(ZAD))+t(14,81,'… '+WIE,'cp','font-size:12.5px;color:#6d655a')+t(14,110,'OBIAD','os','font-size:10px;letter-spacing:1px;color:#8c1c1c')+t(14,123,'Gulasz z kaszą','cp b','font-size:13px')+t(142,110,'NAWYKI','os','font-size:10px;letter-spacing:1px;color:#8c1c1c')+t(142,123,'1 z 3','cp b','font-size:13px'),.5,rwane(222,162,'b',4,6))+el(332,2,24,24,'kolko','','+')
j=''
for i,(a,b) in enumerate(zip(DN,OB)):
    x,y=(i*90 if i<4 else (i-4)*90+45),(0 if i<4 else 134)
    j+=el(x+4,y+8,82,120,'stos')+kart(x+3,y+7,82,118,'pap',f'<div class="zdr{" ak" if i==0 else ""}" style="font-size:11px">{["PON.","WT.","ŚR.","CZW.","PT.","SOB.","NIEDZ."][i]} {28+i if i<4 else i-3}</div><div class="zdo">{b}</div>',R.uniform(-1.2,1.2),rwane(82,118,'b',4,5))+f'<div class="ci" style="left:{x}px;top:{y}px;width:88px;height:10px">{el(0,0,88,10,"blacha","border-radius:2px")}</div>'
d=el(5,10,250,162,'stos')+kart(4,8,252,160,'pap',f'<div class="zdr ak" style="font-size:13px">DYSCYPLINA • 1 z 3</div>'+t(148,45,'Spacer<br><span style="font-size:11px;color:#6d655a">do 18:30</span>','cp b','font-size:16px')+t(16,96,'<u class="kw"></u>21:00 Czytam książkę','cp','font-size:13.5px')+t(16,119,'<u class="kw x"></u><s>07:30 Nauka</s>','cp','font-size:13.5px;color:#6d655a'),0,rwane(252,160,'b',4,6))+f'<div class="ci" style="left:0;top:0;width:260px;height:15px">{okuc(260)}</div>'+beb(20,52)
P.append(('Zdzierak','kartki z kalendarza ściennego, blaszka u góry, urwany dół',m,j,d))
# 3 ------------------------------------------------ MASZYNOPIS Z KALKĄ
def arkusz(w,h,tr,rot=0): return kart(9,8,w-14,h-12,'przeb','',1.6)+kart(6,6,w-14,h-12,'kalka','',.8)+kart(2,2,w-14,h-12,'pap masz',tr+''.join(el(9,yy,11,11,'dziura') for yy in ((h-12)*.25,(h-12)*.68)),rot)
m=arkusz(W,HM,t(34,13,'<span style="letter-spacing:3px;border-bottom:1.5px solid">MELDUNEK DNIA</span>','cp b','font-size:14px')+t(242,14,'28.XII.26','cp','font-size:12.5px')+''.join(t(34,39+i*20,f'{i+1}. {z.lower()}','cp zl','font-size:15px') for i,z in enumerate(ZAD))+t(34,99,'4. '+WIE+' ...','cp','font-size:15px')+t(34,130,'obiad: gulasz z kaszą','cp b','font-size:13px')+t(236,130,'nawyki: 1/3','cp','font-size:13px'))+pieczec(218,70,'PILNE',-10,24)+spinacz(318,0,4,.9)
j=arkusz(W,HJ,t(34,13,'<span style="letter-spacing:5px;border-bottom:1.5px solid">JADŁOSPIS</span>','cp b','font-size:15px')+''.join(t(34,46+i*28,f'{"<b>" if i==0 else ""}{a.lower()} {"."*(30-len(b))} {b.lower()}{"</b>" if i==0 else ""}','cp zl','font-size:14.5px;white-space:pre') for i,(a,b) in enumerate(zip(DN,OB))))
d=arkusz(WD,HM,t(32,13,'<span style="letter-spacing:3px;border-bottom:1.5px solid">DYSCYPLINA</span>','cp b','font-size:14px')+t(152,48,'spacer','cp b','font-size:15px')+t(152,66,'w toku ...','cp','font-size:12px')+t(32,100,'21:00 czytam książkę','cp zl','font-size:14px')+'<div class="t cp" style="left:32px;top:122px;font-size:14px"><span>07:30 nauka</span><span style="position:absolute;left:0;top:1px;font-weight:700">xxxxxxxxxxx</span></div>')+beb(30,44,w=20,h=30)
P.append(('Maszynopis z kalką','pismo z maszyny, pod spodem kalka i kopia, zrobione wykreślone iksami',m,j,d))
# 4 ------------------------------------------------ TELEGRAM
tas=lambda x,y,tx,rot=0,fs=13.5,st='': f'<div class="ci" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)"><div class="tasma" style="font-size:{fs}px;{st}">{tx}</div></div>'
druk=lambda w,h,tr: kart(0,0,w,h,'tel',f'<div class="telr"></div>'+tr,0,rwane(w,h,'r',2,5))
m=druk(W,HM,t(16,11,'TELEGRAM','os b','font-size:24px;letter-spacing:5px;color:#5c1512')+t(182,12,'URZĄD: DZIŚ<br>PON. 28 GRUDNIA','os','font-size:10px;letter-spacing:.8px;line-height:1.35;color:#5c1512')+el(12,43,336,1.5,'','background:#5c1512'))
m+=''.join(tas(16+[0,3,1][i],51+i*24,f'== {z.upper()}',[-.6,.5,-.3][i]) for i,z in enumerate(ZAD))+tas(232,99,'+ 2 DALSZE',.8,12)+tas(16,136,'OBIAD GULASZ Z KASZĄ',.4,12.5,'color:#8c1c1c')+tas(226,137,'NAWYKI 1 Z 3',-.6,12.5)+f'<div class="okr" style="left:276px;top:8px;transform:rotate(-12deg)"><span>P.R.L.</span><b>28.12</b><span>17:00</span></div>'+el(326,56,24,24,'kolko','','+')
j=druk(W,HJ,t(16,10,'TELEGRAM Z KUCHNI','os b','font-size:20px;letter-spacing:3px;color:#5c1512')+el(12,40,336,1.5,'','background:#5c1512')+''.join(t(17,52+i*29,a,'os b',f'font-size:14px;color:#5c1512') for i,a in enumerate(DN)))
j+=''.join(tas(48+R.uniform(0,6),49+i*29,b.upper(),R.uniform(-.8,.8),16 if i==0 else 14.5,'background-color:#1c1917;color:#f4efe2;' if i==0 else '') for i,b in enumerate(OB))+f'<div class="okr" style="left:270px;top:178px;transform:rotate(10deg)"><span>KUCHNIA</span><b>53</b><span>TYDZIEŃ</span></div>'
d=druk(WD,HM,t(14,10,'DEPESZA','os b','font-size:20px;letter-spacing:3px;color:#5c1512')+t(136,13,'DYSCYPLINA<br>NR 1 Z 3','os','font-size:10px;letter-spacing:.8px;line-height:1.3;color:#5c1512')+el(10,40,242,1.5,'','background:#5c1512'))+beb(14,50)+tas(132,57,'SPACER',1,15)+tas(14,100,'21:00 CZYTAM KSIĄŻKĘ',-.5,13)+tas(14,128,'07:30 NAUKA = WYKONANO',.5,12,'color:#746a5c')
P.append(('Telegram','naklejane paski z dalekopisu na druku pocztowym, okrągły datownik',m,j,d))
# 5 ------------------------------------------------ KARTA DZIURKOWANA
rog=lambda w,h: f'polygon(22px 0,{w}px 0,{w}px {h}px,0 {h}px,0 24px)'
def dziurki(w,y,rz,ile=.3):
    o=''
    for r in range(rz):
        for c in range(int((w-26)//9)):
            x=14+c*9
            if R.random()<ile: o+=f'<rect x="{x}" y="{y+r*13}" width="4.6" height="10" fill="#221d19"/><rect x="{x}" y="{y+r*13}" width="4.6" height="2" fill="#000"/>'
            else: o+=f'<text x="{x-.3}" y="{y+r*13+8.5}" font-size="8" font-family="Courier" fill="#a98a56">{r if r<10 else 0}</text>'
    return o
kd=lambda w,h,tr,dz: kart(0,0,w,h,'dzk',f'<svg style="left:0;top:0;width:{w}px;height:{h}px">{dz}</svg>'+tr,0,rog(w,h))
m=kd(W,HM,t(30,9,'PONIEDZIAŁEK 28 GRUDNIA','cp b','font-size:14px;letter-spacing:.5px')+''.join(t(16,34+i*21,f'{["■","■","■"][i]} {z}','cp','font-size:14.5px') for i,z in enumerate(ZAD))+t(212,76,'■ '+WIE,'cp','font-size:14px')+el(12,104,336,1,'','background:#a98a56')+t(16,152,'OBIAD: GULASZ Z KASZĄ','cp b','font-size:12.5px;color:#8c1c1c')+t(246,152,'NAWYKI 1/3','cp b','font-size:12.5px'),dziurki(W,109,3,.32))+el(322,6,28,24,'klaw','','+')
j=kd(W,HJ,t(30,9,'JADŁOSPIS • TYDZIEŃ 53','cp b','font-size:14px;letter-spacing:.5px')+''.join(el(12,33+i*31,336,29,'',f'background:{"rgba(140,28,28,.16)" if i==0 else "transparent"};border-bottom:1px solid #b89a66')+t(18,39+i*31,a,'cp b','font-size:14px;color:#8c1c1c')+t(52,38+i*31,b,'cp'+(' b' if i==0 else ''),'font-size:15.5px') for i,(a,b) in enumerate(zip(DN,OB))),''.join(f'<rect x="{214+k*18}" y="{42+i*31}" width="6" height="13" rx=".6" fill="{"#221d19" if k==i else "none"}" stroke="#a98a56" stroke-width=".8"/>' for i in range(7) for k in range(7)))
d=kd(WD,HM,t(30,9,'KARTA ZEGAROWA','cp b','font-size:14px')+t(196,10,'1 / 3','cp b','font-size:13px;color:#8c1c1c')+''.join(el(12,80+i*22,238,21,'','border-bottom:1px solid #b89a66;') for i in range(-0,3))+t(16,84,'WEJ. 17:30 Spacer','cp b','font-size:13.5px')+t(16,106,'PLAN 21:00 Czytam książkę','cp','font-size:13.5px')+t(16,128,'ODB. 07:30 Nauka','cp','font-size:13.5px;color:#6d5c3c')+t(136,44,'trwa zmiana','cp','font-size:13px'),dziurki(WD,154,1,.4)+'<rect x="232" y="130" width="7" height="13" fill="#221d19"/><rect x="232" y="86" width="7" height="13" fill="none" stroke="#a98a56"/><rect x="232" y="108" width="7" height="13" fill="none" stroke="#a98a56"/>')+beb(14,34,w=21,h=30)
P.append(('Karta dziurkowana','karta z zakładowego ośrodka obliczeniowego i karta zegarowa',m,j,d))
# 6 ------------------------------------------------ KWITY
gil=lambda w,h,op=.35: '<svg style="left:0;top:0;width:%dpx;height:%dpx;opacity:%s">'%(w,h,op)+''.join('<path d="M'+' '.join(f'{x} {h/2+math.sin(x/17+k*.42)*h*.42*math.cos(k*.21):.1f}' for x in range(0,w+6,6))+'" fill="none" stroke="#a5825a" stroke-width=".6"/>' for k in range(16))+'</svg>'
m=kart(0,0,W,HM,'kwit',gil(W,HM)+el(0,0,44,HM,'','border-right:2px dashed #7b6a50')+'<div class="t os" style="left:-47px;top:78px;width:140px;transform:rotate(-90deg);text-align:center;font-size:12px;letter-spacing:2px;color:#5c1512">ODCINEK 28 XII</div>'+t(58,12,'KWIT NA DZIŚ','os b','font-size:18px;letter-spacing:2px')+t(238,12,'№ 004728','cp b','font-size:17px;color:#a32020')+''.join(t(58,44+i*23,f'<u class="kw"></u>{z}','cp','font-size:14.5px;width:284px;border-bottom:1px dotted #8f7c5e;padding-bottom:1px') for i,z in enumerate(ZAD))+t(238,90,WIE,'cp','font-size:12.5px;color:#6d655a')+t(58,124,'OBIAD','os','font-size:10px;letter-spacing:1px')+t(58,137,'Gulasz z kaszą','cp b','font-size:14px;color:#8c1c1c')+t(238,124,'NAWYKI','os','font-size:10px;letter-spacing:1px')+t(238,137,'1 z 3','cp b','font-size:14px'),0,zab(W,HM,9,5))+pieczec(240,54,'PRZYJĘTO',-7,15,.7)+el(8,8,26,26,'kolko','','+')
w2=300
j=kart(30,0,w2,HJ,'parag',t(0,11,'BAR MLECZNY „POD PLANEM”','cp b',f'font-size:15px;width:{w2}px;text-align:center')+t(0,30,'jadłospis tygodnia 53','cp',f'font-size:11.5px;width:{w2}px;text-align:center')+t(16,43,'- - - - - - - - - - - - - - - - - -','cp','font-size:12px;white-space:pre')+''.join((el(10,58+i*25,w2-20,23,'','background:#1c1917') if i==0 else '')+t(18,62+i*25,a,'cp b',f'font-size:14.5px;color:{"#f4efe2" if i==0 else "#8c1c1c"}')+t(54,62+i*25,b,'cp',f'font-size:14.5px;color:{"#f4efe2" if i==0 else "#1c1917"}')+t(238,62+i*25,'1 porc.' if i else 'dziś','cp',f'font-size:11.5px;color:{"#f4efe2" if i==0 else "#6d655a"}') for i,(a,b) in enumerate(zip(DN,OB)))+t(0,237,'SMACZNEGO','cp',f'font-size:11.5px;letter-spacing:4px;width:{w2}px;text-align:center'),-.6,zab(w2,HJ,8,5,True))
d=kart(0,0,WD,HM,'kwit',gil(WD,HM)+t(14,10,'BILET DYSCYPLINY','os b','font-size:16px;letter-spacing:1.5px')+t(178,11,'№ 0103','cp b','font-size:15px;color:#a32020')+t(136,46,'Spacer','cp b','font-size:16px')+t(136,65,'kurs w toku','cp','font-size:11.5px;color:#6d655a')+el(12,88,238,1,'','border-top:2px dashed #7b6a50')+t(14,99,'<b>21:00</b> Czytam książkę','cp','font-size:14px')+t(14,123,'<b>07:30</b> <s>Nauka</s>','cp','font-size:14px;color:#6d655a')+t(14,148,'1 z 3 przejazdów','cp','font-size:11.5px'),0,f"path(evenodd,'M0 0H{WD}V79a9 9 0 0 0 0 18V{HM}H0V97a9 9 0 0 0 0-18ZM214 134a9 9 0 1 0 18 0a9 9 0 1 0-18 0Z')")+beb(14,40,w=21,h=32)
P.append(('Kwity i bilety','druk ścisłego zarachowania, rachunek z baru mlecznego, skasowany bilet',m,j,d))
# 7 ------------------------------------------------ TABLICZKI EMALIOWANE
def odp(w,h,n): 
    o=''
    for _ in range(n):
        s=R.choice([0,1,2,3]); x=R.uniform(12,w-12) if s<2 else (R.uniform(3,7) if s==2 else w-R.uniform(3,7)); y=(R.uniform(3,7) if s==0 else h-R.uniform(3,7)) if s<2 else R.uniform(14,h-14); r=R.uniform(3,7.5)
        pt=lambda q:' '.join(f'{x+math.cos(a*.7)*q*R.uniform(.6,1.2):.1f},{y+math.sin(a*.7)*q*R.uniform(.6,1.2):.1f}' for a in range(9))
        o+=f'<polygon points="{pt(r*1.35)}" fill="#7a4a26" opacity=".55"/><polygon points="{pt(r)}" fill="#33261d"/>'
    return f'<svg style="left:0;top:0;width:{w}px;height:{h}px">{o}</svg>'
ema=lambda x,y,w,h,kl,tr,n=5: kart(x,y,w,h,'ema '+kl,tr+odp(w,h,n)+'<div class="blik"></div>',0,'','border-radius:11px')+sruba(x+13,y+13,R.uniform(0,170))+sruba(x+w-13,y+13,R.uniform(0,170))+sruba(x+13,y+h-13,R.uniform(0,170))+sruba(x+w-13,y+h-13,R.uniform(0,170))
m=ema(0,0,W,HM,'kr',el(6,6,W-12,HM-12,'','border:2.5px solid #8c1c1c;border-radius:7px')+el(6,6,W-12,34,'','background:#8c1c1c;border-radius:6px 6px 0 0')+t(0,10,'PONIEDZIAŁEK 28 GRUDNIA','be',f'font-size:24px;width:{W}px;text-align:center;color:#f3ecdb;letter-spacing:1.5px')+''.join(t(26,46+i*23,f'<u class="kw" style="border-width:2px"></u>{z}','os','font-size:16.5px') for i,z in enumerate(ZAD))+t(222,92,'… '+WIE,'os','font-size:15px;color:#6d655a')+el(24,122,312,2,'','background:#8c1c1c')+t(26,130,'OBIAD: <b>GULASZ Z KASZĄ</b>','os','font-size:15px;color:#8c1c1c')+t(252,130,'NAWYKI 1/3','os','font-size:15px'))
j=ema(0,0,W,HJ,'cz',el(6,6,W-12,HJ-12,'','border:2.5px solid #efe7d4;border-radius:7px')+t(0,12,'JADŁOSPIS','be',f'font-size:31px;letter-spacing:7px;width:{W}px;text-align:center;color:#efe7d4')+''.join((el(20,51+i*28,320,27,'','background:#efe7d4;border-radius:3px') if i==0 else '')+t(28,53+i*28,a,'be',f'font-size:22px;color:{"#8c1c1c" if i==0 else "#cfae6a"}')+t(66,53+i*28,b.upper(),'be',f'font-size:22px;letter-spacing:1px;color:{"#1c1917" if i==0 else "#efe7d4"}') for i,(a,b) in enumerate(zip(DN,OB))),6)
d=ema(0,0,WD,HM,'cw',el(6,6,WD-12,HM-12,'','border:2.5px solid #f3ecdb;border-radius:7px')+t(0,11,'UWAGA! DYSCYPLINA','be',f'font-size:24px;letter-spacing:1.5px;width:{WD}px;text-align:center;color:#f3ecdb')+t(162,51,'SPACER','be','font-size:27px;color:#f3ecdb')+t(26,94,'21:00 CZYTAM KSIĄŻKĘ','be','font-size:21px;color:#f3ecdb;letter-spacing:.6px')+t(26,122,'07:30 NAUKA ✓','be','font-size:21px;color:#e3aaa0;letter-spacing:.6px')+t(196,122,'1 Z 3','be','font-size:21px;color:#f3ecdb'),4)+beb(24,46,w=23,h=34)
P.append(('Tabliczki emaliowane','blaszane tabliczki z urzędu, śruby, połysk i odpryski rdzy',m,j,d))
# 8 ------------------------------------------------ KSIĘGA
def ks(w,h,tr,kol): return kart(0,0,w,h,'okl','',0,'','border-radius:3px 7px 7px 3px')+kart(15,5,w-21,h-10,'pap ksi',''.join(el(x,0,1,h,'','background:rgba(163,32,32,.5)') for x in kol)+'<div class="grzb"></div>'+tr,0,'','border-radius:0 4px 4px 0')
m=ks(W,HM,t(16,5,'Rejestr spraw • 28 grudnia, poniedziałek','cv b','font-size:20px;color:#2a2420')+''.join(t(16,34+i*24.5,f'{i+1}.','cv','font-size:20px')+t(42,32.5+i*24.5,z,'cv','font-size:22px') for i,z in enumerate(ZAD))+t(212,82,'+ '+WIE,'cv','font-size:20px;color:#6d5c4c')+t(16,117,'obiad:','cv','font-size:20px')+t(62,115,'Gulasz z kaszą','cv b','font-size:23px;color:#8c1c1c')+t(16,141,'nawyki:','cv','font-size:20px')+t(70,139,'1 z 3','cv b','font-size:23px'),[36,300])+el(322,0,13,64,'wst')+el(300,136,34,30,'olow','','+')
j=ks(W,HJ,t(16,5,'Jadłospis na tydzień 53','cv b','font-size:22px')+''.join(t(12,38.5+i*29.4,a.lower()+'.','cv','font-size:21px;color:#8c1c1c')+t(52,36+i*29.4,b,'cv'+(' b' if i==0 else ''),f'font-size:{25 if i==0 else 24}px') for i,(a,b) in enumerate(zip(DN,OB)))+'<svg class="ol" style="left:44px;top:60px;width:150px;height:10px" viewBox="0 0 150 10"><path d="M3 5C40 2 90 8 146 3M8 8C50 5 100 9 138 6" fill="none" stroke="#a32020" stroke-width="1.7"/></svg><img src="kawa.png" style="position:absolute;left:196px;top:120px;width:150px;opacity:.55">',[44,300]).replace('class="pap ksi','class="pap ksi k29')+el(318,0,13,80,'wst')
d=ks(WD,HM,t(14,5,'Dyscyplina','cv b','font-size:22px')+t(172,6,'1 z 3','cv b','font-size:20px;color:#8c1c1c')+t(128,46,'Spacer','cv b','font-size:25px')+t(14,90,'21:00','cv','font-size:20px;color:#8c1c1c')+t(58,88,'Czytam książkę','cv','font-size:22px')+t(14,115,'07:30','cv','font-size:20px;color:#8c1c1c')+t(58,113,'Nauka','cv','font-size:22px')+'<svg class="ol" style="left:108px;top:108px;width:34px;height:28px" viewBox="0 0 34 28"><path d="M3 15L12 25L31 3" fill="none" stroke="#a32020" stroke-width="2.6" stroke-linecap="round"/></svg>',[50])+beb(27,40,w=21,h=31)
P.append(('Księga podawcza','pismo odręczne w rejestrze, tasiemka i ślad po kawie',m,j,d))
# 9 ------------------------------------------------ GAZETKA ŚCIENNA
tl=lambda w,h: kart(0,0,w,h,'korek','',0,'','border-radius:5px')
m=tl(W,HM)
m+=kart(12,12,150,48,'czw',t(0,4,'PONIEDZIAŁEK','os b','font-size:12px;letter-spacing:2px;width:150px;text-align:center;color:#f3ecdb')+t(0,18,'28 GRUDNIA','os b','font-size:19px;letter-spacing:1px;width:150px;text-align:center;color:#f3ecdb'),-1.6)+pin(87,13,'#d8cfba')
m+=kart(178,10,168,44,'pap',t(12,12,ZAD[0],'cp b','font-size:13.5px'),1.2,rwane(168,44,'b',3,5))+pin(262,13)
m+=kart(16,72,152,42,'krat',t(14,9,ZAD[1],'cv b','font-size:22px'),1.5,rwane(152,42,'r',3,5))+pin(92,74)
m+=kart(184,64,152,42,'gaz',t(12,10,'PODLAĆ KWIATY','os b','font-size:16px;letter-spacing:.5px'),-1.8,rwane(152,42,'tb',3,5))+pin(258,66,'#d8cfba')
m+=kart(18,126,200,40,'pap',t(12,4,'OBIAD','os','font-size:9.5px;letter-spacing:1.5px;color:#8c1c1c')+t(12,16,'Gulasz z kaszą','cp b','font-size:15px;color:#8c1c1c'),-1,rwane(200,40,'r',3,5))+pin(206,130)
m+=kart(234,118,66,48,'krat',t(0,3,'1 z 3','cv b','font-size:22px;width:66px;text-align:center')+t(0,26,'nawyki','cv','font-size:16px;width:66px;text-align:center'),2)+pin(268,119,'#d8cfba')+el(314,132,30,30,'kolko','','+')
j=tl(W,HJ)+kart(14,14,332,238,'pap',t(0,10,'O G Ł O S Z E N I E','os b','font-size:20px;width:332px;text-align:center')+t(0,37,'jadłospis na ten tydzień • proszę zrywać','cp','font-size:11.5px;width:332px;text-align:center')+t(0,57,'<span style="background:#8c1c1c;color:#f3ecdb;padding:2px 10px">DZIŚ: GULASZ Z KASZĄ</span>','os b','font-size:16px;width:332px;text-align:center')+''.join(f'<div class="pasek" style="left:{i*47.4:.1f}px;width:47.4px;{"border-left:1px dashed #8f7c5e" if i else ""}"><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(zip(DN,OB))),0,'polygon(0 0,332px 0,'+','.join(f'{332-i*47.4-(1 if i else 0):.1f}px {238-R.uniform(0,5):.1f}px,{332-(i+1)*47.4+1.5:.1f}px {238-R.uniform(0,5):.1f}px,{332-(i+1)*47.4+.7:.1f}px 92px' for i in range(7))+',0 92px)')+pin(28,24)+pin(334,24)
def lit(s):
    o=''; x=0; st=[('#8c1c1c','#f3ecdb','Oswald'),('#efe7d4','#1c1917','Courier'),('#1c1917','#f3ecdb','Bebas'),('#d9c79c','#1c1917','Oswald'),('#efe7d4','#8c1c1c','Bebas')]
    for i,c in enumerate(s):
        a,b,f=st[(i*2+i//3)%5]; w=20 if c!='I' else 15; o+=f'<div class="ci" style="left:{x}px;top:{R.uniform(-2,2):.1f}px;transform:rotate({R.uniform(-5,5):.1f}deg)"><div style="position:relative;background:{a};color:{b};font:700 18px {f};width:{w}px;height:25px;line-height:25px;text-align:center;clip-path:{rwane(w,25,"tb",1.5,5)}">{c}</div></div>'; x+=w+2.4
    return o
d=tl(WD,HM)+f'<div style="left:15px;top:11px;position:absolute">{lit("DYSCYPLINA")}</div>'+kart(12,44,238,56,'pap',t(136,9,'Spacer','cp b','font-size:16px')+t(136,29,'trwa','cp','font-size:12px;color:#6d655a'),-.8)+beb(20,54,w=22,h=33)+pin(244,50)
d+=kart(14,110,156,28,'krat',t(9,3,'21:00 Czytam książkę','cv b','font-size:19px'),.9,rwane(156,28,'r',3,5))+kart(20,143,132,26,'gaz',t(9,3,'<s>07:30 Nauka</s>','cp','font-size:14px'),-1.2,rwane(132,26,'lr',3,5))+pin(166,118,'#d8cfba')+kart(184,112,62,48,'czw',t(0,6,'1 z 3','os b','font-size:23px;width:62px;text-align:center;color:#f3ecdb'),3)+pin(215,113,'#d8cfba')
P.append(('Gazetka ścienna','karteczki na pinezkach, ogłoszenie z paskami do zrywania',m,j,d))
# 10 ----------------------------------------------- SZAFA KARTOTEKOWA
dym=lambda x,y,tx,kol='#1f1b19',rot=0,fs=14: f'<div class="dymo" style="left:{x}px;top:{y}px;background-color:{kol};transform:rotate({rot}deg);font-size:{fs}px">{tx}</div>'
szu=lambda x,y,w,h,tr,uch=True: kart(x,y,w,h,'szu',tr,0,'','border-radius:3px')
ety=lambda x,y,w,h,tr: el(x,y,w,h,'ramk')+el(x+4,y+4,w-8,h-8,'pap etk','',tr)
uch=lambda x,y,w=70: el(x,y,w,17,'uchw')
m=szu(0,0,W,HM,ety(14,10,232,32,t(0,4,'PON. 28 GRUDNIA','cp b','font-size:15px;width:224px;text-align:center'))+uch(264,16,66))
m+=dym(14,52,ZAD[0],rot=-.4)+dym(14,78,ZAD[1],rot=.3)+dym(14,104,ZAD[2],rot=-.2)+dym(192,104,WIE,'#6d655a',.4,13)+dym(14,140,'obiad: gulasz z kaszą','#8c1c1c',.3)+dym(248,140,'1 z 3','#1f1b19',-.4)+el(312,60,34,34,'przyc','','+')
j=szu(0,0,W,HJ,'')
for i,(a,b) in enumerate(zip(DN,OB)):
    y=7+i*36
    j+=el(8,y,344,33,'szf'+(' ot' if i==0 else ''))+el(16,y+4,220,25,'ramk')+el(19,y+7,214,19,'pap etk','background-color:'+('#fffaf0' if i==0 else '#ddd0b4'),t(6,1,f'<b style="color:#8c1c1c;display:inline-block;width:32px">{a}</b>{"<b>"+b+"</b>" if i==0 else b}','cp','font-size:14.5px'))+el(262,y+9,66,14,'uchw')
d=kart(0,0,WD,HM,'bak','',0,'','border-radius:13px')+dym(74,11,'dyscyplina','#8c1c1c',0,14)+el(18,40,226,64,'okno')+beb(24,47,w=28,h=43)+t(186,53,'SPACER','os b','font-size:15px;color:#e9dfc8;letter-spacing:.5px')+t(186,75,'w toku','cp','font-size:12px;color:#b8ab93')+dym(18,115,'21:00 czytam książkę',rot=.3,fs=13)+dym(18,141,'07:30 nauka','#6d655a',-.4,13)+el(208,118,38,38,'galka')+sruba(12,12,30)+sruba(WD-12,12,80)
P.append(('Szafa kartotekowa','metalowe szufladki z etykietami, wytłaczana taśma, zegar zakładowy',m,j,d))
CSS=F+'''*{box-sizing:border-box;margin:0}body{background:#8a857c;font-family:Courier}
.arkusz{display:grid;grid-template-columns:repeat(5,384px);gap:18px;padding:18px;width:2028px}
.fon{background:radial-gradient(120% 70% at 30% 0,#5b544c,#322d29 60%,#26221f);border-radius:20px;padding:14px 12px 14px;height:770px;position:relative}
.nag{color:#f1ebdd;font:700 23px Oswald;letter-spacing:.5px;display:flex;gap:10px;align-items:center}.nag i{font:700 22px Oswald;font-style:normal;background:#8c1c1c;min-width:34px;height:34px;padding:0 6px;display:inline-flex;align-items:center;justify-content:center;border-radius:3px}.op{color:#c9bfae;font:400 12.5px Courier;margin:5px 0 12px;height:32px;line-height:1.25}
.w{position:relative;margin-bottom:15px}.w *{position:absolute}.w u,.w s,.w b,.w span,.w em,.w br,.w i,.w tspan{position:static}
.ci{filter:drop-shadow(0 1px 1px rgba(0,0,0,.45)) drop-shadow(1px 4px 5px rgba(0,0,0,.35))}.pel{left:0;top:0;right:0;bottom:0;width:100%;height:100%}
.t{white-space:nowrap;line-height:1.15;color:#1f1b18}.cp{font-family:Courier}.os{font-family:Oswald}.be{font-family:Bebas}.cv{font-family:Caveat;font-weight:500;color:#2a2622}.b,.t b{font-weight:700}.zl{letter-spacing:.2px}
.kw{display:inline-block;width:.72em;height:.72em;border:1.4px solid currentColor;margin-right:.5em;text-decoration:none}.kw.x{background:linear-gradient(45deg,transparent 42%,#a32020 42% 58%,transparent 58%),linear-gradient(-45deg,transparent 42%,#a32020 42% 58%,transparent 58%)}
.kar,.pap,.tel,.dzk,.kwit,.parag,.krat,.gaz,.przeb,.czw,.korek,.szu,.szf,.okl,.tasma{background-blend-mode:multiply}
.kar{background:linear-gradient(180deg,rgba(255,255,255,.12),transparent 30%,rgba(60,30,0,.2)),url(karton.png),#d8b27a}
.pap{background:linear-gradient(135deg,#fff,#efe6d2 85%),url(papier.png),#f6efdf}
.zakl{background:#8c1c1c;color:#f4efe2;font:700 20px Oswald;display:flex;align-items:center;justify-content:center;border-radius:0 5px 5px 0;box-shadow:1px 2px 3px rgba(0,0,0,.4)}
.kolko{background:#8c1c1c;color:#f4efe2;border-radius:50%;font:700 18px/1 Oswald;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 3px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.3);padding-bottom:2px}
.pie{border:2px solid #1c1917;color:#1c1917;font-family:Oswald;font-weight:700;letter-spacing:1.5px;padding:0 7px;line-height:1.4;white-space:nowrap;-webkit-mask:url(tusz.png);mix-blend-mode:multiply;border-radius:2px}
.beb{display:flex;gap:2px;background:#1c1917;padding:3px;border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.5),inset 0 0 0 1px #57524c}.beb b{background:linear-gradient(#8d8675,#f7f1e3 32%,#fffaf0 50%,#efe7d4 68%,#8d8675);color:#1c1917;font-family:Courier;font-weight:700;display:flex;align-items:center;justify-content:center;border-radius:1px}.beb b.r{background:linear-gradient(#470d0d,#94211f 32%,#a32826 50%,#8c1c1c 68%,#470d0d);color:#f7f1e3}.beb i{color:#f1ebdd;font:700 18px Courier;align-self:center}
.ol{mix-blend-mode:multiply}
.stos{background:repeating-linear-gradient(#e9dfc8 0 1.5px,#b8ab90 1.5px 2.5px);box-shadow:1px 3px 5px rgba(0,0,0,.45);border-radius:1px}
.blacha{background:linear-gradient(#6d6861,#d6d0c5 25%,#8b857b 55%,#57524c)}.nit{border-radius:50%;background:radial-gradient(circle at 35% 30%,#e8e2d6,#4a453f)}
.zdr{left:0;right:0;top:14px;text-align:center;font:700 13px Oswald;letter-spacing:1.2px;color:#8c1c1c}.zdr.ak{background:#8c1c1c;color:#f4efe2;top:6px;padding:7px 0 3px}.zdn{left:0;right:0;top:32px;text-align:center;font-family:Oswald;font-weight:700;color:#1c1917;line-height:1.15}.zdd{left:0;right:0;bottom:10px;text-align:center;font:500 12px Oswald;letter-spacing:1px;color:#1c1917}
.zdo{left:2px;right:2px;top:38px;bottom:8px;display:flex;align-items:center;justify-content:center;text-align:center;font:700 12.5px/1.2 Courier;color:#1c1917}
.kalka{background:linear-gradient(120deg,#35302e,#211d1c 50%,#3b3533)}.przeb{background:url(papier.png),#e6d9b4}.masz .cp{text-shadow:0 0 .5px rgba(0,0,0,.6)}.dziura{border-radius:50%;background:radial-gradient(#171412,#2d2826);box-shadow:inset 1px 1.5px 2px #000,0 0 0 1px rgba(120,100,70,.25)}
.tel{background:linear-gradient(135deg,rgba(255,255,255,.2),rgba(120,80,20,.12)),url(gazeta.png),#ecd9a6}.telr{left:6px;top:6px;right:6px;bottom:6px;border:1px solid #8a3a2c;opacity:.6}
.tasma{position:relative;background:url(papier.png),#fbf5e6;font-family:Courier;font-weight:700;color:#1f1b18;padding:3px 9px 1px;white-space:nowrap;letter-spacing:.3px;border-left:1px dashed #c8b998}
.w .ci>.tasma{position:relative}
.okr{width:62px;height:62px;border:2px solid #1c1917;border-radius:50%;outline:1px solid #1c1917;outline-offset:-6px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:500 8px/1.2 Oswald;letter-spacing:.6px;color:#1c1917;opacity:.72;-webkit-mask:url(tusz.png);mix-blend-mode:multiply}.okr b{font:700 16px/1.1 Oswald}
.dzk{background:linear-gradient(180deg,rgba(255,255,255,.25),transparent),url(gazeta.png),#ecd6a4}.klaw{background:linear-gradient(#3b3632,#1c1917);color:#f4efe2;border-radius:4px;font:700 17px/1 Oswald;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 0 #000,0 3px 4px rgba(0,0,0,.5)}
.kwit{background:url(papier.png),#eadfc6}.parag{background:linear-gradient(90deg,rgba(0,0,0,.1),transparent 12% 88%,rgba(0,0,0,.1)),url(gazeta.png),#f7f2e6}
.ema{overflow:hidden;box-shadow:inset 0 0 0 1.5px rgba(0,0,0,.3),inset 0 3px 5px rgba(255,255,255,.45),inset 0 -4px 7px rgba(0,0,0,.35)}.ema.kr{background:linear-gradient(160deg,#fbf6e9,#e9dfc8)}.ema.cz{background:linear-gradient(160deg,#37322f,#1a1715)}.ema.cw{background:linear-gradient(160deg,#a62826,#7c1717)}.blik{left:-20%;top:-60%;width:80%;height:130%;background:linear-gradient(100deg,transparent 40%,rgba(255,255,255,.28) 52%,rgba(255,255,255,.06) 60%,transparent 66%);transform:rotate(12deg)}
.okl{background:linear-gradient(90deg,rgba(0,0,0,.45),transparent 5%),url(juta.png),#7a2420}.ksi{background:repeating-linear-gradient(transparent 0 23.5px,rgba(110,90,60,.38) 23.5px 24.5px) 0 7px,linear-gradient(90deg,rgba(80,50,20,.35),transparent 9%),url(papier.png),#f4ead2;overflow:hidden}.k29{background:repeating-linear-gradient(transparent 0 28.4px,rgba(110,90,60,.38) 28.4px 29.4px) 0 5px,linear-gradient(90deg,rgba(80,50,20,.35),transparent 9%),url(papier.png),#f4ead2}.wst{background:linear-gradient(90deg,#6d1414,#a32020 50%,#701515);clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%)}.olow{font:700 34px/1 Caveat;color:#8c1c1c;display:flex;align-items:center;justify-content:center;border:1.8px solid #8c1c1c;border-radius:50% 46% 52% 48%}
.korek{background:radial-gradient(130% 100% at 50% 0,rgba(255,255,255,.1),rgba(0,0,0,.25)),url(korek.png),#c99a63;box-shadow:inset 0 0 0 5px #6b4a2c,inset 0 0 0 6px #3f2a18,inset 0 4px 12px 5px rgba(0,0,0,.35)}.krat{background:linear-gradient(rgba(90,70,50,.22) 1px,transparent 1px) 0 0/9px 9px,linear-gradient(90deg,rgba(90,70,50,.22) 1px,transparent 1px) 0 0/9px 9px,url(papier.png),#f7f1e2}.gaz{background:repeating-linear-gradient(transparent 0 4px,rgba(0,0,0,.05) 4px 5px),url(gazeta.png),#dcd2bb}.czw{background:url(papier.png),#a32220}
.pasek{top:92px;height:146px}.pasek b{left:0;right:0;top:5px;text-align:center;font:700 13px Oswald;color:#8c1c1c;position:absolute!important}.pasek span{position:absolute!important;writing-mode:vertical-rl;transform:rotate(180deg);left:14px;top:27px;height:110px;font:700 12.8px/1.5 Courier;color:#1c1917;text-align:right;white-space:nowrap}
.szu{background:linear-gradient(rgba(255,255,255,.18),transparent 20%,rgba(0,0,0,.18)),url(metal.png),#9a917f;box-shadow:inset 0 0 0 2px rgba(255,255,255,.18),inset 0 0 0 4px rgba(0,0,0,.22)}.szf{background:linear-gradient(rgba(255,255,255,.3),transparent 25%,rgba(0,0,0,.2)),url(metal.png),#a59c89;border-radius:2px;box-shadow:0 0 0 1px #3f3a33,inset 0 1px 0 rgba(255,255,255,.4)}.szf.ot{box-shadow:0 0 0 1px #2a2622,0 5px 7px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.55);background-color:#bdb39d;z-index:1}
.ramk{background:linear-gradient(135deg,#efe9dc,#8b857b 45%,#d6d0c5 60%,#6d6861);border-radius:2px;box-shadow:0 1px 2px rgba(0,0,0,.5);z-index:2}.etk{z-index:3;box-shadow:inset 1px 2px 3px rgba(0,0,0,.4)}.uchw{background:linear-gradient(#efe9dc,#a9a296 40%,#5b554d);border-radius:3px 3px 9px 9px;box-shadow:0 3px 4px rgba(0,0,0,.5),inset 0 -4px 5px rgba(0,0,0,.35);z-index:2}
.dymo{font-family:Oswald;font-weight:500;text-transform:uppercase;letter-spacing:2px;color:#f7f2e6;padding:1px 9px 2px;white-space:nowrap;border-radius:1px;text-shadow:0 0 2px rgba(255,255,255,.5),0 1px 0 rgba(255,255,255,.35);box-shadow:0 1px 3px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.28),inset 0 -1px 0 rgba(0,0,0,.4);background-image:linear-gradient(rgba(255,255,255,.14),transparent 45%)}
.przyc{border-radius:50%;background:radial-gradient(circle at 35% 28%,#d4504a,#8c1c1c 55%,#5a1010);color:#f7f2e6;font:700 22px/1 Oswald;display:flex;align-items:center;justify-content:center;padding-bottom:3px;box-shadow:0 0 0 3px #6d6861,0 3px 5px 2px rgba(0,0,0,.5)}
.bak{background:radial-gradient(120% 90% at 30% 0,#5b4636,#33261d 60%,#211812);box-shadow:inset 0 2px 3px rgba(255,220,180,.35),inset 0 -5px 8px rgba(0,0,0,.6)}.okno{background:#14110f;border-radius:6px;box-shadow:inset 0 3px 7px #000,0 1px 0 rgba(255,230,200,.25)}.duze{box-shadow:none;background:none;gap:3px}.duze i{font-size:26px!important}.galka{border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9dfc8,#a3967c 45%,#4e4536);box-shadow:0 3px 5px rgba(0,0,0,.7),inset 0 0 0 4px rgba(0,0,0,.18)}
.ap{left:276px;top:44px;width:72px;text-align:center}.ap img{position:static!important;width:62px;height:62px}.ap span{display:block;color:#f1ebdd;font:500 12px Oswald;letter-spacing:.4px;margin-top:3px}'''
def strona(z,od): return f'<!doctype html><meta charset=utf8><style>{CSS}</style><svg width=0 height=0 style="position:absolute"><defs><radialGradient id="sr" cx=".35" cy=".3"><stop offset="0" stop-color="#efe9dc"/><stop offset="1" stop-color="#6d6861"/></radialGradient></defs></svg><div class="arkusz">'+''.join(f'<div class="fon"><div class="nag"><i>{od+i}</i>{n}</div><div class="op">{o}</div><div class="w" style="height:{HM}px">{m}</div><div class="w" style="height:{HJ}px">{j}</div><div class="w" style="height:{HM}px">{d}<div class="ap"><img src="icon-512.png"><span>P.R.L.</span></div></div></div>' for i,(n,o,m,j,d) in enumerate(z))+'</div>'
open('a.html','w').write(strona(P[:5],1)); open('b.html','w').write(strona(P[5:],6))
