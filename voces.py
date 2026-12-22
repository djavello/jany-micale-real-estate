import json,av,wave,numpy as np
from pathlib import Path
for f in sorted(json.load(open('manifest.json',encoding='utf-8-sig')),key=lambda z:z['voice']):
 i=f['voice']
 if not i:continue
 with av.open('Originales/'+f['file']) as a:
  t=a.streams.audio[0]
  print(i,t.start_time,t.time_base,a.streams.video[0].start_time,flush=True)
  x=np.concatenate([v.to_ndarray() for v in a.decode(audio=0)],axis=1).mean(axis=0)
  np.save(f'temp/raw{i}.npy',x)
  from scipy.signal import resample_poly
  y=resample_poly(x,1,3)
  with wave.open(f'temp/v{i}.wav','wb') as w:
   w.setparams((1,2,16000,0,'NONE','NONE'))
   w.writeframes((y*29000/max(abs(y))).astype('<i2').tobytes())
from faster_whisper import WhisperModel
model=WhisperModel('whisper',device='cpu',compute_type='int8',cpu_threads=3)
allwords=[]
for i in range(1,8):
 segs,_=model.transcribe(np.fromfile(f'temp/v{i}.wav',dtype='<i2',offset=44).astype('f')/32768,language='es',word_timestamps=True,beam_size=3,vad_filter=False)
 words=[[w.word,w.start,w.end] for s in segs for w in s.words]
 print(i,words,flush=True)
 allwords.append(words)
 Path('whisper.json').write_text(json.dumps(allwords,ensure_ascii=False,indent=1),encoding='utf8')

