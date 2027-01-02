import math, subprocess, wave, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from emo import put
W,H,FPS=1080,1920,30
FP=subprocess.check_output(["fc-match","-f","%{file}","Poppins:bold"]).decode()
font=lambda s:ImageFont.truetype(FP,s)
INK=(34,28,60); RED=(232,62,72); GREEN=(28,168,98); PAPER=(255,244,220); PUR=(106,70,214)
# (frase en líneas, emoji, es verdad, explicación)
Q=[(["La Muralla China","se ve desde la Luna"],"🌕",False,"Nadie la ha visto desde allí a simple vista"),
   (["El plátano es una baya","y la fresa no"],"🍌",True,"Así las clasifica la botánica"),
   (["El avestruz esconde la","cabeza en la arena"],"ostrich",False,"Solo se agacha a cuidar sus huevos"),
   (["Los peces de colores","olvidan a los 3 segundos"],"🐠",False,"Recuerdan durante semanas y meses"),
   (["En Venus, un día dura","más que un año"],"venus",True,"Gira lentísimo sobre sí mismo"),
   (["Hay más árboles en la Tierra","que estrellas en la Vía Láctea"],"🌳",True,"Al menos 7 árboles por cada estrella")]
TI,TQ,TR,TS,TE=1.5,3.4,2.1,1.5,2.4; P=TQ+TR; N=len(Q); DUR=TI+N*P+TS+TE
COL=[(255,214,90),(255,178,120),(150,220,205),(160,205,255),(215,190,255),(255,170,180)]
def text(d,x,y,t,s,c=INK,mw=940,**k):
    while d.textlength(t,font=font(s))>mw: s-=2
    d.text((x,y),t,font=font(s),fill=c,anchor="mm",**k)
def rays(col):
    """fondo de rayos de sol, claro"""
    im=Image.new("RGB",(W,H),col); d=ImageDraw.Draw(im); c2=tuple(int(v+(255-v)*.35) for v in col)
    for k in range(0,24,2):
        a,b=[math.radians(z*15) for z in (k,k+1)]; d.polygon([(540,800),(540+2200*math.cos(a),800+2200*math.sin(a)),(540+2200*math.cos(b),800+2200*math.sin(b))],fill=c2)
    return im
def pic(f,e):
    A=cv2.LINE_AA
    if e=="venus":
        cv2.circle(f,(540,520),165,(226,160,70),-1,A)
        for dy,w,c in ((-95,125,(240,190,110)),(-35,150,(205,135,55)),(30,152,(242,200,125)),(95,120,(210,140,60))): cv2.ellipse(f,(540,520+dy),(w,17),-6,0,360,c,-1,A)
    elif e=="ostrich":
        SK=(238,170,150)
        for x in (555,610): cv2.line(f,(x,560),(x-8,690),SK,15,A); cv2.line(f,(x-8,690),(x-40,690),SK,13,A)
        cv2.polylines(f,[np.array([[500,520],[450,470],[440,410],[445,370]],np.int32)],False,SK,28,A)
        cv2.ellipse(f,(590,510),(120,78),-8,0,360,(45,40,52),-1,A); cv2.ellipse(f,(712,478),(48,34),-30,0,360,(250,250,250),-1,A); cv2.ellipse(f,(610,500),(66,36),-8,0,360,(85,80,96),-1,A)
        cv2.circle(f,(440,358),33,SK,-1,A); cv2.fillPoly(f,[np.array([[415,350],[362,366],[415,378]],np.int32)],(240,150,40),A); cv2.circle(f,(432,350),10,(255,255,255),-1,A); cv2.circle(f,(430,350),6,(20,20,20),-1,A)
    else: put(f,e,540,520,330)
