# Przycisk „Notatnik archiwalny”: 1–5 nowe, 6–10 dotychczasowa tabliczka w nowym otoczeniu (370 px)
import math,random
from PIL import Image,ImageDraw,ImageFilter
def wytnij():
    i=Image.open('no.png').convert('RGB'); k=2; m=Image.new('L',(2172*k,724*k),0); d=ImageDraw.Draw(m)
    d.rounded_rectangle((76*k,179*k,2156*k,513*k),44*k,fill=255)
    p=[(80,342),(62,340),(45,330),(29,333),(18,350),(18,372),(29,394),(45,400),(62,393),(80,382)]
    d.line([(x*k,y*k) for x,y in p],fill=255,width=11*k,joint='curve')
    for x,y in p: d.ellipse(((x-5.5)*k,(y-5.5)*k,(x+5.5)*k,(y+5.5)*k),fill=255)
    m=m.resize(i.size,Image.LANCZOS); i.putalpha(m); i=i.crop((8,172,2164,520)); i=i.resize((1200,round(1200*i.height/i.width)),Image.LANCZOS); i.save('no_wyc.webp',quality=90); return i.size
from mech import T,DM,lg,rg
from meld import DN
from foto import DF,okrag
from bud2 import D3
from przep import CSS,CSSB,C2
EL='mix-blend-mode:multiply'
def tlo(x,y,w,h,f,kol,r=0,sk=1,op=1,ex=''): # tekstura barwiona kolorem
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{kol}" {ex}/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#{f})" style="{EL}" opacity="{op}"/>'
swi=lambda x,y,w,h,r=0,a=.35,b=.45: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#swc)"/><path d="M{x+r} {y+.8}H{x+w-r}" stroke="#fff" stroke-width="1.200" opacity="{a}"/><path d="M{x+r} {y+h-.8}H{x+w-r}" stroke="#000" stroke-width="1.600" opacity="{b}"/>'
def sr(x,y,r=3.4,a=30): return f'<g transform="translate({x} {y}) rotate({a})"><circle r="{r+.8}" fill="#000" opacity=".4" cy=".8"/><circle r="{r}" fill="url(#chr)" stroke="#2a251f" stroke-width=".5"/><path d="M{-r*.75} 0H{r*.75}" stroke="#2a251f" stroke-width="1"/></g>'
def nit(x,y,r=2.6): return f'<circle cx="{x}" cy="{y+.9}" r="{r}" fill="#000" opacity=".45"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#nit)"/>'
def uch(cx,y,w=110): return f'<path d="M{cx-w/2} {y}H{cx+w/2}V{y+7}Q{cx+w/2} {y+18} {cx+w/2-12} {y+18}H{cx-w/2+12}Q{cx-w/2} {y+18} {cx-w/2} {y+7}Z" fill="#000" opacity=".45" transform="translate(1 3)" filter="url(#roz)"/><rect x="{cx-w/2-9}" y="{y-2}" width="{w+18}" height="6" rx="2" fill="url(#uchm)"/><path d="M{cx-w/2} {y+1}H{cx+w/2}V{y+7}Q{cx+w/2} {y+18} {cx+w/2-12} {y+18}H{cx-w/2+12}Q{cx-w/2} {y+18} {cx-w/2} {y+7}Z" fill="url(#uchm)" stroke="#1c1814" stroke-width=".7"/><path d="M{cx-w/2+10} {y+5}H{cx+w/2-10}" stroke="#fff" stroke-width="1.400" opacity=".35" stroke-linecap="round"/>'
def tab(x,y,w): h=w*348/2156; return f'<g filter="url(#c2)"><image href="no_wyc.webp" x="{x}" y="{y}" width="{w}" height="{h:.1f}"/></g>'
def met(x,y,w,h,s,fs=10.5): return f'<rect x="{x-2.5}" y="{y-2.5}" width="{w+5}" height="{h+5}" rx="2" fill="url(#chr)" stroke="#2a251f" stroke-width=".5"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e9dfc6"/>'+T(x+w/2,y+h/2+fs*.36,s,'cp',fs,'#26201a',700,'middle')
SV=lambda h,o:(h,o)
# --- nowe
def n1(): # teczka wiązana
    o='<g filter="url(#c2)"><path d="M14 8H120L130 0H226L236 8H356Q362 8 362 14V122Q362 128 356 128H14Q8 128 8 122V14Q8 8 14 8Z" fill="#8f6b3f"/></g><path d="M20 4H350V20H20Z" fill="#efe6d0"/><path d="M24 7H346" stroke="#b9ab8a"/>'
    o+=tlo(8,12,354,116,'t_karton','#bb9160',4)+'<path d="M8 112Q185 118 362 112V124Q362 128 358 128H12Q8 128 8 124Z" fill="#000" opacity=".08"/><path d="M28 12V128" stroke="#7a5a30" stroke-width="1" opacity=".5"/>'
    o+=T(44,37,'Teczka nr 1969','cp',11.5,'#3a2a16')+T(44,68,'NOTATNIK','os',27,'#1f1812',700)+T(44,97,'ARCHIWALNY','os',27,'#1f1812',700)+T(44,117,'myśli, dane i bieżące sprawy','cp',10.5,'#3a2a16')
    o+='<path d="M362 66H262" stroke="#e8dcc0" stroke-width="7"/><path d="M362 66H262" stroke="#b9a988" stroke-width="1" stroke-dasharray="2 2"/><path d="M262 66C240 46 226 54 232 64S252 72 262 66C284 46 300 52 294 63S274 74 262 66L246 96M262 66L282 98" fill="none" stroke="#000" stroke-width="7" opacity=".2" transform="translate(1 3)"/><path d="M262 66C240 46 226 54 232 64S252 72 262 66C284 46 300 52 294 63S274 74 262 66L246 96M262 66L282 98" fill="none" stroke="#e8dcc0" stroke-width="6.500" stroke-linejoin="round"/><path d="M262 66C240 46 226 54 232 64S252 72 262 66C284 46 300 52 294 63S274 74 262 66L246 96M262 66L282 98" fill="none" stroke="#b9a988" stroke-width=".9"/><rect x="256" y="60" width="13" height="12" rx="3" fill="#d6c8a6" stroke="#9a8a66" stroke-width=".7"/>'
    return SV(134,o+okrag(326,102,21,'ZE ZBIORÓW ARCHIWUM •','AKTA',-10,.62))
