# Telegram 6 bez ołówka: mały plus i "dopisz" w dolnym rogu odcinka
import telegram3
from telegram3 import *
def w4(st=0):
    o=baza('w3',137,(('x',150,.9),('y',92,.6)))
    t=rama()+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()+O(320,24,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(294,49,346,49,s=.7); o+=DR(t)
    for i,(x,ro) in enumerate(((19,-.5),(25,.5),(18,-.3))): o+=tasma('w3',i,x,49.5+i*20.8,Z4[i],ro=ro,rw=True)
    k='#a3231b'; q_=lambda d,s: f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"/>'
    # kółko z plusem 23 jednostki, przy prawym dolnym rogu; słowo przed nim
    r='<g transform="translate(341.5 155) scale(.50) translate(-320.500 -83.500)">'+q_('M297 84C296 66 311 58 324 60C340 62 348 75 344 90C340 105 323 110 310 104C299 99 294 86 301 73C305 66 312 62 321 61',3)+q_('M307 84.500C313 83 326 84.500 334 83',4.4)+q_('M320.500 70.500C319.500 78 321.500 90 320 97.500',4.4)+'</g>'
    r+=f'<g transform="rotate(-4 307 160)"><text x="307.500" y="160" text-anchor="middle" style="font-family:GRA,GRAE;font-size:15px" fill="{k}" stroke="{k}" stroke-width=".55">dopisz</text></g>'
    if st: o+=datownik(320,94,28,-10,.85,'lw4')
    return o+tasma('w3',3,20,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,.4,True)+M(262,34,'№ 0365',13.5,KR,'end')+DN()+O(320,42.5,'31 XII',16.5,KR,'middle')+f'<g filter="url(#olo)">{r}</g>'
if __name__=='__main__': zdj2('/home/claude/Telegram - plus w rogu.png',(('A  Plus w dolnym rogu',w4),('B  To samo, ze stemplem poczty',lambda: w4(1))))
