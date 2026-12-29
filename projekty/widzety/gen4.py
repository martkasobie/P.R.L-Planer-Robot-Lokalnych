g3=open("gen3.py").read(); exec(g3[:g3.rindex("def strona(")])
AR={}
DEF='<svg width=0 height=0 style="position:absolute"><defs><radialGradient id="sr" cx=".35" cy=".3"><stop offset="0" stop-color="#efe9dc"/><stop offset="1" stop-color="#6d6861"/></radialGradient><linearGradient id="st" x2="0" y2="1"><stop offset="0" stop-color="#f7f3ea"/><stop offset=".35" stop-color="#b9b2a6"/><stop offset=".6" stop-color="#6d6861"/><stop offset="1" stop-color="#a39c90"/></linearGradient><linearGradient id="sx"><stop offset="0" stop-color="#8b857b"/><stop offset=".3" stop-color="#f4f0e6"/><stop offset=".55" stop-color="#aaa397"/><stop offset="1" stop-color="#5f5a53"/></linearGradient><radialGradient id="mr" cx=".35" cy=".28"><stop offset="0" stop-color="#fff2cb"/><stop offset=".45" stop-color="#cba04c"/><stop offset="1" stop-color="#67480f"/></radialGradient><linearGradient id="ms" x2="0" y2="1"><stop offset="0" stop-color="#fff0c0"/><stop offset=".4" stop-color="#cda24e"/><stop offset="1" stop-color="#74531a"/></linearGradient><radialGradient id="po" cx=".36" cy=".28"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#f3ecdc"/><stop offset="1" stop-color="#a89c84"/></radialGradient></defs></svg>'
def sv(cx,cy,w,h,tr): return f'<svg style="left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;filter:drop-shadow(0 2.5px 2px rgba(0,0,0,.6))" viewBox="{-w/2} {-h/2} {w} {h}">{tr}</svg>'
def rp(typ,cx,cy,szer):
    """klamki; środek i szerokość do dyspozycji"""
    if typ=='u': return el(cx-szer/2,cy-7,szer,14,'uchw')
    if typ=='K1': return sv(cx,cy,30,30,'<circle r="12.2" fill="#4a453f"/><circle r="11.6" fill="url(#st)"/><circle r="9.6" fill="#57524c"/><circle r="9" fill="url(#sr)"/><circle r="6.2" fill="none" stroke="rgba(60,55,48,.55)" stroke-width=".8"/><circle r="3.4" fill="none" stroke="rgba(60,55,48,.5)" stroke-width=".8"/>')
    if typ=='K2': a=szer/2-6; return sv(cx,cy,szer+4,24,f'<circle cx="{-a}" r="6.4" fill="url(#sr)" stroke="#4a453f" stroke-width=".7"/><circle cx="{a}" r="6.4" fill="url(#sr)" stroke="#4a453f" stroke-width=".7"/><rect x="{-a-2.5}" y="-3.4" width="{2*a+5}" height="6.8" rx="3.4" fill="url(#st)" stroke="#3f3a34" stroke-width=".6"/><path d="M{-a} -1.6H{a}" stroke="#fff" stroke-width="1.1" opacity=".8"/>')
    if typ=='K3': return sv(cx,cy,40,26,'<rect x="-17" y="-10" width="34" height="20" rx="3" fill="url(#st)" stroke="#3f3a34" stroke-width=".7"/><circle cx="-12.5" r="1.7" fill="#57524c"/><circle cx="12.5" r="1.7" fill="#57524c"/><circle r="7.4" fill="#4a453f"/><circle r="6.6" fill="url(#sr)"/><rect x="-2.5" y="-9" width="5" height="18" rx="2.4" fill="url(#sx)" stroke="#3f3a34" stroke-width=".6" transform="rotate(28)"/>')
    if typ=='m': return el(cx-31,cy-10,62,20,'musz')
    if typ=='K4': return sv(cx,cy,34,38,'<circle cy="-9" r="7.4" fill="url(#mr)" stroke="#4a3208" stroke-width=".7"/><circle cy="4.5" r="10" fill="none" stroke="#4a3208" stroke-width="4.4"/><circle cy="4.5" r="10" fill="none" stroke="url(#ms)" stroke-width="3.2"/><circle cy="-8" r="3" fill="url(#mr)" stroke="#6b4c18" stroke-width=".5"/>')
    if typ=='K5': return sv(cx,cy,32,32,'<circle r="13" fill="#4a3208"/><circle r="12.3" fill="url(#ms)"/><circle r="10.2" fill="#6b5c42"/><circle r="9.9" fill="url(#po)"/><ellipse cx="-3.4" cy="-4.4" rx="3" ry="1.9" fill="#fff" transform="rotate(-30 -3.4 -4.4)"/><circle r="1.7" cy="1" fill="url(#mr)" stroke="#6b4c18" stroke-width=".4"/>')
    if typ=='K6': return sv(cx,cy,72,34,'<path d="M-24 -7C-25 4 -20 10 -9 10.5L-5 13.5H5L9 10.5C20 10 25 4 24 -7" fill="none" stroke="#4a3208" stroke-width="5.4" stroke-linejoin="round"/><path d="M-24 -7C-25 4 -20 10 -9 10.5L-5 13.5H5L9 10.5C20 10 25 4 24 -7" fill="none" stroke="url(#ms)" stroke-width="4" stroke-linejoin="round"/>'+''.join(f'<path d="M{a} -15L{a+7} -8L{a} -1L{a-7} -8Z" fill="url(#mr)" stroke="#4a3208" stroke-width=".7"/><circle cx="{a}" cy="-8" r="2.4" fill="#7a5a22"/>' for a in (-24,24)))
