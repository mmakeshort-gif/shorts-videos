from engine2 import *
from emo import put
GR=(70,150,80); WAT=(50,140,200)
def river(f,T):
    """vista aérea: dos orillas, río y la isla"""
    cv2.rectangle(f,(0,560),(W,1390),WAT,-1)
    for i in range(6):
        pts=np.array([[x,int(720+i*95+9*math.sin(x/70+T*2+i*1.7))] for x in range(-20,1121,20)],np.int32); cv2.polylines(f,[pts],False,(90,175,225),5,cv2.LINE_AA)
    top=[[0,560]]+[[x,int(690+22*math.sin(x/150))] for x in range(0,1101,30)]+[[W,560]]
    bot=[[0,1390]]+[[x,int(1250+22*math.sin(x/170+1))] for x in range(0,1101,30)]+[[W,1390]]
    cv2.fillPoly(f,[np.array(top,np.int32)],(120,170,90),cv2.LINE_AA); cv2.fillPoly(f,[np.array(bot,np.int32)],(175,160,85),cv2.LINE_AA)
def isl(f,cx,cy,w,h):
    cv2.ellipse(f,(cx,cy),(w+14,h+12),-4,0,360,(225,205,150),-1,cv2.LINE_AA); cv2.ellipse(f,(cx,cy),(w,h),-4,0,360,GR,-1,cv2.LINE_AA)
def flag(f,e,cx,base,s,T,lift=1):
    cv2.line(f,(cx,base),(cx,int(base-s*1.7)),(240,240,240),12,cv2.LINE_AA); put(f,e,cx+s*.53,base-s*(.45+.85*lift)+5*math.sin(T*5),s)
def draw(f,sc,u,p,T):
    if sc=="hook":
        river(f,T); isl(f,540,985,360,105)
        for x in (290,760,850): put(f,"🌳",x,930,120)
        q=(u-1.5)/.9
        if q<.5: flag(f,"🇫🇷",480,980,200,T,1-ease(max(0,q)*2)*.8)
        else: flag(f,"🇪🇸",480,980,200,T,.2+.8*ease((q-.5)*2))
        return [(540,290,"CAMBIA",150,Y),(540,430,"DE PAÍS",150,Y)]
    if sc=="half":
        im=Image.fromarray(f); d=ImageDraw.Draw(im); k=int(min(12,u/.27))
        M="FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC ENE".split(); L=[]
        for i in range(12):
            x=90+(i%3)*310; y=600+(i//3)*195; on=i<k
            d.rounded_rectangle([x,y,x+280,y+165],30,fill=((195,50,45) if i<6 else (40,80,190)) if on else (50,60,90),outline=WHITE,width=5)
            L.append((x+140,y+82,M[i],76,WHITE if on else (130,140,170)))
        f[:]=np.asarray(im)
        return [(540,250,"6 MESES ESPAÑA",100,(255,130,110)),(540,390,"6 MESES FRANCIA",100,(140,180,255))]+L
    if sc=="where":
        river(f,T); isl(f,540,985,230,62); q=8*math.sin(T*5); put(f,"📍",540,880+q,150)
        return [(540,290,"ISLA DE LOS",110,Y),(540,420,"FAISANES",150,Y),(300,625,"HENDAYA",62,WHITE),(800,625,"Francia",54,(190,215,255)),(300,1330,"IRÚN",62,WHITE),(800,1330,"España",54,(255,200,180))]
    if sc=="peace":
        put(f,"🇪🇸",250,790,270*ease(u/.4)+8); put(f,"🇫🇷",830,790,270*ease(u/.4)+8); put(f,"🤝",540,1030+10*math.sin(T*3),290); put(f,"📜",540,700,170)
        return [(540,290,"1659",190,Y),(540,430,"la Paz de los Pirineos",70,WHITE)]
    if sc=="empty":
        isl(f,540,1000,400,120)
        for x in (230,400,700,850): put(f,"🌳",x,930,150)
        cv2.arrowedLine(f,(540,1200),(150,1200),WHITE,9,cv2.LINE_AA,tipLength=.06); cv2.arrowedLine(f,(540,1200),(930,1200),WHITE,9,cv2.LINE_AA,tipLength=.06)
        if u>2.4:
            put(f,"🦃",550,930,200); k=ease((u-2.7)/.3)
            cv2.line(f,(450,830),(int(450+200*k),int(830+200*k)),(255,60,60),22,cv2.LINE_AA); cv2.line(f,(650,830),(int(650-200*k),int(830+200*k)),(255,60,60),22,cv2.LINE_AA)
        return [(540,290,"0 HABITANTES",115,Y)]+([(540,420,"0 FAISANES",125,Y)] if u>2.4 else [])+[(540,1275,"unos 200 m",72,WHITE)]
    put(f,"🗺️",540,880+14*math.sin(T*2.4),560)
    return [(540,290,"¿CONOCES OTRA",105,Y),(540,430,"MÁS RARA?",140,Y)]
run("short-isla","isla_v.wav",[
("El uno de febrero, esta isla francesa pasará a ser española.","hook"),
("Y en agosto, volverá a ser francesa: cambia de país cada seis meses.","half"),
("Es la isla de los Faisanes, en el río Bidasoa, entre Irún y Hendaya.","where"),
("Aquí firmaron la paz España y Francia en 1659, y hoy la comparten.","peace"),
("Mide unos doscientos metros, no vive nadie, y tampoco hay faisanes.","empty"),
("¿Conoces otra frontera así de rara? Cuéntamela, y suscríbete si te gustan los mapas.","end")],draw,(20,70,90),(6,20,36),33,cuts=[3.32,7.43,11.65,16.66,20.71])
