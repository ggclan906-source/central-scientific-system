# ================================================================ охраняемый периметр совета и ограда центра посетителей (принято 25.12)
FC19=L9.FC21; GX,GY=0.0,72.2; FV19=[(-717,113.6),(-717,155),(-806,155),(-806,112),(-770,112),(-770,76),(-717,76),(-717,105.0)]
FLN=[]
from shapely.geometry import LineString as LS_
FLN=[LS_(FC19+FC19[:1]),LS_(FV19)]
WK=[('kalL8','x',15.5,20.4,21.5),('kalL7','y',213,60,61.1),('kalL4','x',101,204,205.1)]      # калитки у лестниц: изнутри открываются без ключа
def seg(P): fence(P,g='ogrC',closed=False)
seg([(0,75.6+1.35),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(203.9,101)]); seg([(205.2,101),(213,101),(213,61.2)]); seg([(213,59.9),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(21.6,15.5)]); seg([(20.3,15.5),(6,15.5),(-26,40),(-26,62),(0,62),(0,68.8)])
def stp19(hh,ax,c,a,b,z):                                     # площадка по обе стороны калитки и ступени до земли; ходят по наклонной плоскости по кромкам ступеней
    for s in (-1,1):
        w=c+s*1.25; t=z; k=0
        while k<40:
            g_=min(hh(u,w+s*.15) for u in (a,(a+b)/2,b))
            if t-g_<.03: break
            t-=.18; k+=1; q=sorted((w,w+s*.30)); box(*((a-.35,q[0],t-1.2,b+.35,q[1],t) if ax=='x' else (q[0],a-.35,t-1.2,q[1],b+.35,t)),'concrete',.01); w+=s*.30
        if k:
            w0=c+s*1.25; z1=z-.18*(k+1); w1=w0+s*.30*(k+1)
            RAMPS.append([a-.35,w0,z,b+.35,w1,z1]) if ax=='x' else XR.append([w0,a-.35,z,w1,b+.35,z1])
        print('калитка',ax,c,s,'ступеней',k)
for i_,ax,c,a,b in WK:
    G='ogrC'; m_=(a+b)/2; hh=(lambda u,w: float(HI((w,u))) if ax=='x' else float(HI((u,w)))); z_=max(hh(u,w) for u in np.linspace(a-.35,b+.35,6) for w in np.linspace(c-1.25,c+1.25,11)); B_=lambda u0,u1,z0,z1,m,w=.05,s=False: box(*((u0,c-w,z0,u1,c+w,z1) if ax=='x' else (c-w,u0,z0,c+w,u1,z1)),m,solid=s)
    B_(a-.10,a,z_-.7,z_+2.45,'darksteel',s=True); B_(b,b+.10,z_-.7,z_+2.45,'darksteel',s=True); B_(a-.1,b+.1,z_+2.14,z_+2.28,'darksteel'); B_(a-.35,b+.35,z_-1.6,z_+.02,'concrete',1.25,True); stp19(hh,ax,c,a,b,z_+.02); door(i_,ax,c,a,b,z_+.02,2.12,'steel',1,'a',txt='Калитка: выход от лестницы')
fence(FV19,g='ogrV',h=2.0,closed=False)
def cams(P,cx,cy,g):                                       # камеры на столбах с внутренней стороны, шаг до 30 м
    n=0
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b); m=max(1,round(L/30))
        if L<9: continue
        for i in range(m):
            t=(i+.08 if i==0 else i)/m; x,y=a+(c-a)*t,b+(d-b)*t; q=math.hypot(cx-x,cy-y); x+=(cx-x)/q*1.0; y+=(cy-y)/q*1.0; campost(x,y,math.degrees(math.atan2(d-b,c-a)),g); n+=1
    return n
