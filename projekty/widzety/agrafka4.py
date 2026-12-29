# Fotografia: jednokolorowa kartka jak w oryginale, trochę jaśniejsza; J1 agrafka metalowa, J2 agrafka w jednym kolorze
import sys,re,base64; sys.path.insert(0,'/tmp')
import agrafka2
KOL='#e3dbce'
CSSJ=f'''.fo-r{{background:{KOL}!important;border:1px solid #857c6e!important;box-shadow:0 2px 4px rgba(50,35,15,.28)!important;overflow:visible!important}}.wire-clip-container{{display:none!important}}.fo-r #photo-placeholder{{color:#3a342c;opacity:.75}}'''
def plaska(k='#a39b8d',o='#2f2922'):
    s=agrafka2.agr(); cap=re.search(r"cap='([^']+)'",open('agrafka2.py').read())[1]; a,b=18,49
    gora=re.search(r"gora='([^']+)'",open('agrafka2.py').read())[1]; dol=re.search(r"dol=f'([^']+)'",open('agrafka2.py').read())[1].replace('{b}',str(b))
    return f'''<svg class="agr" viewBox="0 0 128 160" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible;pointer-events:none;z-index:5"><g transform="translate(46 11) rotate(-13) scale(1.04) translate(-34 -6)" fill="none" stroke-linecap="round" stroke-linejoin="round"><g opacity=".18" transform="translate(.8 1.600)" stroke="#2a1c0c" stroke-width="2.200"><path d="{gora}"/><path d="{dol}"/><path d="{cap}" fill="#2a1c0c" stroke="none"/></g><g stroke="{o}"><path d="M9 11.300H{a}" stroke-width="3"/><path d="{dol}" stroke-width="3.400"/></g><g stroke="{k}"><path d="M9 11.300H{a-.6}" stroke-width="1.400"/><path d="{dol}" stroke-width="1.700"/></g><path d="{gora}" stroke="{o}" stroke-width="3.500"/><path d="{gora}" stroke="{k}" stroke-width="1.800"/><path d="{dol}" stroke="{k}" stroke-width="1.700" stroke-dasharray="0 14.500 6 99"/><g><path d="{cap}" fill="{k}" stroke="{o}" stroke-width="1"/><path d="M2.800 1.200C1.500 4 1.500 8 2.800 11" stroke="{o}" stroke-width=".7" opacity=".7"/></g></g></svg>'''
if __name__=='__main__':
    from nav import *
    from foto import osoba,DF
    from przep import CSS,CSSB,C2
    with sync_playwright() as p:
        b=p.chromium.launch(); q=b.new_page(viewport={'width':200,'height':260},device_scale_factor=2)
        q.set_content(f'<body style="margin:0">{DF}<svg width="200" height="260" viewBox="0 0 200 260">{osoba(0,0,200,260)}</svg>'); im='data:image/png;base64,'+base64.b64encode(q.screenshot()).decode(); q.close()
        for n,sv in (('2',plaska()),):
          for e in (0,1):
            pg=strona(b,viewport={'width':412,'height':900},device_scale_factor=5); wejdz(pg)
            if sv: pg.add_style_tag(content=CSSJ)
            pg.evaluate('''([sv,e,im])=>{const r=document.getElementById('photo-placeholder').parentElement;if(sv){r.classList.add('fo-r');r.insertAdjacentHTML('beforeend',sv)}document.getElementById('quote-banner').textContent='"TWOJA PANIKA TO TYLKO NIEPOTRZEBNY SZUM NA ŁĄCZACH!"';if(e){const i=document.getElementById('user-photo');i.src=im;i.classList.remove('hidden');document.getElementById('photo-placeholder').classList.add('hidden')}}''',[sv,e,im])
            pg.wait_for_timeout(400); pg.screenshot(path=f'aj_{n}{e}.png',clip={'x':60,'y':140,'width':292,'height':224})
            if e: pg.screenshot(path='aj_z.png',clip={'x':130,'y':160,'width':150,'height':60})
    k=lambda t,f:f'<div class="fon sme m5x"><div class="st" style="margin-top:0">{t}</div><img src="{f}" width="396" style="display:block"></div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(2,420px);gap:16px;padding:16px;width:888px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 14px}}.sz{{grid-column:1/3}}</style><div class="ark2">{k("Przed dodaniem zdjęcia","aj_20.png")}{k("Po dodaniu zdjęcia","aj_21.png")}<div class="fon sme m5x sz"><div class="st" style="margin-top:0">Zbliżenie agrafki</div><img src="aj_z.png" width="832" style="display:block"></div></div>')
