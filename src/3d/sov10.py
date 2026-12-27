# Здание Научного совета, ред. 13: два этажа, классический стиль. Отметка пола первого этажа = 0 (сдвиг через XF)
def SG(n): box.__globals__['G']=n
SG('sov')
X0,X1,Y0,Y1,H,Z2F=74.7,86.0,34.0,48.0,8.4,4.8
def lathe(x,y,z,pr,mat,seg=16):
    b=bmesh.new(); R=[[b.verts.new((x+r*math.cos(2*math.pi*i/seg),y+r*math.sin(2*math.pi*i/seg),z+h)) for i in range(seg)] for r,h in pr]
    for a,c in zip(R,R[1:]):
        for i in range(seg): b.faces.new((a[i],a[(i+1)%seg],c[(i+1)%seg],c[i]))
    b.faces.new(R[0][::-1]); b.faces.new(R[-1]); _add(b,mat,False)
def ringt(x,y,z,R,r,mat,n=64): tube([(x+R*math.cos(2*math.pi*i/n),y+R*math.sin(2*math.pi*i/n),z) for i in range(n+1)],r,mat,8)
def bw(ax,c,s,a,b,z0,z1,d0,d1,m,bev=0): box(*((a,c+s*d0,z0,b,c+s*d1,z1) if ax=='x' else (c+s*d0,a,z0,c+s*d1,b,z1)),m,bev)   # выступ от стены: s — внутрь
def panel(ax,c,s,a,b,top=2.4):                         # дубовая панель с филёнками
    if b-a<.15: return
    bw(ax,c,s,a,b,0,.20,0,.05,'marbleb',.008); bw(ax,c,s,a,b,.20,top,0,.02,'oak'); bw(ax,c,s,a,b,top-.02,top+.05,0,.09,'oak',.015); bw(ax,c,s,a,b,top-.09,top-.02,0,.055,'oak',.015); bw(ax,c,s,a,b,.20,.32,0,.045,'oak',.01)
    n=max(1,round((b-a)/.95)); w=(b-a)/n
    for i in range(n+1): u=min(max(a+i*w,a+.05),b-.05); bw(ax,c,s,u-.05,u+.05,.32,top-.09,0,.045,'oak',.006)
    bw(ax,c,s,a,b,.98,1.08,0,.043,'oak',.006); bw(ax,c,s,a,b,top-.2,top-.09,0,.043,'oak',.006)
    for i in range(n):
        p,q=a+i*w+.10,a+(i+1)*w-.10
        if q-p>.12: bw(ax,c,s,p,q,.38,.92,.01,.040,'oak',.022); bw(ax,c,s,p,q,1.14,top-.26,.01,.040,'oak',.022)
def moul(ax,c,s,a,b,z0,z1,m='plaster',w=.05,d=.03):       # рамка-молдинг
    bw(ax,c,s,a,b,z0,z0+w,0,d,m,.01); bw(ax,c,s,a,b,z1-w,z1,0,d,m,.01); bw(ax,c,s,a,a+w,z0,z1,0,d,m,.01); bw(ax,c,s,b-w,b,z0,z1,0,d,m,.01)
def cornice(ax,c,s,a,b,z):
    for d,z0,z1 in ((.10,-.62,-.54),(.06,-.54,-.34),(.18,-.34,-.27),(.26,-.20,-.13),(.36,-.13,-.05),(.42,-.05,0)): bw(ax,c,s,a,b,z+z0,z+z1,0,d,'plaster',.012)
    bw(ax,c,s,a,b,z-.27,z-.20,0,.12,'plaster'); [bw(ax,c,s,a+i*.16,a+i*.16+.09,z-.27,z-.20,.12,.23,'plaster') for i in range(int((b-a)/.16))]; bw(ax,c,s,a,b,z-.46,z-.42,.055,.068,'gold')
def slab(ax,c,t,a,b,z0,z1,ops,m='plaster'):             # стена с проёмами (a,b,z0,z1), толщина наружу
    xs=sorted({a,b,*[v for o in ops for v in o[:2]]}); zs=sorted({z0,z1,*[v for o in ops for v in o[2:]]})
    for p,q in zip(xs,xs[1:]):
        for u,v in zip(zs,zs[1:]):
            if any(o[0]<=p and q<=o[1] and o[2]<=u and v<=o[3] for o in ops): continue
            box(*((p,min(c,c+t),u,q,max(c,c+t),v) if ax=='x' else (min(c,c+t),p,u,max(c,c+t),q,v)),m)
def casing(ax,c,s,a,b,z1,z0=0,m='oak',w=.16):
    for p,q in ((a-w,a),(b,b+w)): bw(ax,c,s,p,q,z0,z1+w,0,.09,m,.015)
    bw(ax,c,s,a-w-.04,b+w+.04,z1,z1+w,0,.10,m,.015); bw(ax,c,s,a-w-.10,b+w+.10,z1+w,z1+w+.10,0,.18,m,.02)
F9=open('/home/claude/css3d/furn9.py').read(); F9=F9[:F9.index('# ---------------------------------------------------------------- ярус −1')]; exec(F9)
# ================================================================ устройство комнат
LYc=(51.45,54.35)
def BXp(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
# двери: этаж, ось, линия стены, от, до, высота, вид, надпись, куда открывается
DR=[(1,'x',34,79.0,80.75,2.95,'oakg','Главный вход',-1),(1,'x',34,80.75,82.5,2.95,'oakg','Главный вход',-1),(1,'x',48,78.6,82.9,3.2,'open','',0),(1,'y',86,49.5,51.5,2.6,'oak','С.3 Зал заседаний Научного совета',1),(1,'y',74.7,45.4,46.6,2.2,'oak','С.8 Гардероб, санузлы',-1),(1,'x',58,82.8,85.2,2.7,'oakg','С.9 Коридор',1),(1,'y',86,59,60.2,2.2,'oak','С.7 Комната для прессы',1),(1,'y',86,66,67.2,2.2,'oak','С.5 Совет по связям с общественностью',1),(1,'y',86,74,75.2,2.2,'oak','С.6 Научные консультанты',1),
 (1,'x',71.5,91,92.2,2.2,'oak','С.5 – С.6',1),(1,'x',63,91,92.2,2.2,'oak','С.7 – С.5',1),(1,'y',82,73,74.4,2.2,'oak','С.4 Юристы',-1),(1,'x',78,83.3,84.7,2.3,'steel','Выход наружу',1),(1,'y',82,66.4,67.6,2.2,'oak','К лестнице Л1',1),(1,'x',70,72.5,73.7,2.2,'oak','С.10 – С.4',1),(1,'x',58,75.4,77.4,2.3,'oakg','С.10 Комната отдыха',1),(1,'x',58,79.4,80.6,2.2,'oak','С.11 Охрана',1),(1,'y',100,44,46,2.6,'oakg','Запасной выход',1),
 (2,'y',86,50,51.2,2.2,'oak','12.5 Разбор неисправностей',1),(2,'x',58,82.8,85.2,2.5,'oakg','С2.5 Коридор',1),(2,'y',86,60.4,62.2,2.3,'oak','12.2 Лаборатории ремонта',1),(2,'y',86,72.4,73.8,2.2,'oak','С2.2 Инструмент, запчасти',1),(2,'y',82,73,74.4,2.2,'oak','С2.3 Отдых инженеров',-1),(2,'y',82,66.4,67.6,2.2,'oak','К лестнице Л1',1),(2,'x',58,78,79.2,2.2,'oak','С2.6 Переговорная',1),(2,'x',45,91.5,92.7,2.2,'oak','12.4 Кибербезопасность (по карте)',-1),(2,'x',55,95,96.2,2.2,'oak','12.5 – 12.2',1),(2,'x',69,91,92.6,2.2,'oak','12.2 – С2.2',1),(2,'x',48,72.4,73.6,2.2,'oak','С2.4 Санузлы',-1),(2,'y',74.7,48.4,49.6,2.4,'open','',0),(2,'x',48,74.9,85.6,2.9,'open','',0)]
DL=[(1,'y',80,64.4,65.7,2.2,'l1','',0),(2,'y',80,64.35,65.35,2.2,'l1','',0)]
LIFTD=[(f,'y',74.7,c-.72,c+.72,2.25,'lift','',0) for f in (1,2) for c in LYc]
YE=(36.4,39.0,41.6,48.4,51.0,53.6,57.8,60.9,64.6,67.4,70.2,73.4,76.3); XN=(72.9,76.5,80.0,88.2,91.4,94.6,97.8); XS=(88.2,91.4,94.6,97.8); YW=(37.0,41.0,59.6,63.2,66.8,72.6,75.6)
WINS=[]
for f in (1,2):
    WINS+=[(f,'y',100,y-.72,y+.72,*((.45,3.6) if f==1 and y<55 else (.8,3.0) if f==1 else (.8,2.7))) for y in YE]+([(2,'y',100,44.0,46.0,.8,2.7)] if False else [])
    WINS+=[(f,'x',34,x-.8,x+.8,*((.45,3.6) if f==1 else (.8,2.7))) for x in XS]+[(f,'x',78,x-.72,x+.72,*((.8,3.0) if f==1 else (.8,2.7))) for x in XN]+([(2,'x',78,83.28,84.72,.8,2.7)] if f==2 else [])
    WINS+=[(f,'y',71,y-.6,y+.6,*((2.0,2.7) if y<50 else (.8,3.0) if f==1 else (.8,2.7))) for y in YW]
def edges(P,ins=.15):                                   # стороны комнаты по внутренней грани; s — внутрь
    n=len(P); A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)); P=P if A>0 else P[::-1]; L=[]
    for i in range(n):
        (x0,y0),(x1,y1)=P[i],P[(i+1)%n]
        L.append(['x',y0+(ins if x1>x0 else -ins),1 if x1>x0 else -1,x0,x1,y0] if y0==y1 else ['y',x0+(-ins if y1>y0 else ins),-1 if y1>y0 else 1,y0,y1,x0])
    out=[]
    for i in range(n): p,q=L[i-1],L[(i+1)%n]; a,b=sorted((p[1],q[1])); out.append((L[i][0],L[i][1],L[i][2],a,b,L[i][5]))
    return out
