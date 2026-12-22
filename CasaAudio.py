import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take2.mp4')
Path('public/casa').mkdir(exist_ok=True)
pics=[]
for i in range(66):
 ok,im=cap.read()
 assert ok
 cv.imwrite(f'public/casa/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (0,22,44,65):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/casa.jpg',np.hstack(pics))
r,x=wavfile.read('audio/2.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*16:r*16+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,2,2.15,2.2],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/casa.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/casa.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(66,-1).std(1)*100))
