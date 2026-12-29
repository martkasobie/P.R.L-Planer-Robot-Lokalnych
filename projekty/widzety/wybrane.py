# Wybrane budziki Dyscypliny: B2, B5, K2, K4, N2 -> bud.html
import bud2, mech
from mech import *
Zb={z[0]:z for z in bud2.Z}; M={z[0]:z for z in mech.A+mech.K}
def kaf(k):
    _,n,o,f=(Zb.get(k) or M[k])
    if k=='B2': o='czerwone cyfry, a na skali radia godziny nawyków'
    if k=='B5': o='zielonożółty wyświetlacz, klawisze Start i Stop'
    w=lambda r: f'<div class="w">{f(r)}</div>' if k in Zb else f'<svg class="mv" viewBox="0 0 262 178">{f(r)}</svg>'
    return f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Minutnik stoi","Minutnik odlicza"][r]}</div><div class="pow">{w(r)}</div>' for r in (0,1))+'</div>'
open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.mv{{position:absolute;left:0;top:0;width:318px;height:216px;overflow:visible}}</style>{D3}{DM}<div class="arkusz">'+''.join(map(kaf,('B2','B5','K2','K4','N2')))+'</div>')