def n2(): # brulion
    o='<g filter="url(#c2)"><rect x="6" y="6" width="358" height="124" rx="7" fill="#e9dfc6"/></g><path d="M364 14V126Q364 130 360 130H14" fill="none" stroke="#b9ab8a" stroke-width="1"/>'+tlo(4,3,356,122,'t_mlot2','#3a332d',7)+'<rect x="4" y="3" width="356" height="122" rx="7" fill="url(#swc)"/>'
    o+='<path d="M11 3H46V125H11Q4 125 4 118V10Q4 3 11 3Z" fill="#8c1c1c"/><path d="M11 3H46V125H11Q4 125 4 118V10Q4 3 11 3Z" fill="url(#jut)"/><path d="M46.500 3V125" stroke="#000" stroke-width="2" opacity=".4"/><path d="M18 3V125" stroke="#fff" opacity=".13" stroke-width="3"/>'
    o+='<path d="M360 3h-22l22 22ZM360 125h-22l22 -22Z" fill="#8c1c1c"/>'
    o+='<rect x="84" y="19" width="236" height="90" rx="5" fill="url(#pap)" filter="url(#c1)"/><rect x="89" y="24" width="226" height="80" rx="3" fill="none" stroke="#8c1c1c" stroke-width="2"/><rect x="93" y="28" width="218" height="72" rx="2" fill="none" stroke="#8c1c1c" stroke-width=".8"/>'
    return SV(134,o+T(202,56,'Notatnik archiwalny','cp',16.5,'#1f1812',700,'middle')+'<path d="M106 62H298M106 80H298" stroke="#6d5c44" stroke-width=".7"/>'+T(202,76,'myśli, dane, bieżące sprawy','cp',10.5,'#3a3022',400,'middle')+T(202,94,'Zeszyt nr 12','cp',11.5,'#8c1c1c',700,'middle'))
