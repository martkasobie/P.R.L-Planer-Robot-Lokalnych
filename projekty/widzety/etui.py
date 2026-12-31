import math,io,base64,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as DT,sobel
import mech; from mech import *
W,H,S=262,178,5
def szum(rng,w,h,s): a=G(rng.standard_normal((h,w)),s,mode='wrap'); return (a-a.mean())/a.std()
def uri(im,fmt='PNG'): b=io.BytesIO(); im.save(b,fmt); return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
def skora(w,h,baza,jasna,ziarno,sila,seed=1,grzbiet=None,rog=11,rysy=60,ile=1.0):
    """Stara skóra: ziarno z komórek, starte krawędzie, rysy, pęknięcia na zgięciu. w,h w jednostkach rysunku."""
    rng=np.random.default_rng(seed); w2,h2=int(w*S),int(h*S); y,x=np.mgrid[0:h2,0:w2]
    n=int(w*h/ziarno); pk=rng.random((n,2))*[h2,w2]; d,_=cKDTree(pk).query(np.c_[(y+3*szum(rng,w2,h2,4)).ravel(),(x+3*szum(rng,w2,h2,4)).ravel()],k=2); f=(d[:,1]-d[:,0]).reshape(h2,w2)
    wys=np.clip(f/(S*.75),0,1)**.6+.12*szum(rng,w2,h2,1.5)+.25*szum(rng,w2,h2,22)*.4
    m=Image.new('L',(w2,h2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w2-1,h2-1),rog*S,fill=255); m=np.asarray(m)>0
    br=DT(np.pad(m,1))[1:-1,1:-1]/S
    wol=szum(rng,w2,h2,26)*.55+szum(rng,w2,h2,9)*.35+szum(rng,w2,h2,2.5)*.28
    st=np.clip((ile*1.55-br/5.2)+wol*.75,0,1)*np.clip(1.6-br/9,0,1)                    # starte brzegi
    st=np.maximum(st,np.clip(szum(rng,w2,h2,30)*.55+szum(rng,w2,h2,5)*.33-1.35+ile*.35,0,.75)) # łyse plamy
    if grzbiet is not None:
        g=np.abs(x/S-grzbiet); st=np.maximum(st,np.clip(1.15-np.abs(g-6.5)/2.6+wol*.5,0,.9))
    st=G(st,.9); wys=wys*(1-.75*st)
    sx,sy=sobel(wys,1),sobel(wys,0); sw=np.clip(.5-(sx*.55+sy*.8)*.085*sila,0,1)
    b,j=np.array(baza,float),np.array(jasna,float); plam=np.clip(szum(rng,w2,h2,36)*.5+.5,0,1)[...,None]
    kol=b*(.78+.36*plam); kol=kol*(1-st[...,None])+(j*(.86+.16*np.clip(wol,-1,1)[...,None]))*st[...,None]
    kol*=(.55+.9*sw)[...,None]; kol*=(1-.42*np.clip(1-wys*1.5,0,1)*(1-st))[...,None]
    r=Image.new('L',(w2,h2),0); dr=ImageDraw.Draw(r)
    for _ in range(rysy):
        a,bx,by,l=rng.normal(.5,.7),rng.random()*w2,rng.random()*h2,rng.gamma(2,8)*S*.5; pt=[(bx+l*t*math.cos(a)+rng.normal(0,.8),by+l*t*math.sin(a)+rng.normal(0,.8)) for t in np.linspace(0,1,7)]; dr.line(pt,fill=int(rng.uniform(50,190)),width=int(rng.choice([1,1,2,3])))
    r=np.asarray(r.filter(ImageFilter.GaussianBlur(.7)),float)[...,None]/255; kol=kol*(1-r*.6)+j*1.05*r*.6
    if grzbiet is not None: # zgięcie z pęknięciami
        kol*=(1-.62*np.exp(-(g/3.6)**2))[...,None]; p=Image.new('L',(w2,h2),0); dp=ImageDraw.Draw(p)
        for _ in range(60):
            cy,cx=rng.random()*h2,(grzbiet+rng.normal(0,4.5))*S; l=rng.uniform(3,11)*S/2; dp.line([(cx+t*l,cy+rng.normal(0,2.2)) for t in np.linspace(-1,1,8)],fill=int(rng.uniform(90,230)),width=int(rng.choice([1,2,2])))
        q=np.asarray(p.filter(ImageFilter.GaussianBlur(.6)),float)[...,None]/255; kol=kol*(1-.75*q); q2=np.roll(q,2,0); kol=kol+(j-kol)*q2*.28*(1-q)
    kol*=(1-.3*np.clip(1-br/1.3,0,1))[...,None]
    im=np.dstack([np.clip(kol,0,255),np.where(m,255,0)]).astype('uint8'); return Image.fromarray(im,'RGBA')
