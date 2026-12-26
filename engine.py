import numpy as np, cv2, soundfile as sf, subprocess, sys, math, os
from PIL import Image, ImageDraw, ImageFont
from piper import PiperVoice, SynthesisConfig
W,H,FPS=1080,1920,30
Y=(255,214,64); WHITE=(255,255,255); BLUE=(160,200,255)
def font(sz,w="Bold"):
    p=subprocess.check_output(["fc-match","-f","%{file}",f"Poppins:style={w}"]).decode()
    return ImageFont.truetype(p,sz)
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3
def chunks(s):
    out=[];cur=[]
    for q in s.split():
        cur.append(q)
        if len(" ".join(cur))>=14 or q.endswith((":","?")): out.append(" ".join(cur)); cur=[]
    if cur: out.append(" ".join(cur))
    return out
def run(name,lines,draw,top,bottom,seed=1):
    pv=PiperVoice.load("/home/claude/voices/dl/vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx")
    audio=[];seg=[];t=0
    for i,(v,sub,sc) in enumerate(lines):
        ch=list(pv.synthesize(v,SynthesisConfig(length_scale=0.88,noise_scale=0.75,noise_w_scale=0.95)))
        SR=ch[0].sample_rate; gap=0.18 if i<len(lines)-1 else 0.6
        a=np.concatenate([c.audio_float_array for c in ch]+[np.zeros(int(SR*gap))]).astype(np.float32)
        d=len(a)/SR; seg.append((t,t+d,d-gap,sub,sc)); t+=d; audio.append(a)
    a=np.concatenate(audio); n=len(a); DUR=n/SR; tt=np.arange(n)/SR
    pad=sum(np.sin(2*np.pi*f*tt) for f in (220,277.18,329.63,440))/4*(0.8+0.2*np.sin(2*np.pi*0.2*tt))
    pad*=np.minimum(1,np.minimum(tt/1.0,(DUR-tt)/1.2))
    rms=lambda z:np.sqrt(np.mean(z**2)); pad*=rms(a)/rms(pad)*10**(-21/20)
    sf.write(f"{name}.wav",np.clip(a*0.95+pad,-1,1),SR)
    rng=np.random.default_rng(seed); yy=np.linspace(0,1,H)[:,None,None]
    bg=((np.array(top)*(1-yy)+np.array(bottom)*yy)*np.ones((1,W,1))).astype(np.uint8)
    dots=[(rng.integers(W),rng.integers(H),rng.uniform(2,5),rng.uniform(0,6)) for _ in range(90)]
    F,MED=font(82),font(64)
    def text(d,x,y,s,f,fill=WHITE,sw=8): d.text((x,y),s,font=f,fill=fill,anchor="mm",stroke_width=sw,stroke_fill=(0,0,0))
    def frame(T):
        for s0,s1,spk,sub,sc in seg:
            if T<s1: break
        u=T-s0; f=bg.copy()
        for x,y,r,ph in dots:
            cv2.circle(f,(int(x+10*math.sin(T+ph)),int((y+T*18)%H)),int(r),tuple(int(c*1.0) for c in np.clip(np.array(bottom)+70,0,255)),-1,cv2.LINE_AA)
        labels=draw(f,sc,u,u/spk,T)
        z=1+0.06*max(0,1-u/0.25)
        im=Image.fromarray(f); d=ImageDraw.Draw(im)
        for x,y,s,sz,c in labels: text(d,x,y,s,font(int(sz*z)),c)
        ch=chunks(sub); tot=sum(map(len,ch)); acc=0
        for c in ch:
            acc+=len(c)
            if u/spk<=acc/tot: break
        text(d,540,1470,c,F if d.textlength(c,font=F)<900 else MED,sw=10)
        return np.asarray(im)
    if "stills" in sys.argv:
        ims=[cv2.resize(frame(s0+(s1-s0)*0.7),(216,384)) for s0,s1,*_ in seg]
        Image.fromarray(np.hstack(ims)).save(f"{name}.png"); print(name,DUR); return
    cmd=["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{name}.wav"]+"-af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart".split()+[f"{name}_tmp.mp4"]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
    os.rename(f"{name}_tmp.mp4",f"{name}.mp4"); print(name,DUR)
