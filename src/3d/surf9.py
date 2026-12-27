# ================================================================ наземные постройки CSS (проба 9)
zy_,zt_,z_s=zy,globals().get('zt',None),z; AREAS9=[]
# ---------- центр посетителей на поле у дороги
DX9,DY9=-144.0,24.5; zy=L9.VC[2]; XF.append(Matrix.Translation((DX9,DY9,0))); exec(open('visit9.py').read()); exec(open('visit19.py').read()); XF.pop()
AREAS9+=[*AR19,[-632+DX9,94+DY9,zy+.15,-604+DX9,109+DY9,'П — Зал и выставка'],[-745,80,-3.75,-722,104,'Стоянка центра посетителей']]
G='yard'; box(-745,80,-5.2,-722,103.2,-3.70,'asphalt',solid=True); [box(-744.4+k*2.7,80.3,-3.696,-744.28+k*2.7,85.4,-3.688,'white') for k in range(9)]; [box(-744.4+k*2.7,92.6,-3.696,-744.28+k*2.7,97.8,-3.688,'white') for k in range(9)]; [lamp_post(x,y,-3.7,r) for x,y,r in ((-744.6,89,0),(-722.4,89,180),(-746.5,112,-90))]
exec(open('perim19.py').read())
# ---------- машины
def truck(x,y,z,rot,c,kind):                                # грузовая машина, перед +y
    with at(x,y,z,rot):
        box(-1.05,-3.2,.55,1.05,3.2,.80,'darksteel',.02); box(-1.15,1.25,.70,1.15,3.25,2.55,c,.12,seg=3); poly([(-1.02,3.262,1.55),(1.02,3.262,1.55),(1.02,3.262,2.35),(-1.02,3.262,2.35)][::-1],'black'); [box(s_*1.151-.004,1.7,1.55,s_*1.151+.004,2.9,2.3,'black') for s_ in (-1,1)]; [box(s_*.75-.2,3.25,.85,s_*.75+.2,3.29,1.05,'glow_neutral',.01) for s_ in (-1,1)]; box(-1.1,3.2,.5,1.1,3.4,.8,'black',.03)
        for yy in (2.2,-1.1,-2.3): [(cyl(s_*1.0-.16,yy,.50,.50,.32,'rubber',26,'X',bev=.04),cyl(s_*1.0-.17,yy,.50,.27,.34,'steel',20,'X')) for s_ in (-1,1)]
        box(-.35,2.0,2.55,.35,2.2,2.70,'glow_amber' if kind!='fire' else 'flagblue',.02)
        if kind=='plough': box(-1.2,-3.2,.85,1.2,1.0,1.95,'consgrey',.04); box(-1.1,-3.1,1.95,1.1,.9,1.98,'soil'); box(-1.7,3.7,.12,1.7,3.85,1.10,'yellow',.05); [box(s_*.6-.06,3.2,.4,s_*.6+.06,3.75,.6,'darksteel') for s_ in (-1,1)]
        elif kind=='fire': box(-1.18,-3.25,.85,1.18,1.1,2.65,c,.05); [[box(s_*1.182-.006,-3.0+i*1.35,1.05,s_*1.182+.006,-1.8+i*1.35,2.35,'alu') for i in range(3)] for s_ in (-1,1)]; [box(s_*1.19-.004,-3.2,.90,s_*1.19+.004,3.2,.99,'white') for s_ in (-1,1)]; [rod((s_*.3,-3.0,2.78),(s_*.3,1.0,2.78),.03,'alu',8) for s_ in (-1,1)]; [rod((-.3,-2.8+i*.35,2.78),(.3,-2.8+i*.35,2.78),.018,'alu',6) for i in range(11)]
        else: box(-1.15,-3.2,.85,1.15,1.1,2.75,'creamtop',.05); sign(-1.16,-1.0,1.9,1.6,.55,270,'carlogo'); sign(1.16,-1.0,1.9,1.6,.55,90,'carlogo')
