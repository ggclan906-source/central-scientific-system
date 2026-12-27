# ================================================================ проба 5: 1.1, 3, 3.1, 3.2, 3.3, технический отдел, Научный совет
def anal(x,y,z,rot,k):                                  # шкаф аналоговых карт, лицо на -y
    with at(x,y,z,rot): box(-.297,-.35,.0,.297,.35,2.15,'consgrey',.008); sign(0,-.354,1.12,.56,2.0,0,'ana'+'AB'[k%2],.4); box(-.297,-.36,2.08,.297,-.35,2.15,'walnut')
def lab_table(x,y,z,w,rot,kit=0):                        # верстак 0.8 м глубиной, человек со стороны +y
    with at(x,y,z,rot):
        box(-w/2,-.4,.86,w/2,.4,.91,'creamtop',.008); [box(sx*(w/2-.03)-.03,-.36,0,sx*(w/2-.03)+.03,.36,.86,'steelpaint',.006) for sx in (-1,1)]; box(-w/2+.1,-.3,.2,w/2-.1,.2,.23,'steelpaint'); box(-w/2,-.4,1.38,w/2,-.12,1.41,'steelpaint'); [box(sx*(w/2-.03)-.02,-.4,.91,sx*(w/2-.03)+.02,-.36,1.41,'steelpaint') for sx in (-1,1)]; col(-w/2,-.4,0,w/2,.4,1.4)
        n=int(w/.62)
        for k in range(n):
            x_=-w/2+.35+k*(w-.7)/max(1,n-1)
            if (k+kit)%3==0: box(x_-.2,-.36,.91,x_+.2,-.02,1.17,'consgrey',.01); sign(x_-.05,-.015,1.05,.25,.19,180,'scope',1.0); [cyl(x_+.13,-.02,.96+q*.06,.016,.02,'black',12,'Y') for q in range(3)]
            elif (k+kit)%3==1: box(x_-.16,-.1,.912,x_+.16,.12,.922,'pcb',.002); [box(x_-.12+q*.08,-.06,.922,x_-.07+q*.08,-.01,.94,'black',.003) for q in range(3)]; rod((x_+.2,.1,.95),(x_+.25,.25,.93),.008,'red',8)
            else: box(x_-.14,-.36,.91,x_+.14,-.1,1.02,'steelpaint',.01); box(x_-.12,-.098,.94,x_+.02,-.095,.99,'glow_green'); box(x_-.18,-.38,1.41,x_+.12,-.14,1.62,('binder','red','cream')[k%3],.01)
def room_walls(x0,y0,x1,y1,z,H,inn,sk,S=(),N=(),W=(),E=(),skip=''):
    if 'S' not in skip: wall('x',y0,x0,x1,z,z+H+.3,'concrete',inn,S,skpos=sk)
    if 'N' not in skip: wall('x',y1,x0,x1,z,z+H+.3,inn,'concrete',N,skneg=sk)
    if 'W' not in skip: wall('y',x0,y0,y1,z,z+H+.3,'concrete',inn,W,skpos=sk)
    if 'E' not in skip: wall('y',x1,y0,y1,z,z+H+.3,inn,'concrete',E,skneg=sk)
# ---------- 1.1 аналоговый отсек
G='r11'; H=5.2; shell(68,82,80,106,0,H,'raised'); box(67.85,89.4,-.012,68.15,90.6,0,'darksteel',solid=True)
room_walls(68,82,80,106,0,H,'cream','darksteel',S=[(73.0,74.1,2.15)],E=[(93.4,94.6,2.15)],skip='W'); lining('y',68,82.15,105.85,0,H,'cream',1,[(89.4,90.6,2.15)],'darksteel')
frame('x',82,73.0,74.1,0,2.15,'steelpaint'); door('s11','x',82,73.0,74.1,0,2.15,'steel',1,'a',lock='Запасной выход в сбойку с3: опечатан'); exitsign(68.2,90,2.42,90)
frame('y',80,93.4,94.6,0,2.15,'steelpaint'); door('h32','y',80,93.4,94.6,0,2.15,'steel',1,'a',txt='3.2 Криогенная галерея'); exitsign(79.82,94,2.42,270)
for q,y in enumerate((84.2,86.9,97.2,99.9,102.6)):
    for i in range(12): anal(70.7+i*.6,y,0,0 if q%2 else 180,q+i)
    COLS.append([70.4,y-.36,0,77.6,y+.36,2.15]); tray((69.0,y),(79.4,y),2.72); [rod((x,y+s_*.15,2.72),(x,y+s_*.15,H),.006,'galv',6) for x in (71,74,77) for s_ in (-1,1)]
tray((69.0,82.6),(69.0,105.4),2.86,.4)
for x in (71.5,76.5):
    for y in (85.5,90.5,95.6,98.5,101.2,104.6): lamptube(x,y,H,1.6,'x',1.35,8,'neutral',y in(90.5,101.2))
with at(74,91.6,0): console(0,0,3.6,2,2,0); ochair(-.9,1.0,0,4); ochair(.9,1.0,0,-6)
sign(79.82,99,2.2,3.6,1.7,270,'anastat',.9); box(79.835,97.1,1.3,79.85,100.9,3.1,'black',.004); voprpanel(68.17,94.6,0,90); ext(75.6,82.3,0); camera(69,105,H,150)
for y,z in ((94.95,4.35),(96.05,4.35)): cyl(68.15,y,z,.20,11.7,'steel',28,'X'); [cyl(69+k*2.4,y,z,.225,.05,'galv',28,'X') for k in range(5)]
cyl(68.15,95.5,4.0,.10,11.7,'pipeblue',20,'X')
# ---------- 3.2 криогенная галерея
G='r32'; H=4.0; shell(80,92,90,96,0,H,'raised'); room_walls(80,92,90,96,0,H+.4,'concrete','darksteel',S=[(84.4,85.6,2.15)],E=[(93.4,94.6,2.15)],skip='W'); lining('y',80,92.15,95.85,0,H,'cream',1,[(93.4,94.6,2.15)],'darksteel')
for y,z,r_,m in ((95.35,3.35,.20,'steel'),(95.35,2.80,.20,'steel'),(95.45,2.40,.10,'pipeblue'),(95.45,2.12,.07,'galv')):
    cyl(80.15,y,z,r_,9.7,m,28,'X'); [cyl(81+k*1.8,y,z,r_+.025,.05,'galv',28,'X') for k in range(5)]
