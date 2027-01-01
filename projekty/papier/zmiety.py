# Najjaśniejszy szary papier gazetowy, lekko zmięty: z1..z3 (kafelki 720 bez szwu) -> /tmp/pap2
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cienkie import *
from scipy.spatial import cKDTree
def zgiecia(ile,seed,warp=14,szer=1.3,ws=60):
    """Płaskie ścianki o losowym nachyleniu, rozdzielone cienkimi zagięciami."""
    r=np.random.default_rng(seed); P=r.random((ile,2))*Q; y,x=np.mgrid[:Q,:Q].astype(float)
    X=np.stack(((y+warp*sz(r,Q,Q,ws)+1.1*sz(r,Q,Q,5))%Q,(x+warp*sz(r,Q,Q,ws)+1.1*sz(r,Q,Q,5))%Q),-1)%Q
    d,i=cKDTree(P,boxsize=Q).query(X.reshape(-1,2),k=2); d=d.reshape(Q,Q,2); i=i.reshape(Q,Q,2)
    w=X-P[i[...,0]]; w=(w+Q/2)%Q-Q/2; o=r.random(ile)*6.283; t=r.standard_normal(ile); k=o[i[...,0]]
    sc=t[i[...,0]]*.55+(w[...,0]*np.sin(k)+w[...,1]*np.cos(k))/(Q/math.sqrt(ile))*1.5
    a=np.minimum(i[...,0],i[...,1]); b=np.maximum(i[...,0],i[...,1]); zn=r.choice([-1.,-.6,.0,.5,1.],size=(ile,ile))[a,b]   # nie każda krawędź jest zagnieciona
    e=d[...,1]-d[...,0]; strona=np.where(i[...,0]<i[...,1],1.,-1.)
    gr=zn*(np.exp(-(e/szer)**2)*-1.0+strona*.8*np.exp(-e/(szer*2.6)))
    return GF(sc,1.6,mode='wrap'),GF(gr,.55,mode='wrap')
def zm(n,warstwy,seed):
    f=np.ones((Q,Q))
    for ile,sd,ms,mg,kw in warstwy: sc,gr=zgiecia(ile,sd,**kw); f+=ms*sc+mg*gr
    zap(n,baza(Q,Q,(226,222,216),seed,.007,.003,70)*(f-f.mean()+1)[...,None])
zm('z1',[(8,41,.022,.066,dict(warp=22,ws=90))],41)                                              # kilka długich, miękkich zagięć
zm('z2',[(16,52,.021,.060,dict(warp=12)),(60,53,.010,.032,dict(warp=8,ws=40,szer=1))],42)        # zmięty i wyprostowany ręką
zm('z3',[(150,62,.017,.050,dict(warp=7,ws=30,szer=.9)),(10,63,.011,.030,dict(warp=18,ws=80))],43) # drobno pognieciony
