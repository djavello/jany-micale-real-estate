import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take5.mp4')
Path('public/ubicacion').mkdir(exist_ok=True)
pics=[]
for i in range(109):
 ok,im=cap.read()
 assert ok
 cv.imwrite(f'public/ubicacion/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (10,40,62,85,102):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/ubicacion.jpg',np.hstack(pics))
r,x=wavfile.read('audio/5.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*48:r*48+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,3.43,3.58,109/30],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/ubicacion.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/ubicacion.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(109,-1).std(1)*100))




