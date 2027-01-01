from engine2 import *
from emo import put
def coin(f,cx,cy,r,col=(235,185,70),ridges=True,bite=0,rot=0,txt=None):
    dk=tuple(int(c*.68) for c in col); n=72; pts=[]
    for i in range(n*2):
        a=math.pi*i/n+rot; rr=r*(1 if (i%2 or not ridges) else .95)
        if bite: rr*=1-bite*max(0,math.sin(a*3+.6))*.16
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    cv2.fillPoly(f,[np.array(pts,np.int32)],dk,cv2.LINE_AA); cv2.circle(f,(int(cx),int(cy)),int(r*.83),col,-1,cv2.LINE_AA); cv2.circle(f,(int(cx),int(cy)),int(r*.7),dk,max(3,int(r*.03)),cv2.LINE_AA)
    if txt:
        im=Image.fromarray(f); ImageDraw.Draw(im).text((cx,cy),txt,font=font(int(r*.75)),fill=dk,anchor="mm"); f[:]=np.asarray(im)
def edge(f,y,h,T):
    cv2.rectangle(f,(110,y),(970,y+h),(200,150,50),-1)
    for i in range(44):
        x=int(110+(i*20+T*40)%860); cv2.line(f,(x,y+8),(x,y+h-8),(120,82,22),8)
    cv2.rectangle(f,(110,y),(970,y+h),(245,205,110),8)
def draw(f,sc,u,p,T):
    b=12*math.sin(T*2.4)
    if sc=="hook":
        coin(f,540,800+b,250,rot=T*.35,txt="€"); edge(f,1150,110,T)
        return [(540,290,"¿PARA QUÉ",120,Y),(540,430,"SON LAS RAYAS?",108,Y)]
    if sc=="clip":
        q=ease((u-1.6)/2); coin(f,470,880,290,ridges=False,bite=q)
        rng=np.random.default_rng(4)
        for i in range(26):
            a=rng.uniform(0,6.28); t=(u*.7+rng.uniform())%1
            if u>1.6: cv2.circle(f,(int(760+60*math.cos(a)),int(900+330*t)),7,(255,220,110),-1,cv2.LINE_AA)
        put(f,"🔪",800+22*math.sin(T*11),800,280,20)
        return [(540,290,"RASPABAN",135,Y),(540,420,"EL ORO",150,Y)]
    if sc=="ridge":
        coin(f,290,880,200); coin(f,790,880,200,ridges=False,bite=1); put(f,"✅",290,1160,130); put(f,"❌",790,1160,130)
        return [(540,290,"SE NOTABA",130,Y),(540,420,"ENSEGUIDA",130,Y)]
    if sc=="newton":
        y=640+ (380*min(1,((u*1.1)%1.6)/.7)**2); put(f,"🌳",330,900,560); put(f,"🍎",690,min(1060,y),150); coin(f,860,1060,110,txt="£")
        return [(540,290,"ISAAC NEWTON",115,Y),(540,420,"Casa de la Moneda, 1696",64,WHITE)]
    if sc=="blind":
        for x,r,c,t,rd in ((250,130,(200,125,70),"5",False),(540,160,(235,185,70),"50",True),(840,150,(205,208,215),"1",True)): coin(f,x,930,r,c,rd,txt=t)
        put(f,"👆",540+300*math.sin(T*1.6),1160,200)
        return [(540,290,"AL TACTO",140,Y),(540,420,"cada borde es distinto",66,WHITE)]
    coin(f,540,800+b,200,txt="?"); put(f,"🙈",540,1120,240)
    return [(540,290,"SIN MIRAR:",125,Y),(540,420,"¿CUÁL ES?",140,Y)]
run("short-monedas","monedas_v.wav",[
("Las rayitas del borde de una moneda se pusieron para frenar a los ladrones.","hook"),
("Cuando las monedas eran de oro y plata, había quien les raspaba el borde y se quedaba el metal.","clip"),
("Con el canto estriado, el robo se notaba enseguida.","ridge"),
("En Inglaterra, el encargado de cambiar las monedas fue Isaac Newton, el de la gravedad.","newton"),
("Y hoy, los bordes distintos ayudan a las personas ciegas a saber qué moneda tocan.","blind"),
("Toca una sin mirar, ¿la reconoces? Cuéntamelo y suscríbete.","end")],draw,(96,58,22),(26,14,6),43,cuts=[3.64,8.13,11.01,15.72,20.22])
