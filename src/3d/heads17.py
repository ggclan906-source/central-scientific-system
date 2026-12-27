# оголовки вентиляционных шахт с глушителями и подпор лестниц (25.12)
G='vent'
def louv(x0,y0,x1,y1,z0,z1):                              # шумозащитные решётки по четырём сторонам: наклонные кассеты в раме
    for ax,c,s,a,b in (('x',y0,-1,x0,x1),('x',y1,1,x0,x1),('y',x0,-1,y0,y1),('y',x1,1,y0,y1)):
        B=lambda u0,u1,d0,d1,za,zb,m: box(*((u0,c+s*d0,za,u1,c+s*d1,zb) if ax=='x' else (c+s*d0,u0,za,c+s*d1,u1,zb)),m)
        B(a,b,-.05,0,z0,z1,'black'); n=max(3,int((z1-z0)/.24)); [B(a+.06,b-.06,0,.16,z0+(q+.1)*(z1-z0)/n,z0+(q+.42)*(z1-z0)/n,'steelpaint') for q in range(n)]
        m=max(1,round((b-a)/1.5)); [B(a+(b-a)*q/m-.05,a+(b-a)*q/m+.05,-.02,.19,z0,z1,'darksteel') for q in range(m+1)]
def pav(no,x,y,w,d,h,txt):                                # низкий павильон: бетонный цоколь, решётки, зелёная крыша
    g_=float(HI([[y,x]])[0]); x0,x1,y0,y1=x-w/2,x+w/2,y-d/2,y+d/2
    box(x0,y0,g_-3,x1,y1,g_+.7,'concrete',.04,solid=True); box(x0+.2,y0+.2,g_+.7,x1-.2,y1-.2,g_+h,'darksteel',solid=True); louv(x0+.12,y0+.12,x1-.12,y1-.12,g_+.75,g_+h-.05)
    box(x0-.45,y0-.45,g_+h,x1+.45,y1+.45,g_+h+.28,'concrete',.03,solid=True); box(x0-.3,y0-.3,g_+h+.28,x1+.3,y1+.3,g_+h+.36,'leaf',.02); sign(x,y0-.02,g_+.42,1.5,.42,0,'q'+no); return g_
for no,x,y,w,d,h in (('В4',175,10,6.4,6.4,3.0),('В5',193,10,6.4,6.4,3.0)): pav(no,x,y,w,d,h,'')
for no in ('В2','В3'):
    r=next(r for r in TP.R if r['no']==no); x,y=r['x']+r['w']/2,r['y']+r['h']/2; g_=pav(no,x,y,5.6,5.2,3.2,'')
    for u in (-.9,.9): cyl(x+u,y,g_+3.4,.42,2.4,'galv',36); cyl(x+u,y,g_+5.8,.30,.5,'darksteel',28); [cyl(x+u,y,g_+zz,.44,.05,'steel',36) for zz in (3.7,4.6,5.5)]      # глушители выхлопа дизелей
r=next(r for r in TP.R if r['no']=='В1'); x,y=r['x']+2,r['y']+2; g_=float(HI([[y,x]])[0])          # В1: аварийная труба криозоны, выброс вверх
box(x-2.4,y-2.4,g_-3,x+2.4,y+2.4,g_+1.0,'concrete',.04,solid=True); box(x-1.7,y-1.7,g_+1.0,x+1.7,y+1.7,g_+7.4,'larch',.02,solid=True); [box(x-1.76,y-1.76,g_+z_,x+1.76,y+1.76,g_+z_+.12,'steelpaint') for z_ in (1.0,3.1,5.2,7.3)]
box(x-1.25,y-1.25,g_+7.4,x+1.25,y+1.25,g_+9.0,'galv',.02); box(x-1.32,y-1.32,g_+8.9,x+1.32,y+1.32,g_+9.06,'steel'); box(x-1.15,y-1.15,g_+8.98,x+1.15,y+1.15,g_+9.07,'black'); sign(x,y-2.42,g_+.45,1.6,.45,0,'qВ1')
for x0,yf,d,top,no in KIO:                                # подпор лестниц: вентилятор под потолком домика, снаружи короб-глушитель
    G='kio'+no; Yk=lambda v: yf+d*v; z=top+2.15
    cyl(x0+2,min(Yk(5.15),Yk(5.98)),z,.46,.83,'steelpaint',40,'Y'); [cyl(x0+2,Yk(v)-.02,z,.50,.04,'darksteel',40,'Y') for v in (5.15,5.9)]; e=Yk(5.13); cyl(x0+2,e-.01,z,.12,.02,'pipered',24,'Y'); [rod((x0+2,e,z),(x0+2+.42*math.cos(a),e,z+.42*math.sin(a)),.012,'steel',8) for a in [k*math.pi/4 for k in range(8)]]; [box(x0+2-u-.02,min(Yk(5.3),Yk(5.8)),z+.44,x0+2-u+.02,max(Yk(5.3),Yk(5.8)),top+2.9,'galv') for u in (-.38,.38)]
    b0,b1=sorted((Yk(6.33),Yk(7.5))); box(x0+.9,b0,top+1.35,x0+3.1,b1,top+2.85,'steelpaint',.02,solid=True); f=Yk(7.52); [box(x0+1.0,min(f,f-d*.03),top+1.45+q*.17,x0+3.0,max(f,f-d*.03),top+1.55+q*.17,'black') for q in range(8)]; [box(x0+2+u-.04,b0+.1,top-.3,x0+2+u+.04,b1-.1,top+1.35,'steelpaint') for u in (-.9,.9)]
