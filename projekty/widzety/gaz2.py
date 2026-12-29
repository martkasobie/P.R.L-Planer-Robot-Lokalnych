# Przegląd Poranny: G3 z czerwonym nagłówkiem z G4, 3 warianty
from gaz import *
import math
ZEB='M'+'L'.join(f'{50+math.cos(a*math.pi/24)*r:.1f} {50+math.sin(a*math.pi/24)*r:.1f}' for a in range(48) for r in [(46 if a%4<2 else 37)])+'Z'
def kolo(p='#e6dcc4',c='#8c1c1c'): return f'<svg viewBox="0 0 100 100"><path d="{ZEB}" fill="{c}"/><circle cx="50" cy="50" r="25" fill="{p}"/><path d="M38 62V38H50Q61 38 61 47T50 56H45V62Z" fill="{c}"/><path d="M45 44V50H50Q54 50 54 47T50 44Z" fill="{p}"/></svg>'
def srodek(kl=''): return f'''<div class="k3"><div class="c3"><p><b>ARGISZTIHINILI.</b> Piece stały w mieście założonym około 774 roku p.n.e. przez władcę Urartu.</p>{ras(212,142,scena(),'margin:7px 0 4px',2.6)}<small>Tak mogło wyglądać miejsce wykopalisk. Rys. redakcja</small><p>{LEAD2}</p></div>
<div class="t3"><div class="has {kl}"><i>HASŁO DNIA</i>TWOJA PANIKA TO TYLKO SZUM NA ŁĄCZACH!</div><div class="ram"><b>PLAN DNIA</b>wykonano<strong>2 z 5</strong>zadań</div><div class="ram"><b>W NUMERZE</b><p>Piernik toruński z apteki</p><hr><p>Obca matematyka <u>1 zł</u></p></div></div></div>{stopka("s3")}'''
data='<span>ROK I • NR 363</span><span>WTOREK, 29 GRUDNIA 2026 R.</span><span>CENA 1 ZŁ</span>'
h1=lambda: f'''<div class="g g3 h1"><div class="m4 cz">PRZEGLĄD PORANNY</div><div class="d3">{data}</div><h2>PIECE SPRZED 2700 LAT ODKRYTE W ARMENII!</h2><div class="n3">Czy działała tam starożytna piekarnia?</div>{srodek()}</div>'''
h2=lambda: f'''<div class="g g3 h2"><div class="mh">{kolo()}<div><span>PRZEGLĄD</span><span>PORANNY</span></div></div><div class="pis">PISMO ZAŁOGI PLANERA ROBÓT LOKALNYCH</div><div class="d3">{data}</div><h2>PIECE SPRZED 2700 LAT ODKRYTE W ARMENII!</h2><div class="n3">Czy działała tam starożytna piekarnia?</div>{srodek("obr")}</div>'''
h3=lambda: f'''<div class="g g3 h3"><div class="pis">PISMO ZAŁOGI PLANERA ROBÓT LOKALNYCH</div><div class="m4 cz">PRZEGLĄD PORANNY</div><div class="d3">{data}</div><h2>Piece sprzed 2700 lat<br>odkryte w Armenii</h2><div class="n3">Czy działała tam starożytna piekarnia?</div>{srodek("czw")}</div>'''
CH='''.cz{color:#8c1c1c;transform:scaleX(.842)!important}.g3 .d3{border-top:3px double #1c1917}.h1 .m4,.h3 .m4{margin-top:0}
.mh{display:flex;align-items:center;gap:13px;margin:0 0 4px}.mh svg{width:84px;height:84px;flex:none}.mh div{color:#8c1c1c;font:400 42.5px/47px Abr}.mh span{display:block;white-space:nowrap}.mh span+span{letter-spacing:.6px}
.pis{font:500 11.500px/14px Oswald;letter-spacing:1.75px;text-align:center;padding:3px 0 6px;white-space:nowrap}.h2 .d3{border-top:3px solid #8c1c1c;border-bottom:1px solid #1c1917}
.has.obr{background:none;color:#8c1c1c;border:2px solid #8c1c1c}.has.obr i{color:#1c1917}.has.czw{background:#8c1c1c}.has.czw i{color:#f0cfc0}
.h3 .d3{border-top:2px solid #8c1c1c;border-bottom:2px solid #8c1c1c}.h3 h2{font:700 30px/33px Old;text-align:center;margin:11px 0 4px;letter-spacing:0}.h3 .n3{font:italic 400 15px/19px Old;text-align:center}'''
L=[('H1','Sam czerwony tytuł','jedna linia jak w G4, reszta z G3 bez zmian',h1),('H2','Z zębatką','tytuł w dwóch liniach, większy, hasło w czerwonej ramce',h2),('H3','Bliżej dziennika','także tytuł artykułu jak w G4, hasło na czerwonym polu',h3)]
if __name__=='__main__':
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CG}{CH}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1276px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{padding:14px 16px 20px;width:404px;box-sizing:border-box}}.ark2 .op{{min-height:34px;margin-bottom:10px}}</style>{DG}<div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>{f()}</div>' for k,n,o,f in L)+'</div>')
