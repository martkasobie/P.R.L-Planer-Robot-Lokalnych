# Plan nawyków: 5 układów z jednym wspólnym minutnikiem; e=0 gotowy do startu, e=1 liczy
import sys,math; sys.path.insert(0,'/tmp')
from nawyk import B,N,dni,nag,dod,kw
from mech import T,C,okno,DM,lg,rg
from meld import DN
from foto import DF
from bud2 import P,kreski,liczby,D3
tr='<svg viewBox="0 0 20 20"><path d="M5 2.500L17.500 10L5 17.500Z" fill="currentColor"/></svg>'; kv='<svg viewBox="0 0 20 20"><path d="M4 4H16V16H4Z" fill="currentColor"/></svg>'
def klaw(e,kl=''): return f'<div class="kl {kl}"><button class="{"on" if not e else "wc"}">{tr}START</button><button class="{"on s" if e else "s"}">{kv}STOP</button></div>'
cz=lambda e:'24:55' if e else '30:00'
def svg(w,h,wn,ex=''): return f'<svg class="mt" viewBox="0 0 {w} {h}" style="{ex}">{wn}</svg>'
stan=lambda e:'w toku' if e else 'gotowy'
def wiersze(e,f): return ''.join(f(i,n,'ok' if i==0 else 'akt' if i==1 else '') for i,n in enumerate(N))
def reka(x,y,k,d,s,kol): return f'<path d="M-{s} 6L0 -{d}L{s} 6Z" transform="translate({x} {y}) rotate({k})" fill="{kol}"/><circle cx="{x}" cy="{y}" r="{s+1.4}" fill="{kol}"/>'
# M1 magnetofon kasetowy
def m1(e):
    szp=lambda x,r,k:f'<circle cx="{x}" cy="63" r="{r}" fill="#4a3322"/><circle cx="{x}" cy="63" r="13" fill="#efe6d0"/>'+''.join(f'<path d="M0 -12V-6.500" stroke="#2a2320" stroke-width="3" transform="translate({x} 63) rotate({k+a})"/>' for a in range(0,360,60))
    o='<rect x="0" y="0" width="348" height="118" rx="7" fill="url(#pl_cz)"/><rect x="10" y="10" width="218" height="98" rx="5" fill="#0d0b0a"/><rect x="18" y="16" width="202" height="86" rx="6" fill="#d9cba6"/><rect x="24" y="21" width="190" height="20" rx="2" fill="#f4ecd8"/><rect x="24" y="21" width="7" height="20" fill="#8c1c1c"/>'
    o+=T(38,35.5,'Spacer','cp',14,w=700)+T(209,35.5,'30 min','cp',11,'#6d5c44',a='end')+'<rect x="52" y="45" width="134" height="37" rx="18" fill="#2a2320"/><clipPath id="ok1"><rect x="52" y="45" width="134" height="37" rx="18"/></clipPath><g clip-path="url(#ok1)">'+szp(76,27 if not e else 24,10)+szp(162,14 if not e else 19,40)+'</g><path d="M62 102L70 88H168L176 102Z" fill="#c4b48c"/>'
    o+=okno(240,12,96,36,cz(e),28,e,'#ffb05a')+f'<circle cx="250" cy="66" r="5" fill="{"#ff4a30" if e else "#5a2a24"}"/>'+T(261,70.5,'NAGRYWA CZAS' if e else 'GOTOWY','os',10.5,'#d8d2c2',500)+T(240,98,'zostało 24:55' if 0 else ('do 21:15' if 0 else ('minęło 5:05' if e else 'cel: 30 min')),'cp',11,'#b9ab8a')
    return svg(348,118,o)+klaw(e,'k1')+'<div class="tl">'+wiersze(e,lambda i,n,s:f'<div class="r {s}"><i>{"AABB"[i]}{(1,2,1,2)[i]}</i><b>{n["r"]}</b><u></u><span>{n["g"] or "wolne"}</span>{kw(n if n["st"]=="ok" else dict(st=""))}</div>')+'</div>'