def inside(P,x,y):
    c=False; n=len(P)
    for i in range(n):
        (x0,y0),(x1,y1)=P[i],P[(i+1)%n]
        if (y0>y)!=(y1>y) and x<(x1-x0)*(y-y0)/(y1-y0)+x0: c=not c
    return c
def tiles(P):                                           # прямоугольники, из которых состоит комната
    E=edges(P); xs=sorted({round(e[1],3) for e in E if e[0]=='y'}); ys=sorted({round(e[1],3) for e in E if e[0]=='x'}); I=[]
    for e in E:
        pass
    def ins(x,y):                                        # внутри с учётом отступа
        return inside(P,x,y) and all(inside(P,x+dx,y+dy) for dx in(-.14,.14) for dy in(-.14,.14))
    return [(p,u,q,v) for p,q in zip(xs,xs[1:]) for u,v in zip(ys,ys[1:]) if ins((p+q)/2,(u+v)/2)]
def rects(P): return [r for r in tiles(P) if r[2]-r[0]>.02 and r[3]-r[1]>.02]
def casing2(ax,c,s,a,b,z1,z0=0,w=.10,m='oak'):
    for p,q in ((a-w,a),(b,b+w)): bw(ax,c,s,p,q,z0,z1+w,0,.03,m,.006)
    bw(ax,c,s,a-w,b+w,z1,z1+w,0,.033,m,.006); bw(ax,c,s,a-w-.03,b+w+.03,z1+w,z1+w+.04,0,.06,m,.01)
def spans(a,b,ops,w=.14):
    o=sorted((q[0]-w,q[1]+w) for q in ops); r=[]; p=a
    for u,v in o:
        if u>p+.05: r.append((p,u))
        p=max(p,v)
    if b>p+.05: r.append((p,b))
    return r
def wains(ax,c,s,a,b,h=1.0):
    bw(ax,c,s,a,b,0,.12,0,.022,'marbleb'); bw(ax,c,s,a,b,.12,h,0,.016,'oak'); bw(ax,c,s,a,b,h,h+.045,0,.036,'oak',.008); n=max(1,round((b-a)/1.1)); [bw(ax,c,s,a+i*(b-a)/n-.004,a+i*(b-a)/n+.004,.12,h,.0155,.0172,'black') for i in range(1,n)]
def simplecorn(ax,c,s,a,b,z): bw(ax,c,s,a,b,z-.16,z-.09,0,.05,'plaster',.012); bw(ax,c,s,a,b,z-.09,z,0,.12,'plaster',.014)
def lampc(x,y,h,e=1.2,r=6.5,sh=False,R=.26): cyl(x,y,h-.05,R,.05,'gold',36); lathe(x,y,h-.17,((.08,0),(R*.75,.02),(R*.9,.07),(R*.9,.12)),'opal',36); light(x,y,h-.45,e,r,'warm',sh)
def room(no,name,P,f,H,floor,style,lamps=()):
    SG('sov%d'%len(AR10))
    z0=0 if f==1 else Z2F; XF.append(XF[-1]@Matrix.Translation((0,0,z0)))
    for x0,y0,x1,y1 in rects(P):
        if floor=='check':
            box(x0,y0,-.05,x1,y1,-.012,'concrete',solid=True); fr=.35; nx=max(1,round((x1-x0-2*fr)/.86)); ny=max(1,round((y1-y0-2*fr)/.86)); tw=(x1-x0-2*fr)/nx; th=(y1-y0-2*fr)/ny
            [box(x0+fr+i*tw,y0+fr+j*th,-.012,x0+fr+(i+1)*tw,y0+fr+(j+1)*th,0,'marblew' if (i+j)%2 else 'marbleb') for i in range(nx) for j in range(ny)]
            for q in ((x0,y0,x1,y0+fr),(x0,y1-fr,x1,y1),(x0,y0+fr,x0+fr,y1-fr),(x1-fr,y0+fr,x1,y1-fr)): box(*q[:2],-.012,*q[2:],0,'marbler')
        else: box(x0,y0,-.05,x1,y1,0,floor,solid=True)
        box(x0,y0,H,x1,y1,H+.05,'plaster')
        if style=='full':
            for e_,w_ in ((.75,.10),(1.05,.05)): [box(*q,'plaster',.012) for q in ((x0+e_,y0+e_,H-.045,x1-e_,y0+e_+w_,H),(x0+e_,y1-e_-w_,H-.045,x1-e_,y1-e_,H),(x0+e_,y0+e_,H-.045,x0+e_+w_,y1-e_,H),(x1-e_-w_,y0+e_,H-.045,x1-e_,y1-e_,H))]
            ringt((x0+x1)/2,(y0+y1)/2,H,1.6 if x1-x0>12 else 1.1,.045,'plaster',72); ringt((x0+x1)/2,(y0+y1)/2,H,2.4 if x1-x0>12 else 1.35,.022,'gold',72)
    for ax,c,s,a,b,pl in edges(P):
        D=[d for d in DR+LIFTD+DL if d[0]==f and d[1]==ax and abs(d[2]-pl)<.05 and d[3]>=a-.3 and d[4]<=b+.3]; W=[w for w in WINS if w[0]==f and w[1]==ax and abs(w[2]-pl)<.05 and w[3]>=a and w[4]<=b]
        ops=[(d[3],d[4],0,d[5]) for d in D]+[tuple(w[3:7]) for w in W]
        m='tilew' if style=='wet' else 'plaster'
        slab(ax,c,-s*.07,a,b,0,H,ops,m)
        for d in D:
            if d[6] in('oak','oakg','steel'): casing2(ax,c,s,d[3],d[4],d[5])
            elif d[6]=='open': casing2(ax,c,s,d[3],d[4],d[5]) if not(f==2 and d[4]-d[3]>5) else None
        for w in W: casing2(ax,c,s,w[3],w[4],w[6],w[5]); bw(ax,c,s,w[3]-.14,w[4]+.14,w[5]-.05,w[5],-.02,.12,'marblew',.012)
        dd=[(d[3],d[4]) for d in D]; lw=[(w[3],w[4]) for w in W if w[5]<(2.4 if style=='full' else 1.0)]
        if style=='full':
            [panel(ax,c,s,p,q,2.4) for p,q in spans(a,b,dd+lw)]; [bw(ax,c,s,u-.13,v+.13,0,.40 if W[0][5]<.6 else .74,0,.022,'oak') for u,v in lw]
            for p,q in spans(a,b,dd+lw,.3):
                if q-p>.7: moul(ax,c,s,p+.05,q-.05,2.7,H-.75)
            cornice(ax,c,s,a,b,H)
        elif style=='half':
            [wains(ax,c,s,p,q) for p,q in spans(a,b,dd+lw)]; [wains(ax,c,s,u-.14,v+.14,.70 if W[0][5]>.6 else .4) for u,v in lw]; simplecorn(ax,c,s,a,b,H)
        else: bw(ax,c,s,a,b,H-.06,H,0,.06,'plaster',.01)
    for l in lamps: lampc(l[0],l[1],H,*(l[2:]))
    XF.pop(); AR10.append([min(p[0] for p in P),min(p[1] for p in P),z0,max(p[0] for p in P),max(p[1] for p in P),(no+' — '+name) if no else name])
AR10=[]
def openings():                                          # откосы, двери и окна в толще стен
    for f,ax,c,a,b,h,k,t,sw in DR+LIFTD:
        z0=0 if f==1 else Z2F; ex=(ax,c) in(('x',34),('x',78),('y',100)); lo,hi=(-.40,.15) if (ax,c)==('x',34) else (-.15,.40) if ex else (-.151,.151)
        if (ax,c)==('x',34): lo,hi=-.40,0
        if (ax,c) in(('x',48),) and b-a>4 or (ax,c)==('y',74.7) and f==1 and k!='lift' and a<48: lo,hi=(0,.151) if ax=='x' else (-.151,0)
        if k!='lift':
            for q in ((a-.02,a,z0,z0+h),(b,b+.02,z0,z0+h),(a-.02,b+.02,z0+h,z0+h+.02)): bw(ax,c,1,q[0],q[1],q[2],q[3],lo,hi,'oak' if k!='open' or h<3.1 else 'marbler')
        (box(a-.02,c+lo-.02,z0-.2,b+.02,c+hi+.02,z0,'marbler',solid=True) if ax=='x' else box(c+lo-.02,a-.02,z0-.2,c+hi+.02,b+.02,z0,'marbler',solid=True))
        if k in('oak','oakg','steel'):
            fc=-.20 if (ax,c)==('x',34) else .22 if ex else (.07 if b-a<=1.5 else 0)*(1 if sw>0 else -1)
            for q in ((a,a+.06,z0,z0+h),(b-.06,b,z0,z0+h),(a+.06,b-.06,z0+h-.07,z0+h)): bw(ax,c,1,*q,fc-.07,fc+.07,'oak',.004)
            i='sc%d'%len(DOORS); kk='oak' if k=='steel' else k; off=-.20 if (ax,c)==('x',34) else .22 if ex else 0; sg=1 if sw>0 else -1
            if b-a>1.5: m=(a+b)/2; door(i+'a',ax,c+off-sg*.0,a,m,z0,h,kk,sw,'a',txt=t,dbl=True,off=.0); door(i+'b',ax,c+off,m,b,z0,h,kk,sw,'b',txt=t,dbl=True,off=.0)
            else: door(i,ax,c+off,a,b,z0,h,kk,sw,'a',txt=t,off=.07 if not ex else 0)
    for f,ax,c,a,b,u,v in WINS:
        z0=0 if f==1 else Z2F; o=1 if c in(100,78) else -1
        for q in ((a-.02,a,u,v),(b,b+.02,u,v),(a-.02,b+.02,v,v+.02),(a-.02,b+.02,u-.02,u)): bw(ax,c,o,*q[:2],z0+q[2],z0+q[3],-.15,.40,'plaster')
        for p in (a+.025,(a+b)/2,b-.025): bw(ax,c,o,p-.03,p+.03,z0+u,z0+v,.17,.24,'oak')
        n=max(1,round((v-u)/.85)); [bw(ax,c,o,a,b,z0+u+(v-u)*i/n-.022+(.02 if i==0 else -.02 if i==n else 0),z0+u+(v-u)*i/n+.022+(.02 if i==0 else -.02 if i==n else 0),.175,.235,'oak') for i in range(n+1)]; bw(ax,c,o,a,b,z0+u,z0+v,.20,.21,'glass')
