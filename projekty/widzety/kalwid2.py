# KW1 i KW2 z CAŁYM obrazkiem (bez ucinania), liczba dnia pod spodem; KW3 bez zmian (kalwid.py)
from kalwid import *
CAL='0 0 370 220'
def kw1b(p,d,ev,noc=0):
    a,b=ev if isinstance(ev,tuple) else (ev,'')
    return f'<div class="x9kw x9k1 {"x9nc" if noc else ""}"><div class="x9lw">{ob(p,CAL,170,101)}</div><div class="y1p">{liczba(str(d.day),58,50)}<div><b>{DN[d.weekday()]}</b><span>{a}</span><span class="y1d">{b}</span></div></div><u></u></div>'
def kw2b(p,d,L,noc=0,off=60):
    a,b=slonce_(d,off=off); r=''.join(f'<p class="{k}"><i>{x}</i><span>{t}</span></p>' for x,t,k in L)
    return f'<div class="x9kw x9k2 y2 {"x9nc" if noc else ""}"><div class="y2l"><div class="x9lw">{ob(p,CAL,198,118)}</div><div class="y1p">{liczba(str(d.day),56,45)}<div><b>{DN[d.weekday()]}</b><span>{MSN[d.month-1].lower()} {d.year}</span></div></div></div><div class="x9pr">{r}<em>wschód <b>{a}</b></em><em>zachód <b>{b}</b></em></div><u></u></div>'
C2W='''.y1p{display:flex;align-items:center;gap:9px;border-top:3px solid #9a3f2b;padding:0 8px 0 7px;height:66px;box-sizing:border-box}.y1p>svg{flex:none}.y1p>div{min-width:0}.y1p b{display:block;font:600 15.500px/19px Oswald;color:#8c1c1c;white-space:nowrap}.y1p span{display:block;font:500 11.500px/14.500px Oswald;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1c1917}.y1p .y1d{font-weight:600}
.y2 .y2l{box-sizing:content-box!important;width:198px;flex:none;border-right:3px solid #9a3f2b}.y2 .x9lw{width:198px!important;border:0!important}.y2 .y1p{height:52px;padding-left:9px}.y2 .x9pr{padding:7px 11px 0}.y2 p{height:37px}.y2 p i{width:32px}.y2 p span{padding:0 5px;font-size:12.500px}.y2 em{font:500 12px/18px Oswald;justify-content:space-between}.y2 em:first-of-type{margin-top:7px}
.x9nc .y1p b{color:#c9694f}.x9nc .y1p span{color:#ddd5c9}.x9nc .y1p>svg{filter:brightness(.68) saturate(.92)}.x9nc.x9k2 em{color:#b9ad9a}.x9nc.x9k2 em b{color:#eadfcb}.x9nc.x9k2 p{border-color:#4a4540}.x9nc.x9k2 p i{color:#b9ad9a!important}.x9nc.x9k2 p{background:none!important}.x9nc.x9k2 .z span{background:#5f5a55;color:#f1ede6}.x9nc.x9k2 .s span{background:#6e5a34;color:#f0dfb8}
.sia{display:grid;grid-template-columns:repeat(2,max-content);gap:18px;padding:20px;width:max-content}.sia .x9kd{grid-row:auto!important;grid-column:auto!important}.dwa{display:grid;gap:4px 16px}.dwa.a{grid-template-columns:repeat(2,170px)}.dwa.b{grid-template-columns:repeat(2,350px)}.dwa .x9pod{margin:10px 0 4px}.sia .x9tel{grid-row:auto;grid-column:auto;align-self:center}'''
if __name__=='__main__':
    z=D_(2026,12,30); w=D_(2027,5,25); l=D_(2027,7,16); j=D_(2027,10,4)
    EZ=[('dziś','Dentysta','z'),('pt 1','Nowy Rok','s'),('wt 5','Zebranie','z')]
    a=[('zima',kw1b('Z',z,('1 wezwanie','Dentysta'))),('wiosna',kw1b('W',w,'brak wezwań')),('lato',kw1b('L',l,('2 wezwania','Urlop'))),('jesień, noc',kw1b('J',j,('1 wezwanie','Biblioteka'),1))]
    b=[('zima',kw2b('Z',z,EZ)),('wiosna',kw2b('W',w,[('śr 26','Dzień Matki','s'),('cz 27','Boże Ciało','s'),('wt 1','Dz. Dziecka','s')],off=120)),('lato',kw2b('L',l,[('dziś','Urlop','z'),('nd 18','Działka','z'),('wt 20','Mechanik','z')],off=120)),('jesień, noc',kw2b('J',j,[('dziś','Biblioteka','z'),('wt 12','Zebranie','z'),('pt 22','Fryzjer','z')],1,120))]
    sk=lambda X: ''.join(f'<div><div class="x9pod">{t}</div>{h}</div>' for t,h in X)
    IK=[('Telefon','M7 4l4 1 1 5-2.500 2a12 12 0 0 0 5 5l2-2.500 5 1 1 4c-1 2-3 2.500-5 2C11 20 5 13 5 8c0-2 1-3 2-4z'),('Wiadomości','M4 5h17v11H11l-4 4v-4H4z'),('Aparat','M4 8h4l2-3h5l2 3h4v11H4zM12.500 10a3.500 3.500 0 1 0 .01 0z'),('Mapy','M12.500 3a6 6 0 0 1 6 6c0 5-6 12-6 12s-6-7-6-12a6 6 0 0 1 6-6z')]
    ik='<div class="x9ik">'+''.join(f'<div><svg viewBox="0 0 25 25" width="30" height="30"><path d="{d}" fill="none" stroke="#2b2622" stroke-width="1.700" stroke-linejoin="round"/></svg><span>{t}</span></div>' for t,d in IK)+'</div>'
    kd=lambda k,n,o,kl,X: f'<div class="x9kd sme"><div class="nag"><i>{k}</i>{n}</div><div class="x9opi" style="min-height:0;margin-bottom:2px;max-width:none">{o}</div><div class="dwa {kl}">{sk(X)}</div></div>'
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{STY}{CX}{CKW}{C2W}</style>{DEF}<div class="ark2 sia">'+kd('KW1','Dzisiaj','mały, cały obrazek','a',a)+kd('KW2','Najbliższe dni','średni, cały obrazek i trzy najbliższe wpisy','b',b)+'</div>')
