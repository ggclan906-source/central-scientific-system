# ================================================================ 3.4 газгольдер гелия (решение 25.12): мягкий мешок 800 м³, подогреватель, компрессор, баллоны
G='c26'; box(142.3,96,-.3,144.3,100,-.012,'concrete',solid=True); box(142.3,96,-.012,144.3,100,0,'epoxy',solid=True); box(142.3,96.15,2.7,144.3,99.85,3.0,'concrete',solid=True); wall('y',142.3,96.15,99.85,0,3.0,'concrete','concrete'); wall('y',144.3,96.15,99.85,0,3.0,'concrete','concrete')
frame('x',96,142.7,143.9,0,2.15,'steelpaint'); door('c26','x',96,142.7,143.9,0,2.15,'steel',1,'a',txt='3.4 Газгольдер гелия'); frame('x',100,142.7,143.9,0,2.15,'steelpaint'); door('i34','x',100,142.7,143.9,0,2.15,'steel',-1,'a',txt='3.4 Газгольдер гелия'); sign(144.35,95.77,1.55,.5,.3,0,'q3.4'); lamptube(143.3,98,2.7,1.2,'y',1.0,5,'neutral',False); AREAS.append([142.3,96,0,144.3,100,'с26 — Проход в газгольдер'])
G='r34'; X0_,X1_,Y0_,Y1_,H=134,156,100,114.5,8.5; box(X0_,Y0_,-.4,X1_,Y1_,-.012,'concrete',solid=True); box(X0_,Y0_,-.012,X1_,Y1_,0,'epoxy',solid=True); box(X0_,Y0_,H,X1_,Y1_,H+.4,'concrete',solid=True)
wall('x',Y0_,X0_,X1_,0,H,'concrete','concrete',[(142.7,143.9,2.15)]); wall('x',Y1_,X0_,X1_,0,H,'concrete','concrete'); wall('y',X0_,Y0_,Y1_,0,H,'concrete','concrete'); wall('y',X1_,Y0_,Y1_,0,H,'concrete','concrete'); AREAS.append([X0_,Y0_,0,X1_,Y1_,'3.4 — Газгольдер гелия']); exitsign(143.3,100.18,2.42,180)
def bag(cx,cy,z0,a,b,h,mat):                              # надутая подушка: суперэллипсоид
    bm=bmesh.new(); N,M=72,26; sg=lambda v,p: math.copysign(abs(v)**p,v); R=[]
    for j in range(M+1):
        t=-math.pi/2+math.pi*j/M; ct,st=max(0,math.cos(t))**.55,sg(math.sin(t),.75); row=[]
        for i in range(N): f=2*math.pi*i/N; w=1+.012*math.cos(12*f)*ct; row.append(bm.verts.new((cx+a*ct*sg(math.cos(f),.62)*w,cy+b*ct*sg(math.sin(f),.62)*w,z0+h/2+h/2*st)))
        R.append(row)
    for j in range(M):
        for i in range(N): q=[R[j][i],R[j][(i+1)%N],R[j+1][(i+1)%N],R[j+1][i]]; bm.faces.new(q)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); _add(bm,mat,False)
BX,BY=142.0,108.0; bag(BX,BY,.55,6.6,5.3,6.5,'creamtop'); col(BX-6.4,BY-5.1,0,BX+6.4,BY+5.1,7.0)
box(BX-6.6,BY-5.2,.38,BX+6.6,BY+5.2,.55,'steelpaint',.02); [box(BX+u-.12,BY+v-.12,0,BX+u+.12,BY+v+.12,.38,'steelpaint') for u in (-6,-2,2,6) for v in (-4.8,0,4.8)]
for u in (-6.85,-2.3,2.3,6.85):                            # направляющая рама и верхняя площадка
    for v in (-5.5,5.5): box(BX+u-.07,BY+v-.07,0,BX+u+.07,BY+v+.07,7.7,'yellow',solid=True)
    box(BX+u-.06,BY-5.5,7.6,BX+u+.06,BY+5.5,7.74,'yellow')