def patyna(d,baza,brud,seed=3,ile=1.0):
    rng=np.random.default_rng(seed); n=int(d*S); y,x=np.mgrid[0:n,0:n]; r=np.hypot(x-n/2,y-n/2)/(n/2)
    p=np.clip((r-.62)*1.5+szum(rng,n,n,n/12)*.22+szum(rng,n,n,n/40)*.1,0,1)*.75*ile; k=np.clip(szum(rng,n,n,2.2)-2.25,0,1)*.8*ile; p=np.clip(p+k,0,.9)[...,None]
    c=np.array(baza,float)*(1-p)+np.array(brud,float)*p; c*=(1+.02*szum(rng,n,n,1))[...,None]; return Image.fromarray(np.clip(c,0,255).astype('uint8'))
IM=lambda im,x,y,w,h,ex='': f'<image href="{uri(im)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" {ex}/>'
DE='''<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="zlt" x2="1" y2="1"><stop offset="0" stop-color="#e9d9ae"/><stop offset=".22" stop-color="#b08d4c"/><stop offset=".42" stop-color="#d8c08a"/><stop offset=".6" stop-color="#8a6a34"/><stop offset=".8" stop-color="#b99a5e"/><stop offset="1" stop-color="#5e4520"/></linearGradient>
<linearGradient id="stl" x2="1" y2="1"><stop offset="0" stop-color="#f0ece2"/><stop offset=".25" stop-color="#a39c90"/><stop offset=".45" stop-color="#d6d0c4"/><stop offset=".65" stop-color="#7c756a"/><stop offset=".85" stop-color="#b1a99b"/><stop offset="1" stop-color="#554e45"/></linearGradient>
<linearGradient id="kor" x2="0" y2="1"><stop offset="0" stop-color="#f3e6bf"/><stop offset=".5" stop-color="#a98847"/><stop offset="1" stop-color="#4c3716"/></linearGradient>
<radialGradient id="wkl" cx=".5" cy=".5" r=".5"><stop offset=".78" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0f04" stop-opacity=".55"/></radialGradient>
<linearGradient id="szk2" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".34" stop-color="#fff" stop-opacity=".05"/><stop offset=".36" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".07"/></linearGradient>
<filter id="wn" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=".6" dy="2" stdDeviation="1.800" flood-color="#120802" flood-opacity=".7"/></filter><filter id="ws" x="-40%" y="-40%" width="180%" height="180%"><feDropShadow dx=".3" dy=".8" stdDeviation=".5" flood-color="#120802" flood-opacity=".55"/></filter></defs></svg>'''
def szew(x,y,w,h,r=7,seed=2,kol='#cdb088'):
    """szew z poprzecieranymi i brakującymi ściegami"""
    rng=np.random.default_rng(seed); o=''; ob=[(x+r,y,1,0,w-2*r),(x+w,y+r,0,1,h-2*r),(x+w-r,y+h,-1,0,w-2*r),(x,y+h-r,0,-1,h-2*r)]
    for a,b,dx,dy,l in ob:
        n=int(l/6.4); k=l/n
        for i in range(n):
            t=i*k+k*.18; e=t+k*.64; o+=f'<circle cx="{a+dx*(t-.5):.1f}" cy="{b+dy*(t-.5):.1f}" r=".7" fill="#1a0d04" opacity=".75"/>'
            if rng.random()<.13: continue
            j=rng.normal(0,.22,2); o+=f'<path d="M{a+dx*t+dy*j[0]:.2f} {b+dy*t+dx*j[0]:.2f}L{a+dx*e+dy*j[1]:.2f} {b+dy*e+dx*j[1]:.2f}" stroke="{kol}" stroke-width="{rng.uniform(.8,1.35):.2f}" stroke-linecap="round" opacity="{rng.uniform(.5,.95):.2f}"/>'
    return o+f'<path d="M{x+w-24} {y+h}q4 5 1 9q-2 3 2 4" stroke="{kol}" stroke-width=".8" fill="none" opacity=".8"/>'
