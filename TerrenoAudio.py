import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take6.mp4')
Path('public/terreno').mkdir(exist_ok=True)
pics=[]
for i in range(136):
 ok,im=cap.read()
 assert ok
 cv.imwrite(f'public/terreno/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (12,41,68,96,122):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/terreno.jpg',np.hstack(pics))
r,x=wavfile.read('audio/6.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*54:r*54+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,4.33,4.48,136/30],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/terreno.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/terreno.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(136,-1).std(1)*100))





