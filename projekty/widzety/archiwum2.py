# Notatnik archiwalny: cała droga w 5 pomysłach (wejście, kartoteka, pisanie, po zapisaniu, czytanie)
import archiwum as Aw
from archiwum import *
TY='Sernik babci Zosi'
TX=('1 kg twarogu, 6 jajek,','szklanka cukru, pół kostki masła,','skórka z jednej pomarańczy.','','Piec godzinę w 180 stopniach.','Nie otwierać piekarnika!','','Mama mówi, że najlepszy jest','na drugi dzień.')
PRZ=(('Sernik babci Zosi','31 XII','#ciasto','1 kg twarogu, 6 jajek, szklanka cukru'),('Ogórki małosolne','20 XII','#przetwory','koper, czosnek, łyżka soli na litr'),('Pierogi ruskie','14 XII','#obiad','ciasto z gorącą wodą, bez jajka'),('Żurek na zakwasie','8 XII','#zupa','zakwas stoi cztery dni'),('Kompot z suszu','2 XII','#święta','śliwki, gruszki, goździki'),('Placek drożdżowy','27 XI','#ciasto','rozczyn z 5 dag drożdży'))
def tek(x,y,lin,lh,wid,pis='M',fs=15,kol=CZ,hl=None,ile=None,kur=False):
    """tekst notatki; hl: numer wiersza zakreślonego; ile: tyle wierszy, kur: kursor na końcu ostatniego"""
    o=''; L_=lin[:ile] if ile else lin; sz=lambda s: len(s)*(fs*.601 if pis=='M' else fs*.372)
    for i,s in enumerate(L_):
        Y=y+i*lh
        if hl==i: o+=f'<path d="M{x-4} {Y-fs*.34}L{x+sz(s)+5} {Y-fs*.40}" stroke="#d9a63a" stroke-width="{fs*1.15}" opacity=".5" stroke-linecap="butt"/>'
        o+=M(x,Y,s,fs,kol,w=400) if pis=='M' else reczne(x,Y,s,fs,kol,gr=.4)
        if kur and i==len(L_)-1: o+=f'<rect x="{x+sz(s)+2}" y="{Y-fs*.85}" width="2" height="{fs*1.1}" fill="{KR}"/>'
    return o
def klaw(y=572): # klawiatura telefonu, uproszczona
    o=f'<rect y="{y}" width="393" height="{852-y}" fill="#23201d"/><path d="M0 {y}H393" stroke="#000" stroke-opacity=".5"/>'
    for r,(w,x0) in enumerate((('qwertyuiop',5),('asdfghjkl',24),('zxcvbnm',62))):
        for i,z in enumerate(w): X=x0+i*38.4; Y=y+14+r*52; o+=f'<rect x="{X}" y="{Y}" width="33.500" height="43" rx="5" fill="#4a453f"/><text class="os" x="{X+16.7}" y="{Y+28}" text-anchor="middle" style="font-size:18px;font-weight:500" fill="#efe6d4">{z}</text>'
    Y=y+14+3*52
    for X,w,t in ((5,52,'123'),(62,34,','),(101,192,'spacja'),(298,34,'.'),(337,52,'↵')): o+=f'<rect x="{X}" y="{Y}" width="{w}" height="43" rx="5" fill="{"#4a453f" if t=="spacja" else "#36322d"}"/><text class="os" x="{X+w/2}" y="{Y+27}" text-anchor="middle" style="font-size:14px;font-weight:500" fill="#d8cdb8">{t}</text>'
    for X in (5,337): o+=f'<rect x="{X}" y="{y+118}" width="52" height="43" rx="5" fill="#36322d"/>'
    return o+f'<path d="M24 {y+142}l7 -8l7 8h-4v7h-6v-7z" fill="#d8cdb8"/><path d="M352 {y+139.500}l7 -6.500h17v13h-17z" fill="none" stroke="#d8cdb8" stroke-width="1.500"/><path d="M363.500 {y+136}l6 7m0 -7l-6 7" stroke="#d8cdb8" stroke-width="1.500"/><rect x="130" y="842" width="133" height="4" rx="2" fill="#8d8375"/>'
def karteczka(x,y,w=214,ro=1.2,k='menu',tyt=TY,przyp='Przypnij do tablicy'): # wybór pod kropkami
    P=(przyp,'Edytuj','Przenieś do teczki','Zniszcz'); h=36+len(P)*39
    o=f'<g transform="rotate({ro} {x+w/2} {y+h/2})">'+ar(k,x,y,w,h,(246,238,218),401,'wn',st=.8)+O(x+16,y+23,tyt.upper(),11.5,BR,w=500,ls=.8)+L(x+12,y+32,x+w-12,y+32,CZ,1)
    for i,t in enumerate(P): Y=y+57+i*39; o+=M(x+16,Y,t,15,KR if i in (0,3) else CZ)+(L(x+12,Y+14,x+w-12,Y+14,BR,.6,'1 2') if i<3 else '')
    return o+'</g>'
