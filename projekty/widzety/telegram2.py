# Telegram w stylu "1": paski i odcinek, bez trąbki; plus jako znaczek, klawisz maszyny albo klucz telegrafu
import telegram
from telegram import *
from zeszyt import DEZ
def znaczek(x,y,w=52,h=62,ro=-2):
    def ms(d,s):
        d.rectangle((0,0,w*s,h*s),fill=255); r=1.45; nx,ny=round(w/4.3),round(h/4.3)
        for i in range(nx+1):
            for yy in (0,h): a=i*w/nx; d.ellipse(((a-r)*s,(yy-r)*s,(a+r)*s,(yy+r)*s),fill=0)
        for i in range(ny+1):
            for xx in (0,w): a=i*h/ny; d.ellipse(((xx-r)*s,(a-r)*s,(xx+r)*s,(a+r)*s),fill=0)
    o=pl('znak',lambda: arkusz(w,h,ms,(240,230,204),(150,108,62),77,st=.4,pasy=((5,5,w-5,h-5,(134,30,23),.97),)),x,y,w,h,'ws')
    c='#f3e4c2'; t=f'<rect x="{x+7}" y="{y+7}" width="{w-14}" height="{h-14}" fill="none" stroke="{c}" stroke-width=".7"/>'+O(x+w/2,y+16.5,'P.R.L.',7.5,c,'middle',700,1)+L(x+10,y+19.5,x+w-10,y+19.5,c,.6)+L(x+10,y+h-19.5,x+w-10,y+h-19.5,c,.6)+O(x+w/2,y+h-10.5,'DOPISZ',8,c,'middle',700,.8)
    cx,cy=x+w/2,y+h/2; t+=''.join(f'<path d="M0 -10.500V-14" transform="translate({cx} {cy}) rotate({i*30})" stroke="{c}" stroke-width=".6" opacity=".0"/>' for i in range(12))+f'<path d="M{cx-7.5} {cy}H{cx+7.5}M{cx} {cy-7.5}V{cy+7.5}" stroke="{c}" stroke-width="2.600" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="{c}" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="14.800" fill="none" stroke="{c}" stroke-width=".4"/>'
    return f'<g transform="rotate({ro} {cx} {cy})">{o}{t}</g>'
def klawisz(x,y,r=21):
    a=r*.36
    return f'''<g transform="translate({x} {y})"><ellipse cy="3.500" rx="{r*1.02}" ry="{r}" fill="#120802" opacity=".5" filter="url(#roz2)"/><circle r="{r}" fill="url(#stl)" stroke="#2a241c" stroke-width=".6"/><circle r="{r*.87}" fill="#1a1512"/><circle r="{r*.83}" fill="url(#cel)"/><circle r="{r*.70}" fill="none" stroke="#7a5a34" stroke-width=".6" opacity=".55"/>
<path d="M-{a} 0H{a}M0 -{a}V{a}" stroke="{KR}" stroke-width="{r*.17}"/><path d="M-{r*.66} -{r*.2}A{r*.69} {r*.69} 0 0 1 {r*.35} -{r*.6}Q0 -{r*.35} -{r*.66} -{r*.2}Z" fill="#fff" opacity=".42"/><path d="M{r*.2} {r*.72}A{r*.75} {r*.75} 0 0 0 {r*.72} {r*.2}" stroke="#fff" stroke-width="1" opacity=".4" fill="none"/></g>'''
def klucz(x,y): # klucz telegrafu z góry: podstawa, belka, gałka z plusem (środek gałki x,y)
    sr=lambda a,b,r=2.6: f'<g transform="translate({a} {b})"><circle r="{r}" fill="url(#kor)" stroke="#2f210c" stroke-width=".5"/><path d="M-{r*.7} -{r*.5}L{r*.7} {r*.5}" stroke="#2f210c" stroke-width=".8"/></g>'
    b=lambda d,s: d.rounded_rectangle((0,0,56*s,92*s),5*s,fill=255); X,Y=x-28,y-66
    o=pl('klucz',lambda: skora_drewno(56,92),X,Y,56,92)+f'<rect x="{X+3}" y="{Y+3}" width="50" height="86" rx="3.500" fill="none" stroke="#e0b070" stroke-opacity=".18" stroke-width="1"/>'+''.join(sr(a,b_) for a in (X+7,X+49) for b_ in (Y+7,Y+85))
    o+=f'<path d="M{x-7} {Y+20}H{x+7}L{x+5} {y}H{x-5}Z" fill="url(#blk)" stroke="#2f210c" stroke-width=".6" filter="url(#pc)"/><path d="M{x-3} {Y+31}H{x+3}M{x-3} {Y+34}H{x+3}M{x-3} {Y+37}H{x+3}" stroke="#4a3414" stroke-width=".7" opacity=".7"/>'
    o+=f'<rect x="{x-21}" y="{Y+11}" width="42" height="15" rx="2.500" fill="url(#zlt)" stroke="#2f210c" stroke-width=".6" filter="url(#pc)"/>'+sr(x-14.5,Y+18.5,3.2)+sr(x+14.5,Y+18.5,3.2)+f'<text class="os" x="{x}" y="{Y+21.3}" text-anchor="middle" style="font-size:7px;font-weight:700;letter-spacing:.5px" fill="#3a2810">P.R.L.</text>'
    r=19; a=r*.4; return o+f'<g transform="translate({x} {y})"><circle r="{r}" fill="url(#emB)" filter="url(#wn)" stroke="#0c0806" stroke-width=".6"/><circle r="{r*.78}" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="1.400"/><circle r="{r*.76}" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width=".8" cy=".8"/><path d="M-{a} 0H{a}M0 -{a}V{a}" stroke="#f3e4c2" stroke-width="{r*.19}" stroke-linecap="round"/><path d="M-{r*.62} -{r*.52}A{r*.82} {r*.82} 0 0 1 {r*.12} -{r*.8}" stroke="#fff" stroke-width="1.800" opacity=".42" fill="none" stroke-linecap="round"/></g>'