for x in (81.5,84.5,87.5): box(x-.04,95.0,1.9,x+.04,95.85,1.96,'galv'); box(x-.04,95.78,1.2,x+.04,95.85,3.7,'galv'); lamptube(x,93.6,H,1.4,'x',1.1,6,'neutral',x==84.5)
frame('x',92,84.4,85.6,0,2.15,'steelpaint'); door('p33n','x',92,84.4,85.6,0,2.15,'steel',-1,'a',txt='3.3 Криооператорская'); frame('y',90,93.4,94.6,0,2.15,'steelpaint'); door('h3w','y',90,93.4,94.6,0,2.15,'steel',1,'a',txt='3 Криостанция'); sign(86.0,92.16,1.5,.34,.2,180,'r33'); sign(89.84,93.0,1.5,.34,.2,270,'r3')
# ---------- 3.3 криооператорская
G='r33'; H=3.6; shell(80,82,90,92,0,H,'carpet')
room_walls(80,82,90,92,0,H,'cream','walnut',S=[(80.4,81.5,2.15)],E=[(83.2,84.4,2.15),(85.6,91.2,2.7,.95)],skip='N'); lining('x',92,80.15,89.85,0,H,'cream',-1,[(84.4,85.6,2.15)])
box(89.985,85.6,.95,90.015,91.2,2.7,'glass',solid=True); [box(89.86,y-.04,.94,90.14,y+.04,2.72,'darksteel') for y in (85.6,87.45,89.3,91.2)]; box(89.8,85.56,.91,90.2,91.24,.96,'walnut',.006)
frame('x',82,80.4,81.5,0,2.15,'walnut'); door('p33s','x',82,80.4,81.5,0,2.15,'wood',1,'a',txt='выход в галерею 0.1'); exitsign(80.95,82.18,2.42,180); frame('y',90,83.2,84.4,0,2.15,'steelpaint'); door('p33e','y',90,83.2,84.4,0,2.15,'steel',1,'a',txt='3 Криостанция')
with at(88.55,88.4,0,90): console(0,0,5.0,3,3,0); [ochair((k-1)*1.66,1.02,0,(5,-4,7)[k]) for k in range(3)]
sign(80.18,87.0,2.0,4.6,2.0,90,'cryomimic',.95); box(80.15,84.6,.95,80.17,89.4,3.05,'black',.004); light(81.6,87,2.0,.5,4.5,'screen',False)
desk(83.6,84.2,0,180,2,('scr_log','scr_map')); ochair(83.6,83.3,0,180); sign(86.6,82.18,1.85,1.9,1.2,180,'sched',.2); box(85.6,82.15,1.2,87.6,82.17,2.5,'walnut',.004); sign(88.6,82.18,2.3,.5,.5,180,'clock',.35)
voprpanel(82.6,91.845,0,0); box(87.0,91.35,0,89.4,91.84,2.0,'cream',.01); [box(87.03+k*.795,91.33,.06,87.79+k*.795,91.352,1.95,'yellow' if k==0 else 'consgrey',.005) for k in range(3)]; sign(87.41,91.325,1.5,.6,.3,0,'mask'); COLS.append([87,91.3,0,89.4,91.85,2])
for x in (82.6,86.8):
    for y in (84.6,88.6): lampdisc(x,y,H,.4,1.1,6,sh=(y>88))