def rzad(y,prz,f): # przyciski w jednym rzędzie, równe odstępy
    W_=[f(0,0,t,1) for t in prz]; od=(369-sum(W_))/(len(prz)-1) if len(prz)>1 else 0; x=12; o=''
    for t,w in zip(prz,W_): o+=f(x,y,t,0); x+=w+od
    return o
def bd(x,y,t,mi,h=30,fs=12.5): # wytłaczana taśma
    c='#7c1b15' if t in ('ZAPISZ','WŁÓŻ DO TECZKI','+ NOWE AKTA') else '#2f2823'; w=len(t)*(fs*.47+1.2)+16; return w if mi else dymo(x,y,t,fs,c,ls=1.2,h=h)
def bp(x,y,t,mi,h=30): # papierowa naklejka
    w=len(t)*8+20; z=t.startswith('ZAPI') or t[0]=='+'
    return w if mi else f'<g filter="url(#pc)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{"#7c1b15" if z else "#efe5ca"}"/></g><rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="none" stroke="{"#f3e4c2" if z else CZ}" stroke-width=".8"/>'+O(x+w/2,y+h/2+4.5,t,12.5,'#f3e4c2' if z else CZ,'middle',700,.8)
def bm(x,y,t,mi,h=30): # mosiężna tabliczka
    w=len(t)*8+24; z=t.startswith('ZAPI')
    return w if mi else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#zlt)" stroke="#2a1a0c" stroke-width=".7" filter="url(#pc)"/><rect x="{x+3.500}" y="{y+3.500}" width="{w-7}" height="{h-7}" rx="1.500" fill="{"#7c1b15" if z else "#efe3c2"}" stroke="#2a1a0c" stroke-width=".5"/>'+O(x+w/2,y+h/2+4.5,t,12.5,'#f3e4c2' if z else '#2b1c0c','middle',700,.8)
def pole(x,y,w,et,wart,kol=CZ,fs=14,r=False): return O(x,y,et,9,BR,w=500,ls=.8)+(reczne(x,y+18,wart,20,kol,gr=.5) if r else M(x,y+17,wart,fs,kol))+L(x,y+23,x+w,y+23,BR,.7,'1 2')
strz=lambda x,y,k=BR: f'<path d="M{x} {y}l4.500 5l4.500 -5" fill="none" stroke="{k}" stroke-width="1.800"/>'
def lista(x0,x1,y,N_,dy,sz=30,opis=True,lin=True):
    o=''
    for i,n in enumerate(N_): Y=y+i*dy; o+=M(x0,Y,n[0],15.5)+(M(x0,Y+17,n[3][:sz]+('…' if len(n[3])>sz else ''),12,'#4a3c2c',w=400) if opis else '')+M(x0,Y+(34 if opis else 16),n[1]+('  '+n[2] if n[2] else ''),11,BR,w=400)+kropki(x1-7,Y+10)+(L(x0,Y+dy-20,x1,Y+dy-20,'#9a8a72',.7) if lin else '')
    return o
def cien(a=.45): return f'<rect width="393" height="852" fill="#0d0704" opacity="{a}"/>'
def stopka(x,y,k=CZ): return O(x,y,'ZARCHIWIZOWANO',10,k,'end',700,1)+O(x,y+13,'PRZEZ: OBYWATELKĘ',10,k,'end',500,.8)
def pieczatka(x,y,s='ARCHIWUM',ro=-8,w=104): return f'<g filter="url(#ste)" opacity=".85"><g transform="translate({x} {y}) rotate({ro})"><rect x="{-w/2}" y="-15" width="{w}" height="28" fill="none" stroke="{CZ}" stroke-width="2.200"/><rect x="{-w/2+3.5}" y="-11.500" width="{w-7}" height="21" fill="none" stroke="{CZ}" stroke-width=".7"/>{O(0,5.5,s,16,CZ,"middle",700,1.5)}</g></g>'
# ============ 1 SZUFLADA
def tlo1(): return IM(img('bl',lambda: blacha(393,852,c=(44,42,39))),0,0,393,852)+'<rect width="393" height="852" fill="url(#gl)"/>'+stan()
def teczka1(y,nazwa='PRZEPISY',k='t1',c=(196,172,122)): return ar(k,6,y,381,852-y+6,c,411,'wn',lambda d,s: d.polygon([(a*s,b*s) for a,b in ((0,28),(18,28),(28,0),(168,0),(178,28),(381,28),(381,(858-y)*s),(0,(858-y)*s))],fill=255),st=.9)+ar(k+'l',40,y+5,128,20,CREM,412,'ws')+M(104,y+19.5,nazwa,14,CZ,'middle')
def k1():
    o=tlo1()
    for i,(x,n_,c) in enumerate(((232,'URZĘDY',(168,142,96)),(120,'DOM',(150,118,76)))): o+=ar(f'k1t{i}',10,56+i*22,373,400,c,420+i,'wn',lambda d,s,x=x: d.polygon([(a*s,b*s) for a,b in ((0,26),(x-8,26),(x+2,0),(x+108,0),(x+118,26),(373,26),(373,400),(0,400))],fill=255))+ar(f'k1l{i}',x+22,61+i*22,86,18,CREM,424+i,'ws')+M(x+65,74.5+i*22,n_,12.5,CZ,'middle')
    o+=teczka1(104)+O(330,124,'6 akt',12.5,'#3a2a18','end',500,.6)+kropki(366,119,'#3a2a18')
    o+=ar('k1p',20,146,353,626,CREM,431,'wn',zg=(('y',300,.5),))+lupa(40,172)+M(56,178,'szukaj w teczce',13.5,BR,w=400)+L(34,190,359,190,CZ,1.2)+lista(36,358,218,PRZ,76,33)
    return o+rzad(796,('◀ SZUFLADA','+ NOWE AKTA'),lambda *a: bd(*a,h=34,fs=13.5))
