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
def hole(f,cx,cy,r,T):
    L=np.zeros((H//4,W//4,3),np.float32); c=(cx/4,cy/4)
    def el(rx,ry,col,w,a=0): cv2.ellipse(L,(int(c[0]),int(c[1])),(int(rx/4),int(ry/4)),a,0,360,col,max(1,int(w/4)),cv2.LINE_AA)
    el(r*1.25,r*1.25,(255,150,60),r*.28); 
    for k,(m,col) in enumerate(((2.6,(150,50,20)),(2.1,(235,110,40)),(1.6,(255,190,110)))): el(r*m,r*m*.24,col,r*(.3+.03*math.sin(T*3+k)))
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),5),(W,H)); g=np.clip(f.astype(np.float32)+L,0,255)
    f[:]=g.astype(np.uint8)
    cv2.circle(f,(int(cx),int(cy)),int(r),(2,0,6),-1,cv2.LINE_AA)
    cv2.ellipse(f,(int(cx),int(cy)),(int(r*1.9),int(r*.42)),0,8,172,(255,205,130),int(r*.11),cv2.LINE_AA)
def tag(l): return l+[(540,1690,"ESPACIO · CAPÍTULO 1",50,BLUE)]
def draw(f,sc,u,p,T):
    if sc=="hook":
        hole(f,540,1180,150,T); q=ease((u-.9)/2.2); astro(f,540,800,230-130*q,430+230*q)
        return tag([(540,290,"TE HARÍA",125,Y),(540,430,"ESPAGUETI",150,Y)])
    if sc=="feet":
        hole(f,540,1290,110,T); astro(f,540,830,210,560)
        for y,l,w in ((620,70,12),(1020,190+20*math.sin(T*8),34)):
            for x in (290,790): cv2.arrowedLine(f,(x,y),(x,int(y+l)),OR,w,cv2.LINE_AA,tipLength=.4)
        return tag([(540,290,"MÁS FUERZA",115,Y),(540,420,"EN LOS PIES",115,Y)])
    if sc=="name":
        put(f,"🍝",540,900+14*math.sin(T*3),440*ease(u/.4)+8)
        return tag([(540,290,"ESPAGUETIZACIÓN",98,Y),(540,420,"se llama así de verdad",66,WHITE)])
    if sc=="big":
        r=330; hole(f,540,960,r,T); q=min(1,p); astro(f,900-330*q,640+250*q,90-34*q,180-60*q)
        return tag([(540,290,"UNO GIGANTE",120,Y),(540,420,"cruzas el borde entero",70,WHITE)])
    if sc=="slow":
        hole(f,540,1120,170,T); q=1-math.exp(-2.2*p); astro(f,540,620+230*q,170,330,tint=q)
        put(f,"⏱️",850,700,180)
        return tag([(540,290,"DESDE LEJOS:",110,Y),(540,420,"CONGELADO",140,(160,220,255))])
    x=430+260*ease((u-.8)/2.5); put(f,"🌍",230,1000,300); put(f,"🌕",x+120,830,230)
    return tag([(540,290,"MAÑANA:",130,Y),(540,420,"LA LUNA SE VA",112,Y)])
run("short-agujero-negro","agujero_v.wav",[
("Si cayeras de pie en un agujero negro, te estirarías como un espagueti.","hook"),
("La gravedad tiraría muchísimo más de tus pies que de tu cabeza.","feet"),
("Hasta tiene nombre científico: espaguetización.","name"),
("Pero en uno gigante, como el del centro de nuestra galaxia, podrías cruzar el borde todavía entero.","big"),
("Y quien te mirase desde lejos te vería cada vez más lento, hasta quedarte congelado.","slow"),
("¿Te asomarías? Suscríbete: mañana, por qué la Luna se nos escapa.","end")],draw,(28,12,52),(4,2,14),41,cuts=[3.5,6.67,9.39,14.46,18.85])
