# ================================================================ дом охладителей у портала (решено 27.12): 24 x 13,5 м, врезан в склон
G='cooler'; cz=ZY; cx0,cx1,cy0,cy1=-702.0,-678.0,31.5,45.0; CH=6.2
box(cx0-.3,cy0-.3,cz-1.0,cx1+.3,cy1+.3,cz-.012,'concrete',solid=True); box(cx0,cy0,cz-.012,cx1,cy1,cz,'floorc',solid=True)
wall('x',cy0,cx0,cx1,cz,cz+CH,'concrete','concrete'); wall('y',cx1,cy0,cy1,cz,cz+CH,'concrete','concrete'); wall('y',cx0,cy0,cy1,cz,cz+CH,'concrete','concrete',[(33.0,44.0,cz+5.8,cz+2.4)])
wall('x',cy1,cx0,cx1,cz,cz+CH,'concrete','concrete',[(-701.2,-683.0,cz+5.8,cz+2.4),(-681.6,-679.4,cz+2.6)])
for k in range(17): z_=cz+2.45+k*.2; box(-701.2,cy1-.12,z_,-683.0,cy1+.12,z_+.05,'galv'); box(cx0-.12,33.0,z_,cx0+.12,44.0,z_+.05,'galv')
[box(x-.04,cy1-.13,cz+2.4,x+.04,cy1+.14,cz+5.8,'steelpaint') for x in np.arange(-701.2,-682.9,2.6)]; [box(cx0-.14,y-.04,cz+2.4,cx0+.13,y+.04,cz+5.8,'steelpaint') for y in np.arange(33.0,44.1,2.75)]; col(-701.2,cy1-.1,cz+2.4,-683,cy1+.1,cz+5.8)
RF=cz+CH; FX=[-700.0+k*3.72 for k in range(6)]; xs=[cx0-.5]
box(cx0-.4,40.2,RF,cx1+.4,cy1+.4,RF+.3,'concrete',.02,solid=True); box(cx0-.4,cy0-.4,RF,cx1+.4,33.0,RF+.3,'concrete',.02,solid=True)
for k in range(7): a=cx0-.4 if k==0 else FX[k-1]+1.3; b=cx1+.4 if k==6 else FX[k]-1.3; box(a,33.0,RF,b,40.2,RF+.3,'concrete',solid=True)
for k,x in enumerate(FX):                                 # охладитель: рёбра снизу и с боков, сверху два вентилятора, над ними глушитель сквозь крышу
    for u in (-1.05,1.05):
        for v in (33.3,36.6,39.9): box(x+u-.05,v-.05,cz,x+u+.05,v+.05,cz+1.3,'galv')
    box(x-1.15,33.2,cz+1.3,x+1.15,40.0,cz+2.7,'galv',.01); [box(x+s_*1.152-.006,33.35,cz+1.42+i*.11,x+s_*1.152+.006,39.85,cz+1.47+i*.11,'darksteel') for s_ in (-1,1) for i in range(11)]; box(x-1.0,33.4,cz+1.28,x+1.0,39.8,cz+1.30,'black'); COLS.append([x-1.15,33.2,cz,x+1.15,40.0,cz+2.7])
    for v in (34.95,38.25): cyl(x,v,cz+2.7,1.0,.30,'steelpaint',40); cyl(x,v,cz+2.98,.93,.03,'black',40); [rod((x-.95*math.cos(t),v-.95*math.sin(t),cz+3.03),(x+.95*math.cos(t),v+.95*math.sin(t),cz+3.03),.010,'galv',6) for t in np.arange(0,math.pi,math.pi/6)]; cyl(x,v,cz+3.0,.16,.06,'galv',20)
    for q in ((x-1.3,33.0,x-1.24,40.2),(x+1.24,33.0,x+1.3,40.2),(x-1.3,33.0,x+1.3,33.06),(x-1.3,40.14,x+1.3,40.2)): box(q[0],q[1],cz+3.6,q[2],q[3],RF+1.7,'consgrey',solid=q[2]-q[0]>2)
    [box(x-.72+i*.48-.09,33.1,cz+4.4,x-.72+i*.48+.09,40.1,RF+1.45,'darksteel') for i in range(4)]; [box(x-1.3,33.2+i*.5,RF+1.62,x+1.3,33.24+i*.5,RF+1.70,'galv') for i in range(14)]
    for s_,m_,yy in ((-.6,'pipered',41.2),(.6,'pipeblue',41.75)): tube([(x+s_,40.0,cz+1.9),(x+s_,yy,cz+1.9),(x+s_,yy,cz+3.1)],.065,m_,16); valve(x+s_,40.55,cz+1.9,.08,'yellow') if False else cyl(x+s_-.12,40.55,cz+1.9,.10,.24,'yellow',16,'X')
    esign(x,40.02,cz+2.25,.9,.30,180,'big','Охладитель %d'%(k+1),'350 кВт' if k<5 else '350 кВт, запасной')
