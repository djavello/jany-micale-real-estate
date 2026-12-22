import cv2 as cv,numpy as np
from scipy.io import wavfile
from pathlib import Path
cap=cv.VideoCapture('public/take4.mp4')
Path('public/superficie').mkdir(exist_ok=True)
pics=[]
for i in range(76):
 ok,im=cap.read()
 assert ok
 cv.imwrite(f'public/superficie/{i}.jpg',im,[cv.IMWRITE_JPEG_QUALITY,98])
 if i in (6,18,35,52,70):pics.append(cv.resize(im,(270,480)))
cv.imwrite('temp/superficie.jpg',np.hstack(pics))
r,x=wavfile.read('audio/4.wav')
s,m=wavfile.read('Coast.wav')
x=x/32768.
t=np.arange(len(x))/r
m=m[r*42:r*42+len(x)].astype(float)/32768
m*=np.interp(t,[0,.07,.18,2.35,2.48,76/30],[0,.022,.014,.014,.024,0])[:,None]/np.std(m)
wavfile.write('public/superficie.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/superficie.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
print(np.round(x.reshape(76,-1).std(1)*100))


