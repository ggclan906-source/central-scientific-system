# ================================================================ проба 22: шахты труб Т1 и Т2, лазы в служебные этажи, душевая 7.14а, трубы по ярусам (схема воды, листы 7 и 8)
SVH=HOLES; HOLES=[]
CW,HW,HR,FW,SW,GW='pipeblue','pipered','consgrey','pipered','darksteel','steelpaint'
def shell(x0,y0,z0,x1,y1,z1,w=.15,sides='wesn',m='concrete',fl=True,ce=True,ops={}):       # бетонная коробка; ops: сторона -> [(a,b,z0,z1)]
    if fl: box(x0-w,y0-w,z0-.3,x1+w,y1+w,z0,m,solid=True)
    if ce: box(x0-w,y0-w,z1,x1+w,y1+w,z1+.3,m,solid=True)
    def side(s,put,a0,a1):
        O=sorted(ops.get(s,[])); zs=sorted({z0,z1,*[q for o in O for q in o[2:]]})
        for za,zb in zip(zs,zs[1:]):
            p=a0
            for a,b,c,d in O:
                if c<=za+1e-6 and d>=zb-1e-6: a-p>1e-3 and put(p,a,za,zb); p=b
            a1-p>1e-3 and put(p,a1,za,zb)
    if 'w' in sides: side('w',lambda a,b,c,d: box(x0-w,a,c,x0,b,d,m,solid=True),y0-w,y1+w)
    if 'e' in sides: side('e',lambda a,b,c,d: box(x1,a,c,x1+w,b,d,m,solid=True),y0-w,y1+w)
    if 's' in sides: side('s',lambda a,b,c,d: box(a,y0-w,c,b,y0,d,m,solid=True),x0,x1)
    if 'n' in sides: side('n',lambda a,b,c,d: box(a,y1,c,b,y1+w,d,m,solid=True),x0,x1)
def vent22(x,y,z): box(x-.12,y-.05,z-.08,x+.12,y+.05,z+.08,'consgrey',.01)
def shaft(g,x0,y0,x1,y1,top,ops,LV,LAD_,PY,sk):           # LV — площадки; LAD_ — (x лестницы, сторона человека, выход x) на каждый пролёт
    global G; G=g; shell(x0,y0,0,x1,y1,top,ops=ops); yc=(y0+y1)/2+(.12 if PY<(y0+y1)/2 else -.12)
    for k,z in enumerate(LV[1:]):                          # решётчатые площадки, над лестницей люк
        lx,s,ex=LAD_[k]; hx0,hx1=sorted((lx+s*.10,lx+s*.98)); box(x0,y0,z-.09,x1,y0+.04,z-.02,'darksteel'); box(x0,y1-.04,z-.09,x1,y1,z-.02,'darksteel'); box(x0,y0,z-.03,x1,y1,z-.006,'gratem',solid=True)
        for p,q in (((hx0,yc-.38),(hx1,yc-.38)),((hx0,yc+.38),(hx1,yc+.38)),((hx0,yc-.38),(hx0,yc+.38)),((hx1,yc-.38),(hx1,yc+.38))): rod((*p,z+.01),(*q,z+.01),.018,'yellow',8)
    for k,(za,zb) in enumerate(zip(LV,LV[1:])):
        lx,s,ex=LAD_[k]; [rod((lx,yc+q,za),(lx,yc+q,zb+.95),.022,'yellow',12) for q in (-.23,.23)]; [rod((lx,yc-.23,za+.3+i*.3),(lx,yc+.23,za+.3+i*.3),.015,'steel',10) for i in range(int((zb-za)/.3))]
        LADD.append(dict(x=lx,y=yc,z0=za,z1=zb,bx=lx+s*.55,ex=ex))
    for z in LV: G=g; xm=(x0+x1)/2; box(xm-.3,y1-.07 if PY<yc else y0,z+2.15,xm+.3,y1 if PY<yc else y0+.07,z+2.27,'steelpaint',.01); box(xm-.27,y1-.075 if PY<yc else y0+.07,z+2.17,xm+.27,y1-.07 if PY<yc else y0+.075,z+2.25,'glow_neutral'); light(xm,yc,z+2.0,.9,4.2,'neutral',False)
    # трубы: x, радиус, материал, верх
    for i,(px,r,m,zt) in enumerate(sk):
        rod((px,PY,-.0),(px,PY,zt),r,m,20)
        for z in LV:
            if z+1.6<zt: valve(px,PY,z+1.15,r*1.15,'pipered' if m!='pipered' else 'yellow'); cyl(px,PY,z-.10,r+.035,.12,'darksteel',20)
            zc=z+.55; zc<zt and (cyl(px,PY,zc,r+.02,.05,'steel',20),box(px-.02,min(PY,y0 if PY<yc else y1),zc+.01,px+.02,max(PY,y0 if PY<yc else y1),zc+.04,'steel'))
    y_=y0 if PY<yc else y1; [box(x0,min(y_,y_+q),z+.52,x1,max(y_,y_+q),z+.60,'galv') for z in LV for q in ((.04,) if PY<yc else (-.04,))]
    G=g; box(x1-.5,y0+.02,.0,x1-.2,y0+.3,.02,'darksteel') if False else None; box((x0+x1)/2-.3,yc-.05,.002,(x0+x1)/2+.3,yc+.12,.010,'darksteel')      # трап
