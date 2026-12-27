import bpy, bmesh, math, json, random
from mathutils import Matrix, Vector
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
BK={}; COLS=[]; LIGHTS=[]; DOORS=[]; SIGNS=[]; POSTS=[]; AREAS=[]; RAMPS=[]; CHAIRS=[]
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
def door(id,ax,c,a,b,z,h,kind,swing,hinge='a',lock=None,auto=False,txt='',pair=None,slide=False,off=.12,dbl=False):
    """swing: +1/-1 — в сторону большей/меньшей координаты. ax='x' — дверь в стене вдоль x."""
    w=b-a-(.07 if dbl else .13); leaf('DOOR_'+id,w,h-.075,kind)
    s=1 if hinge=='a' else -1; p=(a+.065) if hinge=='a' else (b-.065)
    if kind not in('glass','armor') and id!='73n':     # порог на всю толщину стены
        g0=G; globals()['G']='porog'; u0,u1=c-(.42 if lock and swing<0 else .17),c+(.42 if lock and swing>0 else .17); q=(a-.02,u0,z-.30,b+.02,u1,z+.004) if ax=='x' else (u0,a-.02,z-.30,u1,b+.02,z+.004); box(*q,'darksteel',solid=True); globals()['G']=g0
    if lock:                                           # за дверью следующего этапа — глухая бетонная ниша
        g0=G; globals()['G']='porog'; u,v=sorted((c+swing*.42,c+swing*.60)); q=(a-.3,u,z-.3,b+.3,v,z+h+.4) if ax=='x' else (u,a-.3,z-.3,v,b+.3,z+h+.4); box(*q,'black',solid=True); globals()['G']=g0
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
def ext(x,y,z):                                          # на кронштейне: ручка на высоте 1,45 м, над ним знак
    w=min((60.15,63.85,59.85,64.17,48.15),key=lambda q:abs(q-y)); s=1 if y>w else -1; y=w+s*.12; b=z+.88
    cyl(x,y,b,.075,.46,'red',24,bev=.02); cyl(x,y,b+.46,.03,.06,'black',12); rod((x,y,b+.50),(x+.10,y,b+.48),.012,'black'); tube([(x,y,b+.47),(x-.09,y,b+.42),(x-.095,y,b+.12)],.010,'black',8)
    box(x-.05,w,b+.02,x+.05,w+s*.012,b+.44,'darksteel'); [box(x-.082,w,b+zz,x+.082,w+s*.13,b+zz+.02,'darksteel',.004) for zz in (.10,.34)]; box(x-.05,y-.05,b-.02,x+.05,y+.05,b,'darksteel')
    sign(x,w+s*.006,z+1.80,.22,.22,180 if s>0 else 0,'fire'); COLS.append([x-.1,min(w,w+s*.2),z+.85,x+.1,max(w,w+s*.2),z+1.45])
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
for xx in (76.0,80.0): box(xx-.15,64.0,-.4,xx+.15,70.15,18.2,'concrete',solid=True)
box(76,69.85,-.4,80,70.15,18.2,'concrete',solid=True); box(76,64,18.0,80,70,18.3,'concrete',solid=True); box(76,64,-.4,80,70,0,'concrete',solid=True)
for za,zb in ((3.4,5.988),(9.3,11.988),(15.3,18.0)): box(76.15,63.85,za,79.85,64.15,zb,'concrete',solid=True)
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
    door(f'{name}_w1','y',x0,61.1,62.0,z,2.2,'steel',-1,'a',dbl=True,lock='СЛЕДУЮЩИЙ ЭТАП'); door(f'{name}_w2','y',x0,62.0,62.9,z,2.2,'steel',-1,'b',dbl=True,lock='СЛЕДУЮЩИЙ ЭТАП')
    door(f'{name}_e1','y',x1,61.1,62.0,z,2.2,'steel',1,'a',dbl=True,lock='СЛЕДУЮЩИЙ ЭТАП'); door(f'{name}_e2','y',x1,62.0,62.9,z,2.2,'steel',1,'b',dbl=True,lock='СЛЕДУЮЩИЙ ЭТАП')
    frame('x',64,76.30,77.50,z,z+2.15,'steelpaint'); door(f'{name}_L1','x',64,76.30,77.50,z,2.15,'steel',1,'a'); exitsign(76.90,63.83,z+2.42,0); sign(77.95,63.84,z+1.5,.26,.26,0,'L1')