def szafa(k):
    m=szu(0,0,W,HM,ety(14,10,232,32,t(0,4,'PON. 28 GRUDNIA','cp b','font-size:15px;width:224px;text-align:center'))+rp(k,297,26,66))
    m+=dym(14,52,ZAD[0],rot=-.4)+dym(14,78,ZAD[1],rot=.3)+dym(14,104,ZAD[2],rot=-.2)+dym(192,104,WIE,'#6d655a',.4,13)+dym(14,140,'obiad: gulasz z kaszą','#8c1c1c',.3)+dym(248,140,'1 z 3','#1f1b19',-.4)+el(312,60,34,34,'przyc','','+')
    j=szu(0,0,W,HJ,'')
    for i,(a,b) in enumerate(zip(DN,OB)):
        y=7+i*36; j+=el(8,y,344,33,'szf'+(' ot' if i==0 else ''),f'background-position:0 0,{-i*37}px {-i*71}px')+el(16,y+4,220,25,'ramk')+el(19,y+7,214,19,'pap etk','background-color:'+('#fffaf0' if i==0 else '#ddd0b4'),t(6,1,f'<b style="color:#8c1c1c;display:inline-block;width:32px">{a}</b>{"<b>"+b+"</b>" if i==0 else b}','cp','font-size:14.5px'))+rp(k,295,y+16,66)
    d=szu(0,0,WD,HM,'')+dym(14,9,'dyscyplina','#8c1c1c',-.3,13.5)+dym(196,9,'1 z 3','#1f1b19',.4,13.5)
    d+=el(8,36,WD-16,62,'szf ot','background-position:0 0,-60px -300px')+el(16,43,130,48,'ramk')+el(20,47,122,40,'wnek')+beb(24,50,w=22,h=31)+ety(154,50,92,34,t(0,2,'Spacer','cp b','font-size:14.5px;width:84px;text-align:center')+t(0,15,'w toku','cp','font-size:10px;width:84px;text-align:center;color:#6d655a'))
    for y,tx,kl in ((101,'21:00 Czytam książkę','#fffaf0'),(136,'<s>07:30 Nauka</s>','#ddd0b4')):
        d+=el(8,y,WD-16,33,'szf',f'background-position:0 0,{-y}px {-y*3}px')+el(16,y+4,184,25,'ramk')+el(19,y+7,178,19,'pap etk','background-color:'+kl,t(6,1,tx,'cp','font-size:13px'+(';color:#6d655a' if '<s>' in tx else '')))+rp(k,226,y+16,40)
    return m,j,d