def n3(): # skrzynka z fiszkami
    random.seed(4); o=''
    for i,(l,x) in enumerate((('SPRAWY',28),('DANE',104),('MYŚLI',180),('LISTY',256),('INNE',62),('PLANY',150),('WAŻNE',238))):
        r=0 if i<4 else 1; y=6+r*13; k=['#efe6cf','#e2d3ab','#f3ecd9','#d9cfa8'][i%4]
        if i in (0,4): o+=f'<path d="M20 {y+16}H350V70H20Z" fill="{k}" stroke="#9a8a66" stroke-width=".6"/>'
        o+=f'<path d="M{x} {y+17}L{x+5} {y}H{x+69}L{x+74} {y+17}Z" fill="{"#8c1c1c" if l=="WAŻNE" else k}" stroke="#9a8a66" stroke-width=".7"/>'+T(x+37,y+12.5,l,'os',10,'#fbf3e0' if l=='WAŻNE' else '#2a2118',500,'middle')
    o+='<path d="M18 38H352V60H18Z" fill="#000" opacity=".25" filter="url(#roz)"/><g filter="url(#c2)"><rect x="6" y="46" width="358" height="88" rx="4" fill="#6d4a28"/></g>'+tlo(6,46,358,88,'t_dab','#f1e0c8',4)+swi(6,46,358,88,4)
    for x in (6,353): o+=f'<path d="M{x} 54h11M{x} 68h11M{x} 82h11M{x} 96h11M{x} 110h11M{x} 124h11" stroke="#2a180a" stroke-width="1" opacity=".5"/>'
    o+='<rect x="70" y="60" width="230" height="46" rx="4" fill="url(#mos)" filter="url(#c1)"/><rect x="77" y="66" width="216" height="34" fill="url(#pap)"/>'+sr(74,83,2.4)+sr(296,83,2.4,80)+T(185,89,'NOTATNIK ARCHIWALNY','os',17.5,'#1f1812',700,'middle')
    return SV(140,o+'<circle cx="185" cy="121" r="8.500" fill="#000" opacity=".35" filter="url(#roz)"/><circle cx="185" cy="119" r="7.500" fill="url(#dzw)" stroke="#4a3410" stroke-width=".7"/>')
def n4(): # stos akt ze sznurkiem
    o='<ellipse cx="185" cy="131" rx="176" ry="5" fill="#000" opacity=".4" filter="url(#roz)"/>'
    def te(x,y,w,h,k,kart=1): return f'<path d="M{x+6} {y+3}H{x+w-2}V{y+h-3}H{x+6}Z" fill="#efe6d0"/>'+''.join(f'<path d="M{x+w-70} {y+5+q*3.2:.1f}H{x+w-2}" stroke="#a99b7c" stroke-width=".6"/>' for q in range(int((h-8)/3.2)))+tlo(x,y,w-16,h,'t_karton',k,3)+swi(x,y,w-16,h,3)
    o+=te(20,6,326,24,'#a5a878')+te(8,30,352,62,'#c49a66')+te(16,92,338,38,'#8f3a2c')
    o+=T(40,23,'Różne daty','cp',12,'#26201a',700)+T(280,23,'1969','cp',12,'#26201a',700)
    o+='<rect x="52" y="38" width="244" height="46" fill="url(#pap)" filter="url(#c1)"/>'+T(174,60,'NOTATNIK ARCHIWALNY','os',18.5,'#1f1812',700,'middle')+T(174,77,'myśli, dane i bieżące sprawy','cp',11,'#3a3022',400,'middle')+T(40,116,'Sprawy zakończone','cp',13,'#f3e6cc',700)
    for x in (26,316): o+=f'<path d="M{x} 4C{x+2} 40 {x-2} 90 {x} 132" stroke="#000" stroke-width="3" opacity=".25" fill="none" transform="translate(1.500 1)"/><path d="M{x} 4C{x+2} 40 {x-2} 90 {x} 132" stroke="#d6bf8c" stroke-width="2.800" fill="none"/><path d="M{x} 4C{x+2} 40 {x-2} 90 {x} 132" stroke="#8a6c38" stroke-width="2.800" stroke-dasharray="1 2.600" fill="none" opacity=".7"/>'
    return SV(138,o+'<path d="M316 58c-14 -14 -22 -2 -10 2s20 -4 10 -2c14 -14 24 -4 12 1s-22 1 -12 -1l-7 18m7 -18l9 17" fill="none" stroke="#d6bf8c" stroke-width="2.400"/>')