# ---------- Т1: дверь из галереи 0.4
LVT1=[0,3.0,6.3,9.82,12.8,15.82]; Tx0,Ty0,Tx1,Ty1=140.15,44.25,143.15,45.70
LT1=[(142.95,-1,141.6),(140.35,1,141.75),(142.95,-1,141.6),(142.95,-1,141.6),(142.95,-1,141.6)]
PT1=[(141.0,.032,CW,17.1),(141.22,.045,HW,17.1),(141.42,.028,HR,17.1),(141.68,.056,FW,17.1),(142.02,.085,SW,16.4),(142.34,.062,GW,16.4)]
shaft('qT1',Tx0,Ty0,Tx1,Ty1,18.0,{'w':[(44.65,45.65,0,2.1)],'n':[(140.5,142.8,9.82,11.15),(140.5,142.8,15.82,17.15)]},LVT1,LT1,44.40,PT1); G='qT1'
frame('y',140,44.65,45.65,0,2.1,'steelpaint'); door('sT1','y',140,44.65,45.65,0,2.1,'steel',-1,'a',txt='Т1 Шахта труб'); sign(139.82,44.32,1.55,.42,.28,270,'qТ1'); AREAS.append([Tx0,Ty0,0,Tx1,Ty1,'Т1 — Шахта труб, восток'])
for z in LVT1[1:]: AREAS.append([Tx0,Ty0,z,Tx1,Ty1,'Т1 — Шахта труб, восток'])
# ---------- Т2: проход из лифтового холла −3, вторая дверь из холла совета на −2
Ux0,Uy0,Ux1,Uy1=71.50,48.02,74.38,49.78; LVT2=[0,3.0,6.0,9.8,12.8,15.92]
LT2=[(71.75,1,73.6),(74.18,-1,72.7),(71.75,1,73.6),(74.18,-1,72.7),(71.75,1,73.6)]
LT2=[(71.75,1,73.5)]*5
PT2=[(71.9,.032,CW,17.0),(72.12,.045,HW,17.0),(72.32,.028,HR,17.0),(72.58,.056,FW,17.0),(72.92,.056,SW,16.6),(73.22,.032,CW,18.1),(73.48,.056,SW,18.1)]
shaft('qT2',Ux0,Uy0,Ux1,Uy1,18.1,{'e':[(48.33,49.33,0,2.1),(48.33,49.33,6.0,8.1),(48.2,49.6,9.8,11.12),(48.2,49.6,15.92,17.24)]},LVT2,LT2,49.62,PT2); G='qT2'
frame('y',74.55,48.33,49.33,6.0,8.1,'oak',.44); door('sT2b','y',74.62,48.33,49.33,6.0,2.1,'oak',1,'a',txt='Т2 Шахта труб'); sign(74.905,47.95,7.55,.42,.28,90,'qТ2')
[AREAS.append([Ux0,Uy0,z,Ux1,Uy1,'Т2 — Шахта труб, запад']) for z in LVT2]
G='c26t'; box(74.53,47.95,-.3,76.35,49.85,-.012,'concrete',solid=True); box(74.53,47.95,-.012,76.35,50.15,0,'epoxy',solid=True); box(74.53,47.95,2.7,76.35,49.85,3.0,'concrete',solid=True); wall('x',47.95,74.4,76.5,0,2.7,'concrete','concrete'); wall('y',76.35,47.95,49.85,0,2.7,'concrete','concrete')
frame('x',50,75.0,76.0,0,2.1,'steelpaint'); door('c26t','x',50,75.0,76.0,0,2.1,'steel',1,'a',txt='Т2 Шахта труб'); sign(76.32,50.17,1.55,.42,.28,180,'qТ2'); frame('y',74.46,48.33,49.33,0,2.1,'steelpaint'); door('sT2','y',74.46,48.33,49.33,0,2.1,'steel',1,'a',txt='Т2 Шахта труб'); lamptube(75.5,48.6,2.7,.9,'x',.9,4,'neutral',False); AREAS.append([74.53,47.95,0,76.35,50,'с26т — Проход к шахте Т2'])
[box(74.6+i*.09,48.12,.001,74.65+i*.09,48.42,.006,'darksteel') for i in range(18)]
# ---------- лазы от шахт к служебным этажам
XRY=[]
def laz(g,x0,x1,y0,z,ztop,zb,HD,dw,name,xside=None):      # x0..x1 внутри, от y0 до y=60; z пол, zs пол служебного этажа
    global G; G=g; zs=zb if x0<100 else zb+.20; box(x0-.15,y0,z-.02,x1+.15,59.86,z,'concrete',solid=True); box(x0-.15,y0,ztop,x1+.15,60.0,ztop+.2,'concrete',solid=True)
    [box(a,(49.75 if xside and a<x0 else y0),z,a+.15,60.0,ztop,'concrete',solid=True) for a in (x0-.15,x1)]
    # карман в служебном этаже: потолок выше, короб перелезает поверху
    hx0,hx1=HD; box(hx0,59.95,zs,hx0+.05,61.25,ztop+.2,'concrete',solid=True) if False else None
    for a in (hx0,hx1-.05): box(a,59.95,zb+1.55,a+.05,61.25,ztop+.2,'concrete',solid=True)
    box(hx0,59.95,ztop+.02,hx1,61.3,ztop+.2,'concrete',solid=True); box(hx0,61.25,zb+1.55,hx1,61.3,ztop+.2,'concrete',solid=True)
    for a,b in ((hx0,x0-.14),(x1+.14,hx1)): b-a>.01 and box(a,59.95,zs,b,60.05,ztop+.1,'concrete',solid=True)
    box(x0-.14,59.86,zs-.01,x1+.14,60.0,z,'concrete',solid=True)
    w,h=dw; zd=zb+.42; zt=ztop-.27; [box(a,60.62-w/2,zd,a+.34,60.62+w/2,zt+.25,'galv') for a in (hx0,hx1-.34)]; box(hx0,60.62-w/2,zt,hx1,60.62+w/2,zt+.25,'galv'); [col(a,60.62-w/2,zb+.2,a+.34,60.62+w/2,zt) for a in (hx0,hx1-.34)]
    [box(a-.02,60.62-w/2-.035,zt-.035,a+.02,60.62+w/2+.035,zt+.285,'galv') for a in (hx0+.34,(hx0+hx1)/2,hx1-.34)]
    # пологие ступени вниз
    n=3; d=(z-zs)/(n+0); [box(x0+.5,60.0+i*.32,zs,x1-.05,60.32+i*.32,z-(i+1)*d+.0,'galv') for i in range(n-1)]; RAMPS.append([x0+.10,61.15,zs-.004,x1-.0,60.0,z+.004])
    for yy in np.arange(y0+1.5,59.5,3.6): box((x0+x1)/2-.2,yy-.05,ztop-.05,(x0+x1)/2+.2,yy+.05,ztop,'steelpaint',.01); box((x0+x1)/2-.18,yy-.04,ztop-.06,(x0+x1)/2+.18,yy+.04,ztop-.05,'glow_neutral'); light((x0+x1)/2,yy,ztop-.25,.8,4.5,'neutral',False)
    AREAS.append([x0,y0,z,x1,60.0,name]); LOW22.append([x0-.2,y0-.62,z-.6,x1+.2,61.4,ztop+.3])