NC=cams(FC19+FC19[:1],100,55,'ogrC'),cams(FV19,-748,112,'ogrV'); print('камер на оградах',NC)
# ---------- КПП-С: откатные ворота, калитка, пост
G='ogrC'; zc=float(HI((GY,GX))); zp=float(HI((GY+6.4,GX+4))); XF.append(XF[-1]@Matrix.Translation((GX-44,GY-56.6,0)))
for y in (53.2,59.85): box(43.86,y-.14,zc-.8,44.14,y+.14,zc+2.7,'concrete',.02,solid=True)
box(43.92,59.95,zp-.6,44.08,60.05,zp+2.3,'darksteel',solid=True); box(43.92,61.15,zp-.6,44.08,61.25,zp+2.5,'darksteel',solid=True); box(43.92,59.95,zp+2.15,44.08,61.25,zp+2.3,'darksteel'); box(43.2,59.9,zp-.4,45,61.3,zp+.01,'concrete',solid=True)
door('kalC','y',44,60.05,61.15,zp+.01,2.12,'steel',1,'a',txt='Калитка: Научный совет')
GATES.append(dict(id='gc',p=[GX+.35,GY-.1,zc+1.25],s=[.12,6.5,2.3],mv=[0,-6.4,0],r=10,grp='GATE_gc'))
XF.append(Matrix.Identity(4)); G='GATE_gc'; [box(-.05,-3.25,u-.05,.05,3.25,u+.05,'consgrey') for u in (-1.1,0,1.1)]; [box(-.05,y-.05,-1.15,.05,y+.05,1.15,'consgrey') for y in (-3.2,0,3.2)]; [box(-.012,-3.2+k*.14,-1.1,.012,-3.176+k*.14,1.1,'darksteel') for k in range(46)]; box(-.06,-.45,.35,.06,.45,.75,'yellow',.01); XF.pop()
G='kppC'; a0,a1,b0,b1=47.0,52.0,62.0,65.2; box(a0-.4,b0-1.6,zp-.8,a1+.4,b1+.4,zp+.0,'concrete',solid=True); box(a0,b0,zp,a1,b1,zp+.02,'floorc',solid=True); q=zp+.02
wall('x',b0,a0,a1,q,q+2.8,'concrete','cream',[(47.5,50.0,q+2.2,q+1.0),(50.6,51.6,q+2.1)]); wall('x',b1,a0,a1,q,q+2.8,'cream','concrete'); wall('y',a0,b0,b1,q,q+2.8,'concrete','cream',[(62.6,64.6,q+2.2,q+1.0)]); wall('y',a1,b0,b1,q,q+2.8,'cream','concrete',[(62.6,64.6,q+2.2,q+1.0)])
box(a0-.7,b0-1.4,q+2.8,a1+.7,b1+.6,q+3.05,'concrete',.03,solid=True); [box(*v,'glass',solid=True) for v in ((47.5,b0-.01,q+1,50.0,b0+.01,q+2.2),(a0-.01,62.6,q+1,a0+.01,64.6,q+2.2),(a1-.01,62.6,q+1,a1+.01,64.6,q+2.2))]
frame('x',b0,50.6,51.6,q,q+2.1,'steelpaint'); door('kppC','x',b0,50.6,51.6,q,2.1,'steel',1,'b',txt='КПП-С')
box(47.4,62.25,q,50.1,62.85,q+.80,'walnut',.01,solid=True); [(box(47.75+i*.8,62.45,q+.85,48.30+i*.8,62.49,q+1.17,'black'),sign(48.02+i*.8,62.495,q+1.01,.50,.29,180,('scr_cam','scr_card','scr_map')[i],1.0)) for i in range(3)]; ochair(48.8,63.4,q,0); lockers(48.4,65.03,q,0,4); lampdisc(49.4,63.6,q+2.8,.3,1.1,5,sh=False); sign(49.4,b0-1.42,q+2.92,1.5,.22,0,'kpp',.5); sign(46.82,65.0,q+1.55,.5,.3,270,'qКПП-С')
XF.pop(); AREAS9.append([a0+GX-44,b0+GY-56.6,q,a1+GX-44,b1+GY-56.6,'КПП-С — пост охраны Научного совета']); POSTS.append(dict(p=[GX+4.8,GY+4.2,zp],n='КПП-С · Научный совет')); lamp_post(GX+2.2,GY+10,zp-.1,-90); G='ogrC'
for y0,k in ((64.6,4),(44.9,2)): [box(61.3,y0+i*2.5-.05,ZT-.149,66.3,y0+i*2.5+.05,ZT-.142,'white') for i in range(k+1)]
# ---------- ворота центра посетителей: днём открыты, полотно отодвинуто за ограду
G='ogrV'; zv=float(HI((109.3,-717.0)))
for y in (105.0,113.6): box(-717.16,y-.16,zv-.8,-716.84,y+.16,zv+2.3,'concrete',.02,solid=True)
for u in (.15,1.05,1.95): box(-717.42,113.9,zv+u-.04,-717.34,122.2,zv+u+.04,'consgrey')
[box(-717.40,113.9+k*.14,zv+.12,-717.36,113.925+k*.14,zv+1.98,'darksteel') for k in range(60)]; col(-717.45,113.9,zv,-717.3,122.2,zv+2.1); sign(-716.82,113.6,zv+1.6,.01,.01,90,'qЦП') if False else None
box(-715.9,114.3,zv-.5,-715.8,116.9,zv+2.2,'steelpaint',.02,solid=True); sign(-715.78,115.6,zv+1.45,2.3,1.35,90,'qЦП',.3); lamp_post(-719,103.6,zv-.1,90); G='yard'

exec(open('vyshki24.py').read())
exec(open('ukaz25.py').read())
