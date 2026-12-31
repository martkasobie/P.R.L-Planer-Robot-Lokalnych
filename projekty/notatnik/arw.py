import sys; sys.path.insert(0,'/tmp')
from nav import *
D='''state.folders=[{id:'main',name:'GŁÓWNE AKTA'},{id:'f1',name:'DOM I OGRÓD'},{id:'f2',name:'PRZEPISY'},{id:'f3',name:'URZĘDY'}];
const T=[['Sernik babci Zosi','<div>1 kg twarogu, 6 jajek,</div><div>szklanka cukru, pół kostki masła, skórka z jednej pomarańczy.</div><div><br></div><div>Piec godzinę w 180 stopniach. Nie otwierać piekarnika!</div><div><br></div><div>Mama mówi, że najlepszy jest na drugi dzień.</div>','#ciasto','f2'],['Lista na działkę','grabie','#ogród','f1'],['Numer sprawy w urzędzie','GK.6220','#ważne #urząd','f3'],['Pomysł na prezent dla mamy','szal','#rodzina','main'],['Ogórki małosolne','koper','#przetwory','f2'],['Wymiary okna w kuchni','120','#remont','f1'],['Książki do przeczytania','Lalka','','main']];
state.notes=T.map((t,i)=>({id:i+1,title:t[0],content:t[1],tags:t[2],folderId:t[3],date:(31-i*3)+'.12.2026'})); state.pinnedNoteIds=[3]; state.citizenName='Obywatelka'; saveState();'''
def ekrany(pg,pref,css='',js=''):
    if css: pg.add_style_tag(content=css)
    pg.evaluate("renderArchiveFolders();renderArchiveNotes();openModalUI('archive-fullscreen')"); pg.evaluate(js or '0'); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/{pref}1.png')
    pg.evaluate("toggleFolderDrawer()"); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/{pref}2.png'); pg.evaluate("toggleFolderDrawer()"); pg.wait_for_timeout(500)
    pg.evaluate("loadNoteForEdit(1)"); pg.evaluate(js or '0'); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/{pref}3.png')
    pg.evaluate("goBackFromEditor()"); pg.wait_for_timeout(700); pg.evaluate("viewNoteInternal(1)"); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/{pref}4.png')
def idz(css,js,pref,noc=False):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=strona(b,viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True); wejdz(pg,noc=noc); pg.evaluate(D); ekrany(pg,pref,css,js); print(pref,pg.errs); b.close()
if __name__=='__main__':
    idz('','','te'); from PIL import Image
    S=Image.new('RGB',(1600,800)); [S.paste(Image.open(f'/tmp/te{i}.png').convert('RGB').resize((393,800)),((i-1)*400,0)) for i in (1,2,3,4)]; S.save('/tmp/te.png')