# ---------- защита шахт: решётка снаружи, ограда 2,4 м, камера и датчики на столбах
def fence(pts,gates=(),g='ogr',h=2.4,step=2.5,closed=True):   # ограда по рельефу; gates — [(x,y,ширина)] проём с калиткой
    global G; G=g; P=list(pts)+([pts[0]] if closed else []); n_=0
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        L=math.hypot(xb-xa,yb-ya); n=max(1,round(L/step)); ux,uy=(xb-xa)/L,(yb-ya)/L
        q=[(xa+(xb-xa)*i/n,ya+(yb-ya)*i/n) for i in range(n+1)]; zz=[float(HI([[y,x]])[0]) for x,y in q]
        for i in range(n):
            (x0,y0),(x1,y1),z0,z1=q[i],q[i+1],zz[i],zz[i+1]; mx,my=(x0+x1)/2,(y0+y1)/2
            box(x0-.04,y0-.04,z0-.5,x0+.04,y0+.04,z0+h+.12,'darksteel')
            if any(math.hypot(mx-a,my-b)<w/2+step/2-.6 for a,b,w in gates):       # калитка на замке: рама, замок, табло
                for dz in (.10,h-.02): rod((x0,y0,z0+dz),(x1,y1,z1+dz),.035,'consgrey',8)
                for t in (.04,.96): rod((x0+(x1-x0)*t,y0+(y1-y0)*t,z0),(x0+(x1-x0)*t,y0+(y1-y0)*t,z0+h),.035,'consgrey',8)
                t=.88; x,y,z=x0+(x1-x0)*t,y0+(y1-y0)*t,z0+(z1-z0)*t; box(x-.08,y-.08,z+.95,x+.08,y+.08,z+1.25,'yellow',.01)
            for dz in (.12,h*.5,h-.05): rod((x0,y0,z0+dz),(x1,y1,z1+dz),.022,'darksteel',6)
            m=max(2,int(math.hypot(x1-x0,y1-y0)/.14))
            for k in range(1,m): t=k/m; x,y,z=x0+(x1-x0)*t,y0+(y1-y0)*t,z0+(z1-z0)*t; box(x-.009,y-.009,z+.08,x+.009,y+.009,z+h,'darksteel')
            zc_=max(z0,z1)+h; COLS.append([min(x0,x1)-.06,min(y0,y1)-.06,min(z0,z1)-.4,max(x0,x1)+.06,max(y0,y1)+.06,zc_]) if min(abs(x1-x0),abs(y1-y0))<.25 else [COLS.append([x0+(x1-x0)*t-.2,y0+(y1-y0)*t-.2,min(z0,z1)-.4,x0+(x1-x0)*t+.2,y0+(y1-y0)*t+.2,zc_]) for t in np.linspace(.08,.92,8)]
            n_+=1
    return n_
def campost(x,y,az,g='ogr',hh=4.2):                       # столб: камера, прожектор вниз
    global G; G=g; z=float(HI([[y,x]])[0]); cyl(x,y,z-.4,.06,hh+.4,'darksteel',14); c,s=math.cos(math.radians(az)),math.sin(math.radians(az)); rod((x,y,z+hh-.1),(x+.7*c,y+.7*s,z+hh-.05),.03,'darksteel',10); rod((x+.45*c,y+.45*s,z+hh-.22),(x+.85*c,y+.85*s,z+hh-.34),.075,'white',14); rod((x+.85*c,y+.85*s,z+hh-.34),(x+.87*c,y+.87*s,z+hh-.346),.055,'black',14); box(x-.12,y-.12,z+hh-.02,x+.12,y+.12,z+hh+.10,'steelpaint',.02); box(x-.07,y-.07,z+1.1,x+.07,y+.07,z+1.45,'consgrey',.01)
def bars(x0,y0,x1,y1,z0,z1):
    for ax,c,a,b in (('x',y0,x0,x1),('x',y1,x0,x1),('y',x0,y0,y1),('y',x1,y0,y1)):
        n=max(2,int((b-a)/.16))
        for i in range(n+1): u=a+(b-a)*i/n; p=(u,c) if ax=='x' else (c,u); rod((*p,z0),(*p,z1),.012,'steel',6)
        for zz in np.linspace(z0+.2,z1-.2,3): box(*((a,c-.02,zz-.02,b,c+.02,zz+.02) if ax=='x' else (c-.02,a,zz-.02,c+.02,b,zz+.02)),'steel')
G='vent'
for no,x,y,w,d,h in (('В4',175,10,6.4,6.4,3.0),('В5',193,10,6.4,6.4,3.0)): g_=float(HI([[y,x]])[0]); bars(x-w/2-.12,y-d/2-.12,x+w/2+.12,y+d/2+.12,g_+.7,g_+h)
for no in ('В2','В3'): r=next(r for r in TP.R if r['no']==no); x,y=r['x']+r['w']/2,r['y']+r['h']/2; g_=float(HI([[y,x]])[0]); bars(x-2.92,y-2.72,x+2.92,y+2.72,g_+.7,g_+3.2)
r=next(r for r in TP.R if r['no']=='В1'); x,y=r['x']+2,r['y']+2; g_=float(HI([[y,x]])[0]); [box(x-1.2,y-1.2+k*.2,g_+9.07,x+1.2,y-1.17+k*.2,g_+9.12,'steel') for k in range(13)]
YARDS=[]
def yard(x0,y0,x1,y1,gx,gy): YARDS.append((x0,y0,x1,y1)); fence([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],[(gx,gy,1.3)]); G_=[campost(x0+.5,y0+.5,45),campost(x1-.5,y1-.5,225)]
yard(168.5,4.5,199.5,16.5,184,4.5)
for no,m in (('В1',5.0),('В2',5.5),('В3',5.5)): r=next(r for r in TP.R if r['no']==no); x,y=r['x']+r['w']/2,r['y']+r['h']/2; yard(x-m,y-m,x+m,y+m,x,y-m)
