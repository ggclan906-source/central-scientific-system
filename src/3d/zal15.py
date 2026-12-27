# ---------- зал 5
G='h5'; HT=17.0; box(24,32,Z2-.3,52,60,Z2-.012,'concrete',solid=True); box(24,32,Z2-.012,52,60,Z2,'carpet',solid=True); box(24,32,HT,52,60,HT+.3,'concrete',solid=True); box(24.15,32.15,HT-.05,51.85,59.85,HT,'black')
[box(24.35+k*1.2,32.15,HT-.45,24.41+k*1.2,59.85,HT-.05,'acoustic') for k in range(23)]; [box(24.15,33+k*3.0,HT-.52,51.85,33.12+k*3.0,HT-.40,'darksteel') for k in range(10)]   # подвесные экраны потолка
HD=((24.6,26.6),(49.4,51.4)); wall('x',60,24,52,Z2,HT+.3,'cream','plaster',[(a,b_,Z2+2.6) for a,b_ in HD],skneg='walnut'); wall('x',32,24,52,Z2,HT+.3,'concrete','cream',skpos='walnut')
wall('y',24,32,60,Z2,HT+.3,'plaster','cream',[(33.4,35.0,Z1+2.4,Z1),(54.0,55.2,Z2+2.2)],skpos='walnut'); wall('y',52,32,60,Z2,HT+.3,'cream','plaster',[(34.0,35.2,Z1+2.2,Z1),(46.75,47.85,Z2+.45+2.15,Z2+.45),(51.6,57.6,Z2+2.6,Z2+.9)],skneg='walnut')
for k,(a,b_) in enumerate(HD):
    frame('x',60,a,b_,Z2,Z2+2.6,'walnut'); m_=(a+b_)/2; [door(f'h5{k}{h_}','x',60,p,q_,Z2,2.6,'wood',1,h_,txt='5 Операционный зал',dbl=True) for p,q_,h_ in ((a,m_,'a'),(m_,b_,'b'))]; exitsign(m_,59.82,Z2+2.85,0); sign(m_+(1.5 if k==0 else -1.5),60.17,Z2+1.55,.42,.25,180,'r5')
# обшивка боковых стен: дерево до 3 м, выше звукопоглощающие щиты
for xw,s_ in ((24.15,1),(51.85,-1)):
    for a,b_,z0,z1 in (((32.2,53.9,Z2+.1,Z2+3.2),(55.3,59.8,Z2+.1,Z2+3.2),(53.9,55.3,Z2+2.28,Z2+3.2)) if s_>0 else ((32.2,46.65,Z2+.1,Z2+3.2),(47.95,51.4,Z2+.1,Z2+3.2),(46.65,47.95,Z2+2.68,Z2+3.2),(57.8,59.8,Z2+.1,Z2+3.2),(51.4,57.8,Z2+2.66,Z2+3.2),(51.4,57.8,Z2+.1,Z2+.84))):
        x0,x1=sorted((xw,xw+s_*.03)); box(x0,a,z0,x1,b_,z1,'walnut'); n_=int((b_-a)/.4); [box(*sorted((xw+s_*.03,xw+s_*.055)),0,0,0,0,'walnut') if False else box(min(xw+s_*.03,xw+s_*.055),a+(q+.15)*(b_-a)/n_,z0,max(xw+s_*.03,xw+s_*.055),a+(q+.45)*(b_-a)/n_,z1,'walnut') for q in range(n_)]
    for k in range(9):
        for q in range(4):
            if 32<32.4+k*3.05<36 and q in(1,2): continue
            x0,x1=sorted((xw,xw+s_*.07)); box(x0,32.4+k*3.05,Z2+3.5+q*1.85,x1,35.2+k*3.05,Z2+5.2+q*1.85,('consgrey','acoustic')[(k+q)%2],.02)
# окно операторских
box(51.99,51.6,Z2+.9,52.01,57.6,Z2+2.6,'glass',solid=True); [box(51.82,y-.03,Z2+.88,52.18,y+.03,Z2+2.62,'darksteel') for y in (51.6,53.6,55.6,57.6)]; [box(51.80,51.6,z_,52.20,57.6,z_+.04,'darksteel') for z_ in (Z2+.87,Z2+2.59)]
# амфитеатр: четыре площадки, подъём 0,45 м, ступени в боковых проходах
for st_ in TDS:
    x0,y0,x1,y1,z_=[(24 if v==20 else 52 if v==56 else v+4 if v<30 else v-4) if q in(0,2) else v for q,v in enumerate((st_['x0'],st_['y0'],st_['x1'],st_['y1'],Z2+st_['z']))]
    if st_['kind']=='plat': box(x0,y0,Z2,x1,y1,z_-.012,'concrete',solid=True); box(x0,y0,z_-.012,x1,y1,z_,'carpet',solid=True); box(x0,y1-.002,z_-.45,x1,y1+.012,z_,'walnut'); box(x0,y1-.05,z_,x1,y1+.014,z_+.006,'brass'); [box(27.3+k*1.5,y1+.012,z_-.30,28.0+k*1.5,y1+.018,z_-.27,'glow_warm') for k in range(14)]
    else: box(x0,y0,Z2,x1,y1,z_,'carpet'); box(x0,y1-.04,z_,x1,y1+.004,z_+.005,'yellow')
