from engine2 import *
from emo import put
RED=(255,90,90)
def box(f,x0,y0,x1,y1,fill,line=WHITE):
    im=Image.fromarray(f); ImageDraw.Draw(im).rounded_rectangle([x0,y0,x1,y1],45,fill=fill,outline=line,width=7); f[:]=np.asarray(im)
def sea(f,T,y=1010):
    for i in range(4):
        pts=np.array([[x,int(y+i*75+20*math.sin(x/110+T*2+i))] for x in range(0,1111,30)],np.int32)
        cv2.polylines(f,[pts],False,(60,190,210),26,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    b=14*math.sin(T*2.4)
    if sc=="hook":
        k=ease((u-.2)/.5)
        box(f,70,600,520,1180,(150,45,50)); box(f,560,600,1010,1180,(20,125,120))
        put(f,"🇪🇸",295,770,220); put(f,"🎆",785,770,240*k+10*math.sin(T*6))
        return [(540,290,"¿YA ES",120,Y),(540,430,"2027?",190,Y),(295,980,"11:00",105,WHITE),(295,1090,"31 dic",70,WHITE),(785,980,"00:00",105,WHITE),(785,1090,"1 ene",70,WHITE)]
    if sc=="kiri":
        sea(f,T); put(f,"🏝️",540,850+b,430*ease(u/.4)); put(f,"🇰🇮",850,620,190)
        return [(540,290,"KIRIBATI",160,Y),(540,420,"isla Kiritimati",70,WHITE)]
    if sc=="split":
        g=45*ease((u-.4)/.6)
        box(f,70,620,int(530-g/2),1170,(60,60,130)); box(f,int(550+g/2),620,1010,1170,(200,120,30))
        put(f,"🏝️",285,810,230); put(f,"🏝️",795,810,230)
        for y in range(570,1220,60): cv2.line(f,(540,y),(540,y+32),RED,12,cv2.LINE_AA)
        return [(540,290,"UN PAÍS,",130,Y),(540,430,"DOS DÍAS",140,Y),(285,1060,"HOY",100,WHITE),(795,1060,"AYER",100,WHITE)]
    if sc=="skip":
        for i,x in enumerate((195,540,885)):
            box(f,x-155,700,x+155,1060,(245,245,245),(200,60,60)); cv2.rectangle(f,(x-148,745),(x+148,790),(210,50,60),-1)
        q=ease((u-1.6)/.4)
        if q>0:
            cv2.line(f,(410,810),(int(410+260*q),int(810+230*q)),(230,40,50),24,cv2.LINE_AA); cv2.line(f,(670,810),(int(670-260*q),int(810+230*q)),(230,40,50),24,cv2.LINE_AA)
        return [(540,290,"UN DÍA",140,Y),(540,430,"BORRADO",150,Y),(195,890,"30",130,WHITE),(540,890,"31",130,WHITE),(885,890,"1",130,WHITE),(195,1000,"dic",60,WHITE),(540,1000,"dic",60,WHITE),(885,1000,"ene",60,WHITE),(540,1160,"solo en sus islas del este",56,WHITE)]
    if sc=="samoa":
        put(f,"🇰🇮",250,760,260); put(f,"🇦🇸",830,760,260)
        cv2.arrowedLine(f,(410,760),(int(410+260*ease(u/.8)),760),WHITE,16,cv2.LINE_AA,tipLength=.25)
        put(f,"🥳",250,1010+b,190); put(f,"😴",830,1010-b,190)
        return [(540,290,"25 HORAS",150,Y),(540,430,"DESPUÉS",140,Y),(830,1170,"Samoa Americana",50,WHITE),(250,1170,"Kiribati",50,WHITE)]
    put(f,"🌍",540,870+b,520)
    return [(540,290,"¿DESDE DÓNDE",105,Y),(540,430,"LO CELEBRAS?",112,Y)]
run("short-kiribati","kiri_v.wav",[
("Cuando en España son las once de la mañana del día 31, en este país ya es 2027.","hook"),
("Es Kiribati, un país de islas en mitad del Pacífico.","kiri"),
("Hasta 1995 vivía partido en dos días distintos.","split"),
("Así que cambió su calendario, y sus islas del este se saltaron un día entero.","skip"),
("En cambio, Samoa Americana será de los últimos: lo celebra 25 horas más tarde.","samoa"),
("¿Desde dónde lo celebras tú? Cuéntamelo y suscríbete.","end")],draw,(20,60,130),(6,16,48),23,cuts=[5.2,8.6,12.43,16.67,21.59])
