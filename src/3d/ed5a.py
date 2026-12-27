import re
s=open('build.py').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:110]); s=s.replace(a,b)
def cut(a,b,new):                       # заменить кусок от a до b (b остаётся)
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# ---- двери и кресла внутри сдвинутых групп
r("    pos=(p,c,z) if ax=='x' else (c,p,z); base=","    pos=tuple(XF[-1]@Vector((p,c,z) if ax=='x' else (c,p,z))); base=")
r("w=b-a-(.07 if dbl else .13); leaf('DOOR_'+id,w,h-.075,kind)","w=b-a-(.07 if dbl else .13); _x=XF[:]; XF[:]=[Matrix.Identity(4)]; leaf('DOOR_'+id,w,h-.075,kind); XF[:]=_x")
r("CHAIRS.append([x,y,z])","CHAIRS.append(list(XF[-1]@Vector((x,y,z))))")
# ================= ЛИФТЫ: новый блок к западу от вестибюля
r("LX=(83.5,86.5)\nfor i,cx in enumerate(LX):\n    G='lift'\n","XL=74.7; LY=(51.45,54.35); cx=0.0; OY=64.0\nLIFTS=[[XL,cy,90] for cy in LY]; STOPS=[12,6,0]\nfor i,cy in enumerate(LY):\n    G='lift'; XF.append(Matrix.Translation((XL,cy,0))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Translation((0,-OY,0)))\n")
r("    # кабина (начало координат — центр пола кабины)\n","    XF.pop()\n    # кабина (начало координат — центр пола кабины)\n")
i=s.index("for (zt,tn) in ((Z1,'−1'),(Z2,'−2'),(Z3,'−3')):"); j=s.index("# лестница Л1\n",i)
s=s[:i]+'''def landing(zt):                                         # проёмы лифтов на этаже zt
    global G
    for i,cy in enumerate(LY):
        G='lift'; XF.append(Matrix.Translation((XL,cy,0))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Translation((0,-OY,0)))
        frame('x',64.0,-.72,.72,zt,zt+2.25,'steel',t=.40,w=.10)
        for s_ in (-1,1): box(s_*.72,64.02,zt,s_*1.3,64.15,zt+3,'concrete',solid=True)
        box(-.72,64.02,zt+2.25,.72,64.15,zt+3.0,'concrete',solid=True); box(-.62,63.9,zt-.05,.62,64.17,zt+.004,'darksteel',solid=True)
        sign(0,63.79,zt+2.44,.5,.17,0,f'lift{i}',2.0,dyn=f'lift{i}'); box(-.28,63.80,zt+2.34,.28,63.86,zt+2.55,'black',.01); XF.pop()
        _x=XF[:]; XF[:]=[Matrix.Identity(4)]
        for nm in 'LR': leaf(f'LAND_{i}{nm}_{int(zt)}',.62,2.16,'lift')
        XF[:]=_x
    G='lift'; box(XL+.14,52.83,zt+.95,XL+.19,52.97,zt+1.25,'steel',.008)
for zt in (Z1,Z2,Z3): landing(zt)
'''+s[j:]
r("lifts=LX)","lifts=LIFTS,stops=STOPS,probes=PROBES)"); r("RAMPS=[]; CHAIRS=[]","RAMPS=[]; CHAIRS=[]; PROBES=[]")
# коридоры: вместо лифтов ниша
r("ops=[(76.30,77.50,z+2.15)]+[(cx-.72,cx+.72,z+2.25) for cx in LX]+north_ops","ops=[(76.30,77.50,z+2.15),(82.2,87.8,z+2.8)]+north_ops")
# ---- лифтовой холл на трёх ярусах и ниши на месте старых лифтов
r("# лестница Л1\n",'''# холл лифтов: x 74,7–78
OPW=[(cy-.72,cy+.72) for cy in LY]
def lobby(z,y1,H,floor,wm,skirt,lamps='warm'):
    global G
    G=f'lob{int(z)}'; box(XL,50,z-.3,78,y1,z-.012,'concrete',solid=True); box(XL,50,z-.012,78,y1,z,floor,solid=True); ceil_ac(XL,50,78,y1,z+H)
    wall('y',XL,50,y1,z,z+H+.3,'concrete',wm,[(a,b,z+2.25) for a,b in OPW],skpos=skirt)
    for k,y in enumerate([51.6,54.4,57.4][:3 if y1>57 else 2]): lampdisc(76.4,y,z+H,.36,1.1,6,lamps,k==1)
def alcove(z,H,floor,wm,skirt):                          # ниша 6x3 м на месте прежних лифтов
    global G
    G=f'alc{int(z)}'; box(82,64,z-.3,88,67.3,z-.012,'concrete',solid=True); box(82,63.99,z-.012,88,67.15,z,floor,solid=True); ceil_ac(82,64.15,88,67.3,z+H)
    wall('x',67.15,82,88,z,z+H+.3,wm,'concrete',skneg=skirt); wall('y',82,64,67.3,z,z+H+.3,'concrete',wm,skpos=skirt); wall('y',88,64,67.3,z,z+H+.3,wm,'concrete',skneg=skirt)
# лестница Л1
''')
# решение для яруса −1
r("corridor(Z1,'k1',72,100,3.0,[],[(98.4,99.5,Z1+2.15)]","lobby(Z1,60,3.3,'terrazzo','cream','walnut'); alcove(Z1,3.0,'carpet','walnut','brass')\ncorridor(Z1,'k1',72,100,3.0,[],[(98.4,99.5,Z1+2.15)]")
r("K1ops=[(80.65,","K1ops=[(75.7,76.9,Z1+2.15),(80.65,")
r("wall('x',50,78,90,Z1,Z1+3.9,'concrete','walnut',skpos='brass'); wall('y',78,50,60,Z1,Z1+3.9,'concrete','cream',skpos='walnut')","wall('x',50,78,90,Z1,Z1+3.9,'concrete','walnut',skpos='brass'); wall('x',50,XL,78,Z1,Z1+3.6,'concrete','walnut',skpos='brass'); wall('y',78,50,60,Z1,Z1+3.9,'cream','cream',[(52.4,59.4,Z1+2.9)],skneg='walnut',skpos='walnut')")
r("box(78+.15,50.15+i*3.27+.02,Z1+.1,78.165,50.15+i*3.27+3.23,Z1+H,'cream',.004); ","")
r("for i,y in enumerate((54.2,55.0,55.8)): seat(78.65,y,90); \nfor y in (57.6,58.4): seat(78.65,y,90)\nplant(78.6,56.7,Z1,1.5);","for x in (83.0,83.85,84.7,86.1,86.95): seat(x,66.55,0)\nplant(85.4,66.6,Z1,1.5); plant(87.5,64.75,Z1,1.3); voprpanel(82.155,65.7,Z1,90); [lampdisc(x,65.6,Z1+3.0,.34,.9,5) for x in (83.5,86.5)]\nfor y in (51.9,52.75,53.6): seat(89.3,y,-90)\n")
r("with at(79.75,55,Z1): cyl(0,0,.40","with at(84.7,65.35,Z1): cyl(0,0,.40")
r("with at(88.85,57.2,Z1):","G='v70'\nwith at(78.0,58.3,Z1,90):"); r("with at(87.45,57.2,Z1):","with at(78.0,56.7,Z1,90):")
r("with at(89.62,54.6,Z1):","with at(75.05,57.75,Z1,180):")
r("sign(89.2,54.6,Z1+1.95,1.5,.22,270,'lockers',.3); box(89.21,53.8,Z1+1.83,89.24,55.4,Z1+2.07,'walnut')","sign(75.50,57.75,Z1+1.95,1.5,.22,90,'lockers',.3); box(75.46,56.95,Z1+1.83,75.49,58.55,Z1+2.07,'walnut')")
r("sign(78.18,52.4,Z1+1.75,1.5,1.0,90,'map1',.5); box(78.15,51.6,Z1+1.2,78.175,53.2,Z1+2.3,'brass',.004)",'''sign(89.82,55.6,Z1+1.75,1.5,1.0,270,'map1',.5); box(89.835,54.8,Z1+1.2,89.85,56.4,Z1+2.3,'brass',.004)
G='v70'                                                  # барьер досмотра в проёме x=78
for a,b in ((52.4,56.2),(57.2,57.72),(58.88,59.4)):
    box(77.992,a,Z1+.05,78.008,b,Z1+2.2,'glass',solid=True); box(77.975,a,Z1,78.025,b,Z1+.06,'steel',.004); box(77.975,a,Z1+2.18,78.025,b,Z1+2.23,'steel',.004)
    for y in (a,b): box(77.97,y-.025,Z1,78.03,y+.025,Z1+2.23,'steel',.004,solid=True)
frame('x',60,75.7,76.9,Z1,Z1+2.15,'steelpaint'); door('evk1','x',60,75.7,76.9,Z1,2.15,'steel',1,'a',txt='аварийный выход в коридор К1'); exitsign(76.3,59.83,Z1+2.42,0); sign(76.3,59.60,Z1+1.35,.5,.16,0,'alarm') if False else None
sign(76.35,50.18,Z1+1.95,2.6,1.2,180,'welcome',.25); reader(77.93,57.46,Z1+1.05,-90); camera(75.1,59.6,Z1+3.3,150); ext(77.3,59.6,Z1)''')
r("dict(p=[86.6,58.9,Z1],n='ПОСТ 2","dict(p=[79.6,55.9,Z1],n='ПОСТ 2")
# ---- ярус −2
r("corridor(Z2,'k2',56,100","lobby(Z2,60,3.0,'terrazzo','cream','walnut'); alcove(Z2,3.0,'carpet','cream','walnut')\ncorridor(Z2,'k2',56,100")
r("k2ops=[(63.0,64.1,Z2+2.15),(73.5,74.6,Z2+2.15),","k2ops=[(58.9,60.0,Z2+2.15),(66.7,67.8,Z2+2.15),(74.95,77.75,Z2+2.6),")
r("for a,b,n,k in ((73.5,74.6,'72','r72')","for a,b,n,k in ((66.7,67.8,'72','r72')")
r("((56.15,62.9),(64.9,73.4),(75.3,84.9)","((56.15,58.8),(60.8,66.6),(68.5,74.9),(77.8,84.9)")
r("frame('x',60,63.0,64.1,Z2,Z2+2.15,'walnut'); door('71','x',60,63.0,64.1,","frame('x',60,58.9,60.0,Z2,Z2+2.15,'walnut'); door('71','x',60,58.9,60.0,"); r("sign(64.5,60.16,Z2+1.5,.34,.2,180,'r71')","sign(60.4,60.16,Z2+1.5,.34,.2,180,'r71')")
i=s.index("G='g72'; H=3.45; shell(70,48,78,60"); j=s.index("# ---------- 7.13 серверная охраны"); b=s[i:j]
b=b.replace("lining('y',78,48.15,59.85,Z2,H,'cream',-1)","wall('y',78,48,60,Z2,Z2+3.75,'cream','concrete',skneg='walnut')")
s=s[:i]+"XF.append(Matrix.Translation((-6.8,0,0)))\n"+b+"XF.pop()\n"+s[j:]
r("dict(p=[72.6,55.45,Z2]","dict(p=[65.8,55.45,Z2]"); r("[70,54.5,Z2,78,60,'7.2","[63.2,54.5,Z2,71.2,60,'7.2"); r("[70,48,Z2,78,54.3,'7.2а","[63.2,48,Z2,71.2,54.3,'7.2а")
r("frame('x',64,76.30,77.50,z,z+2.15,'steelpaint'); door(f'{name}_L1'","G=name; frame('x',64,76.30,77.50,z,z+2.15,'steelpaint'); door(f'{name}_L1'")
# холл −2: стены и обстановка
r("G='k2'\nfor x in (58,","""G='lob6'; wall('x',50,XL,78,Z2,Z2+3.3,'concrete','walnut',[(75.8,77.0,Z2+2.15)],skpos='brass'); lining('y',78,50.0,59.85,Z2,3.0,'cream',-1); sign(77.82,55.2,Z2+1.75,2.2,1.4,270,'dir2',.25); box(77.835,54.05,Z2+1.0,77.85,56.35,Z2+2.5,'brass',.004); plant(77.4,57.6,Z2,1.6); plant(75.3,59.2,Z2,1.4)
frame('x',50,75.8,77.0,Z2,Z2+2.15,'walnut'); door('c60','x',50,75.8,77.0,Z2,2.15,'wood',-1,'a',txt='6 Научный совет'); sign(77.35,50.17,Z2+1.5,.34,.2,180,'r60')
G='alc6'; box(82.3,66.5,Z2,86.4,67.0,Z2+.86,'walnut',.01); box(82.28,66.45,Z2+.86,86.42,67.0,Z2+.90,'creamtop',.008); COLS.append([82.28,66.4,Z2,86.42,67,Z2+.95]); box(82.6,66.6,Z2+.9,83.1,66.95,Z2+1.35,'darksteel',.03); box(82.68,66.595,Z2+1.05,83.02,66.60,Z2+1.25,'glow_warm'); [cyl(83.5+k*.12,66.7,Z2+.9,.038,.09,'cream',18) for k in range(8)]; box(85.4,66.6,Z2+.9,86.1,66.95,Z2+1.3,'steel',.02)
for x in (83.2,86.6): cyl(x,65.2,Z2+.72,.36,.03,'walnut',36,bev=.006); cyl(x,65.2,Z2,.2,.02,'steel',28); cyl(x,65.2,Z2+.02,.03,.70,'steel',14); COLS.append([x-.3,64.9,Z2,x+.3,65.5,Z2+.75])
[lampdisc(x,65.6,Z2+3.0,.34,.9,5) for x in (83.5,86.5)]; sign(85,66.98,Z2+1.9,2.4,.9,0,'cafe',.2)
G='k2'\nfor x in (58,""")
r("[80.5,60,Z1,89.5,64,'К1 — Лифтовой холл']","[74.7,50,Z1,78,60,'Лифтовой холл яруса −1'],[74.7,50,Z2,78,60,'Лифтовой холл яруса −2'],[74.7,50,0,78,56,'Лифтовой холл яруса −3'],[82,64,Z1,88,67.2,'Зона ожидания'],[82,64,Z2,88,67.2,'Буфет смены'],[82,64,0,88,67.2,'Стоянка электрокаров'],[80.5,60,Z1,89.5,64,'К1 — Коридор у вестибюля']")
r(",[82,64,0,88,67.3,'2 — Лифт']","")
open('build.py','w').write(s)
