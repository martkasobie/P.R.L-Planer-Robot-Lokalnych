# Kartka zaopatrzenia: 5 kolorystyk, rysunek bez zmian
import sys; sys.path.insert(0,'/tmp')
# papier, druk, pole środkowe, zdobyty odcinek: tło/napis, pusty odcinek: kolor, litera R, brzeg
K={
'C1':('Miodowa','ciepły, ciemniejszy papier i ciemnobordowy druk',dict(p='#d3a85f',i='#5a1a12',s='#ecd6a4',z='#5a1a12',n='#f3e2ba',e='#8a5f2c',r='rgba(90,26,18,.2)',b='#6d3a18')),
'C2':('Oliwkowa','wojskowa zieleń, ciemnozielony druk, czerwony środek',dict(p='#a5a878',i='#2f3219',s='#dcd9b6',z='#3f4423',n='#eeead0',e='#6d7145',r='rgba(140,28,28,.2)',b='#3f4423',h='#8c1c1c')),
'C3':('Biało-czerwona','jasny papier, czerwony brzeg i czerwone zdobyte odcinki',dict(p='#f8f2e3',i='#8c1c1c',s='#fffaf0',z='#8c1c1c',n='#f8efd9',e='#94897a',r='rgba(120,84,36,.2)',b='#8c1c1c',w=3)),
'C4':('Ceglana','papier w kolorze cegły, kremowy druk, jasny środek',dict(p='#a34e30',i='#f4e4c4',s='#f1e3c6',z='#f1e3c6',n='#7c2a18',e='#e0a482',r='rgba(140,28,28,.18)',b='#6a2614',h='#7c2416',d=1)),
'C5':('Grafitowa','ciemna kartka, kremowy druk i czerwony środek',dict(p='#3a342f',i='#e9dcc0',s='#8c1c1c',z='#e9dcc0',n='#2b2622',e='#94897a',r='rgba(255,240,210,.16)',b='#1c1917',h='#f6ecd2',d=1)),
}
def barwy(c):
    h=c.get('h',c['i']); ciemny=c.get('d')
    o=f'''.kz-ticket{{--kz-ink:{c['i']}!important;background-color:{c['p']}!important;border:{c.get('w',1.5)}px solid {c['b']}!important;box-shadow:3px 5px 9px rgba(45,28,10,.42),2px 3px 0 rgba(45,28,10,.25)!important}}
.kz-cp{{border-color:{c['e']}!important}}.kz-cp.kz-used{{border-color:transparent!important}}
.kz-cp:not(.kz-empty):not(.kz-used) .kz-cp-in{{background:{c['z']};color:{c['n']};border-color:{c['z']};outline:1px solid {c['n']};outline-offset:-4px}}
.kz-cp.kz-empty .kz-cp-in{{opacity:1!important;color:{c['e']};border-color:{c['e']}}}
.kz-center{{background:{c['s']}!important;border-color:{h}!important;color:{h}}}.kz-center::before{{color:{c['r']}!important}}.kz-c-line{{border-color:{h}!important}}'''
    if ciemny: o+='.kz-zuz .ziarno{opacity:.8}.kz-zuz .zg-v,.kz-zuz .zg-h{opacity:.45}.kz-zuz .wlokna{opacity:.8}'
    if c['s']=='#8c1c1c': o+='.kz-c-line{color:#fbf3e0!important}'
    return o
if __name__=='__main__':
    from nav import *
    from przep import CSS,CSSB,C2
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,c in [('0','')]+[(k,barwy(v[2])) for k,v in K.items()]:
          for noc in (0,1):
            pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg,noc=bool(noc))
            pg.evaluate("(()=>{for(const b of document.querySelectorAll('button,a')) if(/Kartka zaopatrzenia/.test(b.textContent)){b.click();return}})()"); pg.wait_for_timeout(700)
            pg.evaluate("()=>{document.querySelectorAll('.kz-cp').forEach((e,i)=>{e.classList.toggle('kz-empty',i>6);e.classList.toggle('kz-used',i<2)});document.getElementById('kartki-balance').textContent='5';document.getElementById('kartki-today').textContent='Dziś: zostały 2 zadania do odcinka.'}")
            if c: pg.add_style_tag(content=c)
            pg.wait_for_timeout(500); r=pg.evaluate("(()=>{const r=document.querySelector('.kz-ticket').getBoundingClientRect();return [r.y+scrollY,r.height]})()")
            pg.screenshot(path=f'ka_{k}_{noc}.png',clip={'x':9,'y':r[0]-10,'width':394,'height':r[1]+(92 if not noc else 24)})
            if pg.errs: print(k,pg.errs)
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(3,420px);gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:start}}.ark2 .fon{{padding:14px 12px 18px}}.ark2 .op{{min-height:34px}}</style><div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["W dzień","W nocy"][z]}</div><img src="ka_{k}_{z}.png" width="396" style="display:block">' for z in (0,1))+'</div>' for k,n,o in [('0','Jak jest teraz','beżowa kartka na beżowej stronie')]+[(k,v[0],v[1]) for k,v in K.items()])+'</div>')