def reka2(k,d,s,kol,rodzaj='lisc'):
    if rodzaj=='lisc': p=f'M0 6L-{s*.35} 0C-{s} -{d*.4:.1f} -{s*.8} -{d*.6:.1f} 0 -{d}C{s*.8} -{d*.6:.1f} {s} -{d*.4:.1f} {s*.35} 0Z'
    elif rodzaj=='breg': return f'<g transform="rotate({k})"><path d="M-.9 7L-.7 -{d*.62:.1f}H.7L.9 7ZM-.7 -{d*.8:.1f}L0 -{d}L.7 -{d*.8:.1f}Z" fill="{kol}"/><circle cy="-{d*.71:.1f}" r="{s}" fill="none" stroke="{kol}" stroke-width="1.500"/></g>'
    else: p=f'M-{s*.6} 7V-{d*.8:.1f}L0 -{d}L{s*.6} -{d*.8:.1f}V7Z'
    return f'<path transform="rotate({k})" d="{p}" fill="{kol}"/>'+(f'<path transform="rotate({k})" d="M0 -{d*.3:.1f}V-{d*.8:.1f}" stroke="#a9a06a" stroke-width="{s*.62}"/>' if rodzaj=='miecz' else '')
def cyferblat(cx,cy,R,pat,kol,cyfry,rodzaj,sek=True,rzym=False,fs=9.5,znak='P.R.L.'):
    o=f'<g transform="translate({cx} {cy})"><clipPath id="t{cx}_{cy}"><circle r="{R}"/></clipPath>'+IM(pat,-R,-R,2*R,2*R,f'clip-path="url(#t{cx}_{cy})"')
    for i in range(60): a=i*6; g=i%5==0; o+=f'<path d="M0 -{R-1.5}V-{R-(4.2 if g else 2.8)}" transform="rotate({a})" stroke="{kol}" stroke-width="{1.2 if g else .45}" opacity="{.95 if g else .7}"/>'
    RZ='XII I II III IV V VI VII VIII IX X XI'.split()
    for i in cyfry:
        a=math.radians(i*30); r=R*.74; z=RZ[i] if rzym else str(i or 12); o+=(f'<text transform="rotate({i*30}) translate(0 -{r-fs*.36:.1f})" text-anchor="middle" style="font:700 {fs}px \'Old Standard TT\'" fill="{kol}">{z}</text>' if rzym else f'<text x="{r*math.sin(a):.1f}" y="{-r*math.cos(a)+fs*.36:.1f}" text-anchor="middle" class="os" style="font-size:{fs}px;font-weight:500" fill="{kol}">{z}</text>')
    o+=f'<text y="-{R*.3:.1f}" text-anchor="middle" class="os" style="font-size:{R*.13:.1f}px;letter-spacing:.8px" fill="{kol}">{znak}</text>'
    if sek: q=R*.24; o+=f'<g transform="translate(0 {R*.46:.1f})"><circle r="{q:.1f}" fill="#000" opacity=".06"/><circle r="{q:.1f}" fill="none" stroke="{kol}" stroke-width=".5" opacity=".8"/>'+''.join(f'<path d="M0 -{q:.1f}V-{q-1.6:.1f}" transform="rotate({i*30})" stroke="{kol}" stroke-width=".5"/>' for i in range(12))+f'<path d="M0 2.500V-{q-1.5:.1f}" transform="rotate(230)" stroke="{kol}" stroke-width=".7"/><circle r=".9" fill="{kol}"/></g>'
    g,mi=(20%12+50/60)*30,300
    o+=f'<g filter="url(#ws)">{reka2(g,R*.54,2.6,kol,rodzaj)}{reka2(mi,R*.82,2.2,kol,rodzaj)}<circle r="2.200" fill="{kol}"/><circle r=".8" fill="#c9b47c"/></g>'
    ry=np.random.default_rng(int(cx*7)); rs=''.join(f'<path d="M{ry.uniform(-.7,.7)*R:.1f} {ry.uniform(-.7,.7)*R:.1f}l{ry.normal(0,R*.22):.1f} {ry.normal(0,R*.14):.1f}" stroke="#fff" stroke-width="{ry.uniform(.2,.5):.2f}" opacity="{ry.uniform(.18,.5):.2f}"/>' for _ in range(16))
    return o+f'<circle r="{R}" fill="url(#wkl)"/><g clip-path="url(#t{cx}_{cy})">{rs}</g><circle r="{R}" fill="url(#szk2)"/></g>'