# ================================================================ наружные стены и крыша
def skin():
    HT=8.95
    for ax,c,o,a,b in (('y',100,1,33.6,78.4),('x',78,1,70.6,100.4),('y',71,-1,33.6,78.4),('x',34,-1,70.6,74.7),('x',34,-1,86,100.4)):
        ops=[(d[3],d[4],(0 if d[0]==1 else Z2F),(0 if d[0]==1 else Z2F)+d[5]) for d in DR if d[1]==ax and d[2]==c]+[(w[3],w[4],w[5]+(0 if w[0]==1 else Z2F),w[6]+(0 if w[0]==1 else Z2F)) for w in WINS if w[1]==ax and w[2]==c]
        slab(ax,c+o*.25,o*.15,a,b,-.9,HT,[q for q in ops if q[1]>a and q[0]<b],'facade')
    slab('x',33.62,-.02,74.7,86,H-.02,HT,[],'facade'); slab('x',33.62,-.02,74.7,86,-.9,0,[],'facade')
    for ax,c,o,a,b in (('y',100.4,1,33.6,78.4),('x',78.4,1,70.6,100.4),('y',70.6,-1,33.6,78.4),('x',33.6,-1,70.6,100.4)):
        dd=[(d[3],d[4]) for d in DR if d[1]==ax and d[2]==round(c-o*.4,2) and d[0]==1]
        for p,q in spans(a-.05,b+.05,dd,.0): bw(ax,c,o,p,q,-.9,.42,0,.07,'plinth',.01)
        bw(ax,c,o,a-.05,b+.05,4.28,4.5,0,.06,'marblew',.012); bw(ax,c,o,a-.05,b+.05,HT-.55,HT-.35,0,.08,'marblew',.015); bw(ax,c,o,a-.1,b+.1,HT-.35,HT,0,.18,'marblew',.02)
        for f,x_,c_,u,v,k,l in WINS:
            if x_==ax and c_==round(c-o*.4,2): z0=0 if f==1 else Z2F; casing2(ax,c,o,u,v,z0+l,z0+k,.13,'marblew'); bw(ax,c,o,u-.2,v+.2,z0+k-.1,z0+k,0,.14,'marblew',.015)
    e=1.0; x0,x1,y0,y1=70.6-e,100.4+e,33.6-e,78.4+e; zr=HT+5.2; xm=(x0+x1)/2; w=(x1-x0)/2; box(x0,y0,HT-.02,x1,y1,HT+.02,'oak'); [box(*q,'darksteel',.01) for q in ((x0-.05,y0-.05,HT,x1+.05,y0+.05,HT+.18),(x0-.05,y1-.05,HT,x1+.05,y1+.05,HT+.18),(x0-.05,y0,HT,x0+.05,y1,HT+.18),(x1-.05,y0,HT,x1+.05,y1,HT+.18))]
    A,B,C,D_=(x0,y0,HT+.17),(x1,y0,HT+.17),(x1,y1,HT+.17),(x0,y1,HT+.17); U,V_=(xm,y0+w,zr),(xm,y1-w,zr); [poly(q,'slate') for q in ((A,B,U),(B,C,V_,U),(C,D_,V_),(D_,A,U,V_))]
    for p,q in ((A,U),(B,U),(C,V_),(D_,V_),(U,V_)): rod(p,q,.07,'darksteel',8)
    for x,y in ((76.0,60),(96,66)): box(x-.7,y-.5,HT+1,x+.7,y+.5,HT+4.9,'plinth',.02); box(x-.8,y-.6,HT+4.9,x+.8,y+.6,HT+5.05,'marblew',.02)
    # портик главного входа
    for x in (77.9,83.6): box(x-.45,30.75,-.15,x+.45,31.65,.12,'plinth',.01); lathe(x,31.2,.12,((.38,0),(.38,.08),(.31,.14),(.33,.2),(.28,.26)),'marblew',32); lathe(x,31.2,.38,[(.28-.035*(t**1.8),t*3.0) for t in np.linspace(0,1,10)],'marblew',32); lathe(x,31.2,3.38,((.25,0),(.30,.05),(.28,.10),(.38,.22)),'marblew',32); box(x-.42,30.78,3.6,x+.42,31.62,3.72,'marblew',.01)
    box(77.3,30.6,3.72,84.2,33.62,4.22,'facade'); [box(*q,'marblew',.015) for q in ((77.2,30.5,4.22,84.3,33.62,4.38),(77.25,30.55,3.72,84.25,33.62,3.80))]; box(77.35,30.65,3.70,84.15,33.6,3.72,'oak'); lampc(80.75,32.2,3.70,1.6,7); sign(80.75,30.58,4.0,4.6,.32,0,'sovhead',.5)
    [box(x-.12,33.42,2.2,x+.12,33.6,2.75,'gold',.02) or box(x-.09,33.38,2.25,x+.09,33.44,2.6,'opal',.02) for x in (78.35,83.15)]
# ================================================================ перекрытия, лифты, лестница Л1
box(71.4,34.4,4.34 if False else 4.45,74.6,49.7,4.74,'concrete',solid=True); box(86.2,34.2,4.45,99.8,77.8,4.74,'concrete',solid=True); box(74.8,48.2,4.45,85.9,57.9,4.74,'concrete',solid=True); box(71.2,70.2,4.45,85.8,77.8,4.74,'concrete',solid=True); box(71.2,56.1,4.45,75.8,70.1,4.74,'concrete',solid=True); box(75,58.1,4.45,85.8,63.8,4.74,'concrete',solid=True); box(80.2,63.8,4.45,85.8,70.2,4.74,'concrete',solid=True)
for zf,hh in ((0,3.5),(Z2F,3.4)): XF.append(XF[-1]@Matrix.Translation((0,0,zf))); wall('y',80.0,64.0,70.15,0,hh+.1,'plaster','concrete',[(64.4,65.7,2.2) if zf==0 else (64.35,65.35,2.2)]); casing2('y',80.15,1,*((64.4,65.7) if zf==0 else (64.35,65.35)),2.2); casing2('y',79.85,-1,*((64.4,65.7) if zf==0 else (64.35,65.35)),2.2); door('L1top' if zf==0 else 'L1up','y',80,*((64.4,65.7) if zf==0 else (64.35,65.35)),0,2.2,'oak',1,'a',txt='Л1 Лестница',off=.0); XF.pop()
box(80-.15,64,3.6,80.15,70.15,4.8,'plaster'); wall('y',76.0,63.88,70.12,0,8.4,'plaster','plaster',t=.26); wall('x',64.0,75.88,80.12,0,8.4,'plaster','plaster',t=.26); wall('x',70.0,75.88,80.12,0,8.4,'plaster','plaster',t=.26); box(76.15,64.15,8.15,79.85,69.85,8.4,'plaster')
SG('sov'); box(76.15,64.15,-.02,79.85,65.88,.004,'terrazzo',solid=True); ya=65.88; N1=13; t1,r1=.25,2.4/13
for fl,(xa,xb) in enumerate(((76.15,77.85),(78.15,79.85))):
    z=fl*2.4; a=ya if fl==0 else ya+12*t1; d=1 if fl==0 else -1
    for k in range(12): y=a+d*k*t1; box(xa,min(y,y+d*t1),z+(k+1)*r1-r1-.03,xb,max(y,y+d*t1),z+(k+1)*r1-.012,'concrete'); box(xa,min(y-d*.02,y+d*t1),z+(k+1)*r1-.012,xb,max(y-d*.02,y+d*t1),z+(k+1)*r1,'terrazzo')
    b=a+d*12*t1; Q=[(xa,a,z-.16),(xb,a,z-.16),(xb,b,z+2.4-.2),(xa,b,z+2.4-.2)]; poly(Q,'plaster'); poly(Q[::-1],'plaster')
    for xs in (xa,xb): Q=[(xs,a,z-.16),(xs,b,z+2.2),(xs,b,z+2.4-.18),(xs,a,z+r1)]; poly(Q,'plaster'); poly(Q[::-1],'plaster')
    xr=xb-.05 if fl==0 else xa+.05; rod((xr,a,z+1.05),(xr,b,z+3.35),.028,'gold',12); [rod((xr,a+d*(k+.5)*t1,z+(k+1)*r1),(xr,a+d*(k+.5)*t1,z+1.05+(k+.5)/12*2.3),.011,'black',8) for k in range(12)]
    p=XF[-1]@Vector((0,0,0)); RAMPS.append([xa,a,p.z+z,xb,b,p.z+z+2.4])
