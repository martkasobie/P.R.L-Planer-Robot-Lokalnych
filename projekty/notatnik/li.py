import sys; sys.path.insert(0,'/tmp')
from nav import *; from arw import D
from PIL import Image
Z=Image.new('RGB',(4*800-14,1600),'#8a857c')
with sync_playwright() as p:
    b=p.chromium.launch(); O=dict(viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
    for i,noc in enumerate((False,True)):
        pg=strona(b,**O); wejdz(pg,noc=noc); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/l1.png')
        if i==0: pg.screenshot(path='/tmp/zb.png',clip=dict(x=150,y=350,width=240,height=80))
        pg.evaluate(D); pg.evaluate("state.notes[0].waz=true; state.notes[0].content+='<div><br></div><div>Blachę wyłożyć papierem. Ciasto przełożyć, wyrównać łyżką i posypać skórką.</div>'; renderArchiveFolders(); renderArchiveNotes(); openModalUI('archive-fullscreen'); loadNoteForEdit(1)")
        pg.wait_for_timeout(600); pg.screenshot(path='/tmp/l2.png'); print(pg.errs); pg.context.close()
        Z.paste(Image.open('/tmp/l2.png').convert('RGB'),(i*800,0)); Z.paste(Image.open('/tmp/l1.png').convert('RGB'),((2+i)*800,0))
    b.close()
Z.save('/home/claude/Kartka w linie i pieczatka.png'); Z.resize((1596,800)).save('/tmp/a.png')
z=Image.open('/tmp/zb.png'); z.resize((z.width*3,z.height*3)).save('/tmp/b.png')
