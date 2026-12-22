import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take3.mp4')
Path('public/habitaciones').mkdir(exist_ok=True)
pics=[]
for i in range(101):
 ok,im=cap.read()
 assert ok
 cv.imwrite(f'public/habitaciones/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (5,28,49,74,97):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/habitaciones.jpg',np.hstack(pics))
r,x=wavfile.read('audio/3.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*30:r*30+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,3.17,3.30,101/30],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/habitaciones.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/habitaciones.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(101,-1).std(1)*100))

