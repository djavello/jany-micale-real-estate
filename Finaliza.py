from Montaje import shots,encode,files,cv,av,np,json,Path,sys
import re,wave
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
# Insert four short camera moves, giving each its own original.
extra={16:(17,.08,.50,'both'),28:(32,.21,.81,'in'),12:(35,.12,.56,'out'),35:(37,.48,.96,'in')}
for at,(i,a,b,p) in extra.items():
 k=next(j for j,x in enumerate(shots) if x.get('id')==at)
 shots.insert(k+1,dict(scene=shots[k]['scene'],src='tour/plano%d.mp4'%i,frames=66 if i in (17,37) else 65,id=i,original=Path(files[i]).name,trim=[a,b],profile=p))
for s in shots:
 if s.get('id')==7:s.update(id=5,src='tour/plano5.mp4',original=Path(files[5]).name,trim=[.12,.62],profile='both')
 if s.get('id')==53:s.update(src='tour/plano53_B.mp4',trim=[.32,.96],profile='in')
N=0
for s in shots:s['start']=N;N+=s['frames']
assert len(set(s['original'] for s in shots[:-1]))==len(shots)-1
Path('montaje_final.json').write_text(json.dumps(shots,indent=2))
titles='Apertura Casa Habitaciones Superficie Ubicacion Terreno Adicional'.split()
def stamp(ms):
 m,ms=divmod(ms,60000)
 return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'
def mix():
 with wave.open('MusicaCompleta.wav') as f:
  assert f.getframerate()==48000
  m=np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2).astype('f')/32768
 r=48000
 beat=lambda b:round(r*60*b/110)
 n=N*1600
 # Reprise of eight bars under the walkthrough, joined right before the downbeat.
 j=beat(84)+1200;loop=beat(32);q=3600
 z=np.zeros((n,2),'f');z[:j]=m[:j]
 z[j:min(n,len(m)+loop)]=m[j-loop:n-loop]
 z[j-q:j]+=(m[j-loop-q:j-loop]-z[j-q:j])*np.linspace(0,1,q)[:,None]
 bg=np.full(n,.060,'f');v=np.zeros(n,'f')
 z/=z.std()
 blocks=[];markers=[]
 for s in shots:
  if 'voice' not in s:continue
  i=s['voice'];start=s['start'];a=start*1600;b=a+s['frames']*1600
  _,x=wavfile.read(f'audio/{i}.wav');x=x.astype('f')/32768
  assert len(x)==b-a
  if i==1:
   t=np.arange(len(x))/r;hi=sosfiltfilt(butter(4,255,fs=r,btype='high',output='sos'),x)
   x+=(hi-x)*np.interp(t,[0,1.1,1.75,8],[1,.9,.18,.18])
   x*=np.interp(t,[0,.14,.22,1.45,2,8],[0,.25,.8,.93,1.05,1.05])
  v[a:b]=x
  left=max(0,a-12500)
  bg[left:b+21500]=np.interp(np.arange(left,b+21500),[left,a,b-1800,b+21500],[.060,.014,.014,.060])
  for item in Path(titles[i-1]+'.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'):
   lines=item.splitlines()
   def shift(t):
    h,mn,sc,mil=map(int,re.split('[:,]',t));return round(start*1000/30)+(mn*60+sc)*1000+mil
   ta,tb=map(shift,lines[1].split(' --> '))
   blocks.append(f'{len(blocks)+1}\n{stamp(ta)} --> {stamp(tb)}\n'+lines[2]+'\n')
   markers.append(dict(scene=s['scene'],start_ms=ta,end_ms=tb,text=lines[2]))
 Path('Jany_Micale_6007_Gene_Ave_Final.srt').write_text('\n'.join(blocks),encoding='utf8')
 Path('subtitulos.json').write_text(json.dumps(markers,ensure_ascii=False,indent=2),encoding='utf8')
 bg[:4000]*=np.linspace(0,1,4000)
 bg[-60000:]*=np.linspace(1,0,60000)
 audio=np.tanh(z*bg[:,None]+v[:,None])
 wavfile.write('public/tour/final.wav',r,np.int16(audio*32767))
 print(N,N/30,len(blocks),audio.std(),np.max(np.abs(audio)),flush=True)
def normaliza():
 paths=[]
 for s in shots:
  src=Path('public')/s['src']
  with av.open(str(src)) as v:
   st=v.streams.video[0];assert st.frames==s['frames'],src
   if st.format.name=='yuvj420p' or st.time_base.denominator!=15360:
    p=Path('temp')/src.name
    with av.open(str(p),'w') as out:
     t=out.add_stream('libx264',rate=30);t.width=1080;t.height=1920;t.pix_fmt='yuv420p'
     t.options={'crf':'14','preset':'veryfast','threads':'3'}
     for frame in v.decode(video=0):
      pic=av.VideoFrame.from_ndarray(frame.to_ndarray(format='bgr24'),format='bgr24')
      for packet in t.encode(pic):out.mux(packet)
     for packet in t.encode():out.mux(packet)
    src=p
  paths.append("file '"+src.as_posix()+"'")
  paths.append('duration %.6f'%(s['frames']/30))
  print(src,flush=True)
 Path('playlist.txt').write_text('\n'.join(paths)+'\n',encoding='ascii')
if 'mix' in sys.argv:mix()
if 'extras' in sys.argv:
 for s in shots:
  if s.get('id') in [17,32,35,37,5,53]:encode(s)
if 'export' in sys.argv:normaliza()




