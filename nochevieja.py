import json, math, subprocess, wave, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
from emo import put
FP=subprocess.check_output(["fc-match","-f","%{file}","Poppins:bold"]).decode()
font=lambda s:ImageFont.truetype(FP,s)
WHITE=(255,255,255); ORANGE=(255,159,28); TEAL=(46,230,200); DARK=(8,30,36)
Q=[("🍇🕛",["El roscón","Las 12 uvas","La cabalgata","El brindis"],1,"FÁCIL"),
   ("🍾🥂",["La sobremesa","El cotillón","El brindis","La resaca"],2,"FÁCIL"),
   ("🔔🕛",["Las campanadas","La siesta","El villancico","El despertador"],0,"MEDIO"),
   ("🎆🌃",["La hoguera","El apagón","Las estrellas","Fuegos artificiales"],3,"MEDIO"),
   ("🔴🩲",["Traje de Papá Noel","Ropa interior roja","Bañador nuevo","Pijama de fiesta"],1,"DIFÍCIL"),
   ("🌅🍫☕",["Tarta de Reyes","Turrón de postre","Choco y churros","Café con hielo"],2,"DIFÍCIL"),
   ("🏃🌙🏅",["Llegar tarde","Baile de gala","Buscar un taxi","San Silvestre"],3,"NIVEL DIOS")]