LOW22=[]
laz('lz1b',140.45,142.85,45.85,9.82,11.15,9.3,(139.6,143.6),(.7,.5),'Лаз из шахты Т1 к служебному этажу −2')
laz('lz1a',140.45,142.85,45.85,15.82,17.15,15.3,(139.6,143.6),(1.0,.75),'Лаз из шахты Т1 к служебному этажу −1')
laz('lz2b',74.95,77.35,48.05,9.80,11.12,9.3,(74.6,78.05),(.7,.5),'Лаз из шахты Т2 к служебному этажу −2',1)
laz('lz2a',74.95,77.35,48.05,15.92,17.24,15.3,(74.6,78.05),(1.0,.75),'Лаз из шахты Т2 к служебному этажу −1',1)
for g,z,zt in (('lz2b',9.80,11.12),('lz2a',15.92,17.24)):  # короткий поворот из шахты Т2
    G=g; box(74.36,48.05,z-.02,74.95,49.75,z,'concrete',solid=True); box(74.36,48.05,zt,74.95,49.75,zt+.2,'concrete',solid=True); box(74.36,47.9,z,77.5,48.05,zt,'concrete',solid=True)
    LOW22.append([73.93,48.0,z-.1,75.0,49.8,zt+.3])
# у лазов Т2 западная стена не нужна там, где поворот: переделана ниже
# ---------- душевая 7.14а
G='q7.14а'; Z=6.0; sx0,sy0,sx1,sy1=112.0,42.4,118.5,47.70; H=3.0
box(sx0-.15,sy0-.15,Z-.3,sx1+.15,sy1+.15,Z-.012,'concrete',solid=True); box(sx0-.15,sy0-.15,Z-.012,sx1+.15,sy1+.2,Z,'terrazzo',solid=True); box(sx0-.15,sy0-.15,Z+H,sx1+.15,sy1+.15,Z+H+.3,'concrete',solid=True); box(sx0,sy0,Z+H-.06,sx1,sy1,Z+H,'plaster')
wall('x',sy0-.15,sx0-.3,sx1+.3,Z,Z+H,'concrete','tilew'); wall('y',sx0-.15,sy0,sy1+.15,Z,Z+H,'concrete','tilew'); wall('y',sx1+.15,sy0,sy1+.15,Z,Z+H,'tilew','concrete'); box(sx0,sy1,Z,114.9,sy1+.15,Z+H,'tilew',solid=True); box(116.0,sy1,Z,sx1,sy1+.15,Z+H,'tilew',solid=True); box(114.9,sy1,Z+2.15,116.0,sy1+.15,Z+H,'tilew',solid=True)
frame('x',47.92,114.95,115.95,Z,Z+2.1,'oak',.46); door('q714a','x',48.02,114.95,115.95,Z,2.1,'oak',1,'a',txt='7.14а Душевая'); sign(116.35,48.21,Z+1.55,.42,.28,180,'q7.14а'); AREAS.append([sx0,sy0,Z,sx1,sy1,'7.14а — Душевая'])
yp=44.45; box(sx0,yp-.06,Z,114.8,yp+.06,Z+2.3,'tilew',solid=True); box(115.75,yp-.06,Z,sx1,yp+.06,Z+2.3,'tilew',solid=True)      # перегородка: сухая и мокрая половины
for i in range(1,5): box(sx0+i*1.3-.03,sy0,Z+.12,sx0+i*1.3+.03,43.75,Z+2.1,'tilew',solid=True)
for i in range(4):
    x=sx0+i*1.3+.65; rod((x,sy0+.06,Z+.95),(x,sy0+.06,Z+2.12),.012,'steel',10); rod((x,sy0+.06,Z+2.12),(x,sy0+.36,Z+2.16),.012,'steel',10); cyl(x,sy0+.36,Z+2.12,.10,.025,'steel',28); box(x-.14,sy0,Z+1.05,x+.14,sy0+.07,Z+1.12,'steel',.01); [cyl(x+q,sy0+.03,Z+1.085,.028,.06,'steel',16,'Y') for q in (-.12,.12)]; box(x-.09,sy0+.55,Z+.001,x+.09,sy0+.73,Z+.006,'darksteel'); box(x+.38,sy0,Z+1.25,x+.58,sy0+.12,Z+1.28,'steel',.005)
    rod((x-.62,43.72,Z+2.0),(x+.62,43.72,Z+2.0),.012,'steel',10); box(x-.60,43.70,Z+.35,x-.18,43.74,Z+1.98,'white',.008)
