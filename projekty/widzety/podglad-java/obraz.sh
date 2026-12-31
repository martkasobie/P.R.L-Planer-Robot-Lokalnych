cd /tmp/st; L=dyscyplina/b2,dyscyplina/b5,dyscyplina/k2,dyscyplina/k4,dyscyplina/n2,meldunek/d3,meldunek/d4b,kal1/kal1,kal2/kal2,kal3/kal3,meldunek/szafa,dyscyplina/kwity
J="java -Duser.timezone=Europe/Warsaw -Djava.awt.headless=true -Dmain=/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main -cp cls com.martkasobie.prl.Proba"
$J a.json $L 2>&1 | grep -v Picked; $J b.json meldunek/d3,meldunek/d4b x 2>&1 | grep -v Picked
python3 - <<'P'
from PIL import Image,ImageDraw; import glob
S=Image.new('RGB',(1960,2000),'#8a857c'); x=y=mh=0
for f in sorted(glob.glob('/tmp/st/out/*.png')):
    i=Image.open(f).convert('RGBA'); i=i.resize((round(i.width*.7),round(i.height*.7)),Image.LANCZOS)
    if x+i.width>1960: x=0;y+=mh+4;mh=0
    S.paste(i,(x,y),i); x+=i.width+4; mh=max(mh,i.height)
S.crop((0,0,1960,y+mh)).save('/tmp/o.png')
P
