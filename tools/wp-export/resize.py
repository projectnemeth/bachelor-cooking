import os,sys
from PIL import Image, ImageOps
import concurrent.futures as cf
SRC='/home/claude/imgraw'; DST='/home/claude/bachelor-cooking/static/wp-content/uploads'
def thumbname(p):
    r,e=os.path.splitext(p); return r+'-thumb'+e
def do(rel):
    s=os.path.join(SRC,rel); d=os.path.join(DST,rel)
    if os.path.exists(d): return
    os.makedirs(os.path.dirname(d),exist_ok=True)
    im=Image.open(s); im=ImageOps.exif_transpose(im)
    ext=os.path.splitext(rel)[1].lower()
    if ext in('.jpg','.jpeg'):
        im=im.convert('RGB')
        full=im.copy(); full.thumbnail((1600,1600),Image.LANCZOS)
        full.save(d,'JPEG',quality=80,progressive=True,optimize=False)
        th=ImageOps.fit(im,(600,450),Image.LANCZOS); th.save(thumbname(d),'JPEG',quality=78,progressive=True)
    else:
        full=im.copy(); full.thumbnail((1600,1600),Image.LANCZOS); full.save(d)
        th=ImageOps.fit(im.convert('RGBA') if im.mode in('P','LA') else im,(600,450),Image.LANCZOS); th.save(thumbname(d))
rels=[os.path.relpath(os.path.join(r,f),SRC) for r,_,fs in os.walk(SRC) for f in fs]
with cf.ProcessPoolExecutor(2) as ex: list(ex.map(do,rels))
print(len(rels))