def prawa(r,sk2,seed=5):
    pp=patyna(146,(233,222,194),(150,112,62),seed,.8); o=f'<g filter="url(#ws)">'+IM(pp.resize((515,730)),146,15,103,146)+'</g><path d="M146 88Q198 86 249 89" stroke="#7a5a30" stroke-width=".7" opacity=".35" fill="none"/><path d="M146 88.800Q198 86.800 249 89.800" stroke="#fff" stroke-width=".6" opacity=".5" fill="none"/>'
    for k,(x,y,a) in enumerate(((146,15,0),(249,15,90),(249,161,180),(146,161,270))): o+=f'<g transform="translate({x} {y}) rotate({a})" filter="url(#ws)"><clipPath id="rg{seed}{k}"><path d="M-1.500 -1.500H20Q9 8 -1.500 20Z"/></clipPath>'+IM(sk2.crop((k*120,40,k*120+120,160)),-2,-2,24,24,f'clip-path="url(#rg{seed}{k})"')+'<path d="M20 -1.500Q9 8 -1.500 20" fill="none" stroke="#1f0f05" stroke-width=".8"/></g>'
    o+=T(197.5,34,'Dyscyplina','os',11.5,'#7d2018',700,'middle')+okno(154,42,87,34,'24:55' if r else '30:00',28,r).replace('url(#mos)','url(#zlt)')
    o+=(T(197.5,99,'Spacer','cp',15,'#2a2018',700,'middle')+T(197.5,128,'potem 21:00','cp',11,'#5d4c34',a='middle') if r else T(197.5,97,'Czytam','cp',14.5,'#2a2018',700,'middle')+T(197.5,112,'książkę','cp',14.5,'#2a2018',700,'middle')+T(197.5,128,'o 21:00','cp',11.5,'#5d4c34',a='middle'))
    return o+T(197.5,150,'1 z 3','os',14,'#3a2c1a',700,'middle')
