# Teczki w przybrudzonych beżach, lekko przechylone, kartki tylko odrobinę wystają
from notat3 import *
from przep import DP
_n=[0]
def te(Y,x,w,y,k,l,tx,rot,pap=1,brud=1):
    _n[0]+=1; c=f'tb{_n[0]}'; b=y+13; X=x+w/2
    p=f'M{x} {b+2}Q{x} {b} {x+2} {b}H{x+tx}L{x+tx+5} {y+1.5}Q{x+tx+5.6} {y} {x+tx+7.5} {y}H{x+tx+44.5}Q{x+tx+46.4} {y} {x+tx+47} {y+1.5}L{x+tx+52} {b}H{x+w-2}Q{x+w} {b} {x+w} {b+2}V{Y+14}H{x}Z'
    ka=''
    if pap: ka=''.join(f'<rect x="{x+a}" y="{b-h}" width="{w-a-q}" height="{Y-b+20}" fill="{f}" stroke="#8a7a58" stroke-width=".5" transform="rotate({r} {X} {Y})"/>' for a,q,h,f,r in ((9,16,6.5,'#e6dabb',-.9),(15,8,5,'#f3ebd6',.8),(12,13,3.2,'#ece0c4',0)))
    return f'<g transform="rotate({rot} {X} {Y+6})">{ka}<clipPath id="{c}"><path d="{p}"/></clipPath><g filter="url(#c1)"><path d="{p}" fill="{k}"/></g><g clip-path="url(#{c})"><rect x="{x}" y="{y}" width="{w}" height="{Y-y+16}" fill="{k}"/><rect x="{x}" y="{y}" width="{w}" height="{Y-y+16}" fill="url(#t_karton)" style="{EL}"/><rect x="{x}" y="{y}" width="{w}" height="{Y-y+16}" filter="url(#bp{brud})" opacity=".5" style="{EL}"/><rect x="{x}" y="{y}" width="{w}" height="{Y-y+16}" filter="url(#pyl)" opacity=".3"/><path d="{p}" fill="none" stroke="#5a4326" stroke-width="3" opacity=".2"/><path d="M{x} {b+.8}H{x+tx}M{x+tx+8} {y+.8}H{x+tx+44}M{x+tx+52} {b+.8}H{x+w}" stroke="#fff" stroke-width=".9" opacity=".4"/></g><rect x="{x+tx+9}" y="{y+2.600}" width="34" height="11.500" fill="#efe5cb" stroke="#7a6a4a" stroke-width=".4"/>'+T(x+tx+26,y+12,l,'cp',10,'#2a2118',700,'middle')+'</g>'
B=['#d9c79e','#c0a878','#a58b60','#efd7a0','#8d7651']
def f():
    Y=50; o=wnetrze(Y)
    o+=te(Y,100,150,9,B[0],'H–M',34,2,1,2)+te(Y,212,138,14,B[4],'T–Ż',76,-2.3,1,3)+te(Y,18,146,21,B[1],'A–G',14,-2.2,1,1)+te(Y,150,160,25,B[3],'N–S',42,1.4,0,5)
    return SV(Y+132,o+front(Y))
def g():
    Y=52; o=wnetrze(Y)
    o+=te(Y,74,138,9,B[2],'E–K',28,1.8,1,4)+te(Y,206,138,11,B[0],'P–S',22,2.6,1,2)
    o+=te(Y,18,132,23,B[3],'A–D',12,-2.6,1,1)+te(Y,226,128,26,B[1],'T–Ż',68,-1.6,1,5)+te(Y,126,142,27,B[4],'L–O',38,-1,0,3)
    return SV(Y+132,o+front(Y))
if __name__=='__main__':
    src=open('notat4.py').read(); src=src[src.index('    def kaf('):]
    src=src.replace('kaf("6D","Mniej akt","pięć teczek i dwie kartki",d)','kaf("6F","Cztery beżowe teczki","jasna teczka N–S jest pusta",f)').replace('kaf("6E","Najmniej","cztery teczki i jedna kartka",e)','kaf("6G","Pięć beżowych teczek","ciemna teczka L–O jest pusta",g)').replace('{DO}<div','{DO}{DP}<div').replace('#e0837b;border-color:#b3554c','#c9694f;border-color:#a8503a')
    assert '6F' in src and '6G' in src
    exec('if 1:\n'+src)
