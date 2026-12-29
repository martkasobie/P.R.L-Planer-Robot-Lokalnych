# Plan nawyków bez kratek: minutnik po dojściu do końca sam zalicza nawyk; 3 kolory kwadracików
import sys; sys.path.insert(0,'/tmp')
from nawyk import B,N,dod
from nawyk2 import B2
from nawyk3 import W,c4,guz,op
def widok(e): # 0 gotowy, 1 liczy, 2 czas minął: Spacer zaliczony, następny nawyk czeka
    zr={0:'07:52'}; akt=1
    if e==2: zr[1]='16:35'; akt=2
    li=''.join(f'<div class="r {"ok" if i in zr else "akt" if i==akt else ""}{" sw" if e==2 and i==1 else ""}"><span>{n["g"] or "—"}</span><b>{n["r"]}</b><small>{"wykonane "+zr[i] if i in zr else "trwa" if e==1 and i==akt else str(n["c"])+" min"}</small></div>' for i,n in enumerate(N))
    return f'<div class="ng"><b>Plan nawyków</b><span>{len(zr)} z 4 na dziś</span></div><div class="ps">{c4("24","55") if e==1 else c4("30","00")}{op.format("zostało z 30 min" if e==1 else "gotowy, 30 min").replace("Spacer",N[akt]["r"])}{guz(e==1)}</div><div class="ls">{li}</div>'+dod
W4='''.PN .ls .r{height:38px}.PN .ls .r small{font-size:12px;flex:none}.PN .ls .r.ok small{font-weight:700;color:#1c1917}.PN .ls .r.akt small{color:#8c1c1c;font-weight:700}.PN .ls .r.sw{background:#dfe0c0}.PN .op3 b{font-size:15.5px}.PN .ps{gap:9px}.PN .gz{width:84px}'''
S={
'V1':('Miodowe','miodowe minuty, ciemnobordowe sekundy','.PN .cy i{background:#d9ad62;color:#2a160c}.PN .cy i.s{background:#5a1a12;color:#f3e2ba}'),
'V2':('Czerwone','kolor ramki całego wniosku o nawyk','.PN .cy i{background:#8c1c1c;color:#fbf3e0}.PN .cy i.s{background:#fbf8ef;color:#8c1c1c;border:2px solid #8c1c1c}'),
'V3':('Czarne','kolor ramki pola „np. po obiedzie”','.PN .cy i{background:#1c1917;color:#f6ecd8}.PN .cy i.s{background:#fbf8ef;color:#1c1917;border:2px solid #1c1917}'),
}
if __name__=='__main__':
    from pn import przyg
    from nav import *
    from przep import CSS as CS,CSSB,C2
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,v in S.items():
          for e in (0,1,2):
            pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg); przyg(pg)
            pg.add_style_tag(content=B+B2+W+W4+v[2]); pg.evaluate("h=>{document.getElementById('dysc-plan').innerHTML='<div class=\"PN\">'+h+'</div>'}",widok(e))
            pg.wait_for_timeout(400); r=pg.evaluate("(()=>{const r=document.getElementById('dysc-plan').firstElementChild.getBoundingClientRect();return [r.y+scrollY,r.height]})()")
            pg.screenshot(path=f'nd_{k}_{e}.png',clip={'x':9,'y':r[0]-8,'width':394,'height':r[1]+16},full_page=True)
    kaf=lambda k,n,o,s: f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{t}</div><img src="nd_{k}_{e}.png" width="396" style="display:block">' for e,t in s)+'</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 18px}}.ark2 .op{{min-height:18px}}</style><div class="ark2">'+''.join(kaf(k,v[0],v[1],((0,'1. Gotowy do startu'),(1,'2. Minutnik liczy'),(2,'3. Czas minął: Spacer sam się zaliczył'))) for k,v in S.items())+'</div>')
