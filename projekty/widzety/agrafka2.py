# A1: agrafka na skos, metal bardziej realistyczny, stonowany, z lekką rdzą
import sys,base64; sys.path.insert(0,'/tmp')
from agrafka import CSSA
def drut(d,w): # przekrój drutu: ciemny brzeg, metal, wąski odblask u góry
    return f'<path d="{d}" stroke="#3f3931" stroke-width="{w}"/><path d="{d}" stroke="#857d71" stroke-width="{w*.78:.2f}"/><path d="{d}" stroke="#b3aa9b" stroke-width="{w*.42:.2f}" transform="translate(-.1 -.25)"/><path d="{d}" stroke="#e6dfd0" stroke-width="{w*.15:.2f}" transform="translate(-.15 -.5)" opacity=".85"/>'
def agr(rot=-13,x=46,y=11,k=1.04,a=18,b=49,w=128,h=160):
    gora='M9 1.700C22 .9 42 .8 55 1.500C59 1.700 62.500 2 65.500 2A4.300 4.300 0 0 1 69.800 6.300'; dol=f'M{b} 11.300C54 11.200 58 11.500 62 11.300C66 11 69.800 9.600 69.800 6.300A4.300 4.300 0 0 0 61.200 6.300A4.300 4.300 0 0 0 68.600 9.200'
    cap='M12.600 -1.900C9 -2.600 4.500 -2.500 1.500 -1.700C-1.600 -.8 -2.600 2 -2.600 6S-1.600 12.900 1.500 13.700C4.500 14.500 8 14.500 11 13.900C13.300 13.400 13.900 11.900 13.400 10.300C12.900 8.800 11.200 8.300 10.300 7.100C9.500 6 9.700 4.900 10.900 4C12.500 2.900 14 2.200 14 .3C14 -1 13.600 -1.700 12.600 -1.900Z'
    return f'''<svg class="agr" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible;pointer-events:none;z-index:5"><defs>
<linearGradient id="ag-b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f8779"/><stop offset=".14" stop-color="#d3cbbb"/><stop offset=".3" stop-color="#a69d8e"/><stop offset=".62" stop-color="#7d7568"/><stop offset=".86" stop-color="#5f574c"/><stop offset="1" stop-color="#8a8173"/></linearGradient>
<filter id="ag-c" x="-20%" y="-60%" width="140%" height="240%"><feGaussianBlur stdDeviation="1"/></filter>
<filter id="ag-r" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".16" numOctaves="4" seed="6"/><feColorMatrix values="0 0 0 0 .47  0 0 0 0 .27  0 0 0 0 .14  5 0 0 0 -2.900" result="r"/><feComposite in="r" in2="SourceGraphic" operator="in"/></filter></defs>
<g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-34 -6)" fill="none" stroke-linecap="round" stroke-linejoin="round">
<ellipse cx="{a}" cy="12.500" rx="5.500" ry="3" fill="#8a4f24" opacity=".17"/><ellipse cx="{b}" cy="12.500" rx="5.500" ry="3" fill="#8a4f24" opacity=".17"/>
<g filter="url(#ag-c)" opacity=".34" transform="translate(1 2.200)"><path d="{gora}" stroke="#2a1c0c" stroke-width="2.400"/><path d="{dol}" stroke="#2a1c0c" stroke-width="2.200"/><path d="M10 11.300H{a}" stroke="#2a1c0c" stroke-width="2"/><path d="{cap}" fill="#2a1c0c"/></g>
{drut(f'M9 11.300H{a}',1.9)}{drut(dol,2.3)}{drut(gora,2.5)}
<path d="{cap}" fill="url(#ag-b)" stroke="#453e35" stroke-width=".7"/>
<path d="M11.800 -.9C8.500 -1.500 4.800 -1.400 2.200 -.7C-.3 0 -1.400 2.200 -1.500 5" stroke="#ece5d6" stroke-width=".6" opacity=".8"/><path d="M2.600 .8C1.300 3.800 1.300 8.300 2.600 11.400" stroke="#4a4238" stroke-width=".55" opacity=".55"/><path d="M3.200 .8C1.900 3.800 1.900 8.300 3.200 11.400" stroke="#e0d8c8" stroke-width=".4" opacity=".55"/><path d="M10.300 4.400C9 5.400 8.800 6.700 9.800 7.800" stroke="#39322a" stroke-width=".8" opacity=".6"/>
<g filter="url(#ag-r)" opacity=".7"><path d="{cap}" fill="#000"/><path d="{gora}" stroke="#000" stroke-width="2"/><path d="{dol}" stroke="#000" stroke-width="1.900"/></g>
<path d="M57 1.700C60 1.900 62.500 2 65 2.100M{b+1} 11.300H{b+4}M-1.300 9.500C-.6 12 .6 12.700 3 13.200" stroke="#8f4e22" stroke-width="1.200" opacity=".4"/>
<ellipse cx="{a+.3}" cy="11.300" rx="1.500" ry="1" fill="#2c2014" opacity=".8"/><ellipse cx="{b-.3}" cy="11.300" rx="1.500" ry="1" fill="#2c2014" opacity=".8"/></g></svg>'''
if __name__=='__main__':
    from nav import *
    from foto import osoba,DF
    with sync_playwright() as p:
        b=p.chromium.launch(); q=b.new_page(viewport={'width':200,'height':260},device_scale_factor=2)
        q.set_content(f'<body style="margin:0">{DF}<svg width="200" height="260" viewBox="0 0 200 260">{osoba(0,0,200,260)}</svg>'); im='data:image/png;base64,'+base64.b64encode(q.screenshot()).decode(); q.close()
        for noc in (0,1):
          for e in (0,1):
            pg=strona(b,viewport={'width':412,'height':900},device_scale_factor=5 if not noc else 2); wejdz(pg,noc=bool(noc)); pg.add_style_tag(content=CSSA)
            pg.evaluate('''([sv,e,im])=>{const r=document.getElementById('photo-placeholder').parentElement;r.classList.add('fo-r');r.insertAdjacentHTML('beforeend',sv);document.getElementById('quote-banner').textContent='"TWOJA PANIKA TO TYLKO NIEPOTRZEBNY SZUM NA ŁĄCZACH!"';if(e){const i=document.getElementById('user-photo');i.src=im;i.classList.remove('hidden');document.getElementById('photo-placeholder').classList.add('hidden')}else{document.getElementById('photo-placeholder').insertAdjacentHTML('afterbegin','<svg viewBox="-50 -40 100 90" style="width:78%;margin:0 auto 4px;display:block" fill="none" stroke="#4a433a" stroke-width="1.6" stroke-dasharray="3 2.5" opacity=".5"><path d="M-17 -8C-17 -27 17 -27 17 -8C17 8 8 17 0 17S-17 8 -17 -8ZM-36 44C-34 26 -20 24 -9 20M36 44C34 26 20 24 9 20"/></svg>')}}''',[agr(),e,im])
            pg.wait_for_timeout(400); pg.screenshot(path=f'am_{noc}{e}.png',clip={'x':8,'y':66,'width':396,'height':412})
            if not noc and e: pg.screenshot(path='am_z.png',clip={'x':130,'y':160,'width':150,'height':75})
    from przep import CSS,CSSB,C2
    k=lambda t,f:f'<div class="fon sme m5x"><div class="st" style="margin-top:0">{t}</div><img src="{f}" width="396" style="display:block"></div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(2,420px);gap:16px;padding:16px;width:888px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 14px}}.sz{{grid-column:1/3}}</style><div class="ark2">{k("Przed dodaniem zdjęcia","am_00.png")}{k("Po dodaniu zdjęcia","am_01.png")}<div class="fon sme m5x sz"><div class="st" style="margin-top:0">Zbliżenie agrafki</div><img src="am_z.png" width="832" style="display:block"></div></div>')