for yy,m_ in ((41.2,'pipered'),(41.75,'pipeblue')):       # главные трубы DN 250 и уход в тоннель вдоль стены
    rod((FX[0]-.9,yy,cz+3.1),(-680.3 if m_=='pipered' else -679.7,yy,cz+3.1),.137,m_,28); xe=-680.3 if m_=='pipered' else -679.7; tube([(xe,yy,cz+3.1),(xe,44.4 if m_=='pipered' else 43.8,cz+3.1),(-678.4,44.4 if m_=='pipered' else 43.8,cz+3.1)],.137,m_,28)
[ (rod((x,41.2,cz+3.25),(x,41.2,RF),.008,'galv',6),rod((x,41.75,cz+3.25),(x,41.75,RF),.008,'galv',6)) for x in np.arange(-699.8,-680.5,3.72)]
frame('x',cy1,-681.6,-679.4,cz,cz+2.6,'steelpaint'); door('ohl','x',cy1,-681.6,-680.5,cz,2.6,'steel',-1,'a',txt='Дом охладителей',dbl=True); door('ohl2','x',cy1,-680.5,-679.4,cz,2.6,'steel',-1,'b',txt='Дом охладителей',dbl=True); esign(-680.5,cy1+.17,cz+3.0,2.6,.34,180,'big','ДОМ ОХЛАДИТЕЛЕЙ','6 × 350 кВт')
shkaf(-678.17,39.2,cz,270,'ЩО',top=None); [lamptube(x,42.7,cz+5.6,1.6,'x',1.5,9,'neutral',False) for x in (-698,-691,-684)]; [rod((x,42.7,cz+5.65),(x,42.7,RF),.006,'galv',6) for x in (-698,-691,-684)]
# трубы по площадке: в лотке с решёткой у южной стены, дальше под тротуаром тоннеля
box(-677.9,46.1,ZY+.001,-662.2,47.0,ZY+.012,'gratem'); [box(-677.9+k*1.0,46.1,ZY+.012,-677.84+k*1.0,47.0,ZY+.02,'steelpaint') for k in range(16)]; box(-663.1,46.1,ZY+.001,-662.2,56.2,ZY+.012,'gratem')
AREAS9.append([cx0,cy0,cz,cx1,cy1,'Дом охладителей: сюда уходит тепло комплекса']); [lamp_post(x,y,z_,r) for x,y,z_,r in ((-677.2,47.6,ZY,90),)]
# ограда: север вокруг гаража, юг вокруг дома охладителей
fence([(-702.9,74.9),(-699.7,75.6),(-699.7,94.0),(-660.6,94.0),(-660.6,76.0)],g='ogrP',closed=False); fence([(-703.9,45.4),(-703.9,29.2),(-675.9,29.2),(-675.9,45.0)],g='ogrP',closed=False)
