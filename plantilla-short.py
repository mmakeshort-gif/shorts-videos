import numpy as np, cv2, soundfile as sf, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro
W,H,FPS=1080,1920,30
# (voz, subtitulo, escena)
L=[("¿Las doce uvas nacieron porque sobraban uvas?","¿Las 12 uvas nacieron porque sobraban uvas?","hook"),
("La historia más famosa habla de una cosecha enorme en Alicante, en mil novecientos nueve.","La historia más famosa habla de una cosecha enorme en Alicante, en 1909","cos"),
("Pero en mil ochocientos ochenta y dos la prensa ya hablaba de comer uvas en Nochevieja.","Pero en 1882 la prensa ya hablaba de comer uvas en Nochevieja","prensa"),
("Aquella cosecha solo le dio el empujón definitivo.","Aquella cosecha solo le dio el empujón definitivo","reloj"),
("Suscríbete para más curiosidades.","Suscríbete para más curiosidades","end")]
from piper import PiperVoice, SynthesisConfig
pv=PiperVoice.load("/home/claude/voices/dl/vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx")
audio=[]; seg=[]; t=0
for i,(v,sub,sc) in enumerate(L):
    ch=list(pv.synthesize(v,SynthesisConfig(length_scale=0.88,noise_scale=0.75,noise_w_scale=0.95)))
    SR=ch[0].sample_rate
    gap=0.18 if i<len(L)-1 else 0.6
    a=np.concatenate([c.audio_float_array for c in ch]+[np.zeros(int(SR*gap))]).astype(np.float32)
    d=len(a)/SR; seg.append((t,t+d,d-gap,sub,sc)); t+=d; audio.append(a)
a=np.concatenate(audio); n=len(a); x=np.arange(n)/SR
sf.write("audio.wav",a*0.95,SR)
DUR=n/SR
# musica suave propia
t=np.arange(n)/SR
pad=sum(np.sin(2*np.pi*fq*t) for fq in (220,277.18,329.63,440))/4*(0.8+0.2*np.sin(2*np.pi*0.2*t))
pad*=np.minimum(1,np.minimum(t/1.0,(DUR-t)/1.2))
rms=lambda z:np.sqrt(np.mean(z**2))
pad*=rms(a)/rms(pad)*10**(-21/20)
sf.write("audio.wav",np.clip(a*0.95+pad,-1,1),SR)
FP="/usr/share/fonts"
def font(sz,w="Bold"):
    path=subprocess.check_output(["fc-match","-f","%{file}",f"Poppins:style={w}"]).decode()
    return ImageFont.truetype(path,sz)
F=font(82); BIG=font(190); MED=font(64); SM=font(46,"SemiBold")
def text(d,x,y,s,f,fill=(255,255,255),sw=8):
    d.text((x,y),s,font=f,fill=fill,anchor="mm",stroke_width=sw,stroke_fill=(0,0,0))
Y=(255,214,64)
def chunks(s):
    w=s.split(); out=[]; cur=[]
    for q in w:
        cur.append(q)
        if len(" ".join(cur))>=14 or q.endswith((":","?")): out.append(" ".join(cur)); cur=[]
    if cur: out.append(" ".join(cur))
    return out
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3



rng=np.random.default_rng(12)
yy=np.linspace(0,1,H)[:,None,None]
bg=((np.array([40,10,48])*(1-yy)+np.array([10,10,28])*yy)*np.ones((1,W,1))).astype(np.uint8)
conf=[(rng.integers(W),rng.integers(H),rng.uniform(4,10),rng.uniform(50,130),[(255,214,64),(175,200,255),(255,138,101)][rng.integers(3)]) for _ in range(70)]
Y=(255,214,64)
def grape(f,x,y,r):
    r=int(r)
    if r<4: return
    cv2.circle(f,(int(x),int(y)),r,(150,196,70),-1,cv2.LINE_AA)
    cv2.circle(f,(int(x-r*.3),int(y-r*.35)),int(r*.25),(216,240,150),-1,cv2.LINE_AA)