def skora_drewno(w,h):
    rng=np.random.default_rng(3); W2,H2=int(w*8),int(h*8); y,x=np.mgrid[0:H2,0:W2]/8.; f=G(rng.standard_normal((H2,W2)),(60,2.2)); f/=f.std(); g2=G(rng.standard_normal((H2,W2)),(26,.8)); g2/=g2.std(); u=np.sin((x+f*1.1+.6*np.sin(y/23))*1.15)*.5+.35*f+.3*g2
    M_=Image.new('L',(W2,H2),0); ImageDraw.Draw(M_).rounded_rectangle((0,0,W2-1,H2-1),40,fill=255); m=np.asarray(M_,float)/255; d=DT(np.pad(m>.5,1))[1:-1,1:-1]/8; k=np.array((84,48,28.))*(1+.17*u)[...,None]; k*=(1-.35*np.clip(1-d/2,0,1))[...,None]; k*=(1.12-.25*y/h)[...,None]
    return Image.fromarray(np.dstack([np.clip(k,0,255),m*255]).astype('uint8'),'RGBA')
kwity.DK+='''<svg width="0" height="0" style="position:absolute"><defs><radialGradient id="cel" cx=".45" cy=".35" r=".75"><stop offset="0" stop-color="#f7ebcb"/><stop offset=".6" stop-color="#e6d2a4"/><stop offset="1" stop-color="#b8945c"/></radialGradient><linearGradient id="blk"><stop offset="0" stop-color="#7a5a28"/><stop offset=".3" stop-color="#f0dcab"/><stop offset=".55" stop-color="#c09a55"/><stop offset="1" stop-color="#6b4b1e"/></linearGradient><filter id="roz2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2"/></filter></defs></svg>'''
def baza(k,seed,zg,dx=281,pas=()):
    def ms(d,s): d.rounded_rectangle((0,0,362*s,180*s),1.5*s,fill=255); dziury(d,s,dx,3,180)
    return pap_(k,ms,seed,zg=zg,gil=((150,96,60),(4,8,276,172),.17),st=1.1,pasy=pas)
