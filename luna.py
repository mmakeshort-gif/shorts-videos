from engine2 import *
from emo import put
from agujero_astro import astro
def tag(l): return l+[(540,1690,"ESPACIO · CAPÍTULO 2",50,BLUE)]
def line(f,a,b,c,w): cv2.line(f,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),c,w,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    if sc=="hook":
        q=ease(u/3.2); put(f,"🌍",250,1060,330); x,y=560+290*q,900-210*q
        for k in range(1,5): cv2.circle(f,(int(x-k*52),int(y+k*37)),max(4,26-k*5),(120,120,160),-1,cv2.LINE_AA)
        put(f,"🌕",x,y,230)
        return tag([(540,290,"LA LUNA",150,Y),(540,430,"SE ESCAPA",140,Y),(540,1290,"3,8 cm al año",84,WHITE)])
    if sc=="nails":
        put(f,"💅",540,880+12*math.sin(T*3),430*ease(u/.35)+8)
        return tag([(540,290,"IGUAL QUE",120,Y),(540,420,"TUS UÑAS",140,Y)])
    if sc=="laser":
        cv2.ellipse(f,(540,1420),(760,210),0,180,360,(40,110,200),-1,cv2.LINE_AA)
        put(f,"🌕",740,690,330); a=(330,1180); b=(690,760)
        cv2.rectangle(f,(660,735),(722,790),(190,235,255),-1); cv2.rectangle(f,(660,735),(722,790),(255,255,255),5)
        put(f,"🔭",300,1180,210)
        if u>2.6:
            q=min(1,(u-2.6)/.5); line(f,a,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q),(90,255,120),14)
            r=min(1,max(0,(u-3.2)/.5)); c=(450,1190)
            if r>0: line(f,b,(b[0]+(c[0]-b[0])*r,b[1]+(c[1]-b[1])*r),(255,120,120),10)
        astro(f,905,640,110,215)
        return tag([(540,290,"HAY ESPEJOS",120,Y),(540,420,"EN LA LUNA",120,Y)])
    if sc=="tides":
        s=18*math.sin(T*2); cv2.ellipse(f,(360,930),(int(290+s),205),-18,0,360,(50,140,225),-1,cv2.LINE_AA)
        put(f,"🌍",360,930,330,rot=-T*25); q=ease((u-1.2)/1.8); put(f,"🌕",800+70*q,790-25*q,190)
        cv2.arrowedLine(f,(690,980),(int(700+230*q),int(980-70*q)),Y,18,cv2.LINE_AA,tipLength=.3)
        return tag([(540,290,"CULPA DE",120,Y),(540,420,"LAS MAREAS",130,Y)])
    if sc=="day":
        put(f,"🦕",330,960+10*math.sin(T*4),400); put(f,"☀️",800,760,230,rot=T*20)
        return tag([(540,290,"SU DÍA DURABA",100,Y),(540,420,"23 h 30 min",140,Y),(540,1290,"hace 70 millones de años",62,WHITE)])
    put(f,"🪐",540,1000,1) ; c=(540,880)
    cv2.circle(f,c,210,(55,110,230),-1,cv2.LINE_AA)
    for k,(dy,w) in enumerate(((-90,150),(-10,190),(80,165))): cv2.ellipse(f,(c[0],c[1]+dy),(w,16),0,0,360,(95,150,250),-1,cv2.LINE_AA)
    for k in range(9): put(f,"💎",120+k*105,560+((k*197+T*330)%760),76)
    return tag([(540,290,"MAÑANA:",130,Y),(540,420,"LLUVIA DE DIAMANTES",82,Y)])
if __name__=="__main__": run("short-luna","luna_v.wav",[
("La Luna se nos escapa: cada año se aleja casi cuatro centímetros.","hook"),
("Más o menos, lo que crecen tus uñas en ese tiempo.","nails"),
("Lo sabemos porque los astronautas dejaron allí espejos, y les disparamos láseres desde la Tierra.","laser"),
("La culpa es de las mareas: frenan la Tierra y empujan a la Luna.","tides"),
("Por eso los días se alargan. Con los dinosaurios, duraban media hora menos.","day"),
("¿La echarías de menos? Suscríbete: mañana, el planeta donde podrían llover diamantes.","end")],draw,(18,26,70),(4,4,18),52,cuts=[3.65,6.53,11.52,15.01,19.45])