def p1():
    o=tlo1()+teczka1(50)+ar('p1p',16,90,361,440,(243,235,214),441,'wn',zg=(('y',210,.4),))
    o+=O(32,113,'TYTUŁ',9,BR,w=500,ls=.8)+M(32,137,TY,20,KR)+L(32,146,361,146,CZ,1.2)+pole(32,164,150,'TAGI','#ciasto')+pole(202,164,159,'TECZKA','PRZEPISY')+strz(346,176)
    return o+tek(32,218,TX[:5]+('Nie otwierać pie',),25,300,ile=6,kur=True,hl=4)+rzad(537,('ZAZNACZ','ODZNACZ','FOTO','ZAPISZ'),bd)+klaw()
def z1():
    def wt(y): return f'<g transform="rotate(-2 180 {y})">'+ar('z1k',56,y-60,262,200,(246,238,218),451,'wn')+M(72,y-34,TY,16,KR)+M(72,y-15,'1 kg twarogu, 6 jajek,',12.5,'#4a3c2c',w=400)+'</g>'
    s=Aw.N; Aw.N=(PRZ[0],)+s[:6]; Aw.PIN=2; o=e1((3,wt)); Aw.N=s; Aw.PIN=1
    return o+cien(.38).replace('height="852"','height="620" y="232"',1)+karteczka(92,262)
def c1(): 
    return tlo1()+teczka1(50)+ar('c1p',14,92,365,690,(243,235,214),461,'wn',zg=(('y',345,.7),('x',182,.5)),plamy=((300,590,26),),st=1.1)+M(32,122,'31 XII 2026',12.5,BR,w=400)+M(361,122,'#ciasto',12.5,BR,'end',400)+M(32,153,TY,23,KR)+L(32,164,361,164,CZ,1.6)+L(32,167,361,167,CZ,.5)+tek(32,200,TX,27,300,fs=16,hl=4)+pieczatka(110,700)+stopka(361,736)+spinacz(222,100,4,1.2)+rzad(800,('◀ WRÓĆ','ODEPNIJ','EDYTUJ'),lambda *a: bd(*a,h=34,fs=13.5))
# ============ 2 SEGREGATOR
def tlo2(): return IM(img('marm',lambda: marmur(393,852)),0,0,393,852)+'<rect width="393" height="852" fill="#1a1613" opacity=".35"/>'+stan()
def ring(ys): return ''.join(f'<g filter="url(#wn)"><path d="M-6 {y+3}C4 {y-24} 30 {y-22} 29 {y+2}" stroke="#2a241c" stroke-width="8" fill="none"/><path d="M-6 {y+3}C4 {y-24} 30 {y-22} 29 {y+2}" stroke="url(#stl)" stroke-width="6.500" fill="none"/><path d="M-5 {y}C6 {y-24} 28 {y-22} 27.500 {y-2}" stroke="#fff" stroke-width="1.300" opacity=".55" fill="none"/></g>' for y in ys)
def kart2(k,y,h,dz,w=373,x=10): # kartka w linie z dziurkami
    def f():
        zeszyt.Q=4; i=papier(w,h,dict(L='tnij',G='tnij',P='tnij',D='tnij'),('l',26,92,46),471,((('y',h*.5,.6),)),None,.45)[0]; zeszyt.Q=8; a=np.asarray(i).copy(); y_,x_=np.mgrid[0:a.shape[0],0:a.shape[1]]
        for d in dz: a[...,3][np.hypot(x_/4-3-20,y_/4-3-d)<6]=0
        return Image.fromarray(a)
    return f'<g filter="url(#wn)">{IM(img(k,f),x-3,y-3,w+6,h+6)}</g>'
