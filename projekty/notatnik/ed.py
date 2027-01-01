import sys; sys.path.insert(0,'/tmp')
from nav import *; from arw import D
from PIL import Image
K=dict(device_scale_factor=2,is_mobile=True,has_touch=True)
with sync_playwright() as p:
    b=p.chromium.launch(); n=0
    for noc,h,tag in ((0,800,'#ciasto #babcia #święta #niedziela #piekarnik #ulubione'),(0,480,'#ciasto #babcia #święta #niedziela'),(1,800,'#ciasto')):
        pg=strona(b,viewport=dict(width=393,height=h),**K); wejdz(pg,noc=bool(noc)); pg.evaluate(D); pg.evaluate("t=>{state.notes[0].waz=true; state.notes[0].tags=t; state.notes[0].content+='<div><br></div><div>Blachę wyłożyć papierem. Ciasto przełożyć, wyrównać łyżką i posypać skórką.</div>'; renderArchiveFolders(); renderArchiveNotes(); openModalUI('archive-fullscreen'); loadNoteForEdit(1)}",tag); pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/e{n}.png'); print(h,pg.evaluate("[document.querySelector('.nt-nagl').offsetHeight,document.querySelector('.nt-arkusz').offsetHeight,document.querySelector('.nt-narz').offsetHeight,document.activeElement.id,document.getElementById('note-tags-input').scrollHeight-document.getElementById('note-tags-input').offsetHeight]"),pg.errs); n+=1; pg.context.close()
    pg=strona(b,viewport={'width':1280,'height':800}); wejdz(pg); pg.evaluate(D); pg.evaluate("renderArchiveFolders(); renderArchiveNotes(); openModalUI('archive-fullscreen'); loadNoteForEdit(1)"); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/e3.png'); b.close()
S=Image.new('RGB',(2000,830),'#777')
for i in range(3): a=Image.open(f'/tmp/e{i}.png').convert('RGB'); S.paste(a.resize((393,a.height//2)),(i*400,0))
S.paste(Image.open('/tmp/e3.png').convert('RGB').resize((790,494)),(1205,0)); S.save('/tmp/a.png')