for i,y1 in enumerate((51.0,46.5,42.0,37.5)):
    for a,b_ in ((25.0,27.0),(49.0,51.0)): RAMPS.append([a,y1+.78,Z2+i*.45-.01,b_,y1-.02,Z2+(i+1)*.45])
    z_=Z2+(i+1)*.45; ya_=y1-.12; [rod((a,ya_,z_+.86),(b_,ya_,z_+.86),.022,'brass',12) or rod((a,ya_,z_+.45),(b_,ya_,z_+.45),.012,'brass',8) for a,b_ in ((27.2,48.8),)]; [rod((27.2+k*2.7,ya_,z_),(27.2+k*2.7,ya_,z_+.86),.016,'brass',10) for k in range(9)]; COLS.append([27.15,ya_-.05,z_,48.85,ya_+.05,z_+.9])
    for xr_ in (24.22,51.78): rod((xr_,y1-.3,z_+.9),(xr_,y1+1.0,z_+.45),.02,'brass',12) if not(xr_>40 and i==1) else None
# пульты: лицом к экрану (+y), оператор сидит с юга
POSN=['связь','вопр','крио','энергия','радио','физика','химия','центры','сеть','охрана','архив','погода']; npos=0
def mcc(x,y,z,n,first):                                 # ряд из n мест, каждое 1,6 м; оператор со стороны -y
    L=n*1.6
    with at(x,y,z,180):
        box(-L/2,-.60,.06,L/2,-.10,.74,'consgrey',.01); box(-L/2+.03,-.55,0,L/2-.03,-.15,.06,'black'); box(-L/2-.02,-.16,.71,L/2+.02,.40,.755,'creamtop',.012,seg=3); box(-L/2,-.60,.74,L/2,-.16,1.10,'consgrey',.02,seg=2); box(-L/2-.01,-.62,1.10,L/2+.01,-.10,1.125,'darksteel',.006)
        for s_ in (-1,1): box(s_*L/2,-.64,0,s_*(L/2+.06),.38,1.14,'walnut',.02)
        for i in range(n+1): box(-L/2+i*1.6-.02,-.16,0,-L/2+i*1.6+.02,.30,.71,'consgrey')
        for i in range(n): box(-L/2+i*1.6+.1,-.612,.16,-L/2+(i+1)*1.6-.1,-.60,.98,'consgrey',.004); [box(-L/2+i*1.6+.3,-.618,.30+q*.05,-L/2+(i+1)*1.6-.3,-.611,.32+q*.05,'black') for q in range(5)]
        col(-L/2-.06,-.64,0,L/2+.06,.36,1.12)
        for i in range(n):
            cx=-L/2+(i+.5)*1.6; k_=first+i
            for q,u in enumerate((-.42,.22)): box(cx+u-.31,-.175,.785,cx+u+.31,-.150,1.085,'black',.008); sign(cx+u,-.147,.935,.54,.265,180,('op_a','op_b','op_c','scr_log','op_d','scr_map')[(k_*2+q)%6],1.0)
            for a in range(3):
                for b_ in range(4): box(cx+.57+a*.065,-.166,.80+b_*.068,cx+.62+a*.065,-.150,.848+b_*.068,('glow_green','creamtop','glow_warm','creamtop','red','creamtop','creamtop')[(a*3+b_*5+k_)%7],.004)
            sign(cx,-.36,1.13,.01,.01,180,'clock') if False else None; box(cx-.30,-.40,1.125,cx+.30,-.37,1.235,'black',.004); sign(cx,-.368,1.18,.56,.09,180,f'pos{k_%12}',.8)
            box(cx-.24,.06,.756,cx+.20,.22,.778,'black',.006); [box(cx-.22,.075+q*.033,.777,cx+.18,.10+q*.033,.783,'cream',.002) for q in range(4)]
            if k_%2: box(cx+.42,.0,.756,cx+.64,.2,.81,'cream',.015); rod((cx+.44,.05,.84),(cx+.62,.05,.84),.018,'cream',8); [sph(cx+u,.05,.835,.027,'cream',seg=10) for u in (.44,.62)]
            else: box(cx-.62,.02,.756,cx-.41,.31,.762,'paper'); cyl(cx+.52,.16,.756,.036,.09,'cream',14)
    for i in range(n): ochair(x+(i-(n-1)/2)*1.6+random.uniform(-.08,.08),y-.92,z,180+random.uniform(-9,9))
