# 3 Haft na lnie jako zeszyt: brązowy grzbiet z lewej, napis długopisem; 3 wersje
from okladki import *
def haft(x0=41,g=3.7,dol=1,gwz=4):
    W=[];Z=[];O=[]; n=int((362-x0)/g)
    x=lambda i,j: f'M{x0+i*g:.1f} {8+j*g:.1f}l{g-.7:.1f} {g-.7:.1f}m0 -{g-.7:.1f}l-{g-.7:.1f} {g-.7:.1f}'
    kr=n/gwz
    for q in range(gwz):
        c=round(kr*(q+.5)-.5)
        for a in range(-8,9):
            for b in range(-8,9):
                u,v=sorted((abs(a),abs(b)),reverse=True)
                if 1<=v<=3 and u>v and u-v<=4: W.append((c+a,9+b))
        Z+=[(c+a,9+b) for a,b in ((0,0),(4,4),(-4,4),(4,-4),(-4,-4),(5,5),(-5,5),(5,-5),(-5,-5))]
        O+=[(c+a,9) for a in (9,-9)]
    for i in range(n):
        O.append((i,[0,1,2,1][i%4]+18))
        if dol:
            W.append((i,40)); 
            if i%2: Z.append((i,38))
    pt=lambda L,k: f'<path d="{"".join(x(i,j) for i,j in L if 0<=i<n)}" stroke="{k}" stroke-width="1.450" fill="none"/>'
    return '<rect width="370" height="200" fill="url(#len)"/>'+pt(W,'#97401f')+pt(Z,'#b98d45')+pt(O,'#6f683c')
def dl(s,x,y,f,fs,rot=0,k='#25211f',a='middle',gr=0): # długopis: cienka, lekko nierówna kreska z odciskiem
    return f'<g transform="rotate({rot} {x} {y})"><g filter="url(#dlg)"><text x="{x+.5}" y="{y+.9}" text-anchor="{a}" style="font:400 {fs}px {f}" fill="none" stroke="#fff6dc" stroke-width=".6" opacity=".5">{s}</text><text x="{x}" y="{y}" text-anchor="{a}" style="font:400 {fs}px {f}" fill="{k}" {'filter="url(#dlc)"' if gr else ''}>{s}</text>{f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:400 {fs}px {f}" fill="{k}" opacity=".42">{s}</text>' if gr else ''}</g></g>'
kre=lambda d,w=.95: f'<path d="{d}" stroke="#25211f" stroke-width="{w}" fill="none" stroke-linecap="round" filter="url(#dlg)" opacity=".9"/>'
GR='#6b4426'
def r1():
    s=haft()+dl('Przepisy',196,127,'HomA',28,-2.2,gr=1)+kre('M126 141C160 136 214 135 266 137M140 145C180 140 220 140 252 141')
    return SV(172,okl('r1',172,'#d9caa6',s,'t_karton',.35,GR,5))
def r2():
    et='<g transform="rotate(-1 200 112)"><rect x="112" y="84" width="178" height="56" fill="url(#pap)" filter="url(#c1)"/><rect x="116.500" y="88.500" width="169" height="47" fill="none" stroke="#8a6a44" stroke-width=".9"/><path d="M128 114H274M128 129H274" stroke="#8a6a44" stroke-width=".7" stroke-dasharray="1.500 1.500"/>'+dl('Zeszyt z przepisami',201,111,'Ced',17.5)+dl('zupy, obiady, ciasta',201,127,'Ced',11.5)+'</g>'
    return SV(172,okl('r2',172,'#d9caa6',haft()+et,'t_karton',.35,GR,5))
def r3():
    s=haft()+dl('przepisy',192,126,'Aur',38,-1.5,gr=1)+kre('M150 137C178 131 224 132 250 135C236 138 206 138 190 141')+dl('kuchnia, 1969',344,133,'Aur',13,-1.5,a='end') 
    return SV(172,okl('r3',172,'#d9caa6',s,'t_karton',.35,GR,5))
FD=''.join(f"@font-face{{font-family:{n};src:url(node_modules/@fontsource/{k}/files/{k}-latin-400-normal.woff2)}}" for n,k in (('HomA','homemade-apple'),('Ced','cedarville-cursive'),('Aur','la-belle-aurore'),('Ree','reenie-beanie')))
DD='<svg style="position:absolute;width:0;height:0"><defs><filter id="dlg" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.100"/></filter><filter id="dlc"><feMorphology operator="erode" radius=".33" result="e"/><feMerge><feMergeNode in="e"/><feMergeNode in="e"/></feMerge></filter></defs></svg>'
L=[('3A','Pisane na płótnie','wyraźne pismo i podwójne podkreślenie',r1),('3B','Na naklejce','szkolne pismo na papierowej naklejce',r2),('3C','Szybko, od ręki','lekkie pismo z zawijasem i dopiskiem w rogu',r3)]
if __name__=='__main__':
    from przepisy import CP
    kaf=lambda k,n,o,f:(lambda q:f'<div class="fon sme m5x"><div class="nag"><i>{k}</i>{n}</div><div class="op">{o}</div><div class="kar"><svg viewBox="0 0 370 {q[0]}" width="370" height="{q[0]}" style="overflow:visible;display:block">{q[1]}</svg></div></div>')(f())
    open('bud.html','w').write(f'<!doctype html><html lang="pl"><meta charset=utf8><style>{CSS}{CSSB}{C2}{CP}{FD}.ark2{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:16px;width:1324px;box-sizing:border-box;align-items:flex-start}}.ark2 .fon{{width:420px;box-sizing:border-box;padding:14px 12px 16px}}.ark2 .op{{min-height:18px;margin-bottom:9px}}.kar{{padding:16px 13px 20px}}</style>{D3}{DM}{DN}{DF}{DO}{DP}{DK}{DD}<div class="ark2">{"".join(kaf(*x) for x in L)}</div>')
