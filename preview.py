from pathlib import Path
from PIL import Image,ImageDraw
ROW_DURATIONS = {
    "idle": [280, 110, 110, 140, 140, 320],
    "running-right": [120, 120, 120, 120, 120, 120, 120, 220],
    "running-left": [120, 120, 120, 120, 120, 120, 120, 220],
    "waving": [140, 140, 140, 280],
    "jumping": [140, 140, 140, 140, 280],
    "failed": [140, 140, 140, 140, 140, 140, 140, 240],
    "waiting": [150, 150, 150, 150, 150, 260],
    "running": [120, 120, 120, 120, 120, 220],
    "review": [150, 150, 150, 150, 150, 280],
}

import sys,imageio_ffmpeg as ff
im=Image.open(sys.argv[1]).convert('RGBA')
out=Path('build/preview')
out.mkdir(exist_ok=True)
rows=[]
def save(name,seq):
 imgs,d=zip(*seq)
 imgs[0].save(out/(name+'.gif'),save_all=True,append_images=imgs[1:],duration=d,loop=0,disposal=2)
for y,(name,times) in enumerate(list(ROW_DURATIONS.items())+([('look',[170]*16)] if im.height==2288 else [])):
 a=[]
 for i,d in enumerate(times):
  l=i%8*192;t=(y+i//8)*208
  tile=im.crop((l,t,l+192,t+208))
  frame=Image.new('RGB',(192,208),'#fff8ed')
  frame.paste(tile,mask=tile.getchannel('A'))
  a.append((frame,d))
 rows.append(a)
 save(name,a)
save('jump-loop',rows[0]+rows[4]+rows[0])
seq=sum(rows,[])
save('Miku',seq)
video=ff.write_frames(str(out/'Miku.mp4'),(192,208),fps=50,macro_block_size=1)
video.send(None)
for frame,d in seq:
 for _ in range(round(d/20)):video.send(frame.tobytes())
video.close()
proof=Image.new('RGB',(768,234),'#fff8ed')
for x,(r,i) in enumerate([(0,0),(3,2),(4,2),(8,2)]):
 proof.paste(rows[r][i][0],(192*x,0))
 ImageDraw.Draw(proof).text((192*x+64,210),list(ROW_DURATIONS)[r]+' '+str(i+1),fill='#193844')
proof.save(out/'stills.png')
