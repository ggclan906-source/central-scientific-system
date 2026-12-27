# ================================================================ версия 1.3: общие части пожарной сигнализации, связи и заземления
SK26={}; OCC=[]; CNT26=__import__('collections').Counter()
def ks(x,y,z,w,h,a,kind,*t):                              # табличка с общим рисунком: одинаковые не плодят картинок
    k=(kind,t,round(w/h,2))
    if k in SK26: sign(x,y,z,w,h,a,SK26[k])
    else: esign(x,y,z,w,h,a,kind,*t); SK26[k]=SIGNS[-1]['key']
def _aabb26():
    A=[]
    for g,m,s,k,P in PRIM:
        if g.startswith(('DOOR_','sl','TERR','TREE','ROADS','HSE','GATE','CAR')): continue
        P=np.asarray(P); T=P.reshape(-1,3,3) if k=='t' and len(P)%3==0 else P[None]; A.append(np.c_[T.min(1),T.max(1)])
    return np.concatenate(A)
import numpy as np
BB=_aabb26()
def clg(x,y,z,rx,ry=None):                                # низ потолка над местом, если там пусто
    ry=ry or rx; m=(BB[:,0]<x+rx)&(BB[:,3]>x-rx)&(BB[:,1]<y+ry)&(BB[:,4]>y-ry)&(BB[:,5]>z+2.1)&(BB[:,2]<z+13); B=BB[m]
    if not len(B) or (B[:,2]<=z+2.1).any(): return None
    k=B[:,2].min(); big=B[B[:,2]<k+.02]; f=big[(big[:,0]<=x-rx)&(big[:,3]>=x+rx)&(big[:,1]<=y-ry)&(big[:,4]>=y+ry)]
    if not len(f) or ((f[:,3]-f[:,0])*(f[:,4]-f[:,1])).max()<=3: return None
    if any(abs(o[0]-x)<o[3]+rx and abs(o[1]-y)<o[4]+ry and abs(o[2]-k)<.6 for o in OCC): return None
    return float(k)
def near(x,y,z,rx,ry,a,R=2.6):                            # ближайшее к (x,y) свободное место на потолке комнаты a
    ry=ry or rx
    for r in np.arange(0,R,.25):
        for t in np.arange(0,6.28,.52 if r else 9):
            p,q=x+r*math.cos(t),y+r*math.sin(t)
            if not(a[0]+rx+.12<p<a[3]-rx-.12 and a[1]+ry+.12<q<a[4]-ry-.12): continue
            c=clg(p,q,z,rx,ry)
            if c is not None: return p,q,c
    return None
_FL={}
for (g_,lo_,hi_) in BX26:
    if (hi_-lo_)[0]*(hi_-lo_)[1]>2 and not g_.startswith(('DOOR','sl')): _FL.setdefault(round(float(hi_[2]),1),[]).append((g_,lo_,hi_))
def grpf(x,y,z):
    b=None
    for dz in (0,-.1,.1):
        for g,lo,hi in _FL.get(round(z+dz,1),()):
            if lo[0]<=x<=hi[0] and lo[1]<=y<=hi[1] and abs(hi[2]-z)<.06:
                s=(hi-lo)[0]*(hi-lo)[1]
                if b is None or s<b[0]: b=(s,g)
    return b[1] if b else None
def detek(x,y,c,cl):                                       # датчик дыма
    cyl(x,y,c-.018,.056,.018,'creamtop',18); cyl(x,y,c-.052,.030,.034,'creamtop',18,r2=.046); box(x+.028,y-.006,c-.030,x+.050,y+.006,c-.018,'glow_red'); OCC.append((x,y,c,.06,.06)); CNT26['датчики']+=1
def govor(x,y,c,cl):                                       # громкоговоритель в потолке
    cyl(x,y,c-.014,.115,.014,'gold' if cl else 'galv',24); cyl(x,y,c-.019,.098,.006,'black',24); [box(x-.092*math.cos(math.asin(min(1,abs(v)/.095))),y+v-.004,c-.024,x+.092*math.cos(math.asin(min(1,abs(v)/.095))),y+v+.004,c-.018,'gold' if cl else 'creamtop') for v in (-.075,-.05,-.025,0,.025,.05,.075)]; OCC.append((x,y,c,.12,.12)); CNT26['громкоговорители']+=1