# M2 stoper trenera
def m2(e):
    x,y,R=76,96,58; kat=150 if e else 180
    a,b=P(0,R-6),P(kat,R-6)
    o=f'<rect x="{x-6}" y="8" width="12" height="20" fill="#8a8274"/><rect x="{x-13}" y="2" width="26" height="13" rx="4" fill="url(#chr)" stroke="#3a342c" stroke-width=".7"/><path d="M{x+38} 42l9 -9l8 8l-9 9Z" fill="url(#chr)" stroke="#3a342c" stroke-width=".7"/><circle cx="{x}" cy="{y}" r="{R+9}" fill="url(#chr)" stroke="#3a342c" stroke-width=".8"/><circle cx="{x}" cy="{y}" r="{R}" fill="#f8f1de"/>'
    o+=f'<path d="M{x} {y}L{x+a[0]:.1f} {y+a[1]:.1f}A{R-6} {R-6} 0 0 1 {x+b[0]:.1f} {y+b[1]:.1f}Z" fill="{'#97302a' if e else '#dccb9f'}"/><g transform="translate({x} {y})">{kreski(R,"#1c1917",6,3)}'+''.join(f'<text x="{P(n*6,R-16)[0]:.1f}" y="{P(n*6,R-16)[1]+4:.1f}" text-anchor="middle" style="font:700 11px Oswald" fill="{"#fbf3e0" if e and 0<n<25 else "#1c1917"}">{n}</text>' for n in range(0,60,10))+f'</g>'+reka(x,y,kat,R-10,2.6,'#1c1917')
    return f'<div class="st2">{svg(152,166,o,"width:152px")}<div class="pr2"><small>{stan(e)}</small><b>Spacer</b><strong>{cz(e)}</strong>{f"<button class=\"du stp2\">{kv}STOP</button>" if e else f"<button class=\"du\">{tr}START</button>"}</div></div><div class="kw2">'+wiersze(e,lambda i,n,s:f'<div class="r {s}"><span>{n["g"] or "wolne"}</span><b>{n["r"]}</b>{kw(n if n["st"]=="ok" else dict(st=""))}</div>')+'</div>'
# M3 zegar szachowy
def m3(e):
    def tar(x,min_,kol,et,akt):
        g=f'<circle cx="{x}" cy="86" r="42" fill="url(#mos)"/><circle cx="{x}" cy="86" r="38.500" fill="#f8f0dc"/><g transform="translate({x} 86)">{kreski(38.5,"#1c1917",5,2.5)}{liczby(25,"#1c1917",10,[(i,(i*5) or 60) for i in range(0,12,3)])}</g>'
        return g+reka(x,86,min_*6,31,2.4,kol)+f'<rect x="{x-29}" y="132" width="58" height="21" rx="2.500" fill="#1c1917" stroke="#b98f3e"/>'+C(x,148.5,akt,16,'#ffb05a' if e else '#e9dcc0')+T(x-36 if x<174 else x+36,147,et,'os',9.5,'#f1e0bd',500,'end' if x<174 else 'start')
    o='<rect x="0" y="32" width="348" height="128" rx="9" fill="url(#orz)"/><rect x="0" y="32" width="348" height="128" rx="9" fill="url(#polsk)"/><rect x="0" y="32" width="348" height="128" rx="9" fill="none" stroke="#2a160a" stroke-width="1"/>'+tar(84,5 if e else 0,'#1c1917','MINĘŁO','05:05' if e else '00:00')+tar(264,25 if e else 30,'#8c1c1c','ZOSTAŁO',cz(e))+T(174,82,'Spacer','os',15,'#f6ead0',700,'middle')+T(174,98,'30 min','cp',11,'#e9d3a4',a='middle')
    return f'<div class="sz3">{svg(348,160,o)}<button class="b3 l{" dn" if e else ""}">{tr}START</button><button class="b3 p{"" if e else " dn"}">{kv}STOP</button></div><div class="no3">'+wiersze(e,lambda i,n,s:f'<div class="r {s}"><i>{i+1}.</i><div><b>{n["r"]}</b><small>{n["g"] or "wolna chwila"}</small></div>{kw(n if n["st"]=="ok" else dict(st=""))}</div>')+'</div>'