def etui(sk,seed,kol='#cdb088'): return f'<g filter="url(#wn)">{IM(sk,1,3,260,170)}</g>'+szew(6.5,8.5,118,159,7,seed,kol)+szew(138.5,8.5,117,159,7,seed+1,kol)
def w1(r): # zegarek na rękę, na pasku wsuniętym pod szlufki
    sk=skora(260,170,(112,66,36),(186,142,96),5.2,1,11,grzbiet=131,ile=1.05); pa=skora(40,178,(58,36,24),(140,100,66),2.6,1.1,12,rog=1,ile=.75,rysy=18); sk2=skora(260,170,(100,56,30),(176,130,86),4,1,13,ile=.9)
    o=etui(sk,21); cx,cy=66,88; o+=f'<g filter="url(#wn)">{IM(pa,cx-19,3,38,170)}</g>'+''.join(f'<path d="M{cx+s*15.5} 6V44M{cx+s*15.5} 132V170" stroke="#b99a6c" stroke-width="1" stroke-dasharray="3 2.400" opacity=".7"/>' for s in (-1,1))
    for y in (18,146): o+=f'<g filter="url(#wn)"><clipPath id="sl{y}"><rect x="{cx-27}" y="{y}" width="54" height="13" rx="2.500"/></clipPath>{IM(sk2.crop((100,y*3,370,y*3+65)),cx-27,y,54,13,f"clip-path=url(#sl{y})")}</g><path d="M{cx-24} {y+2}V{y+11}M{cx+24} {y+2}V{y+11}" stroke="#cdb088" stroke-width=".9" stroke-dasharray="2 1.600"/>'
    o+=''.join(f'<path d="M{cx+a*17} {cy+b*36}L{cx+a*25} {cy+b*33}L{cx+a*23.5} {cy+b*52}Q{cx+a*20} {cy+b*54} {cx+a*18.500} {cy+b*51}Z" fill="url(#zlt)" stroke="#3d2b10" stroke-width=".6"/>' for a in (-1,1) for b in (-1,1))
    o+=f'<rect x="{cx+42}" y="{cy-6}" width="8.500" height="12" rx="2" fill="url(#kor)" stroke="#3d2b10" stroke-width=".6"/>'+''.join(f'<path d="M{cx+44} {cy-4+q*2}H{cx+50}" stroke="#3d2b10" stroke-width=".5"/>' for q in range(5))
    o+=f'<circle cx="{cx}" cy="{cy}" r="44" fill="url(#zlt)" filter="url(#wn)"/><path d="M{cx-31} {cy+31}A44 44 0 0 0 {cx+12} {cy+42.300}" stroke="#a9a298" stroke-width="2.600" fill="none" opacity=".75"/><circle cx="{cx}" cy="{cy}" r="40.500" fill="none" stroke="#4a3514" stroke-width=".7"/><circle cx="{cx}" cy="{cy}" r="38.800" fill="#1c1208"/>'
    return o+cyferblat(cx,cy,38,patyna(76,(226,212,178),(128,88,44),31,1.1),'#2c2014',(0,1,2,3,4,5,7,8,9,10,11),'lisc',fs=9)+prawa(r,sk2,5)
def w2(r): # kieszonkowy w skórzanym gnieździe, łańcuszek przez grzbiet
    sk=skora(260,170,(92,54,32),(178,136,96),6.5,1,41,grzbiet=131,ile=1.15,rysy=90); sk2=skora(260,170,(84,48,28),(168,126,86),4,1,43,ile=.9)
    o=etui(sk,51,'#c4a67c'); cx,cy=66,99
    o+=f'<circle cx="{cx}" cy="{cy}" r="58" fill="#120803" opacity=".32"/>'+''.join(f'<path d="M0 -56.300A56.300 56.300 0 0 1 3.600 -56.200" transform="translate({cx} {cy}) rotate({a})" stroke="#c4a67c" stroke-width="1.100" stroke-linecap="round" opacity="{.35+.5*((a*7)%11)/11:.2f}" fill="none"/>' for a in range(24,340,6) if a%42)
    o+=f'<circle cx="{cx}" cy="29" r="9" fill="none" stroke="#3d2b10" stroke-width="4.600"/><circle cx="{cx}" cy="29" r="9" fill="none" stroke="url(#zlt)" stroke-width="3.200"/><rect x="{cx-5}" y="34" width="10" height="9" fill="url(#zlt)" stroke="#3d2b10" stroke-width=".5"/><rect x="{cx-7}" y="29" width="14" height="8.500" rx="2.500" fill="url(#kor)" stroke="#3d2b10" stroke-width=".6"/>'+''.join(f'<path d="M{cx-5.5+q*2.2} 30V37" stroke="#3d2b10" stroke-width=".5"/>' for q in range(6))
    o+=f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#zlt)" filter="url(#wn)"/><circle cx="{cx}" cy="{cy}" r="49.500" fill="none" stroke="#5e4520" stroke-width=".7"/><path d="M{cx+30} {cy+42}A52 52 0 0 0 {cx+50} {cy+13}" stroke="#a59d92" stroke-width="2.400" fill="none" opacity=".7"/><circle cx="{cx}" cy="{cy}" r="46.500" fill="#1c1208"/>'
    o+=cyferblat(cx,cy,45.5,patyna(91,(238,230,208),(140,100,56),61,.85),'#231a10',(0,1,2,3,4,5,7,8,9,10,11),'breg',rzym=True,fs=10.5)
    o+=f'<path d="M{cx-31} {cy-30}l6 9l-2 7l8 10M{cx-25} {cy-21}l9 1" stroke="#5d4526" stroke-width=".45" fill="none" opacity=".75"/>'
    ogn=''; pt=[((1-t)**3*73+3*(1-t)**2*t*98+3*(1-t)*t*t*112+t**3*139,(1-t)**3*24+3*(1-t)**2*t*4+3*(1-t)*t*t*40+t**3*24) for t in np.linspace(0,1,200)]; L=[0]
    for a,b in zip(pt,pt[1:]): L.append(L[-1]+math.dist(a,b))
    n=int(L[-1]/4.1)
    for i in range(n+1):
        k=min(np.searchsorted(L,i*L[-1]/n),198); (x,y),(x2,y2)=pt[k],pt[k+1]; a=math.degrees(math.atan2(y2-y,x2-x)); ogn+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.300" ry="{2.1 if i%2 else 1}" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="none" stroke="#3d2b10" stroke-width="1.700"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.300" ry="{2.1 if i%2 else 1}" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="none" stroke="url(#zlt)" stroke-width="1.100"/>'
    return o+prawa(r,sk2,7)+f'<g filter="url(#ws)">{ogn}</g><circle cx="141" cy="23.500" r="3.400" fill="url(#kor)" stroke="#3d2b10" stroke-width=".6"/>'