def drewno(k):
    def fr(w,h,et,b=46,px='0 0'): return el(0,h-b,w,b,'dszu fr2',f'background-position:0 0,{px}')+mos(16,h-b+9,w*.52,28,t(0,3,et,'cp b',f'font-size:13.5px;width:{w*.52-8:.0f}px;text-align:center'))+rp(k,w-61,h-b/2,62)
    a,b,c=Q[3][3:]
    cut=lambda s: s[:s.index('<div class="dszu fr2"')]
    return cut(a)+fr(W,HM,'SPRAWY BIEŻĄCE',46,'-70px -43px')+el(314,38,26,26,'kolko','','+'),cut(b)+fr(W,HJ,'JADŁOSPIS • TYDZ. 53',52,'-60px -129px'),cut(c)+fr(WD,HM,'WYKONANO 1 Z 3',44,'-20px -268px')
# maszynopis ze spinaczem, który obejmuje górną krawędź: część przed kartką, część za nią
def spin(k,x):
    """(za kartką, przed kartką); y=14 to krawędź papieru"""
    if k=='S1':
        dr='M5 40V10a8 8 0 0 1 16 0V46a6 6 0 0 1-12 0V17'; dl='<g fill="none" stroke-linecap="round">'
        tyl=f'<svg style="left:{x}px;top:0;width:28px;height:62px" viewBox="0 0 28 62">{dl}<path d="M5 44V10a8 8 0 0 1 16 0V22" stroke="#4a453f" stroke-width="3.6"/><path d="M5 44V10a8 8 0 0 1 16 0V22" stroke="url(#sx)" stroke-width="2.7"/></g></svg>'
        prz=f'<svg style="left:{x}px;top:0;width:28px;height:62px;filter:drop-shadow(1.5px 2px 1.2px rgba(0,0,0,.5))" viewBox="0 0 28 62">{dl}<path d="M21 13V42a6 6 0 0 1-12 0V17a3.6 3.6 0 0 1 7.2 0V36" stroke="#4a453f" stroke-width="3.6"/><path d="M21 13V42a6 6 0 0 1-12 0V17a3.6 3.6 0 0 1 7.2 0V36" stroke="url(#sx)" stroke-width="2.7"/><path d="M20.4 14V41" stroke="#fff" stroke-width=".8" opacity=".9"/></g></svg>'
        return tyl,prz
    if k=='S2':
        tyl=f'<svg style="left:{x-14}px;top:-6px;width:56px;height:40px" viewBox="0 0 56 40"><path d="M17 20C15 6 20 2 28 2S41 6 39 20" fill="none" stroke="#4a453f" stroke-width="3.4"/><path d="M17 20C15 6 20 2 28 2S41 6 39 20" fill="none" stroke="url(#sx)" stroke-width="2.5"/></svg>'
        prz=f'<svg style="left:{x-14}px;top:6px;width:56px;height:50px;filter:drop-shadow(1px 3px 2px rgba(0,0,0,.55))" viewBox="0 0 56 50"><path d="M17 20C15 36 20 45 28 45S41 36 39 20" fill="none" stroke="#4a453f" stroke-width="3.4"/><path d="M17 20C15 36 20 45 28 45S41 36 39 20" fill="none" stroke="url(#sx)" stroke-width="2.5"/><path d="M7 2Q7 0 9 0H47Q49 0 49 2L54 20Q54 23 51 23H5Q2 23 2 20Z" fill="#211d1b"/><path d="M7 2Q7 0 9 0H47Q49 0 49 2L50.5 7H5.5Z" fill="#5b554f"/><path d="M8 1.4H48" stroke="#a39c90" stroke-width="1.2"/><rect x="2" y="18.6" width="52" height="5" rx="2.5" fill="#3a3532"/><path d="M4 19.6H52" stroke="#8b857b" stroke-width=".9"/><rect x="13.5" y="17.5" width="7" height="6.6" rx="2" fill="#2d2826" stroke="#6d6861" stroke-width=".5"/><rect x="35.5" y="17.5" width="7" height="6.6" rx="2" fill="#2d2826" stroke="#6d6861" stroke-width=".5"/></svg>'
        return tyl,prz
    tyl=f'<svg style="left:{x-12}px;top:-8px;width:52px;height:30px" viewBox="0 0 52 30"><path d="M12 28L8 4Q8 1 11 1H41Q44 1 44 4L40 28Z" fill="#8b857b" stroke="#4a453f" stroke-width=".8"/><path d="M10 3H42" stroke="#efe9dc" stroke-width="1.4"/></svg>'
    prz=f'<svg style="left:{x-12}px;top:-4px;width:52px;height:56px;filter:drop-shadow(1px 3px 2px rgba(0,0,0,.55))" viewBox="0 0 52 56"><rect x="6" y="9" width="40" height="10" rx="5" fill="url(#st)" stroke="#3f3a34" stroke-width=".7"/><circle cx="6.5" cy="14" r="4" fill="url(#sr)" stroke="#3f3a34" stroke-width=".6"/><circle cx="45.5" cy="14" r="4" fill="url(#sr)" stroke="#3f3a34" stroke-width=".6"/><path fill-rule="evenodd" d="M9 17H43L49 42Q49.500 46 46 46H6Q2.500 46 3 42ZM26 25a5 5 0 1 0 .01 0Z" fill="url(#sx)" stroke="#3f3a34" stroke-width=".8"/><path d="M10 18.500H42" stroke="#fff" stroke-width="1.200" opacity=".85"/><path d="M4 41H48" stroke="rgba(60,55,48,.6)" stroke-width="1"/><path d="M4 42.300H48" stroke="rgba(255,255,255,.7)" stroke-width="1"/></svg>'
    return tyl,prz
