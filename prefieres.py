import json, math, subprocess, wave, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
FP=subprocess.check_output(["fc-match","-f","%{file}","Poppins:bold"]).decode()
font=lambda s:ImageFont.truetype(FP,s)
WHITE=(255,255,255); ORANGE=(255,159,28); TEAL=(46,230,200); DARK=(8,30,36)
Q=[("🕊️","Volar","👻","Ser invisible"),
   ("🐶","Hablar con animales","🌍","Hablar todos los idiomas"),
   ("⏪","Viajar al pasado","⏩","Viajar al futuro"),
   ("🌊","Explorar el fondo del mar","🚀","Explorar el espacio"),
   ("☀️","Verano para siempre","❄️","Invierno para siempre"),
   ("🍕","Pizza gratis de por vida","✈️","Viajes gratis de por vida"),
   ("🧠","Recordarlo todo","😌","Olvidar lo que quieras")]
EF=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emoji(e):
    im=Image.new("RGBA",(160,160)); ImageDraw.Draw(im).text((80,80),e,font=EF,embedded_color=True,anchor="mm")
    return im.resize((420,420),Image.LANCZOS)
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
    e1,t1,e2,t2=Q[i]
    im=Image.fromarray(bg.copy()); d=ImageDraw.Draw(im)
    text(d,(540,170),"¿QUÉ PREFIERES?",96)
    for j in range(len(Q)):
        x=540+(j-(len(Q)-1)/2)*62
        d.ellipse([x-15,265,x+15,295],fill=TEAL if j<i else (ORANGE if j==i else (60,95,100)))
    for y0,e,t,fill in ((340,e1,t1,(190,60,85)),(1010,e2,t2,(30,110,170))):
        d.rounded_rectangle([60,y0,1020,y0+570],60,fill=fill,outline=WHITE,width=7)
        g=emoji(e); im.paste(g,(330,y0+25),g); text(d,(540,y0+495),t,68,WHITE,890)
    d.ellipse([465,885,615,1035],fill=DARK,outline=WHITE,width=7); text(d,(540,960),"O",80,ORANGE)
    f=np.array(im); return [f,f]
L=[layers(i) for i in range(len(Q))]
def card(lines):
    im=Image.fromarray(bg.copy()); d=ImageDraw.Draw(im)
    for t,yy,s,c in lines: text(d,(540,yy),t,s,c)
    return np.array(im)
INTRO=card([("¿QUÉ",620,170,WHITE),("PREFIERES?",820,150,ORANGE),("7 decisiones difíciles",1020,70,TEAL)])
END=card([("¿CUÁL TE HA",660,100,ORANGE),("COSTADO MÁS?",790,100,ORANGE),("Cuéntalo en los comentarios",1000,66,WHITE),("Suscríbete para más",1220,54,TEAL)])
TI,TQ,TR,TE=1.2,4.0,0.2,2.8
P=TQ+TR; DUR=TI+len(Q)*P+TE
def frame(t):
    if t<TI: return INTRO
    u=t-TI; i=int(u//P)
    if i>=len(Q): return END
    u-=i*P
    f=L[i][0].copy()
    if u<0.3:
        s=0.9+0.1*(1-(1-u/0.3)**3)
        f=cv2.warpAffine(f,cv2.getRotationMatrix2D((540,960),0,s),(W,H),borderMode=cv2.BORDER_REPLICATE)
    if u<TQ:
        left=1-u/TQ; sec=math.ceil(TQ-u)
        cv2.circle(f,(540,1690),72,DARK,-1,cv2.LINE_AA)
        cv2.ellipse(f,(540,1690),(72,72),-90,0,int(360*left),ORANGE,14,cv2.LINE_AA)
        d=DIG[min(sec,4)]; a=d[...,3:].astype(np.uint16)
        r=f[1630:1750,480:600]; r[:]=((r*(255-a)+d[...,:3]*a)//255).astype(np.uint8)
    return f
DIG={}
for n in range(1,5):
    im=Image.new("RGBA",(120,120),(0,0,0,0)); ImageDraw.Draw(im).text((60,60),str(n),font=font(64),fill=WHITE,anchor="mm"); DIG[n]=np.array(im)
if "stills" in sys.argv:
    Image.fromarray(np.hstack([INTRO,frame(TI+1)]+[l[1] for l in L[:3]]+[END])[::4,::4]).save("stills.png"); sys.exit()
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
import os; os.rename("tmp.mp4","Que prefieres.mp4"); print(DUR)
