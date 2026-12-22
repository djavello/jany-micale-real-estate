import numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.io import wavfile
r,x=wavfile.read('audio/1.wav')
x=x/32768.
s,m=wavfile.read('Coast.wav')
assert s==r==48000
t=np.arange(len(x))/r
hi=sosfiltfilt(butter(4,255,fs=r,btype='high',output='sos'),x)
x+=(hi-x)*np.interp(t,[0,1.1,1.75,8],[1,.9,.18,.18])
x*=np.interp(t,[0,.14,.22,1.45,2,8],[0,.25,.8,.93,1.05,1.05])
m=m[:len(x)].astype(float)/32768
m*=np.interp(t,[0,.08,.22,7.7,7.92,8],[0,.027,.014,.014,.031,0])[:,None]/np.std(m)
wavfile.write('public/mix.wav',r,np.int16(32767*np.tanh(x[:,None]+m)))
wavfile.write('temp/hear.wav',16000,np.int16(32767*np.tanh(x[::3]+m[::3,0])))