WD26=[]
def stena(a,want,W,zc,H,D,n=1,edge=.18):                    # свободное место на стене комнаты a: ближе всего к want=(x,y)
    x0,y0,z,x1,y1=a[:5]; R=[]
    for nx,ny in ((1,0),(-1,0),(0,1),(0,-1)):
        o0,o1=(y0,y1) if nx else (x0,x1); L=x1-x0 if nx else y1-y0
        if L<D+.8: continue
        for u in np.arange(o0+W/2+edge,o1-W/2-edge+.01,.2):
            p=(x0 if nx>0 else x1,u) if nx else (u,y0 if ny>0 else y1); R.append((math.hypot(p[0]-want[0],p[1]-want[1]),nx,ny,p))
    R.sort(key=lambda q:q[0])
    for r,nx,ny,(x,y) in R:
        ax=0 if nx else 1; s=nx or ny
        if any(abs(d[2]-z)<1.5 and abs(d[ax]-(x,y)[ax])<.7 and abs(d[1-ax]-(x,y)[1-ax])<W/2+d[3]+.12 for d in DR26+DR27): continue
        F=[face(*((x,y+e) if nx else (x+e,y)),zz,nx,ny) for e in (-W/2+.02,0,W/2-.02) for zz in (z+zc-H/2+.08,z+zc+H/2-.08)]
        if any(q[0] is None for q in F): continue
        f,g=max(F,key=lambda q:s*q[0]); tol=.065 if H>.5 else .012
        if any(abs(q[0]-f)>tol for q in F) or abs(f-(x,y)[ax])>.40 or g.startswith(('DOOR','porog','sl')): continue
        lo=[0,0,z+zc-H/2]; hi=[0,0,z+zc+H/2]; lo[ax],hi[ax]=sorted((f+s*.02,f+s*D)); lo[1-ax],hi[1-ax]=(x,y)[1-ax]-W/2,(x,y)[1-ax]+W/2
        if ((BB[:,0]<hi[0])&(BB[:,3]>lo[0])&(BB[:,1]<hi[1])&(BB[:,4]>lo[1])&(BB[:,2]<hi[2])&(BB[:,5]>lo[2])).any(): continue
        if any(b[0]<hi[0] and b[2]>lo[0] and b[1]<hi[1] and b[3]>lo[1] and b[4]<hi[2] and b[5]>lo[2] for b in RZ26): continue
        if any(b[0]<hi[0] and b[3]>lo[0] and b[1]<hi[1] and b[4]>lo[1] and b[2]<hi[2] and b[5]>lo[2] for b in WD26): continue
        if any(abs(q['p'][ax]-f)<.15 and abs(q['p'][1-ax]-(x,y)[1-ax])<W/2+q['w']/2 and abs(q['p'][2]-z-zc)<H/2+q['h']/2 for q in SIGNS): continue
        WD26.append((*lo,*hi)); p=[x,y]; p[ax]=f; return p[0],p[1],z+zc,{(1,0):90,(-1,0):270,(0,1):180,(0,-1):0}[(nx,ny)],g
    return None
DR27=[(d['p'][0],d['p'][1],d['p'][2],d['w']) for d in DOORS]
def knopka(q,t='ПОЖАР'):                                     # ручной извещатель
    global G; G=q[4]
    with at(q[0],q[1],q[2],q[3]): box(-.055,-.045,-.06,.055,0,.06,'red' if t=='ПОЖАР' else 'yellow',.006); ks(0,-.047,0,.10,.11,0,'mcp',t)
    CNT26['кнопки' if t=='ПОЖАР' else 'пуск дыма']+=1
def sirena(q):
    global G; G=q[4]
    with at(q[0],q[1],q[2],q[3]): cyl(0,-.03,0,.055,.05,'red',22,'Y'); cyl(0,-.075,0,.036,.04,'glow_red',18,'Y')
    CNT26['сирены']+=1
