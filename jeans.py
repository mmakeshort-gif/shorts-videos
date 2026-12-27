from engine2 import *
DN=(58,96,150); D2=(36,62,104); ST=(236,178,74); GO=(226,188,92)
def stitch(f,pts):
    for a,b in zip(pts,pts[1:]):
        L=math.dist(a,b); n=max(1,int(L/34))
        for i in range(n):
            p=lambda t:(int(a[0]+(b[0]-a[0])*t),int(a[1]+(b[1]-a[1])*t))
            cv2.line(f,p(i/n),p((i+.6)/n),ST,7,cv2.LINE_AA)
def jeans(f,z=1,glow=0):
    cv2.rectangle(f,(120,620),(960,1330),DN,-1)
    for x in range(-700,1100,26): cv2.line(f,(max(120,x),620 if x>=120 else 620+120-x),(min(960,x+710),1330 if x+710<=960 else 1330-(x+710-960)),(66,106,162),3,cv2.LINE_AA) if x+710>120 and x<960 else None
    cv2.rectangle(f,(120,620),(960,710),D2,-1); stitch(f,[(130,640),(950,640)]); stitch(f,[(130,690),(950,690)])
    cv2.circle(f,(230,665),32,(184,120,70),-1,cv2.LINE_AA)
    stitch(f,[(200,710),(260,930),(480,1060),(760,1100),(960,1105)])
    pk=[(560,730),(840,730),(832,990),(568,990)]
    cv2.fillPoly(f,[np.array(pk)],(74,116,176),cv2.LINE_AA)
    stitch(f,pk[0:1]+[pk[3],pk[2],pk[1]]); stitch(f,[(560,752),(840,752)])
    for x,y in ((562,734),(838,734)): cv2.circle(f,(x,y),17,(190,120,72),-1,cv2.LINE_AA)
    if glow>0: cv2.ellipse(f,(700,860),(int(210+14*math.sin(glow*7)),185),0,0,360,Y,9,cv2.LINE_AA)
def watch(f,cx,cy,r,T):
    cx,cy,r=int(cx),int(cy),int(r)
    if r<8: return
    cv2.circle(f,(cx,cy-r-int(r*.22)),int(r*.22),GO,max(3,r//10),cv2.LINE_AA)
    cv2.circle(f,(cx,cy),r,GO,-1,cv2.LINE_AA); cv2.circle(f,(cx,cy),int(r*.82),(250,246,232),-1,cv2.LINE_AA)
    for k in range(12):
        a=k*math.pi/6; cv2.line(f,(int(cx+r*.66*math.cos(a)),int(cy+r*.66*math.sin(a))),(int(cx+r*.76*math.cos(a)),int(cy+r*.76*math.sin(a))),(40,40,40),max(2,r//30),cv2.LINE_AA)
    for a,l,w in ((T*2-1.57,.62,r//26),(T*.3+.5,.42,r//16)): cv2.line(f,(cx,cy),(int(cx+r*l*math.cos(a)),int(cy+r*l*math.sin(a))),(40,40,40),max(2,w),cv2.LINE_AA)
def coin(f,x,y):
    cv2.circle(f,(int(x),int(y)),56,(214,170,70),-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),38,(240,204,110),6,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    if sc=="hook":
        jeans(f,glow=u if u>.4 else 0)
        return [(540,290,"¿PARA QUÉ",125,Y),(540,430,"SIRVE?",150,Y)]
    if sc=="coins":
        jeans(f)
        for i,x in enumerate((620,700,780)): coin(f,x,520+260*ease((u-i*.15)/.4)-200*ease((u-.9)/.3)*(i-1)**2)
        if u>.6:
            for a,b in (((580,720),(820,960)),((820,720),(580,960))): cv2.line(f,a,b,(235,60,60),42,cv2.LINE_AA)
        return [(540,290,"NO ERA PARA",105,Y),(540,420,"MONEDAS",135,Y)]
    if sc=="clock":
        watch(f,540,920,300*ease(u/.5),T*3)
        return [(540,290,"SIGLO XIX",135,Y),(540,420,"relojes de bolsillo",64,WHITE)]
    if sc=="safe":
        k=ease(u/1.1); jeans(f); watch(f,700,520+350*k,105,T*2)
        return [(540,290,"PROTEGIDO",125,Y),(540,420,"de los golpes",64,WHITE)]
    if sc=="year":
        jeans(f,glow=u); n=int(1800+79*ease(p*1.4))
        return [(540,310,str(n),220,Y),(540,470,"ya estaba ahí",64,WHITE)]
    jeans(f,glow=u); watch(f,300,1150,90,T*2)
    return [(540,290,"¿TÚ QUÉ",135,Y),(540,430,"GUARDAS AHÍ?",105,Y)]
run("Short Bolsillo","jeans_v.wav",[
("¿Para qué sirve el bolsillo diminuto de tus vaqueros?","hook"),
("No se hizo para las monedas.","coins"),
("En el siglo XIX, muchos hombres llevaban reloj de bolsillo.","clock"),
("Y ese hueco lo protegía de los golpes.","safe"),
("Ya estaba en los vaqueros más antiguos que conserva Levi's, de 1879.","year"),
("¿Tú qué guardas ahí? Cuéntamelo en los comentarios.","end")],draw,(120,62,30),(34,16,8),8,cuts=[2.5,4.1,7.6,9.85,14.55])