corridor(Z1,'k1',72,100,3.0,[],[(98.4,99.5,Z1+2.15)],'terrazzo')
K1ops=[(80.65,81.75,Z1+2.9),(82.25,87.75,Z1+2.9),(88.25,89.35,Z1+2.9),(96.4,97.5,Z1+2.15)]
wall('x',60,72,100,Z1,Z1+3.9,'cream','cream',K1ops,skpos='walnut')
frame('x',60,96.4,97.5,Z1,Z1+2.15,'walnut'); door('78','x',60,96.4,97.5,Z1,2.15,'wood',-1,'a',txt='7.8 Конференц-зал 2'); sign(97.9,60.16,Z1+1.5,.34,.2,180,'r78')
frame('x',64,98.4,99.5,Z1,Z1+2.15,'walnut'); door('74','x',64,98.4,99.5,Z1,2.15,'wood',1,'a',txt='7.4 Аппаратная связи'); sign(98.0,63.84,Z1+1.5,.34,.2,0,'r74')
G='k1'; ceil_ac(72,60.15,100,64,Z1+3.0)
for x in (73.6,76.6,79.2,81.9,85,88.1,91,94,97): lampdisc(x,62,Z1+3.0,.36,1.0,6)
for x0,x1 in ((72.15,76.25),(80.7,82.7),(87.3,98.3)): box(x0,63.82,Z1+.95,x1,63.85,Z1+1.0,'brass',.003)
for x0,x1 in ((72.15,80.4),(89.6,96.3)): box(x0,60.15,Z1+.95,x1,60.18,Z1+1.0,'brass',.003)
camera(80.2,60.35,Z1+3.0,130); camera(90,63.7,Z1+3.0,-40); ext(74.2,60.28,Z1); ext(92.3,63.72,Z1); pass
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
    with at(x,y,Z2 if G in('g73','g72') else Z1,rot):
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
    CHAIRS.append([x,y,z])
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
corridor(Z2,'k2',72,100,3.0,[],[],'terrazzo')
k2ops=[(73.5,74.6,Z2+2.15),(85.35,86.65,Z2+2.2),(97.4,98.5,Z2+2.15)]
wall('x',60,72,100,Z2,Z2+3.75,'cream','cream',k2ops,skpos='walnut'); ceil_ac(72,60.15,100,64,Z2+3.0)
G='k2'
for x in (73.6,76.6,79.6,82.6,85.6,88.6,91.6,94.6,97.6): lampdisc(x,62,Z2+3.0,.36,1.0,6)
for a,b,n,k in ((73.5,74.6,'72','r72'),(97.4,98.5,'713','r713')): frame('x',60,a,b,Z2,Z2+2.15,'walnut'); door(n,'x',60,a,b,Z2,2.15,'wood',-1,'a',txt={'72':'7.2 Начальник смены','713':'7.13 Серверная охраны'}[n]); sign(b+.4,60.16,Z2+1.5,.34,.2,180,k)
sign(87.15,60.16,Z2+1.55,.42,.25,180,'r73'); reader(85.05,60.15,Z2+1.05,180); camera(84.4,60.35,Z2+3.0,200); ext(80.6,63.72,Z2); pass
[box(p,60.15,Z2+.95,q,60.18,Z2+1.0,'brass',.003) for p,q in ((72.15,73.4),(75.3,84.9),(87.5,97.3),(99.2,99.85))]; [box(p,63.82,Z2+.95,q,63.85,Z2+1.0,'brass',.003) for p,q in ((72.15,76.25),(78.2,82.7),(87.3,99.85))]
G='g73'
box(78,48,Z2-.3,94,60,Z2-.012,'concrete',solid=True); box(78,48,Z2-.012,94,60,Z2,'carpet',solid=True); box(85.35,59.85,Z2-.012,86.65,60.15,Z2,'darksteel')
wall('x',48,78,94,Z2,Z2+3.75,'concrete','walnut',skpos='walnut'); wall('y',78,48,60,Z2,Z2+3.75,'concrete','cream',skpos='walnut'); wall('y',94,48,60,Z2,Z2+3.75,'cream','concrete',skneg='walnut')
ceil_ac(78,48,94,60,Z2+3.45)
# шлюз
wall('x',57.2,84.35,87.65,Z2,Z2+3.45,'cream','cream',[(85.35,86.65,Z2+2.2)],t=.24,skneg='walnut',skpos='walnut')
for xx in (84.35,87.65): wall('y',xx,57.08,59.85,Z2,Z2+3.45,'cream','cream',t=.24,skneg='walnut',skpos='walnut')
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
def desk(x,y,z,rot,n=1,key=('scr_log','scr_card','scr_map'),top='walnut'):   # человек сидит со стороны +y
    with at(x,y,z,rot):
        box(-.8,-.4,.72,.8,.4,.76,top,.008); box(-.8,-.38,0,-.76,.38,.72,top); box(.4,-.38,.0,.8,.38,.72,top,.005); [box(.42,.381,.05+k*.22,.78,.39,.25+k*.22,'creamtop',.004) for k in range(3)]; box(-.76,-.38,.2,.4,-.36,.72,top); col(-.8,-.4,0,.8,.4,.76)
        for k in range(n):
            with at((k-(n-1)/2)*.57,-.24+abs(k-(n-1)/2)*.06,0,(k-(n-1)/2)*-12): box(-.27,-.015,.9,.27,.015,1.22,'black',.01); sign(0,.018,1.06,.49,.275,180,key[k%3],1.0); box(-.02,-.03,.76,.02,-.01,.95,'darksteel'); box(-.1,-.09,.76,.1,.07,.77,'darksteel')
        box(-.2,.03,.762,.2,.17,.782,'black',.006); box(.27,.05,.762,.33,.15,.785,'black',.012); box(-.72,.0,.762,-.50,.2,.815,'cream',.015); rod((-.70,.05,.845),(-.52,.05,.845),.018,'cream'); [sph(-u,.05,.84,.026,'cream') for u in (.70,.52)]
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
desk(80.15,59.03,Z2,90); ochair(79.25,58.9,Z2,90)
box(80.62,59.3,Z2,84.2,59.84,Z2+.75,'walnut',.008); [box(80.66+k*.5,59.28,Z2+.05,81.12+k*.5,59.302,Z2+.71,'creamtop',.004) for k in range(7)]; COLS.append([80.62,59.28,Z2,84.2,59.85,Z2+.75]); [box(81.0+k*.075,59.45,Z2+.75,81.06+k*.075,59.7,Z2+1.05,('binder','red','binder2')[k%3],.004) for k in range(20)]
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
seat(78.65,54.9,90); seat(78.65,55.7,90); plant(78.6,53.9,Z2,1.4); camera(93.6,59.0,Z2+3.45,-40); ext(93.6,48.3,Z2); exitsign(86,57.05,Z2+2.45,0); COLS.append([93.5,56.1,Z2,93.75,56.3,Z2+.8])
for k in range(7): x=79.5+k*2.2; box(x-.18,48.6,Z2+3.42,x+.18,49.2,Z2+3.448,'darksteel',.004)


# ================================================================ проба 2: 7.8, 7.4, 7.2, 7.13
def lining(ax,c,a0,a1,z,H,mat,side,ops=(),sk='walnut'):   # облицовка готовой стены; side=+1 — помещение в сторону большей координаты
    wall(ax,c+side*.155,a0,a1,z,z+H,mat,mat,ops,t=.02,skneg=sk if side<0 else None,skpos=sk if side>0 else None)
def shell(x0,y0,x1,y1,z,H,floor):
    box(x0,y0,z-.3,x1,y1,z-.012,'concrete',solid=True); box(x0,y0,z-.012,x1,y1,z,floor,solid=True); ceil_ac(x0,y0,x1,y1,z+H)
