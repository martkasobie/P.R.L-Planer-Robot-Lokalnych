# Strona do słuchania: każdy widżet Dyscypliny i jego dźwięki; do tego po jednym mp3 na urządzenie (T1 T2 T3 A1 A2 A3 po kolei)
import base64,subprocess,os,glob
K=os.path.dirname(os.path.abspath(__file__))+'/../..'; b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
U=[('k2','Minutnik jajko',['Suche i prędkie','Wolniejsze tik-tak','Drobny terkot'],['Krótkie „trrryng”','Długi dzwonek','Dwa „dzyń”']),
('k4','Minutnik stołowy',['Blaszane, równe','Ciężkie i powolne','Szybka sprężyna'],['Długi dzwonek','Terkot bez dzwonka','Trzy gongi']),
('n2','Zegarek w etui',['Werk, 5 na sekundę','Sekundnik, raz na sekundę','Zegarek przy uchu'],['Brzęczyk w kopercie','Cztery dzwoneczki','Mały budzik']),
('b2','Radiobudzik',['Przeskok klapki','Cichy kwarc','Tik i buczenie radia'],['Cztery sygnały','Brzęczyk','Sygnał czasu z radia']),
('b5','Świecące cyfry',['Cichy pik','Pstryk przekaźnika','Licznik impulsów'],['Podwójny sygnał','Coraz głośniej','Dwa tony'])]
W='/home/claude/Dzwieki urzadzen'; os.makedirs(W,exist_ok=True); [os.remove(f) for f in glob.glob(W+'/*')]; pl=str.maketrans('ąćęłńóśźżŚ','acelnoszzS'); T=''
for i,(k,n,t,a) in enumerate(U):
    T+=f'<section aria-label="{n}"><h2>{n}</h2><img src="data:image/webp;base64,{b64(K+"/apk/web/widzety/"+k+".webp")}" alt="Widżet: {n}">'; lista=[]
    for r,nazwa,op in (('t','Tykanie',t),('a','Alarm',a)):
        T+=f'<h3>{nazwa}</h3><div class="r" data-r="{k}-{r}" data-u="{n}" data-n="{nazwa.lower()}">'
        for j,o in enumerate(op,1):
            w=f'/tmp/dz2/{k}-{r}{j}'; subprocess.run(['ffmpeg','-v','error','-y','-i',w+'.wav',w+'.flac'],check=True); T+=f'<button data-i="{k}-{r}{j}" data-j="{j}" aria-pressed="false"><b>{j}</b><span>{o}</span><i></i></button><script type="text/plain" id="{k}-{r}{j}">{b64(w+".flac")}</script>'; lista.append(w+'.wav')
        T+='</div>'
    T+='</section>'
    c=['ffmpeg','-v','error','-y']; 
    for w in lista: c+=['-stream_loop','20','-t','6','-i',w]
    subprocess.run(c+['-filter_complex',''.join(f'[{q}]afade=t=out:st=5.7:d=0.3,apad=pad_dur=1[x{q}];' for q in range(6))+''.join(f'[x{q}]' for q in range(6))+'concat=n=6:v=0:a=1','-b:a','160k',f'{W}/{n.translate(pl)}.mp3'],check=True)
H='''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dźwięki widżetów</title><style>
@font-face{font-family:Os;src:url(data:font/ttf;base64,@F@)}
*{box-sizing:border-box}body{margin:0;background:#dcd2c0;color:#1c1917;font:400 16px/1.35 'Courier Prime','Courier New',monospace;padding:20px 16px 40px}main{max-width:460px;margin:auto}h1,h2,h3,b{font-family:Os,sans-serif;font-weight:400}h1{font-size:29px;line-height:1.15;margin:0 0 8px;text-transform:uppercase}p{margin:0 0 12px}section{margin:30px 0 0}h2{font-size:21px;text-transform:uppercase;background:#1c1917;color:#f1ebdd;padding:6px 12px 8px;margin:0}img{display:block;width:100%;max-width:330px;margin:14px auto 4px}h3{font-size:18px;color:#8c1c1c;margin:14px 0 6px}
button{display:flex;align-items:center;gap:12px;width:100%;min-height:50px;margin:0 0 6px;padding:7px 14px;text-align:left;font:inherit;color:inherit;background:#efe7d6;border:1.5px solid #8f8778;border-radius:2px;cursor:pointer}button:focus-visible{outline:3px solid #8c1c1c;outline-offset:2px}button b{width:20px;font-size:23px;line-height:1;color:#8c1c1c;text-align:center}button span{flex:1}button i{width:0;height:0;border:8px solid transparent;border-left:13px solid #8c1c1c;border-right:0}
button[aria-pressed=true]{background:#8c1c1c;border-color:#8c1c1c;color:#f6ecd4}button[aria-pressed=true] b{color:#f6ecd4}button[aria-pressed=true] i{width:13px;height:13px;border:0;background:#f6ecd4}.wyb:not([aria-pressed=true]){border:3px solid #8c1c1c;padding:5.5px 12.5px}#blad{color:#8c1c1c;font-weight:700}#lista{white-space:pre-line;background:#efe7d6;border:1.5px solid #8f8778;padding:12px 14px;user-select:all}</style></head><body><main><h1>Dźwięki widżetów</h1><p>Dotknij, żeby posłuchać. Drugie dotknięcie wyłącza.</p><p>Ostatnio słuchany dźwięk zostaje w czerwonej ramce. Na dole jest spis tego, co w ramkach.</p><p id="blad" role="status"></p>@T@<section><h2>Mój wybór</h2><p id="lista" style="margin-top:14px">Jeszcze nic.</p></section></main><script>
let ac,gra=null,nr=0;const buf={},B=[...document.querySelectorAll('button')];async function wez(i){if(!buf[i]){const s=atob(document.getElementById(i).textContent),u=new Uint8Array(s.length);for(let k=0;k<s.length;k++)u[k]=s.charCodeAt(k);buf[i]=await ac.decodeAudioData(u.buffer)}return buf[i]}
function stop(){nr++;if(gra){try{gra.stop()}catch(e){}gra=null}B.forEach(b=>b.setAttribute('aria-pressed','false'))}
function spis(){const o={};document.querySelectorAll('.r').forEach(r=>{const w=r.querySelector('.wyb');if(w)(o[r.dataset.u]=o[r.dataset.u]||[]).push(r.dataset.n+' '+w.dataset.j)});document.getElementById('lista').textContent=Object.entries(o).map(([n,l])=>n+': '+l.join(', ')).join('\\n')||'Jeszcze nic.'}
B.forEach(b=>b.onclick=async()=>{const byl=b.getAttribute('aria-pressed')==='true';stop();if(byl)return;b.parentNode.querySelectorAll('button').forEach(x=>x.classList.toggle('wyb',x===b));spis();b.setAttribute('aria-pressed','true');const moj=nr;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();await ac.resume();const w=await wez(b.dataset.i);if(moj!==nr)return;gra=ac.createBufferSource();gra.buffer=w;gra.loop=true;gra.connect(ac.destination);gra.start()}catch(e){stop();document.getElementById('blad').textContent='Tu dźwięk nie działa. Otwórz pliki mp3.'}});
</script></body></html>'''
open('/home/claude/Dzwieki widzetow.html','w').write(H.replace('@F@',b64(K+'/apk/android/app/src/main/res/font/oswald_sredni.ttf')).replace('@T@',T))