# ---------- гараж и мастерская дорожной службы
G='garage'; gz=L9.GH[2]; X0,X1,Y0,Y1=-769.0,-751.0,45.5,60.5; H9=5.0
box(X0-.3,Y0-.3,gz-1.0,X1+.3,Y1+.3,gz-.012,'concrete',solid=True); box(X0,Y0,gz-.012,X1,Y1,gz,'floorc',solid=True); box(-751,43.4,gz-1.4,-737.6,61.4,gz-.03,'asphalt',solid=True)
wall('y',X0,Y0,Y1,gz,gz+H9,'concrete','cream'); wall('x',Y0,X0,X1,gz,gz+H9,'concrete','cream',[(-765,-761,gz+3.6,gz+2.2)]); wall('x',Y1,X0,X1,gz,gz+H9,'cream','concrete',[(-765,-761,gz+3.6,gz+2.2)]); wall('y',X1,Y0,Y1,gz,gz+H9,'cream','concrete',[(Y0+.7+k*4.85,Y0+4.6+k*4.85,gz+3.8) for k in range(2)]+[(Y0+10.4,Y0+13.2,gz+3.8),(Y0+13.6,Y0+14.6,gz+2.1)])
[box(-765,y-.01,gz+2.2,-761,y+.01,gz+3.6,'glass',solid=True) for y in (Y0,Y1)]; box(X0-.8,Y0-.8,gz+H9,X1+1.6,Y1+.8,gz+H9+.35,'concrete',.03,solid=True); box(X0-.85,Y0-.85,gz+H9+.35,X1+1.65,Y1+.85,gz+H9+.45,'darksteel',.02)
larch('y',X0-.15,Y0-.15,Y1+.15,gz,gz+H9,-1); larch('x',Y0-.15,X0-.15,-765.1,gz,gz+H9,-1); larch('x',Y0-.15,-760.9,X1+.15,gz,gz+H9,-1); larch('x',Y1+.15,X0-.15,-765.1,gz,gz+H9,1); larch('x',Y1+.15,-760.9,X1+.15,gz,gz+H9,1)
for a,b in ((Y0+.7,Y0+4.6),(Y0+5.55,Y0+9.45),(Y0+10.4,Y0+13.2)):                                      # ворота подняты: полотно под потолком
    [box(X1-.6-i*.62,a+.02,gz+3.95,X1-.04-i*.62,b-.02,gz+4.01,'consgrey',.01) for i in range(6)]; [box(X1-4.4,v-.03,gz+3.86,X1-.15,v+.03,gz+3.94,'galv') for v in (a,b)]
frame('y',X1,Y0+13.6,Y0+14.6,gz,gz+2.1,'steelpaint'); door('gar','y',X1,Y0+13.6,Y0+14.6,gz,2.1,'steel',-1,'a',txt='Гараж дорожной службы')
truck(-755.6,48.2,gz,-90,'yellow','plough'); truck(-755.6,53.0,gz,-90,'red','fire'); truck(-755.6,57.3,gz,-90,'carpaint','van')
[lab_table(-768.4,47.6+i*2.7,gz,2.5,90,1) for i in range(3)]; shelf(-768.8,56.0,gz,90,3.0,2.3,.5,.3,'steelpaint'); lockers(-764.5,60.33,gz,0,8); [(cyl(-760.6+i*.62,59.9,gz,.28,.88,('pipeblue','consgrey','pipered')[i%3],24,bev=.02)) for i in range(4)]; [[cyl(-766.6+i*.75-.0,45.98,gz+.02+j*.26,.36,.25,'rubber',24,bev=.03) for j in range(4)] for i in range(4)]; box(-762.5,45.75,gz,-760.9,46.4,gz+1.2,'red',.02)
[lamptube(x,y,gz+H9-.05,1.5,'x',1.5,9,'neutral',False) for x in (-765.5,-760,-755) for y in (48.2,53.0,57.8)]; sign(X1+.17,53,gz+4.45,7.5,.48,90,'garage',.5); AREAS9.append([X0,Y0,gz,X1,Y1,'Гараж: снегоуборка, спасатели, хозяйство']); [lamp_post(x,y,gz-.03,r) for x,y,r in ((-738.4,45,90),(-738.4,60.6,-90))]
# ---------- трансформаторные подстанции — два независимых ввода 16 кВ
def tp(x,y,z,no):
    global G; G='tp%d'%no; box(x-2.6,y-1.7,z-.8,x+2.6,y+1.7,z+.12,'concrete',.02,solid=True); box(x-2.5,y-1.6,z+.12,x+2.5,y+1.6,z+2.7,'consgrey',.03,solid=True); box(x-2.75,y-1.85,z+2.7,x+2.75,y+1.85,z+2.86,'concrete',.03,solid=True); s_=-1
    for u in (-1.5,-.3): [box(x+u-.52+q*.56,y-1.63,z+.22,x+u-.02+q*.56,y-1.60,z+2.3,'steelpaint',.006) for q in (0,1)]; box(x+u-.05,y-1.66,z+1.15,x+u+.05,y-1.63,z+1.3,'steel')
    [box(x+1.0,y-1.64,z+.5+j*.12,x+2.2,y-1.60,z+.56+j*.12,'darksteel') for j in range(14)]; sign(x-.9,y-1.65,z+2.48,2.4,.2,0,'tp%d'%no,.3); sign(x-1.5,y-1.665,z+1.75,.34,.30,0,'volt',.3); sign(x-.3,y-1.665,z+1.75,.34,.30,0,'volt',.3)
