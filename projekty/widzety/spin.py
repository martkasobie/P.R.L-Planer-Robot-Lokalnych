# Fotografia: spinacz jak w oryginale, mniejszy, z lewej; oba łuki stykają się z górną krawędzią zdjęcia
import sys,base64; sys.path.insert(0,'/tmp')
from agrafka3 import CSSJ
def spin(kontur=False,cx=31,r=14,ri=7.5,s=3,noga=5,dl=29,kol='#59534b'):
    g=f'M{cx-r} 0V{-noga}A{r} {r} 0 0 1 {cx+r} {-noga}V0'; d=f'M{cx-ri} 0V{dl}A{ri} {ri} 0 0 0 {cx+ri} {dl}V0'
    if kontur: w=lambda p:f'<path d="{p}" stroke="#2f2922" stroke-width="{s+1}"/><path d="{p}" stroke="#a39b8d" stroke-width="{s-.9}"/>'
    else: w=lambda p:f'<path d="{p}" stroke="{kol}" stroke-width="{s}"/>'
    kr=f'<path d="M{cx-ri-s/2-.5} 0H{cx-ri+s/2+.5}M{cx+ri-s/2-.5} 0H{cx+ri+s/2+.5}M{cx-r-s/2-.5} 0H{cx-r+s/2+.5}M{cx+r-s/2-.5} 0H{cx+r+s/2+.5}" stroke="#2f2922" stroke-width=".9"/>' if kontur else ''
    return f'<svg class="spi" viewBox="0 0 128 160" style="position:absolute;left:-1px;top:-1px;width:128px;height:160px;overflow:visible;pointer-events:none;z-index:5" fill="none"><path d="{d}" stroke="#2a1c0c" stroke-width="{s}" opacity=".2" transform="translate(1.2 1.6)"/>{w(g)}{w(d)}{kr}</svg>'
if __name__=='__main__':
    from nav import *
    from foto import osoba,DF
    from przep import CSS,CSSB,C2
    with sync_playwright() as p:
        b=p.chromium.launch(); q=b.new_page(viewport={'width':200,'height':260},device_scale_factor=2)
        q.set_content(f'<body style="margin:0">{DF}<svg width="200" height="260" viewBox="0 0 200 260">{osoba(0,0,200,260)}</svg>'); im='data:image/png;base64,'+base64.b64encode(q.screenshot()).decode(); q.close()
        for n,sv in (('0',None),('1',spin()),('2',spin(True))):
          for e in (0,1):
            pg=strona(b,viewport={'width':412,'height':900},device_scale_factor=3); wejdz(pg)
            if sv: pg.add_style_tag(content=CSSJ)
            pg.evaluate('''([sv,e,im])=>{const r=document.getElementById('photo-placeholder').parentElement;if(sv){r.classList.add('fo-r');r.insertAdjacentHTML('beforeend',sv)}document.getElementById('quote-banner').textContent='"TWOJA PANIKA TO TYLKO NIEPOTRZEBNY SZUM NA ŁĄCZACH!"';if(e){const i=document.getElementById('user-photo');i.src=im;i.classList.remove('hidden');document.getElementById('photo-placeholder').classList.add('hidden')}}''',[sv,e,im])
            pg.wait_for_timeout(400); pg.screenshot(path=f'as_{n}{e}.png',clip={'x':60,'y':140,'width':292,'height':224})
    k=lambda i,t,o,n:f'<div class="fon sme m5x"><div class="nag"><i>{i}</i>{t}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Przed dodaniem zdjęcia","Po dodaniu zdjęcia"][e]}</div><img src="as_{n}{e}.png" width="396" style="display:block">' for e in (0,1))+'</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(3,420px);gap:16px;padding:16px;width:1324px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 18px}}</style><div class="ark2">{k("0","Jak jest teraz","duży spinacz na środku",0)}{k("Z1","Mniejszy, z lewej","oba łuki kończą się na krawędzi zdjęcia",1)}{k("Z2","To samo z konturem","jaśniejszy środek i ciemny obrys",2)}</div>')
