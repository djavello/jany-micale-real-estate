import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take7.mp4')
Path('public/adicional').mkdir(exist_ok=True)
pics=[];v=np.arange(256)/255.;lut=np.uint8(np.round(255*(v+.52*v*(1-v)**3)))
for i in range(161):
 ok,im=cap.read()
 assert ok;im=cv.LUT(im,lut)
 cv.imwrite(f'public/adicional/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (12,31,53,76,102,132,152):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/adicional.jpg',np.hstack(pics))
r,x=wavfile.read('audio/7.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*38:r*38+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,5.16,5.32,161/30],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/adicional.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/adicional.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(161,-1).std(1)*100))