def base(i,rev):
    ls,e,ok,why=Q[i]; im=rays(COL[i]); d=ImageDraw.Draw(im)
    lvl="NIVEL DIOS" if i==N-1 else f"{i+1} de {N}"
    d.rounded_rectangle([350,150,730,240],45,fill=RED if i==N-1 else INK); text(d,540,195,lvl,52,PAPER)
    d.rounded_rectangle([60,290,1020,1000],60,fill=PAPER,outline=INK,width=10)
    for k,l in enumerate(ls): text(d,540,790+k*92,l,76,mw=880)
    f=np.array(im); pic(f,e)
    im=Image.fromarray(f); d=ImageDraw.Draw(im)
    for x0,t,c,v in ((60,"MITO",RED,False),(555,"VERDAD",GREEN,True)):
        on=not rev or v==ok; d.rounded_rectangle([x0,1060,x0+465,1250],50,fill=c if on else (190,185,190),outline=INK,width=10)
        text(d,x0+232,1155,t,92,(255,255,255) if on else (230,228,232))
    if rev:
        t="VERDAD" if ok else "MITO"; c=GREEN if ok else RED
        s=Image.new("RGBA",(900,300),(0,0,0,0)); sd=ImageDraw.Draw(s); sd.rounded_rectangle([20,30,880,270],40,fill=PAPER+(255,),outline=c+(255,),width=22); sd.text((450,150),t,font=font(165),fill=c+(255,),anchor="mm")
        s=s.rotate(9,expand=True,resample=Image.BICUBIC); im.paste(s,(540-s.width//2,500-s.height//2),s); d=ImageDraw.Draw(im)
        d.rounded_rectangle([60,1310,1020,1450],45,fill=INK); text(d,540,1380,why,54,PAPER,mw=880)
    return np.array(im)
L=[(base(i,False),base(i,True)) for i in range(N)]
def card(col,ls,em=()):
    im=rays(col); d=ImageDraw.Draw(im)
    for t,y,s,c in ls: text(d,540,y,t,s,c,stroke_width=0)
    f=np.array(im)
    for e,x,y,s in em: put(f,e,x,y,s)
    return f
INTRO=card(COL[0],[("¿MITO",560,230,RED),("O VERDAD?",790,190,GREEN),("Casi todos fallan alguna",960,64,INK)] if 0 else [("¿MITO",560,230,RED),("O VERDAD?",790,185,GREEN),("6 cosas que te han contado",970,66,INK)],[("🤔",540,1220,300)])
SUB=card(COL[4],[("¿VAS 5 DE 5?",640,135,INK),("SUSCRÍBETE",850,145,RED),("antes del NIVEL DIOS",1020,78,INK)],[("🔔",540,1240,240)])
END=card(COL[2],[("¿CUÁNTAS",560,160,INK),("DE 6?",750,210,RED),("Pon tu número abajo",950,74,INK),("¿Cuál te creías?",1060,74,PUR)],[("👇",540,1260,230)])
def q0(i): return TI+i*P+(TS if i==N-1 else 0)
def frame(t):
    if t<TI: return INTRO
    if t>=q0(N-1)+P: return END
    if q0(N-1)-TS<=t<q0(N-1): return SUB
    i=max(k for k in range(N) if t>=q0(k)); u=t-q0(i)
    if u>=TQ:
        v=u-TQ; f=L[i][1]
        if v<.18:
            s=1.12-.12*v/.18; f=cv2.warpAffine(f,cv2.getRotationMatrix2D((540,600),0,s),(W,H))
        return f
    f=L[i][0].copy()
    if u<.25:
        dx=int(1080*(1-u/.25)**3); g=f.copy(); g[280:1010]=L[i][0][5:6,5:6]; 
        if dx<W: g[280:1010,dx:]=f[280:1010,:W-dx]
        f=g
    k=1-u/TQ; cv2.rectangle(f,(90,1340),(990,1385),PAPER,-1); cv2.rectangle(f,(90,1340),(int(90+900*k),1385),RED if k<.3 else PUR,-1); cv2.rectangle(f,(90,1340),(990,1385),INK,8)
    return f
if "stills" in sys.argv:
    Image.fromarray(np.hstack([INTRO,frame(TI+1.5)]+[l[1] for l in L]+[SUB,END])[::4,::4]).save("mito.png"); print(DUR); sys.exit()
SR=44100; a=np.zeros(int(DUR*SR)+SR); hz=lambda m:440*2**((m-69)/12)
def add(t,sig,g):
    s=int(t*SR); n=min(len(sig),len(a)-s); a[s:s+n]+=g*sig[:n]
def tone(f,dur,dec,h=.3):
    x=np.arange(int(dur*SR))/SR; return np.minimum(x/.005,1)*np.exp(-x*dec)*(np.sin(2*np.pi*f*x)+h*np.sin(4*np.pi*f*x))
# melodía alegre a contratiempo (estilo marimba), en sol mayor
MEL=[67,71,74,71,76,74,71,None,69,72,76,72,78,76,72,None]; BAS=[43,50,45,50]; b=.28; k=0
while k*b<DUR:
    m=MEL[k%16]
    if m: add(k*b,tone(hz(m),.4,11),.2)
    if k%4==0: add(k*b,tone(hz(BAS[(k//4)%4]),.8,5),.42)
    k+=1
for i in range(N):
    t=q0(i)+TQ
    for s in (2,1): add(t-s,tone(1300,.05,90),.2)
    for j,m in enumerate((79,83,86) if Q[i][2] else (67,63)): add(t+j*.1,tone(hz(m),.5,7),.38)
a=a[:int(DUR*SR)]; a/=np.abs(a).max(); a[-SR:]*=np.linspace(1,0,SR)
with wave.open("mito.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*20000).astype(np.int16).tobytes())
p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i mito.wav -af loudnorm=I=-22:TP=-3 -ar 48000 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart mitotmp.mp4".split(),stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)): p.stdin.write(np.ascontiguousarray(frame(n/FPS)).tobytes())
p.stdin.close(); assert p.wait()==0
os.rename("mitotmp.mp4","quiz-mito.mp4"); print(DUR)