def w3(r): # prostokątny zegarek z ciemną, spłowiałą tarczą
    sk=skora(260,170,(74,46,32),(166,124,88),4.4,1.1,71,grzbiet=131,ile=1.2,rysy=110); pa=skora(48,178,(104,62,36),(180,134,90),2.8,1.1,72,rog=1,ile=.9,rysy=22); sk2=skora(260,170,(70,42,28),(158,116,80),3.6,1,73,ile=1)
    o=etui(sk,81,'#bfa077'); cx,cy=66,88; o+=f'<g filter="url(#wn)">{IM(pa,cx-22,3,44,170)}</g>'+''.join(f'<path d="M{cx+s*18.5} 6V34M{cx+s*18.5} 142V170" stroke="#d2b488" stroke-width="1" stroke-dasharray="3 2.400" opacity=".7"/>' for s in (-1,1))
    o+=''.join(f'<rect x="{cx+a*31-5}" y="{cy+(b*49)-7}" width="10" height="14" rx="2.500" fill="url(#stl)" stroke="#2c261e" stroke-width=".6"/>' for a in (-1,1) for b in (-1,1))
    o+=f'<rect x="{cx+40}" y="{cy-6.500}" width="8" height="13" rx="2" fill="url(#stl)" stroke="#2c261e" stroke-width=".6"/>'+''.join(f'<path d="M{cx+42} {cy-4.5+q*2.2}H{cx+47.5}" stroke="#2c261e" stroke-width=".5"/>' for q in range(5))
    o+=f'<rect x="{cx-41}" y="{cy-49}" width="82" height="98" rx="11" fill="url(#stl)" filter="url(#wn)"/><path d="M{cx-39.500} {cy+20}V{cy+38}Q{cx-39.500} {cy+47.500} {cx-30} {cy+47.500}H{cx-6}" stroke="#a5834a" stroke-width="2.200" fill="none" opacity=".8"/><rect x="{cx-37}" y="{cy-45}" width="74" height="90" rx="8" fill="none" stroke="#4c453b" stroke-width=".7"/><rect x="{cx-35}" y="{cy-43}" width="70" height="86" rx="6.500" fill="#100c08"/>'
    pt=patyna(86,(58,49,40),(128,92,54),91,1.05); kol='#d9c79a'; o+=f'<clipPath id="pr"><rect x="{cx-34}" y="{cy-42}" width="68" height="84" rx="6"/></clipPath>'+IM(pt,cx-34,cy-42,68,84,'clip-path="url(#pr)"')
    for i in range(60):
        a=math.radians(i*6); s,c=math.sin(a),-math.cos(a); k=min(32/max(abs(s),1e-6),40/max(abs(c),1e-6)); g=i%5==0; o+=f'<path d="M{cx+s*k:.1f} {cy+c*k:.1f}L{cx+s*(k-(4 if g else 2)):.1f} {cy+c*(k-(4 if g else 2)):.1f}" stroke="{kol}" stroke-width="{1.300 if g else .45}" opacity="{.9 if g else .6}"/>'
    for z,x,y in (('12',0,-29),('3',23.5,0),('6',0,30),('9',-23.5,0)): o+=f'<text x="{cx+x}" y="{cy+y+4.6}" text-anchor="middle" class="os" style="font-size:13px;font-weight:700" fill="{kol}">{z}</text>'
    o+=f'<text x="{cx}" y="{cy-14}" text-anchor="middle" class="os" style="font-size:5.500px;letter-spacing:.8px" fill="{kol}">P.R.L.</text><g transform="translate({cx} {cy})" filter="url(#ws)">{reka2((20%12+50/60)*30,19,3,kol,"miecz")}{reka2(300,29,2.4,kol,"miecz")}<circle r="2.300" fill="{kol}"/><circle r=".9" fill="#4a3a20"/></g>'
    ry=np.random.default_rng(9); o+='<g clip-path="url(#pr)">'+''.join(f'<path d="M{cx+ry.uniform(-30,30):.1f} {cy+ry.uniform(-38,38):.1f}l{ry.normal(0,11):.1f} {ry.normal(0,6):.1f}" stroke="#fff" stroke-width="{ry.uniform(.2,.55):.2f}" opacity="{ry.uniform(.15,.5):.2f}"/>' for _ in range(24))+f'</g><rect x="{cx-34}" y="{cy-42}" width="68" height="84" rx="6" fill="url(#szk2)"/>'
    return o+prawa(r,sk2,9)
