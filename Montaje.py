import av, numpy as np, cv2 as cv,json,glob,sys
from pathlib import Path
cv.setNumThreads(2)
files=sorted(glob.glob('Originales/CAM*'))+sorted(glob.glob('Originales/HOVER*'))
assert len(files)==54
voices=json.loads(Path('cortes.json').read_text())
folder=Path('public/tour')
folder.mkdir(exist_ok=True)
shots=[]
def add(sc,src,n,**kw):
 start=sum(s['frames'] for s in shots)
 shots.append(dict(scene=sc,src='tour/'+src+('_B' if src in ['plano1','plano16','plano25'] else '')+'.mp4',start=start,frames=n,**kw))
def voice(i):
 v=voices[i-1]
 add(2*i-1,'voz'+str(i),v['frames'],voice=i,original=v['file'])
def cut(scene,id,beat,a,b,profile='in',reverse=False):
 frames=round(beat*1800/110)-sum(s['frames'] for s in shots)
 add(scene,'plano'+str(id),frames,id=id,original=Path(files[id]).name,trim=[a,b],profile=profile,reverse=reverse)
voice(1)
cut(2,52,21,.04,.85,'both')
cut(2,1,26,.53,.898,'in')
cut(2,3,30,.43,.83,'out')
voice(2)
cut(4,8,42,.17,.95,'in')
cut(4,10,49,.21,.87,'both')
cut(4,14,53,.18,.77,'out')
cut(4,15,59,.05,.81,'in')
voice(3)
cut(6,16,72,.27,.84,'both')
cut(6,19,77,.12,.76,'in')
cut(6,20,81,.06,.68,'out')
cut(6,21,85,.12,.54,'slow')
cut(6,23,90,.35,.93,'in')
cut(6,25,96,.39,.88,'in')
cut(6,28,100,.36,.86,'out')
voice(4)
cut(8,13,110,.08,.87,'both')
cut(8,9,115,.16,.83,'in')
cut(8,12,119,.51,.85,'slow')
voice(5)
cut(10,49,132,.06,.91,'both')
cut(10,7,136,.08,.58,'out')
voice(6)
cut(12,6,149,.14,.81,'in')
cut(12,46,154,.1,.78,'both')
voice(7)
cut(14,50,169,.53,.92,'out')
cut(14,53,176,.08,.96,'in')
add(15,'cierre',round(188*1800/110)-sum(s['frames'] for s in shots))
ids=[s['id'] for s in shots if 'id' in s]+[47]
assert len(ids)==len(set(ids))
Path('timeline.json').write_text(json.dumps(shots,indent=2))
def encode(s):
 i=s['id'];n=s['frames'];p=Path('public')/s['src']
 if p.exists():
  with av.open(str(p)) as f:
   if f.streams.video[0].frames==n:return
 with av.open(files[i]) as v:
  st=v.streams.video[0];st.thread_count=3
  L=st.frames
  a,b=[int(k*(L-1)) for k in s['trim']]
  assert b-a>=n-1,(i,n,a,b,L)
  t=np.linspace(0,1,n-1)
  up=np.maximum(0,1-t/.51)**2
  down=np.maximum(0,1-(1-t)/.42)**2
  w={'both':up+down*.8+.035,'in':up+.016,'out':down+.05,'slow':np.ones_like(t)}[s['profile']]
  # Keep a long, smooth stretch at native frame cadence in each room.
  extra=b-a-n+1
  base=min(extra/(n-1),.45 if i>=46 else .12)
  steps=1+base+(extra-base*(n-1))*w/w.sum()
  pos=np.r_[a,a+np.cumsum(steps)]
  print(i,n,round(steps.min()*30/float(st.average_rate),2),round(steps.max()*30/float(st.average_rate),2),flush=True)
  lut=np.arange(256)/255
  if i<8:lut=lut+.23*lut*(1-lut)**2
  elif i<46:lut=lut+.33*lut*(1-lut)
  else:lut=lut+.09*lut*(1-lut)*(lut-.4)
  lut=np.uint8(np.round(lut*255))
  v.seek(int(max(0,a-2)/float(st.average_rate)*1e6))
  with av.open(str(p.with_suffix('.work.mp4')),'w') as out:
   stream=out.add_stream('libx264',rate=30);stream.width=1080;stream.height=1920;stream.pix_fmt='yuv420p'
   stream.options={'threads':'3','preset':'veryfast','crf':'14'}
   j=0;old=None;bucket=[]
   for fr in v.decode(video=0):
    k=round(fr.time*float(st.average_rate))
    if k<a:continue
    if k<pos[j]-.5*max(2,steps[max(0,j-1)]):continue
    img=fr.reformat(width=1080,height=1920,format='bgr24').to_ndarray()
    if abs(k-pos[j])<=steps[max(0,j-1)]*.25:bucket.append(img)
    if k+1e-5>=pos[j]:
     if len(bucket)>=2:
      pic=bucket[0]
      for h,nextpic in enumerate(bucket[1:],2):pic=cv.addWeighted(pic,1-1/h,nextpic,1/h,0)
     elif old is not None and k-pos[j]>.001:
      wgt=min(1,max(0,k-pos[j]));pic=cv.addWeighted(old,wgt,img,1-wgt,0)
     else:pic=img
     for packet in stream.encode(av.VideoFrame.from_ndarray(cv.LUT(pic,lut),format='bgr24')):out.mux(packet)
     bucket=[];j+=1
     if j==n:break
    old=img
   assert j==n,(j,n)
   for packet in stream.encode():out.mux(packet)
  p.with_suffix('.work.mp4').replace(p)
if __name__=='__main__':
 for s in shots:
  if 'id' in s:encode(s)

