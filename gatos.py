from engine2 import *
OR=(240,150,50); OD=(196,105,30); GR=(130,136,150)
def cat(f,cx,cy,k,col=OR,stripe=OD,patch=False):
    P=lambda x,y:(int(cx+x*k),int(cy+y*k))
    for s in (-1,1):
        cv2.fillPoly(f,[np.array([P(s*180,-60),P(s*170,-260),P(s*40,-160)])],col,cv2.LINE_AA)
        cv2.fillPoly(f,[np.array([P(s*155,-90),P(s*150,-210),P(s*75,-150)])],(250,190,180),cv2.LINE_AA)
    cv2.ellipse(f,P(0,0),(int(200*k),int(175*k)),0,0,360,col,-1,cv2.LINE_AA)
    if patch:
        cv2.ellipse(f,P(-90,-60),(int(80*k),int(70*k)),20,0,360,(52,44,44),-1,cv2.LINE_AA)
        cv2.ellipse(f,P(80,70),(int(95*k),int(70*k)),0,0,360,(245,245,240),-1,cv2.LINE_AA)
    else:
        for x in (-45,0,45): cv2.line(f,P(x,-165),P(x*.8,-105),stripe,max(2,int(18*k)),cv2.LINE_AA)
    for s in (-1,1):
        cv2.circle(f,P(s*75,-20),int(30*k),(90,190,90),-1,cv2.LINE_AA); cv2.ellipse(f,P(s*75,-20),(int(8*k),int(26*k)),0,0,360,(20,20,20),-1,cv2.LINE_AA)
        for dy in (35,60,85): cv2.line(f,P(s*60,55),P(s*260,dy),(255,255,255),max(1,int(4*k)),cv2.LINE_AA)
    cv2.fillPoly(f,[np.array([P(-22,35),P(22,35),P(0,62)])],(230,110,120),cv2.LINE_AA)
def chrom(f,cx,cy,k,col,on=False):
    for a,b in ((-1,1),(1,1)):
        p1=(int(cx+a*70*k),int(cy-170*k)); p2=(int(cx-a*70*k),int(cy+170*k))
        cv2.line(f,p1,p2,col,max(2,int(62*k)),cv2.LINE_AA)
    if on: cv2.circle(f,(int(cx+42*k),int(cy+100*k)),int(34*k),OR,-1,cv2.LINE_AA)
def draw(f,sc,u,p,T):
    bob=10*math.sin(T*3)
    if sc=="hook":
        cat(f,540,860+bob,1.15*ease(u/.5)+.01)
        return [(540,290,"¿GATOS",150,Y),(540,450,"NARANJAS?",125,Y),(540,1220,"8 DE CADA 10 SON MACHOS",52,WHITE)]
    if sc=="gene":
        chrom(f,540,870,1.4,(150,170,255),u>.8)
        return [(540,290,"EL GEN",140,Y),(540,420,"está en el cromosoma X",60,WHITE)]
    if sc=="male":
        chrom(f,370,850,1.1,(150,170,255),True); chrom(f,720,890,.65,(120,200,170))
        if u>1.4: cat(f,540,1180,.55*ease((u-1.4)/.3)+.01)
        return [(540,290,"MACHOS: XY",115,Y),(540,420,"1 copia basta",64,WHITE)]
    if sc=="female":
        for x,d in ((330,.3),(750,1.1)): chrom(f,x,850,1.1,(150,170,255),u>d)
        if u>1.8: cat(f,540,1180,.55*ease((u-1.8)/.3)+.01,patch=False)
        return [(540,290,"HEMBRAS: XX",105,Y),(540,420,"necesitan 2 copias",64,WHITE)]
    if sc=="year":
        n=int(1900+125*ease(p*1.3))
        cat(f,540,980+bob,.8)
        return [(540,320,str(n),220,Y),(540,480,"misterio resuelto",64,WHITE)]
    cat(f,340,860+bob,.75); cat(f,760,900-bob,.65,patch=True)
    return [(540,290,"¿Y EL TUYO?",125,Y),(540,430,"Cuéntamelo",64,WHITE)]
run("Short Gatos","gatos_v.wav",[
("¿Sabías que la mayoría de los gatos naranjas son machos?","hook"),
("El gen del color naranja está en el cromosoma X.","gene"),
("Los machos solo tienen una X, así que con una copia ya salen naranjas.","male"),
("Las hembras tienen dos, y necesitan el gen en las dos.","female"),
("Y hasta 2025 no se supo cuál era ese cambio.","year"),
("¿Tienes un gato naranja? Cuéntamelo en los comentarios.","end")],draw,(38,64,110),(12,20,42),11,cuts=[2.75,5.5,9.7,12.85,16.05])