box(76.15,68.88,2.2,79.85,69.85,2.39,'concrete',solid=True); box(76.15,68.88,2.39,79.85,69.85,2.4,'terrazzo',solid=True); box(76.15,64.15,4.6,79.85,65.88,4.79,'concrete',solid=True); box(76.15,64.15,4.79,79.85,65.88,4.8,'terrazzo',solid=True); [rod((77.8,y,h),(78.2,y,h),.028,'gold',12) for y,h in ((68.9,3.4),(65.86,5.85))]; rod((76.2,65.86,5.85),(77.8,65.86,5.85),.028,'gold',12); rod((76.2,65.86,5.35),(77.8,65.86,5.35),.014,'black',8); [rod((76.25+i*.25,65.86,4.8),(76.25+i*.25,65.86,5.85),.011,'black',8) for i in range(7)]
lampc(78,69.3,8.15,1.1,6); lampc(78,65.0,4.6,1.0,5); lampc(78,65,8.15,.9,5)
p=XF[-1]@Vector((0,0,0)); RAMPS.append([74.7,36.0,p.z,76.95,36.0+28*.33,p.z+4.8])
SG('sovd'); openings(); SG('sovx'); skin(); SG('sova')
# ================================================================ вестибюль С.1
# ---- пол: мрамор шашками, фриз
box(X0,Y0,-.3,X1,Y1,-.02,'concrete')
nx,ny=12,15; tw=(X1-X0-.9)/nx; th=(Y1-Y0-.9)/ny
for i in range(nx):
    for j in range(ny): x=X0+.45+i*tw; y=Y0+.45+j*th; box(x,y,-.02,x+tw,y+th,0,'marblew' if (i+j)%2 else 'marbleb')
for q in ((X0,Y0,X1,Y0+.45),(X0,Y1-.45,X1,Y1),(X0,Y0+.45,X0+.45,Y1-.45),(X1-.45,Y0+.45,X1,Y1-.45)): box(*q[:2],-.02,*q[2:],0,'marbler')
box(79.55,34.6,.0,81.95,57.2,.012,'runner'); [box(x-.03,34.6,.012,x+.03,57.2,.0135,'gold') for x in (79.70,81.80)]
# ---- стены
DO=(79.0,82.5,0,3.0); WN=[(77.45,78.45,1.2,6.7),(83.15,84.15,1.2,6.7),(79.0,82.5,3.45,6.7)]
slab('x',Y0,-.4,X0,X1,0,H,[DO]+WN); slab('x',Y1,.07,X0,X1,0,H,[(78.6,82.9,0,3.2),(74.9,85.6,Z2F,7.7)]); slab('y',X1,.07,Y0,Y1,0,H,[]); slab('y',X0,-.07,Y0,Y1,0,H,[(45.4,46.6,0,2.2)])
for a,b,z0,z1 in WN+[DO]:                              # переплёты
    n=max(2,round((b-a)/.55)); [box(a+i*(b-a)/n-.022,Y0-.22,z0,a+i*(b-a)/n+.022,Y0-.16,z1,'oak') for i in range(n+1)] if z0 else None
    if z0: m=round((z1-z0)/.8); [box(a,Y0-.22,z0+i*(z1-z0)/m-.02,b,Y0-.16,z0+i*(z1-z0)/m+.02,'oak') for i in range(m+1)]; box(a,Y0-.195,z0,b,Y0-.185,z1,'glass')
pass
casing('x',Y0,1,79.0,82.5,6.7); [casing('x',Y0,1,a,b,6.7,1.2) for a,b in ((77.45,78.45),(83.15,84.15))]; bw('x',Y0,1,79.0,82.5,3.0,3.45,-.3,.04,'oak',.01); [bw('x',Y0,1,a-.25,b+.25,1.10,1.2,0,.2,'marblew',.02) for a,b in ((77.45,78.45),(83.15,84.15))]
[panel('x',Y0,1,a,b,1.05) for a,b in ((76.9,77.25),(77.45,78.45),(83.15,84.15))]; panel('x',Y0,1,84.35,X1); 
panel('y',X1,-1,Y0,Y1); panel('x',Y1,-1,83.1,X1); panel('x',Y1,-1,77.1,78.4); panel('y',X0,1,46.8,Y1); casing('x',Y1,-1,78.6,82.9,3.2); casing('y',X0,1,45.4,46.6,2.2)
pass
[moul('y',X1,-1,a,b,2.75,7.4) for a,b in ((34.4,36.6),(41.9,44.0),(44.4,47.6))]; moul('y',X1,-1,37.0,41.5,2.75,7.4); [moul('x',Y1,-1,a,b,3.6,4.35) for a,b in ((77.2,78.3),(83.2,85.7))]
[moul('y',X0,1,a,b,z0,7.4) for a,b,z0 in ((34.4,37.2,1.2),(37.6,41.0,3.6),(41.4,44.6,5.6))]
for q in (('x',Y0,1,X0,X1),('x',Y1,-1,X0,X1),('y',X0,1,Y0,Y1),('y',X1,-1,Y0,Y1)): cornice(*q,H)
bw('x',Y1,-1,X0,X1,Z2F-.42,Z2F-.30,0,.07,'plaster',.01); bw('x',Y1,-1,X0,X1,Z2F-.30,Z2F-.08,0,.05,'plaster'); bw('x',Y1,-1,X0,X1,Z2F-.08,Z2F+.02,0,.16,'marblew',.02); bw('x',Y1,-1,X0,X1,Z2F-.21,Z2F-.17,.05,.062,'gold')
# ---- потолок: кессоны
box(X0-.1,Y0-.3,H+.42,X1+.1,Y1+.1,H+.6,'plaster'); cx,cy=4,5; wx=(X1-X0)/cx; wy=(Y1-Y0)/cy
for i in range(cx+1): x=X0+i*wx; box(x-.22,Y0,H,x+.22,Y1,H+.42,'plaster',.02)
for j in range(cy+1): y=Y0+j*wy; box(X0,y-.22,H,X1,y+.22,H+.42,'plaster',.02)
for i in range(cx):
    for j in range(cy):
        a,b,c,d=X0+i*wx+.22,Y0+j*wy+.22,X0+(i+1)*wx-.22,Y0+(j+1)*wy-.22
        for t,z0,z1 in ((.10,H+.12,H+.42),(.20,H+.26,H+.42)): [box(*q,'plaster',.015) for q in ((a,b,z0,c,b+t,z1),(a,d-t,z0,c,d,z1),(a,b,z0,a+t,d,z1),(c-t,b,z0,c,d,z1))]
        [box(*q,'gold') for q in ((a+.10,b+.10,H+.245,c-.10,b+.125,H+.26),(a+.10,d-.125,H+.245,c-.10,d-.10,H+.26),(a+.10,b+.10,H+.245,a+.125,d-.10,H+.26),(c-.125,b+.10,H+.245,c-.10,d-.10,H+.26))]; u,v=(a+c)/2,(b+d)/2
        if (i,j) not in((1,2),(2,2)): lathe(u,v,H+.34,((.05,0),(.16,.02),(.24,.05),(.26,.08)),'plaster',20)
# ---- колонны
for x,y in ((78.0,36.1),(84.9,36.1),(78.0,46.9),(84.9,46.9)):
    box(x-.42,y-.42,0,x+.42,y+.42,.16,'marbleb',.01); top=7.45
    lathe(x,y,.16,((.40,0),(.42,.04),(.42,.08),(.36,.12),(.35,.16),(.39,.20),(.385,.25),(.33,.30)),'gold',40); lathe(x,y,.46,[(.315-.045*(t**1.8),t*(top-.46)) for t in np.linspace(0,1,14)],'marbler',44)
    lathe(x,y,top,((.27,0),(.30,.03),(.28,.06),(.28,.16),(.33,.24),(.36,.27)),'gold',40)
    for sx in (-1,1):
        for sy in (-1,1): cyl(x+sx*.27-.05,y+sy*.27,top+.22,.105,.10,'gold',22,'X',bev=.012); sph(x+sx*.27+(.055*sx),y+sy*.27,top+.22,.035,'gold')
    box(x-.40,y-.40,top+.30,x+.40,y+.40,top+.38,'gold',.012); box(x-.36,y-.36,top+.38,x+.36,y+.36,H,'plaster',.015); box(x-.42,y-.42,H-.14,x+.42,y+.42,H,'plaster',.02)
# ---- лестница: мраморные ступени, дорожка, балясины
N=28; tr=.33; ri=Z2F/N; sx0,sx1=X0,76.95; ys=36.0
for k in range(N):
    y=ys+k*tr; z=(k+1)*ri; box(sx0,y,z-ri,sx1,y+tr,z-.04,'marblew'); box(sx0,y-.035,z-.04,sx1+.05,y+tr,z,'marblew',.012); box(75.15,y-.04,z,76.45,y+tr,z+.012,'runner'); box(75.15,y-.045,z-ri+.012,76.45,y-.036,z,'runner'); rod((75.08,y+tr-.02,z+.03),(76.52,y+tr-.02,z+.03),.012,'gold',10)
ye=ys+N*tr; box(sx0,ye,Z2F-.22,77.2,Y1,Z2F-.03,'plaster',solid=True); box(sx0,ye-.03,Z2F-.03,77.25,Y1,Z2F,'marblew',.01,solid=True); box(sx0,ye,Z2F-.30,77.22,ye+.12,Z2F-.03,'plaster',.01); box(75.15,ye,Z2F,76.45,50.4,Z2F+.012,'runner')
def side(m,x,a,b,o):                                     # боковая стенка под лестницей
    P=[(x,a,0),(x,b,0),(x,b,(b-ys)/tr*ri-o),(x,a,max(0,(a-ys)/tr*ri-o))]; poly(P,m); poly(P[::-1],m)