ZA2=((124,30,23),(196,160,92),(150,116,72),(112,100,84),(176,148,108))
def k2():
    o=tlo2()+ar('k2p',10,50,366,780,(238,228,204),481,'wn',lambda d,s: (d.rounded_rectangle((0,0,366*s,780*s),4*s,fill=255),[d.ellipse((13*s,(y-6)*s,25*s,(y+6)*s),fill=0) for y in (150,600)]))+ring((200,650))
    o+=DR(O(48,84,'KARTOTEKA',22,CZ,ls=1)+O(48,99,'PRZEKŁADKI W SEGREGATORZE',9.5,BR,w=500,ls=1)+L(48,108,360,108,s=1.6)+L(48,111,360,111,s=.5))
    for i,((n_,ile),c) in enumerate(zip(FO,ZA2)):
        y=130+i*92; j=i in (0,3); o+=ar(f'k2z{i}',48,y,340,76,c,485+i,'wn',lambda d,s: d.rounded_rectangle((0,0,360*s,76*s),9*s,fill=255),st=.8)+ar(f'k2l{i}',62,y+17,210,42,CREM,491+i,'ws')+M(74,y+36,n_,15.5)+M(74,y+52,f'{ile} akt',12,BR,w=400)+(kropki(364,y+38,'#f4ead4' if j else '#241a10') if i else '')
    return o+ar('k2n',48,596,340,64,CREM,499,'wn',lambda d,s: d.rounded_rectangle((0,0,360*s,64*s),9*s,fill=255))+ol(plo(78,628,.66)+reczne(106,635,'nowa przekładka',24))+rzad(782,('◀ SPIS TREŚCI','WYJŚCIE'),lambda x,y,t,mi: bp(x+36 if x<20 and not mi else x-24 if not mi else x,y,t,mi,32))
def p2():
    o=tlo2()+kart2('p2p',50,478,(90,400))+ring((140,450))+reczne(64,88,TY,29,KR,gr=.7)+O(64,111,'TAGI',9,BR,w=500,ls=.8)+reczne(92,112,'#ciasto',19,CZ,gr=.4)+O(196,111,'DZIAŁ',9,BR,w=500,ls=.8)+reczne(228,112,'przepisy',19,CZ,gr=.4)+strz(296,103)
    return o+tek(64,163,TX[:5]+('Nie otwierać pie',),26,300,'R',21.5,ile=6,kur=True,hl=4)+rzad(534,('ZAZNACZ','ODZNACZ','FOTO','ZAPISZ'),bp)+klaw()
def z2():
    s=Aw.N; Aw.N=(PRZ[0],)+s[:6]; Aw.PIN=2; o=e2(); Aw.N=s; Aw.PIN=1; return o+cien(.32)+f'<g transform="rotate(-.6 190 190)">'+ar('z2k',40,154,296,62,(246,238,218),501,'wn')+M(50,178,TY,15.5)+M(50,194,'1 kg twarogu, 6 jajek, szklan…',12,'#4a3c2c',w=400)+M(50,209,'31 XII  #ciasto',11,BR,w=400)+'</g>'+karteczka(106,228,ro=-1)
