import bpy, bmesh, math, json, random
from mathutils import Matrix, Vector
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
BK={}; COLS=[]; LIGHTS=[]; DOORS=[]; SIGNS=[]; POSTS=[]; AREAS=[]; RAMPS=[]
G='x'                                   # текущая группа (помещение)
XF=[Matrix.Identity(4)]
def bk(mat,solid=False,grp=None):
    k=(grp or G,mat,solid)
    if k not in BK: BK[k]=bmesh.new()
    return BK[k]
def _add(tmp,mat,solid,grp=None):
    tmp.transform(XF[-1]); me=bpy.data.meshes.new('t'); tmp.to_mesh(me); tmp.free(); bk(mat,solid,grp).from_mesh(me); bpy.data.meshes.remove(me)
class at:
    def __init__(s,x,y,z,rot=0): s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')
    def __enter__(s): XF.append(XF[-1]@s.m)
    def __exit__(s,*a): XF.pop()
def box(x0,y0,z0,x1,y1,z1,mat,bev=0,solid=False,seg=2,rot=None,grp=None):
    if x1<x0: x0,x1=x1,x0
    if y1<y0: y0,y1=y1,y0
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1); c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); d=(x1-x0,y1-y0,z1-z0)
    bmesh.ops.scale(b,vec=d,verts=b.verts)
    if bev: bmesh.ops.bevel(b,geom=list(b.edges),offset=min(bev,min(d)*.45),segments=seg,profile=.5,affect='EDGES')
    if rot: b.transform(Matrix.Rotation(math.radians(rot[1]),4,rot[0]))
    b.transform(Matrix.Translation(c)); _add(b,mat,solid,grp)
def cyl(x,y,z,r,h,mat,seg=20,axis='Z',r2=None,bev=0,solid=False):
    b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bev: bmesh.ops.bevel(b,geom=[e for e in b.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=bev,segments=2,profile=.5,affect='EDGES')
    if axis=='X': b.transform(Matrix.Rotation(math.pi/2,4,'Y'))
    if axis=='Y': b.transform(Matrix.Rotation(math.pi/2,4,'X'))
    off={'Z':(0,0,h/2),'X':(h/2,0,0),'Y':(0,h/2,0)}[axis]; b.transform(Matrix.Translation((x+off[0],y+off[1],z+off[2]))); _add(b,mat,solid)
def rod(p,q,r,mat,seg=10):
    p,q=Vector(p),Vector(q); d=q-p; b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=d.length)
    b.transform(Matrix.Translation((p+q)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()); _add(b,mat,False)
def sph(x,y,z,r,mat,sc=(1,1,1),seg=16):
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r); bmesh.ops.scale(b,vec=sc,verts=b.verts); b.transform(Matrix.Translation((x,y,z))); _add(b,mat,False)
def tube(pts,r,mat,seg=10):
    for a,b in zip(pts,pts[1:]): rod(a,b,r,mat,seg)
    for p in pts[1:-1]: sph(*p,r,mat,seg=10)
def poly(pts,mat,solid=False):          # многоугольник
    b=bmesh.new(); b.faces.new([b.verts.new(p) for p in pts]); _add(b,mat,solid)
def col(x0,y0,z0,x1,y1,z1):             # невидимое препятствие для мебели
    m=XF[-1]; c=[m@Vector((x,y,z)) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]
    lo=[min(v[i] for v in c) for i in range(3)]; hi=[max(v[i] for v in c) for i in range(3)]; COLS.append([*lo,*hi])
def sign(x,y,z,w,h,face,key,emit=0.0,**k):  # плоская картинка; face — куда смотрит (угол: 0=юг(-y),90=восток,180=север,270=запад)
    p=XF[-1]@Vector((x,y,z)); a=math.degrees(XF[-1].to_euler().z); SIGNS.append(dict(p=list(p),w=w,h=h,a=(face+a)%360,key=key,emit=emit,**k))
def light(x,y,z,e=1.0,r=6.0,c='warm',sh=True,kind='omni',**k): p=XF[-1]@Vector((x,y,z)); LIGHTS.append(dict(p=list(p),e=e,r=r,c=c,sh=sh,kind=kind,**k))

# ---------------------------------------------------------------- стены с проёмами
def wall(ax,c,a0,a1,z0,z1,mneg,mpos,ops=(),t=.3,skneg=None,skpos=None):
    """ax='x' — стена вдоль x на y=c. ops: (a,b,верх[,низ]). mneg — материал со стороны меньшей координаты."""
    def slab(p,q,za,zb):
        if q-p<1e-4 or zb-za<1e-4: return
        for s,m in ((-1,mneg),(1,mpos)):
            lo,hi=(c-t/2,c) if s<0 else (c,c+t/2)
            box(*( (p,lo,za,q,hi,zb) if ax=='x' else (lo,p,za,hi,q,zb)),m,solid=True)
    pos=a0
    for o in sorted(ops):
        a,b,top=o[:3]; bot=o[3] if len(o)>3 else z0
        slab(pos,a,z0,z1); slab(a,b,top,z1); slab(a,b,z0,bot); pos=b
    slab(pos,a1,z0,z1)
    for s,m in ((-1,skneg),(1,skpos)):
        if not m: continue
        pos=a0
        for o in sorted(ops)+[(a1,a1,0)]:
            if len(o)>3 and o[3]>z0+.01: continue
            if o[0]-pos>.02:
                lo,hi=(c-t/2-.015,c-t/2) if s<0 else (c+t/2,c+t/2+.015); box(*((pos,lo,z0,o[0],hi,z0+.1) if ax=='x' else (lo,pos,z0,hi,o[0],z0+.1)),m)
            pos=o[1]
def frame(ax,c,a,b,z0,ztop,mat,t=.34,w=.06):
    for p,q in ((a,a+w),(b-w,b)): box(*((p,c-t/2,z0,q,c+t/2,ztop) if ax=='x' else (c-t/2,p,z0,c+t/2,q,ztop)),mat,.006,solid=True)
    box(*((a,c-t/2,ztop-w,b,c+t/2,ztop) if ax=='x' else (c-t/2,a,ztop-w,c+t/2,b,ztop)),mat,.006,solid=True)