side('oak',sx1,ys+.35,ye,.05); bw('y',sx1,1,ys+.25,ye,0,.2,0,.03,'marbleb',.006)
for i in range(9):
    a=ys+.9+i*.93; b=a+.75; hz=lambda y:(y-ys)/tr*ri-.35
    if hz(a)>.45: P=[(a,.30),(b,.30),(b,hz(b)),(a,hz(a))]; Q=[(a+.07,.37),(b-.07,.37),(b-.07,hz(b)-.10),(a+.07,hz(a)-.04)]; [rod((sx1+.012,*p),(sx1+.012,*q),.02,'oak',8) for p,q in zip(P,P[1:]+P[:1])]; f=[(sx1+.022,*p) for p in Q]; poly(f,'oak')
box(sx1-.1,ye-.02,0,sx1+.02,ye+.02,Z2F-.2,'oak') ; box(sx0,ye-.03,0,sx1,ye,Z2F-.2,'plaster')
BAL=((.045,0),(.045,.06),(.022,.09),(.030,.13),(.052,.24),(.044,.34),(.020,.46),(.026,.50),(.018,.54),(.022,.72),(.040,.76),(.040,.82))
for k in range(N): [lathe(sx1-.02,ys+k*tr+u,(k+1)*ri,BAL,'marblew',12) for u in (.08,.245)]
def rail(p,q):
    d=Vector(q)-Vector(p); L=d.length; b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=(.12,L,.07),verts=b.verts); bmesh.ops.bevel(b,geom=list(b.edges),offset=.022,segments=3,profile=.5,affect='EDGES'); b.transform(Matrix.Translation((Vector(p)+Vector(q))/2)@d.to_track_quat('Y','Z').to_matrix().to_4x4()); _add(b,'oak',False)
rail((sx1-.02,ys+.1,.86+ri*.3+ri),(sx1-.02,ye,.86+Z2F))
def newel(x,y,z,h=1.15): box(x-.11,y-.11,z,x+.11,y+.11,z+h,'oak',.012); box(x-.14,y-.14,z+h,x+.14,y+.14,z+h+.05,'oak',.012); lathe(x,y,z+h+.05,((.05,0),(.05,.03),(.10,.09),(.11,.15),(.08,.22),(.02,.26)),'gold',20)
newel(sx1-.02,ys-.12,0,1.12); newel(sx1-.02,ye+.12,Z2F)
[lathe(77.1,ye+.35+i*.165,Z2F,BAL,'marblew',12) for i in range(14)]; box(77.04,ye+.2,Z2F+.82,77.16,Y1,Z2F+.90,'oak',.02)
[lathe(77.45+i*.165,Y1-.06,Z2F,BAL,'marblew',12) for i in range(50)]; box(77.1,Y1-.12,Z2F+.82,X1,Y1,Z2F+.90,'oak',.02); newel(77.12,Y1-.08,Z2F)
rod((X0+.09,ys+.2,ri*2+.75),(X0+.09,ye,Z2F+.85),.025,'gold',12)
# ---- люстра
ux,uy=81.2,41.1; rod((ux,uy,5.0),(ux,uy,H+.42),.022,'gold',10); lathe(ux,uy,H+.02,((.06,0),(.22,.06),(.28,.16),(.30,.4)),'gold',28); lathe(ux,uy,4.86,((.02,0),(.10,.06),(.13,.14),(.05,.26),(.09,.36),(.14,.46),(.05,.62),(.05,1.5),(.11,1.6),(.05,1.75)),'gold',28)
for R_,z,n in ((1.35,5.45,16),(.85,6.25,10)):
    ringt(ux,uy,z,R_,.028,'gold',72); ringt(ux,uy,z+.09,R_,.012,'gold',72)
    for i in range(n):
        a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); tube([(ux+r*c,uy+r*s,z+h) for r,h in ((.05,.25),(R_*.35,-.02),(R_*.7,-.06),(R_,0))],.013,'gold',8); x,y=ux+R_*c,uy+R_*s; lathe(x,y,z+.03,((.03,0),(.07,.03),(.075,.05),(.02,.06)),'gold',14); cyl(x,y,z+.08,.018,.13,'marblew',10); lathe(x,y,z+.21,((.012,0),(.026,.03),(.022,.07),(.004,.12)),'glow_warm',10); a2=a+math.pi/n; [sph(ux+R_*math.cos(a2),uy+R_*math.sin(a2),z-.07-.07*q,.022+.006*(q==2),'crystal',seg=8) for q in range(3)]
    light(ux,uy,z+.5 if R_>1 else z+.6,3.4 if R_>1 else 2.0,13,'warm',R_>1)
for i in range(4): a=math.pi/4+i*math.pi/2; light(ux+1.5*math.cos(a),uy+1.5*math.sin(a),5.2,1.1,9,'warm',False)
# ---- бра
def sconce(ax,c,s,u,z):
    P=lambda d,v,h: (v,c+s*d,h) if ax=='x' else (c+s*d,v,h)
    bw(ax,c,s,u-.07,u+.07,z-.22,z+.16,0,.03,'gold',.012)
    for q in (-1,1): tube([P(.03,u,z-.08),P(.12,u+q*.06,z-.12),P(.16,u+q*.15,z-.05),P(.16,u+q*.15,z+.02)],.010,'gold',8); x,y,_=P(.16,u+q*.15,0); cyl(x,y,z+.02,.015,.10,'marblew',10); lathe(x,y,z+.10,((.085,0),(.05,.15)),'shade',18)
    light(*P(.35,u,z+.12),1.0,4.2,'warm',False)
for v in (35.6,41.7,44.2): sconce('y',X1,-1,v,3.35)
sconce('x',Y1,-1,77.8,3.2) if False else None; sconce('x',Y1,-1,83.75,3.2); sconce('y',X0,1,37.4,3.3); sconce('y',X0,1,41.2,5.2)
# ---- стойка дежурного, досмотр
box(83.05,42.0,0,83.75,45.2,1.02,'oak',.01); box(82.98,41.92,1.02,83.86,45.28,1.08,'marbleb',.012); box(83.02,41.97,0,83.78,45.23,.12,'marbleb'); panel('y',83.05,-1,42.02,45.18,.98); panel('x',42.0,-1,83.1,83.72,.98); box(83.75,42.1,.70,84.35,45.1,.75,'oak',.008)
box(83.9,43.1,.75,83.94,43.62,1.10,'black',.01); sign(83.945,43.36,.93,.46,.27,90,'scr_cam',1.0); box(83.9,43.75,.75,83.94,44.27,1.10,'black',.01); sign(83.945,44.01,.93,.46,.27,90,'scr_card',1.0)
box(84.02,42.35,.752,84.32,42.75,.757,'paper',rot=('Z',8)); box(84.04,42.80,.752,84.34,43.0,.757,'paper'); box(84.0,42.3,.750,84.36,43.06,.7515,'binder2'); lathe(84.2,44.55,.75,((.035,0),(.045,.08),(.045,.09)),'marblew',18); lathe(84.2,44.55,.75,((.075,0),(.08,.01)),'marblew',22)
lathe(83.42,44.75,1.08,((.09,0),(.09,.015),(.02,.03),(.014,.30)),'gold',22); box(83.32,44.55,1.36,83.52,44.95,1.44,'greenglass',.035,seg=3); light(83.42,44.75,1.34,.6,2.2,'warm',False)
def arm(x,y,a,m='leather'):                           # клубное кресло, лицом на −y
    with at(x,y,0,a):
        box(-.40,-.40,.14,.40,.40,.34,m,.05,seg=3); box(-.28,-.42,.32,.28,.24,.48,m,.06,seg=4); box(-.40,.20,.30,.40,.44,.98,m,.10,seg=5); [box(s_*.42,-.42,.16,s_*.28,.36,.66,m,.07,seg=4) for s_ in (-1,1)]; [lathe(s_*.33,v,0,((.022,0),(.04,.10),(.045,.15)),'oak',12) for s_ in (-1,1) for v in (-.33,.35)]; [[sph(-.24+i*.16,.196,.56+j*.15,.013,'gold',seg=8) for i in range(4)] for j in range(3)]
