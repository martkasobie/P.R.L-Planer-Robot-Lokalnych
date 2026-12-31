import gaz5; from gaz5 import *
def krzyz(n,r=5,b=13.8,lit={}):
    cz={(0,3),(1,7),(2,1),(2,5),(2,10),(3,8),(4,3),(4,6),(0,9),(1,12),(3,13),(4,11),(0,15),(2,16),(3,18),(1,19)}
    return f'<svg width="{n*b+2:.0f}" height="{r*b+2:.0f}" style="display:block">'+''.join(f'<rect x="{1+q*b:.1f}" y="{1+w*b:.1f}" width="{b}" height="{b}" fill="{"#1c1917" if (w,q) in cz else "#ebe2ca"}" stroke="#1c1917" stroke-width=".9"/>'+(f'<text x="{8+q*b:.1f}" y="{12.3+w*b:.1f}" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="13.500" fill="#a3251c">{lit[(w,q)]}</text>' if (w,q) in lit else '') for w in range(r) for q in range(n))+'</svg>'
def slowo(w,q,s): return {(w,q+i):z for i,z in enumerate(s)}
CIE=lambda k: f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,28,14,.3) {k-6}%,rgba(40,28,14,.38) {k}%,rgba(40,28,14,.06) {k+9}%,rgba(60,42,20,.28))"></div>'
def szkl(poz,sk=.875): return SZ.replace('right:-9px;bottom:-15px',poz).replace('width="128" height="122"',f'width="{128*sk:.0f}" height="{122*sk:.0f}"',1)
def slad(x,y,r=30): return f'<g transform="translate({x} {y})" fill="none" stroke="#7a4a1c"><circle r="{r}" stroke-width="3.400" opacity=".3"/><circle r="{r+1}" stroke-width="1" opacity=".55" stroke-dasharray="{r*3.6:.0f} 9 {r*1.5:.0f} 5"/></g>'
WAR=lambda t: f'<svg style="position:absolute;left:0;top:0;overflow:visible;z-index:2" width="322" height="262">{t}</svg>'
CZ=lambda t,o=.82: f'<g fill="none" stroke="#b02a20" stroke-linecap="round" stroke-linejoin="round" opacity="{o}">{t}</g>'
OWAL=CZ('<path d="M8 122C0 90 28 70 92 67C164 64 204 82 207 126C210 172 180 188 106 190C38 192 7 174 5 130C4 102 20 80 48 71" stroke-width="2.200" transform="translate(105 129) scale(1.045 1.07) translate(-105 -127)"/>')
def olowek(poz,rot,dl=150):
    return f'''<svg style="position:absolute;{poz};transform:rotate({rot}deg);filter:drop-shadow(2px 4px 2.500px rgba(30,18,6,.55));overflow:visible" width="{dl}" height="14" viewBox="0 0 {dl} 14"><path d="M20 1H{dl-6}Q{dl} 1 {dl} 7T{dl-6} 13H20Z" fill="#8c1c1c"/><path d="M20 1H{dl-5}Q{dl-2} 1 {dl-1} 4.600H20Z" fill="#b8402f"/><path d="M20 9.600H{dl-1}Q{dl-2} 13 {dl-6} 13H20Z" fill="#5f1010"/><path d="M20 3.400H{dl-8}" stroke="#e09a80" stroke-width=".8" opacity=".8"/><path d="M20 1L1 7L20 13Q17 11 20 9.400Q16.500 7 20 4.800Q17 3 20 1Z" fill="#dcb884"/><path d="M20 9.500L4 7.900L1 7L20 13Q17 11 20 9.500Z" fill="#a9824c"/><path d="M1 7L7.600 4.900Q6.400 7 7.600 9.100Z" fill="#a3251c"/><rect x="{dl-13}" y=".9" width="4" height="12.200" fill="#d9ad62"/><text x="{dl-74}" y="9.400" font-family="Oswald" font-weight="500" font-size="6.400" letter-spacing="1" fill="#e6c98d">SPOŁEM 1966</text></svg>'''.replace('SPOŁEM 1966','BIUROWY 2B')
TR=lambda h=80: f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;border-top:1px solid #1c1917;padding-top:5px;margin-top:11px">{kol(3,h)}</div>'
NW=nr(17.5,88,110).replace("gap:11px;margin-top:8px","gap:16px;margin-top:12px;padding-left:5px")
def zloz(sp,pr,poza,dol=58,rot=-1.5): return f'<div class="n1" style="margin:14px 12px {dol}px 0;transform:rotate({rot}deg)">{sp}{pr}{poza}</div>{DOL}'
def w1(): # krzyżówka na całej szerokości, wąski pasek pod gazetą
    sp=spod(f'<div style="position:absolute;left:11px;bottom:8px">{krzyz(22,5,13.8,{**slowo(3,1,"PLAN"),**slowo(4,7,"CZAS")})}</div>{CIE(84)}',20,276,2.4)
    return zloz(sp,przod(NW+TR()+WAR(OWAL+slad(74,240,27)),262),szkl('right:-14px;bottom:-40px'))
