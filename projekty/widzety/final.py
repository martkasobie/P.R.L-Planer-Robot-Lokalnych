import html as H_
g5=open('gen5.py').read(); exec(g5[:g5.index("A2['drewna']")]); i5=g5.index("CSS+='''"); exec(g5[i5:g5.index("def strona(")])
def dy(id,x,y,txt,kl='',st='',mx=0,f=''): # napis zmienny: rysuje go telefon
    return f'<div class="t dyn {kl}" data-id="{id}" data-mx="{mx}" data-f="{f}" style="left:{x}px;top:{y}px;{st}">{txt}</div>'
def beb5(x,y,w=22,h=31): # równy krok cyfr, żeby pasował zegar systemu
    p=w+2; cy='2','4',':','5','5'
    return f'<div class="bebd" data-x="{x}" data-y="{y}" data-w="{w}" data-h="{h}" style="left:{x}px;top:{y}px;width:{5*p+4}px;height:{h+6}px">'+''.join(f'<div class="{"cyb" if i<2 else "cyd" if i==2 else "cyr"}" style="left:{3+i*p}px;top:3px;width:{w}px;height:{h}px;font-size:{p/1.0435:.2f}px;line-height:{h}px"><span class="cyf">{c}</span></div>' for i,c in enumerate(cy))+'</div>'
KW='kw'
def zadania(x,y,krok,fs,mx,f): return ''.join(dy(f'z{i+1}',x,y+i*krok,({'num':f'{i+1}. {z.lower()}','kw':f'<u class="kw"></u>{z}'}[f]),'cp',f'font-size:{fs}px',mx,f) for i,z in enumerate(ZAD))
S={}
# ---- maszynopis ze zszywkami: po jednej małej w górnych rogach
def zs(x,y,rot): return zszy(x,y,rot,16)
def ark6(w,h,tr):
    g=3; pw=w-14; hh=h-13
    return kart(9,g+6,pw,hh,'przeb','',1.4)+kart(6,g+4,pw,hh,'kalka','',.7)+kart(2,g,pw,hh,'pap masz',tr+''.join(el(9,yy,11,11,'dziura') for yy in (hh*.27,hh*.72)))+zs(2+15,g+15,-45)+zs(2+pw-15,g+15,45)
def masz6(dz=0):
    m=ark6(W,HM,t(36,13,f'<span style="{UN}">MELDUNEK DNIA</span>','cp b','font-size:14px')+dy('data',228,14,'28.XII.26','cp','font-size:12.5px')+zadania(36,39,20.5,15,300,'num')+dy('wiecej',36,100.5,'4. '+WIE+' ...','cp','font-size:15px',160)+dy('obiad',36,133,'obiad: gulasz z kaszą','cp b','font-size:13px',192)+dy('nawyki',238,133,'nawyki: 1/3','cp','font-size:13px'))+pieczec(206,74,'PILNE',-10,22)+el(306,84,30,30,'klawisz pls','','+')
    j=ark6(W,HJ,t(36,15,'<span style="letter-spacing:5px;border-bottom:1.5px solid">JADŁOSPIS</span>','cp b','font-size:15px')+dy('tydz',250,17,'tydz. 53','cp','font-size:12.5px')+''.join(dy(f'd{i}',36,54+i*27,kropki(a.lower(),b.lower(),29),'cp'+(' b' if i==dz else ''),'font-size:14.5px;white-space:pre',0,'kropki') for i,(a,b) in enumerate(zip(DN,OB))))
    d=ark6(WD,HM,t(36,13,f'<span style="{UN}">DYSCYPLINA</span>','cp b','font-size:14px')+dy('licznik',192,15,'1/3','cp','font-size:13px')+dy('nazwa',172,48,'spacer','cp b','font-size:15px',70,'male')+dy('stan',172,67,'w toku ...','cp','font-size:12px',74)+dy('r1',36,99,'21:00 czytam książkę','cp','font-size:14px',200,'iksy')+'<div data-id="r2" data-mx="200" data-f="iksy" class="t dyn cp" style="left:36px;top:123px;font-size:14px">07:30 nauka</div><div class="t cp ix" style="left:36px;top:124px;font-size:14px;font-weight:700">xxxxxxxxxxx</div>')+beb5(34,46,w=22,h=30)
    return m,j,d
