# Tykania i alarmy do wyboru, liczone od zera (bez cudzych nagrań). Każdy plik to pętla bez szwu. Wynik: /tmp/dz/*.wav
import numpy as np, os, sys
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; O='/tmp/dz'; os.makedirs(O,exist_ok=True)
def filtr(x,lo,hi):
    if lo and hi: s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(2,lo,'high',fs=SR,output='sos')
    else: s=butter(2,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def mody(M,dl,r=None,roz=0): # (Hz, głośność, wygasanie s)
    t=np.arange(int(dl*SR))/SR; x=np.zeros_like(t)
    for f,a,d in M:
        if r is not None: f*=1+roz*r.standard_normal(); a*=1+roz*6*r.standard_normal()
        x+=a*np.exp(-t/d)*np.sin(2*np.pi*f*t)
    return x
def trzask(r,ms,lo,hi):
    n=int(.03*SR); t=np.arange(n)/SR; return filtr(r.standard_normal(n)*np.exp(-t/(ms/1000)),lo,hi)
def dodaj(b,x,t,g=1.): # z zawinięciem: końcówka przechodzi na początek
    i=(int(t*SR)+np.arange(len(x)))%len(b); np.add.at(b,i,x*g)
def poglos(b,dl,ile,lo=200,hi=5000,seed=5):
    r=np.random.default_rng(seed); n=int(dl*4*SR); h=filtr(r.standard_normal(n)*np.exp(-np.arange(n)/SR/dl),lo,hi); h/=np.sqrt((h**2).sum()); H=np.zeros(len(b)); dodaj(H,h,.006); return b+ile*np.fft.irfft(np.fft.rfft(b)*np.fft.rfft(H),len(b))
def zapisz(n,b,szczyt,miekko=0):
    b=b-b.mean(); b=b/np.abs(b).max()
    if miekko: b=np.tanh(b*miekko)/np.tanh(miekko)
    wavfile.write(f'{O}/{n}.wav',SR,np.round(b*szczyt*32767).astype('<i2'))
# jedno tyknięcie wychwytu: kilka stuknięć metalu w ciągu kilkunastu ms, wzmocnione obudową
def tyk(r,stuki,M,ms,lo,hi,szum):
    n=int(.35*SR); x=np.zeros(n+SR//10)
    for dt,g in stuki:
        i=int((dt+.0003*r.standard_normal())*SR); i=max(0,i); c=trzask(r,ms,lo,hi); c/=np.abs(c).max(); m=mody(M,.35,r,.006); m/=np.abs(m).max(); y=m.copy()*(1-szum); y[:len(c)]+=c*szum; x[i:i+len(y)]+=g*y[:len(x)-i]
    return x
def petla(sek): return np.zeros(int(round(sek*SR)))
def scienny():   # zegar ścienny z wahadłem: tik... tak... co sekundę, głęboka drewniana skrzynia
    r=np.random.default_rng(1); b=petla(4)
    for k in range(4):
        D=k%2; M=[(215*(1-.16*D),1,.055),(430*(1-.13*D),.7,.035),(905*(1-.1*D),.5,.02),(1850,.28,.011),(3100,.13,.006)]
        dodaj(b,tyk(r,((0,.45),(.013,1),(.03,.16)),M,1.6,500,4500,.33),.05+k,.95+.06*r.standard_normal())
    zapisz('tykanie-1',poglos(b,.16,.30,150,2600),.62)
def budzik():    # duży blaszany budzik: 4 wyraźne metaliczne tyknięcia na sekundę
    r=np.random.default_rng(2); b=petla(4)
    for k in range(16):
        D=k%2; M=[(1480*(1-.1*D),.7,.016),(2650*(1-.07*D),1,.012),(4150,.7,.009),(6300,.35,.005),(520,.5,.02)]
        dodaj(b,tyk(r,((0,.35),(.0052,1),(.0112,.30)),M,.9,1500,9000,.38),.03+k*.25+.0012*r.standard_normal()+.006*D,(1 if D else .86)+.05*r.standard_normal())
    zapisz('tykanie-2',poglos(b,.05,.20,300,6000),.62)
def reczny():    # zegarek na rękę: cichutkie, szybkie, 5 na sekundę
    r=np.random.default_rng(3); b=petla(4)
    for k in range(20):
        D=k%2; M=[(3900*(1-.08*D),1,.006),(5600,.8,.005),(7900,.5,.003),(1700,.25,.008)]
        dodaj(b,tyk(r,((0,.4),(.0045,.55),(.0098,1)),M,.5,2500,12000,.45),.02+k*.2+.0006*r.standard_normal(),(1 if D else .8)+.05*r.standard_normal())
    zapisz('tykanie-3',poglos(b,.025,.10,800,8000),.42)
def minutnik():  # mechaniczny minutnik kuchenny: suche, plastikowe, prędkie
    r=np.random.default_rng(4); b=petla(4)
    for k in range(32):
        D=k%2; M=[(780*(1-.05*D),.9,.010),(1320,1,.008),(2240,.8,.006),(3600,.4,.004)]
        dodaj(b,tyk(r,((0,1),(.0068,.5)),M,1.1,900,7000,.5),.02+k*.125+.0022*r.standard_normal(),.78+.16*D+.1*r.standard_normal())
    dodaj(b,filtr(r.standard_normal(len(b)),900,3500),0,.010); zapisz('tykanie-4',poglos(b,.03,.14,400,5000),.5)
def metronom():  # metronom: drewniane stuknięcie, raz na sekundę
    r=np.random.default_rng(6); b=petla(4)
    for k in range(4):
        D=k%2; M=[(1020*(1-.09*D),1,.024),(2130*(1-.09*D),.45,.012),(3350,.2,.007),(410,.35,.03)]
        dodaj(b,tyk(r,((0,1),(.0035,.25)),M,1.0,700,6000,.25),.05+k,.95+.04*r.standard_normal())
    zapisz('tykanie-5',poglos(b,.11,.20,250,4200),.62)
def dzwon(f,d,jasn,rozstr=.0016): # mały mosiężny dzwonek: nieharmoniczne składowe, każda z lekkim dudnieniem
    P=((1,.55,1),(2.02,.42,.9),(2.76,1,.75),(4.07,.35*jasn,.55),(5.42,.75*jasn,.42),(7.1,.25*jasn,.3),(8.95,.4*jasn,.22),(11.6,.15*jasn,.14)); M=[]
    for q,a,z in P:
        if f*q<15000: M+=[(f*q,a*.6,d*z),(f*q*(1+rozstr),a*.4,d*z)]
    return M
def terkot(b,r,od,do,tempo,dzwony,g=lambda t:1.,nier=.035,stuk=.25):
    t=od; k=0
    while t<do:
        x=mody(dzwony[k%len(dzwony)],2.2,r,.0004); x/=np.abs(x).max(); c=trzask(r,.8,1800,9000); x[:len(c)]+=stuk*c/np.abs(c).max(); dodaj(b,x,t,g(t)*(.85+.15*r.random())); t+=(1+nier*r.standard_normal())/tempo; k+=1
def a_budzik():  # dwa dzwonki i młoteczek, dzwoni bez przerwy
    r=np.random.default_rng(11); b=petla(4); terkot(b,r,0,3.96,17,[dzwon(1180,.20,1),dzwon(1310,.19,1)]); dodaj(b,filtr(r.standard_normal(len(b)),250,900),0,.02); zapisz('alarm-1',poglos(b,.12,.22,500,8000),.9,1.5)
def a_jajko():   # minutnik-jajko: krótkie trrryng ze sprężyny, słabnie, przerwa
    r=np.random.default_rng(12); b=petla(3.2); n=0
    terkot(b,r,0,1.75,24,[dzwon(1960,.13,.8)],lambda t:1 if t<.9 else max(.12,1-(t-.9)*1.05),.05,.4); zapisz('alarm-2',poglos(b,.07,.15,600,8000),.88,1.3)
def a_telefon(): # telefon tarczowy: dryyyn, przerwa
    r=np.random.default_rng(13); b=petla(4); terkot(b,r,.0,1.15,25,[dzwon(820,.34,.7),dzwon(1030,.34,.7)],nier=.01,stuk=.12); terkot(b,r,1.75,2.9,25,[dzwon(820,.34,.7),dzwon(1030,.34,.7)],nier=.01,stuk=.12); zapisz('alarm-3',poglos(b,.18,.25,300,6000),.9,1.4)
def a_szkolny(): # dzwonek szkolny / zakładowy: duży, ostry, elektryczny
    r=np.random.default_rng(14); b=petla(4); terkot(b,r,0,2.9,31,[dzwon(640,.42,1.15)],nier=.02,stuk=.3); dodaj(b,mody([(100,1,9),(200,.5,9),(300,.3,9)],2.9),0,.05); zapisz('alarm-4',poglos(b,.38,.35,300,6500),.9,1.7)
def a_radio():   # radiobudzik: cztery krótkie sygnały i przerwa
    b=petla(2); t=np.arange(int(.085*SR))/SR; x=sum(np.sin(2*np.pi*2048*k*t)/k**1.25 for k in (1,3,5)); o=np.minimum(1,np.minimum(t,t[::-1])/.003); x=x*o
    for k in range(4): dodaj(b,x,k*.16)
    for k in range(4): dodaj(b,x,1+k*.16)
    zapisz('alarm-5',poglos(b,.03,.08,500,8000),.72)
if __name__=='__main__':
    for f in (scienny,budzik,reczny,minutnik,metronom,a_budzik,a_jajko,a_telefon,a_szkolny,a_radio): f()