# M4 minutnik stołowy, jak w widżecie K4
def m4(e):
    X,Y=174,128; kat=lambda n:-78+n*2.6; v=25 if e else 30
    o='<path d="M16 150Q6 150 7 140L20 78C32 26 98 4 174 4S316 26 328 78L341 140Q342 150 332 150Z" fill="url(#pist)"/><path d="M27 76C40 32 102 11 174 11S308 32 321 76" fill="none" stroke="#fff" stroke-width="2.200" opacity=".45"/>'
    def luk(r1,r2,f):
        q=[P(kat(0)-7,r1),P(kat(60)+7,r1),P(kat(60)+7,r2),P(kat(0)-7,r2)]
        return f'<path d="M{X+q[0][0]:.1f} {Y+q[0][1]:.1f}A{r1} {r1} 0 0 1 {X+q[1][0]:.1f} {Y+q[1][1]:.1f}L{X+q[2][0]:.1f} {Y+q[2][1]:.1f}A{r2} {r2} 0 0 0 {X+q[3][0]:.1f} {Y+q[3][1]:.1f}Z" {f}/>'
    o+=luk(111,64,'fill="#5c5a45"')+luk(109,66,'fill="#f6e9c4"')
    p=[P(kat(0),72),P(kat(v),72)]; o+=f'<path d="M{X+p[0][0]:.1f} {Y+p[0][1]:.1f}A72 72 0 0 1 {X+p[1][0]:.1f} {Y+p[1][1]:.1f}" stroke="{'#8c1c1c' if e else '#cdb988'}" stroke-width="7" fill="none"/>'
    for n in range(0,61):
        o+=f'<path d="M0 -106V-{98 if n%5==0 else 102}" transform="translate({X} {Y}) rotate({kat(n)})" stroke="#241c14" stroke-width="{1.7 if n%5==0 else .7}"/>'
        if n%10==0: q=P(kat(n),88); o+=f'<text x="{X+q[0]:.1f}" y="{Y+q[1]+4.6:.1f}" text-anchor="middle" style="font:700 13px Oswald" fill="#241c14">{n}</text>'
    o+=f'<path d="M-3.500 -60L-1 -105H1L3.500 -60Z" transform="translate({X} {Y}) rotate({kat(v)})" fill="#1c1917"/>'+okno(122,84,104,40,cz(e),34,1,'#ffb05a' if e else '#f6efdc')+T(174,141,'Spacer','os',14,'#1f2410',700,'middle')
    return svg(348,150,o)+klaw(e,'k4')+'<div class="dy4">'+wiersze(e,lambda i,n,s:f'<div class="r {s}"><b>{n["g"]} {n["r"]}</b>{kw(n if n["st"]=="ok" else dict(st=""))}</div>')+'</div>'
# M5 radio: nawyki jak stacje na skali, jak w widżecie B2
def m5(e):
    sk=lambda h:22+(h-6)/18*304; H=[7.5,16,21]
    o='<rect x="0" y="0" width="348" height="146" rx="7" fill="url(#orz)"/><rect x="0" y="0" width="348" height="146" rx="7" fill="url(#polsk)"/><rect x="10" y="9" width="222" height="66" rx="4" fill="#1a0806"/>'
    o+=f'<text x="121" y="61" text-anchor="middle" style="font:700 54px RO" fill="{"#ff4a26" if e else "#a8361f"}" letter-spacing="1">{cz(e)}</text><rect x="10" y="9" width="222" height="66" fill="url(#kra5)"/>'
    o+=''.join(f'<rect x="242" y="{12+i*6.6:.1f}" width="96" height="3.400" rx="1" fill="#120c08"/>' for i in range(9))
    o+='<rect x="10" y="84" width="328" height="52" rx="3" fill="#f2dda6"/><rect x="10" y="84" width="328" height="52" rx="3" fill="url(#cien2)"/>'+''.join(f'<path d="M{sk(h):.1f} {117 if h%3 else 113}V123" stroke="#3a2a18" stroke-width="{1 if h%3 else 1.6}"/>'+(T(round(sk(h),1),133.5,str(h),'os',9.5,'#3a2a18',500,'middle') if h%3==0 else '') for h in range(6,25))
    for h,n,k in zip(H,('Nauka','Spacer','Czytam'),('#8a7a5c','#8c1c1c','#2a1f14')): o+=T(round(sk(h),1),104,n,'os',12.5,k,700 if n=='Spacer' else 500,'middle')
    o+=f'<path d="M{sk(16):.1f} 107V135" stroke="#d02418" stroke-width="2.600"/>'
    return svg(348,146,o)+klaw(e,'k5')+'<div class="pr5">'+wiersze(e,lambda i,n,s:f'<div class="r {s}"><span>{(n["g"] or "—").replace(":",".")}</span><b>{n["r"]}</b><small>{"wykonane" if s=="ok" else (("nadaje" if e else "wybrany") if s=="akt" else str(n["c"])+" min")}</small>{kw(n if n["st"]=="ok" else dict(st=""))}</div>')+'</div>'