# ---------------------------------------------------------------- двери (отдельные объекты с петлёй в начале координат)
def leaf(name,w,h,kind):
    global G; g0=G; G=name; t=.05
    m={'wood':'walnut','steel':'steelpaint','armor':'armor','glass':'glass','lift':'steel'}[kind]
    if kind=='glass':
        box(0,-.006,.03,w,.006,h-.03,'glass'); box(0,-.02,0,w,.02,.06,'steel',.004); box(0,-.02,h-.06,w,.02,h,'steel',.004); box(w-.05,-.02,.06,w,.02,h-.06,'steel',.004); box(0,-.02,.06,.05,.02,h-.06,'steel',.004)
        for s in (-1,1): box(.10,s*.0065,1.38,w-.10,s*.0075,1.42,'creamglow')
    elif kind=='lift':
        box(0,-.02,0,w,.02,h,'steel',.003); box(.02,-.024,.0,w-.02,.024,.12,'darksteel',.002)
    else:
        t={'wood':.045,'steel':.06,'armor':.10}[kind]; box(0,-t/2,.008,w,t/2,h,m,.004)
        if kind=='wood':
            box(0,-t/2-.002,.02,w,t/2+.002,.22,'brass')
        if kind=='steel': 
            for s in (-1,1): box(.12,s*(t/2+.004),.25,w-.12,s*(t/2),1.0,m,.004); box(.12,s*(t/2+.004),1.15,w-.12,s*(t/2),h-.2,m,.004)
        if kind=='armor':
            for s in (-1,1):
                box(.08,s*(t/2+.012),.1,w-.08,s*(t/2),h-.1,m,.008)
                for zz in (.35,1.05,1.75): box(.02,s*(t/2+.03),zz-.05,w-.02,s*(t/2),zz+.05,'darksteel',.008)
                for i in range(6): cyl(.12+(w-.24)*(i%2),s*(t/2+.012)-(.008 if s<0 else 0),.25+.7*(i//2),.018,.012,'steel',10,'Y')
        for s in (-1,1):   # ручка
            y=s*(t/2+.045); x=w-.09
            if kind=='armor': rod((x,y+s*.03,.85),(x,y+s*.03,1.25),.016,'steel'); [rod((x,s*t/2,zz),(x,y+s*.03,zz),.012,'steel') for zz in (.88,1.22)]
            else: cyl(x,min(s*t/2,y),1.03,.011,abs(y-s*t/2),'brass' if kind=='wood' else 'steel',12,'Y'); rod((x,y,1.03),(x-.13,y,1.03),.010,'brass' if kind=='wood' else 'steel'); box(x-.025,s*t/2,.93,x+.025,s*(t/2+.006),1.13,'brass' if kind=='wood' else 'steel',.002)
        if kind!='wood': box(w*.30,-t/2-.03,h-.12,w*.30+.3,-t/2,h-.06,'darksteel',.006)
    G=g0
def door(id,ax,c,a,b,z,h,kind,swing,hinge='a',lock=None,auto=False,txt='',pair=None,slide=False,off=.12):
    """swing: +1/-1 — в сторону большей/меньшей координаты. ax='x' — дверь в стене вдоль x."""
    w=b-a-.13; leaf('DOOR_'+id,w,h-.075,kind)
    s=1 if hinge=='a' else -1; p=(a+.065) if hinge=='a' else (b-.065)
    if kind!='glass': c+=swing*off
    pos=(p,c,z) if ax=='x' else (c,p,z); base={('x','a'):0,('x','b'):180,('y','a'):90,('y','b'):270}[(ax,hinge)]
    op=92*swing*s*(1 if ax=='x' else -1)
    DOORS.append(dict(id=id,p=pos,base=base,open=op,w=w,h=h-.075,t={'wood':.05,'steel':.06,'armor':.12,'glass':.04}.get(kind,.05),kind=kind,lock=lock,auto=auto,txt=txt,pair=pair,slide=slide))

# ================================================================ помещения
Z1,Z2,Z3=12.0,6.0,0.0
def ceil_ac(x0,y0,x1,y1,z,lamps=(),cs=.0):
    box(x0,y0,z,x1,y1,z+.04,'acoustic',solid=True); box(x0,y0,z+.04,x1,y1,z+.3,'concrete',solid=True)
def lampdisc(x,y,z,r=.42,e=1.3,rg=6.5,c='warm',sh=True):
    cyl(x,y,z-.10,r,.10,'cream',36,bev=.02); cyl(x,y,z-.108,r-.05,.012,'glow_'+c,36); light(x,y,z-.35,e,rg,c,sh)
def lamptube(x,y,z,L=1.5,ax='x',e=1.1,rg=7,c='cool',sh=True):
    a,b=(L/2,.09) if ax=='x' else (.09,L/2); box(x-a,y-b,z-.09,x+a,y+b,z,'steelpaint',.01); box(x-a+.03,y-b+.02,z-.112,x+a-.03,y+b-.02,z-.088,'glow_'+c,.01); light(x,y,z-.35,e,rg,c,sh)
def exitsign(x,y,z,face,txt='exit'): sign(x,y,z,.46,.2,face,txt,1.6)
def camera(x,y,z,rot):
    with at(x,y,z,rot): cyl(0,0,-.02,.05,.02,'cream',20); cyl(0,0,-.09,.02,.08,'cream',12); box(-.045,-.16,-.17,.045,.08,-.09,'cream',.012); cyl(0,-.175,-.13,.028,.02,'black',16,'Y')
def ext(x,y,z):
    cyl(x,y,z+.12,.075,.46,'red',20,bev=.02); cyl(x,y,z+.58,.03,.06,'black',12); rod((x,y,z+.62),(x+.1,y,z+.60),.012,'black'); sign(x,y+.09,z+1.05,.2,.2,180,'fire') if False else None
def reader(x,y,z,face):
    with at(x,y,z,face): box(-.045,-.03,0,.045,0,.15,'black',.008); box(-.02,-.032,.105,.02,-.029,.12,'glow_green')

# ---------- шахты лифтов и лестница (все ярусы)
LX=(83.5,86.5)
for i,cx in enumerate(LX):
    G='lift'
    for xx in (cx-1.4,cx+1.4): box(xx-.1,64.15,-.6,xx+.1,67.2,15.4,'concrete',solid=True)
    box(cx-1.4,67.0,-.6,cx+1.4,67.2,15.4,'concrete',solid=True); box(cx-1.4,64.0,-.8,cx+1.4,67.2,-.6,'concrete',solid=True)
    for xx in (cx-1.24,cx+1.24): box(xx-.03,65.5,-.6,xx+.03,65.6,15.4,'darksteel')
    # кабина (начало координат — центр пола кабины)
    G=f'CAR_{i}'; w,d,h=1.05,1.15,2.45
    box(-w,-d,-.14,w,d,0,'rubber'); box(-w-.04,-d,0,-w,d,h,'walnut'); box(w,-d,0,w+.04,d,h,'walnut'); box(-w,d-.04,0,w,d,h,'walnut'); box(-w-.04,-d,h,w+.04,d,h+.08,'steel')
    for zz in (.0,.95,1.05,h-.1): 
        hh=.1 if zz in (.0,h-.1) else .012
        box(-w,-d,zz,-w+.008,d-.04,zz+hh,'brass'); box(w-.008,-d,zz,w,d-.04,zz+hh,'brass'); box(-w,d-.05,zz,w,d-.04,zz+hh,'brass')
    rod((-w+.09,d-.12,.95),(w-.09,d-.12,.95),.018,'steel'); [rod((s*(w-.15),d-.12,.95),(s*(w-.15),d-.04,.95),.01,'steel') for s in (-1,1)]
    for s in (-1,1): rod((s*(w-.07),-.5,.95),(s*(w-.07),d-.12,.95),.018,'steel')
    box(-.8,-.8,h-.03,.8,.8,h-.002,'glow_warm',.01)
    for s in (-1,1): box(s*w,-d,0,s*.62,-d+.05,h,'steel',.004)
    box(-.62,-d,2.15,.62,-d+.05,h,'steel',.004); box(-.62,-d-.0,-.02,.62,-d+.08,.004,'darksteel')
    box(w-.02,-.85,.85,w-.001,-.55,1.55,'steel',.006)
    for nm,sx in (('L',-1),('R',1)): leaf(f'CARDOOR_{i}{nm}',.62,2.14,'lift')
for (zt,tn) in ((Z1,'−1'),(Z2,'−2'),(Z3,'−3')):
    for i,cx in enumerate(LX):
        G='lift'; frame('x',64.0,cx-.72,cx+.72,zt,zt+2.25,'steel',t=.40,w=.10)
        for s in (-1,1): box(cx+s*.72,64.02,zt,cx+s*1.3,64.15,zt+3,'concrete',solid=True)
        box(cx-.72,64.02,zt+2.25,cx+.72,64.15,zt+3.0,'concrete',solid=True); box(cx-.62,63.9,zt-.05,cx+.62,64.17,zt+.004,'darksteel',solid=True)
        for nm in 'LR': leaf(f'LAND_{i}{nm}_{int(zt)}',.62,2.16,'lift')
        sign(cx,63.79,zt+2.44,.5,.17,0,f'lift{i}',2.0,dyn=f'lift{i}'); box(cx-.28,63.80,zt+2.34,cx+.28,63.86,zt+2.55,'black',.01)
    G='lift'; box(84.93,63.81,zt+.95,85.07,63.86,zt+1.25,'steel',.008); 
# лестница Л1
G='stair'; X0,X1,Y0,Y1=76.15,79.85,64.15,69.85
for xx in (76.0,80.0): box(xx-.15,63.85,-.4,xx+.15,70.15,18.2,'concrete',solid=True)
box(76,69.85,-.4,80,70.15,18.2,'concrete',solid=True); box(76,64,18.0,80,70,18.3,'concrete',solid=True); box(76,64,-.4,80,70,0,'concrete',solid=True)
tr,ri=.28,1.5/9; ya=65.88; yb=ya+8*tr
for k in range(6):                      # k-й оборот по 3 м
    z=k*3.0
    if k>0: box(X0,Y0,z-.2,X1,ya,z,'concrete',.008,solid=True); box(X0,Y0,z,X1,ya,z+.012,'terrazzo')
    if k==5-0: break
    box(X0,yb,z+1.3,X1,Y1,z+1.5,'concrete',.008,solid=True); box(X0,yb,z+1.5,X1,Y1,z+1.512,'terrazzo')
    for fl,(xa,xb) in enumerate(((X0,X0+1.7),(X1-1.7,X1))):
        z0=z+fl*1.5
        for j in range(8):
            y=ya+j*tr if fl==0 else yb-(j+1)*tr; zz=z0+(j+1)*ri
            box(xa,y,zz-ri-.02,xb,y+tr,zz,'concrete',.006); box(xa,y,zz,xb,y+tr,zz+.012,'terrazzo',.004); yy=y if fl==0 else y+tr; box(xa,yy-.02,zz+.012,xb,yy+.02,zz+.016,'yellow') 
        a,b=(ya,yb) if fl==0 else (yb,ya); RAMPS.append([xa,a,z0,xb,b,z0+1.5])
        poly([(xa,a,z0-.16),(xb,a,z0-.16),(xb,b,z0+1.3),(xa,b,z0+1.3)][::(1 if fl==0 else -1)],'concrete')
        for xs in (xa,xb): poly([(xs,a,z0-.16),(xs,b,z0+1.3),(xs,b,z0+1.5),(xs,a,z0+.02)],'concrete'); poly([(xs,a,z0-.16),(xs,b,z0+1.3),(xs,b,z0+1.5),(xs,a,z0+.02)][::-1],'concrete')
        xr=xb-.06 if fl==0 else xa+.06; s=1 if fl==0 else -1   # перила
        p0=(xr,a+.02*s,z0+1.02); p1=(xr,b-.02*s,z0+1.5+.98); rod(p0,p1,.024,'steel',14); rod((xr,p0[1],z0+.56),(xr,p1[1],z0+2.02),.012,'steel')
        for j in range(9): y=a+s*(.05+j*(8*tr-.1)/8); zb=z0+min(j+ (1 if j<8 else 0),9)*ri; rod((xr,y,zb),(xr,y,z0+1.02+(j/8)*1.46),.010,'steel',8)
        xw=xa+.07 if fl==0 else xb-.07; rod((xw,a,z0+1.0),(xw,b,z0+2.48),.020,'steel',12)
    for yy,zz in ((yb-.02,z+1.5),(ya+.02,z+3.0)): 
        if zz<=15: xm0,xm1=X0+1.64,X1-1.64; rod((xm0,yy,zz+1.0),(xm1,yy,zz+1.0),.024,'steel',14)
    lamptube(78,Y1-.12,z+1.5+2.3,1.1,'x',.9,6,'cool') if k<5 else None
    if k in (0,2,4): lamptube(78,64.35,z+2.68 if k<4 else z+2.7,1.1,'x',.7,5,'cool',False)
RAMPS=[r for r in RAMPS if r[2]<14.9]+[[70,62.68,-.15,100,62.95,0],[70,57.32,-.15,100,57.05,0]]
G='stair'   # решётка: выше отметки +15 — следующий этап
box(X0,ya-.03,15.0,X1,ya+.03,15.06,'steel'); [rod((X0+.06+i*.115,ya,15.0),(X0+.06+i*.115,ya,17.98),.012,'steelpaint',8) for i in range(32)]; COLS.append([X0,ya-.05,15,X1,ya+.05,18])
sign(78,ya-.06,16.6,1.7,.42,0,'to_surface',.6)
BK_del=None

# ---------- ярус −1: коридор К1 и вестибюль 7.0
def corridor(z,name,x0,x1,hc,south_ops,north_ops,floor,wm='cream',skirt='walnut'):
    global G; G=name
    box(x0,60,z-.3,x1,64,z-.012,'concrete',solid=True); box(x0,60,z-.012,x1,64,z,floor,solid=True)
    ops=[(76.30,77.50,z+2.15)]+[(cx-.72,cx+.72,z+2.25) for cx in LX]+north_ops
    wall('x',64,x0,x1,z,z+3.3,wm,'concrete',ops,skneg=skirt); 
    for xx in (x0,x1): wall('y',xx,60,64,z,z+3.3,wm,wm,[(61.1,62.9,z+2.2)],skneg=skirt,skpos=skirt); frame('y',xx,61.1,62.9,z,z+2.2,'steelpaint')
    door(f'{name}_w1','y',x0,61.1,62.0,z,2.2,'steel',-1,'a',lock='СЛЕДУЮЩИЙ ЭТАП'); door(f'{name}_w2','y',x0,62.0,62.9,z,2.2,'steel',-1,'b',lock='СЛЕДУЮЩИЙ ЭТАП')
    door(f'{name}_e1','y',x1,61.1,62.0,z,2.2,'steel',1,'a',lock='СЛЕДУЮЩИЙ ЭТАП'); door(f'{name}_e2','y',x1,62.0,62.9,z,2.2,'steel',1,'b',lock='СЛЕДУЮЩИЙ ЭТАП')
    frame('x',64,76.30,77.50,z,z+2.15,'steelpaint'); door(f'{name}_L1','x',64,76.30,77.50,z,2.15,'steel',1,'a'); exitsign(76.90,63.83,z+2.42,0); sign(77.95,63.84,z+1.5,.26,.26,0,'L1')
corridor(Z1,'k1',72,100,3.0,[],[(98.4,99.5,Z1+2.15)],'terrazzo')
K1ops=[(80.65,81.75,Z1+2.9),(82.25,87.75,Z1+2.9),(88.25,89.35,Z1+2.9),(96.4,97.5,Z1+2.15)]
wall('x',60,72,100,Z1,Z1+3.9,'cream','cream',K1ops,skpos='walnut')
frame('x',60,96.4,97.5,Z1,Z1+2.15,'walnut'); door('78','x',60,96.4,97.5,Z1,2.15,'wood',-1,'a',lock='СЛЕДУЮЩИЙ ЭТАП'); sign(97.9,60.16,Z1+1.5,.34,.2,180,'r78')
frame('x',64,98.4,99.5,Z1,Z1+2.15,'walnut'); door('74','x',64,98.4,99.5,Z1,2.15,'wood',1,'a',lock='СЛЕДУЮЩИЙ ЭТАП'); sign(98.0,63.84,Z1+1.5,.34,.2,0,'r74')
G='k1'; ceil_ac(72,60.15,100,64,Z1+3.0)
for x in (73.6,76.6,79.2,81.9,85,88.1,91,94,97): lampdisc(x,62,Z1+3.0,.36,1.0,6)
for x0,x1 in ((72.15,76.25),(80.7,82.7),(87.3,98.3)): box(x0,63.82,Z1+.95,x1,63.85,Z1+1.0,'brass',.003)
for x0,x1 in ((72.15,80.4),(89.6,96.3)): box(x0,60.15,Z1+.95,x1,60.18,Z1+1.0,'brass',.003)
camera(80.2,60.35,Z1+3.0,130); camera(90,63.7,Z1+3.0,-40); ext(74.2,60.28,Z1); ext(92.3,63.72,Z1); COLS+= [[74.1,60.15,Z1,74.3,60.4,Z1+.8],[92.2,63.6,Z1,92.4,63.85,Z1+.8]]
# стеклянные перегородки с раздвижными дверями
for i,xg in enumerate((80.5,89.5)):
    box(xg-.03,60.15,Z1,xg+.03,60.2,Z1+3,'steel',solid=True); box(xg-.03,63.8,Z1,xg+.03,63.85,Z1+3,'steel',solid=True)
    for a,b in ((60.2,61.2),(62.8,63.8)): box(xg-.008,a,Z1+.04,xg+.008,b,Z1+2.3,'glass',solid=True); box(xg-.02,a,Z1,xg+.02,b,Z1+.05,'steel',.004)
    box(xg-.05,60.2,Z1+2.3,xg+.05,63.8,Z1+2.42,'steel',.006,solid=True); box(xg-.008,60.2,Z1+2.42,xg+.008,63.8,Z1+2.98,'glass',solid=True)
    door(f'gl{i}a','y',xg,61.2,62.0,Z1,2.3,'glass',1,'a',auto=True,slide=True); door(f'gl{i}b','y',xg,62.0,62.8,Z1,2.3,'glass',1,'b',auto=True,slide=True)
    s=1 if i==0 else -1; box(xg+s*.35-.06,60.9-.06,Z1,xg+s*.35+.06,60.9+.06,Z1+1.05,'steel',.01); reader(xg+s*.35,60.9,Z1+1.05,0); col(xg+s*.35-.06,60.84,Z1,xg+s*.35+.06,60.96,Z1+1.1)
# вестибюль
G='v70'; H=3.6
box(78,50,Z1-.3,90,60,Z1-.012,'concrete',solid=True); box(78,50,Z1-.012,90,60,Z1,'terrazzo',solid=True); box(80.65,59.85,Z1-.012,89.35,60.15,Z1,'terrazzo')
wall('x',50,78,90,Z1,Z1+3.9,'concrete','walnut',skpos='brass'); wall('y',78,50,60,Z1,Z1+3.9,'concrete','cream',skpos='walnut'); wall('y',90,50,60,Z1,Z1+3.9,'cream','concrete',skneg='walnut')
ceil_ac(78,50,90,60,Z1+H); box(80.65,59.85,Z1+2.9,89.35,60.15,Z1+2.95,'cream')
for x in (78.4,84,89.7): pass
[(box(x-.25,59.75,Z1,x+.25,60.25,Z1+3.6,'walnut',.03,solid=True),box(x-.28,59.72,Z1,x+.28,60.28,Z1+.12,'brass',.01)) for x in (82,88)]
for i in range(3): box(78+.15,50.15+i*3.27+.02,Z1+.1,78.165,50.15+i*3.27+3.23,Z1+H,'cream',.004); box(89.835,50.15+i*3.27+.02,Z1+.1,89.85,50.15+i*3.27+3.23,Z1+H,'cream',.004)
for i in range(13): x=78.3+i*.93; box(x-.012,50.15,Z1+.1,x+.012,50.165,Z1+H,'brass')
for x in (80,84,88):
    for y in (51.8,55,58.2): lampdisc(x,y,Z1+H,.5,1.35,7,sh=(y!=55 or x==84))
sign(85,50.18,Z1+2.45,4.0,1.28,180,'emblem',.35); light(85,51.0,Z1+3.1,.9,4,'warm',False)
def seat(x,y,rot,c='seat'):     # кресло
    with at(x,y,Z1 if G!='g73' else Z2,rot):
        box(-.33,-.32,.30,.33,.30,.44,c,.05,seg=3); box(-.33,.22,.40,.33,.36,.86,c,.05,seg=3,rot=('X',-10))
        for s in (-1,1): box(s*.33,-.32,.12,s*.37,.36,.60,'walnut',.012); box(s*.31,-.34,.58,s*.39,.36,.62,'walnut',.012)
        for sx in (-1,1):
            for sy in (-.28,.30): rod((sx*.35,sy,0),(sx*.35,sy,.14),.014,'brass')
        col(-.38,-.36,0,.38,.42,.8)
def plant(x,y,z,h=1.7):
    cyl(x,y,z,.20,.42,'cream',28,r2=.27,bev=.01); cyl(x,y,z+.40,.24,.02,'soil',24); col(x-.25,y-.25,z,x+.25,y+.25,z+.9)
    for i in range(26):
        a=i*2.4+random.random(); L=h*(.55+.45*random.random()); lean=.25+.5*random.random(); pts=[]
        for k in range(7): t=k/6; r=lean*t*t*L*.75; pts.append((x+math.cos(a)*r,y+math.sin(a)*r,z+.42+L*(t-.28*t*t*lean*2)))
        b=bmesh.new(); prev=None
        for k,p in enumerate(pts): wd=.045*math.sin(math.pi*min(1,.12+k/6.3)); q=[b.verts.new((p[0]-math.sin(a)*wd*s,p[1]+math.cos(a)*wd*s,p[2]+abs(s)*.01)) for s in (-1,0,1)]; 
        b.verts.ensure_lookup_table()
        for k in range(6):
            for s in range(2): i0=k*3+s; b.faces.new([b.verts[j] for j in (i0,i0+1,i0+4,i0+3)])
        _add(b,'leaf',False)
for i,y in enumerate((54.2,55.0,55.8)): seat(78.65,y,90); 
for y in (57.6,58.4): seat(78.65,y,90)
plant(78.6,56.7,Z1,1.5); plant(77.50,50.7,Z1,1.8); plant(89.45,50.7,Z1,1.8)
with at(79.75,55,Z1): cyl(0,0,.40,.42,.03,'walnut',36,bev=.008); cyl(0,0,0,.22,.02,'brass',28); cyl(0,0,.02,.03,.38,'brass',14); box(-.15,-.1,.43,.13,.1,.436,'paper'); box(-.1,-.02,.436,.16,.17,.442,'paper2'); col(-.42,-.42,0,.42,.42,.43)
# стойка дежурного
with at(85,52.6,Z1):
    box(-2.2,-.05,0,2.2,.45,1.08,'walnut',.02); box(-2.28,-.12,1.08,2.28,.52,1.13,'creamtop',.012,seg=3); box(-2.2,.45,.0,2.2,.47,.12,'brass'); 
    for i in range(23): x=-2.1+i*.19; box(x,.45,.16,x+.10,.475,1.04,'walnut',.006)
    for s in (-1,1): box(s*2.2,-.95,0,s*1.7,-.05,1.08,'walnut',.02); box(s*2.28,-1.0,1.08,s*1.65,-.05,1.13,'creamtop',.012)
    box(-1.7,-.62,.72,1.7,-.05,.76,'creamtop',.008)
    for x in (-.75,.0,.75):
        box(x-.27,-.22,.90,x+.27,-.18,1.22,'black',.012); sign(x,-.225,1.06,.49,.275,0,'scr_cam' if x else 'scr_card',1.1); box(x-.03,-.2,.76,x+.03,-.15,.95,'darksteel'); box(x-.12,-.28,.76,x+.12,-.1,.77,'darksteel',.004); box(x-.21,-.50,.762,x+.21,-.36,.782,'black',.006)
    box(1.1,-.45,.76,1.32,-.25,.82,'cream',.015); rod((1.12,-.39,.85),(1.30,-.39,.85),.02,'cream'); sph(1.12,-.39,.845,.03,'cream'); sph(1.30,-.39,.845,.03,'cream')
    col(-2.25,-.62,0,2.25,.5,1.13); col(-2.25,-1.0,0,-1.65,-.05,1.13); col(1.65,-1.0,0,2.25,-.05,1.13); sign(0,.482,.62,1.3,.3,180,'desk',.25)
def ochair(x,y,z,rot,c='chair'):
    with at(x,y,z,rot):
        for i in range(5): a=i*2*math.pi/5; rod((0,0,.10),(.30*math.cos(a),.30*math.sin(a),.07),.018,'darksteel'); cyl(.30*math.cos(a)-.012,.30*math.sin(a),.03,.03,.024,'black',12,'X')
        cyl(0,0,.08,.028,.34,'steel',14); box(-.25,-.25,.42,.25,.23,.51,c,.035,seg=3); box(-.23,.22,.58,.23,.29,1.08,c,.035,seg=3,rot=('X',-8)); box(-.03,.18,.42,.03,.26,.66,'darksteel',.008,rot=('X',-8))
        for s in (-1,1): box(s*.27,-.14,.66,s*.33,.14,.69,'black',.012); rod((s*.30,.0,.46),(s*.30,.0,.66),.012,'darksteel')
        col(-.3,-.28,0,.3,.32,1.0)
ochair(85,51.55,Z1,180); ochair(86.1,51.5,Z1,165)
# досмотр: рамка, интроскоп, ячейки
with at(88.85,57.2,Z1):
    for s in (-1,1): box(s*.42,-.28,0,s*.56,.28,2.15,'cream',.03,seg=3,solid=True); box(s*.418,-.2,.3,s*.42,.2,1.9,'darksteel')
    box(-.56,-.28,2.05,.56,.28,2.25,'cream',.03,seg=3,solid=True); box(-.2,.281,2.1,.2,.285,2.2,'glow_green')
with at(87.45,57.2,Z1):
    box(-.45,-.65,.25,.45,.65,1.45,'cream',.04,seg=3); box(-.32,-.66,.78,.32,.66,1.25,'black'); box(-.36,-1.55,.62,.36,1.55,.76,'darksteel',.01); box(-.31,-1.55,.76,.31,1.55,.775,'black')
    for s in (-1,1):
        for y in (-1.45,1.45): rod((s*.32,y,0),(s*.32,y,.64),.022,'steel')
        for k in range(8): cyl(-.31,s*(.75+k*.105),.765,.022,.62,'steel',10,'X')
    box(.45,-.2,1.05,.5,.2,1.35,'black',.01); sign(.502,0,1.2,.36,.27,90,'scr_xray',1.0); col(-.45,-1.55,0,.5,1.55,1.45)
with at(89.62,54.6,Z1):
    box(-.4,-1.2,0,.2,1.2,1.75,'cream',.01); col(-.42,-1.2,0,.2,1.2,1.75)
    for i in range(6):
        for j in range(5): box(-.415,-1.17+i*.39,.07+j*.33,-.4,-.81+i*.39,.37+j*.33,'walnut',.005); cyl(-.425,-.87+i*.39,.22+j*.33,.012,.012,'brass',10,'X')
sign(89.2,54.6,Z1+1.95,1.5,.22,270,'lockers',.3); box(89.21,53.8,Z1+1.83,89.24,55.4,Z1+2.07,'walnut') 
sign(78.18,52.4,Z1+1.75,1.5,1.0,90,'map1',.5); box(78.15,51.6,Z1+1.2,78.175,53.2,Z1+2.3,'brass',.004)
sign(89.82,58.6,Z1+2.2,.62,.62,270,'clock',.35)
camera(78.4,59.6,Z1+H,150); camera(89.6,50.4,Z1+H,-40); exitsign(82.2,59.83,Z1+3.15,0,'exit_l')

# ---------- ярус −2: коридор К2 и пост охраны 7.3
corridor(Z2,'k2',72,100,3.0,[],[],'terrazzo','creamgreen','darksteel')
k2ops=[(73.5,74.6,Z2+2.15),(85.35,86.65,Z2+2.2),(97.4,98.5,Z2+2.15)]
wall('x',60,72,100,Z2,Z2+3.75,'cream','creamgreen',k2ops,skpos='darksteel'); ceil_ac(72,60.15,100,64,Z2+3.0)
G='k2'
for x in (73.6,76.6,79.6,82.6,85.6,88.6,91.6,94.6,97.6): lampdisc(x,62,Z2+3.0,.34,.85,6,'neutral')
for a,b,n,k in ((73.5,74.6,'72','r72'),(97.4,98.5,'713','r713')): frame('x',60,a,b,Z2,Z2+2.15,'steelpaint'); door(n,'x',60,a,b,Z2,2.15,'steel',-1,'a',lock='СЛЕДУЮЩИЙ ЭТАП'); sign(b+.4,60.16,Z2+1.5,.34,.2,180,k)
sign(87.15,60.16,Z2+1.55,.42,.25,180,'r73'); reader(85.05,60.15,Z2+1.05,180); camera(84.4,60.35,Z2+3.0,200); ext(80.6,63.72,Z2); COLS.append([80.5,63.6,Z2,80.7,63.85,Z2+.8])
box(72.2,60.151,Z2+1.18,73.4,60.153,Z2+1.24,'greenstripe'); box(74.7,60.151,Z2+1.18,85.2,60.153,Z2+1.24,'greenstripe'); box(86.8,60.151,Z2+1.18,97.3,60.153,Z2+1.24,'greenstripe')
G='g73'
box(78,48,Z2-.3,94,60,Z2-.012,'concrete',solid=True); box(78,48,Z2-.012,94,60,Z2,'rubber',solid=True); box(85.35,59.85,Z2-.012,86.65,60.15,Z2,'darksteel')
wall('x',48,78,94,Z2,Z2+3.75,'concrete','slate',skpos='darksteel'); wall('y',78,48,60,Z2,Z2+3.75,'concrete','cream',skpos='darksteel'); wall('y',94,48,60,Z2,Z2+3.75,'cream','concrete',skneg='darksteel')
ceil_ac(78,48,94,60,Z2+3.45)
# шлюз
wall('x',57.2,84.35,87.65,Z2,Z2+3.45,'cream','cream',[(85.35,86.65,Z2+2.2)],t=.24,skneg='darksteel',skpos='darksteel')
for xx in (84.35,87.65): wall('y',xx,57.08,59.85,Z2,Z2+3.45,'cream','cream',t=.24,skneg='darksteel',skpos='darksteel')
for yy,t in ((60,.36),(57.2,.30)): frame('x',yy,85.35,86.65,Z2,Z2+2.2,'darksteel',t=t,w=.065)
door('73o','x',60,85.35,86.65,Z2,2.2,'armor',-1,'a',pair='73i',txt='Шлюз, наружная дверь'); door('73i','x',57.2,85.35,86.65,Z2,2.2,'armor',-1,'b',pair='73o',txt='Шлюз, внутренняя дверь')
lampdisc(86,58.6,Z2+3.45,.3,.9,4,'neutral',False); sign(87.52,58.5,Z2+1.6,.5,.32,270,'airlock',.5); reader(84.98,57.33,Z2+1.05,180); camera(84.6,59.6,Z2+3.45,140); reader(87.0,57.07,Z2+1.05,0)
# видеостена 5x3
for i in range(5):
    for j in range(3): x=86-2*1.46+i*1.46; z=Z2+.95+j*.83; box(x-.725,48.2,z,x+.725,48.32,z+.822,'black',.006); sign(x,48.325,z+.411,1.41,.785,180,f'wall{(i+j*5)%15}',1.15)
box(82.2,48.15,Z2+.85,89.8,48.2,Z2+3.5,'black'); light(86,49.4,Z2+2.0,.8,5,'screen',False)
sign(80.05,48.17,Z2+1.95,3.3,1.7,180,'mimic',.9); box(78.35,48.15,Z2+1.05,81.75,48.165,Z2+2.85,'darksteel',.004)
sign(91.9,48.17,Z2+2.35,2.6,.9,180,'alarmboard',.9); box(90.55,48.15,Z2+1.86,93.25,48.165,Z2+2.84,'darksteel',.004)
# пульт на 3 места и место начальника
def console(x,y,w,n,screens,z=Z2):
    with at(x,y,z):
        for s in (-1,1): box(s*w/2,-.45,0,s*(w/2-.05),.45,.74,'walnut',.01)
        box(-w/2,-.45,.05,w/2,-.40,.70,'consgrey',.004); box(-w/2-.02,-.50,.72,w/2+.02,.48,.765,'creamtop',.012,seg=3); box(-w/2,-.50,.765,w/2,-.22,.80,'consgrey',.008)
        col(-w/2,-.5,0,w/2,.45,1.0)
        for i in range(n):
            cx=-w/2+(i+.5)*w/n
            for k in range(screens):
                sx=cx+(k-(screens-1)/2)*.60; an=(k-(screens-1)/2)*-14
                with at(sx,-.33+abs(k-(screens-1)/2)*.07,0,an): box(-.29,-.03,.86,.29,.0,1.2,'black',.01); sign(0,.004,1.03,.545,.305,180,('scr_cam','scr_card','scr_log','scr_map')[(i+k)%4],1.1); box(-.025,-.05,.78,.025,-.03,.98,'darksteel'); box(-.1,-.1,.80,.1,.02,.81,'darksteel',.003)
            box(cx-.22,.02,.767,cx+.22,.17,.787,'black',.006)
            for r in range(4): box(cx-.205,.035+r*.032,.786,cx+.205,.060+r*.032,.792,'consgrey',.002)
            box(cx+.29,.05,.766,cx+.35,.15,.79,'black',.012,seg=3)
            box(cx-.62,.0,.766,cx-.40,.2,.82,'cream',.015); rod((cx-.60,.05,.85),(cx-.42,.05,.85),.018,'cream'); [sph(cx-u,.05,.845,.028,'cream') for u in (.60,.42)]
            [cyl(cx-.47+.03*(q%3),.10+.03*(q//3),.82,.009,.008,'black',8) for q in range(9)]
console(86,51.9,7.2,3,3); [ochair(86+(i-1)*2.4,52.85,Z2,(-6,4,10)[i]) for i in range(3)]
console(83.9,54.6,3.0,1,3); ochair(83.9,55.55,Z2,0)
with at(83.7,52.1,Z2+.766): cyl(-.1,.25,0,.038,.09,'cream',18); 
box(84.95,54.5,Z2+.766,85.17,54.8,Z2+.772,'paper'); box(82.62,54.55,Z2+.766,82.84,54.85,Z2+.785,'binder',.003)
# западная часть: кабинет начальника за стеклом
wall('x',57.2,78.15,84.23,Z2,Z2+3.45,'cream','cream',[(82.6,83.75,Z2+2.15),(78.6,82.3,Z2+2.5,Z2+.95)],t=.14)
box(78.6,57.192,Z2+.95,82.3,57.208,Z2+2.5,'glass',solid=True); [box(xx-.02,57.13,Z2+.95,xx+.02,57.27,Z2+2.5,'darksteel') for xx in (78.6,79.83,81.06,82.3)]; box(78.6,57.12,Z2+.92,82.3,57.28,Z2+.96,'darksteel'); box(78.6,57.12,Z2+2.48,82.3,57.28,Z2+2.52,'darksteel')
frame('x',57.2,82.6,83.75,Z2,Z2+2.15,'darksteel',t=.18); door('73n','x',57.2,82.6,83.75,Z2,2.15,'wood',1,'b',txt='Начальник смены охраны',off=.03); sign(84.0,57.12,Z2+1.5,.24,.16,0,'chief')
lampdisc(80.6,58.6,Z2+3.45,.36,1.0,5)
with at(79.7,58.75,Z2,90):
    box(-.8,-.4,.72,.8,.4,.76,'walnut',.008); box(-.8,-.38,0,-.76,.38,.72,'walnut'); box(.4,-.38,.0,.8,.38,.72,'walnut',.005); [box(.42,.381,.05+k*.22,.78,.39,.25+k*.22,'creamtop',.004) for k in range(3)]; col(-.8,-.4,0,.8,.4,.76)
    box(-.27,-.25,.9,.27,-.22,1.22,'black',.01); sign(0,-.216,1.06,.49,.275,180,'scr_log',1.0); box(-.02,-.26,.76,.02,-.24,.95,'darksteel'); box(-.1,-.32,.76,.1,-.16,.77,'darksteel'); box(-.2,-.05,.762,.2,.09,.782,'black',.006)
ochair(78.75,58.75,Z2,-90) if False else ochair(80.45,58.75,Z2,-90); 
box(78.16,59.3,Z2,82.2,59.84,Z2+.75,'walnut',.008); [box(78.2+k*.5,59.28,Z2+.05,78.66+k*.5,59.302,Z2+.71,'creamtop',.004) for k in range(8)]; COLS.append([78.15,59.28,Z2,82.2,59.85,Z2+.75]); [box(78.4+k*.075,59.45,Z2+.75,78.46+k*.075,59.7,Z2+1.05,('binder','red','binder2')[k%3],.004) for k in range(20)]
# восточная ниша: ключи, рации, чай
with at(93.6,55.2,Z2,0):
    box(-.0,-2.2,.9,.25,.2,2.0,'cream',.01); 
    for k in range(4): box(-.012,-2.17+k*.595,.93,0,-1.62+k*.595,1.97,'steelpaint',.005); cyl(-.03,-1.68+k*.595,1.42,.01,.03,'steel',10,'X')
    sign(-.02,-1.0,2.15,1.5,.18,270,'keys',.3); col(-.03,-2.2,.9,.25,.2,2.0)
box(87.9,59.2,Z2,93.6,59.84,Z2+.86,'consgrey',.008); box(87.88,59.17,Z2+.86,93.62,59.85,Z2+.90,'creamtop',.008); COLS.append([87.8,59.17,Z2,93.8,59.85,Z2+.95])
for k in range(9): box(87.95+k*.63,59.18,Z2+.08,88.53+k*.63,59.202,Z2+.82,'cream',.004); rod((88.12+k*.63,59.165,Z2+.74),(88.36+k*.63,59.165,Z2+.74),.006,'steel')
for k in range(12): x=88.2+k*.16; box(x-.045,59.42,Z2+.90,x+.045,59.60,Z2+.95,'black',.006); box(x-.03,59.47,Z2+.95,x+.03,59.52,Z2+1.12,'black',.008); rod((x+.018,59.495,Z2+1.12),(x+.018,59.495,Z2+1.24),.006,'black'); box(x-.006,59.418,Z2+.93,x+.006,59.421,Z2+.938,'glow_green')
box(91.6,59.35,Z2+.90,92.0,59.75,Z2+1.3,'darksteel',.02); box(91.68,59.345,Z2+1.0,91.92,59.352,Z2+1.12,'glow_warm'); [cyl(92.3+k*.12,59.5,Z2+.90,.038,.09,'cream',18) for k in range(4)]
box(87.9,59.5,Z2+1.6,93.6,59.84,Z2+2.3,'cream',.008); [box(87.93+k*.71,59.48,Z2+1.63,88.60+k*.71,59.5,Z2+2.27,'walnut',.005) for k in range(8)]
for x,y in ((80.5,50.2),(80.5,54.4),(91.5,50.2),(91.5,54.4)): lampdisc(x,y,Z2+3.45,.34,.75,6,'warm')
for x in (83.4,86,88.6): lampdisc(x,54.0,Z2+3.45,.26,.6,5,'warm',x==86)
seat(78.65,54.9,90); seat(78.65,55.7,90); plant(78.6,53.9,Z2,1.4); camera(93.6,59.0,Z2+3.45,-40); ext(93.6,56.2,Z2); exitsign(86,57.05,Z2+2.45,0); COLS.append([93.5,56.1,Z2,93.75,56.3,Z2+.8])
for k in range(7): x=79.5+k*2.2; box(x-.18,48.6,Z2+3.42,x+.18,49.2,Z2+3.448,'darksteel',.004)

# ---------- ярус −3: участок магистральной галереи 0.1
G='g01'; a0,a1=70.0,100.0; yc=60.0; W=4.0
box(a0,56,-.6,a1,64,-.17,'concrete',solid=True); box(a0,57.05,-.17,a1,62.95,-.15,'asphalt',solid=True)
for y0,y1 in ((56,57.05),(62.95,64)): box(a0,y0,-.17,a1,y1,0,'concrete',.02,solid=True)
for y in (57.12,62.72): box(a0,y,-.152,a1,y+.16,-.146,'gratem')
for k in range(5): box(a0+1.5+k*6,59.93,-.15,a0+4.5+k*6,60.07,-.147,'white')
for y in (57.45,62.45): box(a0,y,-.15,a1,y+.1,-.147,'white')
for y in (57.0,62.93): box(a0,y,-.005,a1,y+.08,.004,'yellow')
ops=[(76.30,77.50,2.15)]+[(cx-.72,cx+.72,2.25) for cx in LX]
wall('x',64.0,a0,a1,-.2,3.4,'concrete','concrete',ops,t=.3); wall('x',55.85,a0,a1,-.2,3.4,'concrete','concrete',t=.3)
N=28; rise=2.3; R=lambda q,o=0:(yc-(W+o)*math.cos(q),3.4+(rise+o)*math.sin(q))
def arch(xa,xb,o,mat,solid=False,inner=True):
    b=bmesh.new()
    for i in range(N):
        (y0,z0),(y1,z1)=R(math.pi*i/N,o),R(math.pi*(i+1)/N,o); vs=[b.verts.new(v) for v in ((xa,y0,z0),(xb,y0,z0),(xb,y1,z1),(xa,y1,z1))]; b.faces.new(vs)
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    f=b.faces[0] if hasattr(b.faces,'ensure_lookup_table') and not b.faces.ensure_lookup_table() else None
    b.faces.ensure_lookup_table(); c=b.faces[N//2]; 
    if c.normal.z>0: bmesh.ops.reverse_faces(b,faces=b.faces)
    _add(b,mat,solid)
arch(a0,a1,-.15,'concrete',True)
box(a0,55.7,3.38,a1,56.16,3.42,'concrete'); box(a0,63.84,3.38,a1,64.3,3.42,'concrete')
for k in range(11):                     # стальные арки каждые 3 м: двутавр
    x=a0+k*3.0; x=min(max(x,a0+.12),a1-.12)
    for o0,o1,hw in ((-.15,-.17,.10),(-.17,-.33,.007),(-.33,-.35,.10)):
        b=bmesh.new(); rows=[]
        for i in range(N+1):
            q=math.pi*i/N; (ya_,za_),(yb_,zb_)=R(q,o0),R(q,o1); rows.append([b.verts.new(v) for v in ((x-hw,ya_,za_),(x+hw,ya_,za_),(x+hw,yb_,zb_),(x-hw,yb_,zb_))])
        for r0,r1 in zip(rows,rows[1:]):
            for j in range(4): b.faces.new([r0[j],r0[(j+1)%4],r1[(j+1)%4],r1[j]])
        bmesh.ops.recalc_face_normals(b,faces=b.faces); _add(b,'steelpaint',False)
    for s,y in ((1,56.0),(-1,63.85)):
        if s<0 and 84<x<86: z0=2.6
        else: z0=0
        for d0,d1,hw in ((0,.02,.10),(.02,.18,.007),(.18,.20,.10)): box(x-hw,y+s*d0,z0,x+hw,y+s*d1,3.4,'steelpaint',solid=(z0==0))
        if z0==0: box(x-.17,y,0,x+.17,y+s*.26,.025,'steelpaint'); [cyl(x+u,y+s*.23,.025,.014,.03,'steel',8) for u in (-.13,.13)]
        cyl(x,y+s*.08-.0,3.3,.0001,.0001,'steel',3) if False else None
# трубы на южной стене и под сводом
def pipe(y,z,r,mat,flange=6.0,off=0):
    cyl(a0,y,z,r,a1-a0,mat,24,'X')
    x=a0+off
    while x<a1: cyl(x-.02,y,z,r*1.45,.04,mat,24,'X'); [cyl(x-.035,y+r*1.22*math.cos(q),z+r*1.22*math.sin(q),.012,.07,'steel',6,'X') for q in [i*math.pi/4 for i in range(8)]]; x+=flange
pipe(56.62,2.95,.16,'pipeblue',6,2); pipe(56.62,2.45,.16,'pipered',6,3); pipe(56.50,2.05,.09,'pipegrey',6,4); pipe(56.46,1.75,.06,'pipeyellow',6,5)
for k in range(10):
    x=a0+1.5+k*3; box(x-.04,56.0,1.55,x+.04,56.06,3.2,'steelpaint'); [box(x-.03,56.0,z-.24+.06,x+.03,56.82,z-.16,'steelpaint') for z in (2.95,2.45)]
    [sign(x+.9,56.62+.165,z,.5,.10,180,k2) for z,k2 in ((2.95,'pipe_cold'),(2.45,'pipe_fire'))] if k%3==1 else None
for y,z in ((63.2,3.25),(62.75,3.75)):   # кабельные лотки
    box(a0,y-.2,z,a1,y+.2,z+.015,'steelpaint'); [box(a0,y+s*.2,z,a1,y+s*.215,z+.08,'steelpaint') for s in (-1,1)]
    for q in range(7): cyl(a0,y-.15+q*.05,z+.04,.018+.005*(q%3),a1-a0,('black','cable1','black','cable2')[q%4],8,'X')
    for k in range(10): x=a0+1.5+k*3; rod((x,y-.23,z),(x,y-.23,z+.75),.008,'steel'); rod((x,y+.23,z),(x,y+.23,z+.45),.008,'steel'); box(x-.02,y-.25,z-.03,x+.02,y+.25,z,'steelpaint')
cyl(a0,58.6,4.95,.42,a1-a0,'duct',32,'X'); [cyl(a0+k*1.5,58.6,4.95,.435,.03,'steel',32,'X') for k in range(21)]
for k in range(10): x=a0+1.5+k*3; lamptube(x,60.6,5.28,1.6,'x',1.7,10,'cool',k%2==0); [rod((x+u,60.6,5.28),(x+u,60.6,5.55),.006,'steel') for u in (-.5,.5)]
for xx,s in ((a0,1),(a1,-1)):          # торцевые ворота
    b=[]; box(xx-.15,56,-.2,xx+.15,64,5.9,'concrete',solid=True); 
    for k in range(17): box(xx+s*.15,57.3,-.12+k*.22,xx+s*.19,62.7,.09+k*.22,'steelpaint',.008)
    for y in (57.15,62.7): box(xx+s*.15,y,-.15,xx+s*.28,y+.15,3.75,'darksteel',.006)
    box(xx+s*.15,57.1,3.62,xx+s*.6,62.9,4.1,'darksteel',.01); [box(xx+s*.191,57.3+q*.45,-.12,xx+s*.195,57.52+q*.45,.3,'yellow') for q in range(12)]
sign(70.21,60,2.1,2.6,.5,90,'to_portal',.5); sign(99.79,60,2.1,2.6,.5,270,'to_power',.5)
box(81.6,63.83,2.9,88.4,63.85,3.32,'black'); sign(85,63.82,3.11,3.6,.36,0,'g01lift',.7); exitsign(76.90,63.82,2.42,0); sign(77.95,63.84,1.5,.26,.26,0,'L1')
frame('x',64,76.30,77.50,0,2.15,'steelpaint'); door('g01_L1','x',64,76.30,77.50,0,2.15,'steel',1,'a')
with at(91.2,63.85,0): box(-.4,-.22,.8,.4,0,1.7,'red',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
with at(89.6,63.85,0): box(-.14,-.12,1.2,.14,0,1.6,'yellow',.02); box(-.05,-.17,1.27,.05,-.12,1.53,'black',.02)
for x in (74,86,96): camera(x,63.6,3.2,150)
ext(90.4,63.7,0)

# ================================================================ посты, зоны
POSTS=[dict(p=[85,51.6,Z1],n='ПОСТ 1 · Дежурный вестибюля'),dict(p=[86.6,58.9,Z1],n='ПОСТ 2 · Досмотр'),dict(p=[83.6,53.6,Z2],n='ПОСТ 3 · Оператор камер'),dict(p=[83.9,56.2,Z2],n='ПОСТ 4 · Старший поста'),dict(p=[88.4,53.6,Z2],n='ПОСТ 5 · Оператор доступа'),dict(p=[80.7,58.2,Z2],n='НАЧАЛЬНИК СМЕНЫ'),dict(p=[81,61.2,0],n='ПОСТ 6 · Обход яруса −3')]
AREAS=[[78,50,Z1,90,60,'7.0 — Вестибюль у лифтов, проверка карт'],[80.5,60,Z1,89.5,64,'К1 — Лифтовой холл'],[72,60,Z1,100,64,'К1 — Коридор яруса −1'],[84.4,57.2,Z2,87.6,60,'7.3 — Шлюз поста охраны'],[78,57.2,Z2,84.3,60,'7.3 — Начальник смены охраны'],[78,48,Z2,94,60,'7.3 — Центральный пост охраны'],[72,60,Z2,100,64,'К2 — Коридор яруса −2'],[76,64,0,80,70,'Л1 — Лестница (эвакуация)'],[82,64,0,88,67.3,'2 — Лифт'],[70,56,0,100,64,'0.1 — Магистральная галерея']]

# ================================================================ экспорт
for (g_,m,s),b in BK.items():
    dyn=g_.startswith(('DOOR_','CAR','LAND_'))
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5) if False else None
    me=bpy.data.meshes.new(f'{g_}__{m}'); b.to_mesh(me); b.free(); mt=bpy.data.materials.get(m) or bpy.data.materials.new(m); me.materials.append(mt)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38))
    o=bpy.data.objects.new(f'{g_}__{m}'+('-col' if s and not dyn else ''),me); bpy.context.scene.collection.objects.link(o)
bpy.ops.export_scene.gltf(filepath='godot/world.glb',export_format='GLB',export_apply=False,export_yup=True,export_texcoords=False,export_materials='EXPORT')
json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,signs=SIGNS,posts=POSTS,areas=AREAS,ramps=RAMPS,lifts=LX),open('godot/world.json','w'),ensure_ascii=False)
tri=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects); print('объектов',len(bpy.data.objects),'треугольников',tri,'светильников',len(LIGHTS),'дверей',len(DOORS),'табличек',len(SIGNS)); print(sorted({s['key'] for s in SIGNS})); print(sorted({k[1] for k in BK}))
