import cv2 as cv, av, numpy as np,json,wave
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d
from pathlib import Path
import onnxruntime as ort
cv.setNumThreads(2)
for name in ['public','public/mask','public/f','audio']:Path(name).mkdir(exist_ok=True)
def save(p,x,s=48000):
 with wave.open(p,'wb') as w:
  w.setparams((1 if x.ndim==1 else 2,2,s,0,'NONE','NONE'))
  w.writeframes((x.clip(-1,1)*32767).astype('<i2').tobytes())
takes=[(1.7,240),(1.57,66),(1.72,101),(1.94,76),(1.77,109),(2.06,136),(1.76,161)]
files=sorted([f for f in json.load(open('manifest.json',encoding='utf-8-sig')) if f['voice']],key=lambda f:f['voice'])
test=[]
for i,(a,count) in enumerate(takes,1):
 f=files[i-1]
 f.update(start=a,frames=count,end=a+count/30)
 x=np.load(f'temp/raw{i}.npy').astype(float)
 x=sosfiltfilt(butter(4,135 if i==1 else 95,btype='highpass',fs=48000,output='sos'),x)
 x=x[round(48000*a):round(48000*a)+1600*count]
 rms=np.sqrt(np.maximum(1e-8,uniform_filter1d(x*x,3600)))
 x*=np.minimum(1,(np.percentile(rms,80)/rms)**.56)
 x*=.105/np.sqrt(np.mean(x*x))
 x=np.tanh(x)
 x[:2400]*=np.linspace(0,1,2400)
 x[-3840:]*=np.linspace(1,0,3840)
 save(f'audio/{i}.wav',x)
 test.extend([x,np.zeros(10000)])
save('temp/check.wav',resample_poly(np.concatenate(test),1,3),16000)
Path('cortes.json').write_text(json.dumps(files,indent=2))
op=ort.SessionOptions();op.intra_op_num_threads=3
net=ort.InferenceSession('modnet.onnx',op,providers=['CPUExecutionProvider'])
for i,f in enumerate(files,1):
 with av.open('Originales/'+f['file']) as s:
  s.streams.video[0].thread_count=3
  s.seek(int(f['start']*1e6))
  out=av.open('public/take%d.mp4'%i,'w')
  t=out.add_stream('libx264',rate=30);t.width=1080;t.height=1920;t.pix_fmt='yuv420p';t.options={'crf':'15','preset':'veryfast','threads':'3'}
  k=0
  for v in s.decode(video=0):
   if v.time+.00999<f['start']+k/30:continue
   b=v.reformat(width=1080,height=1920,format='bgr24').to_ndarray()
   if i==1:
    cv.imwrite(f'public/f/{k}.jpg',b,[cv.IMWRITE_JPEG_QUALITY,97])
    if 87<=k<=116 or k>=194:
     crop=b[400:1360,180:900]
     x=cv.resize(crop,(384,512))[:,:,::-1].astype('f')/127.5-1
     y=net.run(None,{net.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0].squeeze()
     m=np.zeros((1920,1080),np.uint8)
     m[400:1360,180:900]=cv.resize(np.uint8(255*np.clip((y-.04)/.92,0,1)),(720,960))
     cv.imwrite(f'public/mask/{k}.png',m)
   for pkt in t.encode(av.VideoFrame.from_ndarray(b,format='bgr24')):out.mux(pkt)
   k+=1
   if k==f['frames']:break
  for pkt in t.encode():out.mux(pkt)
  out.close()
  print(i,k,flush=True)
