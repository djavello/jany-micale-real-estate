import sys,zipfile,json,hashlib,shutil
from pathlib import Path
base,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True)
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def pack(name,paths):
 group=[];size=0;i=1
 def write():
  dest=out/f'{name}-{i:02}.zip'
  with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_STORED) as z:
   for a in group:z.write(a,a.relative_to(base).as_posix())
  print(dest.name,len(group),dest.stat().st_size,flush=True)
 for a in sorted(paths):
  if size+a.stat().st_size>420000000 and group:
   write();i+=1;group=[];size=0
  size+=a.stat().st_size;group.append(a)
 if group:write()
shots=json.loads((base/'montaje_final.json').read_text())
main=[base/'public'/s['src'] for s in shots]+[base/'public/tour/final.wav']
pack('montaje',main)
for ext in ['mp4','srt']:
 p=base/('Jany_Micale_6007_Gene_Ave_Final.'+ext);shutil.copy2(p,out/p.name)
pack('escenas',[p for p in (base/'public').rglob('*') if p.is_file() and 'tour' not in p.parts and p.suffix.lower() in ('.wav','.mp4','.jpg','.png')])
pack('produccion',[*base.glob('*.wav'),base/'Musica.mp3',*base.glob('audio/*.wav'),*base.glob('Referencias/*.jpg'),*base.glob('Referencias/*.png')])
pack('muestras',[base/'Jany_01_Apertura_v3.mp4',*base.glob('Jany_0[2-7]_*.mp4')])
originals=[p for p in (base/'Originales').iterdir() if p.suffix.lower()=='.mp4']
assert len(originals)==54
pack('originales',originals)
files=sorted(p for p in out.iterdir() if p.suffix in ('.zip','.mp4','.srt'))
(out/'SHA256SUMS.txt').write_text(''.join(digest(p)+'  '+p.name+'\n' for p in files),encoding='ascii')
print('OK',len(files),sum(p.stat().st_size for p in files))
