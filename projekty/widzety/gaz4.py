import gaz3, math; from gaz3 import *
import subprocess,time
C4=CSS+'''
.f2{position:relative;overflow:hidden;border-radius:1px 1px 9px 9px;padding:12px 13px 0 14px}
.z:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 80%,rgba(255,250,235,.35) 89%,rgba(90,66,36,.18) 95%,rgba(60,42,20,.62) 100%),linear-gradient(90deg,rgba(70,50,26,.2),transparent 5%,transparent 48.6%,rgba(80,58,30,.14) 49.8%,rgba(255,252,240,.36) 50.6%,transparent 53%,transparent 96%,rgba(70,50,26,.16));pointer-events:none}
.n1 .f2 h4{margin:7px 0 6px;font:700 20px/1.13 Oswald;text-transform:uppercase;letter-spacing:-.1px}
.ryc{display:block;width:100%;object-fit:cover;mix-blend-mode:multiply;border:1.200px solid #1c1917}
.pod{font:italic 400 9px/12px 'Old Standard TT',serif;color:#2a2520;margin:2px 0 4px}
.dr+.dr.l{border-left:1px solid #1c1917;padding-left:8px}
'''
W0=warstwy([(6,4,.5,.86),(4.5,5,.2,.95),(3.2,2.6,.35,.9),(1.6,2.8,.1,.97)],1)
MT=lambda s=30.5,x='': f'<div class="mt" style="font-size:{s}px;text-align:center;margin:0 -6px;{x}">PRZEGLĄD PORANNY</div>'
IMG='grafika/gaz-archeologia.png'
def a():
    return f'''<div class="n1">{W0}<div class="f2 z pap" style="height:330px">{MT()}{GR}<img class="ryc" src="{IMG}" style="height:138px;margin-top:8px;object-position:50% 88%"><h4 style="font-size:19px;text-align:center;margin-top:8px">{NAG}</h4><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px"><div class="dr" style="height:64px">{TX[:300]}</div><div class="dr l" style="height:64px">{TX[300:600]}</div><div class="dr l" style="height:64px">{TX[600:900]}</div></div></div></div>{DOL}'''
def b():
    return f'''<div class="n1">{W0}<div class="f2 z pap" style="height:262px;padding:0"><div style="background:#8c1c1c;padding:11px 14px 9px"><div class="mt" style="color:#f3ead6;font:700 29px/1 Oswald;letter-spacing:.9px;text-align:center">PRZEGLĄD PORANNY</div></div>
    <div style="background:#1c1917;color:#efe6cf;display:flex;justify-content:space-between;padding:4px 14px;font:500 9.5px Oswald;letter-spacing:.5px"><span>ROK I • NR 366</span><span>CZWARTEK, 31 GRUDNIA</span><span style="color:#d9ad62">CENA 1 ZŁ</span></div>
    <div style="display:grid;grid-template-columns:138px 1fr;gap:11px;padding:11px 14px 0"><div><img class="ryc" src="{IMG}" style="height:122px"><div class="pod">Rys. redakcja</div><div class="dr" style="height:50px">{TX[:330]}</div></div><div><h4 style="margin:-2px 0 7px;font-size:17.5px;line-height:1.15">{NAG}</h4><div class="dr" style="height:120px">{TX[330:1100]}</div></div></div></div></div>{DOL}'''