arm(85.35,37.9,-90); arm(85.35,40.1,-90); lathe(85.35,39.0,0,((.22,0),(.22,.02),(.05,.05),(.035,.3),(.05,.52),(.30,.55),(.30,.58)),'oak',36); box(85.2,38.85,.58,85.5,39.1,.592,'paper2'); lathe(85.45,39.15,.58,((.03,0),(.04,.08)),'marblew',16)
with at(84.75,43.7,0,-90): lathe(0,0,0,((.26,0),(.26,.03),(.05,.06),(.035,.40)),'gold',24); box(-.26,-.26,.42,.26,.26,.52,'leather',.04,seg=4); box(-.25,.22,.62,.25,.30,1.12,'leather',.04,seg=4); box(-.03,.2,.45,.03,.27,.7,'oak'); box(-.24,.24,.55,.24,.31,.65,'leather',.02)
for x in (79.45,82.05): box(x-.07,38.62,0,x+.07,39.08,2.35,'oak',.015); box(x-.08,38.65,.9,x+.08,39.05,.93,'gold'); box(x-.10,38.58,0,x+.10,39.12,.15,'marbleb',.01)
box(79.36,38.58,2.35,82.14,39.12,2.50,'oak',.02); box(79.30,38.52,2.50,82.20,39.18,2.56,'oak',.02); box(80.66,38.57,2.40,80.84,38.582,2.45,'glow_green')
box(82.5,37.7,0,83.25,39.9,.92,'oak',.02); box(82.45,37.65,.92,83.3,39.95,.97,'marbleb',.01); box(82.55,38.3,.97,83.2,39.3,1.45,'oak',.03); [box(82.6,y,1.0,83.15,y+.012,1.36,'black') for y in (38.292,39.297)]
# ---- часы, картина, герб, растения
box(85.55,45.7,0,X1-.05,46.2,.5,'oak',.02); box(85.62,45.76,.5,X1-.05,46.14,1.65,'oak',.015); box(85.54,45.68,1.65,X1-.05,46.22,2.25,'oak',.02); box(85.50,45.64,2.25,X1-.05,46.26,2.33,'oak',.02); sign(85.532,45.95,1.95,.46,.46,270,'clock',.3); box(85.61,45.83,.62,85.62,46.07,1.55,'black'); cyl(85.60,45.95,.85,.07,.012,'gold',24,'X'); rod((85.6,45.95,.9),(85.6,45.95,1.5),.006,'gold')
PW=4.0; PH=PW/3.3; yc,zc=39.25,4.75; sign(X1-.055,yc,zc,PW,PH,270,'alps2',.12); [bw('y',X1,-1,yc-PW/2-d,yc+PW/2+d,zc-PH/2-d,zc-PH/2,0,.11,'gold',.02) or bw('y',X1,-1,yc-PW/2-d,yc+PW/2+d,zc+PH/2,zc+PH/2+d,0,.11,'gold',.02) or bw('y',X1,-1,yc-PW/2-d,yc-PW/2,zc-PH/2,zc+PH/2,0,.11,'gold',.02) or bw('y',X1,-1,yc+PW/2,yc+PW/2+d,zc-PH/2,zc+PH/2,0,.11,'gold',.02) for d in (.16,)]; box(X1-.05,yc-PW/2,zc-PH/2,X1-.02,yc+PW/2,zc+PH/2,'black')
rod((X1-.02,yc,zc+PH/2+.3),(X1-.35,yc,zc+PH/2+.42),.012,'gold'); cyl(X1-.35,yc-.5,zc+PH/2+.42,.03,1.0,'gold',14,'Y'); light(X1-.6,yc,zc+PH/2+.3,.9,3.2,'warm',False)
box(79.7,Y1-.016,3.67,81.8,Y1,4.37,'oak',.004); sign(80.75,Y1-.02,4.02,1.9,.64,0,'emblem',.4)
def pot(x,y,h): lathe(x,y,0,((.17,0),(.26,.10),(.29,.30),(.25,.44),(.29,.48)),'gold',28); plant(x,y,.06,h)
[pot(x,y,h) for x,y,h in ((85.4,34.8,1.9),(85.45,47.4,1.8),(78.15,45.95,1.4) if False else (77.6,47.55,1.3))]
# ================================================================ комнаты первого этажа
room('С.2','Лифтовой холл',BXp(74.7,48,11.3,10),1,4.25,'check','full'); AR10.append([74.7,34,0,86,48,'С.1 — Парадный вестибюль'])
def sconces(L):
    for q in L: sconce(*q)
sconces([('y',85.85,-1,49.0,3.0),('y',85.85,-1,52.4,3.0),('y',85.85,-1,56.6,3.0),('x',48.15,1,76.2,3.0),('x',48.15,1,84.4,3.0)])
def chand(x,y,zc,R=.62,n=8,hc=4.25):                     # малая люстра
    rod((x,y,zc),(x,y,hc),.014,'gold',8); lathe(x,y,hc-.08,((.05,0),(.12,.04),(.14,.08)),'gold',24); lathe(x,y,zc-.14,((.015,0),(.06,.04),(.08,.1),(.03,.2),(.07,.3),(.03,.4)),'gold',24); ringt(x,y,zc,R,.018,'gold',56)
    for i in range(n): a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); tube([(x+c*.04,y+s*.04,zc+.12),(x+c*R*.55,y+s*R*.55,zc-.05),(x+c*R,y+s*R,zc)],.010,'gold',8); cyl(x+c*R,y+s*R,zc+.01,.045,.02,'gold',14); cyl(x+c*R,y+s*R,zc+.03,.014,.09,'marblew',10); lathe(x+c*R,y+s*R,zc+.12,((.10,0),(.055,.16)),'shade',18)
    light(x,y,zc+.25,2.3,9,'warm',False)
chand(80.5,53,3.35); arm(77.6,48.75+.0,180) if False else None
[arm(85.35,y,-90) for y in (53.4,55.3)]; lathe(85.35,54.35,0,((.22,0),(.22,.02),(.05,.05),(.035,.3),(.05,.52),(.30,.55),(.30,.58)),'oak',36); pot(85.3,57.4,1.8); pot(75.4,57.4,1.8); pot(75.4,48.7,1.5)
box(79.6,57.55,1.9,81.0,57.60,1.9,'gold') if False else None
def pic(ax,c,s,u,z,w,key='alps2',ar=3.3,e=.1):
    h=w/ar; bw(ax,c,s,u-w/2-.09,u+w/2+.09,z-h/2-.09,z+h/2+.09,0,.05,'gold',.02); bw(ax,c,s,u-w/2,u+w/2,z-h/2,z+h/2,.05,.052,'black'); f={('x',1):180,('x',-1):0,('y',1):90,('y',-1):270}[ax,s]; p=(u,c+s*.056) if ax=='x' else (c+s*.056,u); sign(*p,z,w,h,f,key,e)
pic('y',85.85,-1,54.4,3.05,2.0)
# С.3 зал заседаний
P3=BXp(86,34,14,22); room('С.3','Зал заседаний Научного совета',P3,1,4.25,'parquet','full'); xc,yc_=93.0,45.0
def disc(x,y,z,r,m,r0=0,n=96):
    b=bmesh.new(); A=[b.verts.new((x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z)) for i in range(n)]
    if r0: B=[b.verts.new((x+r0*math.cos(2*math.pi*i/n),y+r0*math.sin(2*math.pi*i/n),z)) for i in range(n)]; [b.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i])) for i in range(n)]
    else: b.faces.new(A)
    b.normal_update(); b.faces.ensure_lookup_table(); (bmesh.ops.reverse_faces(b,faces=b.faces) if b.faces[0].normal.z<0 else 0); _add(b,m,False)