x=sx1-.62; [box(x-.25+k*.3,sy0,Z+1.4,x-.05+k*.3,sy0+.16,Z+1.75,'creamtop',.03) for k in (0,1)]; sign(x,sy0+.02,Z+2.0,.01,.01,180,'clock') if False else None
bench(113.3,46.95,Z,180,2.2); bench(113.3,45.25,Z,0,2.2); [cyl(112.35+k*.3,sy1-.08,Z+1.7,.018,.08,'gold',12,'Y') for k in range(8)]; box(112.2,sy1-.02,Z+1.64,114.65,sy1,Z+1.76,'oak',.004)
with at(sx1,46.1,Z,90):                                    # две раковины у восточной стены
    box(-.95,0,.80,.95,.52,.85,'creamtop',.01,solid=True); [ (cyl(q,.27,.845,.19,.012,'white',32),rod((q,.06,.85),(q,.06,1.05),.012,'steel',10),rod((q,.06,1.05),(q,.20,1.05),.010,'steel',10)) for q in (-.48,.48)]; box(-.9,.0,1.15,.9,.015,2.05,'mirror') if 'mirror' in str(MP2) else box(-.9,0,1.15,.9,.015,2.05,'glass'); box(-.93,.0,.0,.93,.04,.80,'oak')
[lampop(x_,y_,Z+H,.20,.95,4.6,'warm',s_) for x_,y_,s_ in ((113.4,46.1,False),(116.9,46.1,True),(113.6,43.6,False),(116.6,43.6,False))]
grille('y',sx0,1,43.4,Z+2.6,.7,.22,'galv'); box(117.6,sy0+.02,Z+H-.075,118.2,sy0+.62,Z+H-.055,'galv')
# ---------- трубы в лазах и по служебным этажам: у вытяжной стороны, над коробом
PS=[(CW,.032),(HW,.045),(HR,.028),(FW,.056)]
for g,xp,y0,z,zs,xs in (('lz1b',140.55,44.40,10.86,9.3,141.0),('lz1a',140.55,44.40,16.86,15.3,141.0)):
    G=g
    for i,(m,r) in enumerate(PS):
        px,pz=PT1[i][0],z-.13*i; x_=140.56; tube([(px,44.40,pz),(px,44.56,pz),(140.27,44.56,pz),(140.27,45.62,pz),(x_,45.62,pz),(x_,60.0,pz)],r,m,16)
    [box(140.45,yy-.02,z-.52,140.66,yy+.02,z-.49,'steel') or box(140.45,yy-.02,z-.52,140.48,yy+.02,z+.08,'steel') for yy in np.arange(47,60,2)]
