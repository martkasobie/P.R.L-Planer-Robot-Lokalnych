export M=/home/claude/p.r.l-planer-robot-lokalnych/apk/android/app/src/main; cd /tmp/st; rm -rf src cls out; mkdir -p src cls out png
python3 gen.py; python3 - <<'P'
from PIL import Image; import glob,os
for f in glob.glob(os.environ['M']+'/res/drawable-nodpi/w_*.webp'):
    o='/tmp/st/png/'+os.path.basename(f)[:-5]+'.png'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): Image.open(f).convert('RGBA').save(o)
P
for f in Rysownik Rysunki Widzet Zegar Kalendarz WidzetDyscyplina WidzetMeldunek WidzetDzis WidzetDni WidzetMiesiac; do cp $M/java/com/martkasobie/prl/$f.java src/com/martkasobie/prl/; done
javac -nowarn -d cls $(find src -name '*.java') 2>&1 | grep -v "^Picked\|^Note" 
