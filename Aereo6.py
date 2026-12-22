import numpy as np,cv2 as cv,glob
cv.setNumThreads(2)
video=cv.VideoCapture(sorted(glob.glob('Originales/HOVER*'))[1])
assert video.get(cv.CAP_PROP_FPS)==30
t=np.arange(46)/45
pos=48+np.cumsum(1.18+3.2*(1-t)**3+2.75*t**4)
prev=-1
for i,p in enumerate(pos):
 while prev<int(p)+1:
  prev+=1
  a=cur if prev else None
  ok,cur=video.read()
  assert ok
 frac=p-int(p)
 frame=cv.addWeighted(a,1-frac,cur,frac,0)
 cv.imwrite(f'public/terreno/drone{i+37}.jpg',frame,[cv.IMWRITE_JPEG_QUALITY,98])
video.release()
print(pos[0],pos[-1])
