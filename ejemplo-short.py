from engine import *
BR=(150,110,82); DK=(92,64,48); CU=(120,82,46)
def wombat(f,cx,cy,k):
    P=lambda x,y:(int(cx+x*k),int(cy+y*k)); S=lambda a,b:(max(1,int(a*k)),max(1,int(b*k)))
    for x in (-190,-60,90,200): cv2.ellipse(f,P(x,150),S(48,80),0,0,360,DK,-1,cv2.LINE_AA)
    cv2.ellipse(f,P(0,20),S(300,180),0,0,360,BR,-1,cv2.LINE_AA)
    for x in (190,330): cv2.circle(f,P(x,-180),int(48*k),DK,-1,cv2.LINE_AA)
    cv2.ellipse(f,P(260,-70),S(150,135),0,0,360,BR,-1,cv2.LINE_AA)
    for x in (215,305): cv2.circle(f,P(x,-100),int(17*k),(25,18,20),-1,cv2.LINE_AA)
    cv2.ellipse(f,P(265,-40),S(55,40),0,0,360,(52,36,34),-1,cv2.LINE_AA)
def cube(f,x,y,s):
    s=int(s); d=int(s*.35); x,y=int(x),int(y)
    if s<6: return
    cv2.fillPoly(f,[np.array([[x,y],[x+s,y],[x+s,y+s],[x,y+s]])],CU,cv2.LINE_AA)
    cv2.fillPoly(f,[np.array([[x,y],[x+d,y-d],[x+s+d,y-d],[x+s,y]])],(166,122,74),cv2.LINE_AA)
    cv2.fillPoly(f,[np.array([[x+s,y],[x+s+d,y-d],[x+s+d,y+s-d],[x+s,y+s]])],(86,58,32),cv2.LINE_AA)
def draw(f,sc,u,p,T):
    bob=10*math.sin(T*3)
    if sc=="hook":
        wombat(f,520,740+bob,ease(u/.5))
        for i in range(3): cube(f,200+i*260,1060+200*(1-ease((u-.5-i*.25)/.35)) if u>.5+i*.25 else 3000,120)
        return [(540,290,"¿CACA",150,Y),(540,450,"CUADRADA?",125,Y)]
    if sc=="num":
        n=int(100*ease(p))
        for i in range(n): cube(f,135+(i%10)*83,540+(i//10)*76,52)
        return [(540,290,f"HASTA {n}",140,Y),(540,420,"cubos al día",64,WHITE)]
    if sc=="gut":
        pts=np.array([[int(90+i*9),int(850+150*math.sin(i*.09)*max(0,1-i/80))] for i in range(101)])
        cv2.polylines(f,[pts],False,(226,140,140),150,cv2.LINE_AA)
        for i in range(5):
            v=(i/5+u*.22)%1; x=90+v*900; y=850+150*math.sin(v*100*.09)*max(0,1-v*100/80)
            if v<.6: cv2.circle(f,(int(x),int(y)),45,CU,-1,cv2.LINE_AA)
            else: cube(f,x-40,y-35,75)
        return [(540,290,"EL INTESTINO",110,Y),(540,420,"les da forma al final",60,WHITE)]
    if sc=="rock":
        cv2.ellipse(f,(540,1120),(420,230),0,180,360,(110,112,125),-1,cv2.LINE_AA)
        drop=ease(u/.8); cube(f,400,780*drop+100,120); cube(f,570,780*drop+100,120)
        return [(540,290,"NO RUEDAN",130,Y),(540,420,"marcan su territorio",64,WHITE)]
    wombat(f,520,750+bob,.9); return [(540,290,"¿LO SABÍAS?",125,Y),(540,430,"Comenta y suscríbete",62,WHITE)]
run("Short Wombat",[
("Este animal hace caca con forma de cubo.","Este animal hace caca con forma de cubo","hook"),
("Es el wombat, y puede soltar hasta cien cubos al día.","Es el wombat, y puede soltar hasta 100 cubos al día","num"),
("Su intestino les da forma al final del recorrido.","Su intestino les da forma al final del recorrido","gut"),
("Así no ruedan, y los usan para marcar su territorio.","Así no ruedan, y los usan para marcar su territorio","rock"),
("¿Lo sabías? Suscríbete para más curiosidades.","¿Lo sabías? Suscríbete para más curiosidades","end")],draw,(36,82,70),(14,30,28),3)