for nm,zs,xa,xb,xt in (('sl2',9.3,14.6,155.5,140.56),('sl1',15.3,14.6,209.5,140.56)):
    G=nm; zp=zs+1.42
    for i,(m,r) in enumerate(PS):
        y_=63.86-i*.17; rod((xa,y_,zp),(xb,y_,zp),r,m,14); z0_=(10.86 if nm=='sl2' else 16.86)-.13*i; tube([(xt,60.0,z0_),(xt,61.35+i*.03,z0_),(xt+i*.13,61.35+i*.03,zp),(xt+i*.13,y_,zp)],r,m,14)
    for q in np.arange(xa+1,xb,3): box(q-.02,63.25,zp-.09,q+.02,63.95,zp-.06,'galv')
    rod((xa,63.15,zs+.09),(xb,63.15,zs+.09),.055,SW,16)    # стоки: уклон к шахтам
for g,z in (('lz2b',10.84),('lz2a',16.96)):
    G=g
    for i,(m,r) in enumerate(PS):
        pz=z-.13*i; tube([(PT2[i][0],49.62,pz),(PT2[i][0],49.50,pz),(75.05,49.50,pz),(75.05,60.0,pz)],r,m,16)
for nm,zs in (('sl2',9.3),('sl1',15.3)):
    G=nm; zp=zs+1.42
    for i,(m,r) in enumerate(PS): z0_=(10.84 if nm=='sl2' else 16.96)-.13*i; y_=63.86-i*.17; tube([(75.05,60.0,z0_),(75.05,61.35+i*.03,z0_),(75.05+i*.13,61.35+i*.03,zp),(75.05+i*.13,y_,zp)],r,m,14)
