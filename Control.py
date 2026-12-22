from pathlib import Path
import json,av,numpy as np,cv2 as cv,sys,wave
cv.setNumThreads(2)
shots=json.loads(Path('montaje_final.json').read_text())
final=Path('Jany_Micale_6007_Gene_Ave_Final.mp4')
if 'final' in sys.argv:
 v=av.open(str(final));st=v.streams.video[0]
 assert (st.width,st.height,st.frames,st.average_rate)==(1080,1920,3338,30)
 dec=v.decode(video=0)
 sheets=[]
 for i,s in enumerate(shots):
  row=[];last=None;dups=0
  for k in range(s['frames']):
   frame=next(dec)
   assert abs(frame.time-(s['start']+k)/30)<.002
   pic=frame.reformat(width=144,height=256,format='bgr24').to_ndarray()
   if last is not None and np.array_equal(pic,last):dups+=1
   last=pic
   if k in (0,s['frames']//2,s['frames']-1):row.append(pic)
   if s['scene']==15 and k==85:cv.imwrite('temp/last.jpg',frame.reformat(width=540,height=960,format='bgr24').to_ndarray(),[cv.IMWRITE_JPEG_QUALITY,97])
  if dups:print('same',s['src'],dups,flush=True)
  sheets.append(np.hstack(row))
  if i%6==5 or i==len(shots)-1:
   cv.imwrite(f'temp/rev{i//6}.jpg',np.vstack(sheets))
   sheets=[]
 v.close()
 with wave.open('public/tour/final.wav') as w:music=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)
 with av.open(str(final)) as v:
  y=np.concatenate([p.to_ndarray()[0] for p in v.decode(audio=0)])[:len(music)]
  print('audio',len(y)/48000,np.corrcoef(y,music[:len(y),0])[0,1])
  from scipy.io import wavfile
  from scipy.signal import resample_poly
  for a,b in [(6,11),(43,48),(80,85),(102,111)]:
   wavfile.write(f'temp/mix{a}.wav',16000,(resample_poly(y[a*48000:b*48000],1,3)*32767).astype('<i2'))
else:
 for group in range(3):
  rows=[]
  for s in [s for s in shots if 'id' in s][group*9:group*9+9]:
   p=Path('public')/s['src']
   if not p.exists():continue
   cap=cv.VideoCapture(str(p));pics=[]
   for j in range(s['frames']):
    ok,x=cap.read();assert ok
    if j in (0,s['frames']//3,2*s['frames']//3,s['frames']-1):pics.append(cv.resize(x,(99,176)))
   cap.release()
   r=np.hstack(pics);cv.putText(r,str(s['id']),(3,24),0,.7,(0,0,255),2);rows.append(r)
  if rows:cv.imwrite(f'temp/plans{group}.jpg',np.vstack(rows))