def rack(x,y,z,rot,k,w=.6,d=1.0,h=2.1):                 # стойка; лицо на -y
    with at(x,y,z,rot):
        box(-w/2+.004,-d/2,.0,w/2-.004,d/2,h,'black',.006); sign(0,-d/2-.004,h/2+.02,w-.05,h-.10,0,'rack'+'ABC'[k%3],.55); rod((w/2-.03,-d/2-.02,.95),(w/2-.03,-d/2-.02,1.2),.008,'steel',8); box(-w/2+.05,d/2,.12,w/2-.05,d/2+.004,h-.1,'darksteel')
def tray(p,q,z,w=.3):                                    # лоток с кабелями вдоль x или y
    (x0,y0),(x1,y1)=p,q
    if abs(x1-x0)>abs(y1-y0):
        box(x0,y0-w/2,z,x1,y0+w/2,z+.012,'steelpaint'); [box(x0,y0+s*w/2,z,x1,y0+s*(w/2+.012),z+.07,'steelpaint') for s in (-1,1)]
        for i in range(6): cyl(x0,y0-w/2+.04+i*(w-.08)/5,z+.035,.016,x1-x0,('black','cable1','cable2')[i%3],8,'X')
    else:
        box(x0-w/2,y0,z,x0+w/2,y1,z+.012,'steelpaint'); [box(x0+s*w/2,y0,z,x0+s*(w/2+.012),y1,z+.07,'steelpaint') for s in (-1,1)]
        for i in range(6): cyl(x0-w/2+.04+i*(w-.08)/5,y0,z+.035,.016,y1-y0,('black','cable1','cable2')[i%3],8,'Y')
# ---------- 7.8 конференц-зал 2
G='r78'; H=3.7; shell(90,48,104,60,Z1,H,'carpet')
wall('x',48,90,104,Z1,Z1+3.9,'concrete','walnut',skpos='brass'); wall('y',104,48,60,Z1,Z1+3.9,'cream','concrete',skneg='walnut'); wall('y',90,48,50,Z1,Z1+3.9,'concrete','concrete'); wall('x',60,100,104,Z1,Z1+3.9,'cream','concrete')
lining('y',90,48.15,59.85,Z1,H,'cream',1); lining('x',60,90.15,103.85,Z1,H,'cream',-1,[(96.4,97.5,Z1+2.15)]); exitsign(96.95,59.80,Z1+2.42,0)
box(93.9,53,Z1+.70,100.1,55,Z1+.75,'walnut',.01); [cyl(x,54,Z1+.70,1.0,.05,'walnut',48,bev=.01) for x in (93.9,100.1)]; box(94.2,53.88,Z1+.751,99.8,54.12,Z1+.754,'black')
for x in (94.4,97,99.6): box(x-.10,53.4,Z1,x+.10,54.6,Z1+.70,'walnut',.02); box(x-.16,53.3,Z1,x+.16,54.7,Z1+.03,'brass',.006)
COLS.append([92.95,53,Z1,101.05,55,Z1+.76])
for i in range(6):
    x=94.25+i*1.1; ochair(x,52.45,Z1,180+(i%3-1)*5); ochair(x,55.55,Z1,(i%3-1)*-6); 
    for y,s in ((53.22,1),(54.78,-1)): box(x-.105,y-.148,Z1+.751,x+.105,y+.148,Z1+.756,'paper'); rod((x+.15,y-.07,Z1+.756),(x+.15,y+.07,Z1+.756),.004,'black',6); cyl(x-.18,y+s*.10,Z1+.75,.032,.11,'glass',18)
ochair(101.5,54,Z1,-90)
for x in (95.2,97,98.8): cyl(x,54.0,Z1+.754,.05,.02,'black',20); rod((x,54,Z1+.77),(x+.02,54,Z1+.98),.005,'darksteel',6)
box(90.166,52.1,Z1+.95,90.20,55.9,Z1+3.1,'walnut',.006); sign(90.205,54,Z1+2.02,3.5,1.97,90,'slide',.9); light(91.6,54,Z1+2.0,.35,4,'neutral',False)
box(96.0,53.82,Z1+3.25,96.45,54.18,Z1+3.42,'cream',.02); cyl(95.97,54,Z1+3.33,.045,.05,'black',20,'X'); rod((96.22,54,Z1+3.42),(96.22,54,Z1+H),.02,'steel')
for x in (92.4,97,101.6):
    for y in (50.4,57.2): lampdisc(x,y,Z1+H,.5,1.2,7,sh=(x==97))
for x in (94.6,97,99.4): cyl(x,54,Z1+2.62,.26,.16,'brass',32,r2=.10); cyl(x,54,Z1+2.612,.23,.01,'glow_warm',32); rod((x,54,Z1+2.78),(x,54,Z1+H),.006,'black',6); light(x,54,Z1+2.45,.7,4,'warm',x==97)
for i in range(11): x=91.2+i*1.16; box(x-.012,48.15,Z1+.1,x+.012,48.165,Z1+H,'brass')
box(93.4,48.16,Z1+.12,100.6,48.62,Z1+.80,'walnut',.01); box(93.35,48.15,Z1+.80,100.65,48.65,Z1+.83,'creamtop',.008); [box(93.45+i*.9,48.615,Z1+.16,94.29+i*.9,48.635,Z1+.76,'cream',.005) for i in range(8)]; COLS.append([93.35,48.15,Z1,100.65,48.66,Z1+.9])
cyl(94.4,48.4,Z1+.83,.09,.30,'steel',28,bev=.01); [cyl(94.75+i*.11,48.4,Z1+.83,.036,.09,'cream',18) for i in range(6)]; [cyl(96.2+i*.13,48.4,Z1+.83,.032,.24,'glass',16) for i in range(5)]
for i in range(3): sign(98.0+i*.95,48.175,Z1+2.15,.62,.62,180,('clock','clock_k','clock_u')[i],.35); sign(98.0+i*.95,48.175,Z1+1.68,.62,.15,180,f'tz{i}')
for i in range(5): box(103.80,49.0+i*2.12,Z1+.5,103.85,50.95+i*2.12,Z1+3.1,'chair',.02)
plant(90.75,48.8,Z1,1.9); plant(103.3,59.3,Z1,1.8); camera(103.5,48.6,Z1+H,40); ext(95.6,59.6,Z1); pass
# ---------- 7.4 аппаратная связи
G='r74'; H=3.5; shell(92,64,106,74,Z1,H,'rubber')
wall('x',74,92,106,Z1,Z1+3.8,'cream','concrete',skneg='walnut'); wall('y',92,64,74,Z1,Z1+3.8,'concrete','cream',skpos='walnut'); wall('y',106,64,74,Z1,Z1+3.8,'cream','concrete',skneg='walnut'); wall('x',64,100,106,Z1,Z1+3.8,'concrete','concrete'); wall('x',64,92,100,Z1+3.3,Z1+3.8,'concrete','concrete')
lining('x',64,92.15,105.85,Z1,H,'cream',1,[(98.4,99.5,Z1+2.15)]); exitsign(98.95,64.20,Z1+2.42,180)
for q,x in enumerate((94.3,97.8,101.3)):
    for i in range(7): rack(x,69.2+i*.6,Z1,90,q+i)
    COLS.append([x-.5,68.9,Z1,x+.52,73.1,Z1+2.1]); tray((x,67.0),(x,73.8),Z1+2.55); [rod((x+s*.17,y,Z1+2.55),(x+s*.17,y,Z1+H),.006,'steel',6) for s in (-1,1) for y in (67.4,70.2,73)]
    sign(x+.505,68.89,Z1+2.3,.1,.1,90,'tz0') if False else None; box(x-.3,68.86,Z1+1.5,x+.3,68.9,Z1+1.9,'black',.006); sign(x,68.855,Z1+1.7,.56,.36,0,f'row{q}',.5)
