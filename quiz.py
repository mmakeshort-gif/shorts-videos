import numpy as np, cv2, subprocess, wave, math, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
F=subprocess.check_output(["fc-match","-f","%{file}","Poppins:bold"]).decode()
font=lambda s:ImageFont.truetype(F,s)
YEL=(255,214,64);WHITE=(255,255,255)

def flag(kind):
    w,h={"jp":(900,600),"ch":(640,640),"se":(912,570),"ie":(920,460),"cl":(900,600),"jm":(920,460)}[kind]
    S=3;im=Image.new("RGB",(w*S,h*S),WHITE);d=ImageDraw.Draw(im)
    R=lambda x0,y0,x1,y1,c:d.rectangle([x0*w*S,y0*h*S,x1*w*S,y1*h*S],fill=c)
    P=lambda pts,c:d.polygon([(x*w*S,y*h*S) for x,y in pts],fill=c)
    if kind=="jp":
        r=h*S*0.3;cx,cy=w*S/2,h*S/2;d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(188,0,45))
    if kind=="ch":
        R(0,0,1,1,(218,41,28));R(13/32,6/32,19/32,26/32,WHITE);R(6/32,13/32,26/32,19/32,WHITE)
    if kind=="se":
        R(0,0,1,1,(0,106,167));R(5/16,0,7/16,1,(254,204,2));R(0,.4,1,.6,(254,204,2))
    if kind=="ie":
        R(0,0,1/3,1,(22,155,98));R(2/3,0,1,1,(255,136,62))
    if kind=="cl":
        R(0,.5,1,1,(213,43,30));R(0,0,1/3,.5,(0,57,166))
        cx,cy,r=w*S/6,h*S/4,h*S/8
        d.polygon([(cx+(r if i%2==0 else r*.382)*math.sin(i*math.pi/5),cy-(r if i%2==0 else r*.382)*math.cos(i*math.pi/5)) for i in range(10)],fill=WHITE)
    if kind=="jm":
        R(0,0,1,1,(254,209,0))
        k=.085
        P([(k,0),(1-k,0),(.5,.5-k)],(0,155,58));P([(k,1),(1-k,1),(.5,.5+k)],(0,155,58))
        P([(0,k*1.4),(.5-k,.5),(0,1-k*1.4)],(0,0,0));P([(1,k*1.4),(.5+k,.5),(1,1-k*1.4)],(0,0,0))
    return im.resize((w,h),Image.LANCZOS)

Q=[("jp",["China","Japón","Corea del Sur","Bangladés"],1,"FÁCIL"),
   ("ch",["Dinamarca","Austria","Suiza","Georgia"],2,"FÁCIL"),
   ("se",["Suecia","Finlandia","Noruega","Islandia"],0,"MEDIA"),
   ("ie",["Italia","Costa de Marfil","México","Irlanda"],3,"MEDIA"),
   ("cl",["Cuba","Chile","Puerto Rico","Chequia"],1,"DIFÍCIL"),
   ("jm",["Sudáfrica","Ghana","Jamaica","Kenia"],2,"DIFÍCIL")]

y=np.linspace(0,1,H)[:,None,None]
BG=Image.fromarray(np.repeat((np.array((24,40,90))*(1-y)+np.array((10,12,30))*y).astype(np.uint8),W,1))
def text(d,xy,t,s,c=WHITE):
    while d.textlength(t,font=font(s))>W-120: s-=3
    d.text(xy,t,font=font(s),fill=c,anchor="mm",stroke_width=6,stroke_fill=(0,0,0))
def card(i,reveal):
    k,opts,ok,lvl=Q[i];im=BG.copy();d=ImageDraw.Draw(im)
    text(d,(540,200),"¿DE QUÉ PAÍS ES?",88,YEL)
    text(d,(540,310),f"{i+1} de {len(Q)}  ·  {lvl}",44)
    f=flag(k);x,yy=(W-f.width)//2,720-f.height//2
    d.rectangle([x-8,yy-8,x+f.width+7,yy+f.height+7],fill=WHITE);im.paste(f,(x,yy))
    for j,o in enumerate(opts):
        t=1130+j*150
        col=(44,58,110)
        if reveal: col=(28,150,80) if j==ok else (36,40,62)
        d.rounded_rectangle([130,t,950,t+125],36,fill=col,outline=(255,255,255) if (reveal and j==ok) else (110,125,180),width=5)
        text(d,(540,t+62),f"{'ABCD'[j]})  {o}",54)
    return np.array(im)
def title(lines):
    im=BG.copy();d=ImageDraw.Draw(im)
    for t,yy,s,c in lines: text(d,(540,yy),t,s,c)
    return np.array(im)
INTRO=title([("¿CUÁNTAS",700,130,YEL),("BANDERAS",860,130,YEL),("RECONOCES?",1020,130,YEL),("6 retos · 4 opciones",1220,56,WHITE),("La última pilla a muchos",1310,50,WHITE)])
END=title([("¿CUÁNTAS",700,120,YEL),("ACERTASTE?",850,120,YEL),("Escríbelo en comentarios",1080,56,WHITE),("Suscríbete para el próximo reto",1190,54,WHITE)])
TI,TQ,TR,TE=2.5,4.0,1.5,3.0
DUR=TI+len(Q)*(TQ+TR)+TE
cards=[(card(i,False),card(i,True)) for i in range(len(Q))]
def frame(t):
    if t<TI: return INTRO
    u=t-TI;i=int(u//(TQ+TR))
    if i>=len(Q): return END
    u-=i*(TQ+TR)
    if u>=TQ: return cards[i][1]
    f=cards[i][0].copy();left=1-u/TQ
    cv2.rectangle(f,(130,1780),(950,1805),(50,60,100),-1)
    cv2.rectangle(f,(130,1780),(130+int(820*left),1805),YEL,-1)
    return f
if "stills" in sys.argv:
    Image.fromarray(np.hstack([INTRO]+[c[1] for c in cards]+[END])[::4,::4]).save("stills.png");sys.exit()
# melodía propia, suave
SR=44100;a=np.zeros(int(DUR*SR)+SR)
def note(t,f,dur,g):
    n=int(dur*SR);x=np.arange(n)/SR
    env=np.minimum(x/.02,1)*np.exp(-x*3.2/dur)
    s=int(t*SR);n=min(n,len(a)-s);a[s:s+n]+=(g*env*(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x)))[:n]
hz=lambda m:440*2**((m-69)/12)
chords=[(48,[72,76,79,76]),(45,[69,72,76,72]),(41,[69,72,77,72]),(43,[71,74,79,74])]
beat=.5;t=0;k=0
while t<DUR:
    bass,mel=chords[k%4];note(t,hz(bass),2.0,.5)
    for j,m in enumerate(mel): note(t+j*beat,hz(m),.9,.28)
    t+=4*beat;k+=1
for i in range(len(Q)): note(TI+i*(TQ+TR)+TQ,hz(88),.6,.4)
a=a[:int(DUR*SR)];a/=np.abs(a).max();a[-SR:]*=np.linspace(1,0,SR)
with wave.open("m.wav","wb") as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*20000).astype(np.int16).tobytes())
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","m.wav","-af","loudnorm=I=-24:TP=-3","-ar","48000","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","quiz-banderas.mp4"],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close();p.wait();print(DUR,p.returncode)
