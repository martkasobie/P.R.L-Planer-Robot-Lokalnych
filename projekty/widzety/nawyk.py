# Dyscyplina, Plan nawyków: 5 zwartych układów; e=0 zwykły widok (Spacer w toku), e=1 po stuknięciu w „Czytam książkę”
import sys; sys.path.insert(0,'/tmp')
D=['Pn','Wt','Śr','Cz','Pt','So','Nd']
N=[dict(g='07:30',k='po śniadaniu',r='Nauka',d='01234',c=45,m=15,st='ok',o='07:52',w='01'),dict(g='16:00',k='po obiedzie',r='Spacer',d='0123456',c=30,m=10,st='licz',w='0'),dict(g='21:00',k='przed snem',r='Czytam książkę',d='0123456',c=30,m=10,st='',w='0'),dict(g='',k='w wolnej chwili',r='Rozciąganie',d='135',c=15,m=5,st='',w='')]
dni=lambda n:'codziennie' if len(n['d'])==7 else 'pn–pt' if n['d']=='01234' else ', '.join(D[int(x)].lower() for x in n['d'])
PL='<button class="ik pl" aria-label="Minutnik"><svg viewBox="0 0 20 20"><path d="M6 3.500L16.500 10L6 16.500Z" fill="currentColor"/></svg></button>'
SQ='<button class="ik st" aria-label="Stop"><svg viewBox="0 0 20 20"><path d="M5 5H15V15H5Z" fill="currentColor"/></svg></button>'
def kw(n): return f'<button class="kw{" ok" if n["st"]=="ok" else ""}" aria-label="Wykonano">'+('<svg viewBox="0 0 24 24"><path d="M4 13C7 15 8.500 17.500 10 20.500C12.500 13 16 7 21.500 2.500" fill="none" stroke="currentColor" stroke-width="3.200" stroke-linecap="round"/></svg>' if n['st']=='ok' else '')+'</button>'
def akc(n): return '' if n['st']=='ok' else SQ if n['st']=='licz' else PL
beb='<span class="mb"><b>0</b><b>5</b><i>:</i><b class="r">0</b><b class="r">5</b></span>'
szcz=lambda n:f'<div class="szc"><span>{dni(n)} • {n["c"]} min, w zły dzień {n["m"]} • budzik {n["g"]}</span><span class="zm"><button>Zmień</button><button>Usuń</button></span></div>'
nag=lambda t='1 z 4 na dziś':f'<div class="ng"><b>Plan nawyków</b><span>{t}</span></div>'
dod='<button class="nw">+ Nowy nawyk</button>'
opis=lambda n:f'wykonane o {n["o"]}, {n["c"]} min' if n['st']=='ok' else f'w toku, zostało 24:55' if n['st']=='licz' else f'{n["k"]} • {n["c"]} min'
# L1 lista jak w Czynie społecznym
def l1(e): return nag()+''.join(f'<div class="w {n["st"]}{" ot" if e and i==2 else ""}">{kw(n)}<div class="tx"><b>{n["r"]}</b><small>{opis(n)}</small></div>{beb if n["st"]=="licz" else f"<em>{n["g"]}</em>"}{akc(n)}</div>'+(szcz(n) if e and i==2 else '')+('<i class="pas"><i></i></i>' if n['st']=='licz' else '') for i,n in enumerate(N))+dod
# L2 grafik tygodnia
def l2(e):
    kr=lambda n,j:'<td class="'+('dz ' if j==1 else '')+('" ></td>' if str(j) not in n['d'] else 'pl">'+('<svg viewBox="0 0 20 20"><path d="M4 4L16 16M16 4L4 16" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>' if str(j) in n['w'] else '')+'</td>')
    o='<table><tr><th class="l">Nawyk</th>'+''.join(f'<th class="{"dz" if j==1 else ""}">{d}</th>' for j,d in enumerate(D))+'<th></th></tr>'
    for i,n in enumerate(N): o+=f'<tr class="{n["st"]}"><td class="l"><b>{n["r"]}</b><small>{n["g"] or "kiedy chcesz"} • {n["c"]}\'</small></td>'+''.join(kr(n,j) for j in range(7))+f'<td class="a">{akc(n) or kw(n)}</td></tr>'+(f'<tr class="s"><td colspan="9">{szcz(n)}</td></tr>' if e and i==2 else '')+(f'<tr class="s"><td colspan="9"><div class="lw">{beb}<span>zostało 24:55</span></div></td></tr>' if n['st']=='licz' else '')
    return nag()+o+'</table>'+dod
