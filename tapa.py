from engine2 import *
BL=(40,110,220); BD=(24,70,160)
def cap(f,cx,cy,k,hole=True):
    P=lambda x,y:(int(cx+x*k),int(cy+y*k))
    cv2.fillPoly(f,[np.array([P(-90,-250),P(90,-250),P(110,260),P(-110,260)])],BL,cv2.LINE_AA)
    cv2.fillPoly(f,[np.array([P(95,-190),P(150,-180),P(150,150),P(105,150),P(105,110),P(115,100),P(115,-140),P(98,-150)])],BD,cv2.LINE_AA)
    cv2.ellipse(f,P(0,260),(int(110*k),int(34*k)),0,0,360,BD,-1,cv2.LINE_AA)
    cv2.ellipse(f,P(0,-250),(int(90*k),int(38*k)),0,0,360,(80,150,245),-1,cv2.LINE_AA)
    if hole: cv2.ellipse(f,P(0,-250),(int(34*k),int(15*k)),0,0,360,(10,20,40),-1,cv2.LINE_AA)
def air(f,cx,y0,T,n=5):
    for i in range(n):
        v=(T*.9+i/n)%1; y=int(y0-260*v)
        cv2.circle(f,(int(cx+14*math.sin(v*9+i)),y),int(18*(1-v))+5,(160,225,255),-1,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    if sc=="hook":
        cap(f,540,900,1.2*ease(u/.5)+.01)
        if u>.7: cv2.circle(f,(540,600),int(90+10*math.sin(T*9)),Y,10,cv2.LINE_AA)
        return [(540,290,"¿UN AGUJERO?",115,Y),(540,420,"en la tapa del boli",60,WHITE)]
    if sc=="safe":
        pts=np.array([[540,640],[800,730],[760,1040],[540,1210],[320,1040],[280,730]])
        cv2.fillPoly(f,[pts],(40,170,120),cv2.LINE_AA); k=ease(u/.6)
        cv2.polylines(f,[np.array([[420,900],[510,990],[int(510+170*k),int(990-190*k)]])],False,(255,255,255),50,cv2.LINE_AA)
        return [(540,290,"NO ES",140,Y),(540,420,"UN ADORNO",130,Y)]
    if sc=="air":
        cv2.rectangle(f,(350,620),(420,1260),(214,120,130),-1); cv2.rectangle(f,(660,620),(730,1260),(214,120,130),-1)
        cap(f,540,950,.55); air(f,540,800,T)
        return [(540,290,"PASA AIRE",135,Y),(540,420,"a través del agujero",60,WHITE)]
    if sc=="time":
        cv2.circle(f,(540,900),260,(245,245,240),-1,cv2.LINE_AA); cv2.circle(f,(540,900),260,Y,22,cv2.LINE_AA)
        a=T*4-1.57; cv2.line(f,(540,900),(int(540+200*math.cos(a)),int(900+200*math.sin(a))),(220,60,60),22,cv2.LINE_AA)
        cv2.circle(f,(540,900),28,(40,40,40),-1,cv2.LINE_AA)
        return [(540,290,"TIEMPO",150,Y),(540,420,"para recibir ayuda",64,WHITE)]
    if sc=="norm":
        cap(f,330,920,.7); cap(f,750,920,.7)
        return [(540,290,"NORMA",140,Y),(540,420,"internacional",80,WHITE),(540,1240,"ISO 11540",80,Y)]
    if sc=="bite":
        cap(f,540,920,1)
        for a,b in (((300,700),(780,1140)),((780,700),(300,1140))): cv2.line(f,a,b,(235,60,60),50,cv2.LINE_AA)
        return [(540,290,"NO LA",140,Y),(540,420,"MUERDAS",140,Y)]
    cap(f,540,920+12*math.sin(T*4),1)
    return [(540,290,"¿TÚ LA",135,Y),(540,430,"MORDÍAS?",135,Y)]
run("Short Tapa","tapa_v.wav",[
("¿Por qué la tapa del boli tiene un agujero?","hook"),
("No es un adorno: está pensado para tu seguridad.","safe"),
("Si alguien se traga la tapa, el agujero deja pasar algo de aire.","air"),
("Eso puede dar un tiempo muy valioso para recibir ayuda.","time"),
("Por eso existe una norma internacional sobre estas tapas.","norm"),
("Aun así, mejor no la muerdas.","bite"),
("¿Tú la mordías?","end")],draw,(34,98,104),(8,30,40),13,cuts=[1.95,4.85,8.35,11.25,14.3,16.2])
