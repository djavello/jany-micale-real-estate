import av,json,glob
from PIL import Image,ImageDraw
from pathlib import Path
files=sorted(glob.glob('Originales/*mp4')+glob.glob('Originales/*MP4'))
files=sorted(set(files))
sheet=Image.new('RGB',(1000,10*195))
d=ImageDraw.Draw(sheet)
for i,file in enumerate(files):
 with av.open(file) as s:
  t=s.streams.video[0]
  print(i,Path(file).stem[-6:],t.width,t.height,t.average_rate,s.duration/1e6,t.codec_context.color_trc,flush=True)
  if '0942_D' in file:
   row=Image.new('RGB',(1080,960))
   for j,tm in enumerate([1.9,3.5,4.5,5.38,6.1,7.3,8.5,9.44]):
    s.seek(int(tm*1e6))
    pic=next(f for f in s.decode(video=0) if f.time>=tm).to_image()
    if not j:pic.save('Referencias/Apertura.png')
    row.paste(pic.resize((270,480)),(j%4*270,j//4*480))
   row.save('temp/open.jpg',quality=94)
  s.seek(s.duration//2)
  pic=next(s.decode(video=0)).to_image()
  pic.thumbnail((99,172))
  x=i%10*100;y=i//10*195
  sheet.paste(pic,(x,y))
  d.text((x,y+173),str(i)+' '+Path(file).stem[-6:])
  if i%10==9 or i==len(files)-1:sheet.crop((0,0,1000,y+195)).save('temp/grid.jpg',quality=90)
