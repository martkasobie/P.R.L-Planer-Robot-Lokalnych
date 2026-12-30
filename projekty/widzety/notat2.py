# 6 Metalowa szuflada z wystającymi aktami: 6A fiszki, 6B teczki i papiery, 6C skorowidz A–Ż
from notat import *
import random
def front(y): return '<path d="M12 {0}H358V{1}H12Z" fill="#000" opacity=".5" filter="url(#roz)"/>'.format(y-9,y+4)+f'<g transform="translate(0 {y-4})">'+o1()[1]+f'</g><path d="M6 {y+1}H364" stroke="#a8a093" stroke-width="1.600" opacity=".75"/>'
def wnetrze(y): return f'<path d="M10 {y-13}H360L364 {y+3}H6Z" fill="#1a1714"/><path d="M10 {y-13}H360" stroke="#6d675e" stroke-width="1.500"/>'
def zakl(x,y,w,l,k,dol,kol='#2a2118',fs=10): # karta z zakładką
    return f'<path d="M16 {y+15}H{x}L{x+5} {y+1.5}Q{x+5.6} {y} {x+7.5} {y}H{x+w-7.5}Q{x+w-5.6} {y} {x+w-5} {y+1.5}L{x+w} {y+15}H354V{dol}H16Z" fill="{k}" stroke="#7d6d4c" stroke-width=".7" filter="url(#c1)"/>'+T(x+w/2,y+12,l,'os',fs,kol,500,'middle')
def a1():
    Y=56; o=wnetrze(Y)
    for i,(l,x) in enumerate((('SPRAWY',26),('LISTY',262),('DANE',178),('MYŚLI',100),('PLANY',222),('WAŻNE',46))):
        cz=l=='WAŻNE'; o+=zakl(x,4+i*8.4 if 0 else [2,2,17,17,32,32][i],76,l,'#8c1c1c' if cz else ['#d9cfa8','#e2d3ab','#efe6cf','#e6d8b4','#f3ecd9',''][i],Y+2,'#fbf3e0' if cz else '#2a2118')
    return SV(Y+132,o+front(Y))
def a2():
    Y=58; random.seed(7); o=wnetrze(Y)
    kar=lambda x,w,y,rot,k,ex='':f'<g transform="rotate({rot} {x+w/2} {Y})"><rect x="{x}" y="{y}" width="{w}" height="{Y-y+4}" fill="{k}" stroke="#8a7a58" stroke-width=".5" filter="url(#c1)"/>{ex}</g>'
    lin=lambda x,w,y,n:''.join(f'<path d="M{x+9} {y+9+q*5}h{(w-20)*random.uniform(.55,1):.0f}" stroke="#5f5240" stroke-width="1.100" opacity=".6"/>' for q in range(n))
    def tecz(x,w,y,k,l,tx,rot=0): return f'<g transform="rotate({rot} {x+w/2} {Y})" filter="url(#c1)"><path d="M{x} {y+11}V{Y+4}H{x+w}V{y+14}Q{x+w} {y+11} {x+w-3} {y+11}H{x+tx+66}L{x+tx+60} {y+1}Q{x+tx+59} {y} {x+tx+57} {y}H{x+tx+8}Q{x+tx+6} {y} {x+tx+5} {y+1}L{x+tx} {y+11}Z" fill="{k}"/><path d="M{x} {y+11}V{Y+4}H{x+w}V{y+14}Q{x+w} {y+11} {x+w-3} {y+11}H{x+tx+66}L{x+tx+60} {y+1}Q{x+tx+59} {y} {x+tx+57} {y}H{x+tx+8}Q{x+tx+6} {y} {x+tx+5} {y+1}L{x+tx} {y+11}Z" fill="url(#t_karton)" style="{EL}"/><rect x="{x+tx+11}" y="{y+2.500}" width="44" height="10" fill="#f1e8d2"/>'+T(x+tx+33,y+10.8,l,'cp',8.8,'#2a2118',700,'middle')+'</g>'
    o+=kar(34,86,10,-3.5,'#f4ecda',lin(34,86,10,7))+kar(208,96,4,2.5,'#efe6cf',lin(208,96,4,8))+tecz(18,150,14,'#a5a878','LISTY',74)+kar(162,70,16,-1.5,'#f8f2e4',lin(162,70,16,6))
    o+=tecz(186,164,16,'#c49a66','PLANY',84,.8)+kar(158,92,24,2,'#f1e7cf',lin(158,92,24,5))+f'<path d="M255 3v13a3 3 0 0 1 -6 0v-15a4.500 4.500 0 0 1 9 0v17" fill="none" stroke="#6d675e" stroke-width="1.700" transform="rotate(4 252 8)"/>'
    o+=tecz(22,196,30,'#b98d58','SPRAWY',14)+tecz(150,202,33,'#8c1c1c','WAŻNE',60,-.5)
    return SV(Y+132,o+front(Y))
def a3():
    Y=54; o=wnetrze(Y); L=['A–B','C–D','E–G','H–J','K–L','M–N','O–P','R–S','T–U','W–Ż']
    for r in (0,1):
        for i,l in enumerate(L):
            if i%2!=r: continue
            x=20+i*33.2; w=36; y=8+r*15
            if i==r: o+=f'<rect x="14" y="{y+14}" width="342" height="{Y-y}" fill="{"#7d8358" if r==0 else "#8f9566"}" stroke="#454a2c" stroke-width=".7" filter="url(#c1)"/><rect x="14" y="{y+14}" width="342" height="{Y-y}" fill="url(#t_karton)" style="{EL}"/>'
            o+=f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="2" fill="url(#chr)" stroke="#2a251f" stroke-width=".5"/><rect x="{x+2}" y="{y+2}" width="{w-4}" height="11" fill="{"#8c1c1c" if l=="M–N" else "#f1e8d2"}"/>'+T(x+w/2,y+11,l,'os',9.5,'#fbf3e0' if l=='M–N' else '#2a2118',500,'middle')
    return SV(Y+132,o+front(Y))
Z=[('6A','Fiszki z zakładkami','jak w skrzynce nr 3: sprawy, listy, myśli, ważne',a1),('6B','Teczki i papiery','trochę nieporządku: kartki, teczki i spinacz',a2),('6C','Skorowidz od A do Ż','oliwkowe przegródki z metalowymi okienkami',a3)]
if __name__=='__main__':
    kaf=lambda k,n,o,f:(lambda q:f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar"><div class="za">Zarządzanie aktami</div><svg viewBox="0 0 370 {q[0]}" width="370" height="{q[0]}" style="overflow:visible;display:block">{q[1]}</svg></div></div>')(f())
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:20px;margin-bottom:9px}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px 18px;box-sizing:border-box}}.za{{font:700 15px Oswald;color:#8c1c1c;text-transform:uppercase;border-left:4px solid #8c1c1c;padding-left:8px;margin-bottom:11px}}</style>{D3}{DM}{DN}{DF}{DO}<div class="ark2">{"".join(kaf(*x) for x in Z)}</div>')
