from engine2 import *
from emo import put
OR=(255,160,60)
def astro(f,cx,cy,w,h,tint=0):
    """astronauta dibujado en una caja w x h (se estira con h)"""
    im=Image.new("RGBA",(400,800),(0,0,0,0)); d=ImageDraw.Draw(im); B=(240,242,250,255); G=(150,160,185,255)
    d.rounded_rectangle([110,40,290,220],85,fill=B); d.rounded_rectangle([138,80,262,180],45,fill=(40,70,130,255)); d.ellipse([160,95,190,120],fill=(200,225,255,255))
    d.rounded_rectangle([110,215,290,520],50,fill=B); d.rounded_rectangle([150,290,250,380],14,fill=G); d.ellipse([165,310,190,335],fill=(230,70,70,255)); d.ellipse([208,310,233,335],fill=(90,210,120,255))
    for a,b in ((50,110),(290,350)): d.rounded_rectangle([a,240,b,470],30,fill=B); d.ellipse([a,430,b,490],fill=G)
    for a,b in ((115,190),(210,285)): d.rounded_rectangle([a,490,b,740],30,fill=B); d.rounded_rectangle([a-8,700,b+8,760],24,fill=G)
    if tint: 
        r=np.array(im).astype(float); r[...,0]+= (255-r[...,0])*tint*.3; r[...,1]*=1-.55*tint; r[...,2]*=1-.7*tint; r[...,3]*=1-.25*tint; im=Image.fromarray(r.clip(0,255).astype(np.uint8))
    im=im.resize((max(4,int(w)),max(4,int(h))),Image.LANCZOS); b=Image.fromarray(f); b.paste(im,(int(cx-w/2),int(cy-h/2)),im); f[:]=np.asarray(b)