DQ='<svg style="position:absolute;width:0;height:0"><defs><pattern id="kra5" width="3.200" height="3.200" patternUnits="userSpaceOnUse"><path d="M0 0H3.200M0 0V3.200" stroke="#180605" stroke-width="1.100" opacity=".7"/></pattern></defs></svg>'
import base64
b64=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
B2='''@font-face{font-family:RO;font-weight:700;src:url('''+b64('node_modules/@fontsource/roboto/files/roboto-latin-700-normal.woff2','font/woff2')+''')}
#dysc-plan .cp{font-family:"Courier Prime",monospace}#dysc-plan .os{font-family:Oswald}.PN .mt{display:block;width:100%;height:auto;overflow:visible}.PN .ng{margin-bottom:9px}
.PN .kl{display:grid;grid-template-columns:1fr 1fr;gap:7px;padding:7px;background:#2b2825;margin:-3px 0 9px;border-radius:0 0 7px 7px}.PN .kl button,.PN .du,.PN .b3{display:flex;align-items:center;justify-content:center;gap:9px;font:700 17px Oswald!important;letter-spacing:1.5px}.PN .kl svg,.PN .du svg,.PN .b3 svg{width:15px;height:15px}
.PN .kl button{height:48px;background:#d8cfbc!important;color:#6d6455!important;border-radius:3px;box-shadow:0 4px 0 #8a8070}.PN .kl button.on{background:#8c1c1c!important;color:#fbf3e0!important;box-shadow:0 4px 0 #4f0d0b}.PN .kl button.wc{transform:translateY(3px);box-shadow:0 1px 0 #8a8070,inset 0 2px 4px rgba(0,0,0,.35);background:#bfb5a1!important}
.PN .r{display:flex;align-items:center;gap:9px;height:38px}.PN .r b{font:500 15.5px Oswald;letter-spacing:.3px;white-space:nowrap}.PN .r.ok b{color:#8a7f6e;text-decoration:line-through}.PN .r .kw{width:24px;height:24px}.PN .r .kw svg{width:22px;height:22px}.PN .r span{font-size:13px;font-weight:700}
'''
S={
'M1':('Magnetofon','kaseta kręci się, gdy czas płynie, a nawyki to lista utworów',m1,'''.PN .tl{background:#fbf6e6;border:1px solid #cfc5b0;border-left:6px solid #8c1c1c;padding:2px 9px}.PN .tl .r+.r{border-top:1px solid #d9cdb4}.PN .tl i{font:700 13px "Courier Prime";color:#8c1c1c;width:20px}.PN .tl u{flex:1;border-bottom:1.500px dotted #a89f88;height:7px;text-decoration:none}.PN .r.akt b{color:#8c1c1c;font-weight:700}'''),
'M2':('Stoper','jeden duży przycisk: START zmienia się w STOP',m2,'''.PN .st2{display:flex;gap:12px;align-items:center;padding:2px 0 8px}.PN .st2 svg.mt{flex:none}.PN .pr2{flex:1}.PN .pr2 small{font-size:12px;color:#8c1c1c;font-weight:700}.PN .pr2>b{display:block;font:700 22px/26px Oswald}.PN .pr2 strong{display:block;font:700 38px/42px RO;letter-spacing:-.5px}.PN .du{width:100%;height:56px;background:#1c1917!important;color:#f6ecd8!important;margin-top:7px;border-radius:4px;box-shadow:0 4px 0 #6d6455;font-size:20px!important}.PN .du.stp2{background:#8c1c1c!important;box-shadow:0 4px 0 #4f0d0b}.PN .kw2{border-top:2px solid #1c1917}.PN .kw2 .r{border-bottom:1px dashed #b5a98f;padding:0 6px}.PN .kw2 .r b{flex:1}.PN .kw2 .r span{width:46px}.PN .kw2 .r.akt{background:#e9ddc2}'''),
'M3':('Zegar szachowy','wciskasz lewy guzik i czas rusza, prawy zatrzymuje',m3,'''.PN .sz3{position:relative;margin-bottom:9px;padding-top:12px}.PN .b3{position:absolute;top:0;width:132px;height:46px;border-radius:7px 7px 3px 3px;box-shadow:0 4px 0 rgba(0,0,0,.45)}.PN .b3.l{left:18px;background:#1c1917!important;color:#f6ecd8!important}.PN .b3.p{right:18px;background:#8c1c1c!important;color:#fbf3e0!important}.PN .b3.dn{top:12px;height:34px;box-shadow:none;filter:brightness(.8);opacity:.85}.PN .no3{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid #a89f88}.PN .no3 .r{height:44px;border-bottom:1px solid #cfc5b0;padding:0 7px 0 5px}.PN .no3 .r:nth-child(odd){border-right:1px solid #cfc5b0}.PN .no3 .r>div{flex:1;min-width:0}.PN .no3 .r b{display:block;font-size:14.500px;line-height:17px;overflow:hidden;text-overflow:ellipsis}.PN .no3 i{font:700 13px "Courier Prime";color:#8c1c1c}.PN .no3 .akt{background:#e9ddc2}'''),
'M4':('Minutnik stołowy','ten sam pistacjowy, który wybrałaś na widżet',m4,'''.PN .k4{background:#5d6a38;margin-top:-2px;margin-left:7px;margin-right:7px;border-radius:0 0 6px 6px}.PN .dy4{padding-top:2px}.PN .dy4 .r{height:37px;justify-content:space-between;gap:12px}.PN .dy4 .r b{background:#d8c9a4;color:#1f1b18;padding:4px 11px 5px;letter-spacing:1.600px;text-transform:uppercase;font:500 13px/17px Oswald;box-shadow:0 1.500px 2px rgba(0,0,0,.3)}.PN .dy4 .r.akt b{background:#8c1c1c;color:#fbf3e0}.PN .dy4 .r.ok b{background:#e5dcc6}'''),
'M5':('Radiobudzik','nawyki to stacje na skali, też jak w Twoim widżecie',m5,'''.PN .k5{background:#4a2c16}.PN .pr5 .r{border-bottom:1px solid #cfc5b0;padding:0 2px}.PN .pr5 .r span{width:48px;color:#8c1c1c;font-size:14px}.PN .pr5 .r b{flex:1}.PN .pr5 .r small{font-size:12px}.PN .pr5 .r.akt b{font-weight:700}.PN .pr5 .r.akt small{color:#8c1c1c;font-weight:700}'''),
}
if __name__=='__main__':
    from pn import przyg
    from nav import *
    from przep import CSS as CS,CSSB,C2
    defs=(DM+DN+DF+DQ).replace('href="orzech.png"',f'href="{b64("orzech.png","image/png")}"').replace('href="papier.png"',f'href="{b64("papier.png","image/png")}"')
    wys={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,v in S.items():
          for e in (0,1):
            pg=strona(b,viewport={'width':412,'height':1000},device_scale_factor=2); wejdz(pg); przyg(pg)
            pg.add_style_tag(content=B+B2+v[3]); pg.evaluate("([d,h])=>{document.body.insertAdjacentHTML('afterbegin',d);document.getElementById('dysc-plan').innerHTML='<div class=\"PN\">'+h+'</div>'}",[defs,nag()+v[2](e)+dod])
            pg.wait_for_timeout(500); r=pg.evaluate("(()=>{const r=document.getElementById('dysc-plan').firstElementChild.getBoundingClientRect();return [r.y+scrollY,r.height]})()"); wys[k+str(e)]=round(r[1])
            pg.screenshot(path=f'nb_{k}_{e}.png',clip={'x':9,'y':r[0]-8,'width':394,'height':r[1]+16},full_page=True); 
            if pg.errs: print(pg.errs)
    print(wys)
    kaf=lambda k,n,o,s: f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div>'+''.join(f'<div class="st">{t}</div><img src="nb_{k}_{e}.png" width="396" style="display:block">' for e,t in s)+'</div>'
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{CS}{CSSB}{C2}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 18px}}.ark2 .op{{min-height:34px}}</style><div class="ark2">'+''.join(kaf(k,v[0],v[1],((0,'Gotowy do startu'),(1,'Minutnik liczy'))) for k,v in S.items())+'</div>')
