from PIL import Image, ImageDraw, ImageFont
import numpy as np, math
EF=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
_c={}
def emoji(e,s):
    s=int(s)
    if (e,s) not in _c:
        im=Image.new("RGBA",(150,150),(0,0,0,0)); ImageDraw.Draw(im).text((75,75),e,font=EF,embedded_color=True,anchor="mm")
        bb=im.getbbox(); im=im.crop(bb); k=s/max(im.size)
        _c[e,s]=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.LANCZOS)
    return _c[e,s]
def put(f,e,cx,cy,s,rot=0):
    if s<8: return
    g=emoji(e,round(s/4)*4)
    if rot: g=g.rotate(rot,expand=True,resample=Image.BICUBIC)
    im=Image.fromarray(f); im.paste(g,(int(cx-g.width/2),int(cy-g.height/2)),g); f[:]=np.asarray(im)