# ---- kwity
def kwit6(dz=0):
    m=kart(0,0,W,HM,'kwit',gil(W,HM)+el(0,0,44,HM,'','border-right:2px dashed #7b6a50')+dy('data',-47,78,'ODCINEK 28 XII','os','width:140px;transform:rotate(-90deg);text-align:center;font-size:12px;letter-spacing:2px;color:#5c1512')+t(58,12,'KWIT NA DZIŚ','os b','font-size:18px;letter-spacing:2px')+dy('numer',238,12,'№ 000362','cp b','font-size:17px;color:#a32020')+''.join(el(58,60.5+i*23,284,1,'','border-top:1px dotted #8f7c5e') for i in range(3))+zadania(58,44,23,14.5,204,'kw')+dy('wiecej',244,90,WIE,'cp','font-size:12.5px;color:#6d655a',100)+t(58,124,'OBIAD','os','font-size:10px;letter-spacing:1px')+dy('obiad',58,137,'Gulasz z kaszą','cp b','font-size:14px;color:#8c1c1c',172,'sam')+t(238,124,'NAWYKI','os','font-size:10px;letter-spacing:1px')+dy('nawyki',238,137,'1 z 3','cp b','font-size:14px',0,'sam'),0,zab(W,HM,9,5))+pieczec(262,60,'NA DZIŚ',-7,15,.72)+el(8,8,26,26,'kolko pls','','+')
    j=kart(30,0,w2,HJ,'parag ciep',t(0,11,'BAR MLECZNY „POD PLANEM”','cp b',f'font-size:15px;width:{w2}px;text-align:center')+dy('tydz',0,30,'jadłospis tygodnia 53','cp',f'font-size:11.5px;width:{w2}px;text-align:center')+t(16,43,'- - - - - - - - - - - - - - - - - -','cp','font-size:12px;white-space:pre')+el(10,58+dz*25,w2-20,23,'','background:#1c1917')+''.join(t(18,62+i*25,a,'cp b',f'font-size:14.5px;color:{"#f4efe2" if i==dz else "#8c1c1c"}')+dy(f'd{i}',54,62+i*25,OB[i],'cp',f'font-size:14.5px;color:{"#f4efe2" if i==dz else "#1c1917"}',178)+t(238,64+i*25,'1 porc.' if i!=dz else 'dziś','cp',f'font-size:11.5px;color:{"#f4efe2" if i==dz else "#6d655a"}') for i,a in enumerate(DN))+t(0,237,'SMACZNEGO','cp',f'font-size:11.5px;letter-spacing:4px;width:{w2}px;text-align:center'),-.6,zab(w2,HJ,8,5,True))
    d=kart(0,0,WD,HM,'kwit',gil(WD,HM)+t(14,10,'BILET DYSCYPLINY','os b','font-size:16px;letter-spacing:1.5px')+dy('numer',178,11,'№ 0103','cp b','font-size:15px;color:#a32020')+dy('nazwa',152,45,'Spacer','cp b','font-size:16px',98)+dy('stan',152,65,'w toku','cp','font-size:11.5px;color:#6d655a',98)+el(12,88,238,1,'','border-top:2px dashed #7b6a50')+dy('r1',14,99,'21:00 Czytam książkę','cp','font-size:14px',194,'kres')+dy('r2',14,123,'<s>07:30 Nauka</s>','cp','font-size:14px;color:#6d655a',194,'kres')+dy('licznik',14,148,'1 z 3 przejazdów','cp','font-size:11.5px',0,'przej'),0,f"path(evenodd,'M0 0H{WD}V79a9 9 0 0 0 0 18V{HM}H0V97a9 9 0 0 0 0-18ZM216 134a9 9 0 1 0 18 0a9 9 0 1 0-18 0Z')")+beb5(14,39,w=22,h=31)
    return m,j,d
