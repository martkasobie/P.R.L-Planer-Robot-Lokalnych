import zeszyt2 as Z2
from zeszyt2 import *
NIEB='#27408f'
def nb(s): return s.replace(TUSZ,NIEB)
def tel(k,pat,kol,wsk,sek=False,lume=True,fs=9):
    cx,cy,a,b=CX,CY,36.2,38.2; R=12.5; i_=f'tv{k}'; o=f'<clipPath id="{i_}"><rect x="{cx-a}" y="{cy-b}" width="{2*a}" height="{2*b}" rx="{R}"/></clipPath>'+IM(pat,cx-a,cy-b,2*a,2*b,f'clip-path="url(#{i_})"')
    for i in range(60):
        g=i%5==0; w=math.radians(i*6); s,c=math.sin(w),-math.cos(w); p=(abs(s/(a-1.5))**4+abs(c/(b-1.5))**4)**-.25; L=4.2 if g else 2; o+=f'<path d="M{cx+s*p:.1f} {cy+c*p:.1f}L{cx+s*(p-L):.1f} {cy+c*(p-L):.1f}" stroke="{kol}" stroke-width="{1.300 if g else .45}" opacity="{.95 if g else .65}"/>'
        if g and not (sek and i==30): q=p-10; o+=f'<text x="{cx+s*q:.1f}" y="{cy+c*q+3.2:.1f}" text-anchor="middle" class="os" style="font-size:{fs}px;font-weight:500" fill="{kol}">{i//5 or 12}</text>'
    if sek: q=8.6; o+=f'<g transform="translate({cx} {cy+18.5})"><circle r="{q}" fill="#000" opacity=".06"/><circle r="{q}" fill="none" stroke="{kol}" stroke-width=".5" opacity=".8"/>'+''.join(f'<path d="M0 -{q}V-{q-1.6}" transform="rotate({i*30})" stroke="{kol}" stroke-width=".5"/>' for i in range(12))+f'<path d="M0 2.500V-{q-1.5}" transform="rotate(230)" stroke="{kol}" stroke-width=".7"/><circle r=".9" fill="{kol}"/></g>'
    o+=f'<text x="{cx}" y="{cy-11}" text-anchor="middle" class="os" style="font-size:5px;letter-spacing:.8px" fill="{kol}">P.R.L.</text><g transform="translate({cx} {cy})" filter="url(#ws)">{reka2((20%12+50/60)*30,18.5,2.8,kol,wsk)}{reka2(300,28.5,2.3,kol,wsk)}<circle r="2.200" fill="{kol}"/><circle r=".9" fill="#b9ab8a"/></g>'
    ry=np.random.default_rng(9); return o+f'<rect x="{cx-a}" y="{cy-b}" width="{2*a}" height="{2*b}" rx="{R}" fill="url(#wkl)" opacity=".8"/><g clip-path="url(#{i_})">'+''.join(f'<path d="M{cx+ry.uniform(-30,30):.1f} {cy+ry.uniform(-34,34):.1f}l{ry.normal(0,10):.1f} {ry.normal(0,6):.1f}" stroke="#fff" stroke-width="{ry.uniform(.2,.5):.2f}" opacity="{ry.uniform(.15,.45):.2f}"/>' for _ in range(20))+f'</g><rect x="{cx-a}" y="{cy-b}" width="{2*a}" height="{2*b}" rx="{R}" fill="url(#szk2)"/>'
def pap(): return papier(102,146,dict(L='tnij',G='tnij',P='rwij',D='rwij'),'krata',37,(('y',76,1),('x',50,1)),None,1.25)
def nakladka(): # przetarcia jako papier kładziony NA pismo (tak samo da się to zrobić w widżecie, także nad cyframi odliczania)
    im,_=img('p3',pap); a=np.asarray(im).astype(float).copy(); H2,W2=a.shape[:2]; rng=np.random.default_rng(14)
    d=szum(rng,W2,H2,Q*5)*.5+szum(rng,W2,H2,Q*1.3)*.5; s=G(rng.standard_normal((H2,W2)),(Q*.2,Q*2.4)); s/=s.std(); f=szum(rng,W2,H2,1.3)
    v=.17+.15*d+.13*s+.08*f; y=np.arange(H2)[:,None]/Q-3; v=v+.12*np.clip(1-np.abs(y-19)/12,0,1)            # tytuł kartki odrobinę mocniej
    v=v+.22*np.exp(-((y-76)/1.3)**2)*np.clip(.6+.4*d,0,1); v=np.clip(v,.04,.66)
    a[...,:3]=a[...,:3]*.93+np.array((250,244,230.))*.07; a[...,3]*=v; return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
def prawa4(r):
    o=kart('3',146,15,102,146,pap)
    t=pi(197,37,'Dyscyplina','GRA',21,.5)+kr('M163 42.500C179 41 209 42.200 231 40.600',.95)
    t+=pi(197,73,'24:55' if r else '30:00','CSO',27.5,.75 if r else .35)+(petla(197,64,-1) if r else '')
    t+=(nb(pi(197,103.5,'Spacer','GRA',20,.6))+pi(197,130,'potem 21:00','GRA',13.5,.35) if r else nb(pi(197,101,'Czytam','GRA',19.5,.6)+pi(197,116.5,'książkę','GRA',19.5,.6))+pi(197,131,'o 21:00','GRA',13.5,.35))+pi(197,150.5,'1 z 3','GRA',17,.45)
    return o+t+IM(img('nak',nakladka),143,12,108,152)
def war(k,pat,kol,wsk,**e): return lambda r: Z2.sk()+lewa('p',mp)+tel(k+str(r),img('d'+k,pat),kol,wsk,**e)+prawa4(r)
W=(('1  Jasna, kremowa',war('a',lambda: patyna(80,(233,222,192),(134,96,54),31,.95),'#241a12','miecz')),
   ('2  Ciemna',war('b',lambda: patyna(80,(44,38,33),(116,86,54),91,.85),'#e2d3a8','miecz')),
   ('3  Jasna, srebrzysta, z sekundnikiem',war('c',lambda: patyna(80,(212,206,192),(136,110,76),67,.85),'#1f1a15','lisc',sek=True)))
if __name__=='__main__':
    f='/home/claude/Budzik podrozny - kwadratowy i niebieski dlugopis.png'; zdjecie(W,f); Image.open(f).convert('RGB').save('/tmp/ab.png')
