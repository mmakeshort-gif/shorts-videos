from engine2 import *
from emo import put
PINK=(255,130,180); RED=(255,90,90)
def gum(f,x,y,r,mood=1):
    x,y,r=int(x),int(y),int(r); cv2.circle(f,(x,y),r,PINK,-1,cv2.LINE_AA); cv2.circle(f,(x-int(r*.35),y-int(r*.4)),int(r*.16),(255,205,225),-1,cv2.LINE_AA)
    for s in (-1,1): cv2.circle(f,(x+int(s*r*.33),y-int(r*.05)),max(3,int(r*.09)),(80,20,50),-1,cv2.LINE_AA)
    cv2.ellipse(f,(x,y+int(r*(.25 if mood>0 else .5))),(int(r*.28),int(r*.2)),0,*((15,165) if mood>0 else (195,345)),(80,20,50),max(4,r//16),cv2.LINE_AA)
K=[(330,600),(760,600),(840,690),(760,780),(330,780),(250,870),(330,960),(760,960),(840,1050),(760,1140),(420,1140)]
def path(q):
    L=[math.dist(a,b) for a,b in zip(K,K[1:])]; s=q*sum(L)
    for a,b,l in zip(K,K[1:],L):
        if s<=l: return a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l
        s-=l
    return K[-1]
def tube(f):
    pts=np.array(K,np.int32)
    for c,w in (((130,45,70),150),((205,95,115),122)):
        cv2.polylines(f,[pts],False,c,w,cv2.LINE_AA)
        for k in K: cv2.circle(f,k,w//2,c,-1,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    b=14*math.sin(T*2.4)
    if sc=="hook":
        gum(f,540,880+b,230*ease(u/.35)+10,1); q=ease((u-2.55)/.25)
        if q>0:
            cv2.line(f,(290,640),(int(290+500*q),int(640+500*q)),RED,38,cv2.LINE_AA); cv2.line(f,(790,640),(int(790-500*q),int(640+500*q)),RED,38,cv2.LINE_AA)
        return [(540,290,"¿7 AÑOS",150,Y),(540,430,"DENTRO DE TI?",112,Y)]
    if sc=="digest":
        q=ease((u-.5)/1.0)
        for i in range(8):
            a=i*.785; r=250+190*q; cv2.rectangle(f,(int(540+r*math.cos(a)-26*(1-q)),int(880+r*math.sin(a)-26*(1-q))),(int(540+r*math.cos(a)+26*(1-q)),int(880+r*math.sin(a)+26*(1-q))),WHITE,-1)
        gum(f,540,880+b,170,1)
        return [(540,290,"AZÚCAR: SÍ",125,(120,240,150)),(540,430,"GOMA: NO",140,RED)]
    if sc=="travel":
        tube(f); x,y=path(min(1,p*1.02)); gum(f,x,y,52,1)
        return [(540,290,"SALE EN",130,Y),(540,430,"POCOS DÍAS",130,Y)]
    if sc=="many":
        n=1+int(min(1,u/2.6)*13)
        for i in range(n):
            a=i*2.4; r=62*math.sqrt(i); gum(f,540+r*math.cos(a),880+r*math.sin(a),92,-1)
        return [(540,290,"SI TRAGAS",125,Y),(540,430,"MUCHOS...",140,RED),(540,1250,"3 casos descritos en 1998",60,WHITE)]
    if sc=="one":
        gum(f,540,880+b,200,1); put(f,"👍",800,1040,200); return [(540,290,"¿SOLO UNO?",130,Y),(540,430,"Tranquilo",90,WHITE)]
    put(f,"🚀",540+120*math.sin(T),950-420*max(0,p-.45),400); put(f,"🪐",850,640,190)
    return [(540,290,"MAÑANA:",140,Y),(540,430,"ESPACIO",150,Y)]
run("short-chicle","chicle_v.wav",[
("¿Un chicle tragado se queda siete años en tu barriga? Es mentira.","hook"),
("Tu cuerpo digiere los azúcares, pero con la goma no puede.","digest"),
("Aun así, avanza junto a la comida y suele salir en pocos días.","travel"),
("El problema es tragar muchos: en 1998, unos médicos describieron a tres niños con atascos por culpa del chicle.","many"),
("Uno suelto no suele dar problemas.","one"),
("¿A ti también te lo contaron? Suscríbete, que mañana viajamos al espacio.","end")],draw,(20,110,100),(4,34,40),31,cuts=[3.35,6.18,9.62,16.54,18.5])