tray((92.2,67.2),(105.8,67.2),Z1+2.68,.4); tray((92.45,64.4),(92.45,73.6),Z1+2.68,.4)
for x in (96.05,99.55,103.4): lamptube(x,70.9,Z1+H,1.6,'y',1.1,7,'cool'); 
for x in (94.6,99.0,103.2): lamptube(x,65.6,Z1+H,1.6,'x',1.0,7,'neutral',x==99.0)
console(103.2,64.75,3.8,2,2,Z1); ochair(102.25,65.75,Z1,5); ochair(104.15,65.75,Z1,-8)
box(101.3,64.17,Z1+1.45,105.1,64.21,Z1+2.95,'black',.006); sign(103.2,64.215,Z1+2.2,3.7,1.4,180,'commboard',1.0); light(103.2,65.0,Z1+2.2,.35,3.5,'screen',False)
sign(100.4,64.175,Z1+2.3,.5,.5,180,'clock',.35); sign(100.4,64.175,Z1+1.92,.5,.12,180,'tz0')
box(92.17,65.2,Z1+.3,92.42,68.4,Z1+2.4,'consgrey',.008); COLS.append([92.15,65.2,Z1,92.45,68.4,Z1+2.4])   # ввод антенных кабелей
for i in range(16):
    for j in range(5): cyl(92.42,65.45+i*.18,Z1+.6+j*.36,.018,.05,'brass',10,'X'); 
for i in range(8): tube([(92.47,65.45+i*.36,Z1+.6+(i%5)*.36),(92.62,65.45+i*.36,Z1+.75+(i%5)*.36),(92.55,65.5+i*.36,Z1+2.68)],.013,('black','cable1','cable2')[i%3],8)
sign(92.425,66.8,Z1+2.22,1.6,.2,90,'antenna')
box(94.0,64.17,Z1,97.4,64.62,Z1+2.0,'cream',.01); [box(94.03+i*.565,64.62,Z1+.06,94.56+i*.565,64.64,Z1+1.95,'consgrey',.005) for i in range(6)]; COLS.append([94,64.15,Z1,97.4,64.66,Z1+2])
ext(100.0,64.36,Z1); pass; camera(105.6,73.6,Z1+H,-140)
# ---------- 7.2 начальник смены
G='g72'; H=3.45; shell(70,48,78,60,Z2,H,'carpet')
wall('x',48,70,78,Z2,Z2+3.75,'concrete','walnut',skpos='brass'); wall('y',70,48,60,Z2,Z2+3.75,'concrete','cream',skpos='walnut'); wall('x',60,70,72,Z2,Z2+3.75,'concrete','concrete')
lining('y',78,48.15,59.85,Z2,H,'cream',-1); lining('x',60,70.15,77.85,Z2,H,'cream',-1,[(73.5,74.6,Z2+2.15)]); exitsign(74.05,59.80,Z2+2.42,0)
desk(73.1,51.3,Z2,180,3); 
with at(74.75,51.3,Z2,180): box(-.8,-.4,.72,.8,.4,.76,'walnut',.008); box(-.8,-.38,0,-.76,.38,.72,'walnut'); box(.76,-.38,0,.8,.38,.72,'walnut'); col(-.8,-.4,0,.8,.4,.76); box(-.3,-.2,.762,.0,.02,.768,'paper'); box(.15,-.15,.762,.4,.15,.80,'binder',.004); box(.45,-.1,.762,.65,.1,.82,'red',.015); rod((.47,-.03,.85),(.63,-.03,.85),.018,'red'); [sph(u,-.03,.845,.026,'red') for u in (.47,.63)]
ochair(73.4,50.4,Z2,180)
sign(74,48.18,Z2+2.15,4.2,2.1,180,'mimic',.7); box(71.85,48.15,Z2+1.05,76.15,48.17,Z2+3.25,'black',.004)
for i in range(4): seat(70.68,53.6+i*.8,90)
with at(72.0,54.8,Z2): box(-.3,-.6,.38,.3,.6,.42,'walnut',.008); [rod((sx*.25,sy*.5,0),(sx*.25,sy*.5,.38),.014,'brass') for sx in (-1,1) for sy in (-1,1)]; box(-.1,-.3,.42,.12,.0,.426,'paper2'); col(-.3,-.6,0,.3,.6,.42)
cyl(76.0,55.9,Z2+.72,.65,.035,'walnut',44,bev=.008); cyl(76.0,55.9,Z2,.30,.02,'steel',32); cyl(76.0,55.9,Z2+.02,.045,.70,'steel',18); COLS.append([75.5,55.4,Z2,76.5,56.4,Z2+.75])
for a in (45,135,225,315): q=math.radians(a); ochair(76.0+1.02*math.cos(q),55.9+1.02*math.sin(q),Z2,a-90)
box(77.35,49.2,Z2,77.84,53.6,Z2+2.1,'walnut',.008); [box(77.33,49.23+i*.73,Z2+.05,77.352,49.92+i*.73,Z2+2.05,'creamtop',.005) for i in range(6)]; COLS.append([77.3,49.2,Z2,77.85,53.6,Z2+2.1])
sign(70.175,57.7,Z2+1.75,2.2,1.4,90,'sched',.25); box(70.15,56.55,Z2+1.0,70.168,58.85,Z2+2.5,'walnut',.004); sign(77.82,57.9,Z2+2.3,.55,.55,270,'clock',.35)
for x in (72,76):
    for y in (50.6,54.2,57.8): lampdisc(x,y,Z2+H,.4,1.05,6,sh=(y==54.2))
