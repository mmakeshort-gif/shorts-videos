from engine2 import *
from emo import put
def sea(f,T,y=1060):
    for i in range(4):
        pts=np.array([[x,int(y+i*70+26*math.sin(x/110+T*3+i))] for x in range(0,1111,30)],np.int32)
        cv2.polylines(f,[pts],False,(60,190,210),30,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    b=14*math.sin(T*2.4)
    if sc=="plates":
        put(f,"🚪",540,860,560); t=(u*1.1)%1.1
        for i,(sx,ex) in enumerate(((-80,430),(1160,660))):
            q=min(1,max(0,(t-i*.15)/.45)); x=sx+(ex-sx)*q; y=1000-260*math.sin(q*math.pi/1.6)
            if q<1:
                cv2.circle(f,(int(x),int(y)),85,(245,245,245),-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),55,(120,170,230),8,cv2.LINE_AA)
            else:
                for a in range(6):
                    an=a*1.05+i; r=60+260*(t-i*.15-.45); px,py=ex+r*math.cos(an),y+r*math.sin(an)
                    tri=np.array([[px,py-34],[px+34,py+24],[px-30,py+20]],np.int32); cv2.fillPoly(f,[tri],(245,245,245),cv2.LINE_AA)
        put(f,"🇩🇰",880,600,190)
        return [(540,290,"ROMPEN PLATOS",105,Y),(540,420,"EN TU PUERTA",112,Y)]
    if sc=="chair":
        c=(190,120,60)
        cv2.rectangle(f,(230,960),(520,1000),c,-1); cv2.rectangle(f,(230,700),(270,1200),c,-1); cv2.rectangle(f,(480,1000),(520,1200),c,-1)
        cv2.line(f,(100,1204),(980,1204),(180,190,220),8)
        q=min(1,max(0,(u-.5)/1.1)); x=380+400*q; y=830+240*q-420*q*(1-q)
        put(f,"🥳",x,y,250,-25*math.sin(q*math.pi))
        put(f,"🇩🇰",880,600,190); return [(540,290,"SALTAN AL",125,Y),(540,430,"AÑO NUEVO",135,Y)]
    if sc=="waves":
        sea(f,T); put(f,"🏃",540,880-150*abs(math.sin(T*4)),330); put(f,"🇧🇷",880,600,190)
        return [(540,290,"7 OLAS",170,Y),(540,420,"una por cada deseo",64,WHITE)]
    if sc=="case":
        x=1000-820*min(1,p*1.05); put(f,"🧳",x+130,1000+b,330); put(f,"🚶",x-90 if x>150 else x-60,960,400)
        put(f,"🇨🇴",880,600,190); put(f,"✈️",300,640,170)
        return [(540,290,"MALETA",150,Y),(540,430,"VACÍA",160,Y)]
    if sc=="bell":
        put(f,"🔔",540,900,520,18*math.sin(T*6)); put(f,"🇯🇵",880,600,190)
        return [(540,290,"108",200,Y),(540,430,"campanadas",80,WHITE)]
    for e,x,y in (("🍽️",300,740),("🪑",780,740),("🌊",300,1090),("🧳",780,1090),("🔔",540,915)): put(f,e,x,y+b,230)
    return [(540,290,"¿CUÁL HARÍAS",115,Y),(540,430,"TÚ?",150,Y)]
run("short-tradiciones","trad_v.wav",[
("En Dinamarca reciben el año rompiendo platos en la puerta de sus amigos.","plates"),
("Y a medianoche saltan desde una silla para entrar en el año nuevo.","chair"),
("En Brasil saltan siete olas en el mar.","waves"),
("En Colombia salen a pasear con una maleta vacía, para viajar mucho.","case"),
("Y en Japón, los templos hacen sonar la campana 108 veces.","bell"),
("¿Cuál harías tú esta noche? Cuéntamelo y suscríbete.","end")],draw,(120,30,60),(30,8,30),29,cuts=[3.68,6.98,9.2,12.9,16.6])
