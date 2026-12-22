import cv2 as cv,numpy as np,onnxruntime as ort
op=ort.SessionOptions();op.intra_op_num_threads=3
net=ort.InferenceSession('modnet.onnx',op,providers=['CPUExecutionProvider'])
for i in range(32,76):
 b=cv.imread(f'public/superficie/{i}.jpg')
 x=cv.resize(b[280:1240,100:820],(384,512))[:,:,::-1].astype('f')/127.5-1
 y=net.run(None,{net.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0].squeeze()
 m=np.zeros((1920,1080),np.uint8)
 m[280:1240,100:820]=cv.resize(np.uint8(255*np.clip((y-.04)/.92,0,1)),(720,960))
 cv.imwrite(f'public/superficie/m{i}.png',m)
 cv.imwrite(f'public/superficie/p{i}.png',np.dstack((b[280:720,100:820],m[280:720,100:820])))
 if i==46:cv.imwrite('temp/superficiem.jpg',cv.resize(m,(270,480)))