# ---------- ярус −3: от станции 9.3 по галереям 0.2 и 0.4 к шахте Т1; отдельная труба насосов воды из скалы
G='q0.2'
for i,(m,r) in enumerate(PS):
    z_=2.94-.14*i; x_=(72.8,76.9,77.2,67.2)[i]; tube([(x_,29.9,z_),(x_,33.72,z_),(139.72,33.72,z_)] if False else [(x_,33.78,z_),(139.70,33.78,z_),(139.70,34.2,z_)],r,m,14)
    tube([(x_,30.1,3.05+.02*i),(x_,33.78,3.05+.02*i),(x_,33.78,z_)],r,m,14) if False else None
[box(q-.02,33.66,2.40,q+.02,33.86,2.43,'steel') or box(q-.02,33.83,2.40,q+.02,33.86,3.02,'steel') for q in np.arange(68.5,139,2.5) ]
G='q0.4'
for i,(m,r) in enumerate(PS): z_=2.94-.14*i; tube([(139.70,34.2,z_),(139.70,44.40,z_),(PT1[i][0],44.40,z_)],r,m,14)
[box(139.6,q-.02,2.40,139.86,q+.02,2.43,'steel') for q in np.arange(35,44.4,2.5)]
SKIP22=1
G='q0.2'; DR22=[(79.4,30.16,2.95),(79.4,30.42,2.95)]; rod((79.4,30.42,2.95),(56.0,30.42,2.95),.20,GW,24); rod((79.4,30.12,2.95),(79.4,30.42,2.95),.20,GW,24); [box(q-.03,30.15,2.70,q+.03,30.65,2.74,'steel') for q in np.arange(57.5,79,3)]; [cyl(q,30.42,2.95,.245,.05,GW,24,'X') for q in np.arange(59,79,6)]
G='q0.6'; rod((56.0,30.42,2.95),(-38.6,30.42,2.95),.20,GW,24); tube([(-38.6,30.42,2.95),(-38.6,30.42,.0)],.20,GW,24); [box(q-.03,30.15,2.70,q+.03,30.65,2.74,'steel') for q in np.arange(-37,56,3)]; [cyl(q,30.42,2.95,.245,.05,GW,24,'X') for q in np.arange(-34,56,6)]
json.dump(dict(lad=LADD,low=[[14,60,Z1+3.25,210,64,Z1+4.9],[14,60,Z2+3.25,156,64,Z2+4.9]]+LOW22),open('godot/ladders.json','w'))
# невидимые преграды коробов в служебных этажах: разрезать у лазов
C_=[]
for c in COLS:
    L_=[c]
    for h in SVH: L_=[q for b in L_ for q in ((rest_(b,h) if rest_(b,h) is not None else [b]))]
    C_+=L_
COLS[:]=C_
