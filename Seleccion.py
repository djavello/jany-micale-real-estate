import cv2 as c,numpy as np,glob, av
c.setNumThreads(2)
for i,n in enumerate(sorted(glob.glob('Originales/CAM*'))[:38]):
 if i%10==0:grid=np.zeros((10*162,4*90*2+50,3),np.uint8)
 v=c.VideoCapture(n);l=v.get(c.CAP_PROP_FRAME_COUNT)
 row=grid[(i%10)*162:(i%10+1)*162]
 c.putText(row,str(i),(2,80),0,.6,(255,255,255))
 for j,r in enumerate([.09,.34,.64,.91]):
  v.set(1,int(l*r))
  ok,x=v.read()
  if ok:row[:,50+(i%2)*360+j*90:50+(i%2)*360+(j+1)*90]=c.resize(x,(90,162))
 v.release()
 if i%10==9 or i==37:
  a=grid[::1].reshape(5,2,162,770,3)
  out=np.vstack([np.hstack((x[0,:,:410],x[1,:,:50],x[1,:,410:])) for x in a])
  c.imwrite(f'temp/angles{i//10}.jpg',out)