def shina(q,t0,t1,n=8):                                      # главная шина заземления: медная полоса на изоляторах
    global G; G=q[4]
    with at(q[0],q[1],q[2],q[3]):
        W=.09*n+.1; [cyl(s_*(W/2-.06),-.03,0,.022,.06,'red',14,'Y') for s_ in (-1,1)]; box(-W/2,-.075,-.032,W/2,-.062,.032,'brass',.002)
        for i in range(n): u=-W/2+.095+i*.09; cyl(u,-.083,0,.013,.016,'steel',6,'Y'); tube([(u,-.09,0),(u,-.09,-.10),(u,-.03,-.24-.02*(i%3)),(u,-.012,-.46)],.010,('leaf','leaf','yellow')[i%3],8)
        ks(0,-.012,.17,.62,.16,0,'gnd',t0,t1)
    CNT26['шины заземления']+=1
def yashik(q,W,H,D,kl,t0,t1,front='rack',fh=.42):             # настенный шкаф: узел связи, пожарный пульт
    global G; G=q[4]
    with at(q[0],q[1],q[2],q[3]):
        box(-W/2,-D,-H/2,W/2,.035,H/2,'oak' if kl else 'consgrey',.008); box(-W/2+.03,-D-.012,-H/2+.03,W/2-.03,-D,H/2-.03,'walnut' if kl else 'steelpaint',.005); box(-W/2+.07,-D-.016,H/2-.10-fh,W/2-.07,-D-.010,H/2-.08,'black',.003)
        ks(0,-D-.018,H/2-.09-fh/2,W-.18,fh-.04,0,front); ks(0,-D-.015,-H/2+.14,min(W-.12,.6),.16,0,'red' if front=='fp' else 'room',t0,t1); cyl(W/2-.055,-D-.02,-.05,.012,.02,'gold' if kl else 'steel',12,'Y'); col(-W/2,-D,-H/2,W/2,0,H/2)
def metka(x,y,z,ax,s=.02):                                   # жёлто-зелёная метка на полосе
    d=.09; q=(d,0) if ax=='x' else (0,d); box(x-q[0]-.003,y-q[1]-.003,z-s,x+q[0]+.003,y+q[1]+.003,z+s,'yellow'); q=(d/3,0) if ax=='x' else (0,d/3); box(x-q[0]-.004,y-q[1]-.004,z-s,x+q[0]+.004,y+q[1]+.004,z+s,'leaf')
def polosa(x0,y0,x1,y1,z,side=0,step=6,skip=()):               # стальная полоса заземления вдоль стены
    ax='x' if abs(x1-x0)>abs(y1-y0) else 'y'; a,b=sorted((x0,x1) if ax=='x' else (y0,y1)); c=y0 if ax=='x' else x0
    for p,q in cuts26(a,b,skip):
        box(*((p,c-.003,z-.02,q,c+.003,z+.02) if ax=='x' else (c-.003,p,z-.02,c+.003,q,z+.02)),'galv')
        for t in np.arange(p+1.2,q,step): metka(*((t,c) if ax=='x' else (c,t)),z,ax)
    CNT26['полоса, м']+=int(b-a)
def cuts26(a,b,skip):
    R=[]; p=a
    for u,v in sorted(skip):
        if u>p: R.append((p,min(u,b)))
        p=max(p,v)
    if p<b: R.append((p,b))
    return R
def signalka(areas,klz,skip=lambda n:False):                 # датчики и громкоговорители по всем комнатам
    global G; miss=[]
    for a in areas:
        x0,y0,z,x1,y1,nm=a[:6]
        if skip(nm) or z<-50 or x1-x0<.9 or y1-y0<.9: continue
        lx,ly=x1-x0,y1-y0; S=lx*ly; cl=klz(z); g=grpf((x0+x1)/2,(y0+y1)/2,z) or grpf(x0+.8,y0+.8,z) or grpf(x1-.8,y1-.8,z)
        if g is None: miss.append(nm.split(' ')[0]+'·пол'); continue
        G=g; got=0
        for kind,st in (('d',9.0),('g',7.0)):
            if kind=='g' and S<9: continue
            nx,ny=max(1,round(lx/st)),max(1,round(ly/st))
            for i in range(nx):
                for j in range(ny):
                    u=x0+lx*(i+.5)/nx+(0 if kind=='d' else min(1.0,lx/6)); v=y0+ly*(j+.5)/ny+(0 if kind=='d' else min(.7,ly/6)); q=near(u,v,z,.07 if kind=='d' else .13,None,a)
                    if q: (detek if kind=='d' else govor)(*q,cl); got+=kind=='d'
        if not got: miss.append(nm.split(' ')[0])
    return miss