for i,n in enumerate((13,12,11,10)): mcc(38,53.35-4.5*i,Z2+i*.45,n,npos); npos+=n
# экранная стена
box(27.2,59.35,Z2+.75,48.8,59.80,Z2+7.25,'black',.03,solid=True); [box(27.15,59.30,z_,48.85,59.36,z_+.10,'darksteel',.01) for z_ in (Z2+.72,Z2+7.16)]; [box(x-.05,59.30,Z2+.75,x+.05,59.36,Z2+7.2,'darksteel') for x in (27.2,33.3,42.7,48.8)]
for x,w_,k_ in ((30.25,5.95,'wallA'),(38,9.25,'wallB'),(45.75,5.95,'wallC')): sign(x,59.34,Z2+4.0,w_,5.72,0,k_,.95)
box(27.2,59.4,Z2,48.8,59.8,Z2+.75,'walnut',.01,solid=True)
box(28.6,59.7,Z2+7.65,47.4,59.84,Z2+8.65,'black',.02); [(sign(x,59.69,Z2+8.22,1.9,.52,0,f'tm{i}',1.2),sign(x,59.69,Z2+7.82,1.9,.24,0,f'tn{i}',.7)) for i,x in enumerate((30.2,33.3,36.4,39.6,42.7,45.8))]
for x in (30.5,38,45.5): light(x,56.6,Z2+4.6,1.5,9,'screen',False,scr=1)
for x in (27.0,32.5,38,43.5,49.0):
    for y in (40.6,46.4,52.2): cyl(x,y,HT-.95,.34,.40,'lampbody',28,r2=.20); cyl(x,y,HT-.965,.29,.02,'glow_warm',28); rod((x,y,HT-.55),(x,y,HT-.05),.012,'black',6); light(x,y,HT-1.4,4.4,13,'warm',(x,y) in ((32.5,46.4),(43.5,46.4)),far=1)
for x in (27,32.5,38,43.5,49): lampdisc(x,34.8,Z1-.32,.32,.8,5.5,'warm',True)
[camera(x,59.0,Z2+10.4,a) for x,a in ((25,-150),(51,150))]
for x in (25.2,50.8): plant(x,33.0,Z2+1.8,1.6)
voprpanel(38,32.16,Z2+1.8,180)
# ---------- 5.1 галерея для посетителей: балкон за стеклом
G='g51'; box(24,32,Z1-.3,52,38.06,Z1-.012,'concrete',solid=True); box(24,32,Z1-.012,52,38.0,Z1,'parquet',solid=True); box(24,37.9,Z1-.55,52,38.08,Z1+.10,'oak',.01,solid=True)
box(24.15,37.98,Z1+.1,51.85,38.0,HT-.05,'glass',solid=True); [box(24.15+k*2.77-.025,37.94,Z1+.1,24.15+k*2.77+.025,38.05,HT-.05,'darksteel') for k in range(11)]; box(24.15,37.92,Z1+2.6,51.85,38.06,Z1+2.66,'darksteel'); rod((24.3,37.72,Z1+1.0),(51.7,37.72,Z1+1.0),.024,'brass',12); [rod((24.6+k*2.42,37.72,Z1),(24.6+k*2.42,37.72,Z1+1.0),.014,'brass',8) for k in range(12)]; COLS.append([24.15,37.65,Z1,51.85,37.95,Z1+1.1])
for k in range(5):
    x=27.8+k*5.1; [seat(x+u,35.3,180,'leather',Z1) for u in (-.85,0,.85)]