def n5(): # emaliowana tabliczka
    o='<g filter="url(#c2)"><rect x="6" y="6" width="358" height="96" rx="9" fill="#8c1c1c"/></g><rect x="6" y="6" width="358" height="96" rx="9" fill="url(#wyp)" opacity=".55"/><rect x="13" y="13" width="344" height="82" rx="5" fill="none" stroke="#f6ecd8" stroke-width="2.500"/>'
    for x,y in ((22,54),(348,54)): o+=f'<circle cx="{x}" cy="{y}" r="7" fill="#1c1512" opacity=".55"/>'+sr(x,y,4,40 if x<99 else 110)
    o+='<path d="M9 90l7 6 3 8h-8q-5 -2 -5 -7zM352 8l5 6 7 1v-4q-2 -5 -6 -5z" fill="#2a1c14"/><path d="M9 90l7 6 3 8" fill="none" stroke="#f6ecd8" stroke-width=".8" opacity=".7"/>'
    return SV(110,o+T(180,52,'NOTATNIK ARCHIWALNY','os',25,'#f8efdc',700,'middle')+T(166,77,'wejście do akt','cp',15,'#f1dcc0',400,'middle')+'<path d="M242 72H276M268 65L277 72L268 79" fill="none" stroke="#f1dcc0" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>')
# --- otoczenie
def o1(): # szuflada z cynku
    return SV(136,'<g filter="url(#c2)"><rect x="4" y="4" width="362" height="128" rx="5" fill="#4a4641"/></g><rect x="4" y="4" width="362" height="128" rx="5" fill="url(#t_cynk)"/>'+swi(4,4,362,128,5)+'<rect x="11" y="11" width="348" height="114" rx="3" fill="none" stroke="#000" stroke-width="1.600" opacity=".55"/><rect x="12.500" y="12.500" width="345" height="111" rx="2" fill="none" stroke="#fff" stroke-width=".8" opacity=".2"/>'+tab(20,24,330)+uch(185,94,118))
def o2(): # szafa z trzema szufladami, oliwkowa
    o='<g filter="url(#c2)"><rect x="3" y="3" width="364" height="222" rx="5" fill="#3f4428"/></g>'+tlo(3,3,364,222,'t_mlotek','#6d7348',5)+'<rect x="3" y="3" width="364" height="222" rx="5" fill="url(#swc)"/>'
    def fr(y,h): return f'<rect x="12" y="{y}" width="346" height="{h}" rx="3" fill="#000" opacity=".55"/>'+tlo(13.5,y+1.5,343,h-3,'t_mlotek','#8a9060',3)+swi(13.5,y+1.5,343,h-3,3)
    o+=fr(11,50)+met(28,24,82,20,'A – K')+uch(236,25,90)+fr(66,100)+tab(22,76,326)+uch(185,137,110)+fr(171,46)+met(28,184,82,20,'L – Ż')+uch(236,184,90)
    return SV(228,o)
