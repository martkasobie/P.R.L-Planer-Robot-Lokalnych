import random,math,glob
R=random.Random(4)
F=''
for fam,k,gr in [('Oswald','oswald',[400,500,700]),('Courier','courier-prime',[400,700]),('Caveat','caveat',[500,700]),('Kalam','kalam',[400]),('Bebas','bebas-neue',[400]),('Szablon','saira-stencil-one',[400])]:
    for g in gr:
        for sub,z in [('latin-ext','U+0100-02FF'),('latin','U+0000-00FF,U+2000-206F,U+2190-2300')]:
            F+=f"@font-face{{font-family:{fam};font-weight:{g};src:url(node_modules/@fontsource/{k}/files/{k}-{sub}-{g}-normal.woff2);unicode-range:{z}}}"
ZAD=['Zadzwonić do urzędu','Odebrać paczkę','Podlać kwiaty']; WIE='i jeszcze 2'
DN=['PN','WT','ŚR','CZ','PT','SB','ND']; OB=['Gulasz z kaszą','Pomidorowa','Pierogi ruskie','Żurek','Placki','Leczo','Rosół']
def rwane(w,h,boki='b',ampl=4,krok=5):
    """wielokąt z rwanymi krawędziami"""
    p=[]
    def b(n,f):
        i=0
        while i<n: p.append(f(i,R.uniform(0,ampl))); i+=R.uniform(krok*.5,krok*1.4)
    b(w,lambda i,a:(i,a if 't' in boki else 0)); p.append((w,0)); b(h,lambda i,a:(w-(a if 'r' in boki else 0),i)); p.append((w,h)); b(w,lambda i,a:(w-i,h-(a if 'b' in boki else 0))); p.append((0,h)); b(h,lambda i,a:((a if 'l' in boki else 0),h-i))
    return 'polygon('+','.join(f'{x:.1f}px {y:.1f}px' for x,y in p)+')'
def zab(w,h,s=8,g=5,gora=False):
    p=[(0,0)]
    if gora:
        p=[]; x=0
        while x<w: p+=[(x,g),(x+s/2,0)]; x+=s
        p.append((w,g))
    else: p.append((w,0))
    p.append((w,h-g)); x=w
    while x>0: p+=[(x-s/2,h),(x-s,h-g)]; x-=s
    return 'polygon('+','.join(f'{max(0,min(w,x)):.1f}px {y:.1f}px' for x,y in p)+')'
def el(x,y,w,h,kl='',st='',tr=''): return f'<div class="{kl}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{tr}</div>'
def kart(x,y,w,h,kl,tr,rot=0,clip='',st=''): # papier z cieniem mimo wycięcia
    return f'<div class="ci" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="{kl} pel" style="{"clip-path:"+clip+";" if clip else ""}{st}">{tr}</div></div>'
def spinacz(x,y,rot=0,s=1,kol='#6f6a63'): return f'<svg style="left:{x}px;top:{y}px;width:{17*s}px;height:{46*s}px;transform:rotate({rot}deg)" viewBox="0 0 17 46"><g fill="none" stroke-linecap="round"><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" transform="translate(1.2,1.4)" stroke="rgba(0,0,0,.35)" stroke-width="2"/><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" stroke="{kol}" stroke-width="2.1" transform="translate(1,1)"/><path d="M4 12V34a4.5 4.5 0 0 0 9 0V8a6 6 0 0 0-12 0V36" stroke="#d8d3ca" stroke-width=".7" transform="translate(.6,.7)"/></g></svg>'
def pin(x,y,kol='#a32020'): return f'<svg style="left:{x-9}px;top:{y-9}px;width:24px;height:24px" viewBox="0 0 24 24"><ellipse cx="14" cy="15" rx="7" ry="5" fill="rgba(0,0,0,.38)"/><circle cx="9.5" cy="9.5" r="7" fill="{kol}"/><circle cx="9.5" cy="9.5" r="4" fill="rgba(0,0,0,.18)"/><circle cx="9" cy="8.6" r="3.7" fill="{kol}"/><ellipse cx="7.3" cy="6.8" rx="2" ry="1.3" fill="rgba(255,255,255,.65)"/></svg>'
def sruba(x,y,rot=20): return f'<svg style="left:{x-6}px;top:{y-6}px;width:13px;height:13px" viewBox="0 0 13 13"><circle cx="6.8" cy="7" r="5.6" fill="rgba(0,0,0,.4)"/><circle cx="6.2" cy="6.2" r="5.2" fill="url(#sr)"/><path d="M2.4 6.2H10" stroke="#3a3632" stroke-width="1.4" transform="rotate({rot} 6.2 6.2)"/></svg>'
def pieczec(x,y,t,rot=-8,roz=15,op=.82,kl='',ram=2.2): return f'<div class="pie {kl}" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);font-size:{roz}px;opacity:{op};border-width:{ram}px">{t}</div>'
def beb(x,y,t='24:55',w=22,h=32,kl=''): 
    o=''; po=False
    for c in t:
        if c==':': o+='<i>:</i>'; po=True
        else: o+=f'<b class="{"r" if po else ""}" style="width:{w}px;height:{h}px;font-size:{h*.72:.0f}px">{c}</b>'
    return f'<div class="beb {kl}" style="left:{x}px;top:{y}px">{o}</div>'