for v in (-5.5,5.5): [box(BX-6.85,BY+v-.05,z,BX+6.85,BY+v+.05,z+.1,'yellow') for z in (2.6,5.1,7.62)]
[rod((BX+u,BY,7.05),(BX+u,BY,7.6),.02,'steel',10) for u in (-4,0,4)]; sign(BX,BY-5.62,3.75,3.4,1.0,0,'qГЗ')
box(BX+6.72,BY-5.62,.3,BX+6.98,BY-5.57,7.4,'white'); [box(BX+6.74,BY-5.63,.5+k*.65,BX+6.96 if k%2==0 else BX+6.86,BY-5.615,.53+k*.65,'black') for k in range(11)]; box(BX+6.66,BY-5.68,5.6,BX+7.04,BY-5.62,5.68,'red')      # указатель наполнения
# сбор: трубы от криостанции и хранилища через подогреватель в мешок; откачка компрессором в баллоны
tube([(135.0,95.7,3.4),(135.0,96.2,3.4)],.14,'pipeblue',18)
tube([(150.6,100.15,3.4),(150.6,102.2,3.4),(150.6,102.2,1.9)],.14,'pipeblue',18); box(149.9,101.8,.2,151.3,104.6,1.9,'galv',.02,solid=True); [box(149.86,101.95+k*.22,.3,151.34,102.0+k*.22,1.8,'steel') for k in range(12)]; tube([(150.6,104.4,1.9),(150.6,104.4,2.4),(149.4,104.4,2.4),(148.6,104.4,2.0)],.16,'pipeblue',18); sign(150.6,101.78,1.05,.01,.01,0,'clock') if False else None
box(152.4,101.4,0,155.2,103.4,.18,'steelpaint',.02,solid=True); cyl(153.1,102.4,.75,.42,1.1,'pipeblue',36,'X') if False else None; box(152.7,101.75,.18,154.9,103.05,1.55,'consgrey',.03,solid=True); [box(152.85+k*.7,101.735,.45,153.4+k*.7,101.75,1.35,'darksteel') for k in range(3)]; cyl(153.8,102.4,1.55,.28,.7,'pipeblue',32); tube([(152.7,102.9,1.0),(151.9,102.9,1.0),(151.9,106.0,1.0),(149.0,106.0,1.3)],.09,'pipeblue',14); tube([(154.2,102.4,2.1),(154.2,102.4,2.7),(155.5,102.4,2.7),(155.5,112.6,2.7)],.035,'steel',12)
for r in range(3):                                         # три рамы по 16 баллонов
    y0=104.6+r*2.9; box(153.5,y0-.1,0,155.6,y0+2.3,.12,'steelpaint',solid=True); col(153.5,y0-.1,0,155.6,y0+2.3,1.8)
    for i in range(4):
        for j in range(4): x_,y_=153.85+i*.45,y0+.22+j*.55; cyl(x_,y_,.12,.17,1.35,'consgrey',20,bev=.04); cyl(x_,y_,1.47,.06,.10,'brass',10)
    [box(153.5,y0-.1,z,155.6,y0-.05,z+.06,'yellow') for z in (.7,1.3)]; [box(153.5,y0+2.25,z,155.6,y0+2.3,z+.06,'yellow') for z in (.7,1.3)]; tube([(154.5,y0+1.0,1.6),(154.5,y0+1.0,1.95),(155.5,y0+1.0,1.95),(155.5,y0+1.0,2.7)],.02,'steel',8)
for x,y,f in ((141.9,100.20,180),(134.2,107,90),(155.8,104.2,270)): box(x-.12,y-.06 if f==180 else y-.12,1.45,x+.12,y+.06 if f==180 else y+.12,1.8,'yellow',.01)                                          # датчики кислорода
[lampdisc(x,y,H,.42,1.7,10,'neutral',(x==145 and y==101.6)) for x in (137,145,153) for y in (101.6,113.2)]