def ark4(w,h,tr,k,x):
    a,b=spin(k,x); g=14; hh=h-g-10
    return a+kart(9,g+6,w-14,hh,'przeb','',1.4)+kart(6,g+4,w-14,hh,'kalka','',.7)+kart(2,g,w-14,hh,'pap masz',tr+''.join(el(9,yy,11,11,'dziura') for yy in (hh*.27,hh*.72))+el(x-16,0,56,50,'','background:radial-gradient(closest-side at 50% 40%,rgba(70,50,25,.36),transparent)'))+b
UN='letter-spacing:3px;border-bottom:1.5px solid'
def maszyn(k):
    m=ark4(W,HM,t(34,10,f'<span style="{UN}">MELDUNEK DNIA</span>','cp b','font-size:14px')+t(202,11,'28.XII.26','cp','font-size:12.5px')+''.join(t(34,35+i*19.5,f'{i+1}. {z.lower()}','cp','font-size:15px') for i,z in enumerate(ZAD))+t(34,93.5,'4. '+WIE+' ...','cp','font-size:15px')+t(34,125,'obiad: gulasz z kaszą','cp b','font-size:13px')+t(236,125,'nawyki: 1/3','cp','font-size:13px'),k,292)+pieczec(202,82,'PILNE',-10,23)+el(306,86,30,30,'klawisz','','+')
    j=ark4(W,HJ,t(34,11,'<span style="letter-spacing:5px;border-bottom:1.5px solid">JADŁOSPIS</span>','cp b','font-size:15px')+''.join(t(34,51+i*26,('<b>' if i==0 else '')+kropki(a.lower(),b.lower(),30)+('</b>' if i==0 else ''),'cp','font-size:14.5px;white-space:pre') for i,(a,b) in enumerate(zip(DN,OB))),k,292)
    d=ark4(WD,HM,t(32,10,f'<span style="{UN}">DYSCYPLINA</span>','cp b','font-size:14px')+t(150,49,'spacer','cp b','font-size:15px')+t(150,67,'w toku ...','cp','font-size:12px')+t(32,94,'21:00 czytam książkę','cp','font-size:14px')+XX.format(32,117,14),k,198)+beb(30,59,w=20,h=30)
    return m,j,d
