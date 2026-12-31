import sys; sys.path.insert(0,'/tmp')
from arw import *
from PIL import Image,ImageDraw,ImageFont
A='#archive-fullscreen'; T=A+' > div:first-child'; G='#pane-list > div:nth-child(2)'; S_='#pane-list > div:nth-child(3)'; E='#pane-editor > div:nth-child(2)'; F='#pane-editor > div:last-child'
WSP=f'''
{A},{A} *{{--tw-shadow:0 0 #0000}} .marked{{background:#e6c877!important}}
{A} .opacity-\\[0\\.03\\]{{display:none}}
{A} button{{box-shadow:none!important;border-radius:2px;transition:none}}
{A} input,{A} select,{A} textarea{{border-radius:2px;box-shadow:none!important}}
.note-checkbox{{appearance:none;-webkit-appearance:none;border:1.5px solid var(--c)!important;background:transparent!important;border-radius:2px}}
#archive-notes-list{{padding:0!important}} .archive-item{{margin:0!important}}
.archive-item .flex.gap-1 button{{font-family:'Oswald',sans-serif!important;font-weight:500!important;font-size:11px!important;letter-spacing:.4px;padding:7px 8px!important;background:var(--pb)!important;color:var(--pt)!important;border:1px solid var(--pr)!important}}
.archive-item .flex.gap-1 button.odp{{background:var(--r)!important;color:#f6ecd4!important;border-color:var(--r)!important}}
.archive-item .text-gray-600,.archive-item .text-gray-600 span{{color:var(--b)!important;font-size:11px!important}} .archive-item .font-bold.truncate{{color:var(--c)!important;font-size:15px!important}}
.folder-item span{{color:inherit!important}} .folder-item button{{background:transparent!important;color:var(--r)!important;border:1px solid transparent!important;font-size:15px}}
.folder-item.active{{background:var(--r)!important;color:#f6ecd4!important}}
#note-search,#note-folder-select{{background:var(--pole)!important;border:1px solid var(--pr)!important;color:var(--c)!important}} #note-search::placeholder{{color:var(--b)!important}}
{E} input{{border-bottom:1.5px solid var(--c)!important;color:var(--r)!important}} #note-tags-input{{color:var(--b)!important}}
#btn-cancel-edit{{background:transparent!important}}
#pane-editor,#pane-list,#archive-folder-list,#pane-folders{{background:var(--p)!important}} {A} > .flex-1{{background:var(--p)!important}} #pane-list,#pane-folders{{border-color:var(--pr)!important}}
.viewer-footer{{color:#1f1a15!important}} .viewer-paper{{border-color:var(--pr)!important}} #note-viewer-overlay{{background:var(--tl)!important}} .close-viewer-btn{{box-shadow:none!important;border-width:2px!important}}
'''
PAP='url(http://localhost:8765/grafika/papier.webp)'
W={
'a':('A  Ciepły papier','''A{--c:#1f1a15;--b:#5f5241;--r:#8c1c1c;--p:#efe6d2;--pb:#f7f0df;--pt:#1f1a15;--pr:#a89878;--pole:#f9f3e4;--tl:#2a2420}'''.replace('A{',':root{')+f'''
{T}{{background:#2a2420!important;border-bottom-width:3px!important}} {T} button:not(:last-child){{background:transparent!important;border-color:#8a7a62!important}} {T} > div button{{background:transparent!important;border-color:#8a7a62!important;color:#efe6d2!important}}
{G}{{background:#e2d6ba!important;border-bottom:1px solid #a89878!important}} {G} span{{color:#1f1a15!important}} {G} button{{color:#8c1c1c!important;border-color:#8c1c1c!important}}
{S_}{{background:#e2d6ba!important;border-color:#a89878!important}}
#archive-notes-list,#note-editor,#archive-folder-list{{background:{PAP},#efe6d2!important;background-blend-mode:multiply}}
.archive-item{{background:transparent!important;border:0!important;border-bottom:1px solid #c9bb9b!important}} .folder-item{{border-color:#c9bb9b!important;color:#1f1a15!important}}
#pane-folders > button{{background:#e2d6ba!important;color:#1f1a15!important;border-bottom:1px solid #a89878!important}} #pane-folders > button span{{color:inherit!important}}
{E}{{background:#e2d6ba!important;border-bottom:1px solid #a89878!important}} {F}{{background:#2a2420!important;border:0!important}} {F} button{{border-color:#8a7a62!important}} {F} .flex.items-center > div button:last-child,{F} .flex.items-center > button{{background:transparent!important;color:#efe6d2!important}}
.viewer-paper{{background:{PAP},#efe6d2!important;background-blend-mode:multiply!important}}'''),
'b':('B  Druk urzędowy',''':root{--c:#1f1a15;--b:#5f5241;--r:#8c1c1c;--p:#f3ecda;--pb:transparent;--pt:#1f1a15;--pr:#1f1a15;--pole:transparent;--tl:#d9ccb0}'''+f'''
{A}{{background:#f3ecda!important}} {T}{{background:#f3ecda!important;color:#1f1a15!important;border-bottom:4px double #1f1a15!important}} {T} button{{background:transparent!important;color:#1f1a15!important;border:1.5px solid #1f1a15!important}} {T} > button{{color:#8c1c1c!important;border-color:#8c1c1c!important}}
{G}{{background:transparent!important;border:0!important;padding-bottom:4px!important}} {G} span{{color:#1f1a15!important;font-size:19px!important;font-weight:700}} {G} button{{color:#8c1c1c!important;border-color:#8c1c1c!important}}
{S_}{{background:transparent!important;border-bottom:1.5px solid #1f1a15!important;padding:4px 12px 12px!important}} #note-search{{border:0!important;border-bottom:1px dashed #5f5241!important;border-radius:0;padding-left:0!important}}
#archive-notes-list,#note-editor,#archive-folder-list,#pane-editor,#pane-list{{background:{PAP},#f3ecda!important;background-blend-mode:multiply}}
.archive-item{{background:transparent!important;border:0!important;border-bottom:1px solid #1f1a1555!important}} .archive-item .font-bold.truncate{{font-family:'Courier Prime',monospace!important;font-weight:700;letter-spacing:0!important}}
.archive-item .flex.gap-1 button{{border:0!important;border-bottom:1.5px solid #1f1a15!important;border-radius:0!important;padding:4px 1px!important;margin-left:9px}} .archive-item .flex.gap-1 button.odp{{background:transparent!important;color:#8c1c1c!important;border-color:#8c1c1c!important}}
.folder-item{{border-color:#1f1a1555!important;color:#1f1a15!important}} .folder-item.active{{background:transparent!important;color:#8c1c1c!important;box-shadow:inset 6px 0 0 #8c1c1c}} #pane-folders > button{{background:#f3ecda!important;color:#1f1a15!important;border-bottom:1.5px solid #1f1a15!important}} #pane-folders > button span{{color:inherit!important}}
{E}{{background:transparent!important;border-bottom:1.5px solid #1f1a15!important}} {E} button{{background:transparent!important;color:#1f1a15!important;border:1.5px solid #1f1a15!important}}
{F}{{background:#f3ecda!important;border-top:4px double #1f1a15!important}} {F} button{{background:transparent!important;color:#1f1a15!important;border:1.5px solid #1f1a15!important}} {F} > div:last-child button:last-child{{background:#8c1c1c!important;color:#f6ecd4!important;border-color:#8c1c1c!important}}
.viewer-paper{{background:{PAP},#f3ecda!important;background-blend-mode:multiply!important;box-shadow:0 3px 10px rgba(60,40,15,.35)!important}} .viewer-title{{font-family:'Courier Prime',monospace!important;font-weight:700;font-size:1.55rem!important}} .close-viewer-btn{{background:#f3ecda!important;color:#8c1c1c!important;border-color:#8c1c1c!important}}'''),
'c':('C  Karton teczki',''':root{--c:#241a10;--b:#5f4c33;--r:#8c1c1c;--p:#d8c194;--pb:#e4d0a6;--pt:#241a10;--pr:#8f7345;--pole:#f4ead2;--tl:#a98a56}'''+f'''
{A}{{background:#bfa06a!important}} {T}{{background:{PAP},#bd9d66!important;background-blend-mode:multiply!important;color:#241a10!important;border-bottom:1px solid #7d6236!important}} {T} button{{background:#f4ead2!important;color:#241a10!important;border:1px solid #7d6236!important}} {T} > button{{background:#8c1c1c!important;color:#f6ecd4!important;border-color:#5f1010!important}}
{A} > .flex-1,#archive-notes-list,#pane-list,#archive-folder-list{{background:{PAP},#d8c194!important;background-blend-mode:multiply!important}}
{G}{{background:transparent!important;border:0!important;padding-bottom:2px!important}} {G} span{{color:#241a10!important;font-size:17px!important}} {G} button{{color:#8c1c1c!important;border-color:#8c1c1c!important}}
{S_}{{background:transparent!important;border:0!important}}
#archive-notes-list{{padding:2px 8px 8px!important}} .archive-item{{background:{PAP},#f6eedb!important;background-blend-mode:multiply!important;border:1px solid #b79c6a!important;margin-bottom:7px!important;border-radius:3px;box-shadow:0 1.5px 3px rgba(70,45,10,.32)!important}}
.folder-item{{border-color:#b79c6a!important;color:#241a10!important}} #pane-folders > button{{background:#c9ab74!important;color:#241a10!important;border-bottom:1px solid #8f7345!important}} #pane-folders > button span{{color:inherit!important}}
{E}{{background:{PAP},#d8c194!important;background-blend-mode:multiply!important;border-bottom:1px solid #8f7345!important}} #pane-editor,#note-editor{{background:{PAP},#f6eedb!important;background-blend-mode:multiply!important}}
{F}{{background:#c9ab74!important;border-top:1px solid #8f7345!important}} {F} button{{background:#f4ead2!important;color:#241a10!important;border:1px solid #7d6236!important}} {F} > div:last-child button:last-child{{background:#8c1c1c!important;color:#f6ecd4!important;border-color:#5f1010!important}}
.viewer-paper{{background:{PAP},#f6eedb!important;background-blend-mode:multiply!important;box-shadow:0 3px 10px rgba(60,40,15,.45)!important}} .close-viewer-btn{{border-color:#f4ead2!important}}''')}
JS='''document.querySelectorAll('.archive-item .flex.gap-1 button:first-child').forEach(b=>{b.textContent=b.textContent.replace('📌','').trim(); if(b.textContent==='ODEPNIJ') b.classList.add('odp')});'''
if __name__=='__main__':
    P=[]
    for k,(t,c) in W.items():
        idz(WSP+c,JS,'v'+k); 
    f=ImageFont.truetype('/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_gruby.ttf',44); f2=ImageFont.truetype('/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_sredni.ttf',30)
    for pref,t in (('te','Teraz'),)+tuple(('v'+k,W[k][0]) for k in W):
        S=Image.new('RGB',(4*590+50,1200+150),'#8a857c'); d=ImageDraw.Draw(S); d.text((30,14),t,font=f,fill='#f6efde')
        for i,n in enumerate(('Spis','Kartoteka','Pisanie','Czytanie')): x=30+i*590; d.text((x+4,84),n,font=f2,fill='#f6efde'); a=Image.open(f'/tmp/{pref}{i+1}.png').convert('RGB').resize((560,1140),Image.LANCZOS); S.paste('#1d1814',(x-4,126,x+564,1274)); S.paste(a,(x,130))
        S=S.crop((0,0,S.width,1300)); S.save(f'/tmp/s_{pref}.png'); P.append(S)
    Z=Image.new('RGB',(P[0].width,sum(p.height for p in P[1:])),'#8a857c'); y=0
    for p in P[1:]: Z.paste(p,(0,y)); y+=p.height
    Z.save('/home/claude/Notatnik - prosto, 3 wersje.png'); print(Z.size)