plant(70.7,49.0,Z2,1.8); ext(72.6,59.6,Z2); pass; camera(77.5,59.5,Z2+H,130)
# ---------- 7.13 серверная охраны, архив камер
G='g713'; shell(94,48,110,60,Z2,H,'raised')
wall('x',48,94,110,Z2,Z2+3.75,'concrete','cream',skpos='walnut'); wall('y',110,48,60,Z2,Z2+3.75,'cream','concrete',skneg='walnut'); wall('x',60,100,110,Z2,Z2+3.75,'cream','concrete')
lining('y',94,48.15,59.85,Z2,H,'cream',1); lining('x',60,94.15,109.85,Z2,H,'cream',-1,[(97.4,98.5,Z2+2.15)]); exitsign(97.95,59.80,Z2+2.42,0)
for i in range(1,26): box(94.15+i*.6-.002,48.15,Z2,94.15+i*.6+.002,59.85,Z2+.0015,'darksteel')
for i in range(1,20): box(94.15,48.15+i*.6-.002,Z2,109.85,48.15+i*.6+.002,Z2+.0015,'darksteel')
for q,x in enumerate((96.1,99.6,103.1,106.6)):
    for i in range(11): rack(x,49.9+i*.6,Z2,90 if q%2==0 else -90,q+i)
    COLS.append([x-.52,49.6,Z2,x+.52,56.2,Z2+2.1]); tray((x,48.4),(x,57.6),Z2+2.5); [rod((x+s*.17,y,Z2+2.5),(x+s*.17,y,Z2+H),.006,'steel',6) for s in (-1,1) for y in (49.5,53,56.6)]
    box(x-.3,56.2,Z2+1.5,x+.3,56.24,Z2+1.9,'black',.006); sign(x,56.245,Z2+1.7,.56,.36,180,f'srv{q}',.5)
tray((94.4,57.4),(109.6,57.4),Z2+2.63,.4)
for x in (97.85,104.85): 
    for i in range(11): box(x-.29,49.61+i*.6,Z2+.001,x+.29,50.17+i*.6,Z2+.003,'gratem')     # решётки холодного прохода
for x in (97.85,101.35,104.85,108.0): 
    for y in (50.8,54.6): lamptube(x,y,Z2+H,1.6,'y',.95,6,'cool',y==50.8)
for x in (96.5,101,105.5): lamptube(x,58.6,Z2+H,1.6,'x',.95,6,'neutral',x==101)
for y in (49.4,52.2,55.0): box(108.95,y-.65,Z2,109.84,y+.65,Z2+2.0,'consgrey',.012); box(108.94,y-.55,Z2+1.35,108.952,y+.55,Z2+1.85,'darksteel'); [box(108.93,y-.55,Z2+1.38+k*.06,108.945,y+.55,Z2+1.41+k*.06,'consgrey') for k in range(8)]; box(108.93,y-.12,Z2+1.05,108.95,y+.12,Z2+1.2,'black'); box(108.925,y-.08,Z2+1.09,108.932,y+.03,Z2+1.16,'glow_green'); COLS.append([108.93,y-.65,Z2,109.85,y+.65,Z2+2])
for i in range(5): y=57.55+i*.42; cyl(94.42,y,Z2+.02,.15,1.35,'red',28,bev=.03); sph(94.42,y,Z2+1.36,.148,'red',(1,1,.55),24); cyl(94.42,y,Z2+1.42,.035,.12,'brass',14); rod((94.42,y,Z2+1.52),(94.42,y,Z2+1.75),.014,'red',10)
rod((94.42,57.45,Z2+1.75),(94.42,59.35,Z2+1.75),.022,'red',12); tube([(94.42,57.45,Z2+1.75),(94.42,57.05,Z2+1.75),(94.42,57.05,Z2+3.2),(109.4,57.05,Z2+3.2)],.022,'red',12); [cyl(x,57.05,Z2+3.08,.03,.12,'steel',14) for x in (97.8,101.3,104.8,108.3)]; COLS.append([94.15,57.35,Z2,94.6,59.5,Z2+1.8])
box(94.16,57.5,Z2+1.05,94.2,59.3,Z2+1.09,'darksteel'); sign(94.18,58.4,Z2+2.35,1.3,.55,90,'gas',.2)
desk(103,59.25,Z2,180,2); ochair(103,58.35,Z2,175); box(105.0,59.25,Z2,108.2,59.84,Z2+1.9,'cream',.01); [box(105.03+i*.64,59.23,Z2+.06,105.61+i*.64,59.25,Z2+1.85,'consgrey',.005) for i in range(5)]; COLS.append([105,59.2,Z2,108.2,59.85,Z2+1.9])
ext(99.2,59.6,Z2); rack(100.7,59.33,Z2,0,1,.8,1.0); COLS.append([100.3,58.83,Z2,101.1,59.84,Z2+2.1]); sign(100.7,58.815,Z2+2.3,.8,.2,0,'vlink1',.3); box(100.3,58.82,Z2+2.18,101.1,58.86,Z2+2.42,'black',.004); tube([(100.7,59.4,Z2+2.1),(100.7,59.4,Z2+2.8),(100.7,57.4,Z2+2.8)],.05,'cable2',12); box(101.75,59.80,Z2+1.5,104.25,59.84,Z2+2.75,'black',.006); sign(103,59.795,Z2+2.125,2.42,1.17,0,'vlink2',.9); pass; camera(109.5,59.5,Z2+H,130); camera(94.5,48.5,Z2+H,-50)

