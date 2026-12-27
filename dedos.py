from engine2 import *
SK=(238,188,160); SD=(196,142,120)
def finger(f,cx,top,w,wr,col=SK):
    cx,top,w=int(cx),int(top),int(w)
    cv2.line(f,(cx,top+w//2),(cx,1280),col,w,cv2.LINE_AA)
    cv2.ellipse(f,(cx,top+int(w*.55)),(int(w*.27),int(w*.36)),0,0,360,(250,220,208),-1,cv2.LINE_AA)
    for k in range(int(5*wr+.5)):
        y=top+int(w*1.15)+k*58
        pts=np.array([[cx-w*.38+i*w*.038,y+12*math.sin(i*.8+k*2)] for i in range(21)],np.int32)
        cv2.polylines(f,[pts],False,SD,9,cv2.LINE_AA)
def water(f,y,T):
    o=f.copy()
    pts=[[x,y+18*math.sin(x/90+T*3)] for x in range(0,1081,30)]+[[1080,1330],[0,1330]]
    cv2.fillPoly(o,[np.array(pts,np.int32)],(70,170,230),cv2.LINE_AA); cv2.addWeighted(o,.38,f,.62,0,f)
def draw(f,sc,u,p,T):
    if sc=="hook":
        for i,x in enumerate((320,540,760)): finger(f,x,640+(60 if i!=1 else 0),180,ease((u-.4)/1.2))
        water(f,1050-250*ease(u/1.5),T)
        return [(540,290,"¿DEDOS",150,Y),(540,450,"ARRUGADOS?",118,Y)]
    if sc=="sponge":
        cv2.rectangle(f,(300,700),(780,1100),(244,208,80),-1,cv2.LINE_AA)
        for i in range(24): cv2.circle(f,(345+(i%6)*80+(i//6%2)*18,750+(i//6)*95),22,(200,160,50),-1,cv2.LINE_AA)
        if u>.7:
            k=ease((u-.7)/.3); 
            for a,b in (((300,660),(780,1140)),((780,660),(300,1140))):
                cv2.line(f,a,(int(a[0]+(b[0]-a[0])*k),int(a[1]+(b[1]-a[1])*k)),(235,60,60),46,cv2.LINE_AA)
        return [(540,290,"NO ES UNA",120,Y),(540,420,"ESPONJA",130,Y)]
    if sc=="nerve":
        finger(f,540,600,360,ease(p))
        r=int(60-38*ease(p))
        for dx in (-90,90):
            pts=np.array([[540+dx+28*math.sin(y/55+dx),y] for y in range(720,1281,20)],np.int32)
            cv2.polylines(f,[pts],False,(214,60,72),max(10,r),cv2.LINE_AA)
        for k in range(3):
            v=(u*.8+k/3)%1; cv2.circle(f,(540,int(1280-v*560)),22,Y,-1,cv2.LINE_AA)
        return [(540,290,"SISTEMA",130,Y),(540,420,"NERVIOSO",130,Y),(540,530,"los vasos se estrechan",56,WHITE)]
    if sc=="tyre":
        cx,cy=540,880; cv2.circle(f,(cx,cy),310,(34,36,42),-1,cv2.LINE_AA)
        for k in range(16):
            a=k*math.pi/8+T*2
            cv2.line(f,(int(cx+205*math.cos(a)),int(cy+205*math.sin(a))),(int(cx+305*math.cos(a+.25)),int(cy+305*math.sin(a+.25))),(105,110,120),22,cv2.LINE_AA)
        cv2.circle(f,(cx,cy),170,(180,188,200),-1,cv2.LINE_AA); cv2.circle(f,(cx,cy),60,(90,96,110),-1,cv2.LINE_AA)
        for k in range(10):
            v=(u*1.4+k/10)%1
            for s in (-1,1): cv2.circle(f,(int(cx+s*(60+430*v)),int(1190-160*math.sin(v*3.14))),int(20*(1-v))+5,(120,200,245),-1,cv2.LINE_AA)
        return [(540,290,"MEJOR",140,Y),(540,420,"AGARRE",140,Y),(540,520,"como surcos de neumático",56,WHITE)]
    for i,x in enumerate((320,540,760)): finger(f,x,660+(60 if i!=1 else 0),180,1)
    return [(540,290,"¿LO SABÍAS?",125,Y),(540,430,"Suscríbete para más",62,WHITE)]
run("Short Dedos","dedos_v.wav",[
("¿Sabes por qué se te arrugan los dedos en el agua?","hook"),
("No es porque la piel se hinche como una esponja.","sponge"),
("Es tu sistema nervioso: estrecha los vasos de sangre, y la piel se pliega.","nerve"),
("Y muchos científicos creen que así agarras mejor las cosas mojadas, como un neumático con surcos.","tyre"),
("¿Lo sabías? Suscríbete para más curiosidades.","end")],draw,(20,70,120),(6,20,44),5,cuts=[2.15,4.5,8.65,14.05])