BOX=(90,420,990,1100)
# fondo: degradado y retícula de mapa
y=np.linspace(0,1,H)[:,None,None]
bg=np.repeat((np.array((10,62,70))*(1-y)+np.array((5,18,28))*y).astype(np.uint8),W,1)
bg=np.ascontiguousarray(bg)
for x in range(0,W,108): cv2.line(bg,(x,0),(x,H),(20,70,78),2)
for yy in range(0,H,108): cv2.line(bg,(0,yy),(W,yy),(20,70,78),2)
def comp(base,mask,color):
    a=mask[...,None].astype(np.uint16)
    return ((base.astype(np.uint16)*(255-a)+np.array(color,np.uint16)*a)//255).astype(np.uint8)
def text(d,xy,t,s,c=WHITE,mw=W-100):
    while d.textlength(t,font=font(s))>mw: s-=2
    d.text(xy,t,font=font(s),fill=c,anchor="mm",stroke_width=5,stroke_fill=(0,0,0))
def layers(i):
    n,opts,ok,lvl=Q[i]
    out=[]
    for rev in (False,True):
        col=TEAL if rev else ORANGE
        f=bg.copy()
        im0=Image.fromarray(f); ImageDraw.Draw(im0).rounded_rectangle([90,450,990,1070],70,fill=(14,62,72),outline=col,width=12); f=np.array(im0)
        E=list(n); z={2:350,3:265}[len(E)]
        for j,e in enumerate(E): put(f,e,540+(j-(len(E)-1)/2)*(z+25),760,z)
        im=Image.fromarray(f); d=ImageDraw.Draw(im)
        text(d,(540,150),"¿QUÉ ES? NOCHEVIEJA",80)
        lc=(255,70,90) if lvl=="NIVEL DIOS" else ORANGE
        d.rounded_rectangle([330,235,750,320],42,fill=lc); text(d,(540,277),lvl,46)
        for j in range(len(Q)):
            x=540+(j-(len(Q)-1)/2)*62
            d.ellipse([x-15,355,x+15,385],fill=TEAL if j<i or (j==i and rev) else (ORANGE if j==i else (60,95,100)))
        for j,o in enumerate(opts):
            x0=60+(j%2)*465; y0=1180+(j//2)*170
            fill=(16,60,70); line=(90,150,155)
            if rev: fill,line=((18,150,120),WHITE) if j==ok else ((14,36,44),(40,70,76))
            d.rounded_rectangle([x0,y0,x0+440,y0+145],40,fill=fill,outline=line,width=6)
            text(d,(x0+220,y0+72),o,54,WHITE if not rev or j==ok else (130,150,155),400)
        out.append(np.array(im))
    return out
L=[layers(i) for i in range(len(Q))]
def card(lines):
    im=Image.fromarray(bg.copy()); d=ImageDraw.Draw(im)
    for t,yy,s,c in lines: text(d,(540,yy),t,s,c)
    return np.array(im)
INTRO=card([("ADIVINA LA",640,96,WHITE),("NOCHEVIEJA",800,150,ORANGE),("solo con emojis",980,70,TEAL)])
for j,e in enumerate('🍇🔔🎆'): put(INTRO,e,540+(j-1)*250,1200,200)
END=card([("¿CUÁNTOS DE 7?",700,120,ORANGE),("Pon tu número",900,72,WHITE),("en los comentarios",1000,72,WHITE),("¡Feliz 2027! Suscríbete",1220,54,TEAL)])
TI,TQ,TR,TE=1.4,3.8,1.4,2.6
P=TQ+TR; DUR=TI+len(Q)*P+TE
def frame(t):
    if t<TI: return INTRO
    u=t-TI; i=int(u//P)
    if i>=len(Q): return END
    u-=i*P
    if u>=TQ: return L[i][1]
    f=L[i][0]
    if u<0.3:
        s=0.86+0.14*(1-(1-u/0.3)**3)
        M=cv2.getRotationMatrix2D((540,760),0,s)
        z=f.copy(); z[BOX[1]:BOX[3]]=cv2.warpAffine(f,M,(W,H))[BOX[1]:BOX[3]]; f=z
    else: f=f.copy()
    left=1-u/TQ; sec=math.ceil(TQ-u)
    cv2.ellipse(f,(540,1590),(72,72),-90,0,360,(40,80,86),14,cv2.LINE_AA)
    cv2.ellipse(f,(540,1590),(72,72),-90,0,int(360*left),(255,70,90) if sec<=1 else ORANGE,14,cv2.LINE_AA)
    d=DIG[sec]; a=d[...,3:].astype(np.uint16)
    r=f[1530:1650,480:600]; r[:]=((r*(255-a)+d[...,:3]*a)//255).astype(np.uint8)
    return f
DIG={}
for n in range(1,5):
    im=Image.new("RGBA",(120,120),(0,0,0,0)); ImageDraw.Draw(im).text((60,60),str(n),font=font(64),fill=WHITE,anchor="mm"); DIG[n]=np.array(im)
if "stills" in sys.argv:
    Image.fromarray(np.hstack([INTRO,frame(TI+1)]+[l[1] for l in L]+[END])[::4,::4]).save("stills.png"); sys.exit()
# música propia: pulso suave, tictac y campanita
SR=44100; a=np.zeros(int(DUR*SR)+SR); hz=lambda m:440*2**((m-69)/12)
def add(t,sig,g):
    s=int(t*SR); n=min(len(sig),len(a)-s); a[s:s+n]+=g*sig[:n]
def tone(f,dur,decay):
    x=np.arange(int(dur*SR))/SR
    return np.minimum(x/.008,1)*np.exp(-x*decay)*(np.sin(2*np.pi*f*x)+.2*np.sin(6*np.pi*f*x))
chords=[(45,[69,72,76]),(41,[65,69,72]),(48,[67,72,76]),(43,[67,71,74])]
t=0;k=0
while t<DUR:
    bass,c=chords[k%4]
    for j in range(8):
        add(t+j*.3,tone(hz(c[[0,1,2,1][j%4]]+12),.5,9),.16)
        if j%4==0: add(t+j*.3,tone(hz(bass),1.1,3),.4)
    t+=2.4;k+=1
for i in range(len(Q)):
    t0=TI+i*P
    for s in (3,2,1): add(t0+TQ-s,tone(1500,.05,90),.22)
    add(t0+TQ,tone(hz(84),.5,7),.4); add(t0+TQ+.12,tone(hz(91),.7,6),.4)
a=a[:int(DUR*SR)]; a/=np.abs(a).max(); a[-SR:]*=np.linspace(1,0,SR)
with wave.open("m.wav","wb") as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*20000).astype(np.int16).tobytes())
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","m.wav","-af","loudnorm=I=-22:TP=-3","-ar","48000","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","tmp.mp4"],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)): p.stdin.write(np.ascontiguousarray(frame(n/FPS)).tobytes())
p.stdin.close(); assert p.wait()==0
import os; os.rename("tmp.mp4","quiz-nochevieja.mp4"); print(DUR)
