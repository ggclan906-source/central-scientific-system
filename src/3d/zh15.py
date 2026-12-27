# защищённые комнаты ожидания Ж1–Ж3 (ярусы −1 и −2) и Ж7 с проходом с25 к лестнице Л7
def zhroom(no,x0,y0,x1,y1,z,g,door_,walls='SNWE'):
    global G; G=g; H=2.8; f=lambda ax,c,a,b,neg,o=(): wall(ax,c,a,b,z,z+H+.3,'concrete' if neg else 'cream','cream' if neg else 'concrete',o)
    box(x0,y0,z-.3,x1,y1,z-.012,'concrete',solid=True); box(x0,y0,z-.012,x1,y1,z,'terrazzo',solid=True); ceil_pl(x0,y0,x1,y1,z+H)
    dx,sw,a,b=door_; o=[(a,b,z+2.2)]
    if 'S' in walls: f('x',y0,x0,x1,True,o if dx=='S' else ())
    if 'N' in walls: f('x',y1,x0,x1,False)
    if 'W' in walls: f('y',x0,y0,y1,True)
    if 'E' in walls: f('y',x1,y0,y1,False,o if dx=='E' else ())
    ax,c=('x',y0) if dx=='S' else ('y',x1); G=f'{g}f'; frame(ax,c,a,b,z,z+2.2,'steelpaint'); door(g,ax,c,a,b,z,2.2,'steel',sw,'a',txt=no+' Комната ожидания',off=.06)
    s_=(b+.34,y0-.17,z+1.55,.5,.3,0) if dx=='S' else (x1+.17,b+.40,z+1.55,.5,.3,90); sign(*s_,'q'+no); G=g; AREAS.append([x0,y0,z,x1,y1,no+' — Защищённая комната ожидания'])
    cx=(x0+x1)/2; bench(cx,y1-.42,z,0,min(2.6,x1-x0-.7)); lamptube(cx,(y0+y1)/2,z+H,1.2,'x',1.1,6,'neutral',False)
    xw=x0+.15; box(xw,y0+1.7,z+1.0,xw+.16,y0+2.2,z+1.6,'white',.01); box(xw+.16,y0+1.90,z+1.18,xw+.165,y0+2.0,z+1.46,'glow_green'); box(xw+.16,y0+1.81,z+1.27,xw+.165,y0+2.09,z+1.37,'glow_green')       # аптечка
    box(xw,y0+2.6,z+1.15,xw+.09,y0+2.85,z+1.65,'red',.01); rod((xw+.12,y0+2.72,z+1.25),(xw+.12,y0+2.72,z+1.58),.02,'black',10)                                                         # телефон на пост
    [cyl(xw+.18,y0+3.2+i*.32,z,.13,1.35,'steel',24,bev=.03) for i in range(2)]; [cyl(xw+.18,y0+3.2+i*.32,z+1.35,.03,.10,'brass',12) for i in range(2)]; tube([(xw+.18,y0+3.2,z+1.42),(xw+.18,y0+3.52,z+1.42),(xw+.18,y0+3.52,z+2.3)],.012,'brass',8); col(xw,y0+3.05,z,xw+.34,y0+3.68,z+1.5)      # запас воздуха
for z,t in ((Z1,2),(Z2,1)):
    zhroom('Ж1',72.5,64,76,69,z,f'zh1{t}',('S',1,73.8,75.0),walls='NW' ); zhroom('Ж2',154,64,157.6,69,z,f'zh2{t}',('S',1,154.6,155.8),walls='NE'); zhroom('Ж3',11.5,77,15,82,z,f'zh3{t}',('E',-1,79.0,80.2),walls='SNW')
    G=f'zh2{t}'; wall('x',64,156,157.6,z,z+3.1,'concrete','cream') if t==1 else None
[box(154.6,63.85,z,155.8,64.15,z+1.1,'cream',solid=True) for z in (Z1+2.2,Z2+2.2)]; [box(14.85,79.0,z+2.2,15.15,80.2,z+3.3,'cream',solid=True) for z in (Z1,Z2,0.0)]
zhroom('Ж3',11.5,77,15,82,0.0,'zh30',('E',-1,79.0,80.2),walls='SNW')
G='c25'; box(198.5,50,Z1-.3,201.5,60,Z1-.012,'concrete',solid=True); box(198.5,50,Z1-.012,201.5,60,Z1,'terrazzo',solid=True); ceil_pl(198.5,50,201.5,60,Z1+3.0); wall('y',198.5,50,60,Z1,Z1+3.3,'concrete','cream',[(53.0,54.2,Z1+2.2)]); wall('y',201.5,55.9,60,Z1,Z1+3.3,'cream','concrete'); wall('x',50,198.5,201.4,Z1,Z1+3.3,'concrete','cream')
[lamptube(200,y,Z1+3.0,1.3,'y',1.1,6.5,'neutral',False) for y in (52.6,57)]; AREAS.append([198.5,50,Z1,201.5,60,'с25 — Проход к лестнице Л7']); exitsign(201.33,50.95,Z1+2.45,270)
frame('y',201.5,50.3,51.6,Z1,Z1+2.2,'steelpaint'); door('l7a','y',201.5,50.3,51.6,Z1,2.2,'steel',-1,'a',txt='Лестница Л7',off=.06); frame('x',60,199.4,200.6,Z1,Z1+2.2,'steelpaint'); door('c25','x',60,199.4,200.6,Z1,2.2,'steel',-1,'a',txt='с25 К лестнице Л7',off=.06)
zhroom('Ж7',195,51,198.5,56,Z1,'zh7',('E',-1,53.0,54.2),walls='SNW')