ext(82.6,82.3,0); camera(89.4,82.6,H,-40)
G='s12'; box(80.2,64,-.3,81.8,82,-.012,'concrete',solid=True); box(80.2,63.99,-.012,81.8,82.15,0,'floorc',solid=True); box(80.0,64.15,2.8,82,82,3.1,'concrete',solid=True); [box(x-.15,64.15,-.3,x+.15,82,3,'concrete',solid=True) for x in (80.05,81.95)]; [lamptube(81,y,2.8,1.2,'y',.9,6,'neutral',False) for y in (68,73.5,79)]
# ---------- 3 криостанция
G='r3'; H=10.0; box(90,82,-.4,130,106,-.012,'concrete',solid=True); box(90,82,-.012,130,106,0,'epoxy',solid=True)
wall('x',82,90,130,0,7.2,'concrete','concrete',[(104.5,109.5,4.2)]); wall('x',106,90,130,0,7.2,'concrete','concrete'); wall('y',90,82,106,0,10.4,'concrete','concrete',[(93.4,94.6,2.15),(83.2,84.4,2.15),(85.6,91.2,2.7,.95)]) if False else None
for y0,y1,z0,z1 in ((82,83.2,0,10.4),(84.4,85.6,0,10.4),(91.2,93.4,0,10.4),(94.6,106,0,10.4),(83.2,84.4,2.15,10.4),(85.6,91.2,2.7,10.4),(85.6,91.2,0,.95),(93.4,94.6,2.15,10.4)): box(90.0,y0,z0,90.17,y1,z1,'concrete',solid=True)
wall('y',130,82,106,0,10.4,'concrete','concrete',[(84.6,85.8,2.15)])
box(90,81.4,7.0,130,82.15,7.35,'concrete',solid=True); box(90,105.85,7.0,130,106.6,7.35,'concrete',solid=True); V3=shotvault(90,130,94,11.85,3.0,7.05,150,80,1.3,31); bolts(90,130,V3,14)
for z0,z1 in ((.1,2.9),(2.94,5.8)): hpan('x',82.15,1,((90.3,104.0),(110,129.8)) if z0<3 else ((90.3,104.0),(110,129.8)),z0,z1); hpan('x',105.85,-1,((90.3,129.8),),z0,z1); hpan('y',129.85,-1,((82.2,84.2),(86.2,105.8)) if z0<1 else ((82.2,105.8),),z0,z1)
frame('x',82,104.5,109.5,0,4.2,'galv',t=.42,w=.12); exitsign(107,82.24,4.75,180); box(110.2,82.42,.08,115.4,82.62,4.35,'armor',.02,solid=True); [box(110.25,82.62,z-.07,115.35,82.70,z+.07,'armor',.015) for z in (.5,1.5,2.5,3.5)]; [box(x-.06,82.62,.15,x+.06,82.72,4.3,'armor',.015) for x in (110.4,111.6,112.8,114.0,115.2)]; box(103.9,82.36,4.45,115.6,82.46,4.62,'galv')
frame('y',130,84.6,85.8,0,2.15,'steelpaint'); door('h31','y',130,84.6,85.8,0,2.15,'steel',1,'a',txt='3.1 Хранилище азота и гелия'); exitsign(129.82,85.2,2.42,270); sign(129.82,86.5,1.5,.5,.28,270,'r31')
def coldbox(cx,cy,n,work):                               # гелиевый ожижитель: горизонтальный вакуумный кожух на опорах
    with at(cx,cy,0):
        for x in (-2.2,2.2): box(x-.18,-1.15,0,x+.18,1.15,.62,'steelpaint',.02); box(x-.3,-1.3,0,x+.3,1.3,.06,'steelpaint')
        cyl(-2.9,0,1.72,1.32,5.8,'cream',72,'X'); [sph(s_*2.9,0,1.72,1.32,'cream',(.28,1,1),48) for s_ in (-1,1)]
        for x in (-2.9,-.95,.95,2.85): cyl(x,0,1.72,1.40,.05,'steel',72,'X'); cyl(x+.055,0,1.72,1.40,.05,'steel',72,'X'); [cyl(x-.02,1.36*math.cos(t),1.72+1.36*math.sin(t),.014,.15,'galv',6,'X') for t in [k*math.pi/16 for k in range(32)]]
        cyl(-1.9,0,1.72,1.325,.5,'pipeblue',72,'X')
        for x in (-1.9,-.3,.5): cyl(x,0,2.95,.20,.34,'steel',28); cyl(x,0,3.27,.27,.05,'steel',28); cyl(x,0,3.32,.12,.30,'consgrey',20)          # турбодетандеры
        for x in (1.5,2.2): tube([(x,.2,2.9),(x,.2,5.55),(x,2.0 if x<2 else 1.4,5.55)],.13,'steel',22); cyl(x,.2,3.4,.17,.05,'steel',24); cyl(x,.2,4.2,.19,.3,'consgrey',20)
        box(-1.0,-1.98,0,1.0,-1.62,1.9,'consgrey',.012); sign(-.45,-1.985,1.35,.80,.62,0,f'cb{n}',.95); [cyl(.2+q%4*.2,-1.99,1.55-(q//4)*.22,.028,.02,('glow_green' if work else 'glow_warm','creamtop','red','creamtop')[q%4],14,'Y') for q in range(8)]; [cyl(.22+q*.26,-1.99,.92,.085,.02,'cream',24,'Y') for q in range(3)]; [rod((.22+q*.26,-2.0,.92),(.27+q*.26,-2.0,.97),.004,'black',6) for q in range(3)]
        for x in (-.8,-.4,0,.4,.8): tube([(x,-1.62,.4),(x,-1.35,.4),(x,-1.2,1.0)],.022,'galv',10)
        sign(-1.9,-1.335,1.85,.42,.42,0,f'no{n}'); col(-3.25,-1.35,0,3.25,1.35,3.0); col(-1,-2,0,1,-1.6,1.9)
for n,x in enumerate((97.6,108.6,119.6)): coldbox(x,95.2,n+1,n<2)
def skid(cx,cy,w,kind,n):                                # компрессорная установка на раме
    with at(cx,cy,0):
        box(-w/2,-1.45,.04,w/2,1.45,.22,'steelpaint',.01); m='pipeblue' if kind=='he' else 'consgrey'
        cyl(-w/2+.3,-.55,.92,.46,1.5,m,40,'X',bev=.02); [box(-w/2+.35+q*.13,-1.02,.55,-w/2+.38+q*.13,-.08,1.30,m) for q in range(11)]; box(-w/2+.5,-.95,.22,-w/2+1.6,-.15,.5,'steelpaint')
        cyl(-w/2+1.8,-.55,.92,.12,.35,'yellow',20,'X'); cyl(-w/2+2.15,-.55,.92,.40,1.1,'galv',36,'X',bev=.02); box(-w/2+2.3,-.9,.22,-w/2+3.1,-.2,.55,'steelpaint')
        for q,x in enumerate((-w/2+.6,-w/2+1.7)): cyl(x,.85,.22,.36,1.7,'cream' if kind=='he' else 'inox',36); sph(x,.85,1.92,.36,'cream' if kind=='he' else 'inox',(1,1,.5),30); cyl(x,.85,2.08,.05,.25,'steel',14); cyl(x,.85,1.2,.367,.03,'steel',36)
        tube([(-w/2+2.7,-.55,1.32),(-w/2+2.7,-.55,2.1),(-w/2+2.7,.85,2.1),(-w/2+1.7,.85,2.32)],.08,'galv',16); tube([(-w/2+.6,.85,2.3),(-w/2+.6,.85,3.2),(-w/2+.6,1.55,3.2)],.09,'galv',16)
        box(w/2-1.0,.3,.22,w/2-.1,1.3,1.75,'consgrey',.015); [box(w/2-.95,.285,.5+q*.09,w/2-.15,.30,.54+q*.09,'black') for q in range(8)]; box(w/2-.9,.28,1.35,w/2-.45,.30,1.65,'black'); box(w/2-.85,.275,1.42,w/2-.6,.28,1.55,'glow_green' if n<2 else 'glow_warm')
        sign(-w/2+1.05,-1.03,.92,.36,.36,0,f'{kind}{n+1}'); col(-w/2,-1.45,0,w/2,1.45,2.2)
for n in range(3): skid(93.9+n*6.0,103.6,4.8,'he',n); skid(112.6+n*5.9,103.6,4.8,'n2',n)
# коллекторы вдоль зала
for y,z,r_,m in ((97.2,5.55,.18,'steel'),(96.6,5.55,.18,'steel'),(105.15,3.2,.14,'galv'),(105.15,3.65,.14,'pipeblue')): cyl(90.2,y,z,r_,39.5,m,28,'X'); [cyl(91.5+k*3,y,z,r_+.025,.05,'galv',28,'X') for k in range(13)]
[tube([(90.17,95.35,z),(90.9,95.35,z),(90.9,y,z),(90.9,y,5.55)],.18,'steel',24) for y,z in ((97.2,3.35),(96.6,2.80))]
for x in range(93,130,6): box(x-.06,96.2,0,x+.06,96.32,5.3,'steelpaint') if False else None; [rod((x,y,5.4),(x,y,9.2),.012,'galv',8) for y in (96.3,97.5)]; box(x-.03,96.25,5.33,x+.03,97.55,5.38,'galv')
with at(119,86.4,0):                                      # очистка и сбор гелия
    box(-2.1,-1.0,.0,2.1,1.0,.14,'steelpaint',.01); [ (cyl(-1.5+q*1.0,.2,.14,.36,2.3,'inox',36), sph(-1.5+q*1.0,.2,2.44,.36,'inox',(1,1,.5),30), cyl(-1.5+q*1.0,.2,1.3,.367,.03,'steel',36), cyl(-1.5+q*1.0,.2,2.6,.05,.3,'steel',14)) for q in range(4)]; tube([(-1.5,.2,2.85),(1.5,.2,2.85)],.05,'galv',14); box(-.6,-.95,.14,.6,-.7,1.6,'consgrey',.01); sign(0,-.955,1.2,.9,.4,0,'purify',.4); col(-2.1,-1,0,2.1,1,2.4)
def fan(cx,cy):
    with at(cx,cy,0): box(-1.0,-1.0,0,1.0,1.0,.2,'steelpaint'); cyl(-.9,0,1.25,.95,1.3,'pipered',48,'X',bev=.03); box(-.3,0,1.3,.5,.95,2.6,'pipered',.02); cyl(.4,0,1.25,.30,.6,'consgrey',28,'X'); box(-.25,.1,2.6,.45,.85,6.8,'galv'); box(-.3,.05,2.55,.5,.9,2.65,'galv'); col(-1,-1,0,1.1,1,2.6)
fan(127.8,89.6); fan(127.8,92.6); sign(126.75,91.1,3.4,2.2,.5,270,'exhaust')
for x in (96,104,112,120,127):
    for y in (88.5,100.2): rod((x,y,7.6),(x,y,9.4),.012,'black',6); cyl(x,y,7.3,.36,.30,'steelpaint',32,r2=.15); cyl(x,y,7.285,.32,.02,'glow_neutral',32); light(x,y,7.0,4.0,12.5,'neutral',x in(104,120),far=1)
for x,y,a in ((92,105.78,0),(118,105.78,0),(98,82.22,180),(124,82.22,180),(129.78,99,-90)): o2(x,y,.35,a); o2(x,y,6.6,a)
box(101.2,82.21,2.75,103.2,82.30,3.35,'black',.01); sign(102.2,82.305,3.05,1.9,.52,180,'o2ok',1.0)
for x0,x1,y in ((90.6,125.5,92.35),(90.6,129,100.9),(90.6,104,87.0)): box(x0,y,.001,x1,y+.08,.004,'yellow')
for x in (99.5,122.8):
    with at(x,82.21,0,180): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
camera(91,105.3,6.0,150); camera(129,82.8,6.0,-40)
# ---------- с9 и 3.1 хранилище
G='s9'; box(130,84,-.3,134,87,-.012,'concrete',solid=True); box(130,84,-.012,134.15,87,0,'floorc',solid=True); box(130,83.8,3.2,134,87.2,3.5,'concrete',solid=True); [box(130.15,y-.15,-.3,133.85,y+.15,3.4,'concrete',solid=True) for y in (83.85,87.15)]; lamptube(132,85.5,3.2,1.4,'x',.9,6,'neutral',False)
G='r31'; H=9.6; box(134,82,-.4,158,96,-.012,'concrete',solid=True); box(134,82,-.012,158,96,0,'epoxy',solid=True); box(134,82,H,158,96,H+.4,'concrete',solid=True)
wall('x',82,134,158,0,H,'concrete','concrete',[(144.9,146.1,2.15)]); wall('x',96,134,158,0,H,'concrete','concrete'); wall('y',134,82,96,0,H,'concrete','concrete',[(84.6,85.8,2.15)]); wall('y',158,82,96,0,H,'concrete','concrete')
for z0,z1 in ((.1,2.9),(2.94,5.8),(5.84,9.4)): hpan('x',95.85,-1,((134.3,157.7),),z0,z1); hpan('y',157.85,-1,((82.2,95.8),),z0,z1)
frame('y',134,84.6,85.8,0,2.15,'steelpaint'); door('i31','y',134,84.6,85.8,0,2.15,'steel',1,'a',txt='3.1 Хранилище азота и гелия'); frame('x',82,144.9,146.1,0,2.15,'steelpaint'); door('s5','x',82,144.9,146.1,0,2.15,'steel',-1,'a',txt='выход в галерею 0.1'); exitsign(145.5,82.18,2.42,180); exitsign(134.18,85.2,2.42,90)
def tank(cx,cy,r_,h,key,band):
    with at(cx,cy,0):
        for a in [k*math.pi/2+math.pi/4 for k in range(4)]: c_,s_=math.cos(a)*r_*.86,math.sin(a)*r_*.86; box(c_-.14,s_-.14,0,c_+.14,s_+.14,1.1,'steelpaint',.01); box(c_-.25,s_-.25,0,c_+.25,s_+.25,.03,'steelpaint')
        sph(0,0,1.15,r_,'white',(1,1,.32),56); cyl(0,0,1.15,r_,h-1.6,'white',84,solid=True); sph(0,0,h-.45,r_,'white',(1,1,.32),56); cyl(0,0,h*.62,r_+.004,.35,band,84); [cyl(0,0,z,r_+.012,.03,'steel',84) for z in (1.15,h*.45,h-.46)]
        cyl(0,0,h+r_*.25,.16,.35,'steel',24); y=-r_
        sign(0,y-.03,h*.5,1.5 if r_>2 else 1.2,.5,0,key); box(-.77 if r_>2 else -.62,y-.02,h*.5-.27,.77 if r_>2 else .62,y+.12,h*.5+.27,'black',.01)
        tube([(.5,-r_*.75,1.0),(.5,-r_*.75,.6),(.5,-r_-.35,.6),(.5,-r_-.35,1.3)],.06,'steel',16); tube([(-.5,-r_*.75,1.0),(-.5,-r_*.75,.45),(-.5,-r_-.35,.45),(-.5,-r_-.35,1.3)],.05,'steel',16); box(-.7,-r_-.42,1.3,.7,-r_-.28,1.75,'consgrey',.01); [cyl(-.45+q*.3,-r_-.43,1.52,.07,.02,'cream',22,'Y') for q in range(4)]
        a=math.radians(200); lx,ly=math.cos(a)*(r_+.12),math.sin(a)*(r_+.12); [rod((lx-.0,ly+s_*.22,.2),(lx,ly+s_*.22,h),.02,'yellow',10) for s_ in (-1,1)]; [rod((lx,ly-.22,.4+k*.3),(lx,ly+.22,.4+k*.3),.012,'yellow',8) for k in range(int((h-.5)/.3))]
        col(-r_*.72,-r_*.72,0,r_*.72,r_*.72,1.3); col(-.75,-r_-.45,0,.75,-r_,1.8)
for k in range(3): tank(140.5+k*7,87.9,2.3,7.2,f'tk{k}','pipeblue')
for k in range(3): tank(139.8+k*7,93.6,1.6,5.2,f'tk{k+3}','yellow')
for x0,y0,x1,y1 in ((137.2,84.9,137.35,95.6),(157.2,84.9,157.35,95.6),(137.2,84.75,157.35,84.9)): box(x0,y0,0,x1,y1,.22,'concrete',.01,solid=True)
[RAMPS.append([137.2,y,0,157.35,yy,.22]) for y,yy in ((84.35,84.76),)]
for x in (138,146,154): lamptube(x,84.0,H-.0,1.8,'x',2.6,12,'neutral',x==146); lamptube(x,91,H,1.8,'x',2.6,12,'neutral',False)
for x in (138,154): o2(x,82.22,.35,180); o2(x,82.22,6.4,180)
ext(148.2,82.3,0); camera(134.6,95.4,6,150); [cyl(134.2,y,z,.10,23.6,m,20,'X') for y,z,m in ((82.6,5.2,'pipeblue'),(82.6,5.6,'steel'),(82.6,6.0,'steel'))]
# ================================================================ 12 технический отдел
def tech(x0,y0,x1,y1,key,doorx,W=(),E=(),floor='epoxy',skip=''):
    global G
    G=key; H=4.2; shell(x0,y0,x1,y1,0,H,floor); wall('x',y0,x0,x1,0,H+.3,'concrete','cream',skpos='darksteel')
    if 'W' not in skip: wall('y',x0,y0,y1,0,H+.3,'concrete','cream',W,skpos='darksteel')
    else: lining('y',x0,y0+.15,y1-.15,0,H,'cream',1,W,'darksteel')
    wall('y',x1,y0,y1,0,H+.3,'cream','concrete',E,skneg='darksteel'); box(x0,55.70,3.4,x1,56.0,H+.3,'concrete',solid=True); wall('x',55.69,x0+.15,x1-.15,0,H,'cream','cream',[(doorx,doorx+1.1,2.15)],t=.02,skneg='darksteel'); exitsign(doorx+.55,55.66,2.42,0); ext(doorx+1.7,55.6,0) if False else None
    n=max(1,int((x1-x0)/4)); [lamptube(x0+(k+.5)*(x1-x0)/n,y,H,1.6,'x',1.25,7.5,'neutral',k==0 and i_==0) for k in range(n) for i_,y in enumerate([y0+2.2,(y0+y1)/2+.2,y1-2.2])]
D47=[(47,48.1,2.15)]
def inner(x,id_,txt): frame('y',x,47,48.1,0,2.15,'steelpaint'); door(id_,'y',x,47,48.1,0,2.15,'steel',1,'a',txt=txt)
tech(62.3,42,71.2,56,'t121',68.0)
sign(66.75,42.18,2.15,6.4,2.3,180,'faults',.95); box(63.4,42.15,.95,70.1,42.17,3.35,'black',.004); light(66.75,43.4,2.2,.6,5,'screen',False)
with at(66.75,44.7,0): console(0,0,5.0,3,2,0); [ochair((k-1)*1.66,1.0,0,(-5,4,8)[k]) for k in range(3)]
for x,y in ((64.0,49.0),(67.2,49.0),(64.0,52.0),(67.2,52.0)): desk(x,y,0,0,2); ochair(x,y+.9,0,3)
voprpanel(62.47,46.9,0,90); sign(71.02,47.5,1.8,2.6,1.45,270,'board2',.12); box(71.035,46.15,1.02,71.05,48.85,2.58,'steel',.004); plant(70.6,43.0,0,1.6); box(70.65,50.2,0,71.03,53.8,2.0,'consgrey',.01); [box(70.63,50.22+k*.72,.06,70.652,50.88+k*.72,1.95,'cream',.005) for k in range(5)]; COLS.append([70.6,50.2,0,71.05,53.8,2]); sign(63.9,55.66,2.3,.5,.5,0,'clock',.35)
tech(78.3,44,90,56,'t122',83.0,E=D47)
for x,k in ((81.0,0),(85.6,1)): lab_table(x,46.6,0,3.6,0,k); lab_table(x,50.2,0,3.6,0,k+1); [ochair(x+u,yy,0,5) for u in (-.8,.8) for yy in (47.5,51.1)]
sign(81.5,44.18,1.9,4.4,1.6,180,'labwall',.15); box(79.2,44.15,1.05,83.8,44.17,2.75,'walnut',.004); [rack(79.0+k*.62,54.6,0,0,k) for k in range(5)]; COLS.append([78.7,54.1,0,81.8,55.1,2.1]); voprpanel(78.47,49.0,0,90); inner(90,'t23','12.3 Мастерская криотехники')
tech(90,44,102,56,'t123',95.0,E=D47,skip='W',W=D47)
lab_table(93.0,45.0,0,4.4,180,2); lab_table(99.2,45.0,0,3.6,180,0); sign(96.2,44.18,2.45,3.6,1.3,180,'toolwall',.1)
with at(94.2,50.6,0):                                      # стенд проверки: малый криостат под колпаком
    box(-.9,-.9,0,.9,.9,.16,'steelpaint',.01); cyl(0,0,.16,.62,1.5,'inox',56,solid=True); sph(0,0,1.66,.62,'inox',(1,1,.4),40); [cyl(0,0,z,.68,.06,'steel',56) for z in (.16,1.2,1.62)]; cyl(0,0,1.86,.14,.3,'steel',24); tube([(0,0,2.1),(0,0,2.7),(1.4,0,2.7),(1.4,0,1.2)],.05,'galv',14); box(1.1,-.35,0,1.7,.35,1.2,'consgrey',.015); box(1.2,-.36,.8,1.6,-.35,1.1,'black'); box(1.25,-.365,.85,1.42,-.36,.95,'glow_green'); col(-.9,-.9,0,1.7,.9,1.8)
with at(99.4,50.8,0): box(-1.1,-.5,.78,1.1,.5,.84,'darksteel',.01); [box(sx*1.0-.05,sy*.4-.05,0,sx*1.0+.05,sy*.4+.05,.78,'steelpaint') for sx in (-1,1) for sy in (-1,1)]; cyl(-.3,0,.84,.32,.5,'inox',40); cyl(-.3,0,1.34,.36,.05,'steel',40); box(.4,-.3,.84,.95,.3,1.0,'yellow',.02); col(-1.1,-.5,0,1.1,.5,1.3)
box(90.3,53.0,3.86,101.7,53.12,4.02,'yellow',.004); box(95.9,52.9,3.55,96.4,53.22,3.86,'yellow',.02); rod((96.15,53.06,3.55),(96.15,53.06,2.5),.01,'black',6); tube([(96.15,53.06,2.5),(96.15,53.06,2.35),(96.22,53.06,2.28),(96.15,53.06,2.2)],.02,'steel',10)
for k in range(4): cyl(100.9,53.2+k*.0+k*.52,0,.12,1.45,('consgrey','pipeblue','pipered','consgrey')[k],24,bev=.02); cyl(100.9,53.2+k*.52,1.45,.05,.12,'brass',14)
box(101.0,53.0,1.0,101.05,55.0,1.05,'galv'); COLS.append([100.7,53.0,0,101.2,55.0,1.6]); inner(102,'t34','12.4 Кибербезопасность'); voprpanel(91.8,55.67,0,0)
tech(102,44,112,56,'t124',107.0,E=D47,skip='W',W=D47,floor='carpet')
sign(107,44.18,2.2,6.6,2.4,180,'cyber',.95); box(103.6,44.15,.95,110.4,44.17,3.45,'black',.004); light(107,45.4,2.2,.6,5,'screen',False)
with at(107,46.9,0): console(0,0,5.4,3,3,0); [ochair((k-1)*1.8,1.0,0,(6,-4,3)[k]) for k in range(3)]
[rack(110.9,50.0+k*.62,0,-90,k) for k in range(5)]; COLS.append([110.4,49.7,0,111.4,52.8,2.1]); [(box(x_,49.4,0,x_+.03,53.1,2.6,'steel') if False else None) for x_ in (110,)]; desk(104.4,51.6,0,90,3,('scr_card','scr_log','scr_map')); ochair(103.5,51.6,0,90); sign(111.3,54.4,.01,.01,.01,270,'clock') if False else None; box(109.95,49.45,0,110.0,53.05,2.4,'glass',solid=True); [box(109.94,y-.02,0,110.01,y+.02,2.42,'steel') for y in (49.45,51.25,53.05)]; inner(112,'t45','12.5 Консультанты')
tech(112,44,124,56,'t125',119.0,skip='W',W=D47,floor='carpet')
box(114.6,47.6,.70,120.4,49.2,.75,'walnut',.01); [box(x-.08,47.9,0,x+.08,48.9,.70,'walnut',.01) for x in (115.6,119.4)]; COLS.append([114.6,47.6,0,120.4,49.2,.76]); [ochair(115.4+i*1.4,47.0,0,180) for i in range(4)]; [ochair(115.4+i*1.4,49.85,0,0) for i in range(4)]
sign(116,44.18,1.85,3.0,1.6,180,'board1',.12); box(114.45,44.15,1.0,117.55,44.17,2.7,'steel',.004); sign(120,44.18,1.85,3.0,1.6,180,'board2',.12); box(118.45,44.15,1.0,121.55,44.17,2.7,'steel',.004); voprpanel(123.84,48.4,0,-90)
for x in (113.4,114.3): seat(x,54.9,0,'seat',0)
seat(123.2,53.6,-90,'seat',0); seat(123.2,52.7,-90,'seat',0); cyl(121.9,53.2,.40,.40,.03,'walnut',36,bev=.008); cyl(121.9,53.2,0,.2,.02,'brass',24); cyl(121.9,53.2,.02,.03,.38,'brass',14); plant(123.4,54.9,0,1.7); plant(112.7,45.0,0,1.5)
# ================================================================ 6 Научный совет, подземные комнаты (ярус −2)
G='c60'; H=3.2; shell(XL,43,78,50,Z2,H,'terrazzo'); room_walls(XL,43,78,50,Z2,H,'cream','walnut',S=[(75.8,77.0,Z2+2.15)],W=[(45.2,46.6,Z2+2.3)],skip='N'); lining('x',50,74.85,77.85,Z2,H,'cream',-1,[(75.8,77.0,Z2+2.15)])
sign(77.82,46.8,Z2+1.9,2.6,.83,270,'emblem',.35); [lampdisc(76.4,y,Z2+H,.36,1.0,5) for y in (45,48)]; plant(75.3,49.3,Z2,1.6); exitsign(76.4,49.80,Z2+2.42,0)
G='c61'; H=3.8; shell(61,36,XL,47.7,Z2,H,'carpet'); wall('x',36,61,XL,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('x',47.7,61,XL,Z2,Z2+H+.3,'walnut','concrete',skneg='brass'); wall('y',61,36,47.7,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('y',XL,36,43,Z2,Z2+H+.3,'cream','cream',[(39.6,40.8,Z2+2.15)],skneg='walnut',skpos='walnut'); lining('y',XL,43,47.55,Z2,H,'cream',-1,[(45.2,46.6,Z2+2.3)])
frame('y',XL,45.2,46.6,Z2,Z2+2.3,'walnut'); [door(f'c61{h_}','y',XL,p,q_,Z2,2.3,'wood',-1,h_,txt='6.1 Конференц-зал совета',dbl=True) for p,q_,h_ in ((45.2,45.9,'a'),(45.9,46.6,'b'))]; frame('y',XL,39.6,40.8,Z2,Z2+2.15,'walnut'); door('c612','y',XL,39.6,40.8,Z2,2.15,'wood',1,'a',txt='6.2 Комната отдыха'); exitsign(74.5,45.9,Z2+2.6,270)
cxr,cyr=67.6,41.6                                          # овальный стол на 14 мест
def ringtab(rx,ry,r0x,r0y,z,mat,n=64):
    b=bmesh.new(); P=lambda a,x_,y_,zz: b.verts.new((cxr+x_*math.cos(a),cyr+y_*math.sin(a),zz)); R_=[[P(2*math.pi*i/n,x_,y_,zz) for i in range(n)] for x_,y_,zz in ((rx,ry,z),(rx,ry,z-.06),(r0x,r0y,z-.06),(r0x,r0y,z))]
    for q in range(4):
        for i in range(n): b.faces.new((R_[q][i],R_[(q+1)%4][i],R_[(q+1)%4][(i+1)%n],R_[q][(i+1)%n]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); _add(b,mat,False)
ringtab(4.0,2.7,2.9,1.6,Z2+.75,'walnut'); ringtab(3.25,1.95,3.18,1.88,Z2+.69,'walnut'); 
for i in range(16):
    a=2*math.pi*(i+.5)/16; box(cxr+3.4*math.cos(a)-.05,cyr+2.1*math.sin(a)-.05,Z2,cxr+3.4*math.cos(a)+.05,cyr+2.1*math.sin(a)+.05,Z2+.69,'brass'); 
for i in range(14):
    a=2*math.pi*(i+.5)/14; x,y=cxr+4.62*math.cos(a),cyr+3.32*math.sin(a); nx_,ny_=math.cos(a)/4.62,math.sin(a)/3.32; ochair(x,y,Z2,math.degrees(math.atan2(-nx_,ny_)))
    px,py=cxr+3.55*math.cos(a),cyr+2.25*math.sin(a)
    with at(px,py,Z2+.75,math.degrees(math.atan2(-nx_,ny_))): box(-.11,-.08,0,.11,.22,.006,'paper'); box(-.13,-.24,0,.13,-.18,.10,'brass',.006); cyl(.22,.02,0,.032,.11,'glass',16)
COLS+=[[cxr-2.8,cyr-2.6,Z2,cxr+2.8,cyr+2.6,Z2+.76],[cxr-3.8,cyr-1.3,Z2,cxr+3.8,cyr+1.3,Z2+.76]]; cyl(cxr,cyr,Z2,.9,.05,'brass',56); cyl(cxr,cyr,Z2+.05,.55,.55,'cream',48); plant(cxr,cyr,Z2+.35,1.0)
sign(61.18,41.8,Z2+2.05,4.4,2.45,90,'slide',.9); box(61.15,39.5,Z2+.75,61.17,44.1,Z2+3.35,'brass',.004); voprpanel(61.17,46.6,Z2,90); sign(67.6,36.18,Z2+2.35,4.2,1.35,180,'emblem',.35); [sign(71.6+i*.95,36.18,Z2+2.2,.62,.62,180,('clock','clock_k','clock_u')[i],.35) for i in range(3)]; [sign(71.6+i*.95,36.18,Z2+1.73,.62,.15,180,f'tz{i}') for i in range(3)]
box(63.0,47.1,Z2,71.5,47.54,Z2+.80,'walnut',.01); box(62.95,47.05,Z2+.80,71.55,47.55,Z2+.83,'creamtop',.008); [box(63.05+i*.94,47.08,Z2+.06,63.93+i*.94,47.1,Z2+.76,'cream',.005) for i in range(9)]; COLS.append([62.95,47.03,Z2,71.55,47.55,Z2+.9]); [cyl(64+i*.13,47.3,Z2+.83,.032,.24,'glass',16) for i in range(6)]; plant(73.9,36.8,Z2,1.9); plant(61.8,36.8,Z2,1.9)
cyl(cxr,cyr,Z2+H-.32,1.5,.30,'cream',72,bev=.03); cyl(cxr,cyr,Z2+H-.335,1.42,.02,'glow_warm',72); light(cxr,cyr,Z2+H-.7,2.4,9,'warm',True); [lampdisc(x,y,Z2+H,.36,1.0,6,sh=False) for x in (62.9,72.6) for y in (37.6,45.6)]
G='c62'; H=3.2; shell(XL,33,88,43,Z2,H,'carpet'); wall('x',33,XL,88,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('x',43,78,88,Z2,Z2+H+.3,'cream','concrete',skneg='walnut'); lining('x',43,74.85,78,Z2,H,'cream',-1,[(75.8,77.0,Z2+2.15)]); wall('y',XL,33,36,Z2,Z2+H+.3,'concrete','cream',skpos='walnut'); wall('y',88,33,43,Z2,Z2+H+.3,'cream','concrete',skneg='walnut')
frame('x',43,75.8,77.0,Z2,Z2+2.15,'walnut'); door('c62','x',43,75.8,77.0,Z2,2.15,'wood',-1,'a',txt='6.2 Комната отдыха совета'); exitsign(76.4,42.83,Z2+2.42,0)
def group(x,y,z):
    box(x-1.9,y-1.6,z+.001,x+1.9,y+1.6,z+.012,'seat',.004); seat(x-1.3,y-.45,90,'chair',z); seat(x-1.3,y+.45,90,'chair',z); seat(x+1.3,y-.45,-90,'chair',z); seat(x+1.3,y+.45,-90,'chair',z); cyl(x,y,z+.40,.48,.03,'walnut',44,bev=.008); cyl(x,y,z,.24,.02,'brass',28); cyl(x,y,z+.02,.03,.38,'brass',14); COLS.append([x-.4,y-.4,z,x+.4,y+.4,z+.45]); box(x-.15,y-.1,z+.43,x+.1,y+.12,z+.437,'paper2'); cyl(x+.25,y+.1,z+.43,.035,.09,'cream',18)
group(79.6,36.2,Z2); group(84.6,36.2,Z2)
box(80.2,42.3,Z2,86.0,42.84,Z2+.92,'walnut',.01); box(80.15,42.25,Z2+.92,86.05,42.85,Z2+.96,'creamtop',.008); COLS.append([80.15,42.2,Z2,86.05,42.85,Z2+1]); box(80.5,42.45,Z2+.96,81.0,42.8,Z2+1.42,'darksteel',.03); box(80.58,42.44,Z2+1.1,80.92,42.45,Z2+1.3,'glow_warm'); [cyl(81.4+k*.12,42.6,Z2+.96,.038,.09,'cream',18) for k in range(8)]; [box(82.8+k*.55,42.5,Z2+1.6,83.3+k*.55,42.84,Z2+2.3,'walnut',.01) for k in range(6)]
for k in range(5):                                          # книжная стена
    x=XL+.17; box(87.5,34.0+k*1.6,Z2,87.84,35.55+k*1.6,Z2+2.4,'walnut',.008)
    for z_ in range(5): 
        yy=34.08+k*1.6
        while yy<35.42+k*1.6: w_=.03+.03*random.random(); h_=.22+.12*random.random(); box(87.46,yy,Z2+.14+z_*.45,87.52,yy+w_,Z2+.14+z_*.45+h_,random.choice(('binder','red','binder2','cream','walnut','black','brass')),.002); yy+=w_+.004
COLS.append([87.4,34,Z2,87.85,42,Z2+2.4]); voprpanel(74.87,34.6,Z2,90); sign(81.4,33.18,Z2+1.9,5.6,1.7,180,'alps',.12); box(78.55,33.15,Z2+1.0,84.25,33.17,Z2+2.8,'brass',.004); plant(75.4,42.3,Z2,1.7); plant(86.9,33.8,Z2,1.6)
for x in (77,81,85.4):
    for y in (35.4,40): lampdisc(x,y,Z2+H,.36,.85,6,sh=(y<36 and x==81))
cyl(82.1,39.9,Z2+.74,.55,.04,'walnut',44,bev=.008); cyl(82.1,39.9,Z2,.3,.02,'brass',28); cyl(82.1,39.9,Z2+.02,.04,.72,'brass',14); COLS.append([81.7,39.5,Z2,82.5,40.3,Z2+.78]); [ochair(82.1+1.0*math.cos(q),39.9+1.0*math.sin(q),Z2,math.degrees(q)-90) for q in (0.2,2.3,4.3)]
[box(81.9+u*.05,39.7+v*.05,Z2+.782,81.95+u*.05,39.75+v*.05,Z2+.786,('black','cream')[(u+v)%2]) for u in range(8) for v in range(8)]
PROBES+=[[74,94,0,11.8,23.8,5.2],[85,94,0,9.8,3.8,4],[85,87,0,9.8,9.8,3.6],[110,94,0,39.8,23.8,9.5],[146,89,0,23.8,13.8,9.6],[66.7,49,0,8.7,13.7,4.2],[84.1,50,0,11.4,11.7,4.2],[96,50,0,11.7,11.7,4.2],[107,50,0,9.7,11.7,4.2],[118,50,0,11.7,11.7,4.2],[67.8,41.8,6,13.4,11.4,3.8],[81.3,38,6,13,9.7,3.2],[76.4,55,12,3,9.7,3.3],[76.4,51.5,6,3,17,3.0],[120,60,-.2,79.8,8,5.9]]

