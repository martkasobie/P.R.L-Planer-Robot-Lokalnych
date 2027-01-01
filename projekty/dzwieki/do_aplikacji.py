# Wybrane dźwięki -> apk/android/app/src/main/res/raw: tyk_{widżet}.wav i alarm_{widżet}.ogg. Najpierw uruchom urzadzenia.py
import os,subprocess,numpy as np
from scipy.io import wavfile
R=os.path.dirname(os.path.abspath(__file__))+'/../../apk/android/app/src/main/res/raw/'
WYBOR=dict(k2=('b5-t3',.6,'k2-a1'),k4=('n2-t2',.62,'k4-a1'),n2=('b5-t2',.6,'n2-a2'),b2=('b2-t3',.5,'b2-a3'),b5=('b5-t1',.32,'b5-a1'))
for k,(t,g,a) in WYBOR.items():
    sr,x=wavfile.read(f'/tmp/dz2/{t}.wav'); x=x/np.abs(x).max()*g; wavfile.write(f'{R}tyk_{k}.wav',sr,np.round(x*32767).astype('<i2'))
    sr,x=wavfile.read(f'/tmp/dz2/{a}.wav'); x=x/np.abs(x).max(); x=np.tanh(x*1.25)/np.tanh(1.25)*.92; wavfile.write('/tmp/al.wav',sr,np.round(x*32767).astype('<i2'))
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/al.wav','-c:a','libvorbis','-q:a','6',f'{R}alarm_{k}.ogg'],check=True)