def c():
    # dolna połowa wystaje spod górnej, róg jest zagięty
    spod=f'''<div class="pap" style="position:absolute;left:5px;right:-3px;top:18px;height:252px;transform:rotate(3.2deg);transform-origin:0 100%;border-radius:2px 2px 9px 5px;overflow:hidden;filter:brightness(.93);box-shadow:inset 0 0 0 .6px rgba(70,50,26,.5)"><div style="position:absolute;inset:8px 6px 0 10px;display:grid;grid-template-columns:1fr 1fr 1fr 62px;gap:9px">{"".join(f'<div class="dr{" l" if q else ""}" style="height:244px">{TX[q*90:]}{TX[:900]}</div>' for q in range(4))}</div></div>'''
    return f'''<div class="n1" style="margin:14px 12px 42px 0;transform:rotate(-1.6deg)">{spod}{warstwy([(3.2,3,.45,.88),(1.6,2.8,.15,.96)],1)}<div class="f2 z pap" style="height:252px;clip-path:polygon(0 0,calc(100% - 34px) 0,100% 34px,100% 100%,0 100%)">{MT(28,'text-align:left;margin:0')}<div class="gr" style="margin-right:0"><span>ROK I • NR 366</span><span>31 GRUDNIA 2026</span><span>CENA 1 ZŁ</span></div>
    <div style="display:grid;grid-template-columns:1fr 116px;gap:11px;margin-top:8px"><h4 style="margin:0;font-size:18.5px">{NAG}</h4><div><img class="ryc" src="{IMG}" style="height:92px"><div class="pod">Rys. redakcja</div></div></div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;border-top:1px solid #1c1917;padding-top:5px"><div class="dr" style="height:60px">{TX[:330]}</div><div class="dr l" style="height:60px">{TX[330:660]}</div><div class="dr l" style="height:60px">{TX[660:990]}</div></div></div>
    <svg style="position:absolute;right:-.5px;top:-.5px;filter:drop-shadow(-1.5px 2px 1.500px rgba(40,28,14,.5))" width="35" height="35"><defs><linearGradient id="rg" x1="1" y1="0" x2="0" y2="1"><stop offset=".48" stop-color="#8f7d5b"/><stop offset=".62" stop-color="#d3c6a6"/><stop offset="1" stop-color="#efe6d0"/></linearGradient></defs><path d="M0 0L35 35H7Q0 35 0 28Z" fill="url(#rg)" stroke="#8d7b58" stroke-width=".6"/></svg></div>{DOL}'''
def d():
    plam=lambda x,y,r: f'<g transform="translate({x} {y})" fill="none" stroke="#7a4a1c"><circle r="{r}" stroke-width="3.400" opacity=".34"/><circle r="{r+.9}" stroke-width="1" opacity=".62" stroke-dasharray="{r*3.6:.0f} 9 {r*1.5:.0f} 5"/><path d="M{r*.9:.1f} {r*.55:.1f}q5 4 3 8" stroke-width="2.400" opacity=".2"/></g>'
    sz='''<svg style="position:absolute;right:-9px;bottom:-15px;filter:drop-shadow(4px 7px 6px rgba(30,18,6,.55))" width="128" height="122" viewBox="0 0 128 122"><defs><radialGradient id="he" cx=".42" cy=".38"><stop offset="0" stop-color="#c8702a"/><stop offset=".55" stop-color="#96420f"/><stop offset="1" stop-color="#5a2206"/></radialGradient><linearGradient id="me" x2="1" y2="1"><stop offset="0" stop-color="#f4efe2"/><stop offset=".3" stop-color="#a39a8a"/><stop offset=".55" stop-color="#e2dac8"/><stop offset=".8" stop-color="#7d7466"/><stop offset="1" stop-color="#c9c0ae"/></linearGradient></defs>
    <path d="M22 84C-2 98 -2 118 14 119C28 120 34 108 38 98" fill="none" stroke="#5d5549" stroke-width="9" stroke-linecap="round"/><path d="M22 84C-2 98 -2 118 14 119C28 120 34 108 38 98" fill="none" stroke="url(#me)" stroke-width="6.500" stroke-linecap="round"/>
    <circle cx="66" cy="58" r="53" fill="url(#me)" stroke="#4f483e"/><g stroke="#5d5549" stroke-width="1.300" fill="none">'''+''.join(f'<path d="M{66+47*math.cos(q*math.pi/18):.1f} {58+47*math.sin(q*math.pi/18):.1f}L{66+52*math.cos((q+.5)*math.pi/18):.1f} {58+52*math.sin((q+.5)*math.pi/18):.1f}L{66+47*math.cos((q+1)*math.pi/18):.1f} {58+47*math.sin((q+1)*math.pi/18):.1f}"/>' for q in range(36))+'''</g>
    <circle cx="66" cy="58" r="46" fill="#e9e2d0" opacity=".9"/><circle cx="66" cy="58" r="46" fill="none" stroke="#fff" stroke-width="2"/><circle cx="66" cy="58" r="42" fill="url(#he)"/><circle cx="66" cy="58" r="42" fill="none" stroke="#3e1704" stroke-width="1.200" opacity=".7"/>
    <g transform="rotate(-24 60 56)"><circle cx="58" cy="60" r="19" fill="#e2b23c"/><circle cx="58" cy="60" r="16.500" fill="#f0d27c"/><g stroke="#e2b23c" stroke-width="1.700">'''+''.join(f'<path d="M58 60L{58+16*math.cos(q*math.pi/4):.1f} {60+16*math.sin(q*math.pi/4):.1f}"/>' for q in range(8))+'''</g></g>
    <path d="M33 44C38 28 52 21 66 21" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".5"/><path d="M96 26L121 4" stroke="#5d5549" stroke-width="6.500" stroke-linecap="round"/><path d="M80 46L121 4" stroke="url(#me)" stroke-width="4.200" stroke-linecap="round"/></svg>'''
    return f'''<div class="n1" style="margin-bottom:26px">{W0}<div class="f2 z pap" style="height:276px">{MT()}{GR}<h4 style="font-size:22px;margin-top:9px">{NAG}</h4><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px"><div class="dr" style="height:140px">{TX[:560]}</div><div class="dr l" style="height:140px">{TX[560:1100]}</div><div class="dr l" style="height:140px">{TX[1000:1500]}</div></div><svg style="position:absolute;inset:0" width="100%" height="100%">{plam(56,212,34)}</svg></div>{sz}</div>{DOL}'''
