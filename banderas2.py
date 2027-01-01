import json, math, subprocess, wave, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
from emo import put
from monu import mon
FP=subprocess.check_output(["fc-match","-f","%{file}","Poppins:bold"]).decode()
font=lambda s:ImageFont.truetype(FP,s)
WHITE=(255,255,255); ORANGE=(255,159,28); TEAL=(46,230,200); DARK=(8,30,36)
Q=[("ITALIA",["ie","it","mx","hu"],1,"FÁCIL"),
   ("ARGENTINA",["hn","sv","ar","ni"],2,"FÁCIL"),
   ("COLOMBIA",["co","ec","ve","bo"],0,"MEDIO"),
   ("NORUEGA",["is","dk","fi","no"],3,"MEDIO"),
   ("NUEVA ZELANDA",["au","nz","tv","fj"],1,"DIFÍCIL"),
   ("ESLOVENIA",["sk","ru","si","hr"],2,"DIFÍCIL"),
   ("MALI",["ml","gn","sn","cm"],0,"NIVEL DIOS")]
N=dict(ie="Irlanda",it="Italia",mx="México",hu="Hungría",hn="Honduras",sv="El Salvador",ar="Argentina",ni="Nicaragua",co="Colombia",ec="Ecuador",ve="Venezuela",bo="Bolivia",no="Noruega",dk="Dinamarca",fi="Finlandia",au="Australia",nz="Nueva Zelanda",tv="Tuvalu",fj="Fiyi",sk="Eslovaquia",ru="Rusia",si="Eslovenia",hr="Croacia",ml="Mali",gn="Guinea",sn="Senegal",cm="Camerún")
N["is"]="Islandia"
def fl(c,w=430,h=322):
    g=Image.open(f"fl/{c}.png").convert("RGB").resize((w,h),Image.LANCZOS); m=Image.new("L",(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*2-1,h*2-1],56,fill=255); return g,m.resize((w,h),Image.LANCZOS)
