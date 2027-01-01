# Dźwięki dla każdego wyglądu widżetu Dyscyplina: 3 tykania i 3 alarmy. Pętle bez szwu, liczone od zera -> /tmp/dz2/{klucz}-{t|a}{1..3}.wav
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import dzwieki as D; from dzwieki import *
D.O='/tmp/dz2'; os.makedirs(D.O,exist_ok=True)
def seria(n,seed,naS,M,stuki,ms,lo,hi,szum,szczyt,pog=(.05,.15,400,6000),drg=.0015,para=.1,slab=.85,sek=4,wah=.0,dod=None):
    """naS tyknięć na sekundę; co drugie (tak) niższe o `para` i cichsze"""
    r=np.random.default_rng(seed); b=petla(sek); N=int(round(naS*sek))
    for k in range(N):
        d=k%2; dodaj(b,tyk(r,stuki,[(f*(1-para*d),a,z) for f,a,z in M],ms,lo,hi,szum),.02+k/naS+drg*r.standard_normal()+wah*d/naS,(slab if d else 1)+.05*r.standard_normal())
    if dod is not None: dod(b,r)
    zapisz(n,poglos(b,*pog),szczyt)
def szumek(moc,lo,hi): return lambda b,r: dodaj(b,filtr(r.standard_normal(len(b)),lo,hi),0,moc)
def brum(moc): # ciche buczenie transformatora: 100 Hz, pętla trafia w pełne okresy
    def f(b,r):
        t=np.arange(len(b))/SR; b+=moc*(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.22*np.sin(2*np.pi*300*t))
    return f
def ton(f,dl,harm=(1,),na=.003): # (głośności kolejnych składowych)
    t=np.arange(int(dl*SR))/SR; x=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(harm) if a); return x*np.minimum(1,np.minimum(t,t[::-1])/na)
KW=(1,0,.3,0,.14) # brzmienie tanich głośniczków
def sygnaly(n,sek,lista,szczyt,harm=KW,pog=(.03,.08,500,8000)):
    b=petla(sek)
    for t,f,dl,g in lista: dodaj(b,ton(f,dl,harm),t,g)
    zapisz(n,poglos(b,*pog),szczyt)
def terkotka(n,seed,sek,odcinki,tempo,M,szczyt,pog,ms=1.2,lo=900,hi=8000,szum=.4,miekko=1.2): # młoteczek bije w blaszkę, bez dzwonka
    r=np.random.default_rng(seed); b=petla(sek)
    for od,do in odcinki:
        t=od
        while t<do: dodaj(b,tyk(r,((0,1),),M,ms,lo,hi,szum),t,.85+.15*r.random()); t+=(1+.03*r.standard_normal())/tempo
    zapisz(n,poglos(b,*pog),szczyt,miekko)
def dzynki(n,seed,sek,lista,szczyt,pog):
    r=np.random.default_rng(seed); b=petla(sek)
    for t,f,d,j,g in lista:
        x=mody(dzwon(f,d,j),min(sek,d*6),r,.0003); x/=np.abs(x).max(); c=trzask(r,.7,1800,9000); x[:len(c)]+=.18*c/np.abs(c).max(); dodaj(b,x,t,g)
    zapisz(n,poglos(b,*pog),szczyt,1.2)
def dzwonienie(n,seed,sek,odc,tempo,dzw,szczyt,pog,g=lambda t:1.,nier=.03,stuk=.25,miekko=1.4):
    r=np.random.default_rng(seed); b=petla(sek)
    for od,do in odc: terkot(b,r,od,do,tempo,dzw,(lambda t,o=od: g(t-o)),nier,stuk)
    zapisz(n,poglos(b,*pog),szczyt,miekko)