Z4=('ZADZWONIĆ DO URZĘDU','ODEBRAĆ PACZKĘ','PODLAĆ KWIATY')
def dol(x1=12,x2=270,yy=136): return L(x1,yy,x2,yy,s=.8)+L(188,yy,188,168,s=.8)+O(20,yy+11,'STOŁÓWKA DONOSI',7.5,BR,w=500,ls=.8)+O(196,yy+11,'NAWYKI',7.5,BR,w=500,ls=.8)
DN=lambda: M(20,162,'Gulasz z kaszą',14.5,KR)+M(196,162,'1 z 3',14.5)
def v1():
    o=baza('v1',3,(('x',140,.9),('y',92,.6)))
    t=f'<rect x="9" y="9" width="264" height="162" fill="none" stroke="{l}" stroke-width="1.600"/><rect x="12" y="12" width="258" height="156" fill="none" stroke="{l}" stroke-width=".5"/>'+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()
    t+=O(321,120,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(293,145,349,145,s=.7); o+=DR(t)
    for i,(x,ro) in enumerate(((19,-.5),(22,.4),(18,-.25))): o+=tasma('v1',i,x,49.5+i*20.8,Z4[i],ro=ro)
    o+=tasma('v1',3,20,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,.4)+M(262,34,'№ 0365',13.5,KR,'end')+DN()+O(321,139,'31 XII',16.5,KR,'middle')+M(321,157,'1 szt.',11,BR,'middle',400).replace('1 szt.','')
    return o+znaczek(292,23,58,72,2)+telegram.datownik(296,150,0.01,0,0,'lx')
def v2():
    o=baza('v2',43,(('y',90,.8),),pas=((9,9,273,40,(124,27,21),.96),))
    t=f'<rect x="9" y="9" width="264" height="162" fill="none" stroke="{l}" stroke-width="1.400"/>'+S_(20,33,'TELEGRAM',23,'#f3e4c2',ls=2)+dol(9,273)+O(320,166,'DOPISZ',9.5,KR,'middle',ls=1); o+=DR(t)
    for i,(z,ro) in enumerate(zip(Z4+('I JESZCZE 2 SPRAWY',),(.3,-.3,.2,-.2))): # paski równe, na całą szerokość
        ps=lambda d,s: d.polygon([(a*s,b*s) for a,b in ((.8,0),(245.5,.3),(246,17.3),(0,17.5))],fill=255)
        o+=f'<g transform="rotate({ro} 141 {54+i*21.5})">'+pl(f'v2p{i}',lambda i=i: arkusz(246,17.5,ps,(242,232,206),(150,108,62),170+i,st=.5),18,46.5+i*21.8,246,17.5,'ws')+M(26,59.5+i*21.8,z,14.5 if i<3 else 12.5,CZ if i<3 else BR,w=700 if i<3 else 400)+'</g>'
    o+=M(264,31,'№ 0365',13.5,'#f3e4c2','end')+DN()+datownik(320,46,30,-10,.85,'lv2')
    return o+klawisz(320,124,24)
def v3():
    o=baza('v3',61,(('x',96,.8),('y',128,.5)))
    na=''.join(f'<path d="M{x} {y+sy*13}V{y+sy*4}Q{x+sx*4} {y+sy*4} {x+sx*4} {y}H{x+sx*13}" fill="none" stroke="{l}" stroke-width="1.500"/>' for x,y,sx,sy in ((9,9,1,1),(273,9,-1,1),(9,171,1,-1),(273,171,-1,-1)))
    t=na+L(22,9,260,9,l,1.5)+L(22,171,260,171,l,1.5)+L(9,22,9,158,l,1.5)+L(273,22,273,158,l,1.5)+S_(141,34,'TELEGRAM',24,l,'middle',4)+''.join(L(a,yy,b,yy,l,.8) for a,b in ((22,46),(236,260)) for yy in (23,26.5,30))+L(20,42,262,42,l,.6)+dol(20,262)+O(320,24,'NADANO DNIA',7.5,BR,'middle',500,.7)+O(320,165,'DOPISZ',9.5,KR,'middle',ls=1); o+=DR(t)
    for i,(x,ro) in enumerate(((19,.6),(28,-.7),(18,.4))): o+=tasma('v3',i,x,48+i*21,Z4[i],ro=ro,rw=True)
    o+=tasma('v3',3,24,111.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,-.4,True)+M(262,126,'№ 0365',12.5,KR,'end')+DN()+O(320,42,'31 XII',16.5,KR,'middle')
    return o+klucz(320,125)
def zdj2(plik,kom):
    import subprocess,time
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1); k=2.35
    try:
        h=''.join(f'<div><b>{t}</b><svg viewBox="-6 -8 374 196" width="{374*k}" height="{196*k}" style="overflow:visible;display:block;margin-bottom:12px">{f()}</svg></div>' for t,f in kom)
        open('/home/claude/wid/_kw.html','w').write(f"<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}{FN}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}body{{margin:0;background:#8a857c}}#o{{padding:22px 26px 14px;width:max-content}}#o b{{display:block;font:700 28px Os,Oswald;color:#f6efde;margin:4px 0 6px}}</style>{D3}{mech.DM}{DE}{DEZ}{kwity.DK}<div id=o>{h}</div>")
        with sync_playwright() as p: b=p.chromium.launch(); g=b.new_page(viewport={'width':1000,'height':1600},device_scale_factor=1.5); g.goto('http://localhost:8790/_kw.html'); g.wait_for_timeout(2000); g.locator('#o').screenshot(path=plik); b.close()
    finally: srv.kill()
if __name__=='__main__': zdj2('/home/claude/Telegram - inne plusy.png',(('1  Plus jako znaczek pocztowy',v1),('2  Plus jako klawisz maszyny do pisania',v2),('3  Plus jako klucz telegrafu',v3)))
