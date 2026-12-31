import sys; sys.path.insert(0,'/tmp')
import arw; from arw import *; from arv import WSP,W
from PIL import Image,ImageDraw,ImageFont
BAZA=WSP+W['a'][1]+'''
#archive-notes-list li{list-style:none} .nx{display:flex;align-items:center;gap:10px;padding:11px 12px;border-bottom:1px solid #c9bb9b;position:relative}
.nx .t{font:500 15.5px Oswald;letter-spacing:.3px;color:#1f1a15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} .nx .d{font:400 11.5px 'Courier Prime';color:#5f5241;margin-top:2px} .nx .d b{color:#5f5241}
.nx .s{flex:1;min-width:0} .nb{font:500 11px Oswald;letter-spacing:.4px;padding:7px 8px;background:#f7f0df;border:1px solid #a89878;border-radius:2px;color:#1f1a15;text-transform:uppercase;white-space:nowrap} .nb.on{background:#8c1c1c;border-color:#8c1c1c;color:#f6ecd4} .ng{display:flex;gap:5px;flex-shrink:0}
.nl{font:500 12px Oswald;letter-spacing:.4px;color:#1f1a15;border-bottom:1.5px solid #1f1a15;padding:2px 1px} .nl.on{color:#8c1c1c;border-color:#8c1c1c}
.nsek{font:700 12px Oswald;letter-spacing:1.2px;padding:9px 12px 5px;color:#5f5241;border-bottom:1.5px solid #5f5241} .nsek.r{color:#8c1c1c;border-color:#8c1c1c}
.ntk{display:flex;gap:6px;overflow:hidden;padding-top:8px} .ntk span{font:500 12px Oswald;letter-spacing:.5px;padding:5px 9px;border:1px solid #a89878;border-radius:2px;white-space:nowrap;background:#f7f0df;color:#1f1a15} .ntk span.on{background:#8c1c1c;color:#f6ecd4;border-color:#8c1c1c}
.nwaz{display:inline-flex;align-items:center;gap:7px;font:500 13px Oswald;letter-spacing:.6px;color:#8c1c1c;margin-left:auto}
.nrz{display:flex;gap:8px;align-items:center;margin-top:2px} .nrz textarea{flex:1!important;min-width:0} .nrz select{flex:1!important}
.ndol{display:flex;gap:8px;width:100%;max-width:800px;margin:0 0 12px;position:relative;z-index:3} .ndol .nb{flex:1;text-align:center;padding:11px 4px;font-size:13px}
#note-viewer-overlay .viewer-paper{min-height:560px!important;margin-bottom:14px!important}
'''
JS_=r'''
const K='#a3231b', WAZ=[1,3], PRZ=[3], v=VAR;
const wyk=(s,o='')=>`<svg width="${s}" height="${s}" viewBox="0 0 40 40" fill="none" stroke="${o||K}" stroke-linecap="round" style="flex-shrink:0;display:block"><path d="M7 21C6 11 14 5 22 6C32 7 36 15 34 23C32 32 23 36 15 33C9 31 6 25 9 17" stroke-width="2.4"/><path d="M21 12.5L20.300 23" stroke-width="3.6"/><path d="M20 28.600V28.800" stroke-width="4"/></svg>`;
const pust=s=>`<svg width="${s}" height="${s}" viewBox="0 0 40 40" fill="none" stroke="#a89878" style="flex-shrink:0;display:block"><circle cx="20.500" cy="20" r="13.500" stroke-width="1.700" stroke-dasharray="3 3.500"/></svg>`;
const wst=(w=16,h=30)=>`<svg width="${w}" height="${h}" viewBox="0 0 16 30" style="display:block"><path d="M0 0H16V30L8 23L0 30Z" fill="#8c1c1c"/></svg>`;
const pusw=(w=16,h=24)=>`<svg width="${w}" height="${h}" viewBox="0 0 16 24" style="display:block"><path d="M1 0V22L8 16L15 22V0" fill="none" stroke="#a89878" stroke-width="1.400" stroke-dasharray="3 2.500"/></svg>`;
const kolko=(l,t)=>`<svg viewBox="0 0 200 40" preserveAspectRatio="none" style="position:absolute;left:-17px;top:${t}px;width:calc(100% + 34px);height:${l}px;max-width:none;overflow:visible" fill="none" stroke="${K}" stroke-linecap="round"><path d="M8 22C6 8 60 3 112 3.500C168 4 197 11 196 21C195 33 142 37.500 92 37C40 36.500 4 32 7 18C9 10 34 6 58 4.500" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>`;
const rog=(s=22,t='#d8cbab')=>`<svg width="${s}" height="${s}" viewBox="0 0 22 22" style="position:absolute;right:0;top:0"><path d="M0 0H22V22Z" fill="${t}"/><path d="M0 0L22 22L1.500 20.500Q0 20 0 18Z" fill="#8c1c1c"/><path d="M0 0L22 22" stroke="#4a0d0d" stroke-width=".7"/><path d="M.8 2V18.500" stroke="#c04a3c" stroke-width=".6" opacity=".7"/></svg>`;
const et=`<span style="font:500 10.500px Oswald;letter-spacing:1px;background:#8c1c1c;color:#f6ecd4;padding:2px 6px 3px;border-radius:1.500px">WAŻNE</span>`;
const plain=h=>{const d=document.createElement('div');d.innerHTML=h.replace(/<\/div>/g,' </div>');return d.textContent.replace(/\s+/g,' ').trim()};
const TR={2:'grabie, sznurek, nasiona rzodkiewki, konewka',3:'GK.6220.14.2026, pokój 12, pani Halina',4:'szal wełniany albo herbata z cytryną',5:'koper, czosnek, łyżka soli na litr wody',6:'120 na 145, karnisz 160',7:'Lalka, Zły, Solaris'};
const pb=n=>`<button class="nb ${PRZ.includes(n.id)?'on':''}">${PRZ.includes(n.id)?'Odepnij':'Przypnij'}</button>`, ed=`<button class="nb">Edytuj</button>`;
const dt=n=>`<div class="d">${n.date} ${n.tags?`<b>&nbsp;${n.tags}</b>`:''}</div>`;
const L=document.getElementById('archive-notes-list'), N=state.notes, waz=n=>WAZ.includes(n.id);
if(KROK==='spis'){
  const g=document.querySelector('#pane-list > div:nth-child(2)'), s=document.querySelector('#pane-list > div:nth-child(3)');
  if(v===1) L.innerHTML=N.map(n=>`<li class="nx" style="padding-left:8px">${waz(n)?wyk(33):pust(33)}<div class="s"><div class="t">${n.title}</div>${dt(n)}</div><div class="ng">${pb(n)}${ed}</div></li>`).join('');
  if(v===2){ const w=n=>`<li class="nx" style="${waz(n)?'box-shadow:inset 5px 0 0 #8c1c1c;padding-left:17px;background:#f7f0dfaa':''}">${waz(n)?rog():''}<div class="s"><div class="t">${n.title}</div>${dt(n)}</div><div class="ng" style="${waz(n)?'margin-right:14px':''}">${pb(n)}${ed}</div></li>`; L.innerHTML=`<li class="nsek r">WAŻNE</li>`+N.filter(waz).map(w).join('')+`<li class="nsek">POZOSTAŁE</li>`+N.filter(n=>!waz(n)).map(w).join(''); }
  if(v===3) L.innerHTML=N.slice(0,6).map(n=>`<li class="nx" style="align-items:flex-start;padding:10px 12px 9px 40px"><div style="position:absolute;left:13px;top:0">${waz(n)?wst(15,30):pusw(15,22)}</div><div class="s"><div class="t">${n.title}</div><div class="d" style="font-size:13px;color:#1f1a15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${TR[n.id]||plain(n.content)}</div><div style="display:flex;align-items:center;gap:14px;margin-top:5px"><div class="d" style="flex:1;margin:0">${n.date} <b>&nbsp;${n.tags}</b></div><span class="nl ${PRZ.includes(n.id)?'on':''}">${PRZ.includes(n.id)?'ODEPNIJ':'PRZYPNIJ'}</span><span class="nl">EDYTUJ</span></div></div></li>`).join('');
  if(v===4){ s.insertAdjacentHTML('beforeend',`<div class="ntk"><span class="on">WSZYSTKIE</span><span>GŁÓWNE</span><span>DOM I OGRÓD</span><span>PRZEPISY</span><span>URZĘDY</span></div>`); L.innerHTML=N.map(n=>`<li class="nx" style="padding:${waz(n)?'14px 12px 13px 24px':'11px 12px 11px 24px'}"><div class="s" style="overflow:visible"><div style="position:relative;display:inline-block;max-width:100%">${waz(n)?kolko(29,-3):''}<div class="t" style="position:relative">${n.title}</div></div>${dt(n).replace('margin-top','x')}</div><div class="ng">${pb(n)}${ed}</div></li>`).join(''); }
  if(v===5){ g.style.display='none'; const b=s.querySelector('button'); s.style.paddingTop='12px'; L.insertAdjacentElement('afterend',Object.assign(document.createElement('div'),{innerHTML:`<div style="padding:10px 12px 14px;background:#e2d6ba;border-top:1px solid #a89878;position:relative;z-index:12"><button style="width:100%;background:#8c1c1c;color:#f6ecd4;font:700 17px Oswald;letter-spacing:1px;padding:12px">+ ZAKŁADAM NOWE AKTA</button></div>`})); b.style.display='none'; L.innerHTML=N.map(n=>`<li class="nx" style="padding:14px 14px"><div class="s"><div class="t" style="font-size:17px;${waz(n)?'color:#8c1c1c':''}">${n.title}</div><div class="d" style="display:flex;gap:8px;align-items:center;margin-top:4px">${waz(n)?et:''}${PRZ.includes(n.id)?'<span>przypięta</span>':''}<span>${n.tags||'bez tagu'}</span></div></div><div class="d" style="font-size:13px;color:#1f1a15">${n.date.slice(0,5)}</div></li>`).join(''); }
}
if(KROK==='pisz'){
  const e=document.querySelector('#pane-editor > div:nth-child(2)'), g=e.children[0], r=e.children[2], f=document.querySelector('#pane-editor > div:last-child'), t=document.getElementById('note-title-input'), ed_=document.getElementById('note-editor');
  g.style.width='100%'; r.className='nrz'; const zn={1:`${wyk(28)}WAŻNE`,2:`<span style="width:20px;height:20px;position:relative;display:inline-block">${rog(20,'#e2d6ba')}</span>WAŻNE`,3:`WAŻNE ${wst(15,27)}`,4:`<span style="position:relative;padding:3px 6px">${kolko(28,0)}WAŻNE</span>`,5:et}[v];
  g.insertAdjacentHTML('beforeend',`<span class="nwaz" style="${v===4?'margin-right:14px':''}">${zn}</span>`);
  if(v===2){ r.querySelector('select').style.display='none'; e.insertAdjacentHTML('beforeend',`<div class="ntk" style="padding-top:2px"><span>GŁÓWNE</span><span>DOM I OGRÓD</span><span class="on">PRZEPISY</span><span>URZĘDY</span></div>`); }
  if(v===3){ ed_.style.cssText+=';background:repeating-linear-gradient(transparent 0 29px,#b9a986 29px 30px) 0 15px,#efe6d2!important;line-height:30px!important'; ed_.style.setProperty('background','repeating-linear-gradient(transparent 0 29px,#b9a98699 29px 30px) 0 12px local,url(http://localhost:8765/grafika/papier.webp),#efe6d2','important'); ed_.style.setProperty('background-blend-mode','normal,multiply','important'); }
  if(v===5){ r.innerHTML=`<div style="font:400 14px 'Courier Prime';color:#5f5241;padding:3px 0">Teczka: <b style="color:#1f1a15">PRZEPISY</b> &nbsp;▾ &nbsp;&nbsp; #ciasto</div>`; f.innerHTML=`<div class="ndol" style="margin:0"><button class="nb">Zaznacz</button><button class="nb">Foto</button><button class="nb on" style="flex:2">Zapisz</button></div>`; }
  if(v===1||v===4) document.getElementById('btn-cancel-edit').style.display='none';
}
if(KROK==='czyt'){
  const p=document.querySelector('.viewer-paper'), t=document.getElementById('viewer-title'), b=document.querySelector('.close-viewer-btn'), h=document.querySelector('.viewer-header'); document.querySelector('.viewer-footer').innerHTML='ZARCHIWIZOWANO<br>PRZEZ: OBYWATELKĘ';
  if(v===1) p.insertAdjacentHTML('beforeend',`<div style="position:absolute;right:18px;top:16px;z-index:3;transform:rotate(6deg)">${wyk(52)}</div>`);
  if(v===2){ p.insertAdjacentHTML('beforeend',rog(54,'#2a2420').replace('style="','style="z-index:3;')); p.style.boxShadow='inset 7px 0 0 #8c1c1c'; }
  if(v===3) p.insertAdjacentHTML('beforeend',`<div style="position:absolute;right:26px;top:0;z-index:3">${wst(26,50)}</div>`);
  if(v===4){ t.innerHTML=`<span style="position:relative;display:inline-block">${kolko(50,-6)}<span style="position:relative">${t.textContent}</span></span>`; }
  if(v===5) h.insertAdjacentHTML('beforeend',`<div style="position:absolute;right:0;top:0">${et}</div>`);
  b.textContent='ZAMKNIJ'; b.style.cssText+=';width:100%;max-width:800px;padding:.65rem';
  b.insertAdjacentHTML('beforebegin',`<div class="ndol"><button class="nb on">${v===5?'Ważne':'Ważne'}</button><button class="nb">Przypnij</button><button class="nb">Edytuj</button><button class="nb">Zniszcz</button></div>`);
}
'''
NAZ={1:'Czerwony wykrzyknik',2:'Zagięty czerwony róg',3:'Zakładka i podgląd treści',4:'Kółko czerwonym ołówkiem',5:'Najprostszy spis'}
def rob(v):
    js=lambda k: '(()=>{const VAR=%d,KROK="%s";%s})()'%(v,k,JS_)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=strona(b,viewport={'width':393,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True); wejdz(pg); pg.evaluate(D); pg.add_style_tag(content=BAZA)
        pg.evaluate("renderArchiveFolders();renderArchiveNotes();openModalUI('archive-fullscreen')"); pg.evaluate(js('spis')); pg.wait_for_timeout(600); pg.screenshot(path=f'/tmp/x{v}1.png')
        pg.evaluate("loadNoteForEdit(1)"); pg.evaluate(js('pisz')); pg.wait_for_timeout(600); pg.screenshot(path=f'/tmp/x{v}2.png')
        pg.evaluate("goBackFromEditor()"); pg.wait_for_timeout(600); pg.evaluate("viewNoteInternal(1)"); pg.evaluate(js('czyt')); pg.wait_for_timeout(600); pg.screenshot(path=f'/tmp/x{v}3.png'); print(v,pg.errs); b.close()
    fo=lambda n,s: ImageFont.truetype(f'/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main/res/font/oswald_{n}.ttf',s)
    S=Image.new('RGB',(3*700+70,1590),'#8a857c'); d=ImageDraw.Draw(S); d.text((36,16),f'{v}  {NAZ[v]}',font=fo('gruby',50),fill='#f6efde')
    for i,n in enumerate(('Spis','Pisanie','Czytanie')): x=40+i*700; d.text((x,92),n,font=fo('sredni',34),fill='#f6efde'); a=Image.open(f'/tmp/x{v}{i+1}.png').convert('RGB').resize((660,1343),Image.LANCZOS); S.paste('#1d1814',(x-5,145,x+665,1498)); S.paste(a,(x,150))
    S=S.crop((0,0,S.width,1535)); S.save(f'/home/claude/Notatnik wydanie {v}.png'); return S
if __name__=='__main__':
    R=[rob(v) for v in range(1,6)]; Z=Image.new('RGB',(2170,1535*3),'#8a857c'); [Z.paste(r.resize((1085,767)),((i%2)*1085,(i//2)*767)) for i,r in enumerate(R)]; Z.crop((0,0,2170,767*3)).save('/tmp/x.png')