from gen5 import rp
def o3(): # drewniana szuflada
    return SV(142,'<g filter="url(#c2)"><rect x="4" y="4" width="362" height="134" rx="4" fill="#5b3b20"/></g><rect x="4" y="4" width="362" height="134" rx="4" fill="url(#t_dabz)"/>'+swi(4,4,362,134,4)+'<rect x="13" y="13" width="344" height="116" rx="2" fill="none" stroke="#1c0f06" stroke-width="2" opacity=".6"/><rect x="15" y="15" width="340" height="112" rx="2" fill="none" stroke="#ffe0b0" stroke-width=".8" opacity=".25"/>'+tab(20,23,330)+'@@K6@@')
def o4(): # szafa pancerna
    o='<g filter="url(#c2)"><rect x="4" y="4" width="362" height="140" rx="6" fill="#2a2622"/></g>'+tlo(4,4,362,140,'t_mlotek','#5a534c',6)+swi(4,4,362,140,6)+'<rect x="16" y="15" width="338" height="118" rx="4" fill="none" stroke="#000" stroke-width="2.400" opacity=".55"/><rect x="18" y="17" width="334" height="114" rx="3" fill="none" stroke="#fff" stroke-width=".8" opacity=".18"/>'
    for i in range(13): o+=nit(17+i*28,9.8)+nit(17+i*28,138.4)
    o+=tab(23,24,324)
    for y in (92,): o+=''.join(f'<rect x="8" y="{q}" width="13" height="24" rx="3" fill="url(#uchm)" stroke="#15110e" stroke-width=".7"/>' for q in (34,92))
    o+=T(38,118,'ARCHIWUM','os',19,'#d8ccb2',700,ex='opacity=".85"')+T(138,117,'szafa nr 4','cp',11.5,'#b9ab8f')
    # zamek i klucz
    o+='<g transform="translate(264 106)"><ellipse rx="13" ry="18" fill="#000" opacity=".4" cy="2" filter="url(#roz)"/><ellipse rx="12" ry="17" fill="url(#mos)" stroke="#3a2a10" stroke-width=".7"/><circle cy="-4" r="4.200" fill="#15100a"/><path d="M-2.200 -3H2.200L3.400 9H-3.400Z" fill="#15100a"/></g>'
    o+='<g transform="translate(318 106)"><circle r="17" fill="#000" opacity=".4" cy="3" filter="url(#roz)"/><circle r="16" fill="url(#chr)" stroke="#2a251f" stroke-width=".8"/>'+''.join(f'<path d="M0 -15.500V-11" transform="rotate({a})" stroke="#2a251f" stroke-width="{1.6 if a%90==0 else .8}"/>' for a in range(0,360,18))+'<circle r="8.500" fill="url(#czk)"/><path d="M0 -7.500V-2" stroke="#f1e6cc" stroke-width="1.600"/></g>'
    return SV(148,o)
def o5(): # półka z segregatorami
    random.seed(11); o='<rect x="6" y="4" width="358" height="112" fill="#1c1713"/><rect x="6" y="4" width="358" height="112" fill="url(#cien)"/>'
    x=12; K=['#7c211b','#4d5a30','#33291f','#a8772f','#5b4a38','#8c1c1c','#6d7348','#2b2622']; r=['1966','1967','1968','1969','1970','1971','1972','1973','1974','1975','1976']
    for i in range(11):
        w=[31,28,33,30,32,29,34,30,31,30,33][i]; h=[92,88,94,90,92,86,94,91,88,93,90][i]; y=114-h; k=K[i%8]
        o+=f'<g>'+tlo(x,y,w,h,'t_karton',k,2)+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#wal)"/><rect x="{x+3}" y="{y+13}" width="{w-6}" height="30" fill="#e9dfc6"/>'+T(x+w/2,y+32,r[i],'cp',8.6,'#26201a',700,'middle')+f'<circle cx="{x+w/2}" cy="{y+59}" r="6" fill="url(#chr)"/><circle cx="{x+w/2}" cy="{y+59}" r="4" fill="#0f0c0a"/></g>'; x+=w+.8
    o+='<g filter="url(#c2)"><rect x="2" y="112" width="366" height="72" rx="3" fill="#4a4641"/></g><rect x="2" y="112" width="366" height="72" rx="3" fill="url(#t_cynk)"/>'+swi(2,112,366,72,3)+nit(10,120)+nit(360,120)+nit(10,176)+nit(360,176)
    return SV(188,o+tab(18,121,334))