# ---- szafa: stary cynk, kute kółka
def dyt(id,x,y,tx,kol,mx,fs=14): return f'<div class="dymo dyn tasm" data-id="{id}" data-mx="{mx}" data-f="tasma" style="left:{x}px;top:{y}px;background-color:{kol};font-size:{fs}px">{tx}</div>'
def cynk(dz=0,k='u'):
    m=szu(0,0,W,HM,ety(14,10,232,32,dy('data',0,4,'PON. 28 GRUDNIA','cp b','font-size:15px;width:224px;text-align:center'))+rp(k,297,26,66))+''.join(dyt(f'z{i+1}',14,52+i*26,z,'#1f1b19',226) for i,z in enumerate(ZAD))+dyt('wiecej',214,104,WIE,'#6d655a',100,13)+dyt('obiad',14,140,'obiad: gulasz z kaszą','#8c1c1c',226)+dyt('nawyki',262,140,'1 z 3','#1f1b19',90)+el(312,58,34,34,'przyc pls','','+')
    j=szu(0,0,W,HJ,'')
    for i,(a,b) in enumerate(zip(DN,OB)):
        y=7+i*36; j+=el(8,y,344,33,'szf'+(' ot' if i==dz else ''),f'background-position:0 0,{-i*37}px {-i*71}px')+el(16,y+4,220,25,'ramk')+el(19,y+7,214,19,'pap etk','background-color:'+('#fffaf0' if i==dz else '#ddd0b4'),t(6,1,a,'cp b','font-size:14.5px;color:#8c1c1c')+dy(f'd{i}',38,1,b,'cp'+(' b' if i==dz else ''),'font-size:14.5px',172))+rp(k,295,y+16,66)
    d=szu(0,0,WD,HM,'')+dym(14,9,'dyscyplina','#8c1c1c',0,13.5)+dyt('licznik',194,9,'1 z 3','#1f1b19',60,13.5)
    d+=el(8,36,WD-16,62,'szf ot','background-position:0 0,-60px -300px')+el(16,43,138,48,'ramk')+el(20,47,130,40,'wnek')+beb5(23,49,w=22,h=30)+ety(160,50,88,34,dy('nazwa',0,2,'Spacer','cp b','font-size:14px;width:80px;text-align:center',76)+dy('stan',0,15,'w toku','cp','font-size:10px;width:80px;text-align:center;color:#6d655a',76))
    for n,(y,tx,kl) in enumerate(((101,'21:00 Czytam książkę','#fffaf0'),(136,'<s>07:30 Nauka</s>','#ddd0b4'))):
        d+=el(8,y,WD-16,33,'szf',f'background-position:0 0,{-y}px {-y*3}px')+el(16,y+4,184,25,'ramk')+el(19,y+7,178,19,'pap etk','background-color:'+kl,dy(f'r{n+1}',6,1,tx,'cp','font-size:13px'+(';color:#6d655a' if '<s>' in tx else ''),166,'kres'))+rp(k,226,y+16,40)
    return m,j,d
