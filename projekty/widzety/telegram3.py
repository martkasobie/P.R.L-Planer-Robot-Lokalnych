# Telegram w stylu "1", kolejne pomysły na plus: tarcza telefonu, kupon, czerwony ołówek
import telegram2
from telegram2 import *
kwity.DK+='''<svg width="0" height="0" style="position:absolute"><defs><radialGradient id="bak" cx=".38" cy=".28" r=".85"><stop offset="0" stop-color="#5b5049"/><stop offset=".45" stop-color="#2b2420"/><stop offset="1" stop-color="#100c0a"/></radialGradient><radialGradient id="dzi" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#cdb98c"/><stop offset=".7" stop-color="#efe0b8"/><stop offset="1" stop-color="#f7ecca"/></radialGradient>
<linearGradient id="oc" x2="0" y2="1"><stop offset="0" stop-color="#d65a48"/><stop offset=".22" stop-color="#b8322a"/><stop offset=".34" stop-color="#a3231c"/><stop offset=".66" stop-color="#8c1b15"/><stop offset=".68" stop-color="#6b120e"/><stop offset="1" stop-color="#4a0b08"/></linearGradient><linearGradient id="odr" x2="0" y2="1"><stop offset="0" stop-color="#f0d6a4"/><stop offset=".5" stop-color="#d9b274"/><stop offset="1" stop-color="#a87a40"/></linearGradient>
<filter id="olo" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale=".9" result="d"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3.6 2.6" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></defs></svg>'''
def telefon(x,y,r=31): # tarcza telefonu, na środku plus
    o=f'<g transform="translate({x} {y})"><circle r="{r}" fill="url(#bak)" filter="url(#wn)" stroke="#0a0706" stroke-width=".6"/><circle r="{r*.965:.2f}" fill="none" stroke="#fff" stroke-opacity=".13" stroke-width=".8"/><circle r="{r*.90:.2f}" fill="none" stroke="#000" stroke-opacity=".6" stroke-width="1"/>'
    for i in range(10):
        a=math.radians(-62-i*29.5); X,Y=r*.67*math.cos(a),r*.67*math.sin(a); o+=f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{r*.150:.2f}" fill="url(#dzi)" stroke="#070504" stroke-width=".9"/><path d="M{X-r*.13:.2f} {Y-r*.05:.2f}A{r*.145:.2f} {r*.145:.2f} 0 0 1 {X+r*.13:.2f} {Y-r*.05:.2f}" stroke="#000" stroke-opacity=".45" stroke-width="1.100" fill="none"/>'+O(f'{X:.2f}',f'{Y+2.3:.2f}',str((i+1)%10),6.2,'#2b1f16','middle',700)
    o+=f'<path d="M{r*.60:.2f} {r*.30:.2f}L{r*.90:.2f} {r*.47:.2f}" stroke="#2f2820" stroke-width="3.200" stroke-linecap="round" transform="rotate(16)"/><path d="M{r*.60:.2f} {r*.30:.2f}L{r*.90:.2f} {r*.47:.2f}" stroke="url(#stl)" stroke-width="2.200" stroke-linecap="round" transform="rotate(16)"/>'
    c=r*.42; a=c*.52; return o+f'<circle r="{c:.2f}" fill="url(#zlt)" stroke="#120c08" stroke-width=".8"/><circle r="{c*.87:.2f}" fill="url(#cel)" stroke="#5a3d18" stroke-width=".4"/><path d="M-{a:.2f} 0H{a:.2f}M0 -{a:.2f}V{a:.2f}" stroke="{KR}" stroke-width="{c*.21:.2f}" stroke-linecap="round"/><path d="M-{r*.80:.2f} -{r*.42:.2f}A{r*.91:.2f} {r*.91:.2f} 0 0 1 -{r*.2:.2f} -{r*.89:.2f}" stroke="#fff" stroke-width="1.600" opacity=".35" fill="none" stroke-linecap="round"/></g>'
def olowek(x,y,ro,d=58): # czerwony ołówek, x,y to czubek
    return f'<g transform="translate({x} {y}) rotate({ro})" filter="url(#wn)"><path d="M0 0L11 -4.200V4.200Z" fill="url(#odr)"/><path d="M0 0L4 -1.550V1.550Z" fill="#9c211a"/><path d="M11 -4.200Q13 -2.800 11 -1.400Q13 0 11 1.400Q13 2.800 11 4.200H{d}V-4.200Z" fill="url(#oc)"/><rect x="{d}" y="-4.200" width="2" height="8.400" fill="#e6d3a6"/><rect x="{d+2}" y="-4.200" width="6" height="8.400" rx="1.200" fill="url(#oc)"/><text class="os" x="{d-26}" y="1.900" style="font-size:5.200px;letter-spacing:.8px" fill="#f0d59c">P.R.L.</text></g>'
def rama(): return f'<rect x="9" y="9" width="264" height="162" fill="none" stroke="{l}" stroke-width="1.600"/><rect x="12" y="12" width="258" height="156" fill="none" stroke="{l}" stroke-width=".5"/>'
def w1():
    o=baza('w1',103,(('x',182,.8),('y',90,.6)))
    t=rama()+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()+O(320,24,'NADANO DNIA',7.5,BR,'middle',500,.7)+O(320,164,'DOPISZ',10.5,KR,'middle',ls=1.2); o+=DR(t)
    for i,(x,ro) in enumerate(((19,-.5),(22,.4),(18,-.25))): o+=tasma('w1',i,x,49.5+i*20.8,Z4[i],ro=ro)
    return o+tasma('w1',3,20,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,.4)+M(262,34,'№ 0365',13.5,KR,'end')+DN()+O(320,43,'31 XII',17,KR,'middle')+telefon(320,103,33)
def w2(): # cały odcinek jest kuponem
    o=baza('w2',119,(('x',70,.7),('y',118,.6)),pas=((288,10,353,170,(124,27,21),.96),))
    c='#f3e4c2'; t=rama()+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()
    t+=f'<rect x="291.5" y="13.500" width="58" height="153" fill="none" stroke="{c}" stroke-width=".9" stroke-dasharray="3.500 2"/>'+O(320.5,30,'NADANO',8,c,'middle',500,1)+L(299,53.5,342,53.5,c,.7)+O(320.5,146,'DOPISZ',12.5,c,'middle',ls=1.2)+O(320.5,157.5,'SPRAWĘ',9,c,'middle',500,1.4)
    t+=f'<path d="M303 97H338M320.500 79.500V114.500" stroke="{c}" stroke-width="6"/>'+''.join(f'<path d="M{a} {b}h{8*s1}M{a} {b}v{8*s2}" stroke="{c}" stroke-width="1.100"/>' for a,b,s1,s2 in ((297,73,1,1),(344,73,-1,1),(297,121,1,-1),(344,121,-1,-1))); o+=DR(t)
    # nożyczki na linii odcinania
    o+=f'<g transform="translate(281 20) rotate(90) scale(.82)" fill="none" stroke="{l}" stroke-width="1.700" stroke-linecap="round"><circle cx="-9" cy="-4.600" r="3.100"/><circle cx="-9" cy="4.600" r="3.100"/><path d="M-6.400 -3L9 4M-6.400 3L9 -4"/></g>'
    for i,(x,ro) in enumerate(((19,.4),(24,-.5),(19,.3))): o+=tasma('w2',i,x,49.5+i*20.8,Z4[i],ro=ro)
    return o+tasma('w2',3,21,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,-.3)+M(262,34,'№ 0365',13.5,KR,'end')+DN()+O(320.5,48,'31 XII',16,c,'middle')
def w3(): # czerwony ołówek
    o=baza('w3',137,(('x',150,.9),('y',92,.6)))
    t=rama()+S_(20,35,'TELEGRAM',23,l,ls=2)+L(12,43,270,43,s=1.2)+L(12,45.2,270,45.2,s=.4)+dol()+O(320,24,'NADANO DNIA',7.5,BR,'middle',500,.7)+L(294,49,346,49,s=.7); o+=DR(t)
    for i,(x,ro) in enumerate(((19,-.5),(25,.5),(18,-.3))): o+=tasma('w3',i,x,49.5+i*20.8,Z4[i],ro=ro,rw=True)
    k='#a3231b'; q_=lambda d,s: f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"/>'
    r=q_('M297 84C296 66 311 58 324 60C340 62 348 75 344 90C340 105 323 110 310 104C299 99 294 86 301 73C305 66 312 62 321 61',2)+q_('M306 84.500C313 83 326 84.500 335 83',3.4)+q_('M320.500 69.500C319.500 78 321.500 90 320 98.500',3.4)
    r+=f'<g transform="rotate(-5 318 126)"><text x="318" y="127" text-anchor="middle" style="font-family:GRA,GRAE;font-size:21px" fill="{k}" stroke="{k}" stroke-width=".7">dopisz</text></g>'+q_('M299 133.500C309 130.500 325 130 339 127.500',1.7)
    return o+tasma('w3',3,20,112.5,'I JESZCZE 2 SPRAWY',12.5,400,BR,.4,True)+M(262,34,'№ 0365',13.5,KR,'end')+DN()+O(320,42.5,'31 XII',16.5,KR,'middle')+f'<g filter="url(#olo)">{r}</g>'+olowek(291,161,-7,53)
if __name__=='__main__': zdj2('/home/claude/Telegram - kolejne plusy.png',(('4  Plus na tarczy telefonu',w1),('5  Plus jako kupon do oderwania',w2),('6  Plus czerwonym ołówkiem',w3)))