BOX=(60,530,1020,1420)
# fondo: degradado y retícula de mapa
y=np.linspace(0,1,H)[:,None,None]
bg=np.repeat((np.array((24,48,120))*(1-y)+np.array((8,14,40))*y).astype(np.uint8),W,1)
bg=np.ascontiguousarray(bg)
for x in range(0,W,108): cv2.line(bg,(x,0),(x,H),(36,62,136),2)
for yy in range(0,H,108): cv2.line(bg,(0,yy),(W,yy),(36,62,136),2)
def comp(base,mask,color):
    a=mask[...,None].astype(np.uint16)
    return ((base.astype(np.uint16)*(255-a)+np.array(color,np.uint16)*a)//255).astype(np.uint8)
def text(d,xy,t,s,c=WHITE,mw=W-100):
    while d.textlength(t,font=font(s))>mw: s-=2
    d.text(xy,t,font=font(s),fill=c,anchor="mm",stroke_width=5,stroke_fill=(0,0,0))
def layers(i):
    n,opts,ok,lvl=Q[i]; out=[]
    for rev in (False,True):
        im=Image.fromarray(bg.copy()); d=ImageDraw.Draw(im)
        text(d,(540,140),"¿CUÁL ES LA BANDERA DE",66); text(d,(540,262),n+"?",130,TEAL if rev else ORANGE)
        lc=(255,70,90) if lvl=="NIVEL DIOS" else (60,110,200)
        d.rounded_rectangle([330,365,750,445],40,fill=lc); text(d,(540,405),lvl,46)
        for j in range(len(Q)):
            x=540+(j-(len(Q)-1)/2)*62
            d.ellipse([x-15,475,x+15,505],fill=TEAL if j<i or (j==i and rev) else (ORANGE if j==i else (90,110,150)))
        for j,o in enumerate(opts):
            x0=85+(j%2)*480; y0=560+(j//2)*450; g,m=fl(o)
            if rev and j!=ok: g=Image.blend(g,Image.new("RGB",g.size,(14,20,40)),.62)
            hi=rev and j==ok; w=16 if hi else 6
            d.rounded_rectangle([x0-w,y0-w,x0+430+w,y0+322+w],36,fill=TEAL if hi else WHITE)
            im.paste(g,(x0,y0),m)
            if rev: text(d,(x0+215,y0+372),N[o],50,TEAL if hi else (170,180,205),430)
            else: text(d,(x0+215,y0+372),"ABCD"[j],56)
        out.append(np.array(im))
    return out
L=[layers(i) for i in range(len(Q))]
def card(lines):
    im=Image.fromarray(bg.copy()); d=ImageDraw.Draw(im)
    for t,yy,s,c in lines: text(d,(540,yy),t,s,c)
    return np.array(im)
INTRO=card([("BANDERAS",560,170,ORANGE),("CASI IGUALES",740,130,WHITE),("7 trampas · ¿caes en alguna?",900,62,TEAL)])
im_=Image.fromarray(INTRO)
for j_,c_ in enumerate(("co","ec","ve")):
    g_,m_=fl(c_,290,218); im_.paste(g_,(75+j_*320,1060),m_)
INTRO=np.array(im_)
END=card([("¿CUÁNTAS DE 7?",700,115,ORANGE),("Pon tu número",900,72,WHITE),("en los comentarios",1000,72,WHITE),("¿Qué dos países confundes siempre?",1220,54,TEAL)])
TI,TQ,TR,TE,TS=1.4,3.6,1.4,2.4,1.6
SUB=card([('¿VAS 6 DE 6?',640,120,ORANGE),('SUSCRÍBETE',860,130,WHITE),('antes del',1040,72,TEAL),('NIVEL DIOS',1150,110,(255,70,90))])
P=TQ+TR; DUR=TI+len(Q)*P+TS+TE
def frame(t):
    if t<TI: return INTRO
    u=t-TI
    if u>=6*P:
        if u<6*P+TS: return SUB
        u-=TS
    i=int(u//P)
    if i>=len(Q): return END
    u-=i*P
    if u>=TQ: return L[i][1]
    f=L[i][0]
    if u<0.3:
        s=0.86+0.14*(1-(1-u/0.3)**3)
        M=cv2.getRotationMatrix2D((540,980),0,s)
        z=f.copy(); z[BOX[1]:BOX[3]]=cv2.warpAffine(f,M,(W,H))[BOX[1]:BOX[3]]; f=z
    else: f=f.copy()
    left=1-u/TQ; sec=math.ceil(TQ-u)
    cv2.ellipse(f,(540,1560),(72,72),-90,0,360,(60,80,130),14,cv2.LINE_AA)
    cv2.ellipse(f,(540,1560),(72,72),-90,0,int(360*left),(255,70,90) if sec<=1 else ORANGE,14,cv2.LINE_AA)
    d=DIG[sec]; a=d[...,3:].astype(np.uint16)
    r=f[1500:1620,480:600]; r[:]=((r*(255-a)+d[...,:3]*a)//255).astype(np.uint8)
    return f
DIG={}
for n in range(1,5):
    im=Image.new("RGBA",(120,120),(0,0,0,0)); ImageDraw.Draw(im).text((60,60),str(n),font=font(64),fill=WHITE,anchor="mm"); DIG[n]=np.array(im)
if "stills" in sys.argv:
    Image.fromarray(np.hstack([INTRO,frame(TI+1)]+[l[1] for l in L]+[END])[::4,::4]).save("b2.png"); sys.exit()
# música propia: pulso suave, tictac y campanita
SR=44100; a=np.zeros(int(DUR*SR)+SR); hz=lambda m:440*2**((m-69)/12)
def add(t,sig,g):
    s=int(t*SR); n=min(len(sig),len(a)-s); a[s:s+n]+=g*sig[:n]
def tone(f,dur,decay):
    x=np.arange(int(dur*SR))/SR
    return np.minimum(x/.008,1)*np.exp(-x*decay)*(np.sin(2*np.pi*f*x)+.2*np.sin(6*np.pi*f*x))
chords=[(50,[69,74,77]),(46,[70,74,77]),(53,[69,72,77]),(48,[67,72,76])]
t=0;k=0
while t<DUR:
    bass,c=chords[k%4]
    for j in range(8):
        add(t+j*.3,tone(hz(c[[0,1,2,1][j%4]]+12),.5,9),.16)
        if j%4==0: add(t+j*.3,tone(hz(bass),1.1,3),.4)
    t+=2.4;k+=1
for i in range(len(Q)):
    t0=TI+i*P+(TS if i==6 else 0)
    for s in (3,2,1): add(t0+TQ-s,tone(1500,.05,90),.22)
    add(t0+TQ,tone(hz(84),.5,7),.4); add(t0+TQ+.12,tone(hz(91),.7,6),.4)
a=a[:int(DUR*SR)]; a/=np.abs(a).max(); a[-SR:]*=np.linspace(1,0,SR)
with wave.open("b2.wav","wb") as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*20000).astype(np.int16).tobytes())
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","b2.wav","-af","loudnorm=I=-22:TP=-3","-ar","48000","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","b2tmp.mp4"],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)): p.stdin.write(np.ascontiguousarray(frame(n/FPS)).tobytes())
p.stdin.close(); assert p.wait()==0
import os; os.rename("b2tmp.mp4","quiz-banderas2.mp4"); print(DUR)