def t(x,y,txt,kl='',st=''): return f'<div class="t {kl}" style="left:{x}px;top:{y}px;{st}">{txt}</div>'
W,HM,HJ,WD=360,178,264,262
P=[]
dym=lambda x,y,tx,kol='#1f1b19',rot=0,fs=14: f'<div class="dymo" style="left:{x}px;top:{y}px;background-color:{kol};transform:rotate({rot}deg);font-size:{fs}px">{tx}</div>'
szu=lambda x,y,w,h,tr,uch=True: kart(x,y,w,h,'szu',tr,0,'','border-radius:3px')
ety=lambda x,y,w,h,tr: el(x,y,w,h,'ramk')+el(x+4,y+4,w-8,h-8,'pap etk','',tr)
uch=lambda x,y,w=70: el(x,y,w,17,'uchw')
CSS=F+'''*{box-sizing:border-box;margin:0}body{background:#8a857c;font-family:Courier}
.arkusz{display:grid;grid-template-columns:repeat(5,384px);gap:18px;padding:18px;width:2028px}
.fon{background:radial-gradient(120% 70% at 30% 0,#5b544c,#322d29 60%,#26221f);border-radius:20px;padding:14px 12px 14px;height:770px;position:relative}
.nag{color:#f1ebdd;font:700 23px Oswald;letter-spacing:.5px;display:flex;gap:10px;align-items:center}.nag i{font:700 22px Oswald;font-style:normal;background:#8c1c1c;min-width:34px;height:34px;padding:0 6px;display:inline-flex;align-items:center;justify-content:center;border-radius:3px}.op{color:#c9bfae;font:400 12.5px Courier;margin:5px 0 12px;height:32px;line-height:1.25}
.w{position:relative;margin-bottom:15px}.w *{position:absolute}.w u,.w s,.w b,.w span,.w em,.w br,.w i,.w tspan{position:static}
.ci{filter:drop-shadow(0 1px 1px rgba(0,0,0,.45)) drop-shadow(1px 4px 5px rgba(0,0,0,.35))}.pel{left:0;top:0;right:0;bottom:0;width:100%;height:100%}
.t{white-space:nowrap;line-height:1.15;color:#1f1b18}.cp{font-family:Courier}.os{font-family:Oswald}.be{font-family:Bebas}.cv{font-family:Caveat;font-weight:500;color:#2a2622}.b,.t b{font-weight:700}.zl{letter-spacing:.2px}
.kw{display:inline-block;width:.72em;height:.72em;border:1.4px solid currentColor;margin-right:.5em;text-decoration:none}.kw.x{background:linear-gradient(45deg,transparent 42%,#a32020 42% 58%,transparent 58%),linear-gradient(-45deg,transparent 42%,#a32020 42% 58%,transparent 58%)}
.kar,.pap,.tel,.dzk,.kwit,.parag,.krat,.gaz,.przeb,.czw,.korek,.szu,.szf,.okl,.tasma{background-blend-mode:multiply}
.kar{background:linear-gradient(180deg,rgba(255,255,255,.12),transparent 30%,rgba(60,30,0,.2)),url(karton.png),#d8b27a}
.pap{background:linear-gradient(135deg,#fff,#efe6d2 85%),url(papier.png),#f6efdf}
.zakl{background:#8c1c1c;color:#f4efe2;font:700 20px Oswald;display:flex;align-items:center;justify-content:center;border-radius:0 5px 5px 0;box-shadow:1px 2px 3px rgba(0,0,0,.4)}
.kolko{background:#8c1c1c;color:#f4efe2;border-radius:50%;font:700 18px/1 Oswald;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 3px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.3);padding-bottom:2px}
.pie{border:2px solid #1c1917;color:#1c1917;font-family:Oswald;font-weight:700;letter-spacing:1.5px;padding:0 7px;line-height:1.4;white-space:nowrap;-webkit-mask:url(tusz.png);mix-blend-mode:multiply;border-radius:2px}
.beb{display:flex;gap:2px;background:#1c1917;padding:3px;border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.5),inset 0 0 0 1px #57524c}.beb b{background:linear-gradient(#8d8675,#f7f1e3 32%,#fffaf0 50%,#efe7d4 68%,#8d8675);color:#1c1917;font-family:Courier;font-weight:700;display:flex;align-items:center;justify-content:center;border-radius:1px}.beb b.r{background:linear-gradient(#470d0d,#94211f 32%,#a32826 50%,#8c1c1c 68%,#470d0d);color:#f7f1e3}.beb i{color:#f1ebdd;font:700 18px Courier;align-self:center}
.ol{mix-blend-mode:multiply}
.stos{background:repeating-linear-gradient(#e9dfc8 0 1.5px,#b8ab90 1.5px 2.5px);box-shadow:1px 3px 5px rgba(0,0,0,.45);border-radius:1px}
.blacha{background:linear-gradient(#6d6861,#d6d0c5 25%,#8b857b 55%,#57524c)}.nit{border-radius:50%;background:radial-gradient(circle at 35% 30%,#e8e2d6,#4a453f)}
.zdr{left:0;right:0;top:14px;text-align:center;font:700 13px Oswald;letter-spacing:1.2px;color:#8c1c1c}.zdr.ak{background:#8c1c1c;color:#f4efe2;top:6px;padding:7px 0 3px}.zdn{left:0;right:0;top:32px;text-align:center;font-family:Oswald;font-weight:700;color:#1c1917;line-height:1.15}.zdd{left:0;right:0;bottom:10px;text-align:center;font:500 12px Oswald;letter-spacing:1px;color:#1c1917}
.zdo{left:2px;right:2px;top:38px;bottom:8px;display:flex;align-items:center;justify-content:center;text-align:center;font:700 12.5px/1.2 Courier;color:#1c1917}
.kalka{background:linear-gradient(120deg,#35302e,#211d1c 50%,#3b3533)}.przeb{background:url(papier.png),#e6d9b4}.masz .cp{text-shadow:0 0 .5px rgba(0,0,0,.6)}.dziura{border-radius:50%;background:radial-gradient(#171412,#2d2826);box-shadow:inset 1px 1.5px 2px #000,0 0 0 1px rgba(120,100,70,.25)}
.tel{background:linear-gradient(135deg,rgba(255,255,255,.2),rgba(120,80,20,.12)),url(gazeta.png),#ecd9a6}.telr{left:6px;top:6px;right:6px;bottom:6px;border:1px solid #8a3a2c;opacity:.6}
.tasma{position:relative;background:url(papier.png),#fbf5e6;font-family:Courier;font-weight:700;color:#1f1b18;padding:3px 9px 1px;white-space:nowrap;letter-spacing:.3px;border-left:1px dashed #c8b998}
.w .ci>.tasma{position:relative}
.okr{width:62px;height:62px;border:2px solid #1c1917;border-radius:50%;outline:1px solid #1c1917;outline-offset:-6px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:500 8px/1.2 Oswald;letter-spacing:.6px;color:#1c1917;opacity:.72;-webkit-mask:url(tusz.png);mix-blend-mode:multiply}.okr b{font:700 16px/1.1 Oswald}
.dzk{background:linear-gradient(180deg,rgba(255,255,255,.25),transparent),url(gazeta.png),#ecd6a4}.klaw{background:linear-gradient(#3b3632,#1c1917);color:#f4efe2;border-radius:4px;font:700 17px/1 Oswald;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 0 #000,0 3px 4px rgba(0,0,0,.5)}
.kwit{background:url(papier.png),#eadfc6}.parag{background:linear-gradient(90deg,rgba(0,0,0,.1),transparent 12% 88%,rgba(0,0,0,.1)),url(gazeta.png),#f7f2e6}
.ema{overflow:hidden;box-shadow:inset 0 0 0 1.5px rgba(0,0,0,.3),inset 0 3px 5px rgba(255,255,255,.45),inset 0 -4px 7px rgba(0,0,0,.35)}.ema.kr{background:linear-gradient(160deg,#fbf6e9,#e9dfc8)}.ema.cz{background:linear-gradient(160deg,#37322f,#1a1715)}.ema.cw{background:linear-gradient(160deg,#a62826,#7c1717)}.blik{left:-20%;top:-60%;width:80%;height:130%;background:linear-gradient(100deg,transparent 40%,rgba(255,255,255,.28) 52%,rgba(255,255,255,.06) 60%,transparent 66%);transform:rotate(12deg)}
.okl{background:linear-gradient(90deg,rgba(0,0,0,.45),transparent 5%),url(juta.png),#7a2420}.ksi{background:repeating-linear-gradient(transparent 0 23.5px,rgba(110,90,60,.38) 23.5px 24.5px) 0 7px,linear-gradient(90deg,rgba(80,50,20,.35),transparent 9%),url(papier.png),#f4ead2;overflow:hidden}.k29{background:repeating-linear-gradient(transparent 0 28.4px,rgba(110,90,60,.38) 28.4px 29.4px) 0 5px,linear-gradient(90deg,rgba(80,50,20,.35),transparent 9%),url(papier.png),#f4ead2}.wst{background:linear-gradient(90deg,#6d1414,#a32020 50%,#701515);clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%)}.olow{font:700 34px/1 Caveat;color:#8c1c1c;display:flex;align-items:center;justify-content:center;border:1.8px solid #8c1c1c;border-radius:50% 46% 52% 48%}
.korek{background:radial-gradient(130% 100% at 50% 0,rgba(255,255,255,.1),rgba(0,0,0,.25)),url(korek.png),#c99a63;box-shadow:inset 0 0 0 5px #6b4a2c,inset 0 0 0 6px #3f2a18,inset 0 4px 12px 5px rgba(0,0,0,.35)}.krat{background:linear-gradient(rgba(90,70,50,.22) 1px,transparent 1px) 0 0/9px 9px,linear-gradient(90deg,rgba(90,70,50,.22) 1px,transparent 1px) 0 0/9px 9px,url(papier.png),#f7f1e2}.gaz{background:repeating-linear-gradient(transparent 0 4px,rgba(0,0,0,.05) 4px 5px),url(gazeta.png),#dcd2bb}.czw{background:url(papier.png),#a32220}
.pasek{top:92px;height:146px}.pasek b{left:0;right:0;top:5px;text-align:center;font:700 13px Oswald;color:#8c1c1c;position:absolute!important}.pasek span{position:absolute!important;writing-mode:vertical-rl;transform:rotate(180deg);left:14px;top:27px;height:110px;font:700 12.8px/1.5 Courier;color:#1c1917;text-align:right;white-space:nowrap}
.szu{background:linear-gradient(rgba(255,255,255,.18),transparent 20%,rgba(0,0,0,.18)),url(metal.png),#9a917f;box-shadow:inset 0 0 0 2px rgba(255,255,255,.18),inset 0 0 0 4px rgba(0,0,0,.22)}.szf{background:linear-gradient(rgba(255,255,255,.3),transparent 25%,rgba(0,0,0,.2)),url(metal.png),#a59c89;border-radius:2px;box-shadow:0 0 0 1px #3f3a33,inset 0 1px 0 rgba(255,255,255,.4)}.szf.ot{box-shadow:0 0 0 1px #2a2622,0 5px 7px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.55);background-color:#bdb39d;z-index:1}
.ramk{background:linear-gradient(135deg,#efe9dc,#8b857b 45%,#d6d0c5 60%,#6d6861);border-radius:2px;box-shadow:0 1px 2px rgba(0,0,0,.5);z-index:2}.etk{z-index:3;box-shadow:inset 1px 2px 3px rgba(0,0,0,.4)}.uchw{background:linear-gradient(#efe9dc,#a9a296 40%,#5b554d);border-radius:3px 3px 9px 9px;box-shadow:0 3px 4px rgba(0,0,0,.5),inset 0 -4px 5px rgba(0,0,0,.35);z-index:2}
.dymo{font-family:Oswald;font-weight:500;text-transform:uppercase;letter-spacing:2px;color:#f7f2e6;padding:1px 9px 2px;white-space:nowrap;border-radius:1px;text-shadow:0 0 2px rgba(255,255,255,.5),0 1px 0 rgba(255,255,255,.35);box-shadow:0 1px 3px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.28),inset 0 -1px 0 rgba(0,0,0,.4);background-image:linear-gradient(rgba(255,255,255,.14),transparent 45%)}
.przyc{border-radius:50%;background:radial-gradient(circle at 35% 28%,#d4504a,#8c1c1c 55%,#5a1010);color:#f7f2e6;font:700 22px/1 Oswald;display:flex;align-items:center;justify-content:center;padding-bottom:3px;box-shadow:0 0 0 3px #6d6861,0 3px 5px 2px rgba(0,0,0,.5)}
.bak{background:radial-gradient(120% 90% at 30% 0,#5b4636,#33261d 60%,#211812);box-shadow:inset 0 2px 3px rgba(255,220,180,.35),inset 0 -5px 8px rgba(0,0,0,.6)}.okno{background:#14110f;border-radius:6px;box-shadow:inset 0 3px 7px #000,0 1px 0 rgba(255,230,200,.25)}.duze{box-shadow:none;background:none;gap:3px}.duze i{font-size:26px!important}.galka{border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9dfc8,#a3967c 45%,#4e4536);box-shadow:0 3px 5px rgba(0,0,0,.7),inset 0 0 0 4px rgba(0,0,0,.18)}
.ap{left:276px;top:44px;width:72px;text-align:center}.ap img{position:static!important;width:62px;height:62px}.ap span{display:block;color:#f1ebdd;font:500 12px Oswald;letter-spacing:.4px;margin-top:3px}'''