for x in (30.5,38,45.5): sign(x,32.18,Z1+1.95,3.0,1.7,180,('ops_info','info2','vis1')[int((x-30)//7.4)],.25); box(x-1.55,32.15,Z1+1.05,x+1.55,32.17,Z1+2.85,'oak',.004)
[lampop(x,34.6,Z1+3.4,.28,.9,6.5,'warm',k%2==0) for k,x in enumerate((26.4,31,35.6,40.4,45,49.6))]; [rod((x,34.6,Z1+3.4),(x,34.6,HT-.05),.012,'gold',6) for x in (26.4,31,35.6,40.4,45,49.6)]; voprpanel(48.6,32.16,Z1,180); exitsign(24.18,34.2,Z1+2.62,90); exitsign(51.82,34.6,Z1+2.42,270)
frame('y',24,33.4,35.0,Z1,Z1+2.4,'oak'); [door(f'g51{h_}','y',24,p,q_,Z1,2.4,'oak',-1,h_,txt='5.1 Галерея для посетителей',dbl=True) for p,q_,h_ in ((33.4,34.2,'a'),(34.2,35.0,'b'))]; sign(23.83,35.7,Z1+1.5,.34,.2,270,'r51')
frame('y',52,34.0,35.2,Z1,Z1+2.2,'steelpaint'); door('g51e','y',52,34.0,35.2,Z1,2.2,'steel',1,'a',txt='с20 Второй выход галереи')
# ---------- 5.2 фойе и коридор посетителей, 10 м
G='g52'; box(14,32,Z1-.3,24,60.15,Z1-.012,'concrete',solid=True); box(14,32,Z1-.012,24,60.15,Z1,'terrazzo',solid=True); ceil_pl(14,32,24,60.15,Z1+3.4)
wall('y',14,32,60,Z1,Z1+3.7,'concrete','plaster'); wall('x',32,14,24,Z1,Z1+3.7,'concrete','plaster'); wall('x',60,14,24,Z1,Z1+3.9,'plaster','plaster',[(14.6,23.4,Z1+2.7)])
for y,k_ in ((38,'info1'),(44,'ops_info'),(48.4,'vis2'),(58.0,'info2')): sign(14.20,y,Z1+2.0,3.0,1.68,90,k_,.25); box(14.17,y-1.55,Z1+1.1,14.19,y+1.55,Z1+2.9,'oak',.004)
_z=Z2; Z2=Z1; [showcase(x,y,k%2) for k,(x,y) in enumerate(((17.0,43.2),(21.0,46.8),(17.0,50.4),(21.0,54.0)))]; Z2=_z
[lampop(x,y,Z1+3.4,.28,1.2,7,'warm',False) for x in (16.6,21.4) for y in (35,39.5,44,48.5,53,57.3) if (x,y)!=(16.6,53)]
# ---------- 7.1 операторские (шире прежнего) и проход с18
G='r71'; H=3.45; shell(52,48,61.6,60,Z2,H,'carpet'); wall('x',48,52,61.6,Z2,Z2+H+.3,'concrete','plaster',[(54.0,55.2,Z2+2.15)]); wall('x',60,52,56,Z2,Z2+3.75,'cream','plaster'); wall('y',61.6,47.85,60,Z2,Z2+H+.3,'plaster','plaster',[(51.5,52.6,Z2+2.15)]); exitsign(59.45,59.80,Z2+2.42,0)
for i,(x,y) in enumerate(((54.4,51.6),(54.4,54.2),(54.4,56.8),(57.4,51.9),(57.4,54.4),(57.4,56.9))): desk(x,y,Z2,-90,3); ochair(x+.85,y,Z2,-90); box(x-.28,y-.42,Z2+1.30,x-.25,y+.42,Z2+1.46,'black',.004) ; sign(x-.245,y,Z2+1.38,.80,.13,90,f'pos{(4,5,6,7,1,8)[i]}',.8); [rod((x-.265,y+u,Z2+.76),(x-.265,y+u,Z2+1.30),.008,'darksteel',6) for u in (-.36,.36)]
sign(58.0,48.18,Z2+1.95,3.0,1.64,180,'board2',.15); box(56.45,48.15,Z2+1.09,59.55,48.17,Z2+2.8,'steel',.004); voprpanel(57.6,59.845,Z2,0); [lampdisc(x,y,Z2+H,.36,1.0,6.5) for x in (54.2,59.0) for y in (51,54.4,57.8)]
frame('x',48,54.0,55.2,Z2,Z2+2.15,'walnut'); door('56','x',48,54.0,55.2,Z2,2.15,'wood',-1,'a',txt='5.6 Комната отдыха операторов'); frame('y',61.6,51.5,52.6,Z2,Z2+2.15,'walnut'); door('71s','y',61.6,51.5,52.6,Z2,2.15,'wood',-1,'a',txt='с18 Второй выход')
CL2.add('c18'); G='c18'; H=3.0; shell(61.6,47.7,63.2,60,Z2,H,'terrazzo'); box(63.04,50.2,Z2,63.056,59.85,Z2+3.0,'plaster'); [lampdisc(62.4,y,Z2+H,.28,.8,5,'warm',False) for y in (50,54,58)]
for i_,y_,s_ in (('c18a',47.7,1),('c18b',60,-1)): frame('x',y_,61.85,62.95,Z2,Z2+2.2,'steelpaint'); door(i_,'x',y_,61.85,62.95,Z2,2.2,'steel',s_,'a',txt='с18 Второй выход конференц-зала' if y_<50 else 'К2 Коридор яруса −2')