# ---------- ярус −3: участок магистральной галереи 0.1: выработка в скале — бетонные стены, свод из набрызг-бетона на анкерах
import numpy as np
G='g01'; a0,a1=70.0,100.0; yc=60.0; W=3.95; rise=2.2
box(a0,56,-.6,a1,64,-.17,'concrete',solid=True); box(a0,57.05,-.17,a1,62.95,-.15,'floorc',solid=True)
for y0,y1 in ((56,57.0),(63.0,64)): box(a0,y0,-.17,a1,y1,0,'concrete',solid=True)
for y,s_ in ((57.0,1),(63.0,-1)): box(a0,y,-.17,a1,y+s_*.05,.004,'galv',solid=True)                       # стальной уголок бордюра
for y in (57.10,62.72): box(a0,y,-.152,a1,y+.18,-.146,'gratem')
for k in range(7): x=70+k*5; box(x-.012,57.3,-.1505,x+.012,62.7,-.1485,'black')                         # швы плиты
for s_ in (-1,1):                                                                                      # рельсы под тележку для криостатов, 1435 мм
    y=yc+s_*.7525; box(a0,y-.075,-.1505,a1,y+.075,-.1485,'black'); box(a0,y-.036,-.151,a1,y+.036,-.1465,'railtop')
for y in (57.42,62.50): box(a0,y,-.1505,a1,y+.08,-.1488,'yellow')
ops=[(76.30,77.50,2.15)]+[(cx-.72,cx+.72,2.25) for cx in LX]
wall('x',64.0,a0,a1,-.2,3.4,'concrete','concrete',ops,t=.3); wall('x',55.85,a0,a1,-.2,3.4,'concrete','concrete',t=.3)
# сборные стеновые щиты 3 м: выступ 6 см, между ними шов
def panels(y,s_,spans):
    for p,q in spans:
        x=p
        while x<q-.3:
            e=min(x+3,q); box(x+.02,y,.06,e-.02,y+s_*.06,1.66,'concrete',.018); box(x+.02,y,1.70,e-.02,y+s_*.06,3.20,'concrete',.018); x=e
panels(56.0,1,((70.15,72),(72,99.85))); panels(63.85,-1,((70.15,72),(72,75.4),(89,99.85)))
for y,s_ in ((56.0,1),(63.85,-1)): box(a0,y-s_*.05,3.24,a1,y+s_*.16,3.46,'concrete',.02,solid=True)       # пята свода
for x0,x1 in ((75.45,75.75),(88.65,88.95)): box(x0,63.55,0,x1,63.86,3.24,'concrete',.03,solid=True)      # портал у лифтов и лестницы
# свод: неровный набрызг-бетон
nx,nq=150,56; rg=np.random.default_rng(11)
def nz(kx,kq):                       # гладкий шум
    g=rg.random((kq+3,kx+3)); X=np.linspace(0,kx,nx+1); Q=np.linspace(0,kq,nq+1); ix=X.astype(int); iq=Q.astype(int); f=lambda t:t*t*(3-2*t); fx=f(X-ix)[None]; fq=f(Q-iq)[:,None]
    a=g[np.ix_(iq,ix)]; b_=g[np.ix_(iq,ix+1)]; c=g[np.ix_(iq+1,ix)]; d=g[np.ix_(iq+1,ix+1)]; return (a*(1-fx)+b_*fx)*(1-fq)+(c*(1-fx)+d*fx)*fq