Mt=[('M1','Stal szczotkowana','jasna, drobne rysy od szczotki, chłodny połysk','mt1'),('M2','Lakier młotkowy','ciemny grafit w drobne wgłębienia, jak stara obrabiarka','mt2'),('M3','Malowana blacha','kremowozielona farba, odpryski i rdza spod spodu','mt3')]
Dr=[('D1','Jasna sosna','miodowa, szerokie słoje i sęki','dr1'),('D2','Ciemny orzech','brązowy, falujące słoje, matowy','dr2'),('D3','Mahoń na połysk','czerwonobrązowy, politura z odbłyskiem','dr3')]
AR['metale']=[(k,n,o,c,*szafa('u')) for k,n,o,c in Mt]
AR['drewna']=[(k,n,o,c,*drewno('m')) for k,n,o,c in Dr]
AR['klamki']=[('K1','Gałka toczona','do szafy 10','mt0',*szafa('K1')),('K2','Pałąk na rozetach','do szafy 10','mt0',*szafa('K2')),('K3','Zatrzask','do szafy 10, przekręcany motylek','mt0',*szafa('K3')),('K4','Kółko','do szuflady 10A, mosiężne na rozecie','',*drewno('K4')),('K5','Gałka z porcelany','do szuflady 10A, w mosiężnej oprawie','',*drewno('K5')),('K6','Pałąk opadający','do szuflady 10A, antyczny mosiądz','',*drewno('K6'))]
AR['spinacze']=[('S1','Spinacz biurowy','duży, jedna pętla za kartką, druga na wierzchu','',*maszyn('S1')),('S2','Klips do akt','czarny, z drucianymi uchwytami, trzyma cały plik','',*maszyn('S2')),('S3','Żabka stalowa','sprężynowy zacisk z blachy z otworem','',*maszyn('S3'))]
CSS+='''
.arkusz{grid-template-columns:repeat(3,384px);width:1224px}
.mt1 .szu,.mt1 .szf{background:linear-gradient(100deg,rgba(255,255,255,.3),transparent 25%,rgba(255,255,255,.35) 48%,transparent 62%,rgba(0,0,0,.14)),url(stal.png),#cfcac0;background-blend-mode:screen,multiply,normal}.mt1 .szu{background-color:#b5afa4}
.mt2 .szu,.mt2 .szf{background:linear-gradient(160deg,rgba(255,255,255,.12),transparent 45%,rgba(0,0,0,.3)),url(mlot2.png) 0 0/420px,#625c54;background-blend-mode:normal,multiply,normal}.mt2 .szu{background-color:#4d4842}.mt2 .szf.ot{background-color:#746d63}
.mt3 .szu,.mt3 .szf{background:linear-gradient(rgba(255,255,255,.14),transparent 30%,rgba(0,0,0,.1)),url(blacha3.png),#b9b48f;background-blend-mode:normal,multiply,normal}.mt3 .szu{background-color:#a5a07b}.mt3 .szu,.mt3 .szf{box-shadow:0 0 0 1px #4a3a26,inset 0 0 0 1px rgba(120,72,36,.55),inset 0 0 7px 1px rgba(110,64,30,.45)}
.mt2 .dymo{box-shadow:0 1px 3px #000,inset 0 1px 0 rgba(255,255,255,.35),inset 0 -1px 0 rgba(0,0,0,.4),0 0 0 .5px rgba(255,255,255,.12)}
.dr1 .dszu{background:linear-gradient(rgba(255,245,215,.25),transparent 35%,rgba(90,50,10,.16)),url(sosna.png),#dba560;background-blend-mode:normal,multiply,normal;background-size:auto,520px}.dr1 .bok{background:url(sosna.png) 30px 0/520px,#c78f4c;background-blend-mode:multiply}
.dr2 .dszu{background:linear-gradient(rgba(255,220,180,.1),transparent 35%,rgba(0,0,0,.25)),url(orzech.png),#5f4027;background-blend-mode:normal,multiply,normal;background-size:auto,430px}.dr2 .bok{background:url(orzech.png) 90px 0/430px,#4d321d;background-blend-mode:multiply}
.dr3 .dszu{background:linear-gradient(177deg,transparent 8%,rgba(255,225,205,.55) 14%,rgba(255,225,205,.12) 40%,transparent 41%,rgba(0,0,0,.22)),url(mahon.png),#8f3a1f;background-blend-mode:normal,multiply,normal}.dr3 .bok{background:url(mahon.png) 40px 0,#712a15;background-blend-mode:multiply}
.masz .t{z-index:3}'''
def strona(z): return f'<!doctype html><meta charset=utf8><style>{CSS}</style>{DEF}<div class="arkusz">'+''.join(f'<div class="fon {c}"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="w" style="height:{HM}px">{m}</div><div class="w" style="height:{HJ}px">{j}</div><div class="w" style="height:{HM}px">{d}<div class="ap"><img src="icon-512.png"><span>P.R.L.</span></div></div></div>' for (k,n,o,c,m,j,d) in z)+'</div>'
for n,z in AR.items():
    h=strona(z); open(n+'.html','w').write(h)
    for tg in ('b','s','u','span'): assert h.count('<'+tg+'>')+h.count('<'+tg+' ')==h.count('</'+tg+'>'),(n,tg)
