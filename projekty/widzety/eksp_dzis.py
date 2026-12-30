# Eksport grafiki strony Dziś: ilustracje rastrowe gazety, szuflada notatnika
import io,os,subprocess,time
import gaz
from gaz import *
import notat6
from przep import CSS as C_1,CSSB as C_1B,C2 as C_2,DP
import notat3
from playwright.sync_api import sync_playwright
from PIL import Image
G='/home/claude/p.r.l-planer-robot-lokalnych/grafika/'
W=lambda s,bg='gs': f'<svg viewBox="0 0 200 140" preserveAspectRatio="xMidYMid slice"><rect width="200" height="140" fill="url(#{bg})"/>{s}</svg>'
st='<rect y="104" width="200" height="36" fill="#7a7a7a"/><rect y="104" width="200" height="3" fill="#333"/>'
par=''.join(f'<path d="M{x} 44C{x-9} 32 {x+9} 28 {x} 14" stroke="#f5f5f5" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (82,100,118))
pop=lambda x,y,s,k,w: f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 60C-34 24 -18 12 0 12S34 24 34 60Z" fill="{k}"/><rect x="-7" y="0" width="14" height="18" fill="#c9c9c9"/><ellipse cx="0" cy="-10" rx="15" ry="19" fill="url(#gp)"/><path d="{w}" fill="#2a2a2a"/></g>'
SC={
'archeologia':gaz.scena(),
'jedzenie':W(st+par+'<path d="M52 58H148V96Q148 112 132 112H68Q52 112 52 96Z" fill="url(#ga)"/><rect x="46" y="52" width="108" height="9" rx="4" fill="#3a3a3a"/><path d="M40 70h12v10h-12zM148 70h12v10h-12z" fill="#2c2c2c"/><path d="M58 66V96" stroke="#fff" stroke-width="5" opacity=".6"/><circle cx="26" cy="100" r="12" fill="url(#gp)"/><circle cx="176" cy="98" r="14" fill="url(#gp)"/><path d="M176 84q2 -8 9 -9" stroke="#222" stroke-width="3" fill="none"/>'),
'zdrowie':W(st+'<path d="M100 108C60 82 52 58 66 44C78 34 94 40 100 54C106 40 122 34 134 44C148 58 140 82 100 108Z" fill="url(#ga)"/><path d="M20 78H72L82 58L96 98L108 66L114 78H182" stroke="#fff" stroke-width="7" fill="none"/><path d="M20 78H72L82 58L96 98L108 66L114 78H182" stroke="#1a1a1a" stroke-width="3" fill="none"/><g transform="translate(164 112) rotate(-20)"><rect x="-18" y="-7" width="36" height="14" rx="7" fill="#efefef" stroke="#222" stroke-width="1.500"/><path d="M0 -7h11a7 7 0 0 1 0 14H0Z" fill="#333"/></g>'),
'ludzie':W(pop(62,56,1.35,'#3b3b3b','M-16 -12C-18 -36 18 -36 16 -12C10 -20 -8 -22 -16 -12Z')+pop(140,60,1.3,'#8d8d8d','M-17 6C-22 -38 22 -38 17 6C14 -8 10 -16 0 -17S-14 -8 -17 6Z')),
'kosmos':W(''.join(f'<circle cx="{(i*47)%200}" cy="{(i*31)%96}" r="{1.2+i%3*.7}" fill="#fff"/>' for i in range(34))+'<circle cx="138" cy="44" r="27" fill="url(#gp)"/><ellipse cx="138" cy="46" rx="46" ry="9" fill="none" stroke="#e8e8e8" stroke-width="4" transform="rotate(-16 138 46)"/><path d="M0 122Q100 96 200 122V140H0Z" fill="#6e6e6e"/><g transform="translate(58 96) rotate(-38)"><rect x="-16" y="-10" width="62" height="19" fill="url(#ga)"/><rect x="44" y="-13" width="10" height="25" fill="#d0d0d0"/></g><path d="M58 98L42 132M58 98L74 132M58 98V134" stroke="#111" stroke-width="5"/>','gn'),
'zwierzeta':W('<path d="M0 108Q60 92 120 104T200 98V140H0Z" fill="#7a7a7a"/><path d="M58 128V92C48 84 48 68 62 64H112C120 60 124 50 124 42L118 30L126 36L128 24L134 36L146 24L142 40L154 46L156 54L142 56C140 74 136 84 128 92V128H120V98H72V128Z" fill="url(#ga)"/><path d="M128 30C120 18 110 14 104 4M114 14L104 16M136 28C142 16 152 12 156 2M147 14L158 15" stroke="#1a1a1a" stroke-width="3.500" fill="none"/><circle cx="143" cy="44" r="2" fill="#fff"/><path d="M14 112V70M14 84L2 72M14 80L26 66" stroke="#333" stroke-width="5"/>'),
'rosliny':W('<path d="M0 118H200V140H0Z" fill="#5a5a5a"/><path d="M100 122V56" stroke="#1c1c1c" stroke-width="5"/>'+''.join(f'<path d="M100 {y}C{100+s*16} {y-24} {100+s*46} {y-26} {100+s*58} {y-12}C{100+s*44} {y+6} {100+s*18} {y+8} 100 {y}Z" fill="url(#{"ga" if s>0 else "gp"})"/><path d="M100 {y}L{100+s*50} {y-13}" stroke="#eee" stroke-width="1.600"/>' for s,y in ((1,104),(-1,92),(1,78),(-1,66)))+'<path d="M100 58C86 44 90 24 100 14C110 24 114 44 100 58Z" fill="url(#gm)"/>'),
'technika':W('<g transform="translate(74 72)">'+''.join(f'<rect x="-9" y="-50" width="18" height="20" fill="#3c3c3c" transform="rotate({i*36})"/>' for i in range(10))+'<circle r="39" fill="url(#ga)"/><circle r="15" fill="#efefef"/></g><g transform="translate(146 92)">'+''.join(f'<rect x="-7" y="-36" width="14" height="16" fill="#222" transform="rotate({i*45+14})"/>' for i in range(8))+'<circle r="27" fill="url(#gp)"/><circle r="9" fill="#2a2a2a"/></g>'),
'pogoda':W('<circle cx="52" cy="42" r="22" fill="#fff"/><path d="M0 112L44 66L70 92L112 48L160 100L200 76V140H0Z" fill="url(#gm)"/><path d="M112 48L98 63L108 70L116 62L128 66Z" fill="#fff"/><path d="M92 40C92 26 112 22 118 32C130 20 152 28 150 42C166 42 166 60 150 60H98C82 60 80 42 92 40Z" fill="#f4f4f4" stroke="#555" stroke-width="1.500"/>'),
'fizyka':W('<rect y="112" width="200" height="28" fill="#6a6a6a"/>'+''.join(f'<ellipse cx="100" cy="60" rx="76" ry="24" fill="none" stroke="#1a1a1a" stroke-width="4" transform="rotate({a} 100 60)"/>' for a in (0,60,120))+'<circle cx="100" cy="60" r="16" fill="url(#gp)"/><circle cx="176" cy="60" r="6" fill="#111"/><circle cx="62" cy="-5" r="6" fill="#111"/><circle cx="62" cy="126" r="6" fill="#111"/>'),
'historia':W(st+'<path d="M24 104L36 34H60L64 104Z" fill="url(#ga)"/><rect x="18" y="26" width="52" height="10" fill="#444"/><rect x="16" y="100" width="56" height="8" fill="#333"/><path d="M36 42V100M46 42V100M55 42V100" stroke="#fff" stroke-width="2.500" opacity=".55"/><path d="M92 62C108 52 126 54 136 64C146 54 166 52 182 62V112C166 104 146 104 136 114C126 104 108 104 92 112Z" fill="#f3f3f3" stroke="#222" stroke-width="2.500"/><path d="M136 64V114" stroke="#222" stroke-width="3"/>'+''.join(f'<path d="M100 {y}q16 -7 28 1M146 {y+1}q14 -8 28 -1" stroke="#444" stroke-width="2.500" fill="none"/>' for y in (72,81,90,99))),
'nauka':W(st+'<path d="M58 110H122V102H104C122 92 124 66 106 54L100 62C110 70 108 88 92 94H58Z" fill="#2c2c2c"/><g transform="rotate(-24 92 48)"><rect x="82" y="10" width="20" height="56" fill="url(#ga)"/><rect x="86" y="0" width="12" height="12" fill="#222"/><rect x="85" y="66" width="14" height="13" fill="#444"/></g><rect x="52" y="84" width="38" height="6" fill="#1c1c1c"/><path d="M148 52H164V70L182 104Q184 112 174 112H138Q128 112 130 104L148 70Z" fill="#efefef" stroke="#222" stroke-width="2.500"/><path d="M141 86H171L180 104Q182 109 174 109H138Q131 109 133 104Z" fill="#555"/><circle cx="150" cy="96" r="3" fill="#fff"/><circle cx="160" cy="102" r="2" fill="#fff"/><rect x="145" y="48" width="22" height="6" fill="#222"/>'),
}
if __name__=='__main__':
    q=notat6.g(); h,sv=q
    DEFS=DG.replace('</defs>','<linearGradient id="gn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1c1c"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient></defs>',1)
    src=open('notat4.py').read(); 
    from kalwid2 import DEF as DD
    open('bud.html','w').write(f'<!doctype html><meta charset=utf8><style>{C_1}{C_1B}{C_2}{CG}body{{margin:0;background:#fff}}.poj{{display:inline-block}}#szu{{display:block;overflow:visible}}</style>{DD}{DEFS}{"".join(f"<div class=poj id=r-{k}>{ras(200,136,s,chr(32),2.5)}</div>" for k,s in SC.items())}<div id="szub" style="width:370px;padding:0"><svg id="szu" viewBox="0 0 370 {h}" width="370" height="{h}">{sv}</svg></div>')
    S=subprocess.Popen(['python3','-m','http.server','8790'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':840,'height':1000},device_scale_factor=3); g.goto('http://localhost:8790/bud.html'); g.wait_for_timeout(900); ims=[]
        for k in SC:
            i=Image.open(io.BytesIO(g.locator(f'#r-{k}').screenshot())).convert('L').resize((520,354),Image.LANCZOS); i.save(f'{G}gaz-{k}.webp',quality=60,method=6); ims.append(i)
        g.evaluate("document.body.style.background='transparent'"); z=Image.open(io.BytesIO(g.locator('#szu').screenshot(omit_background=True))); z.save(f'{G}szuflada.webp',quality=86,method=6); print(z.size,z.mode,z.getextrema()[-1]); b.close()
    S.kill()
    o=Image.new('RGB',(4*360,3*250+560),'#d8cdb8')
    for n,i in enumerate(ims): o.paste(i.resize((350,238)),(n%4*360,n//4*250))
    z=z.convert('RGBA').resize((1000,1000*z.height//z.width)); o.paste(z,(100,760),z); o.save('z1.png')