dsp=.13*nz(14,6)+.07*nz(40,16)+.035*nz(100,38)
ang=lambda i: math.pi*i/nq
def vp(x,q,o): return (x,yc-(W-o)*math.cos(q),3.42+(rise-o)*math.sin(q))
bm=bmesh.new(); vv=[[bm.verts.new(vp(a0+(a1-a0)*k/nx,ang(i),dsp[i,k]*(.25+.75*min(1,4*math.sin(ang(i)))))) for k in range(nx+1)] for i in range(nq+1)]
for i in range(nq):
    for k in range(nx): bm.faces.new((vv[i][k],vv[i+1][k],vv[i+1][k+1],vv[i][k+1]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.faces.ensure_lookup_table(); c=bm.faces[(nq//2)*nx+nx//2]
if c.normal.z>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
_add(bm,'shot',True)
def dq(x,q): return dsp[min(nq,int(round(q/math.pi*nq))),min(nx,max(0,int(round((x-a0)/(a1-a0)*nx))))]
def innorm(q): ny,nz_=math.cos(q)/W,-math.sin(q)/rise; l=math.hypot(ny,nz_); return ny/l,nz_/l
# анкеры: шаг 1,8 м, в шахматном порядке (по расчёту крепи)
for k in range(17):
    x=a0+.7+k*1.8
    for m in range(6 if k%2 else 5):
        q=math.pi*((m+.5)/6 if k%2 else (m+1)/6); 
        if not .22<q<math.pi-.22: continue
        o=dq(x,q)+.012; px,py,pz=vp(x,q,o); ny,nz_=innorm(q); th=math.degrees(math.atan2(-ny,nz_))
        box(px-.10,py-.10,pz-.006,px+.10,py+.10,pz+.006,'galv',.003,rot=('X',th)); rod((px,py,pz),(px,py+ny*.045,pz+nz_*.045),.028,'galv',6); rod((px,py,pz),(px,py+ny*.10,pz+nz_*.10),.016,'galv',8)
# дренажные полосы: вода со скалы уходит в лоток
for x in (73.6,82.6,91.6,97.9):
    for i in range(3,nq-3):
        q0,q1=ang(i),ang(i+1); o=max(dq(x,q0),dq(x,q1))+.035; p,q_=vp(x,q0,o),vp(x,q1,o); m=bmesh.new(); m.faces.new([m.verts.new(v) for v in ((x-.16,p[1],p[2]),(x-.16,q_[1],q_[2]),(x+.16,q_[1],q_[2]),(x+.16,p[1],p[2]))]); m.faces.ensure_lookup_table()
        m.normal_update()
        if m.faces[0].normal.dot(Vector((0,*innorm(q0))))<0: bmesh.ops.reverse_faces(m,faces=m.faces)
        _add(m,'drain',False)
        if i%6==0: box(x-.19,p[1]-.02,p[2]-.004,x+.19,p[1]+.02,p[2]+.004,'galv',rot=('X',math.degrees(math.atan2(-innorm(q0)[0],innorm(q0)[1]))))
    rod((x,56.13,3.3),(x,56.13,.0),.045,'galv',14); [box(x-.07,56.06,zz,x+.07,56.19,zz+.03,'darksteel') for zz in (.5,1.6,2.7)]
# эстакада труб у южной стены: стойки из швеллера, консоли, хомуты
def ring(x,y,z,r,w,mat): cyl(x-w/2,y,z,r,w,mat,28,'X')
for k in range(11):
    x=min(max(a0+k*3.0,a0+.35),a1-.35); box(x-.05,56.06,0,x+.05,56.14,3.2,'galv',.004); box(x-.10,56.06,0,x+.10,56.22,.02,'galv')
    for z,l in ((2.42,.72),(1.80,.50),(1.36,.36)): box(x-.035,56.14,z-.07,x+.035,56.14+l,z,'galv',.004); poly([(x,56.14,z-.30),(x,56.14,z-.07),(x,56.14+l*.7,z-.07)],'galv'); poly([(x,56.14,z-.07),(x,56.14,z-.30),(x,56.14+l*.7,z-.07)],'galv')
for y,z,r_ in ((56.50,2.62,.20),):                                                                    # холодная вода в алюминиевом кожухе
    cyl(a0,y,z,r_,a1-a0,'alu',36,'X'); [ring(a0+.5+k*1.0,y,z,r_+.006,.03,'galv') for k in range(30)]
cyl(a0,56.42,1.885,.085,a1-a0,'pipered',28,'X'); [ring(a0+1.2+k*3,56.42,1.885,.115,.09,'pipered') for k in range(10)]; [cyl(a0+1.2+k*3+u,56.42+.095*math.cos(t),1.885+.095*math.sin(t),.011,.13,'galv',6,'X') for k in range(10) for u in (-.065,) for t in (0,math.pi)]
cyl(a0,56.62,1.85,.045,a1-a0,'galv',18,'X'); [ring(a0+2.2+k*3,56.62,1.85,.058,.06,'galv') for k in range(10)]
cyl(a0,56.36,1.415,.055,a1-a0,'alu',20,'X'); [ring(a0+.8+k*1.5,56.36,1.415,.059,.02,'galv') for k in range(20)]
for x in (79.4,93.4):                                                                                # задвижки с маховиком
    cyl(x-.16,56.42,1.885,.13,.32,'consgrey',24,'X',bev=.01); [ring(x+s_*.17,56.42,1.885,.15,.03,'consgrey') for s_ in (-1,1)]; rod((x,56.42,1.98),(x,56.42,2.02),.05,'consgrey',16); rod((x,56.5,1.885),(x,56.82,1.885),.016,'galv',10)
    pts=[(x+.13*math.cos(t),56.82,1.885+.13*math.sin(t)) for t in [i*math.pi/10 for i in range(21)]]; tube(pts,.011,'pipered',8); [rod((x,56.82,1.885),(x+.13*math.cos(t),56.82,1.885+.13*math.sin(t)),.008,'pipered',6) for t in (0,math.pi*2/3,math.pi*4/3)]
for k in range(4):
    x=73.0+k*8; sign(x,56.705,2.62,.55,.11,180,'pipe_cold'); sign(x+1.3,56.508,1.885,.42,.075,180,'pipe_fire')
# кабельные лестницы у северной стены: с перекладинами, на консолях и подвесах
for z,wd in ((3.62,.55),(3.98,.55)):
    y=63.02; [box(a0,y+s_*wd/2-.012,z,a1,y+s_*wd/2+.012,z+.09,'galv') for s_ in (-1,1)]
    for k in range(100): box(a0+.15+k*.3-.015,y-wd/2,z+.01,a0+.15+k*.3+.015,y+wd/2,z+.03,'galv')
    for q in range(7): r_=(.030,.022,.030,.018,.026,.018,.022)[q]; cyl(a0,y-.21+q*.07+.004*(q%2),z+.03+r_,r_,a1-a0,('black','cable1','black','black','cable2','black','cable1')[q],10,'X')
for k in range(15): x=a0+1.0+k*2; [rod((x,63.02+s_*.30,3.58),(x,63.02+s_*.30,4.6-.18*(s_>0)*2),.008,'galv',6) for s_ in (-1,1)]; [box(x-.02,62.68,z-.04,x+.02,63.36,z,'galv') for z in (3.62,3.98)]
# воздуховод: прямоугольный, оцинкованный, с фланцами и решётками
box(a0,57.95,4.22,a1,58.95,4.72,'galv')
for k in range(24): x=a0+.62+k*1.25; box(x-.02,57.915,4.185,x+.02,58.985,4.755,'galv',.003); 
for k in range(12): x=a0+1.25+k*2.5; [rod((x,y,4.16),(x,y,5.25),.007,'galv',6) for y in (57.88,59.02)]; box(x-.02,57.84,4.13,x+.02,59.06,4.17,'galv')
for k in range(5):
    x=73.1+k*5; box(x-.4,58.95,4.30,x+.4,58.965,4.62,'darksteel'); [box(x-.38,58.962,4.32+m*.042,x+.38,58.975,4.34+m*.042,'galv') for m in range(7)]
# свет: линейные светильники на шинопроводе
box(a0,60.57,4.86,a1,60.63,4.92,'galv')
for k in range(15): x=a0+1+k*2; rod((x,60.6,4.92),(x,60.6,5.5),.006,'galv',6)
for k in range(10): x=a0+1.5+k*3; box(x-.75,60.52,4.78,x+.75,60.68,4.86,'steelpaint',.008); box(x-.73,60.535,4.762,x+.73,60.665,4.782,'glow_neutral',.006); light(x,60.6,4.5,2.0,9.5,'neutral',k%2==0)
# торцевые ворота: броневые, откатные, в бетонном портале
for xx,s_ in ((a0,1),(a1,-1)):
    box(xx-.15,55.6,-.2,xx+.15,64.4,5.9,'concrete',solid=True)
    for y0,y1 in ((56.9,57.35),(62.65,63.1)): box(xx+s_*.15,y0,-.17,xx+s_*.75,y1,4.05,'concrete',.03,solid=True)
    box(xx+s_*.15,56.9,3.55,xx+s_*.75,63.1,4.05,'concrete',.03,solid=True); gx=xx+s_*.36
    box(xx+s_*.16,57.35,-.15,gx,62.65,3.55,'armor',.01); 
    for z in (.25,.95,1.65,2.35,3.05): box(gx,57.40,z-.06,gx+s_*.07,62.60,z+.06,'armor',.012)
    for y in (57.45,58.7,60,61.3,62.55): box(gx,y-.06,-.12,gx+s_*.09,y+.06,3.5,'armor',.012)
    for y in (58.1,59.35,60.65,61.9):
        for z in (.6,1.3,2.0,2.7): [cyl(gx if s_>0 else gx-.014,y+u,z+v,.018,.014,'galv',8,'X') for u in (-.45,.45) for v in (-.22,.22)]
    [box(gx+s_*.091,57.4+q*.4,-.14,gx+s_*.093,57.6+q*.4,.12,'yellow') for q in range(13)]; box(xx+s_*.16,57.2,-.151,xx+s_*.78,62.8,-.145,'galv')
    cyl(xx+(.75 if s_>0 else -.87),62.88,2.5,.07,.12,'glow_warm',20,'X')
sign(a0+.76,60,3.80,3.2,.36,90,'to_portal',.35); sign(a1-.76,60,3.80,3.2,.36,270,'to_power',.35)
# трафареты, щитки, связь
for k,x in enumerate((74.5,86.5,92.5)): sign(x,56.064,.95,1.5,.42,180,f'st_pk{k}')
for x in (81,96): 
    box(x-.3,56.06,.75,x+.3,56.28,1.25,'consgrey',.012); box(x-.27,56.28,.78,x+.27,56.285,1.22,'steelpaint'); sign(x,56.29,1.08,.16,.14,180,'volt'); [rod((x+u,56.12,0),(x+u,56.12,.75),.018,'galv',10) for u in (-.18,-.08,.08)]
box(81.6,63.83,2.86,88.4,63.85,3.20,'black'); sign(85,63.82,3.03,3.4,.32,0,'g01lift',.7); exitsign(76.90,63.82,2.42,0); sign(77.95,63.84,1.5,.26,.26,0,'L1')
frame('x',64,76.30,77.50,0,2.15,'steelpaint'); door('g01_L1','x',64,76.30,77.50,0,2.15,'steel',1,'a')
for x in (78.9,81.2,88.3): box(x-.09,63.74,2.45,x+.09,63.85,2.70,'darksteel',.01); box(x-.06,63.725,2.48,x+.06,63.742,2.62,'glow_warm'); light(x,63.5,2.45,.55,3.2,'warm',False)
with at(91.2,63.79,0): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
with at(89.9,63.79,0): box(-.14,-.12,1.2,.14,0,1.6,'yellow',.02); box(-.05,-.17,1.27,.05,-.12,1.53,'black',.02)
for x in (74,86,96): camera(x,63.6,3.2,150)
ext(90.4,63.7,0)

# ================================================================ посты, зоны
POSTS=[dict(p=[85,51.6,Z1],n='ПОСТ 1 · Дежурный вестибюля'),dict(p=[86.6,58.9,Z1],n='ПОСТ 2 · Досмотр'),dict(p=[83.6,53.6,Z2],n='ПОСТ 3 · Оператор камер'),dict(p=[83.9,56.2,Z2],n='ПОСТ 4 · Старший поста'),dict(p=[88.4,53.6,Z2],n='ПОСТ 5 · Оператор доступа'),dict(p=[79.25,58.9,Z2],n='НАЧАЛЬНИК СМЕНЫ ОХРАНЫ'),dict(p=[73.4,50.4,Z2],n='НАЧАЛЬНИК СМЕНЫ (7.2)'),dict(p=[102.25,65.75,Z1],n='ДЕЖУРНЫЕ СВЯЗИ (2)'),dict(p=[81,61.2,0],n='ПОСТ 6 · Обход яруса −3')]
AREAS=[[78,50,Z1,90,60,'7.0 — Вестибюль у лифтов, проверка карт'],[80.5,60,Z1,89.5,64,'К1 — Лифтовой холл'],[72,60,Z1,100,64,'К1 — Коридор яруса −1'],[84.4,57.2,Z2,87.6,60,'7.3 — Шлюз поста охраны'],[78,57.2,Z2,84.3,60,'7.3 — Начальник смены охраны'],[78,48,Z2,94,60,'7.3 — Центральный пост охраны'],[90,48,Z1,104,60,'7.8 — Конференц-зал 2'],[92,64,Z1,106,74,'7.4 — Аппаратная связи'],[70,48,Z2,78,60,'7.2 — Начальник смены'],[94,48,Z2,110,60,'7.13 — Серверная охраны, архив камер'],[72,60,Z2,100,64,'К2 — Коридор яруса −2'],[76,64,0,80,70,'Л1 — Лестница (эвакуация)'],[82,64,0,88,67.3,'2 — Лифт'],[70,56,0,100,64,'0.1 — Магистральная галерея']]

# ================================================================ экспорт
for (g_,m,s),b in BK.items():
    dyn=g_.startswith(('DOOR_','CAR','LAND_'))
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5) if False else None
    me=bpy.data.meshes.new(f'{g_}__{m}'); b.to_mesh(me); b.free(); mt=bpy.data.materials.get(m) or bpy.data.materials.new(m); me.materials.append(mt)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38))
    o=bpy.data.objects.new(f'{g_}__{m}'+('-col' if s and not dyn else ''),me); bpy.context.scene.collection.objects.link(o)
bpy.ops.export_scene.gltf(filepath='godot/world.glb',export_format='GLB',export_apply=False,export_yup=True,export_texcoords=False,export_materials='EXPORT')
json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,signs=SIGNS,posts=POSTS,areas=AREAS,ramps=RAMPS,chairs=CHAIRS,lifts=LX),open('godot/world.json','w'),ensure_ascii=False)
tri=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects); print('объектов',len(bpy.data.objects),'треугольников',tri,'светильников',len(LIGHTS),'дверей',len(DOORS),'табличек',len(SIGNS)); print(sorted({s['key'] for s in SIGNS})); print(sorted({k[1] for k in BK}))