if __name__=='__main__':
    import subprocess,time
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen(['python3','-m','http.server','8790'],stdout=-3,stderr=-3,cwd='/home/claude/wid'); time.sleep(1)
    try:
        kom=''.join(f'<div><b>{t}</b><div class="p">'+''.join(f'<svg viewBox="-7 -7 276 192" width="552" height="384" style="overflow:visible">{f(r)}</svg>' for r in (0,1))+'</div></div>' for t,f in (('1  Zegarek na rękę, na pasku',w1),('2  Kieszonkowy z łańcuszkiem',w2),('3  Prostokątny, z ciemną tarczą',w3)))
        open('/home/claude/wid/_et.html','w').write(f"<!doctype html><meta charset=utf8><style>{CSS}{CSSB}{C2}@font-face{{font-family:'Old Standard TT';font-weight:700;src:url(_ost.woff2)}}body{{margin:0;background:#8a857c}}#o{{padding:26px 30px 20px;width:max-content}}#o b{{display:block;font:700 30px Os,Oswald;color:#f6efde;margin:4px 0 8px}}.p{{display:flex;gap:26px;margin-bottom:12px}}</style>{D3}{mech.DM}{DE}<div id=o>{kom}</div>")
        with sync_playwright() as p:
            b=p.chromium.launch(); g=b.new_page(viewport={'width':1250,'height':1400},device_scale_factor=1.6); g.goto('http://localhost:8790/_et.html'); g.wait_for_timeout(1500); g.locator('#o').screenshot(path='/home/claude/Budzik podrozny - stary zegarek.png'); b.close()
    finally: srv.kill()
    i=Image.open('/home/claude/Budzik podrozny - stary zegarek.png').convert('RGB'); print(i.size); i.resize((1300,i.height*1300//i.width),Image.LANCZOS).save('/tmp/z.png')
