import cv2 as cv, numpy as np,glob
rows=[]
for name in sorted(glob.glob("Originales/HOVER*")):
 v=cv.VideoCapture(name)
 a=[]
 for t in [0.3,2.3,4.3,6.3,7.4]:
  v.set(cv.CAP_PROP_POS_FRAMES,int(30*t))
  ok,x=v.read()
  a.append(cv.resize(x,(171,304)))
 rows.append(np.hstack(a))
 v.release()
cv.imwrite("temp/dron6.jpg",np.vstack(rows),[cv.IMWRITE_JPEG_QUALITY,93])
