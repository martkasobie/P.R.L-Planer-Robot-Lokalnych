# 6B wybrane: szuflada z teczkami A–Ż w kolorach aplikacji (bez zieleni) i luźnymi kartkami
from notat2 import *
def lin(x,w,y,n): return ''.join(f'<path d="M{x+9} {y+9+q*5}h{(w-20)*random.uniform(.55,1):.0f}" stroke="#5f5240" stroke-width="1.100" opacity=".6"/>' for q in range(n))
def kar(Y,x,w,y,rot,k): return f'<g transform="rotate({rot} {x+w/2} {Y})"><rect x="{x}" y="{y}" width="{w}" height="{Y-y+4}" fill="{k}" stroke="#8a7a58" stroke-width=".5" filter="url(#c1)"/>{lin(x,w,y,int((Y-y)/6))}</g>'
def tecz(Y,x,w,y,k,l,tx,rot=0,jas=0):
    p=f'M{x} {y+13}V{Y+4}H{x+w}V{y+16}Q{x+w} {y+13} {x+w-3} {y+13}H{x+tx+52}L{x+tx+47} {y+1}Q{x+tx+46} {y} {x+tx+44} {y}H{x+tx+8}Q{x+tx+6} {y} {x+tx+5} {y+1}L{x+tx} {y+13}Z'
    return f'<g transform="rotate({rot} {x+w/2} {Y})" filter="url(#c1)"><path d="{p}" fill="{k}"/><path d="{p}" fill="url(#t_karton)" style="{EL}"/><path d="M{x+tx+8} {y+.8}H{x+tx+44}" stroke="#fff" stroke-width=".8" opacity=".3"/><rect x="{x+tx+9}" y="{y+2.800}" width="34" height="11.500" fill="#f4ecd8"/>'+T(x+tx+26,y+12.2,l,'cp',10,'#2a2118',700,'middle')+'</g>'
def b(): 
    Y=62; random.seed(7); o=wnetrze(Y)
    o+=kar(Y,30,84,8,-3.5,'#f4ecda')+kar(Y,214,92,4,2.5,'#efe6cf')
    o+=tecz(Y,16,190,15,'#d3a85f','C–F',66,-.4)+tecz(Y,168,186,13,'#8a5a35','O–R',22,.5)
    o+=kar(Y,128,72,18,-1.8,'#f8f2e4')+kar(Y,250,64,17,2,'#f8f2e4')
    o+=tecz(Y,150,204,25,'#4d443c','S–Ś',88,.3)+tecz(Y,18,220,26,'#6a1d15','G–K',116,0)
    o+=kar(Y,70,60,34,1.4,'#f1e7cf')
    o+=tecz(Y,16,180,37,'#b98d58','A–B',8,0)+tecz(Y,120,234,38,'#8c1c1c','T–Ż',178,-.3)+tecz(Y,110,160,41,'#d9b679','L–N',74 if 0 else 62,.2)
    o+='<path d="M286 2v13a3 3 0 0 1 -6 0v-15a4.500 4.500 0 0 1 9 0v17" fill="none" stroke="#6d675e" stroke-width="1.700" transform="rotate(4 283 8)"/>'
    return SV(Y+132,o+front(Y))
if __name__=='__main__':
    h,s=b()
    ob=lambda t,st:f'<div class="fon sme m5x"><div class="st" style="margin-top:0">{t}</div><div class="kar {st}"><div class="za">Zarządzanie aktami</div><svg viewBox="0 0 370 {h}" width="370" height="{h}" style="overflow:visible;display:block">{s}</svg></div></div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;justify-content:center;gap:16px;padding:16px;width:888px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 14px}}.kar{{background:repeating-linear-gradient(45deg,#d9cebd 0 3px,#d5c9b7 3px 6px);padding:14px 13px 18px;box-sizing:border-box}}.kar.noc{{background:repeating-linear-gradient(45deg,#332f2b 0 3px,#302c28 3px 6px)}}.noc svg{{filter:brightness(.84)}}.za{{font:700 15px Oswald;color:#8c1c1c;text-transform:uppercase;border-left:4px solid #8c1c1c;padding-left:8px;margin-bottom:11px}}.noc .za{{color:#e0837b;border-color:#b3554c}}</style>{D3}{DM}{DN}{DF}{DO}<div class="ark2">{ob("W dzień","")}{ob("W nocy","noc")}</div>')
