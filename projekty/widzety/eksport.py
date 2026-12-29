# Tła widżetów (bez napisów zmiennych), położenie napisów i czcionki dla aplikacji
import json,os,io,glob,subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
import final as F
A='/home/claude/p.r.l-planer-robot-lokalnych/apk/'; RES=A+'android/app/src/main/res/'; M=7
os.makedirs(RES+'drawable-nodpi',exist_ok=True); os.makedirs(RES+'font',exist_ok=True); os.makedirs(A+'web/widzety',exist_ok=True); os.makedirs(A+'android/app/src/main/assets',exist_ok=True)
JS='''()=>{const o={pola:[]},r=n=>Math.round(n*100)/100,kat=e=>{let a=0;for(;e&&e.nodeType===1;e=e.parentElement){const t=getComputedStyle(e).transform;if(t&&t!=='none'){const m=new DOMMatrix(t);a+=Math.atan2(m.b,m.a)}}return r(a*180/Math.PI)};
document.querySelectorAll('.dyn').forEach(e=>{const c=getComputedStyle(e),tl=e.innerHTML,p={id:e.dataset.id,f:e.dataset.f||'',mx:+e.dataset.mx||0,fs:parseFloat(c.fontSize),k:c.color,kr:c.fontFamily.replace(/"/g,''),b:+c.fontWeight>=600?1:0,ls:c.letterSpacing==='normal'?0:r(parseFloat(c.letterSpacing)/parseFloat(c.fontSize)*1e2)/1e2,r:kat(e),sr:c.textAlign==='center'?e.offsetWidth:0};
 if(p.f==='tasma'){const b=e.getBoundingClientRect();p.tlo=c.backgroundColor;p.box=[r(b.x),r(b.y),r(b.height),parseFloat(c.paddingLeft)]}
 const w=e.style.width; e.style.width=e.offsetWidth+'px'; e.style.textAlign='left'; e.innerHTML='<span style="display:inline-block;width:0;height:0"></span>'; const q=e.firstChild.getBoundingClientRect(); p.x=r(q.x);p.y=r(q.y); e.innerHTML=tl;e.style.width=w;e.style.textAlign=''; o.pola.push(p)});
const b=document.querySelector('.bebd'); if(b){const q=b.getBoundingClientRect();o.beb=[r(q.x),r(q.y),+b.dataset.w,+b.dataset.h]}
const z=document.querySelector('.pls'); if(z){const q=z.getBoundingClientRect();o.plus=[r(q.x),r(q.y),r(q.width),r(q.height)]} return o}'''
spec={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for sid,_,_,_,kl,fn in F.STYLE:
        spec[sid]={}
        for kod,nr,(w,h) in (('m',0,(F.W,F.HM)),('j',1,(F.W,F.HJ)),('d',2,(F.WD,F.HM))):
            for dz in (range(7) if kod=='j' else [0]):
                tr=fn(dz)[nr]
                def zrob(eks):
                    pg=b.new_page(viewport={'width':w+2*M,'height':h+2*M},device_scale_factor=3)
                    open('_e.html','w').write(F.glowa()+f'<style>body{{background:transparent;margin:0}}.ek{{position:relative}}.eks .bebd{{visibility:hidden}}</style><div class="ek {kl} {"eks" if eks else ""}"><div class="w" style="position:absolute;left:{M}px;top:{M}px;width:{w}px;height:{h}px">{tr}</div></div>')
                    pg.goto('http://localhost:8790/_e.html'); pg.wait_for_timeout(450); im=Image.open(io.BytesIO(pg.screenshot(omit_background=True))); o=pg.evaluate(JS); pg.close(); return im,o
                im,o=zrob(True); o['w'],o['h']=w+2*M,h+2*M; (o['beb'].append(12.5) if sid=='szafa' and o.get('beb') else 0); klucz=kod+(str(dz) if kod=='j' else ''); spec[sid][klucz]=o
                im.save(RES+f'drawable-nodpi/w_{sid}_{klucz}.webp',quality=86,method=6)
                if dz==0:
                    pe,_=zrob(False)
                    if sid=='maszynopis': pe.resize((pe.width*2//3,pe.height*2//3),Image.LANCZOS).save(RES+f'drawable-nodpi/podglad_{kod}.webp',quality=84,method=6)
                    if kod=='m': pe.resize((330,round(330*pe.height/pe.width)),Image.LANCZOS).save(A+f'web/widzety/{sid}.webp',quality=82,method=6)
    b.close()
json.dump(spec,open(A+'android/app/src/main/assets/widzety.json','w'),ensure_ascii=False,separators=(',',':'))
# czcionki: łaciński zestaw + polskie znaki w jednym pliku
from fontTools import subset,merge
from fontTools.ttLib import TTFont
for kat,g,n in (('courier-prime',400,'courier_zwykly'),('courier-prime',700,'courier_gruby'),('oswald',500,'oswald_sredni'),('oswald',700,'oswald_gruby')):
    pl=[]
    for z in ('latin','latin-ext'):
        op=subset.Options(); op.layout_features=['kern'] if 0 else []; op.hinting=False; f=TTFont(f'node_modules/@fontsource/{kat}/files/{kat}-{z}-{g}-normal.woff2'); f.flavor=None; s=subset.Subsetter(op); s.populate(unicodes=set(f.getBestCmap())); s.subset(f)
        for t in ('GSUB','GPOS','GDEF','DSIG'): 
            if t in f: del f[t]
        q=f'_{z}.ttf'; f.save(q); pl.append(q)
    m=merge.Merger().merge(pl); m.save(RES+f'font/{n}.ttf'); c=m.getBestCmap(); print(n,os.path.getsize(RES+f'font/{n}.ttf'),all(ord(x) in c for x in 'ąćęłńóśźżĄĆĘŁŃÓŚŹŻ•…–„”0123456789:'),m['head'].unitsPerEm,m['hmtx'][c[ord('0')]])