def w2(): # nagłówek podkreślony, krzyżówka wystaje z prawej
    sp=spod(f'<div style="position:absolute;right:7px;bottom:9px">{krzyz(14,8,13.8,{**slowo(7,4,"KAWA"),**slowo(6,9,"DOM")})}</div><div style="position:absolute;left:10px;bottom:0;width:100px"><div class="dr" style="height:52px">{TX[100:600]}</div></div>{CIE(82)}',16,284,5.2,'left:9px;right:1px')
    pod=CZ('<path d="M9 78Q3 80 4 98Q5 120 3 127Q1 131 -1 132Q3 133 3.500 140Q5 152 4 170Q4 184 10 186" stroke-width="2.200"/><path d="M14 191q78 -6 172 -3q-70 1 -122 5" stroke-width="2.200"/>')
    return zloz(sp,przod(NW+TR()+WAR(pod+slad(262,232,28)),262),szkl('left:-13px;bottom:-42px'),66)
def w3(): # zakreślony nagłówek i ołówek leżący na gazecie
    sp=spod(f'<div style="position:absolute;left:12px;bottom:8px">{krzyz(12,5,13.8,{**slowo(4,0,"PRL"),**slowo(3,4,"PLAN")})}</div><div style="position:absolute;left:190px;right:8px;bottom:0"><div class="dr" style="height:52px">{TX[300:900]}</div></div>{CIE(84)}',20,278,2.6)
    return zloz(sp,przod(NW+TR()+WAR(OWAL+slad(150,232,25)),262),olowek('left:18px;bottom:2px',-9,152)+szkl('right:-14px;bottom:-40px'))
def w4(): # wykrzykniki na marginesie, ołówek na krzyżówce
    sp=spod(f'<div style="position:absolute;left:10px;bottom:9px">{krzyz(16,6,13.8,{**slowo(5,1,"GAZETA")})}</div>{CIE(80)}',20,292,1.9)
    zn=CZ('<path d="M12 189q80 -6 176 -3q-70 0 -120 5" stroke-width="2.200"/><path d="M200 80q1 26 -.5 58M199.500 152v1.500" stroke-width="3.200"/>')
    return zloz(sp,przod(NW+TR()+WAR(zn+slad(66,236,27)),258),olowek('left:96px;bottom:-33px',-5,140)+szkl('right:-14px;bottom:-44px'),68)
if __name__=='__main__':
    S=subprocess.Popen(['python3','-m','http.server','8765','-d',R],stdout=-3,stderr=-3); time.sleep(1); im=[]
    try:
        with sync_playwright() as p:
            br=p.chromium.launch()
            for f in (w1,w2,w3,w4):
                pg=strona(br,viewport={'width':390,'height':1000},is_mobile=True,has_touch=True,device_scale_factor=2.5,locale='pl-PL'); wejdz(pg)
                pg.evaluate("([h,c])=>{const s=document.createElement('style');s.textContent=c+'#gazeta-skrot{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;transform:none!important;overflow:visible!important}#gazeta-skrot:before,#gazeta-skrot:after{display:none!important}';document.head.appendChild(s);const e=document.getElementById('gazeta-skrot');window.renderGazetaSkrot=()=>{};e.innerHTML=h;window.scrollTo(0,e.getBoundingClientRect().top+scrollY-140)}",[f(),C4]); pg.wait_for_timeout(900)
                y=pg.evaluate("document.getElementById('gazeta-skrot').getBoundingClientRect().top"); pg.screenshot(path=f'/tmp/j{len(im)}.png',clip={'x':0,'y':y-34,'width':390,'height':428}); im.append(Image.open(f'/tmp/j{len(im)}.png').convert('RGB')); print(pg.errs)
    finally: S.kill()
    F=lambda z: ImageFont.truetype(R+'apk/android/app/src/main/res/font/oswald_gruby.ttf',z); w0,h0=im[0].size
    O=Image.new('RGB',(2*(w0+40)+40,2*(h0+130)+30),'#4a4643'); dr=ImageDraw.Draw(O)
    for i,(t,q) in enumerate(zip(('1  Zakreślony nagłówek','2  Podkreślony nagłówek, herbata z lewej','3  Zakreślony i ołówek na gazecie','4  Wykrzyknik i ołówek na krzyżówce'),im)): x,y=40+i%2*(w0+40),i//2*(h0+130); dr.text((x,y+30),t,font=F(46),fill='#f6efde'); O.paste(q,(x,y+110))
    O.save('/home/claude/Przeglad Poranny - herbata i krzyzowka.png'); O.resize((1500,O.height*1500//O.width),Image.LANCZOS).save('/tmp/z.png')