# ---- RADIOBUDZIK (drewniana skrzynka, czerwone cyfry)
SKRZ=[(310,1,.03),(620,.6,.018),(1250,.35,.009)]
seria('b2-t1',21,1,[(240,1,.022),(560,.8,.014),(1150,.5,.008),(2300,.2,.004)],((0,.5),(.021,1),(.034,.25)),2.6,500,5200,.5,.6,(.07,.22,200,4000),para=.05,slab=.93)   # klapka z cyfrą przeskakuje
seria('b2-t2',22,1,SKRZ+[(2900,.5,.004)],((0,1),(.031,.38)),.7,1500,8000,.3,.45,(.07,.2,200,4000),para=0,slab=1)                                                      # mechanizm kwarcowy
seria('b2-t3',23,1,SKRZ,((0,1),),1.0,800,5000,.25,.42,(.07,.2,200,3500),para=.12,dod=brum(.035))                                                                      # tik i ciche buczenie radia
sygnaly('b2-a1',2,[(s+k*.16,2048,.085,1) for s in (0,1) for k in range(4)],.72)
t=np.arange(int(.42*SR))/SR; bz=sum(np.sin(2*np.pi*100*k*t+.37*k*k)/k**.55 for k in range(1,42)); bz*=np.minimum(1,np.minimum(t,t[::-1])/.006); b=petla(2.4); [dodaj(b,filtr(bz,260,4200),.6*k) for k in range(4)]; zapisz('b2-a2',poglos(b,.06,.15,250,4000),.68,1.2)
sygnaly('b2-a3',5,[(k*.75,1000,.11,.9) for k in range(4)]+[(3,1000,.6,1)],.8,(1,.06,.03),(.06,.12,300,5000))                                                          # jak sygnał czasu w radiu
# ---- ŚWIECĄCE CYFRY (stoper z przyciskami)
b=petla(4); [dodaj(b,ton(1750 if k%2 else 2100,.016,(1,0,.1),.004),.02+k) for k in range(4)]; zapisz('b5-t1',poglos(b,.03,.12,500,8000),.26)                          # cichy pik
seria('b5-t2',32,1,[(950,1,.007),(2100,1,.006),(4300,.6,.004),(6800,.3,.003)],((0,1),(.0026,.5),(.0058,.22)),.5,2000,11000,.5,.5,(.03,.12,600,7000),para=.18,slab=.8)  # przekaźnik
seria('b5-t3',33,2,[(1900,1,.006),(3300,.6,.004)],((0,1),),.5,1800,9000,.4,.34,(.03,.1,600,7000),para=.06,slab=.7)                                                     # licznik impulsów
sygnaly('b5-a1',1,[(0,2730,.07,1),(.13,2730,.07,1)],.72)
sygnaly('b5-a2',4,[(s+k*.11,2400,.06,(.3,.5,.75,1)[i]) for i,s in enumerate((0,1,2,3)) for k in range(2+i)],.78)                                                      # coraz głośniej
sygnaly('b5-a3',2,[(k*.5,(1450,1090)[k%2],.24,1) for k in range(4)],.75,(1,.1,.25,0,.1))
# ---- MINUTNIK JAJKO (plastik, sprężyna)
PL=[(780,.9,.010),(1320,1,.008),(2240,.8,.006),(3600,.4,.004)]
seria('k2-t1',41,8,PL,((0,1),(.0068,.5)),1.1,900,7000,.5,.5,(.03,.14,400,5000),.0022,.05,.9,dod=szumek(.010,900,3500))                                                  # jak było: suche i prędkie
seria('k2-t2',42,5,[(f*.82,a,z*1.35) for f,a,z in PL],((0,.55),(.009,1),(.017,.2)),1.2,700,6000,.42,.52,(.04,.16,300,5000),.0025,.09,.82)                                # wolniejsze tik-tak
seria('k2-t3',43,13,[(f*1.12,a,z*.8) for f,a,z in PL],((0,1),),.9,1100,8000,.55,.46,(.025,.12,500,6000),.0016,.04,.88,dod=szumek(.014,1200,4500))                         # drobny terkot
opad=lambda g1,tl: (lambda t:1 if t<g1 else max(.1,1-(t-g1)/tl))
dzwonienie('k2-a1',12,3.2,[(0,1.75)],24,[dzwon(1960,.13,.8)],.88,(.07,.15,600,8000),opad(.9,.95),.05,.4,1.3)
dzwonienie('k2-a2',44,4,[(0,2.9)],20,[dzwon(1650,.17,.9)],.9,(.08,.16,500,8000),opad(1.9,1.1),.04,.35,1.5)
dzynki('k2-a3',45,2.4,[(0,2050,.42,.8,1),(.28,2050,.42,.8,.85)],.85,(.09,.18,600,8000))
# ---- MINUTNIK STOŁOWY (zielona blacha, pokrętła)
BL=[(410,.8,.03),(930,1,.02),(1710,.8,.013),(2950,.5,.008),(4700,.25,.005)]
seria('k4-t1',51,4,BL,((0,.4),(.006,1),(.013,.3)),1.0,900,8000,.35,.55,(.05,.2,250,5500),.0015,.1,.86)                                                                   # pewne, blaszane
seria('k4-t2',52,2,[(f*.78,a,z*1.5) for f,a,z in BL],((0,.45),(.011,1),(.024,.2)),1.4,600,6000,.33,.6,(.08,.25,200,4500),.002,.14,.85)                                   # ciężkie, powolne
seria('k4-t3',53,7,[(f*1.25,a,z*.7) for f,a,z in BL],((0,1),(.005,.35)),.8,1200,9000,.45,.5,(.04,.16,300,6500),.0018,.06,.85,dod=szumek(.008,700,2800))                   # szybkie, jak sprężyna w środku
dzwonienie('k4-a1',54,4,[(0,3.1)],19,[dzwon(1050,.26,.95)],.9,(.12,.22,400,7000),opad(2.3,1.2),.03,.28,1.5)
terkotka('k4-a2',55,2.4,((0,1.5),),34,[(360,1,.02),(760,.9,.016),(1480,.7,.010),(2600,.5,.007)],.88,(.07,.2,250,5500),1.4,700,6500,.45,1.8)
dzynki('k4-a3',56,3,[(0,880,.9,.7,1),(.55,880,.9,.7,.9),(1.1,880,.9,.7,.9)],.88,(.16,.24,350,6000))
# ---- ZEGAREK W ETUI (na rękę, srebrna koperta)
ZG=[(3900,1,.006),(5600,.8,.005),(7900,.5,.003),(1700,.25,.008)]; W3=((0,.4),(.0045,.55),(.0098,1))
seria('n2-t1',3,5,ZG,W3,.5,2500,12000,.45,.42,(.025,.10,800,8000),.0006,.08,.8)                                                                                         # prawdziwy werk: 5 razy na sekundę
seria('n2-t2',62,1,[(f*.8,a,z*1.5) for f,a,z in ZG]+[(900,.35,.014)],((0,1),(.012,.3)),.6,1800,11000,.38,.42,(.03,.12,600,8000),.0006,.07,.85)                          # wskazówka sekundowa: raz na sekundę
seria('n2-t3',63,4,[(f*.66,a,z*1.5) for f,a,z in ZG]+[(820,.5,.014)],((0,.45),(.005,.6),(.0105,1)),.7,1500,10000,.4,.5,(.04,.14,400,7000),.0008,.1,.82)                 # przy uchu: głośniej i niżej
terkotka('n2-a1',64,3,((0,2.1),),27,[(2900,1,.012),(4350,.7,.009),(6100,.4,.006),(1500,.4,.01)],.8,(.04,.12,700,8000),.8,1800,10000,.35,1.5)                            # świerszcz: brzęczyk w kopercie
dzynki('n2-a2',65,3,[(.26*k,(2637,2093,2349,1760)[k],.5,.45,.95) for k in range(4)],.8,(.14,.22,600,8000))                                                              # cztery dzwoneczki, własna melodyjka
dzwonienie('n2-a3',66,3.2,[(0,.85),(1.15,2.)],22,[dzwon(2350,.11,.8),dzwon(2560,.11,.8)],.85,(.07,.14,800,9000),nier=.03,stuk=.2,miekko=1.3)
