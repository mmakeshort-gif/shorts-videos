from engine2 import *
def face(f,cx,cy,r,open_,col=(255,204,70)):
    cx,cy,r=int(cx),int(cy),int(r)
    if r<6: return
    cv2.circle(f,(cx,cy),r,col,-1,cv2.LINE_AA)
    for s in (-1,1):
        x=cx+int(s*r*.38); y=cy-int(r*.22)
        if open_>.4: cv2.ellipse(f,(x,y),(int(r*.17),int(r*.1)),0,20,160,(80,50,20),max(3,r//18),cv2.LINE_AA)
        else: cv2.circle(f,(x,y),max(2,int(r*.1)),(80,50,20),-1,cv2.LINE_AA)
    cv2.ellipse(f,(cx,cy+int(r*.36)),(int(r*(.16+.13*open_)),int(r*(.05+.4*open_))),0,0,360,(110,40,40),-1,cv2.LINE_AA)
def yawn(t): return max(0,math.sin(t*2.6))
def arrow(f,a,b): cv2.arrowedLine(f,a,b,(255,255,255),14,cv2.LINE_AA,tipLength=.3)
def draw(f,sc,u,p,T):
    if sc=="hook":
        face(f,540,900,270*ease(u/.4),ease((u-.5)/.7))
        return [(540,290,"¿BOSTEZAS",125,Y),(540,430,"AL VERLO?",135,Y)]
    if sc=="others":
        face(f,540,700,150,yawn(u)); face(f,300,1080,140,yawn(u-.8),(150,110,85)); face(f,780,1080,140,yawn(u-1.6),(220,185,140))
        return [(540,290,"CONTAGIOSO",120,Y),(540,420,"chimpancés y perros",60,WHITE)]
    if sc=="mirror":
        face(f,270,900,170,yawn(u)); face(f,810,900,170,yawn(u-.7)); arrow(f,(470,900),(610,900))
        cv2.line(f,(540,640),(540,780),(170,220,255),10,cv2.LINE_AA); cv2.line(f,(540,1020),(540,1160),(170,220,255),10,cv2.LINE_AA)
        return [(540,290,"NEURONAS",130,Y),(540,420,"ESPEJO",140,Y)]
    if sc=="close":
        for i,(x,y) in enumerate(((380,850),(700,850),(540,1100))): face(f,x,y,130,yawn(u-i*.6))
        cv2.circle(f,(540,640),38,(240,70,100),-1,cv2.LINE_AA)
        return [(540,290,"MÁS ENTRE",120,Y),(540,420,"LOS CERCANOS",105,Y),(540,510,"según algunos estudios",54,WHITE)]
    if sc=="doubt":
        im=Image.fromarray(f); ImageDraw.Draw(im).text((540,900+20*math.sin(T*3)),"?",font=font(560),fill=Y,anchor="mm",stroke_width=10,stroke_fill=(0,0,0)); f[:]=np.asarray(im)
        return [(540,290,"AÚN SIN",135,Y),(540,420,"RESPUESTA CLARA",88,Y)]
    face(f,540,900,270,yawn(u+.3))
    return [(540,290,"¿Y TÚ?",160,Y),(540,430,"Cuéntamelo",70,WHITE)]
run("Short Bostezo","bostezo_v.wav",[
("¿Alguna vez has bostezado solo por ver a otro bostezar?","hook"),
("Se llama bostezo contagioso, y también les pasa a los chimpancés y a los perros.","others"),
("Una explicación son las neuronas espejo, que imitan en tu cerebro lo que ves.","mirror"),
("Algunos estudios dicen que se contagia más entre personas cercanas.","close"),
("Pero la ciencia aún no lo tiene del todo claro.","doubt"),
("¿Ya te han entrado ganas? Cuéntamelo.","end")],draw,(70,48,120),(20,14,44),17,cuts=[2.65,7.15,11.0,14.6,17.05])