# ---- drewniana szuflada
def szuf(dz=0,k='K6s'):
    def fr(w,h,id,et,b,px): return el(0,h-b,w,b,'dszu fr2',f'background-position:0 0,{px}')+mos(16,h-b+9,w*.52,28,(dy(id,0,3,et,'cp b',f'font-size:13.5px;width:{w*.52-8:.0f}px;text-align:center',w*.52-14,'wyk' if id=='licznik' else 'jadl') if id else t(0,3,et,'cp b',f'font-size:13.5px;width:{w*.52-8:.0f}px;text-align:center')))+rp(k,w-61,h-b/2,62)
    m=boki(W,HM)+zakl(12,0,336,90,226,54,dy('po2',238,2,'ŚR','cp b','font-size:12px'),'#d9c9a4')+zakl(12,5,336,90,166,54,dy('po1',178,2,'WT','cp b','font-size:12px'),'#e2d4b4')+zakl(11,10,338,140,10,140,dy('data',22,2,'PON. 28 GRUDNIA','cp b','font-size:12.5px;color:#8c1c1c',124)+zadania(16,27,20,14.5,280,'kw')+dy('wiecej',214,67,WIE,'cp','font-size:13px;color:#6d655a',110)+dy('obiad',16,88,'obiad: gulasz z kaszą','cp','font-size:13px;color:#8c1c1c',192)+dy('nawyki',214,88,'nawyki 1 z 3','cp','font-size:13px',0,'nz'),'#f3ead4')+fr(W,HM,'','SPRAWY BIEŻĄCE',46,'-70px -43px')+el(314,38,26,26,'kolko pls','','+')
    j=boki(W,HJ)
    for i,(a,b) in enumerate(zip(DN,OB)):
        zx=6+i*23.5; j+=zakl(11,i*26.5,338,90,zx,188,t(zx+14,1.5,a,'cp b','font-size:14px;'+('color:#f7f1e3' if i==dz else ''))+dy(f'd{i}',zx+44,1.5,b,'cp'+(' b' if i==dz else ''),'font-size:14px;'+('color:#f7f1e3' if i==dz else ''),134),'#a32220' if i==dz else ['#f3ead4','#e6d8b8'][i%2])
    j+=fr(W,HJ,'tydz','JADŁOSPIS • TYDZ. 53',52,'-60px -129px')
    d=boki(WD,HM)+zakl(12,0,238,90,148,60,dy('nast',164,2,'21:00','cp b','font-size:12px'),'#dccca6')+zakl(11,6,240,140,8,112,t(18,2,'DYSCYPLINA','cp b','font-size:12.5px;color:#8c1c1c')+dy('nazwa',142,30,'Spacer','cp b','font-size:15.5px',92)+dy('stan',142,49,'w toku','cp','font-size:12px;color:#6d655a',92)+dy('r1',12,72,'<u class="kw"></u>21:00 Czytam książkę','cp','font-size:13.5px',216,'kwn')+dy('r2',12,93,'<u class="kw x"></u><s>07:30 Nauka</s>','cp','font-size:13.5px;color:#6d655a',216,'kwn'),'#f3ead4')+beb5(20,31,w=21,h=29)+fr(WD,HM,'licznik','WYKONANO 1 Z 3',44,'-20px -268px')
    return m,j,d
STYLE=[('maszynopis','3','Maszynopis z kalką','małe zszywki w obu górnych rogach','',masz6),('kwity','6','Kwity i bilety','kwit z odcinkiem, rachunek z baru, skasowany bilet','',kwit6),('szafa','10','Szafa kartotekowa','stary cynk, podłużne klamki','sme m5',cynk),('szuflada','10A','Drewniana szuflada','zdarta bejca w kolorze starego dębu, pałąk opadający','sdr d7',szuf)]
CSS+='''
.arkusz{grid-template-columns:repeat(4,384px);width:1626px}.d7{--t:url(dr_dabz.png)}
.bebd{background:#1c1917;border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.5),inset 0 0 0 1px #57524c;z-index:4}.bebd>div{text-align:center;font-family:Courier;font-weight:700;border-radius:1px}.cyb{background:linear-gradient(#8d8675,#f7f1e3 32%,#fffaf0 50%,#efe7d4 68%,#8d8675);color:#1c1917}.cyr{background:linear-gradient(#470d0d,#94211f 32%,#a32826 50%,#8c1c1c 68%,#470d0d);color:#f7f1e3}.cyd{color:#1c1917;background:linear-gradient(#5f594c,#c9c1ae 32%,#d6cebb 50%,#beb59f 68%,#5f594c)}
.tasm{z-index:3}.eks .dyn,.eks .cyf,.eks .ix{visibility:hidden}'''
def glowa(): return f'<!doctype html><meta charset=utf8><style>{CSS}</style>{DEF}'
if __name__=='__main__':
    open('final.html','w').write(glowa()+'<div class="arkusz">'+''.join((lambda q: f'<div class="fon {c}"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="w" style="height:{HM}px">{q[0]}</div><div class="w" style="height:{HJ}px">{q[1]}</div><div class="w" style="height:{HM}px">{q[2]}<div class="ap"><img src="icon-512.png"><span>P.R.L.</span></div></div></div>')(f()) for _,k,n,o,c,f in STYLE)+'</div>')
