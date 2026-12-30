# Szuflada z mniejszą liczbą teczek, bez spinacza: 6D pięć teczek i dwie kartki, 6E trzy rzędy -> cztery teczki i jedna kartka
from notat3 import *
def d():
    Y=54; random.seed(3); o=wnetrze(Y)
    o+=kar(Y,196,86,6,1.8,'#f4ecda')
    o+=tecz(Y,16,196,14,'#d3a85f','E–K',98,-.2)+tecz(Y,150,204,14,'#4d443c','P–S',116,.3)
    o+=kar(Y,46,60,19,-1.6,'#f8f2e4')
    o+=tecz(Y,16,180,30,'#b98d58','A–D',10,0)+tecz(Y,130,224,30,'#8c1c1c','T–Ż',164,-.2)+tecz(Y,104,170,32,'#6a1d15','L–O',52,.2)
    return SV(Y+132,o+front(Y))
def e():
    Y=48; random.seed(9); o=wnetrze(Y)
    o+=kar(Y,212,84,5,1.6,'#f4ecda')
    o+=tecz(Y,16,220,12,'#d3a85f','H–M',94,-.2)+tecz(Y,146,208,20 if 0 else 21,'#8c1c1c','T–Ż',146,.2)+tecz(Y,16,190,22,'#6a1d15','A–G',14,0)+tecz(Y,150,150,23,'#b98d58','N–S',44,0)
    return SV(Y+132,o+front(Y))
if __name__=='__main__':
    def kaf(k,n,o,f):
        h,s=f(); ob=lambda t,c:f'<div class="st">{t}</div><div class="kar {c}"><div class="za">Zarządzanie aktami</div><svg viewBox="0 0 370 {h}" width="370" height="{h}" style="overflow:visible;display:block">{s}</svg></div>'
        return f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>{ob("W dzień","")}{ob("W nocy","noc")}</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;justify-content:center;gap:16px;padding:16px;width:888px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px 18px;box-sizing:border-box}}.kar.noc{{background:repeating-linear-gradient(45deg,#332f2b 0 3px,#302c28 3px 6px)}}.noc svg{{filter:brightness(.84)}}.za{{font:700 15px Oswald;color:#8c1c1c;text-transform:uppercase;border-left:4px solid #8c1c1c;padding-left:8px;margin-bottom:11px}}.noc .za{{color:#e0837b;border-color:#b3554c}}</style>{D3}{DM}{DN}{DF}{DO}<div class="ark2">{kaf("6D","Mniej akt","pięć teczek i dwie kartki",d)}{kaf("6E","Najmniej","cztery teczki i jedna kartka",e)}</div>')