if __name__=='__main__':
    S=subprocess.Popen(['python3','-m','http.server','8765','-d',R],stdout=-3,stderr=-3); time.sleep(1); im=[]
    try:
        with sync_playwright() as p:
            br=p.chromium.launch()
            for f in (a,b,c,d):
                pg=strona(br,viewport={'width':390,'height':1000},is_mobile=True,has_touch=True,device_scale_factor=2.5,locale='pl-PL'); wejdz(pg)
                pg.evaluate("([h,c])=>{const s=document.createElement('style');s.textContent=c+'#gazeta-skrot{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;transform:none!important;overflow:visible!important}#gazeta-skrot:before,#gazeta-skrot:after{display:none!important}';document.head.appendChild(s);const e=document.getElementById('gazeta-skrot');window.renderGazetaSkrot=()=>{};e.innerHTML=h;window.scrollTo(0,e.getBoundingClientRect().top+scrollY-140)}",[f(),C4]); pg.wait_for_timeout(900)
                y=pg.evaluate("document.getElementById('gazeta-skrot').getBoundingClientRect().top"); pg.screenshot(path=f'/tmp/m{len(im)}.png',clip={'x':0,'y':y-50,'width':390,'height':450}); im.append(Image.open(f'/tmp/m{len(im)}.png').convert('RGB')); print(pg.errs)
    finally: S.kill()
    F=lambda z: ImageFont.truetype(R+'apk/android/app/src/main/res/font/oswald_gruby.ttf',z); w0,h0=im[0].size
    O=Image.new('RGB',(2*(w0+40)+40,2*(h0+130)+30),'#4a4643'); dr=ImageDraw.Draw(O)
    for i,(t,q) in enumerate(zip(('1A  Duża rycina','1B  Czerwona winieta','1C  Uchylona, z zagiętym rogiem','1D  Ze szklanką herbaty'),im)): x,y=40+i%2*(w0+40),i//2*(h0+130); dr.text((x,y+30),t,font=F(48),fill='#f6efde'); O.paste(q,(x,y+110))
    O.save('/home/claude/Przeglad Poranny - zlozona na pol.png'); O.resize((1400,O.height*1400//O.width),Image.LANCZOS).save('/tmp/z.png')
