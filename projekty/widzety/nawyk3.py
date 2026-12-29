# Plan nawyków: 5 małych, prostych minutników (jeden pasek) + zwykła lista
import sys; sys.path.insert(0,'/tmp')
from nawyk import B,N,nag,dod,kw
from nawyk2 import B2,tr,kv
def lista(): return '<div class="ls">'+''.join(f'<div class="r {"ok" if i==0 else "akt" if i==1 else ""}"><span>{n["g"] or "—"}</span><b>{n["r"]}</b>{kw(n if n["st"]=="ok" else dict(st=""))}</div>' for i,n in enumerate(N))+'</div>'
def guz(e): return f'<button class="gz{" st" if e else ""}">{kv+"STOP" if e else tr+"START"}</button>'
op='<div class="op3"><b>Spacer</b><small>{}</small></div>'
def pas(cyf): return lambda e: f'<div class="ps{" li" if e else ""}">{cyf("24","55") if e else cyf("30","00")}{op.format("zostało z 30 min" if e else "gotowy, 30 min")}{guz(e)}</div>'+lista()
c4=lambda m,s: '<div class="cy">'+''.join(f'<i>{c}</i>' for c in m)+'<u>:</u>'+''.join(f'<i class="s">{c}</i>' for c in s)+'</div>'
c2=lambda m,s: f'<div class="cy"><i>{m}</i><i class="s">{s}</i></div>'
c0=lambda m,s: f'<div class="cy">{m}:{s}</div>'
def r5(e): return f'<div class="ps{" li" if e else ""}">{op.format("w toku" if e else "naciśnij, żeby zacząć")}<button class="gz jd{" st" if e else ""}">{(kv if e else tr)}{"24:55" if e else "30:00"}</button></div>'+lista()
W='''.PN .ps{display:flex;align-items:center;gap:11px;padding:1px 0 10px}.PN .op3{flex:1;min-width:0}.PN .op3 b{display:block;font:500 16px/20px Oswald;letter-spacing:.3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.PN .op3 small{font-size:11.5px}
.PN .gz{display:flex;align-items:center;justify-content:center;gap:7px;width:88px;height:42px;flex:none;border-radius:3px;font:500 14px Oswald!important;letter-spacing:1px;background:#1c1917!important;color:#f6ecd8!important}.PN .gz svg{width:12px;height:12px}.PN .gz.st{background:#8c1c1c!important}
.PN .cy{display:flex;align-items:center;gap:3px;flex:none}.PN .cy i{font:700 21px "Courier Prime",monospace;font-style:normal!important;width:24px;height:34px;display:flex;align-items:center;justify-content:center;border-radius:2px;padding-top:2px;box-sizing:border-box}.PN .cy u{text-decoration:none!important;color:inherit!important;font:700 18px "Courier Prime"}
.PN .ls{border-top:1px solid #a89f88}.PN .ls .r{height:36px;border-bottom:1px solid #d6cbb4;padding:0 6px 0 5px}.PN .ls .r b{flex:1}.PN .ls .r span{width:44px}.PN .ls .r.akt{background:#e9ddc2}
'''
S={
'R1':('Miodowe kwadraciki','ciepły miód i ciemny bordo, jak nowa kartka zaopatrzenia',pas(c4),'.PN .cy i{background:#d9ad62;color:#2a160c}.PN .cy i.s{background:#5a1a12;color:#f3e2ba}'),
'R2':('Oliwkowe kwadraciki','spokojna zieleń, minuty ciemne, sekundy jasne',pas(c4),'.PN .cy i{background:#4c5329;color:#f1ecd2}.PN .cy i.s{background:#c3c598;color:#2a2e16}.PN .gz{background:#4c5329!important}'),
'R3':('Dwa kwadraciki','tylko dwa pola: minuty i sekundy',pas(c2),'.PN .cy{gap:4px}.PN .cy i{width:42px;height:42px;font:700 23px Oswald;background:#1c1917;color:#f6ecd8;border-radius:3px;padding:0}.PN .cy i.s{background:#fbf8ef;color:#1c1917;border:1.5px solid #1c1917}'),
'R4':('Same cyfry','bez kwadracików, cyfry z maszyny i cienka kreska postępu',pas(c0),'.PN .cy{font:700 30px/34px "Courier Prime",monospace;letter-spacing:-1px}.PN .ps{position:relative}.PN .ps:after{content:"";position:absolute;left:0;bottom:0;height:3px;width:0;background:#8c1c1c}.PN .ps.li:after{width:17%}.PN .li .cy{color:#8c1c1c}.PN .gz{background:none!important;border:1.5px solid #1c1917!important;color:#1c1917!important}.PN .gz.st{background:none!important;border-color:#8c1c1c!important;color:#8c1c1c!important}'),
'R5':('Czas na przycisku','jeden guzik: stukasz i rusza, stukasz i staje',r5,'.PN .gz.jd{width:124px;height:44px;font:700 20px "Courier Prime",monospace!important;letter-spacing:0;padding-top:2px!important}.PN .gz.jd svg{margin-top:-3px}'),
}
if __name__=='__main__':
    from pn import przyg
    from nav import *
    from przep import CSS as CS,CSSB,C2
    wys={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,v in S.items():
          for e in (0,1):
            pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg); przyg(pg)
            pg.add_style_tag(content=B+B2+W+v[3]); pg.evaluate("h=>{document.getElementById('dysc-plan').innerHTML='<div class=\"PN\">'+h+'</div>'}",nag()+v[2](e)+dod)
            pg.wait_for_timeout(400); r=pg.evaluate("(()=>{const r=document.getElementById('dysc-plan').firstElementChild.getBoundingClientRect();return [r.y+scrollY,r.height]})()"); wys[k+str(e)]=round(r[1])
            pg.screenshot(path=f'nc_{k}_{e}.png',clip={'x':9,'y':r[0]-8,'width':394,'height':r[1]+16},full_page=True)
    print(wys)
    kaf=lambda k,n,o,s: f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{t}</div><img src="nc_{k}_{e}.png" width="396" style="display:block">' for e,t in s)+'</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 18px}}.ark2 .op{{min-height:34px}}</style><div class="ark2">'+''.join(kaf(k,v[0],v[1],((0,'Gotowy do startu'),(1,'Minutnik liczy'))) for k,v in S.items())+'</div>')