# L3 fiszki w kartotece
def l3(e):
    o=nag()+'<div class="fk">'
    for i,n in enumerate(N):
        akt=(i==1 and not e) or (e and i==2)
        o+=f'<div class="f f{i} {n["st"]}{" akt" if akt else ""}"><div class="zk"><em>{n["g"] or "wolne"}</em><b>{n["r"]}</b>{"<span class=pz>wykonane</span>" if n["st"]=="ok" else ("<span class=tk>w toku</span>" if n["st"]=="licz" and not akt else "")}</div>'
        if akt: o+=f'<div class="kf">{beb if n["st"]=="licz" else f"<span class=ops>{n["k"]}, {dni(n)}<br>{n["c"]} min, w zły dzień {n["m"]}</span>"}{"<span class=ops>zostało 24:55<br>z 30 min</span>" if n["st"]=="licz" else ""}<span class="pr">{"" if n["st"]=="licz" else "<button class=j>Minutnik</button>"}<button class="r">{"Stop" if n["st"]=="licz" else "Wykonano"}</button></span></div>'+('<div class="zmn"><button>Zmień</button><button>Usuń</button></div>' if e else '')
        o+='</div>'
    return o+'</div>'+dod
# L4 rozkład jazdy
def l4(e):
    o='<div class="rj"><div class="rn"><b>D</b><div>PLAN NAWYKÓW<small>rozkład na wtorek, 29 grudnia</small></div></div><div class="li">'
    for i,n in enumerate(N): 
        o+=f'<div class="p {n["st"]}"><em>{n["g"] or "—"}</em><i class="pk"></i><div class="tx"><b>{n["r"]}</b><small>{opis(n)}</small></div>{akc(n)}{kw(n)}</div>'
        if n['st']=='licz': o+=f'<div class="p w2"><em></em><i class="pk no"></i>{beb}<div class="pas"><i></i></div></div>'
        if e and i==2: o+=f'<div class="p w2"><em></em><i class="pk no"></i>{szcz(n)}</div>'
    return o+'</div></div>'+dod
# L5 bloczki po dwa
def l5(e):
    o=nag()+'<div class="kf5">'
    for i,n in enumerate(N): o+=f'<div class="b {n["st"]}{" ot" if e and i==2 else ""}"><div class="gr"><em>{n["g"] or "wolna chwila"}</em>{"<span>45 min</span>" if n["st"]=="ok" else f"<span>{n["c"]} min</span>"}</div><b>{n["r"]}</b><div class="dl">{beb if n["st"]=="licz" else ("<span class=pzt>WYKONANO</span>" if n["st"]=="ok" else f"<small>{n["k"] if n["g"] else dni(n)}</small>")}<span class="ak">{akc(n)}{kw(n) if n["st"]!="ok" else ""}</span></div></div>'+('' if not(e and i==3) else szcz(N[2]))
    return o+'</div>'+dod