def bunch(f,cx,cy,k,n=12):
    pos=[(-1.5,0),(-.5,0),(.5,0),(1.5,0),(-1,.9),(0,.9),(1,.9),(-.5,1.8),(.5,1.8),(0,2.7),(-.75,-.85),(.75,-.85)]
    cv2.line(f,(int(cx),int(cy-90*k)),(int(cx+30*k),int(cy-210*k)),(140,100,60),max(2,int(18*k)),cv2.LINE_AA)
    for dx,dy in pos[:n]: grape(f,cx+dx*120*k,cy+dy*115*k,70*k)
def clock(f,cx,cy,r,a):
    cv2.circle(f,(cx,cy),r,(245,240,225),-1,cv2.LINE_AA); cv2.circle(f,(cx,cy),r,Y,18,cv2.LINE_AA)
    for h in range(12):
        t=h*math.pi/6; cv2.line(f,(int(cx+r*.78*math.sin(t)),int(cy-r*.78*math.cos(t))),(int(cx+r*.9*math.sin(t)),int(cy-r*.9*math.cos(t))),(40,20,50),10,cv2.LINE_AA)
    for L_,ang,th in ((.7,a,12),(.45,0,18)):
        cv2.line(f,(cx,cy),(int(cx+r*L_*math.sin(ang)),int(cy-r*L_*math.cos(ang))),(40,20,50),th,cv2.LINE_AA)
def paper(f,cx,cy,k):
    w,h=int(330*k),int(400*k)
    if w<10: return
    cv2.rectangle(f,(cx-w,cy-h),(cx+w,cy+h),(236,228,205),-1)
    cv2.rectangle(f,(cx-int(w*.85),cy-int(h*.82)),(cx+int(w*.85),cy-int(h*.6)),(60,50,45),-1)
    for n in range(9):
        y=cy-int(h*.45)+int(n*h*.15); cv2.line(f,(cx-int(w*.85),y),(cx+int(w*(.85 if n%3<2 else .3)),y),(150,138,120),max(2,int(14*k)),cv2.LINE_AA)
def frame(T):
    for i,(s0,s1,spk,sub,sc) in enumerate(seg):
        if T<s1: break
    u=T-s0
    f=bg.copy()
    for (x,y,r,v,col) in conf: cv2.circle(f,(int(x+14*math.sin(T*2+y)),int((y+T*v)%H)),int(r),col,-1,cv2.LINE_AA)
    labels=[]
    if sc=="hook":
        bunch(f,540,780,ease(u/0.7)); labels+=[(540,300,"¿12 UVAS",font(130),Y),(540,450,"POR SOBRAS?",font(110),Y)]
    elif sc=="cos":
        n=int(1+11*ease(u/2.5)); bunch(f,540,780,1.0,n); labels+=[(540,300,"1909",BIG,Y),(540,440,"Cosecha en Alicante",MED,(255,255,255))]
    elif sc=="prensa":
        paper(f,540,930,ease(u/0.8)); labels+=[(540,300,"1882",BIG,Y),(540,440,"Ya salía en la prensa",MED,(255,255,255))]
    elif sc=="reloj":
        clock(f,540,830,330,u*3.5); labels.append((540,300,"EL EMPUJÓN",font(125),Y))
    else:
        clock(f,540,700,190,u*3.5); bunch(f,540,1100,0.55); labels.append((540,300,"SUSCRÍBETE",font(120),Y))
    im=Image.fromarray(f); d=ImageDraw.Draw(im)
    for x,y,s,fo,c in labels: text(d,x,y,s,fo,c)
    ch=chunks(sub); tot=sum(len(c) for c in ch); acc=0
    for c in ch:
        acc+=len(c)
        if u/spk<=acc/tot: break
    text(d,540,1500,c,F if d.textlength(c,font=F)<900 else MED,sw=10)
    return np.asarray(im)
if len(sys.argv)>1:
    ims=[cv2.resize(frame(s0+(s1-s0)*0.7),(270,480)) for s0,s1,*_ in seg]
    ims+=[np.zeros_like(ims[0])]*(8-len(ims))
    Image.fromarray(np.vstack([np.hstack(ims[:4]),np.hstack(ims[4:])])).save("sheet.png"); print(DUR)
else:
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i audio.wav -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
    import os; os.rename("tmp.mp4","Short Uvas.mp4"); print(DUR)
