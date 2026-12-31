import zeszyt as Z
from zeszyt import *
def mp(): # kwadratowa koperta z 2 na plecionce z 3
    x,y,cx,z,m=ogniwa(110,186,92,lambda u: 21-np.clip((u-40)/50,0,1)*1.4,'plec'); z,m=koperta_pr(x,y,cx,92,43,45,36.5,38.5,z,m); return metal(z,m,5,1.0,120)
def przetarcie(w,h,sila,seed): # maska: białe = tusz został
    rng=np.random.default_rng(seed); W2,H2=int(w*Q),int(h*Q); x,y=siatka(w,h); x=x[:H2,:W2]; y=y[:H2,:W2]
    d=szum(rng,W2,H2,Q*5)*.55+szum(rng,W2,H2,Q*1.3)*.45; s=G(rng.standard_normal((H2,W2)),(Q*.22,Q*2.6)); s/=s.std(); f=szum(rng,W2,H2,1.4)
    v=np.clip(.98-sila*.52-(d*.34+s*.26+f*.16)*sila*1.05,.10,1); return Image.fromarray((v*255).astype('uint8'))
def tytul(k,sila,seed):
    x,y,w,h=146,18,102,28; ma=img('ma'+k,lambda: przetarcie(w,h,sila,seed)); id_=f'ma{k}{np.random.randint(1e9)}'
    rng=np.random.default_rng(seed); ot=''.join(f'<path d="M{rng.uniform(160,222):.1f} {rng.uniform(23,41):.1f}l{rng.uniform(8,22):.1f} {rng.normal(-1.5,1):.1f}" stroke="#fffaf0" stroke-width="{rng.uniform(.3,.9):.2f}" opacity="{rng.uniform(.25,.6)*min(sila,1):.2f}" stroke-linecap="round"/>' for _ in range(int(16*sila)))
    sm=f'<ellipse cx="203" cy="33" rx="37" ry="7.500" fill="#4a4034" opacity="{.10*sila:.2f}" filter="url(#roz)" transform="rotate(-3 203 33)"/>'
    t=pi(197,37,'Dyscyplina','GRA',21,.5)+kr('M163 42.500C179 41 209 42.200 231 40.600',.95)
    return sm+f'<mask id="{id_}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}">{IM(ma,x,y,w,h)}</mask><g mask="url(#{id_})">{t}</g>'+ot
Z.DEZ+='<svg width="0" height="0" style="position:absolute"><filter id="roz" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="3.500 2"/></filter></svg>'
def prawa3(k,r,sila,seed):
    o=kart('3',146,15,102,146,lambda: papier(102,146,dict(L='tnij',G='tnij',P='rwij',D='rwij'),'krata',37,(('y',76,1),('x',50,1)),None,1.25))+tytul(k,sila,seed)
    o+=pi(197,73,'24:55' if r else '30:00','CSO',27.5,.75 if r else .35)+(petla(197,64,-1) if r else '')
    t=(pi(197,103,'Spacer','GRA',18.5,.42)+pi(197,130,'potem 21:00','GRA',13.5,.3) if r else pi(197,101,'Czytam','GRA',18.5,.42)+pi(197,116.2,'książkę','GRA',18.5,.42)+pi(197,131,'o 21:00','GRA',13.5,.3))+pi(197,150.5,'1 z 3','GRA',17,.42)
    return o+f'<g filter="url(#tu)">{t}</g>'
sk=lambda: tlo('3',(92,58,38),(178,136,96),161,1.1,181,'#c4a67c')
def w1(r): return sk()+lewa('3',m3)+cyferblat(CX,CY,38,img('t1',lambda: patyna(76,(232,221,192),(132,94,52),31,.9)),'#241a12',(0,1,2,3,4,5,7,8,9,10,11),'lisc',fs=9)+prawa3('1',r,.75,5)
def w2(r): return sk()+lewa('p',mp)+telew(CX,CY,36.2,38.2)+prawa3('2',r,1.05,6)
def w3(r): return sk()+lewa('3',m3)+cyferblat(CX,CY,38,img('t4',lambda: patyna(76,(46,40,34),(116,86,54),95,.85)),'#e2d3a8',tuple(range(12)),'miecz',sek=False,fs=9)+prawa3('3',r,1.4,8)
if __name__=='__main__':
    f='/home/claude/Budzik podrozny - plecionka i kartka w kratke.png'
    zdjecie((('1  Tarcza z jedynki',w1),('2  Tarcza z dwójki',w2),('3  Ciemna tarcza z dwójki, ale okrągła',w3)),f)
    Image.open(f).convert('RGB').save('/tmp/ab.png')
