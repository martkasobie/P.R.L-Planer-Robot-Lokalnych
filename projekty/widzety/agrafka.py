# Okienko Fotografia: zwykłe zdjęcie na płaskiej agrafce, podgląd w prawdziwej stronie Dziś
import sys,base64; sys.path.insert(0,'/tmp')
def agr(rot,x,y,k=1.0,a=17,b=50,w=128,h=160):
    M,C,R='#a0978a','#5b5348','#9a5a2e'
    return f'''<svg class="agr" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible;pointer-events:none;z-index:5"><g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-34 -6)" fill="none" stroke-linecap="round" stroke-linejoin="round">
<ellipse cx="{a}" cy="12" rx="5" ry="3" fill="{R}" opacity=".16"/><ellipse cx="{b}" cy="12" rx="5" ry="3" fill="{R}" opacity=".16"/>
<path d="M10 2.800H58M10 12.300H{a}M{b} 12.300H60" stroke="#3a2a16" stroke-width="2" opacity=".14"/>
<path d="M8 1.500H58C66 1.500 69 4 69 7A4.200 4.200 0 1 1 64.800 2.800" stroke="{C}" stroke-width="2.700"/><path d="M8 11H{a}M{b} 11H62" stroke="{C}" stroke-width="2.400"/>
<path d="M8 1.500H58C66 1.500 69 4 69 7A4.200 4.200 0 1 1 64.800 2.800" stroke="{M}" stroke-width="1.500"/><path d="M8 11H{a}M{b} 11H62" stroke="{M}" stroke-width="1.200"/>
<path d="M27 1.500H34M37 1.500H39M57 1.500C63 1.500 66 2.800 68 4.800M{b+3} 11H{b+7}" stroke="{R}" stroke-width="1.500" opacity=".8"/>
<path d="M12 -1.500H3Q-2 -1.500 -2 6T3 13.500H10Q13 13.500 13 10.500T9.500 7.500Q8 6 9.500 4.500T13 1.500T12 -1.500Z" fill="{M}" stroke="{C}" stroke-width=".9"/><path d="M-1.500 8Q-.5 13 4 13H9Q6 11.500 5 9.500T-1.500 8ZM8 -1L12 -.8 11 1.500 8.500 1Z" fill="{R}" opacity=".5"/>
<circle cx="{a}" cy="11" r="1.100" fill="#3a2a16" opacity=".75"/><circle cx="{b}" cy="11" r="1.100" fill="#3a2a16" opacity=".75"/></g></svg>'''
W={'A1':('Na skos','jak w S4, u góry z lewej',agr(-13,46,10,1.02)),'A2':('Prosto','na środku, równo z brzegiem',agr(-2,64,9,1.0)),'A3':('Mała, w rogu','najmniej widoczna, w prawym rogu',agr(28,101,14,.78))}
CSSA='''.fo-r{background:#ece3cf!important;border:1px solid #9a8c72!important;padding:7px;box-shadow:0 1px 3px rgba(50,35,15,.35)!important;overflow:visible!important}.fo-r>img{border-radius:0}.fo-r #photo-placeholder{width:100%;height:100%;background:#d3c8b2;display:flex;flex-direction:column;justify-content:flex-end;opacity:1!important;color:#4a433a;padding:0 0 10px}.fo-r #photo-placeholder.hidden{display:none}.wire-clip-container{display:none!important}
.fo-r::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(60px 40px at 92% 96%,rgba(120,80,35,.16),transparent),radial-gradient(40px 50px at 4% 60%,rgba(120,80,35,.12),transparent)}'''
if __name__=='__main__':
    from nav import *
    from PIL import Image,ImageDraw
    from foto import osoba,DF; from mech import DM
    with sync_playwright() as p:
        b=p.chromium.launch(); q=b.new_page(viewport={'width':200,'height':260},device_scale_factor=2)
        q.set_content(f'<body style="margin:0">{DF}<svg width="200" height="260" viewBox="0 0 200 260">{osoba(0,0,200,260)}</svg>'); im='data:image/png;base64,'+base64.b64encode(q.screenshot()).decode(); q.close()
        for k,(n,o,sv) in W.items():
            for e in (0,1):
                pg=strona(b,viewport={'width':412,'height':900},device_scale_factor=2); wejdz(pg)
                pg.add_style_tag(content=CSSA)
                pg.evaluate('''([sv,e,im])=>{const r=document.getElementById('photo-placeholder').parentElement;r.classList.add('fo-r');r.insertAdjacentHTML('beforeend',sv);const q=document.getElementById('quote-banner');q.textContent='"TWOJA PANIKA TO TYLKO NIEPOTRZEBNY SZUM NA ŁĄCZACH!"';if(e){const i=document.getElementById('user-photo');i.src=im;i.classList.remove('hidden');document.getElementById('photo-placeholder').classList.add('hidden')}else{document.getElementById('photo-placeholder').insertAdjacentHTML('afterbegin','<svg viewBox="-50 -40 100 90" style="width:78%;margin:0 auto 4px;display:block" fill="none" stroke="#4a433a" stroke-width="1.6" stroke-dasharray="3 2.5" opacity=".5"><path d="M-17 -8C-17 -27 17 -27 17 -8C17 8 8 17 0 17S-17 8 -17 -8ZM-36 44C-34 26 -20 24 -9 20M36 44C34 26 20 24 9 20"/></svg>')}}''',[sv,e,im])
                pg.wait_for_timeout(400); pg.screenshot(path=f'ag_{k}_{e}.png',clip={'x':8,'y':66,'width':396,'height':412}); print(k,e,pg.errs)
    kaf=''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Przed dodaniem zdjęcia","Po dodaniu zdjęcia"][e]}</div><img src="ag_{k}_{e}.png" width="396" style="display:block">' for e in (0,1))+'</div>' for k,(n,o,_) in W.items())
    from przep import CSS,CSSB,C2
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(3,420px);gap:16px;padding:16px;width:1324px;box-sizing:border-box}}.ark2 .fon{{padding:14px 12px 18px}}</style><div class="ark2">{kaf}</div>')