def wz(i,f,s=360): return f'<pattern id="{i}" width="{s}" height="{s}" patternUnits="userSpaceOnUse"><image href="{f}" width="{s}" height="{s}"/></pattern>'
DO='<svg style="position:absolute;width:0;height:0"><defs>'+wz('t_karton','karton.png',300)+wz('t_mlot2','mlot2.png',300)+wz('t_mlotek','mlotek.png',340)+wz('t_cynk','me_cynk.png',480)+wz('t_dab','dr_dab.png',420)+wz('t_dabz','dr_dabz.png',460)
DO+='<pattern id="jut" width="3" height="3" patternUnits="userSpaceOnUse"><path d="M0 .5H3M.5 0V3" stroke="#000" stroke-width=".8" opacity=".22"/></pattern>'+lg('swc',((0,'#fff',.16),(.3,'#fff',0),(.75,'#000',0),(1,'#000',.32)))+lg('uchm',((0,'#8f877a'),(.3,'#5c554b'),(.7,'#3a352e'),(1,'#25211c')))+lg('wal',((0,'#000',.35),(.3,'#fff',.14),(.6,'#000',0),(1,'#000',.45)),'x1="0" y1="0" x2="1" y2="0"')+rg('nit',((0,'#cfc6b6'),(.5,'#7d7568'),(1,'#37322b')))+'</defs></svg>'
A=[('1','Teczka wiązana','tekturowa, z tasiemką i pieczątką',n1),('2','Brulion','czarna ceratowa okładka, czerwony grzbiet i naklejka',n2),('3','Skrzynka z fiszkami','zakładki wystają nad drewnianą szufladką',n3),('4','Stos akt','teczki związane sznurkiem',n4),('5','Emaliowana tabliczka','czerwona, najprostsza i najniższa',n5)]
O=[('6','Metalowa szuflada','stary cynk z długim uchwytem',o1),('7','Cała szafa','trzy oliwkowe szuflady, Twoja w środku',o2),('8','Drewniana szuflada','stary dąb i mosiężny uchwyt',o3),('9','Szafa pancerna','ciemna młotkowana blacha, nity, zamek i pokrętło',o4),('10','Półka z segregatorami','tabliczka na metalowej półce, nad nią akta z lat',o5)]
if __name__=='__main__':
    print(wytnij())
    def kaf(k,n,o,f):
        h,s=f(); s2=''
        if '@@K6@@' in s: s=s.replace('@@K6@@',''); s2=f'<div class="nk">{rp("K6s",185,108,74)}</div>'
        return f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar"><div class="za">Zarządzanie aktami</div><div class="bt" style="height:{h}px"><svg viewBox="0 0 370 {h}" width="370" height="{h}" style="overflow:visible;display:block">{s}</svg>{s2}</div></div></div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:20px;margin-bottom:9px}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px 18px;box-sizing:border-box}}.za{{font:700 15px Oswald;color:#8c1c1c;text-transform:uppercase;border-left:4px solid #8c1c1c;padding-left:8px;margin-bottom:11px}}.bt{{position:relative}}.nk{{position:absolute;left:0;top:0;width:370px;height:100%}}.nk svg{{position:absolute}}.tyt{{width:100%;font:700 26px Oswald;color:#231d17;text-align:center;letter-spacing:.6px}}</style>{D3}{DM}{DN}{DF}{DO}<div class="ark2"><div class="tyt">Nowy przycisk</div>{"".join(kaf(*x) for x in A)}<div class="tyt">Ten sam przycisk w nowym otoczeniu</div>{"".join(kaf(*x) for x in O)}</div>')
