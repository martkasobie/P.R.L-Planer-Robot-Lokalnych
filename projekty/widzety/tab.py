# Tablica ogłoszeń: 5 kompletów napis + kropki + ramka, na prawdziwej stronie Dziś
import sys,base64; sys.path.insert(0,'/tmp')
b64=lambda f:'data:font/woff2;base64,'+base64.b64encode(open('node_modules/@fontsource/'+f,'rb').read()).decode()
FT=''.join(f"@font-face{{font-family:Szab;src:url({b64(f'saira-stencil-one/files/saira-stencil-one-{s}-400-normal.woff2')});unicode-range:{r}}}" for s,r in (('latin','U+0000-00FF'),('latin-ext','U+0100-02FF')))
PAP='data:image/png;base64,'+base64.b64encode(open('papier.png','rb').read()).decode()
srub=lambda c='#8b8478': f'<i class="sr"></i>'
BAZA='''.corkboard{margin:14px 0!important;overflow:visible!important}.corkboard h3{display:none}.tn{position:relative;z-index:3;text-align:center}.tn b,.tn small{display:block}.sr{position:absolute;width:7px;height:7px;border-radius:50%;background:linear-gradient(135deg,#d8d0c0,#7d7568);box-shadow:0 0 0 .6px #3a342c,0 1px 1px rgba(0,0,0,.4)}.sr:after{content:"";position:absolute;left:1px;right:1px;top:3px;height:1px;background:#3a342c;transform:rotate(35deg)}
.corkboard .pinned-note-container:not(.grid){padding:12px 10px 8px!important}.corkboard .pinned-note-container>span{display:block;max-width:276px;margin:0 auto;background:#efe6d0;padding:12px 12px 11px;font-size:11.5px!important;line-height:17px!important;box-shadow:0 2px 3px rgba(0,0,0,.35);transform:rotate(.6deg)}'''
def rogi(k): return ''.join(f'<i class="{k} {k}{i}"></i>' for i in range(4))
W={
'T1':('Emaliowana tabliczka','równe, okrągłe otwory jak w płycie warsztatowej, metalowe narożniki',
 '<div class="tn t1n"><b>TABLICA OGŁOSZEŃ</b><small>PRZYPIĘTE AKTA</small><i class="sr" style="left:7px;top:50%;margin-top:-4px"></i><i class="sr" style="right:7px;top:50%;margin-top:-4px"></i></div>'+rogi('nr'),
 '''.corkboard{background:radial-gradient(circle at 50% 50%,#4a433b 0 1.9px,rgba(255,250,235,.38) 2.1px 2.6px,transparent 2.9px) 0 0/14px 14px round,#a89f91!important;border:7px solid #5b544b!important;border-color:#6d655b #4e4840 #453f38 #655d53!important;box-shadow:3px 4px 8px rgba(0,0,0,.4),inset 0 2px 5px rgba(0,0,0,.4)!important;padding:14px 12px!important}
 .t1n{width:236px;margin:0 auto 6px;background:#1f1b18;color:#f1e8d4;border:1.5px solid #f1e8d4;outline:3px solid #1f1b18;border-radius:3px;padding:5px 18px 6px;box-shadow:0 2px 4px 2px rgba(0,0,0,.35)}.t1n b{font:700 19px/23px Oswald;letter-spacing:1.2px}.t1n small{font:500 10.5px/13px Oswald;letter-spacing:3px;color:#d8c9a8}
 .nr{position:absolute;width:30px;height:30px;z-index:2;background:radial-gradient(circle at 5px 5px,#4a433b 0 1.3px,#d8d0c0 1.6px 2.6px,transparent 3px),linear-gradient(135deg,#a39a8c,#7a7266);clip-path:polygon(0 0,100% 0,100% 7px,7px 7px,7px 100%,0 100%);left:-7px;top:-7px}.nr1{left:auto;right:-7px;transform:scaleX(-1)}.nr2{top:auto;bottom:-7px;transform:scaleY(-1)}.nr3{left:auto;right:-7px;top:auto;bottom:-7px;transform:scale(-1)}'''),
'T2':('Napis z taśmy','kropki na mijankę, cienka podwójna ramka z zaokrągleniem',
 '<div class="tn t2n"><b>TABLICA OGŁOSZEŃ</b><small>PRZYPIĘTE AKTA</small></div>',
 '''.corkboard{background:radial-gradient(rgba(40,32,24,.38) 1.5px,transparent 1.9px) 0 0/12px 12px,radial-gradient(rgba(40,32,24,.38) 1.5px,transparent 1.9px) 6px 6px/12px 12px,#aaa193!important;border:3px solid #3a342e!important;outline:2px solid #3a342e;outline-offset:3px;border-radius:9px;margin:20px 5px!important;box-shadow:none!important;padding:14px 12px!important}
 .t2n{margin:0 0 6px;text-align:left;padding-left:2px}.t2n b,.t2n small{display:inline-block!important;font:700 17px/20px Oswald;letter-spacing:3.4px;color:#fbf3e2;background:linear-gradient(#a32a26,#8c1c1c 45%,#771515);padding:4px 8px 5px 11px;text-shadow:0 0 1px #fff,0 1px 0 rgba(0,0,0,.35);box-shadow:0 1.5px 2.5px rgba(0,0,0,.45);transform:rotate(-.7deg)}.t2n small{font-size:12px;line-height:15px;letter-spacing:2.6px;background:linear-gradient(#3c3631,#1f1b18);transform:rotate(.6deg);margin-top:4px;padding:3px 7px 4px 10px}'''),
'T3':('Napis od szablonu','otwory tylko przy krawędzi, środek gładki, stalowa ramka z nitami',
 '<div class="tn t3n"><b>TABLICA OGŁOSZEŃ</b><small>PRZYPIĘTE AKTA</small></div><i class="ot"></i>',
 '''.corkboard{background:#aca395!important;border:9px solid #6a6258!important;border-image:none!important;box-shadow:3px 4px 8px rgba(0,0,0,.38),inset 0 1px 4px rgba(0,0,0,.45)!important;padding:26px 22px 24px!important}
 .corkboard:before{content:"";position:absolute;inset:-9px;pointer-events:none;background:radial-gradient(circle at 40% 35%,#cfc6b6 0 1.3px,#4a433b 2.4px 2.8px,transparent 3.1px) 4.5px 0/26px 9px round no-repeat,radial-gradient(circle at 40% 35%,#cfc6b6 0 1.3px,#4a433b 2.4px 2.8px,transparent 3.1px) 4.5px 100%/26px 9px round no-repeat,radial-gradient(circle at 40% 35%,#cfc6b6 0 1.3px,#4a433b 2.4px 2.8px,transparent 3.1px) 0 0/9px 26px no-repeat round,radial-gradient(circle at 40% 35%,#cfc6b6 0 1.3px,#4a433b 2.4px 2.8px,transparent 3.1px) 100% 0/9px 26px no-repeat round}
 .ot{position:absolute;inset:5px;pointer-events:none;--k:radial-gradient(circle,#453e36 0 2px,rgba(255,250,235,.4) 2.2px 2.7px,transparent 3px);background:var(--k) 0 0/12px 12px round no-repeat,var(--k) 0 100%/12px 12px round no-repeat,var(--k) 0 0/12px 12px no-repeat round,var(--k) 100% 0/12px 12px no-repeat round}
 .t3n{margin:0 0 8px;color:#26201b;opacity:.86}.t3n b{font:400 25px/27px Szab;letter-spacing:.6px;white-space:nowrap}.t3n small{font:400 12.5px/17px Szab;letter-spacing:3px;color:#8c1c1c}'''),
'T4':('Kartka z nagłówkiem','drobne kropki jak płótno na skos, drewniana rama',
 '<div class="tn t4n"><b>TABLICA OGŁOSZEŃ</b><small>akta przypięte</small><i class="pz" style="left:8px"></i><i class="pz" style="right:8px"></i></div>'+rogi('sk'),
 '''.corkboard{background:repeating-linear-gradient(45deg,rgba(50,38,24,.17) 0 1.2px,transparent 1.2px 3.6px),radial-gradient(rgba(40,30,20,.3) .9px,transparent 1.2px) 0 0/5px 5px,#b0a694!important;border:11px solid #7a5433!important;border-color:#8a6140 #694627 #5b3b20 #7d5636!important;box-shadow:3px 4px 8px rgba(0,0,0,.4),inset 0 2px 6px rgba(0,0,0,.45),0 0 0 1px #3f2814!important;padding:12px!important}
 .t4n{width:250px;margin:2px auto 8px;background:url('''+PAP+''') 0 0/260px,#eee4cc;background-blend-mode:multiply;color:#1f1b18;padding:7px 10px 8px;box-shadow:0 2px 3px rgba(0,0,0,.4);transform:rotate(-.8deg)}.t4n b{font:700 17px/21px "Courier Prime",monospace;letter-spacing:1.2px}.t4n small{font:400 12px/15px "Courier Prime",monospace;color:#8c1c1c}.pz{position:absolute;top:5px;width:9px;height:9px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#c4564c,#8c1c1c 60%,#5e1010);box-shadow:1px 2px 2px rgba(0,0,0,.45)}'''),
'T5':('Czerwona szarfa','kropki rosną ku dołowi jak raster w gazecie, ramka jak z druku',
 '<div class="tn t5n"><b>TABLICA OGŁOSZEŃ</b><small>przypięte akta</small></div>',
 '''.corkboard{background:#bdb3a2!important;border:2px solid #1f1b18!important;box-shadow:inset 0 0 0 3px #d8cdbb,inset 0 0 0 4px #1f1b18,3px 4px 0 rgba(60,45,30,.35)!important;padding:0 14px 14px!important;margin-top:22px!important}
 .corkboard:before{content:"";position:absolute;inset:5px;pointer-events:none;background:radial-gradient(circle,#000 0,#fff 74%) 0 0/9px 9px,linear-gradient(#fff 8%,#111);background-blend-mode:screen;filter:grayscale(1) contrast(12);mix-blend-mode:multiply;opacity:.42}
 .t5n{margin:-11px -8px 12px;background:#8c1c1c;color:#f6ecd8;padding:6px 10px 7px;box-shadow:0 3px 4px rgba(0,0,0,.35);border:1.5px solid #2a2320;transform:rotate(-.6deg);display:flex;justify-content:space-between;align-items:baseline}.t5n b{font:700 21px/25px Oswald;letter-spacing:.8px}.t5n small{font:italic 400 13px "Courier Prime",monospace}'''),
}
if __name__=='__main__':
    from nav import *
    from przep import CSS,CSSB,C2
    N=[('Lista zakupów','Mleko, chleb, masło, kasza gryczana'),('Hydraulik','Pan Marek, dzwonić po 16. Kran w kuchni'),('Rachunek za prąd','Zapłacić do 10 stycznia'),('Pomysły na urlop','Bieszczady albo Mazury?')]
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,(n,o,h,c) in [('0',('','','',''))]+list(W.items()):
          for e in (1,0):
            pg=strona(b,viewport={'width':412,'height':1500},device_scale_factor=2); wejdz(pg)
            if e: pg.evaluate("N=>{state.notes=N.map((x,i)=>({id:i+1,title:x[0],text:x[1],content:'<div>'+x[1]+'</div>',html:x[1],date:'29.12.2026',tags:''}));state.pinnedNoteIds=[1,2,3,4];renderPinnedNote()}",[list(x) for x in N])
            if h: pg.add_style_tag(content=FT+BAZA+c); pg.evaluate("h=>document.querySelector('.corkboard').insertAdjacentHTML('afterbegin',h)",h)
            pg.wait_for_timeout(500); r=pg.evaluate("(()=>{const r=document.querySelector('.corkboard').getBoundingClientRect();return [r.y+scrollY,r.height]})()")
            pg.screenshot(path=f'tb_{k}_{e}.png',clip={'x':9,'y':r[0]-20,'width':394,'height':r[1]+38}); 
            if pg.errs: print(k,e,pg.errs)
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{padding:14px 12px 18px;width:420px;box-sizing:border-box}}.ark2 .op{{min-height:34px}}</style><div class="ark2">'+''.join(f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{["Pusta","Z przypiętymi aktami"][e]}</div><img src="tb_{k}_{e}.png" width="396" style="display:block">' for e in (1,0))+'</div>' for k,n,o in [('0','Jak jest teraz','drobne kropki, zwykły napis i płaska ramka')]+[(k,v[0],v[1]) for k,v in W.items()])+'</div>')
