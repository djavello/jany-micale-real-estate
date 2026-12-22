import cv2 as cv, numpy as np,glob
rows=[]
for name in sorted(glob.glob("Originales/HOVER*")):
 v=cv.VideoCapture(name)
 a=[]
 print(name,v.get(5),v.get(7));
 for t in np.linspace(.03,.95,5)*v.get(7)/30:
  v.set(cv.CAP_PROP_POS_FRAMES,int(30*t))
  ok,x=v.read()
  a.append(cv.resize(x,(171,304)))
 rows.append(np.hstack(a))
 v.release()
cv.imwrite("temp/dron8.jpg",np.vstack(rows),[cv.IMWRITE_JPEG_QUALITY,93])

