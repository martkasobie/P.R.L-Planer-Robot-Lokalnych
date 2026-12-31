# Widżety "kwity": Meldunek = telegram, Dyscyplina = pasek biletów. Tła, taśma i opis w widzety.json.
import json,io,os,time,subprocess
import telegram4
from telegram4 import *
from playwright.sync_api import sync_playwright
A='/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/'; NOD=A+'res/drawable-nodpi/'; m=6; H=180
def meldunek():
    o=baza('w3',137,(('x',150,.9),('y',92,.6)))
    t=rama()+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()+O(320,24,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(294,49,346,49,s=.7)
    h=w4(); i=h.rindex('<g filter="url(#olo)">'); return o+DR(t)+h[i:]
def bilety(odl):
    def ms(d,s):
        d.rectangle((0,0,264*s,180*s),fill=255)
        for x in (0,138,201,264): dziury(d,s,x,2.8,180,1.4,5.8)
    o=pl('bil',lambda: arkusz(264,180,ms,KRAFT,BRUD,41,(('x',70,.6),),(),1.0,gil=((168,84,52),(6,6,258,174),.17),pasy=((7,8,131,30,(124,27,21),.97),(145,8,194,30,(84,67,48),.92),(208,8,257,30,(84,67,48),.92))),0,0,264,180)
    t=O(69,24,'BILET DYSCYPLINY',13,'#f6ead0','middle',ls=.8)+O(169.5,23.5,'BILET',11,'#f6ead0','middle',ls=1)+O(232.5,23.5,'BILET',11,'#f6ead0','middle',ls=1)
    for x,w in ((7,124),(145,49),(208,49)): t+=f'<rect x="{x}" y="8" width="{w}" height="164" fill="none" stroke="{CZ}" stroke-width="1"/>'
    t+=L(7,84,131,84,s=.7)+L(7,134,131,134,s=.7)+O(14,44,'POZOSTAŁO' if odl else 'NASTAWIONO',7.5,BR,w=500,ls=.9)+O(14,146,'SKASOWANO',7.5,BR,w=500,ls=.9)+O(124,146,'SERIA',7.5,BR,'end',500,.9)
    return o+DR(t+''.join(O(x,166,'KASOWAĆ',6.5,BR,'middle',500,.6)+L(x-19,157,x+19,157,s=.6) for x in (169.5,232.5)))
def tasma_():
    W_=330
    def ms(d,z):
        rng=np.random.default_rng(93); a=[(rng.uniform(0,2.2),j*17.5/8) for j in range(9)]; b=[(W_-rng.uniform(0,2.2),j*17.5/8) for j in range(9)]; d.polygon([(p*z,r*z) for p,r in a+b[::-1]],fill=255)
    return pl('tas',lambda: arkusz(W_,17.5,ms,(242,232,206),(150,108,62),77,st=.5),0,0,W_,17.5,'ws')
def foto(b,tr,x,y,w,h,sk=3):
    open('_e.html','w').write(f"<!doctype html><html lang=pl><meta charset=utf8><style>{CSS}{CSSB}{C2}{FN}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}html,body{{background:transparent!important;margin:0;padding:0}}</style>{D3}{mech.DM}{DE}{DEZ}{kwity.DK}<svg style='position:absolute;left:0;top:0;width:{w}px;height:{h}px' viewBox='{x} {y} {w} {h}'>{tr}</svg>")
    g=b.new_page(viewport={'width':math.ceil(w),'height':math.ceil(h)},device_scale_factor=sk); g.goto('http://localhost:8790/_e.html'); g.wait_for_timeout(1200); im=Image.open(io.BytesIO(g.screenshot(omit_background=True))); g.close(); return im
def N(id,x,y,fs,kr_,b_,k,**d): return dict(dict(id=id,x=x+m,y=y+m,fs=fs,kr=kr_,b=b_,k='rgb(%d, %d, %d)'%tuple(int(k[i:i+2],16) for i in (1,3,5)),ls=0,r=0,sr=0,mx=0,f=''),**d)
if __name__=='__main__':
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(); z=lambda n,im: im.save(NOD+n+'.webp',quality=86,method=6)
            z('w_kwity_m',foto(b,meldunek(),-m,-m,374,192)); z('w_kwity_d',foto(b,bilety(0),-m,-m,276,192)); z('w_kwity_dr',foto(b,bilety(1),-m,-m,276,192)); z('w_kwity_tasma',foto(b,tasma_(),-3,-3,336,24,sk=4)); b.close()
    finally: srv.kill()
    J=A+'assets/widzety.json'; sp=json.load(open(J)); C_='Courier'; Os_='Oswald'
    ps=lambda id,x,y,fs,b_,k,r: N(id,x+7,y+13,fs,C_,b_,k,f='pasek',r=r,mx=230)
    sp['kwity']['m']=dict(pola=[N('data',320,42.5,16.5,Os_,1,KR,a='middle'),N('numer',262,34,13.5,C_,1,KR,a='end'),ps('z1',19,49.5,14.5,1,CZ,-.5),ps('z2',25,70.3,14.5,1,CZ,.5),ps('z3',18,91.1,14.5,1,CZ,-.3),ps('wiecej',20,112.5,12.5,0,BR,.4),N('obiad',20,162,14.5,C_,1,KR,mx=163),N('nawyki',196,162,14.5,C_,1,CZ,mx=72)],plus=[288+m,142+m,66,27],w=374,h=192)
    for k in ('d','dr'): sp['kwity'][k]=dict(pola=[N('nazwa',69,99,15,C_,1,CZ,a='middle',f='lam',lh=14.5,mx=116),N('stan',69,128,10.5,C_,0,BR,a='middle',mx=116),N('licznik',14,164,15,C_,1,KR),N('numer',124,164,14,C_,1,KR,a='end')]+[x for i,X in ((1,169.5),(2,232.5)) for x in (N(f'b{i}g',X,52,16,Os_,1,CZ,a='middle',f='bez',mx=45),N(f'b{i}n',X,78,11.5,Os_,0,CZ,a='middle',f='lam',lh=13.5,mx=44))],rys=[dict(t='dziurki',nr=i,cx=x+m,cy=126+m) for i,x in ((0,169.5),(1,232.5))],cyf=dict(x=11+m,y=77+m,w=116,fs=34,k='rgb(150, 32, 26)'),w=276,h=192)
    json.dump(sp,open(J,'w'),ensure_ascii=False,separators=(',',':')); os.system(f'ls -la {NOD}w_kwity*')