tp(-666.8,72.4,zy_,1); tp(106.8,82.6,ZT-.15,2)
# ---------- радиотелескоп, мачта
exec(open('tele9.py').read())
def fence9(P,z,gate=None):
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        L_=math.dist((xa,ya),(xb,yb)); n=max(1,int(L_/2.4)); dx,dy=(xb-xa)/L_,(yb-ya)/L_
        for i in range(n+1): x,y=xa+(xb-xa)*i/n,ya+(yb-ya)*i/n; h=float(HI((y,x))); rod((x,y,h-.3),(x,y,h+1.5),.03,'steelpaint',8)
        for i in range(n):
            q=[(xa+(xb-xa)*k/n,ya+(yb-ya)*k/n) for k in (i,i+1)]; h=[float(HI((v[1],v[0]))) for v in q]; [rod((*q[0],h[0]+u),(*q[1],h[1]+u),.014,'galv',6) for u in (.25,.55,.85,1.15,1.45)]
            xx=sorted((q[0][0],q[1][0])); yy=sorted((q[0][1],q[1][1])); TCOL9.append([xx[0]-.04,yy[0]-.04,min(h)-.2,xx[1]+.04,yy[1]+.04,min(h)+1.5])
TCOL9=[]; G='fence'; fence9([(281,-39),(281,-44.5),(299.5,-44.5),(299.5,-25.5),(281,-25.5),(281,-35)],109.4); fence9([(34,114.3),(31.3,114.3),(31.3,121.7),(38.7,121.7),(38.7,114.3),(36,114.3)],117.7)
G='tele'; box(292.5,-43.5,109.0,297.5,-40.3,112.2,'consgrey',.03,solid=True); box(292.2,-43.8,112.2,297.8,-40.0,112.35,'concrete',.02); box(294.4,-40.3,109.4,295.4,-40.26,111.5,'steelpaint',.01); sign(295,-40.24,111.85,2.6,.24,180,'telesign',.3)
# ---------- вертолётная площадка
G='heli'; hx,hy,hz_=162.0,33.0,106.55; cyl(hx,hy,hz_-.9,13,.92,'concrete',72,solid=True)
[poly([(hx+r_*math.cos(a+d_),hy+r_*math.sin(a+d_),hz_+.032) for r_,d_ in ((11.6,0),(11.6,.0873),(11.1,.0873),(11.1,0))],'yellow') for a in [k*.0873 for k in range(72)]]; box(hx-3.2,hy-3.6,hz_+.02,hx-2.3,hy+3.6,hz_+.034,'white'); box(hx+2.3,hy-3.6,hz_+.02,hx+3.2,hy+3.6,hz_+.034,'white'); box(hx-2.3,hy-.45,hz_+.02,hx+2.3,hy+.45,hz_+.034,'white'); [cyl(hx+12.4*math.cos(a),hy+12.4*math.sin(a),hz_,.09,.2,'glow_green',12) for a in [k*math.pi/8 for k in range(16)]]
rod((hx+12.5,hy+10,hz_-1),(hx+12.5,hy+10,hz_+6),.05,'white',10); cyl(hx+12.5,hy+10,hz_+5.6,.28,1.6,'pipered',16,'X',r2=.14)
AREAS9+=[[149,20,hz_,175,46,'Вертолётная площадка (спасатели)'],[280,-45,109.4,300,-25,'Радиотелескоп 18 м'],[31,114,117.7,39,122,'Мачта УКВ-связи 36 м']]
TCOL=TCOL9; zy=zy_; z=z_s; zt=ZT-.15
