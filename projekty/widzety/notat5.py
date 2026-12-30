# Teczki z wystającymi papierami, jedna pusta; bez spinacza
from notat3 import *
def plik(Y,x,w,y,rot,n=3): # kilka kartek w jednej teczce
    K=['#e4d8ba','#f1e8d2','#f9f4e7','#efe3c4']; o=''
    for i in range(n):
        r=rot+(i-(n-1)/2)*1.7; dx=(i-(n-1)/2)*3.2; yy=y+[0,4,7,10][i]
        o+=kar(Y,x+dx,w,yy,r,K[(i+n)%4]) if i==n-1 else f'<g transform="rotate({r:.1f} {x+dx+w/2} {Y})"><rect x="{x+dx}" y="{yy}" width="{w}" height="{Y-yy+4}" fill="{K[i]}" stroke="#8a7a58" stroke-width=".5" filter="url(#c1)"/></g>'
    return o
def d():
    Y=64; random.seed(3); o=wnetrze(Y)
    o+=plik(Y,174,78,2,1.4)+tecz(Y,16,196,22,'#d3a85f','E–K',98,-.2)
    o+=plik(Y,206,54,13,-1.2,2)+tecz(Y,150,204,22,'#4d443c','P–S',116,.3)
    o+=plik(Y,24,80,16,-1.6)+tecz(Y,16,180,39,'#b98d58','A–D',10,0)
    o+=tecz(Y,130,224,39,'#8c1c1c','T–Ż',164,-.2)
    o+=plik(Y,214,48,27,1.5,2)+tecz(Y,104,170,42,'#6a1d15','L–O',52,.2)
    return SV(Y+132,o+front(Y))
def e():
    Y=58; random.seed(9); o=wnetrze(Y)
    o+=plik(Y,172,88,1,1.2)+tecz(Y,16,220,19,'#d3a85f','H–M',94,-.2)
    o+=plik(Y,262,84,10,1.8)+tecz(Y,146,208,33,'#8c1c1c','T–Ż',146,.2)
    o+=plik(Y,22,82,11,-1.8)+tecz(Y,16,190,34,'#6a1d15','A–G',14,0)
    o+=tecz(Y,150,150,36,'#b98d58','N–S',44,0)
    return SV(Y+132,o+front(Y))
if __name__=='__main__':
    src=open('notat4.py').read(); src=src[src.index('    def kaf('):]
    src=src.replace('"Mniej akt","pięć teczek i dwie kartki"','"Pięć teczek","papiery w czterech, teczka T–Ż pusta"').replace('"Najmniej","cztery teczki i jedna kartka"','"Cztery teczki","papiery w trzech, teczka N–S pusta"')
    exec('if 1:\n'+src)