disc(xc,yc_,.006,5.6,'rug'); disc(xc,yc_,.009,5.45,'gold',5.35)
ringt(xc,yc_,.735,3.72,.03,'oak',96)
def ringtab(rx,rin,z1,t,mat,n=96):
    b=bmesh.new(); R_=[[b.verts.new((xc+q*math.cos(2*math.pi*i/n),yc_+q*math.sin(2*math.pi*i/n),zz)) for i in range(n)] for q,zz in ((rx,z1),(rx,z1-t),(rin,z1-t),(rin,z1))]
    for q in range(4):
        for i in range(n): b.faces.new((R_[q][i],R_[(q+1)%4][i],R_[(q+1)%4][(i+1)%n],R_[q][(i+1)%n]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); _add(b,mat,False)
ringtab(3.72,2.55,.76,.05,'oak'); ringtab(3.45,2.85,.766,.006,'leather'); ringtab(3.05,2.98,.71,.65,'oak'); ringtab(3.08,2.95,.10,.10,'marbleb'); disc(xc,yc_,.012,1.5,'marblew'); disc(xc,yc_,.014,1.5,'gold',1.44); pot(xc,yc_,1.5)
for i in range(16):
    a=2*math.pi*(i+.5)/16; c,s=math.cos(a),math.sin(a); ochair(xc+4.35*c,yc_+4.35*s,0,math.degrees(a)-90,'leather')
    with at(xc+3.3*c,yc_+3.3*s,0,math.degrees(a)-90): box(-.16,-.08,.767,.06,.22,.772,'paper',rot=('Z',(i*37)%9-4)) if i%3 else box(-.19,-.1,.767,.19,.2,.775,'binder2'); lathe(.27,.0,.766,((.035,0),(.04,.10)),'marblew',12) if i%2 else None; box(.18,.12,.767,.20,.27,.775,'gold')
box(xc-3.2,55.0,0,xc+3.2,55.86,.001,'parquet'); lathe(88.0,54.6,0,((.24,0),(.24,.03),(.05,.07),(.05,.95),(.10,1.0)),'oak',28); box(87.68,54.3,1.0,88.32,54.9,1.06,'oak',.01,rot=('X',12))
for x,y,R_ in ((xc,yc_,1.35),): ringt(x,y,3.2,R_,.024,'gold',84); [rod((x+.2*math.cos(a),y+.2*math.sin(a),4.2),(x+R_*math.cos(a),y+R_*math.sin(a),3.2),.008,'gold',6) for a in [k*math.pi/3 for k in range(6)]]; lathe(x,y,4.15,((.1,0),(.25,.05),(.28,.1)),'gold',28); [(lathe(x+R_*math.cos(a),y+R_*math.sin(a),3.2,((.03,0),(.05,.04),(.13,.10),(.155,.22)),'opal',22)) for a in [k*math.pi/6 for k in range(12)]]; light(x,y,3.0,3.2,13,'warm',True)
[lampc(x,y,4.25,1.1,7) for x in (89,97) for y in (36.5,53.5)]; sconces([('x',55.85,-1,88.4,3.0),('x',55.85,-1,97.6,3.0),('y',86.15,1,41.0,3.0),('y',86.15,1,47.0,3.0),('y',86.15,1,36.4,3.0)])
box(91.15,55.796,2.47,94.85,55.848,3.61,'oak',.006); sign(93,55.79,3.05,3.0,1.0,0,'emblem',.35); pic('y',86.15,1,44.0,3.05,2.6); pic('y',86.15,1,38.7,3.05,2.2); lowcab(93,55.80,0,0,4.0,.9,.45,'oak'); [pot(x,y,1.9) for x,y in ((86.8,34.8),(99.2,34.8),(99.2,55.2),(86.8,48.2))]
# С.7 пресса
room('С.7','Комната для прессы',BXp(86,56,14,7),1,3.5,'carpetg','half',[(89,58,1.1,6.5),(89,61,1.1,6.5),(93.5,58,1.1,6.5),(93.5,61,1.1,6.5),(97.6,59.5,1.4,6.5)])
box(97.0,57.2,0,99.8,61.8,.18,'oak',.01,solid=True); box(96.98,57.18,.16,99.8,61.82,.185,'gold'); box(97.5,59.1,.18,98.0,59.9,1.28,'oak',.02); box(97.42,59.0,1.28,98.1,60.0,1.32,'marbleb',.01); [rod((97.7,59.4+q*.2,1.32),(97.55,59.4+q*.2,1.55),.008,'black') for q in range(2)]; sign(97.49,59.5,.85,.5,.17,270,'emblem',.2)
[ochair(x,y,0,90,'leather') for x in (89.4,90.6,91.8,93.0,94.2) for y in (57.4,58.2,59.9,60.7,61.5)]; tv(99.78,59.4,2.2,270,2.0,1.12,'centres',.8) if False else None
for y in (57.2,61.9): [rod((88.0,y,1.35),(88.0+.32*math.cos(a),y+.32*math.sin(a),0),.014,'black') for a in (0,2.1,4.2)]; box(87.9,y-.09,1.35,88.25,y+.09,1.55,'black',.02); cyl(88.25,y,1.45,.05,.14,'darksteel',18,'X')
box(93.95,62.806,1.58,97.25,62.848,2.82,'oak',.006); sign(95.6,62.80,2.2,3.0,1.0,0,'emblem',.35); pic('x',56.15,1,91.5,2.0,2.4); pot(99.3,62.3,1.7); pot(86.7,56.7,1.6)
# С.5, С.6, С.4: кабинеты
def xdesk(x,y,z,rot,n=1,keys=('scr_log','scr_card','scr_map')):   # дубовый стол: человек со стороны +y
    with at(x,y,z,rot):
        box(-.85,-.42,.72,.85,.42,.76,'oak',.012); [box(u,-.36,.06,u+.40,.38,.72,'oak',.006) for u in (-.81,.41)]; box(-.45,-.32,.2,.45,-.29,.72,'oak'); [box(u+.02,.38,q,u+.38,.392,q+.19,'oak',.006) or box(u+.15,.392,q+.09,u+.25,.405,q+.105,'gold') for u in (-.81,.41) for q in (.09,.30,.51)]
        for k in range(n): c=(k-(n-1)/2)*.56; box(c-.26,-.17,.90,c+.26,-.14,1.21,'black',.008); box(c-.02,-.18,.76,c+.02,-.16,.95,'black'); box(c-.1,-.22,.76,c+.1,-.06,.77,'black'); sign(c,-.137,1.055,.48,.275,180,keys[k%len(keys)],1.0)
        box(-.2,.05,.762,.2,.19,.78,'black',.005); box(-.62,.0,.761,-.40,.29,.768,'paper',rot=('Z',5)); lathe(.55,.0,.76,((.035,0),(.045,.08),(.045,.09)),'marblew',16); lathe(.72,-.2,.76,((.07,0),(.07,.015),(.016,.03),(.012,.28)),'gold',18); box(.56,-.28,1.03,.88,-.12,1.10,'greenglass',.03,seg=3); ochair(0,.92,0,-6,'leather')
def shelf_(x,y,z,rot,w,h=2.1): shelf(x,y,z,rot,w,h,mat='oak')
def soft(x,y,z,rot,n=3): sofa(x,y,z,rot,n,'leather')
def otab(x0,y0,x1,y1,z,step=.8,ends=False):
    box(x0,y0,z+.70,x1,y1,z+.75,'oak',.015); [box(x-.06,(y0+y1)/2-.35,z,x+.06,(y0+y1)/2+.35,z+.70,'oak',.01) for x in (x0+.5,x1-.5)]; box(x0+.5,(y0+y1)/2-.04,z+.25,x1-.5,(y0+y1)/2+.04,z+.37,'oak'); n=max(1,int((x1-x0)/step)); [ochair(x0+(i+.5)*(x1-x0)/n,v,z,a,'leather') for i in range(n) for v,a in ((y0-.42,180),(y1+.42,0))]
    if ends: ochair(x0-.45,(y0+y1)/2,z,90,'leather'); ochair(x1+.45,(y0+y1)/2,z,-90,'leather')
def otv(x,y,z,face,w,key,e=.8): tv(x,y,z,face,w,w*.5625,key,e)
def rug(x0,y0,x1,y1,z): box(x0,y0,z,x1,y1,z+.008,'rug'); [box(*q,'gold') for q in ((x0+.12,y0+.12,z+.008,x1-.12,y0+.15,z+.0095),(x0+.12,y1-.15,z+.008,x1-.12,y1-.12,z+.0095),(x0+.12,y0+.12,z+.008,x0+.15,y1-.12,z+.0095),(x1-.15,y0+.12,z+.008,x1-.12,y1-.12,z+.0095))]
room('С.5','Совет по связям с общественностью',BXp(86,63,14,8.5),1,3.5,'parquet','half',[(x,y,1.1,6.5) for x in (88.5,93,97.5) for y in (65,69.5)])
rug(88.6,66.6,97.0,70.2,0); otab(89.8,67.8,95.8,69.0,0,ends=True); [xdesk(x,64.5,0,0,2) for x in (88.6,94.6,97.8)] if False else [xdesk(x,64.95,0,180,2) for x in (88.4,94.4,97.6)]; otv(95.6,71.28,2.0,0,2.0,'vis1',.6); shelf_(86.17,69.6,0,90,2.2); shelf_(88.6,71.33,0,0,3.2); pot(99.3,70.8,1.7); pic('x',63.15,1,88.6,2.1,2.0)
room('С.6','Научные консультанты совета по связям',BXp(86,71.5,14,6.5),1,3.5,'parquet','half',[(x,74.7,1.25,7) for x in (88.5,93,97.5)])
[xdesk(x,y,0,a,2) for x,y,a in ((88.6,75.6,0),(93.4,75.6,0),(97.4,75.6,0))]; shelf_(96.4,71.67,0,180,5.0); shelf_(88.4,71.67,0,180,3.6); pot(86.7,77.3,1.6)
room('С.4','Юристы',BXp(71,70,11,8),1,3.5,'parquet','half',[(x,y,1.1,6.5) for x in (73.6,79) for y in (72,76)])
rug(72.2,73.0,80.4,76.6,0); [xdesk(x,75.0,0,0,1) for x in (73.4,76.4,79.2)]; shelf_(77.8,70.17,0,180,5.6); shelf_(81.83,76.2,0,-90,2.6); otab(0,0,0,0,0) if False else None; [arm(x,72.0,180) for x in (75.2,76.9)]; lathe(76.05,71.9,0,((.22,0),(.22,.02),(.03,.05),(.03,.48),(.27,.51),(.27,.54)),'oak',36); pot(71.7,77.3,1.6); pic('y',71.15,1,74.1,2.1,1.3)
room('С.8','Гардероб, санузлы',BXp(71,34,3.7,15.75),1,3.5,'terrazzo','wet',[(72.85,36.5,1,5),(72.85,41,1,5),(72.85,45.5,1,5)])
wcrow(71.3,34.17,0,3,1,w=1.05); sinks(71.35,38.75,0,2,1) if False else None; box(71.15,38.6,0,73.3,38.7,2.7,'tilew'); sinks(71.3,38.7,0,2,1); lockers(71.17,46.6,0,90,10); [rod((74.3,42.0+i*.3,1.7),(74.55,42.0+i*.3,1.7),.012,'gold',8) for i in range(9)]; box(74.5,41.8,1.6,74.55,44.6,1.8,'oak',.01); bench(73.9,43.2,0,90,2.4)
room('С.9','Коридор',BXp(82,58,4,20),1,3.5,'terrazzo','half',[(84,y,1.0,6) for y in (60,64.2,68.4,72.6,76.6)]); pic('y',85.85,-1,63.0,1.9,1.6); pic('y',82.15,1,62.0,1.9,1.6); pic('y',85.85,-1,70.6,1.9,1.6); pot(82.7,77.3,1.4); [box(82.17,60.2,.42,82.62,61.6,.50,'leather',.03,seg=3) or [box(82.2,v-.03,0,82.56,v+.03,.42,'oak') for v in (60.35,61.45)]]
room('','Тамбур лестницы Л1',BXp(80,64,2,6),1,3.5,'terrazzo','half',[(81,67,.9,5)])
P10=[(71,56),(74.7,56),(74.7,58),(78,58),(78,64),(76,64),(76,70),(71,70)]
room('С.10','Комната отдыха',P10,1,3.5,'parquet','half',[(73.2,60.5,1.1,6.5),(73.4,66,1.1,6.5),(76.4,61,1.0,6)])
rug(71.9,60.0,75.4,64.4,0); soft(71.75,62.2,0,90,3) ; [arm(74.9,y,-90) for y in (61.2,63.0)]; box(73.0,61.6,.38,73.7,62.8,.43,'oak',.01); [box(u-.03,v-.03,0,u+.03,v+.03,.38,'oak') for u in (73.08,73.62) for v in (61.7,62.7)]; box(73.1,61.9,.43,73.35,62.2,.437,'paper'); lathe(73.5,62.5,.43,((.035,0),(.045,.09)),'marblew',14); kitchen(74.0,69.83,0,0,2.4) if False else kitchen(75.83,67.6,0,-90,3.2); fridge(75.83,65.4,0,-90); otab(72.0,66.6,73.8,67.5,0,.85); shelf_(77.83,62.4,0,-90,2.0); pot(71.8,56.8,1.6); pic('x',63.85,-1,77.0,2.0,1.2); otv(73.0,56.18,1.9,180,1.4,'alps2',.9)
room('С.11','Охрана',BXp(78,58,4,6),1,3.5,'terrazzo','half',[(80,59.8,1.1,6),(80,62.4,1.1,6)])
xdesk(80.0,62.55,0,180,2,('scr_cam','scr_card','scr_map')); [otv(79.0+i*1.25,63.80,2.2,0,1.15,('scr_cam','scr_map')[i],.95) for i in range(2)]; lockers(81.83,59.9,0,-90,5); shelf_(78.17,60.0,0,90,1.6)
# ================================================================ второй этаж
Q=Z2F
room('С2.1','Холл с галереей',BXp(74.7,48,11.3,10),2,3.4,'parquet','full'); XF.append(XF[-1]@Matrix.Translation((0,0,Q))); chand(80.5,53,2.5,.62,8,3.4); rug(77.4,50.6,83.6,56.0,0); [arm(85.35,y,-90) for y in (52.6,54.6)]; soft(80.0,56.0-.6,0,0,3); box(79.4,53.4,.38,80.6,54.0,.43,'oak',.01); [box(u-.03,v-.03,0,u+.03,v+.03,.38,'oak') for u in (79.5,80.5) for v in (53.5,53.9)]; pot(85.3,57.4,1.7); pot(75.4,57.4,1.6); sconces([('x',57.85,-1,80.9,2.5),('y',85.85,-1,56.6,2.5),('y',85.85,-1,53.6,2.5)]); XF.pop()
room('','Проход к санузлам',BXp(71,48,3.7,2),2,3.4,'terrazzo','half',[(72.85,49,.9,4.5)])
room('С2.4','Санузлы',BXp(71,34,3.7,14),2,3.4,'terrazzo','wet',[(72.85,36.5,1,5),(72.85,41,1,5),(72.85,45.5,1,5)]); wcrow(71.3,34.17,Q,3,1,w=1.05); box(71.15,38.6,Q,73.3,38.7,Q+2.7,'tilew'); sinks(71.3,38.7,Q,2,1); lockers(71.17,44.4,Q,90,8)
room('С2.5','Коридор',BXp(82,58,4,20),2,3.4,'terrazzo','half',[(84,y,1.0,6) for y in (60,64.2,68.4,72.6,76.6)]); room('','Тамбур лестницы Л1',BXp(80,64,2,6),2,3.4,'terrazzo','half',[(81,67,.9,5)])
XF.append(XF[-1]@Matrix.Translation((0,0,Q))); pic('y',85.85,-1,66.0,1.9,1.6); pic('y',82.15,1,62.0,1.9,1.6); XF.pop()
def wb(x,y,rot,k=0):                                     # рабочее место ремонтника: стол, приборы, лупа, плата
    with at(x,y,Q,rot):
        box(-1.0,-.42,.80,1.0,.42,.85,'oak',.01); box(-.95,-.36,.812,.95,.38,.853,'pipeblue'); [box(u-.03,v-.03,0,u+.03,v+.03,.80,'darksteel') for u in (-.93,.93) for v in (-.36,.36)]; box(-1.0,-.42,1.30,1.0,-.14,1.33,'oak'); [box(u-.02,-.42,.85,u+.02,-.16,1.30,'darksteel') for u in (-.97,.97)]
        for i,(u,w,h,m) in enumerate(((-.68,.46,.24,'consgrey'),(-.12,.42,.18,'creamtop'),(.38,.36,.22,'consgrey'))): box(u-w/2,-.40,1.33,u+w/2,-.10,1.33+h,m,.01); box(u-w/2+.03,-.098,1.36,u+(.02 if i!=1 else w/2-.03),-.094,1.30+h,'glow_green' if i==0 else 'black'); [cyl(u+w*.18+q*.05,-.10,1.36+(q%2)*.07,.014,.016,'gold',12,'Y') for q in range(3)]
        box(-.18,-.05,.853,.24,.22,.86,'pcb'); [box(-.14+q*.095,.0+(q%2)*.1,.86,-.08+q*.095,.05+(q%2)*.1,.875,'black') for q in range(4)]; rod((.55,-.1,.85),(.45,.0,1.25),.012,'darksteel'); rod((.45,0,1.25),(.15,.1,1.22),.012,'darksteel'); cyl(.12,.1,1.20,.10,.025,'creamtop',24); light(.1,.15,1.5,.45,2.2,'neutral',False) if k==0 else None
        cyl(-.55,.05,.853,.05,.10,'darksteel',16); rod((-.55,.05,.95),(-.45,.12,1.08),.012,'black'); box(.6,.0,.853,.88,.25,.90,'creamtop',.01); ochair(0,.95,0,(k*31)%30-15)
room('12.2','Лаборатории ремонта: аналоговая и цифровая электроника',BXp(86,55,14,14),2,3.4,'epoxyg','half',[(x,y,1.3,7) for x in (88.5,93,97.5) for y in (57.5,62,66.5)])
[wb(x,y,a,k) for k,(x,y,a) in enumerate(((99.4,57.6,90),(99.4,60.6,90),(99.4,64.0,90),(99.4,67.2,90),(90.2,64.4,0),(93.2,64.4,0),(90.2,58.4,0),(93.2,58.4,0)))]; [rack(x,68.7,Q,0,i) for i,x in enumerate((87.2,88.1,89.0))] if False else None; shelf_(88.0,68.83,Q,0,3.0); shelf_(95.6,68.83,Q,0,3.4); board(86.17,65.0,Q+1.8,90,2.4,1.1,'board1'); shelf_(86.17,57.2,Q,90,2.6)
room('12.5','Разбор неисправностей',BXp(86,45,14,10),2,3.4,'parquet','half',[(x,y,1.2,7) for x in (88.8,93,97.2) for y in (47.5,52.5)]); rug(89.4,48.0,96.6,52.0,Q); otab(90.6,49.4,95.4,50.6,Q,ends=True); otv(88.8,45.18,Q+1.9,180,2.0,'faults',.8); board(97.0,45.17,Q+1.8,180,2.4,1.1,'board2'); shelf_(89.6,54.83,Q,0,4.0); xdesk(97.6,53.2,Q,0,2); pot(86.8,45.8,0) if False else None
room('12.4','Кибербезопасность (особый допуск)',BXp(86,34,14,11),2,3.4,'carpetg','half',[(x,y,1.1,7) for x in (88.8,93,97.2) for y in (36.8,42)]); [xdesk(x,y,Q,180,2,('cyber','scr_log','scr_card')) for x in (89.5,93.0,96.5) for y in (37.4,40.8)]; otv(88.2,44.80,Q+2.0,0,2.2,'cyber',.9); otv(97.0,44.80,Q+2.0,0,2.2,'scr_map',.9); lowcab(97.0,44.83,Q,0,3.4,mat='oak'); shelf_(86.17,40.0,Q,90,3.0)
room('С2.2','Инструмент, запчасти для выезда',BXp(86,69,14,9),2,3.4,'epoxyg','half',[(x,73.5,1.25,7) for x in (88.8,93,97.2)]); [shelf_(x,y,Q,a,3.2) for x,y,a in ((94.5,69.17,180),(97.9,69.17,180),(94.6,73.6,0),(94.6,73.64,180),(88.4,69.17,180))]; [box(x,77.0,Q,x+.8,77.6,Q+.45,m,.02) for x,m in ((88.8,'black'),(90.0,'pipeblue'),(92.6,'black'))]; wb(99.4,75.4,90,1)
room('С2.3','Отдых и раздевалка инженеров',BXp(71,70,11,8),2,3.4,'parquet','half',[(x,y,1.1,6.5) for x in (73.6,79) for y in (72,76)]); lockers(78.4,70.17,Q,180,12); bench(78.4,71.7,Q,0,3.0); soft(71.75,74.0,Q,90,3); rug(72.3,72.8,75.0,75.4,Q); XF.append(XF[-1]@Matrix.Translation((0,0,Q))); otab(76.4,75.2,79.2,76.2,0,.9); pot(71.8,77.2,1.6); pic('x',70.15,1,73.6,2.0,1.6); XF.pop(); kitchen(81.83,71.7,Q,-90,2.0) if False else None
P26=[(71,56),(74.7,56),(74.7,58),(82,58),(82,64),(76,64),(76,70),(71,70)]
room('С2.6','Переговорная',P26,2,3.4,'parquet','half',[(73.3,60.5,1.1,6.5),(73.4,66.5,1.1,6.5),(78.5,61,1.2,6.5)]); XF.append(XF[-1]@Matrix.Translation((0,0,Q))); rug(74.8,59.4,81.2,62.8,0); otab(75.9,60.5,80.3,61.7,0,ends=True); otv(78.4,63.80,1.9,0,1.8,'centres',.7); shelf_(73.6,69.83,0,0,3.2); [arm(72.0,y,90) for y in (65.4,67.3)]; pot(71.8,56.8,1.6); pic('y',71.15,1,61.4,2.0,1.2); XF.pop()
