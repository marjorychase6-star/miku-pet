from pathlib import Path
from PIL import Image
import io,zipfile,sys
root=Path(__file__).resolve().parent
src=root/'source'
sheet=Image.new('RGBA',(1536,2288))
with zipfile.ZipFile(src/'frames.zip') as z:
    for y,n in enumerate([7,8,8,4,5,8,6,6,6,8,8]):
        for x in range(n):
            name=f'{y:02}/{x:02}.png'
            path=src/'frames'/name
            frame=Image.open(path if path.exists() else io.BytesIO(z.read(name))).convert('RGBA')
            if frame.size!=(192,208) or not frame.getbbox():
                raise ValueError(name)
            sheet.paste(frame,(192*x,208*y))
dest=root/'build'
dest.mkdir(exist_ok=True)
sheet.save(dest/'Miku-v2.png')
legacy=sheet.crop((0,0,1536,1872))
legacy.paste((0,0,0,0),(1152,0,1344,208))
legacy.save(dest/'spritesheet.png')
if '--check' in sys.argv:
    for im,file in [(sheet,'Miku-v2.png'),(legacy,'spritesheet.png')]:
        if im.tobytes()!=Image.open(root/file).convert('RGBA').tobytes():
            raise ValueError(file+' mismatch')
    print('74 frames verified. Both atlases match pixel for pixel.')