B='''#dysc-plan{font-family:"Courier Prime",monospace;color:#1c1917}#dysc-plan button{cursor:pointer;font:inherit;color:inherit;background:none;border:0;padding:0}
.PN{margin-top:10px;background:#f4efe2;border:1px solid #a89f88;padding:8px 10px 10px}.PN .ng{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #1c1917;padding-bottom:3px}.PN .ng b{font:500 16px Oswald;letter-spacing:1px;text-transform:uppercase}.PN .ng span{font-size:12px;color:#8c1c1c;font-weight:700}
.PN .ik{width:34px;height:34px;flex:none;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1.5px solid #1c1917!important}.PN .ik svg{width:15px;height:15px}.PN .ik.st{background:#8c1c1c!important;color:#f4efe2!important;border-color:#8c1c1c!important}
.PN .kw{width:27px;height:27px;flex:none;border:2px solid #1c1917!important;background:#fbf8ef!important;display:flex;align-items:center;justify-content:center}.PN .kw svg{width:25px;height:25px;margin:-6px -4px 0 0;color:#8c1c1c}.PN .kw.ok{border-color:#8a7f6e!important}
.PN .mb{display:inline-flex;gap:1.5px;background:#1c1917;padding:2.5px;border-radius:2px;flex:none}.PN .mb b{width:15px;height:23px;background:#f4efe2;color:#1c1917;font:700 16px/23px "Courier Prime",monospace!important;text-align:center;box-shadow:inset 0 3px 3px rgba(0,0,0,.35),inset 0 -3px 3px rgba(0,0,0,.35)}.PN .mb b.r{background:#8c1c1c;color:#f1ebdd}.PN .mb i{color:#f1ebdd;font:700 14px/22px "Courier Prime";font-style:normal}
.PN .nw{display:block;width:100%;margin-top:9px;padding:9px!important;border:1.5px dashed #8a7f6e!important;font:500 13px Oswald!important;letter-spacing:.8px;text-transform:uppercase}
.PN small{display:block;font-size:11.5px;color:#5f564a;line-height:14px}.PN .szc{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:11.5px;line-height:15px}.PN .zm{display:flex;gap:12px;flex:none}.PN .zm button{text-decoration:underline;font-weight:700}
'''
S={
'L1':('Lista z kratkami','jak w Czynie społecznym: kratka, nazwa, godzina i strzałka',l1,'''.PN .w{display:flex;align-items:center;gap:10px;height:50px;border-bottom:1px solid #cfc5b0}.PN .tx{flex:1;min-width:0}.PN .tx b{display:block;font:500 16px/19px Oswald;letter-spacing:.3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.PN em{font-style:normal;font-weight:700;font-size:14px}.PN .w.ok .tx b{text-decoration:line-through;color:#8a7f6e}.PN .w.licz{border:0}.PN .pas{display:block;height:4px;background:#d8ceb9;margin:-3px 0 0}.PN .pas i{display:block;width:17%;height:100%;background:#8c1c1c}.PN .w.ot{border:0}.PN .szc{background:#e9e1cd;padding:9px 10px;margin:0 -2px}'''),
'L2':('Grafik tygodnia','jeden wiersz na nawyk, krzyżyki pokazują cały tydzień',l2,'''.PN table{width:100%;border-collapse:collapse}.PN th{font:500 11px Oswald;color:#5f564a;padding:6px 0 4px;width:25px;text-align:center}.PN th.l{width:auto;text-align:left}.PN th.dz{color:#8c1c1c;font-weight:700}.PN td{border-top:1px solid #cfc5b0;height:46px;padding:0;text-align:center;vertical-align:middle}.PN td.l{text-align:left;padding-right:4px}.PN td.l b{display:block;font:500 14.5px/18px Oswald}.PN td.l small{font-size:11px}.PN td.pl:before{content:"";display:inline-block;width:16px;height:16px;border:1.4px solid #8a7f6e;background:#fbf8ef;vertical-align:middle}.PN td.pl{position:relative}.PN td.pl svg{position:absolute;left:50%;top:50%;width:21px;height:21px;margin:-10.5px;color:#8c1c1c}.PN td.dz{background:#e9ddc2}.PN td.dz.pl:before{border-color:#1c1917;border-width:2px}.PN td.a{width:42px}.PN td.a>*{margin:0 0 0 auto}.PN tr.s td{border:0;height:auto}.PN .lw{display:flex;align-items:center;gap:10px;background:#3f3a36;color:#f1ebdd;font-size:12px;padding:5px 7px;margin-bottom:7px}.PN tr.s .szc{background:#e9e1cd;padding:8px 9px;margin-bottom:7px;text-align:left}.PN tr.ok td.l b{color:#8a7f6e;text-decoration:line-through}'''),
'L3':('Fiszki w kartotece','widać same zakładki, a otwarta jest tylko jedna',l3,'''.PN .fk{padding-top:8px}.PN .f{border:1px solid #9a8d74;border-radius:7px 7px 0 0;background:#efe5cc;margin-top:-5px;padding:0 11px 5px;box-shadow:0 -1px 2px rgba(60,40,15,.18);position:relative}.PN .f1{background:#e6d8b6}.PN .f2{background:#f0e8d4}.PN .f3{background:#dfd2b0;border-radius:7px 7px 2px 2px}.PN .zk{display:flex;align-items:center;gap:12px;height:36px}.PN .zk em{font-style:normal;font-weight:700;font-size:13.5px;width:46px;color:#8c1c1c}.PN .zk b{flex:1;font:500 15.5px Oswald;letter-spacing:.3px}.PN .f.ok .zk b{color:#8a7f6e;text-decoration:line-through}.PN .pz,.PN .tk{font:500 11px Oswald;letter-spacing:.6px;text-transform:uppercase;color:#5f564a}.PN .tk{color:#8c1c1c}.PN .f.akt{background:#fbf6e8;border-color:#8c1c1c;box-shadow:0 -1px 0 1px #8c1c1c;z-index:2;margin-bottom:8px;border-radius:7px 7px 2px 2px}.PN .f.akt+.f{border-radius:7px 7px 0 0}.PN .f3.f3{margin-bottom:0}.PN .kf{display:flex;align-items:center;gap:10px;border-top:1px solid #d9cdb2;padding:8px 0 6px}.PN .ops{font-size:11.5px;line-height:15px;flex:1}.PN .pr{display:flex;gap:6px}.PN .pr button{font:500 12px Oswald!important;letter-spacing:.6px;text-transform:uppercase;padding:9px 10px!important}.PN .pr .r{background:#8c1c1c!important;color:#f4efe2!important}.PN .pr .j{border:1px solid #8a7f6e!important}.PN .zmn{display:flex;gap:16px;font-size:12px;padding:1px 0 5px}.PN .zmn button{text-decoration:underline;font-weight:700}'''),
'L4':('Rozkład jazdy','przystanki dnia na jednej linii, jak tabliczka na przystanku',l4,'''.PN{padding:0 0 10px!important}.PN .nw{width:calc(100% - 20px);margin:10px 10px 0}.PN .rn{display:flex;gap:11px;align-items:center;background:#1c1917;color:#f1e8d4;padding:7px 10px}.PN .rn>b{background:#8c1c1c;width:36px;height:36px;font:700 24px/36px Oswald;text-align:center}.PN .rn div{font:500 16px/19px Oswald;letter-spacing:1px}.PN .rn small{color:#cfc3a8;font:400 11.5px/15px "Courier Prime";letter-spacing:0}.PN .li{padding:5px 10px 0;position:relative}.PN .li:before{content:"";position:absolute;left:68px;top:22px;bottom:22px;width:4px;background:#8c1c1c}.PN .p{display:flex;align-items:center;gap:10px;min-height:47px;position:relative}.PN .p em{width:42px;font-style:normal;font-weight:700;font-size:14px;text-align:right}.PN .pk{width:16px;height:16px;border-radius:50%;background:#f4efe2;border:4px solid #8c1c1c;flex:none;position:relative}.PN .p.ok .pk{background:#8c1c1c}.PN .p.licz .pk{width:16px;height:16px;box-shadow:0 0 0 4px rgba(140,28,28,.25)}.PN .pk.no{visibility:hidden}.PN .p .tx{flex:1;min-width:0}.PN .p .tx b{display:block;font:500 15.5px/19px Oswald}.PN .p.ok .tx b{color:#8a7f6e;text-decoration:line-through}.PN .p.w2{min-height:0;padding:0 0 8px}.PN .pas{flex:1;height:6px;background:#d8ceb9}.PN .pas i{display:block;width:17%;height:100%;background:#8c1c1c}.PN .p .szc{flex:1;background:#e9e1cd;padding:8px 9px}'''),
'L5':('Bloczki po dwa','małe karteczki obok siebie, cztery nawyki na raz',l5,'''.PN .kf5{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding-top:9px}.PN .b{background:#fbf8ef;border:1px solid #a89f88;border-top:4px solid #1c1917;padding:5px 8px 7px;min-width:0}.PN .b.licz{border-top-color:#8c1c1c;background:#f0e3c8}.PN .b.ok{border-top-color:#a89f88;background:#ebe3d0}.PN .b.ot{outline:2px solid #1c1917}.PN .gr{display:flex;justify-content:space-between;font-size:12px}.PN .gr em{font-style:normal;font-weight:700;color:#8c1c1c}.PN .b>b{display:block;font:500 16px/22px Oswald;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.PN .b.ok>b{color:#8a7f6e;text-decoration:line-through}.PN .dl{display:flex;justify-content:space-between;align-items:center;height:36px;gap:4px}.PN .ak{display:flex;gap:7px;align-items:center}.PN .ak .ik{width:30px;height:30px}.PN .dl small{line-height:12px}.PN .pzt{font:700 13px Oswald;letter-spacing:1px;border:2px solid #1c1917;padding:1px 6px 2px;transform:rotate(-5deg);opacity:.62}.PN .szc{grid-column:1/3;background:#e9e1cd;padding:8px 9px}'''),
}
if __name__=='__main__':
    from pn import przyg
    from nav import *
    from przep import CSS as CS,CSSB,C2
    wys={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,v in [('0',None)]+list(S.items()):
          for e in (0,1) if v else (0,):
            pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg); przyg(pg)
            if v: pg.add_style_tag(content=B+v[3]); pg.evaluate("h=>{document.getElementById('dysc-plan').innerHTML='<div class=\"PN\">'+h+'</div>'}",v[2](e))
            pg.wait_for_timeout(300); r=pg.evaluate("(()=>{const r=document.getElementById('dysc-plan').firstElementChild.getBoundingClientRect();return [r.y+scrollY,r.height]})()"); wys[k+str(e)]=round(r[1])
            pg.screenshot(path=f'na_{k}_{e}.png',clip={'x':9,'y':r[0]-8,'width':394,'height':r[1]+16},full_page=True)
    print(wys)
    kaf=lambda k,n,o,s: f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{t}</div><img src="na_{k}_{e}.png" width="396" style="display:block">' for e,t in s)+'</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CS}{CSSB}{C2}.ark2{{display:grid;grid-template-columns:repeat(3,420px);gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:start}}.ark2 .fon{{padding:14px 12px 18px}}.ark2 .op{{min-height:34px}}</style><div class="ark2">'+kaf('0','Jak jest teraz',f'duże ramki, 4 nawyki',((0,'Zwykły widok'),))+''.join(kaf(k,v[0],v[1],((0,'Zwykły widok'),(1,'Po stuknięciu w nawyk'))) for k,v in S.items())+'</div>')
