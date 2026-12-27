# ================================================================ версия 1.3: поверхность — сигнализация, молниезащита, кольцо заземления
exec(open('seti26f.py').read())
KL=lambda z: z>100
miss26=signalka([a for a in AR26 if not any(k in a[5] for k in ('Площадка','Стоянка','Вертол','Радиотел','Мачта','выход на пов'))],KL,lambda n: False)
def okna(a): return [d for d in DR27 if abs(d[2]-a[2])<1.5 and a[0]-.4<d[0]<a[3]+.4 and a[1]-.4<d[1]<a[4]+.4]
for a in AR26:
    if any(a[5].startswith(k) for k in ('С.1 ','С.2 ','С.3','С.9','С2.5','С2.1','12.2','12.4','12.5','П —','П6','П7','Коридор крыла','Гараж','Дом охл','Тамбур')):
        D=okna(a); w=(D[0][0],D[0][1]) if D else (a[0],a[1]); q=stena(a,(min(max(w[0],a[0]),a[3]),min(max(w[1],a[1]),a[4])),.16,1.40,.16,.09)
        if q: knopka(q); q2=stena(a,(q[0],q[1]),.16,2.30,.16,.12); q2 and sirena(q2)
a=next(a for a in AR26 if a[5].startswith('С.11')); q=stena(a,(78.2,60),.9,1.55,.8,.24); print('пожарный пульт совета',bool(q)); q and yashik(q,.9,.8,.16,True,'ПОЖАР','здание совета','fp',.40)
a=next(a for a in AR26 if a[5].startswith('С.10')); q=stena(a,(76,69.8),.86,.95,.62,.14); q and shina(q,'ГЗШ совета','к кольцу в земле'); print('шина совета',bool(q))
# колодцы: крышка в земле, под ней стержень и зажим для проверки
def kolodec(x,y,z=None):
    global G; z=float(HI((y,x))) if z is None else z
    cyl(x,y,z-.02,.17,.045,'galv',28); cyl(x,y,z+.02,.145,.008,'darksteel',28); box(x-.05,y-.012,z+.026,x+.05,y+.012,z+.031,'yellow'); box(x-.012,y-.05,z+.026,x+.012,y+.05,z+.031,'leaf'); CNT26['колодцы со стержнями']+=1
zp_=ZT-.15
for x,y in ((67,31),(85.5,29.5),(104,31),(104,56),(104,81),(85.5,83.5),(67,81),(67,56)): kolodec(x,y,zp_)
for x,y in ((-664.6,52.2),(-664.6,67.8),(-674.5,47.2),(-690,73.6)): kolodec(x,y,ZY)
for (cx,cy),r in (((35,118),4.6),((290,-35),11.5)):
    for k in range(3): t=.5+k*2.094; kolodec(cx+r*math.cos(t),cy+r*math.sin(t))
# молниезащита: провода по конькам, стержни, спуски по углам
G='sovx'; A_,B_=(85.5,48.6,122.30),(85.5,63.4,122.30); rod(A_,B_,.012,'galv',8)
for (ex,ey),(fx,fy),t in (((69.6,32.6),(70.555,33.555),A_),((101.4,32.6),(100.445,33.555),A_),((69.6,79.4),(70.555,78.445),B_),((101.4,79.4),(100.445,78.445),B_)):
    e_=(ex,ey,117.24); rod(t,e_,.012,'galv',8); tube([e_,(ex+(.02 if ex<80 else -.02),ey,116.98),(fx,fy,116.90),(fx,fy,107.95)],.011,'galv',8); [cyl(fx,fy,z,.024,.05,'steel',12) for z in np.arange(109.6,116.8,1.2)]
    box(fx-.05,fy-.05,108.75,fx+.05,fy+.05,108.95,'steel',.006); metka(fx,fy,108.6,'x',.05); CNT26['спуски']+=1
for p in (A_,(85.5,56,122.3),B_): cyl(p[0],p[1],p[2]-.05,.05,.1,'steel',14); rod(p,(p[0],p[1],p[2]+1.6),.010,'steel',8)
G='mast'; rod((35,118,157.6),(35,118,159.6),.016,'steel',8); CNT26['молниеприёмники']+=4
for x0,yf,d,top,no in KIO:
    G='kio'+no; Yk=lambda v: yf+d*v; cx,cy=x0+4.5,Yk(6.55); rod((cx,cy,top+3.15),(cx,cy,top+4.6),.010,'steel',8); fx,fy=x0+4.345,Yk(6.365); tube([(cx,cy,top+3.22),(cx+.12,cy+d*.18,top+3.22),(cx+.12,cy+d*.18,top+2.86),(fx,fy,top+2.8),(fx,fy,top-.4)],.010,'galv',8); box(fx-.045,fy-.045,top+.75,fx+.045,fy+.045,top+.92,'steel',.006); CNT26['молниеприёмники']+=1
    q=float(HI((Yk(-3.0),x0-1.0))); kolodec(x0-1.0,Yk(-3.0),q) if abs(q-top)<.6 else None
print('поверхность 1.3:',dict(CNT26),'| без датчика:',miss26)
