from engine2 import *
PK=(246,160,184); GL=(226,80,130)
def axo(f,cx,cy,k,T,leg=1.0):
    P=lambda x,y:(int(cx+x*k),int(cy+y*k)); w=lambda v:max(1,int(v*k))
    tail=np.array([P(x,40*math.sin(x/90+T*4)*((x-80)/300)) for x in range(80,401,20)],np.int32)
    for i in range(len(tail)-1): cv2.line(f,tuple(tail[i]),tuple(tail[i+1]),PK,w(120*(1-i/len(tail))),cv2.LINE_AA)
    cv2.ellipse(f,P(0,0),(w(200),w(100)),0,0,360,PK,-1,cv2.LINE_AA)
    for x,l in ((-80,1.0),(100,leg)):
        if l>.02:
            end=P(x-30*l,70+110*l); cv2.line(f,P(x,70),end,PK,w(46),cv2.LINE_AA)
            if l>.8:
                for d in (-28,0,28): cv2.line(f,end,(end[0]+w(d),end[1]+w(36)),PK,w(16),cv2.LINE_AA)
    for s in (-1,1):
        for a in (-1,0,1):
            tip=P(-220+s*190,-40+a*70-60)
            cv2.line(f,P(-220+s*90,-20+a*40),tip,GL,w(30),cv2.LINE_AA); cv2.circle(f,tip,w(24),GL,-1,cv2.LINE_AA)
    cv2.ellipse(f,P(-220,0),(w(140),w(115)),0,0,360,PK,-1,cv2.LINE_AA)
    for s in (-1,1): cv2.circle(f,P(-220+s*75,-20),w(16),(30,20,30),-1,cv2.LINE_AA)
    cv2.ellipse(f,P(-220,20),(w(55),w(32)),0,15,165,(150,60,90),w(9),cv2.LINE_AA)
def heart(f,cx,cy,r):
    for s in (-1,1): cv2.circle(f,(int(cx+s*r*.5),cy),int(r*.55),(230,60,80),-1,cv2.LINE_AA)
    cv2.fillPoly(f,[np.array([[int(cx-r*1.02),cy+int(r*.2)],[int(cx+r*1.02),cy+int(r*.2)],[cx,cy+int(r*1.15)]])],(230,60,80),cv2.LINE_AA)
def draw(f,sc,u,p,T):
    bob=18*math.sin(T*2.2)
    if sc=="hook":
        axo(f,540,860+bob,1.05,T,ease((u-.6)/1.4))
        return [(540,290,"¿VUELVE A",125,Y),(540,430,"CRECER?",150,Y)]
    if sc=="regen":
        axo(f,540,800+bob,.85,T); heart(f,360,1130,int(75+8*math.sin(T*8)))
        for dx,dy in ((0,0),(70,-15),(35,35),(-30,30),(40,-40)): cv2.circle(f,(730+dx,1180+dy),52,(240,170,180),-1,cv2.LINE_AA)
        return [(540,290,"AJOLOTE",150,Y),(540,420,"corazón y cerebro",64,WHITE)]
    if sc=="young":
        axo(f,540,900+bob,.6+.35*ease(u/1.2),T)
        return [(540,290,"SIEMPRE",140,Y),(540,420,"CON CARA DE CRÍA",88,Y)]
    if sc=="mex":
        for i in range(4): 
            pts=np.array([[x,int(1010+i*75+20*math.sin(x/110+T*2+i))] for x in range(60,1021,30)],np.int32)
            cv2.polylines(f,[pts],False,(60,190,210),26,cv2.LINE_AA)
        axo(f,540,800+bob,.8,T)
        return [(540,290,"MÉXICO",160,Y),(540,420,"junto a la capital",64,WHITE)]
    if sc=="danger":
        axo(f,540,900+bob,.85,T)
        cv2.fillPoly(f,[np.array([[540,520],[640,690],[440,690]])],Y,cv2.LINE_AA)
        cv2.line(f,(540,575),(540,635),(30,20,20),20,cv2.LINE_AA); cv2.circle(f,(540,667),12,(30,20,20),-1,cv2.LINE_AA)
        return [(540,290,"PELIGRO",150,(255,90,90)),(540,420,"crítico de extinción",64,WHITE)]
    axo(f,540,880+bob,1.05,T)
    return [(540,290,"¿LO CONOCÍAS?",110,Y),(540,430,"Suscríbete",70,WHITE)]
run("Short Ajolote","ajolote_v.wav",[
("Este animal puede volver a crecer una pata entera.","hook"),
("Es el ajolote, y también regenera partes del corazón y hasta del cerebro.","regen"),
("Además, suele pasar toda su vida con aspecto de cría.","young"),
("En libertad solo vive en México, junto a su capital.","mex"),
("Y está en peligro crítico de extinción.","danger"),
("¿Lo conocías? Suscríbete para más animales.","end")],draw,(18,110,120),(5,34,52),19,cuts=[2.45,6.3,9.55,12.3,14.55])