def c2_(): return tlo2()+kart2('c2p',50,720,(150,560))+ring((200,610))+reczne(64,92,TY,31,KR,gr=.75)+reczne(64,114,'31 XII 2026',17,BR,gr=.3)+reczne(360,114,'#ciasto',17,BR,'end',gr=.3)+tek(64,163,TX,26,300,'R',22.5,hl=4)+pieczatka(118,690)+stopka(364,738)+spinacz(336,60,4,1.2)+rzad(790,('◀ WRÓĆ','ODEPNIJ','EDYTUJ'),lambda x,y,t,mi: bp(x,y,t,mi,34))
# ============ 3 KATALOG
def tlo3(): return IM(img('des',lambda: deski(393,852,(98,60,34),5,4)),0,0,393,852)+stan()
def k3(): # szafka z szufladkami
    o=tlo3()+okucie(86,56,221,30,'k3t')+M(196.5,76,'KARTOTEKA',17,CZ,'middle')
    for i in range(8):
        x,y=16+(i%2)*184,106+(i//2)*158; o+=f'<rect x="{x}" y="{y}" width="177" height="148" rx="3" fill="#120904"/>'+f'<g filter="url(#wn)">{IM(img(f"szu{i}",lambda i=i: deski(171,142,(122,76,42),60+i,1)),x+3,y+3,171,142)}</g>'+f'<rect x="{x+9}" y="{y+9}" width="159" height="130" fill="none" stroke="#1d0f06" stroke-opacity=".55" stroke-width="1.500"/><rect x="{x+10.500}" y="{y+10.500}" width="159" height="130" fill="none" stroke="#e0b070" stroke-opacity=".18"/>'
        n_=(FO[i][0].replace(' AKTA','').replace('DOM I OGRÓD','DOM, OGRÓD'),f'{FO[i][1]} kart') if i<5 else (('','') if i>5 else ('nowa','')) 
        if i<=5: o+=okucie(x+27,y+30,123,38,f'k3e{i}')
        if i<5: o+=M(x+88.5,y+46,n_[0],14,KR if i==0 else CZ,'middle')+M(x+88.5,y+61,n_[1],11.5,BR,'middle',400)+(kropki(x+160,y+22,'#e6cfa0') if i else '')
        elif i==5: o+=ol(plo(x+52,y+49,.46)+reczne(x+70,y+55,'nowa',22))
        o+=f'<g transform="translate({x+88.5} {y+104})" filter="url(#wn)"><path d="M-24 -7H24V-2C24 14 -24 14 -24 -2Z" fill="url(#zlt)" stroke="#2a1a0c" stroke-width=".7"/><path d="M-18 -1C-16 9 16 9 18 -1Z" fill="#3a2610" opacity=".45"/></g>'
    return o+rzad(762,('WYJŚCIE','SZUKAJ'),lambda x,y,t,mi: bm(x,y,t,mi,36))
def karta3(k,x,y,w,h,ln): return ar(k,x,y,w,h,(242,233,210),511,'wn',lambda d,s: (d.rounded_rectangle((0,0,w*s,h*s),4*s,fill=255),d.ellipse(((w/2-8)*s,(h-24)*s,(w/2+8)*s,(h-8)*s),fill=0)) if ln else d.rounded_rectangle((0,0,w*s,h*s),4*s,fill=255),st=.9)
def p3():
    o=tlo3()+karta3('p3p',12,50,369,476,0)+L(12,96,381,96,KR,1.1)+L(62,50,62,526,KR,1.1)+''.join(L(12,152+i*26,381,152+i*26,'#a89a80',.6) for i in range(14))
    o+=reczne(37,82,'31',24,CZ,'middle',-3,.4)+M(37,112,'XII',12.5,BR,'middle',400)+M(74,83,TY,19,KR)+O(74,111,'TAGI',9,BR,w=500,ls=.8)+M(74,128,'#ciasto',14)+O(214,111,'SZUFLADKA',9,BR,w=500,ls=.8)+M(214,128,'PRZEPISY',14)+strz(296,119)
    return o+tek(74,172,tuple(s for s in ('1 kg twarogu, 6 jajek,','szklanka cukru, pół kostki','masła, skórka z pomarańczy.','','Piec godzinę w 180 stopniach.','Nie otwierać pie')),26,300,ile=6,kur=True,hl=4,fs=15.5)+rzad(534,('ZAZNACZ','ODZNACZ','FOTO','ZAPISZ'),bm)+klaw()
def z3():
    s=Aw.N; Aw.N=(PRZ[0],)+s[:6]; Aw.PIN=2; o=e3(); Aw.N=s; Aw.PIN=1; return o+cien(.32)+f'<g transform="rotate(-1.200 196 190)">'+karta3('z3k',22,132,349,96,0)+L(22,164,371,164,KR,1)+L(74,136,74,226,KR,1)+M(84,156,TY,16)+M(84,181,'1 kg twarogu, 6 jajek, szklan…',12,'#4a3c2c',w=400)+M(84,199,'#ciasto',11.5,BR,w=400)+reczne(48,157,'31',23,CZ,'middle',-3,.4)+M(48,181,'XII',12,BR,'middle',400)+kropki(358,151)+'</g>'+karteczka(92,250)
def c3():
    o=tlo3()+karta3('c3p',10,50,373,720,1)+L(10,104,383,104,KR,1.3)+L(64,50,64,770,KR,1.3)+''.join(L(10,156+i*27,383,156+i*27,'#a89a80',.6) for i in range(20))+reczne(37,86,'31',27,CZ,'middle',-3,.45)+M(37,122,'XII',13,BR,'middle',400)+M(37,139,'2026',11.5,BR,'middle',400)+M(76,86,TY,22,KR)+M(76,128,'#ciasto',13.5,BR,w=400)+M(372,128,'PRZEPISY',13.5,BR,'end',400)
    return o+tek(76,178,('1 kg twarogu, 6 jajek,','szklanka cukru, pół kostki','masła, skórka z pomarańczy.','','Piec godzinę w 180 stopniach.','Nie otwierać piekarnika!','','Mama mówi, że najlepszy jest','na drugi dzień.'),27,300,fs=16,hl=4)+f'<path d="M338 42H360V92L349 82L338 92Z" fill="{KR}" filter="url(#ws)"/>'+pieczatka(140,690)+stopka(370,724)+rzad(792,('◀ WRÓĆ','ODEPNIJ','EDYTUJ'),lambda x,y,t,mi: bm(x,y,t,mi,36))
# ============ 4 TECZKA I MASZYNA
def tlo4(): return IM(img('bl4',lambda: blacha(393,852,9,(58,50,42))),0,0,393,852)+stan()
def k4_(): # półka z teczkami wiązanymi
    o=IM(img('des4',lambda: deski(393,852,(70,46,30),9,1)),0,0,393,852)+stan()+DR(O(196.5,74,'KARTOTEKA',24,'#f0e2c0','middle',700,2))
    for i,((n_,ile),c) in enumerate(zip(FO,((178,150,108),(196,170,124),(164,134,92),(204,184,140),(172,146,100)))):
        y=98+i*112; o+=ar(f'k4g{i}',14+(i%2)*6,y+8,360,88,(236,227,204),521+i,'ws',st=.6)+ar(f'k4t{i}',12+(i%2)*4,y,364,92,c,531+i,'wn',st=1.2,zg=(('y',12,.8),))
        o+=f'<g filter="url(#ws)"><path d="M10 {y+50}C80 {y+46} 140 {y+53} 380 {y+48}" stroke="#8f7a54" stroke-width="9" fill="none"/><path d="M10 {y+50}C80 {y+46} 140 {y+53} 380 {y+48}" stroke="#d2bf96" stroke-width="7.500" fill="none"/></g>'
        k_=f'<path d="M322 {y+49}C300 {y+28} 292 {y+40} 322 {y+49}C346 {y+26} 356 {y+42} 322 {y+49}C314 {y+62} 308 {y+70} 304 {y+78}M322 {y+49}C332 {y+62} 338 {y+68} 344 {y+76}"'; o+=f'<g filter="url(#ws)">{k_} stroke="#8f7a54" stroke-width="7" fill="none"/>{k_} stroke="#dccaa2" stroke-width="5.500" fill="none"/><circle cx="322" cy="{y+49}" r="4.500" fill="#cdb988" stroke="#8f7a54"/></g>'
        o+=ar(f'k4l{i}',34,y+22,196,50,CREM,541+i,'ws')+f'<rect x="38" y="{y+26}" width="188" height="42" fill="none" stroke="{KR if i==0 else CZ}" stroke-width="1"/>'+M(132,y+45,n_,16,KR if i==0 else CZ,'middle')+M(132,y+61,f'{ile} akt',12,BR,'middle',400)+(kropki(364,y+18,'#3a2a18') if i else '')
    return o+ar('k4n',24,672,345,60,CREM,549,'wn',ex='transform="rotate(-.7 196 702)"')+ol(plo(60,702,.66)+reczne(90,710,'nowa teczka',26))+rzad(774,('◀ WYKAZ','WYJŚCIE'),lambda x,y,t,mi: bp(x,y,t,mi,36))
def p4(): # kartka wkręcona w maszynę
    o=tlo4()+ar('p4p',26,50,341,500,(243,235,214),551,'wn',st=.8)
    o+=O(44,74,'TYTUŁ AKT',9,BR,w=500,ls=.8)+M(44,98,TY,19,KR)+L(44,107,349,107,CZ,1.2)+pole(44,124,140,'TAGI','#ciasto')+pole(204,124,145,'TECZKA','PRZEPISY')+strz(334,136)
    o+=tek(44,184,('1 kg twarogu, 6 jajek,','szklanka cukru, pół kostki','masła, skórka z pomarańczy.','','Piec godzinę w 180 stopniach.','Nie otwierać pie'),26,300,fs=16,ile=6,kur=True,hl=4)
    o+='<g filter="url(#wn)"><path d="M0 398H393V462H0Z" fill="url(#wal)"/></g>'+''.join(f'<rect x="{x}" y="386" width="30" height="16" rx="7" fill="url(#stl)" stroke="#1d1814" stroke-width=".6" filter="url(#pc)"/>' for x in (66,297))+f'<path d="M30 394H363" stroke="#1d1814" stroke-width="5"/><path d="M30 393H363" stroke="url(#stl)" stroke-width="3.200"/>'+'<rect x="0" y="440" width="393" height="52" fill="url(#mas)"/><path d="M0 440H393" stroke="#000" stroke-width="1.500" opacity=".7"/><path d="M0 442.500H393" stroke="#fff" opacity=".14"/>'+''.join(f'<path d="M{46+i*7.6} 452V{462 if i%5 else 467}" stroke="#d8cdb8" stroke-width="1" opacity=".75"/>' for i in range(41))+f'<path d="M191 432l5.500 14l5.500 -14z" fill="{KR}" filter="url(#ws)"/>'+O(196.5,484,'P.R.L.',12,'#d9b765','middle',700,3)
    o+='<rect x="0" y="492" width="393" height="84" fill="#26211d"/>'
    for i,t in enumerate(('ZAZNACZ','ODZNACZ','FOTO','ZAPISZ')): X=50+i*97.6; z=i==3; o+=f'<ellipse cx="{X}" cy="536" rx="38" ry="25" fill="#0b0806" opacity=".6"/><ellipse cx="{X}" cy="532" rx="38" ry="24" fill="url(#stl)" stroke="#120d09" stroke-width=".7"/><ellipse cx="{X}" cy="532" rx="34" ry="20.500" fill="{"#7c1b15" if z else "url(#cel)"}" stroke="#120d09" stroke-width=".8"/>'+O(X,537,t,12,'#f3e4c2' if z else '#241a10','middle',700,.5)+f'<path d="M{X-24} 522A30 17 0 0 1 {X+8} 515" stroke="#fff" stroke-width="1.800" opacity=".45" fill="none" stroke-linecap="round"/>'
    return o+klaw(576)
def z4():
    s=Aw.N; Aw.N=(PRZ[0],)+s[:6]; Aw.PIN=2; o=e4(); Aw.N=s; Aw.PIN=1
    return o+cien(.32)+f'<rect x="34" y="224" width="325" height="57.700" fill="#f3ead2"/><rect x="34" y="224" width="325" height="57.700" fill="none" stroke="{CZ}" stroke-width="1.300"/>'+M(49,250,'1.',13.5,a='middle',w=400)+M(72,246,TY,14.8)+M(72,261,'1 kg twarogu, 6 jajek, szklan…',11.3,'#4a3c2c',w=400)+M(72,274,'#ciasto',10.5,BR,w=400)+M(329,246,'31',16,a='middle')+M(329,259,'XII',11,BR,'middle',400)+f'<g transform="translate(329 270) rotate(90)">{kropki(0,0)}</g>'+karteczka(110,300)
def c4(): return tlo4()+ar('e4o',4,56,385,788,(178,150,108),310,'wn',st=1.2,zg=(('x',14,.7),))+ar('c4p',18,70,357,704,(243,235,214),561,'wn',zg=(('y',235,.8),('y',470,.8)),plamy=((290,610,28),),st=1.1)+DR(f'<rect x="32" y="84" width="329" height="44" fill="none" stroke="{CZ}" stroke-width="1.200"/>'+L(150,84,150,128,s=.7)+L(262,84,262,128,s=.7)+O(40,97,'DATA',8.5,BR,w=500,ls=.8)+O(158,97,'TECZKA',8.5,BR,w=500,ls=.8)+O(270,97,'TAGI',8.5,BR,w=500,ls=.8))+M(40,117,'31 XII 2026',14)+M(158,117,'PRZEPISY',14)+M(270,117,'#ciasto',14)+M(196.5,166,TY.upper(),20,CZ,'middle')+ol('<path d="M92 174C150 171.500 240 173 302 171" stroke="#a3231b" stroke-width="2.200" fill="none" stroke-linecap="round"/>')+tek(38,208,TX,27,300,fs=16,hl=4)+pieczatka(102,690)+stopka(356,722)+rzad(796,('◀ WRÓĆ','ODEPNIJ','EDYTUJ'),lambda x,y,t,mi: bp(x,y,t,mi,34))
# ============ 5 BIURKO
def tlo5(): return IM(img('biu',lambda: deski(393,852,(104,66,38),12,5)),0,0,393,852)+stan()
def krat5(k,x,y,w,h,d='rwij',ro=0):
    def f(): zeszyt.Q=4; i=papier(w,h,dict(L='rwij' if d=='rwij' else 'tnij',G='tnij',P='tnij',D=d),'krata',571+int(h),(('y',h*.5,1),('x',w*.5,.7)),None,.8)[0]; zeszyt.Q=8; return i
    return f'<g filter="url(#wn)">{IM(img(k,f),x-3,y-3,w+6,h+6)}</g>'
def dlug(x,y,ro,s=1): return f'<g transform="translate({x} {y}) rotate({ro}) scale({s})" filter="url(#wn)"><path d="M0 0L9 -2.600V2.600Z" fill="url(#stl)"/><path d="M9 -3L24 -5V5L9 3Z" fill="#1d1815"/><rect x="24" y="-5" width="96" height="10" fill="url(#bak2)"/><rect x="120" y="-5.500" width="5" height="11" fill="url(#zlt)"/><path d="M125 -5H176Q181 0 176 5H125Z" fill="url(#oc)"/><path d="M128 -6.500H168" stroke="url(#stl)" stroke-width="2.600" stroke-linecap="round"/><path d="M28 -2.400H172" stroke="#fff" stroke-width="1.200" opacity=".28"/></g>'
def k5(): # koperty na biurku
    o=tlo5()+dymo(196.5,56,'KARTOTEKA',16,a='middle')
    for i,(n_,ile) in enumerate(FO):
        x,y=14+(i%2)*188,112+(i//2)*196; ro=(-1.4,1.1,.8,-1.2,1.3)[i]; o+=f'<g transform="rotate({ro} {x+88} {y+80})">'+ar(f'k5p{i}',x+12,y-12,150,60,(240,232,210),581+i,'ws')+ar(f'k5k{i}',x,y+6,177,150,((206,174,122),(190,158,108),(214,190,146),(198,166,114),(178,150,108))[i],586+i,'wn',st=1.1)+f'<path d="M{x+1} {y+7}L{x+88} {y+66}L{x+176} {y+7}" fill="none" stroke="#5e3f1c" stroke-opacity=".55" stroke-width="1.300"/><path d="M{x+1} {y+8.500}L{x+88} {y+67.500}L{x+176} {y+8.500}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1"/>'
        o+=ar(f'k5l{i}',x+16,y+78,145,52,CREM,592+i,'ws')+reczne(x+88,y+101,n_.replace(' AKTA','').lower().capitalize() if i!=2 else 'Dom i ogród',23,KR if i==0 else CZ,'middle',gr=.5)+M(x+88,y+121,f'{ile} notatek' if ile>4 else f'{ile} notatki',12,BR,'middle',400)+(kropki(x+165,y+140,'#3a2a18') if i else '')+'</g>'
    o+=ar('k5n',202,512,177,140,(242,234,212),599,'wn',ex='transform="rotate(-1.200 290 580)"')+ol(plo(290,560,.95)+reczne(290,622,'nowa koperta',22,a='middle',ro=-2))
    return o+rzad(782,('◀ BIURKO','WYJŚCIE'),lambda *a: bd(*a,h=36,fs=14))
def p5():
    o=tlo5()+krat5('p5p',12,48,369,482,'tnij')+reczne(34,90,TY,31,KR,gr=.75)+reczne(34,117,'#ciasto',19,CZ,gr=.4)+O(196,115,'KOPERTA',9,BR,w=500,ls=.8)+reczne(240,117,'przepisy',19,CZ,gr=.4)+strz(306,107)+L(34,126,360,126,BR,.8,'1 2')
    return o+tek(34,160,TX[:5]+('Nie otwierać pie',),30.4,300,'R',23,ile=6,kur=True,hl=4)+dlug(176,303,28,1.05)+rzad(537,('ZAZNACZ','ODZNACZ','FOTO','ZAPISZ'),bd)+klaw()
def z5():
    s=Aw.N; Aw.N=(PRZ[0],)+s[:6]; Aw.PIN=2; o=e5(); Aw.N=s; Aw.PIN=1
    return o+cien(.36)+f'<g transform="rotate(-1.600 101 235) translate(0 0)">'+krat5('z5k',10,158,186,156,'rwij')+reczne(26,194,'Sernik babci',23,KR,gr=.6)+reczne(26,216,'Zosi',23,KR,gr=.6)+reczne(26,240,'1 kg twarogu, 6 jajek,',17,CZ,gr=.35)+reczne(26,259,'szklanka cukru',17,CZ,gr=.35)+O(26,298,'31 XII',12,BR,w=500,ls=.5)+kropki(182,292)+'</g>'+karteczka(156,292,ro=1.6)
def c5(): return tlo5()+krat5('c5p',12,52,369,712,'rwij')+f'<g filter="url(#wn)"><circle cx="196" cy="62" r="9" fill="url(#emC)"/><circle cx="193.500" cy="59" r="2.700" fill="#fff" opacity=".5"/></g>'+reczne(34,112,TY,34,KR,gr=.8)+reczne(34,138,'31 XII 2026',18,BR,gr=.35)+reczne(358,138,'#ciasto',18,BR,'end',gr=.35)+tek(34,182,TX,30.4,300,'R',24,hl=4)+pieczatka(104,672)+stopka(358,706)+dlug(196,560,-14,1.0)+rzad(792,('◀ WRÓĆ','ODEPNIJ','EDYTUJ'),lambda *a: bd(*a,h=36,fs=14))
Aw.DA+='''<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="wal" x2="0" y2="1"><stop offset="0" stop-color="#0f0d0c"/><stop offset=".3" stop-color="#4c4640"/><stop offset=".5" stop-color="#2a2623"/><stop offset="1" stop-color="#0b0908"/></linearGradient><linearGradient id="mas" x2="0" y2="1"><stop offset="0" stop-color="#4a443d"/><stop offset=".25" stop-color="#342f2a"/><stop offset="1" stop-color="#1d1916"/></linearGradient><linearGradient id="bak2" x2="0" y2="1"><stop offset="0" stop-color="#6a5f56"/><stop offset=".35" stop-color="#2e2723"/><stop offset="1" stop-color="#0e0b09"/></linearGradient></defs></svg>'''
KR5=('Wejście','Kartoteka','Pisanie notatki','Po zapisaniu: przypinanie','Czytanie')
POM=(('1 Szuflada',(e1,k1,p1,z1,c1)),('2 Segregator',(e2,k2,p2,z2,c2_)),('3 Katalog z kartami',(e3,k3,p3,z3,c3)),('4 Teczka i maszyna',(e4,k4_,p4,z4,c4)),('5 Kartki na biurku',(e5,k5,p5,z5,c5)))
if __name__=='__main__':
    import sys
    for n in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,6)):
        t,f=POM[n-1]; pl_=f'/home/claude/Notatnik {t}.png'; Aw.zdj5(pl_,[((f'{t}: ' if a==0 else '')+(k.lower() if a==0 else 'Otwarta teczka' if a==1 and n==1 else k),g) for a,(k,g) in enumerate(zip(KR5,f))],5); i=Image.open(pl_).convert('RGB'); i.resize((i.width*6//10,i.height*6//10),Image.LANCZOS).save(f'/tmp/nt{n}.png'); print(n,i.size)
