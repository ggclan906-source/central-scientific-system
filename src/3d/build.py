import bpy, bmesh, math, json, random
from mathutils import Matrix, Vector
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
BK={}; COLS=[]; LIGHTS=[]; DOORS=[]; SIGNS=[]; POSTS=[]; AREAS=[]; RAMPS=[]; CHAIRS=[]; PROBES=[]
G='x'                                   # текущая группа (помещение)
XF=[Matrix.Identity(4)]
def bk(mat,solid=False,grp=None):
    k=(grp or G,mat,solid)
    if k not in BK: BK[k]=bmesh.new()
    return BK[k]
PRIM=[]; import numpy as _np
_DIR=_np.array([(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,0,1) if (x,y,z)!=(0,0,0)],float); _DIR/=_np.linalg.norm(_DIR,axis=1)[:,None]
NOC=('glow_','leaf','cable','paper','yellow','white')
def _prim(tmp,mat,solid,grp):
    g=grp or G
    if g.startswith(('DOOR_','CAR','LAND_','GATE_','AUTO','TREE','ROCKM','HOUSE','SECT')) or (not solid and mat.startswith(NOC)): return
    V=_np.array([v.co for v in tmp.verts],float)
    if not len(V): return
    lo,hi=V.min(0),V.max(0); d=hi-lo
    if not solid and d.max()<.22: return
    M=_np.array(XF[-1]); vol=abs(tmp.calc_volume()) if len(V)>=6 and all(len(e.link_faces)==2 for e in tmp.edges) else 0; pr=float(d.prod())
    if len(V)>=8 and pr>0 and vol>.90*pr: P=_np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]); k='b'
    elif len(V)<400 and vol>0 and all(len(e.link_faces)==2 for e in tmp.edges):
        from scipy.spatial import ConvexHull
        try: hv=ConvexHull(V).volume
        except Exception: hv=0
        if hv and vol>.82*hv: P=V if len(V)<=24 else V[_np.unique((V@_DIR.T).argmax(0))]; k='h'
        else: k='t'
    else: k='t'
    if k=='t':
        if not solid and (len(V)>9000 or vol==0 and d.max()<.6): return
        P=_np.array([[tuple(l.vert.co) for l in t] for t in tmp.calc_loop_triangles()],float).reshape(-1,3)
    PRIM.append((g,mat,bool(solid),k,_np.c_[P,_np.ones(len(P))]@M.T[:,:3]))
CL2={'lob6','alc6','k2','g12','c10','c11','c60','c61','c62','g72','g73','r71'}; CLQ={'q7.14','q7.15','q7.16','q6.3'}   # ярус −2: классический стиль
MP2={'walnut':'oak','cream':'plaster','acoustic':'plaster','carpet':'parquet','chair':'leather','seat':'rug'}; MPQ={'walnut':'oak','chair':'leather'}
def _add(tmp,mat,solid,grp=None):
    if G in CL2: mat=MP2.get(mat,mat)
    elif G in CLQ: mat=MPQ.get(mat,mat)
    _prim(tmp,mat,solid,grp)
    tmp.transform(XF[-1]); me=bpy.data.meshes.new('t'); tmp.to_mesh(me); tmp.free(); bk(mat,solid,grp).from_mesh(me); bpy.data.meshes.remove(me)
class at:
    def __init__(s,x,y,z,rot=0): s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')
    def __enter__(s): XF.append(XF[-1]@s.m)
    def __exit__(s,*a): XF.pop()
HOLES=[(91.2,47.7,5.99,92.3,48.3,8.15),(139.8,44.60,-.01,140.3,45.70,2.15),(74.9,49.8,-.01,76.1,50.3,2.15),(74.5,48.28,5.99,74.95,49.38,8.15),(114.9,47.8,5.99,116.0,48.3,8.15),
 (139.6,59.8,9.505,143.6,61.25,10.97),(139.6,59.8,15.505,143.6,61.25,16.97),(74.6,59.8,9.31,78.05,61.25,10.97),(74.6,59.8,15.31,78.05,61.25,16.97),(14.2,59.8,9.62,16.6,60.3,10.9),(14.2,59.8,15.86,16.6,60.3,17.0),(154.3,59.8,9.62,155.7,60.3,10.9),(154.3,59.8,15.86,155.7,60.3,17.0),(72.5,59.8,11.99,73.5,60.3,14.1)]
def rest_(b,h):                                             # что остаётся от коробки b после выреза h
    if not all(b[i]<h[i+3]-1e-4 and b[i+3]>h[i]+1e-4 for i in range(3)): return None
    o=[]; b=list(b)
    for i in range(3):
        if b[i]<h[i]-1e-4: c=b[:]; c[i+3]=h[i]; o.append(c); b[i]=h[i]
        if b[i+3]>h[i+3]+1e-4: c=b[:]; c[i]=h[i+3]; o.append(c); b[i+3]=h[i+3]
    return o
def box(x0,y0,z0,x1,y1,z1,mat,bev=0,solid=False,seg=2,rot=None,grp=None):
    if x1<x0: x0,x1=x1,x0
    if y1<y0: y0,y1=y1,y0
    if HOLES and not rot and (mat!='galv' or G in('sl1','sl2')):
        M_=XF[-1]; e_=[abs(v) for r in range(2) for v in M_[r][:2]]
        if all(v<1e-6 or abs(v-1)<1e-6 for v in e_):         # повороты только на 90 градусов
            p_,q_=M_@Vector((x0,y0,z0)),M_@Vector((x1,y1,z1)); w_=(*[min(p_[i],q_[i]) for i in range(3)],*[max(p_[i],q_[i]) for i in range(3)])
            for h_ in HOLES:
                r_=rest_(w_,h_)
                if r_ is not None:
                    sv_=XF[:]; XF[:]=[Matrix.Identity(4)]
                    for u_ in r_: box(*u_,mat,0,solid,seg,None,grp)
                    XF[:]=sv_; return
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
    p=XF[-1]@Vector((x,y,z)); a=math.degrees(XF[-1].to_euler().z); SIGNS.append(dict(p=list(p),w=w,h=h,a=(face+a)%360,key=key,emit=emit,g=G,**k))
def light(x,y,z,e=1.0,r=6.0,c='warm',sh=True,kind='omni',**k): p=XF[-1]@Vector((x,y,z)); LIGHTS.append(dict(p=list(p),e=e,r=r,c=c,sh=sh,kind=kind,g=G,**k))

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
    if mat=='walnut' and abs(z0-6)<.5: mat='oak'
    for p,q in ((a,a+w),(b-w,b)): box(*((p,c-t/2,z0,q,c+t/2,ztop) if ax=='x' else (c-t/2,p,z0,c+t/2,q,ztop)),mat,.006,solid=True)
    box(*((a,c-t/2,ztop-w,b,c+t/2,ztop) if ax=='x' else (c-t/2,a,ztop-w,c+t/2,b,ztop)),mat,.006,solid=True)

# ---------------------------------------------------------------- двери (отдельные объекты с петлёй в начале координат)
def leaf(name,w,h,kind):
    global G; g0=G; G=name; t=.05
    m={'oak':'oak','oakg':'oak','wood':'walnut','steel':'steelpaint','armor':'armor','glass':'glass','lift':'steel'}[kind]
    if kind=='glass':
        box(0,-.006,.03,w,.006,h-.03,'glass'); box(0,-.02,0,w,.02,.06,'steel',.004); box(0,-.02,h-.06,w,.02,h,'steel',.004); box(w-.05,-.02,.06,w,.02,h-.06,'steel',.004); box(0,-.02,.06,.05,.02,h-.06,'steel',.004)
        for s in (-1,1): box(.10,s*.0065,1.38,w-.10,s*.0075,1.42,'creamglow')
    elif kind=='lift':
        box(0,-.02,0,w,.02,h,'steel',.003); box(.02,-.024,.0,w-.02,.024,.12,'darksteel',.002)
    else:
        t={'wood':.045,'oak':.05,'oakg':.05,'steel':.06,'armor':.10}[kind]
        if kind=='oakg':
            for q in ((0,.008,w,.75),(0,.75,.13,h),(w-.13,.75,w,h),(.13,h-.16,w-.13,h)): box(q[0],-t/2,q[1],q[2],t/2,q[3],m,.004)
            box(.13,-.006,.75,w-.13,.006,h-.16,'glass')
        else: box(0,-t/2,.008,w,t/2,h,m,.004)
        if kind in('oak','oakg'):
            for s in (-1,1):
                for za,zb in (((.16,.92),(1.14,h-.14)) if kind=='oak' else ((.12,.66),)): box(.13,s*(t/2+.010),za,w-.13,s*(t/2-.004),zb,m,.008)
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
            else: cyl(x,min(s*t/2,y),1.03,.011,abs(y-s*t/2),('brass' if kind=='wood' else 'gold' if kind[:3]=='oak' else 'steel'),12,'Y'); rod((x,y,1.03),(x-.13,y,1.03),.010,('brass' if kind=='wood' else 'gold' if kind[:3]=='oak' else 'steel')); box(x-.025,s*t/2,.93,x+.025,s*(t/2+.006),1.13,('brass' if kind=='wood' else 'gold' if kind[:3]=='oak' else 'steel'),.002)
        if kind!='wood' and kind[:3]!='oak': box(w*.30,-t/2-.03,h-.12,w*.30+.3,-t/2,h-.06,'darksteel',.006)
    G=g0
def door(id,ax,c,a,b,z,h,kind,swing,hinge='a',lock=None,auto=False,txt='',pair=None,slide=False,off=.12,dbl=False):
    """swing: +1/-1 — в сторону большей/меньшей координаты. ax='x' — дверь в стене вдоль x."""
    if kind=='wood' and abs(z-6)<.5: kind='oak'
    w=b-a-(.07 if dbl else .13); _x=XF[:]; XF[:]=[Matrix.Identity(4)]; leaf('DOOR_'+id,w,h-.075,kind); XF[:]=_x
    s=1 if hinge=='a' else -1; p=(a+.065) if hinge=='a' else (b-.065)
    if kind not in('glass','armor') and id!='73n':     # порог на всю толщину стены
        g0=G; globals()['G']='porog'; u0,u1=c-(.42 if lock and swing<0 else .17),c+(.42 if lock and swing>0 else .17); q=(a-.02,u0,z-.30,b+.02,u1,z+.004) if ax=='x' else (u0,a-.02,z-.30,u1,b+.02,z+.004); box(*q,'darksteel',solid=True); globals()['G']=g0
    if lock:                                           # за дверью следующего этапа — глухая бетонная ниша
        g0=G; globals()['G']='porog'; u,v=sorted((c+swing*.42,c+swing*.60)); q=(a-.3,u,z-.3,b+.3,v,z+h+.4) if ax=='x' else (u,a-.3,z-.3,v,b+.3,z+h+.4); box(*q,'black',solid=True); globals()['G']=g0
    if kind!='glass': c+=swing*off
    pos=tuple(XF[-1]@Vector((p,c,z) if ax=='x' else (c,p,z))); base={('x','a'):0,('x','b'):180,('y','a'):90,('y','b'):270}[(ax,hinge)]
    op=92*swing*s*(1 if ax=='x' else -1)
    DOORS.append(dict(id=id,p=pos,base=base,open=op,w=w,h=h-.075,t={'wood':.05,'steel':.06,'armor':.12,'glass':.04}.get(kind,.05),kind=kind,lock=lock,auto=auto,txt=txt,pair=pair,slide=slide))

# ================================================================ помещения
Z1,Z2,Z3=12.0,6.0,0.0
def ceil_ac(x0,y0,x1,y1,z,lamps=(),cs=.0):
    box(x0,y0,z,x1,y1,z+.04,'acoustic',solid=True); box(x0,y0,z+.04,x1,y1,z+.3,'concrete',solid=True)
def lampdisc(x,y,z,r=.42,e=1.3,rg=6.5,c='warm',sh=True):
    if G in CL2: return lampop(x,y,z,r*.75,e,rg,c,sh)
    cyl(x,y,z-.10,r,.10,'lampbody',36,bev=.02); cyl(x,y,z-.108,r-.05,.012,'glow_'+c,36); light(x,y,z-.35,e,rg,c,sh)
def ceil_pl(x0,y0,x1,y1,z): box(x0,y0,z,x1,y1,z+.04,'plaster',solid=True); box(x0,y0,z+.04,x1,y1,z+.3,'concrete',solid=True)
def lampop(x,y,z,r=.24,e=1.1,rg=6,c='warm',sh=True):         # опаловый светильник с латунным ободом
    cyl(x,y,z-.05,r,.05,'gold',28); cyl(x,y,z-.13,r*.80,.08,'opal',28,r2=r*.92); light(x,y,z-.35,e,rg,c,sh)
def lamptube(x,y,z,L=1.5,ax='x',e=1.1,rg=7,c='cool',sh=True):
    a,b=(L/2,.09) if ax=='x' else (.09,L/2); box(x-a,y-b,z-.09,x+a,y+b,z,'steelpaint',.01); box(x-a+.03,y-b+.02,z-.112,x+a-.03,y+b-.02,z-.088,'glow_'+c,.01); light(x,y,z-.35,e,rg,c,sh)
def lining(ax,c,a0,a1,z,H,mat,side,ops=(),sk='walnut'):   # облицовка готовой стены; side=+1 — помещение в сторону большей координаты
    wall(ax,c+side*.155,a0,a1,z,z+H,mat,mat,ops,t=.02,skneg=sk if side<0 else None,skpos=sk if side>0 else None)
def shell(x0,y0,x1,y1,z,H,floor):
    box(x0,y0,z-.3,x1,y1,z-.012,'concrete',solid=True); box(x0,y0,z-.012,x1,y1,z,floor,solid=True); ceil_ac(x0,y0,x1,y1,z+H)
def exitsign(x,y,z,face,txt='exit'): sign(x,y,z,.46,.2,face,txt,1.6)
def camera(x,y,z,rot):
    with at(x,y,z,rot): cyl(0,0,-.02,.05,.02,'cream',20); cyl(0,0,-.09,.02,.08,'cream',12); box(-.045,-.16,-.17,.045,.08,-.09,'cream',.012); cyl(0,-.175,-.13,.028,.02,'black',16,'Y')
def ext(x,y,z):                                          # на кронштейне: ручка на высоте 1,45 м, над ним знак
    w=min((60.15,63.85,59.85,64.17,48.15,82.17,0.0),key=lambda q:abs(q-y)); s=1 if y>w else -1; y=w+s*.12; b=z+.88
    cyl(x,y,b,.075,.46,'red',24,bev=.02); cyl(x,y,b+.46,.03,.06,'black',12); rod((x,y,b+.50),(x+.10,y,b+.48),.012,'black'); tube([(x,y,b+.47),(x-.09,y,b+.42),(x-.095,y,b+.12)],.010,'black',8)
    box(x-.05,w,b+.02,x+.05,w+s*.012,b+.44,'darksteel'); [box(x-.082,w,b+zz,x+.082,w+s*.13,b+zz+.02,'darksteel',.004) for zz in (.10,.34)]; box(x-.05,y-.05,b-.02,x+.05,y+.05,b,'darksteel')
    sign(x,w+s*.006,z+1.80,.22,.22,180 if s>0 else 0,'fire'); col(x-.1,min(w,w+s*.2),z+.85,x+.1,max(w,w+s*.2),z+1.45)
def voprpanel(x,y,z,rot):                               # терминал общей системы ВОПР; лицо на -y, спина к стене
    with at(x,y,z,rot):
        box(-.65,-.30,0,.65,0,.92,'consgrey',.012); box(-.65,-.16,.92,.65,0,2.02,'consgrey',.012); box(-.61,-.56,.86,.61,-.28,.92,'creamtop',.01); box(-.66,-.31,0,.66,.0,.08,'black')
        box(-.56,-.175,1.10,.56,-.155,1.80,'black',.006); sign(0,-.178,1.45,1.06,.63,0,'vterm',1.05); box(-.34,-.50,.92,.34,-.34,.94,'black',.006)
        for q in range(4): [box(-.32+c_*.054,-.49+q*.036,.94,-.275+c_*.054,-.46+q*.036,.95,'creamtop',.003) for c_ in range(12)]
        for q in range(8): box(-.50+q*.095,-.172,1.90,-.44+q*.095,-.158,1.95,('glow_green','creamtop','creamtop','glow_warm')[q%4],.003)
        sign(.47,-.163,1.925,.22,.08,0,'vlogo'); col(-.66,-.56,0,.66,0,2.0)
def reader(x,y,z,face):
    with at(x,y,z,face): box(-.045,-.03,0,.045,0,.15,'black',.008); box(-.02,-.032,.105,.02,-.029,.12,'glow_green')

# ---------- шахты лифтов и лестница (все ярусы)
XL=74.7; LY=(51.45,54.35); cx=0.0; OY=64.0
LIFTS=[[XL,cy,90] for cy in LY]; STOPS=[112.8,108,12,6,0]
for i,cy in enumerate(LY):
    G='lift'; XF.append(Matrix.Translation((XL,cy,0))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Translation((0,-OY,0)))
    for xx in (cx-1.4,cx+1.4): box(xx-.1,64.15,-.6,xx+.1,67.2,15.4,'concrete',solid=True)
    box(cx-1.4,67.0,-.6,cx+1.4,67.2,15.4,'concrete',solid=True); box(cx-1.4,64.0,-.8,cx+1.4,67.2,-.6,'concrete',solid=True)
    for xx in (cx-1.24,cx+1.24): box(xx-.03,65.5,-.6,xx+.03,65.6,15.4,'darksteel')
    XF.pop()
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
def landing(zt):                                         # проёмы лифтов на этаже zt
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
    G='lift'; box(XL+.14,52.83,zt+.95,XL+.207,52.97,zt+1.25,'steel',.008)
for zt in (Z1,Z2,Z3): landing(zt)
# холл лифтов: x 74,7–78
OPW=[(cy-.72,cy+.72) for cy in LY]
def lobby(z,y1,H,floor,wm,skirt,lamps='warm'):
    global G
    G=f'lob{int(z)}'; box(XL,50,z-.3,78,y1,z-.012,'concrete',solid=True); box(XL,50,z-.012,78,y1,z,floor,solid=True); (ceil_pl if wm=='plaster' else ceil_ac)(XL,50,78,y1,z+H)
    wall('y',XL,50,y1,z,z+H+.3,'concrete',wm,[(a,b,z+2.25) for a,b in OPW],skpos=skirt)
    for k,y in enumerate([51.6,54.4,57.4][:3 if y1>57 else 2]): (lampop if wm=='plaster' else lampdisc)(76.4,y,z+H,.26 if wm=='plaster' else .36,1.1,6,lamps,k==1)
def alcove(z,H,floor,wm,skirt):                          # ниша 6x3 м на месте прежних лифтов
    global G
    G=f'alc{int(z)}'; box(82,64,z-.3,88,67.3,z-.012,'concrete',solid=True); box(82,63.99,z-.012,88,67.15,z,floor,solid=True); (ceil_pl if wm=='oak' else ceil_ac)(82,64.15,88,67.3,z+H)
    if z>1: [box(a,63.835,z,b,64.17,z+H,'oak' if wm=='oak' else 'cream') for a,b in ((81.99,82.165),(87.835,88.01))]
    wall('x',67.15,82,88,z,z+H+.3,wm,'concrete',skneg=skirt); wall('y',82,64,67.3,z,z+H+.3,'concrete',wm,skpos=skirt); wall('y',88,64,67.3,z,z+H+.3,wm,'concrete',skneg=skirt)
# лестница Л1
G='stair'; X0,X1,Y0,Y1=76.15,79.85,64.15,69.85
box(75.85,64.0,-.4,76.15,70.15,18.2,'concrete',solid=True); wall('y',80.0,64.0,70.15,-.4,18.2,'concrete','concrete',[(64.6,65.8,2.2)])
box(76,69.85,-.4,80,70.15,18.2,'concrete',solid=True); box(76,64,-.4,80,70,0,'concrete',solid=True)
for za,zb in ((3.4,5.988),(9.3,11.988),(15.3,18.0)): box(76.15,63.85,za,79.85,64.15,zb,'concrete',solid=True)
tr,ri=.28,1.5/9; ya=65.88; yb=ya+8*tr
for k in range(6):                      # k-й оборот по 3 м
    z=k*3.0
    if k>0: box(X0,Y0,z-.2,X1,ya,z,'concrete',.008,solid=True); box(X0,Y0,z,X1,ya,z+.012,'terrazzo')
    if k==5: break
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
RAMPS=[r for r in RAMPS if r[2]<14.9]+[[-45.8,62.60,-.15,30.2,62.97,0],[35.8,62.60,-.15,104.2,62.97,0],[109.8,62.60,-.15,197.8,62.97,0],[-45.8,57.40,-.15,197.8,57.03,0]]
G='stair'   # решётка: выше отметки +15 — следующий этап
BK_del=None

# ---------- ярус −1: коридор К1 и вестибюль 7.0
def corridor(z,name,x0,x1,hc,south_ops,north_ops,floor,wm='cream',skirt='walnut',lw='',le='',solidw=False):
    global G; G=name
    box(x0,60,z-.3,x1,64,z-.012,'concrete',solid=True); box(x0,60,z-.012,x1,64,z,floor,solid=True)
    ops=[(76.30,77.50,z+2.15),(82.2,87.8,z+2.8),(73.8,75.0,z+2.2)]+north_ops
    wall('x',64,x0,x1,z,z+3.3,wm,'concrete',ops,skneg=skirt); 
    if solidw: wall('y',x0,60,64,z,z+3.3,'concrete',wm,[(60.15,63.85,z+3.0)] if solidw=='open' else [],skpos=skirt)
    for xx in ((x1,) if solidw else (x0,x1)): wall('y',xx,60,64,z,z+3.3,wm,wm,[(60.7,63.3,z+2.6)],skneg=skirt,skpos=skirt); frame('y',xx,60.7,63.3,z,z+2.6,'oak' if wm=='plaster' else 'steelpaint')       # двери сняты: дальше уже построено
    if not solidw: door(f'{name}_w1','y',x0,61.1,62.0,z,2.2,'steel',-1,'a',dbl=True,lock=lw); door(f'{name}_w2','y',x0,62.0,62.9,z,2.2,'steel',-1,'b',dbl=True,lock=lw)
    G=name; frame('x',64,76.30,77.50,z,z+2.15,'steelpaint'); door(f'{name}_L1','x',64,76.30,77.50,z,2.15,'steel',1,'a'); exitsign(76.90,63.83,z+2.42,0); sign(77.95,63.84,z+1.5,.26,.26,0,'L1')
lobby(Z1,60,3.3,'terrazzo','plaster',None); alcove(Z1,3.0,'carpetg','oak','brass')
corridor(Z1,'k1',14,100,3.0,[],[(98.4,99.5,Z1+2.15),(58.4,59.5,Z1+2.15),(47.4,48.6,Z1+2.15),(15.3,17.7,Z1+2.4)],'terrazzo',wm='plaster',skirt=None,solidw=True)
K1ops=[(75.7,76.9,Z1+2.15),(80.65,81.75,Z1+2.9),(82.25,87.75,Z1+2.9),(88.25,89.35,Z1+2.9),(96.4,97.5,Z1+2.15)]
wall('x',60,56,100,Z1,Z1+3.9,'cream','plaster',K1ops+[(62.8,64.0,Z1+2.15)])
frame('x',60,96.4,97.5,Z1,Z1+2.15,'oak'); door('78','x',60,96.4,97.5,Z1,2.15,'oak',-1,'a',txt='7.8 Конференц-зал 2'); sign(97.9,60.16,Z1+1.5,.34,.2,180,'r78')
frame('x',64,98.4,99.5,Z1,Z1+2.15,'oak'); door('74','x',64,98.4,99.5,Z1,2.15,'oak',1,'a',txt='7.4 Аппаратная связи'); sign(98.0,63.84,Z1+1.5,.34,.2,0,'r74')
G='k1'; box(14,60.15,Z1+3.0,100,64,Z1+3.04,'plaster',solid=True); box(14,60.15,Z1+3.04,100,64,Z1+3.3,'concrete',solid=True)
for x in (17,20.5,24,27.5,31,34.5,38,41.5,45,48.5,52,55.5,59,62.5,66,69.6,73.6,76.6,79.2,81.9,85,88.1,91,94,97): lampop(x,62,Z1+3.0,.24,1.0,6)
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
wall('x',50,78,90,Z1,Z1+3.9,'concrete','oak',skpos='brass'); wall('x',50,XL,78,Z1,Z1+3.6,'concrete','oak',skpos='brass'); wall('y',78,50,60,Z1,Z1+3.9,'plaster','plaster',[(52.4,59.4,Z1+2.9)],skneg='walnut',skpos='walnut'); wall('y',90,50,60,Z1,Z1+3.9,'cream','concrete',skneg='walnut')
ceil_pl(78,50,90,60,Z1+H); box(80.65,59.85,Z1+2.9,89.35,60.15,Z1+2.95,'cream')
for x in (78.4,84,89.7): pass
[(box(x-.25,59.75,Z1,x+.25,60.25,Z1+3.6,'oak',.03,solid=True),box(x-.28,59.72,Z1,x+.28,60.28,Z1+.12,'brass',.01)) for x in (82,88)]
for i in range(3): box(89.835,50.15+i*3.27+.02,Z1+.1,89.85,50.15+i*3.27+3.23,Z1+H,'cream',.004)
for i in range(13): x=78.3+i*.93; box(x-.012,50.15,Z1+.1,x+.012,50.165,Z1+H,'brass')
for x in (80,84,88):
    for y in (51.8,55,58.2): lampop(x,y,Z1+H,.32,1.35,7,sh=(y!=55 or x==84))
sign(85,50.18,Z1+2.45,4.0,1.28,180,'emblem',.35); light(85,51.0,Z1+3.1,.9,4,'warm',False)
def seat(x,y,rot,c='seat',z=None):     # кресло
    with at(x,y,z if z is not None else Z2 if G in('g73','g72') else Z1,rot):
        box(-.33,-.32,.30,.33,.30,.44,c,.05,seg=3); box(-.33,.22,.40,.33,.36,.86,c,.05,seg=3,rot=('X',-10))
        for s in (-1,1): box(s*.33,-.32,.12,s*.37,.36,.60,'walnut',.012); box(s*.31,-.34,.58,s*.39,.36,.62,'walnut',.012)
        for sx in (-1,1):
            for sy in (-.28,.30): rod((sx*.35,sy,0),(sx*.35,sy,.14),.014,'brass')
        col(-.38,-.36,0,.38,.42,.8)
def plant(x,y,z,h=1.7):
    cyl(x,y,z,.20,.42,'cream',28,r2=.27,bev=.01); cyl(x,y,z+.40,.24,.02,'soil',24); col(x-.25,y-.25,z,x+.25,y+.25,z+.9)
    for i in range(26):
        a=i*2.4+random.random(); L=h*(.55+.45*random.random()); lean=.25+.5*random.random(); pts=[]
        for k in range(7): t=k/6; r=min(lean*t*t*L*.75,.40*t*t+.04); pts.append((x+math.cos(a)*r,y+math.sin(a)*r,z+.42+L*(t-.28*t*t*lean*2)))
        b=bmesh.new(); prev=None
        for k,p in enumerate(pts): wd=.045*math.sin(math.pi*min(1,.12+k/6.3)); q=[b.verts.new((p[0]-math.sin(a)*wd*s,p[1]+math.cos(a)*wd*s,p[2]+abs(s)*.01)) for s in (-1,0,1)]; 
        b.verts.ensure_lookup_table()
        for k in range(6):
            for s in range(2): i0=k*3+s; b.faces.new([b.verts[j] for j in (i0,i0+1,i0+4,i0+3)])
        _add(b,'leaf',False)
for x in (83.0,83.85,84.7,86.1,86.95): seat(x,66.55,0,'leather')
plant(85.4,66.6,Z1,1.5); plant(87.5,64.75,Z1,1.3); voprpanel(82.155,65.7,Z1,90); [lampop(x,65.6,Z1+3.0,.24,.9,5) for x in (83.5,86.5)]
for y in (51.9,52.75,53.6): seat(89.3,y,-90,'leather')
plant(89.45,50.7,Z1,1.8)
with at(84.7,65.35,Z1): cyl(0,0,.40,.42,.03,'walnut',36,bev=.008); cyl(0,0,0,.22,.02,'brass',28); cyl(0,0,.02,.03,.38,'brass',14); box(-.15,-.1,.43,.13,.1,.436,'paper'); box(-.1,-.02,.436,.16,.17,.442,'paper2'); col(-.42,-.42,0,.42,.42,.43)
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
    CHAIRS.append(list(XF[-1]@Vector((x,y,z)))+[(lambda d: math.degrees(math.atan2(-d.x,d.y)))(XF[-1].to_3x3()@Matrix.Rotation(math.radians(rot),3,'Z')@Vector((0,-1,0)))])
    with at(x,y,z,rot):
        for i in range(5): a=i*2*math.pi/5; rod((0,0,.10),(.30*math.cos(a),.30*math.sin(a),.07),.018,'darksteel'); cyl(.30*math.cos(a)-.012,.30*math.sin(a),.03,.03,.024,'black',12,'X')
        cyl(0,0,.08,.028,.34,'steel',14); box(-.25,-.25,.42,.25,.23,.51,c,.035,seg=3); box(-.23,.22,.58,.23,.29,1.08,c,.035,seg=3,rot=('X',-8)); box(-.03,.18,.42,.03,.26,.66,'darksteel',.008,rot=('X',-8))
        for s in (-1,1): box(s*.27,-.14,.66,s*.33,.14,.69,'black',.012); rod((s*.30,.0,.46),(s*.30,.0,.66),.012,'darksteel')
        col(-.3,-.28,0,.3,.32,1.0)
ochair(85,51.55,Z1,180); ochair(86.1,51.5,Z1,165)
# досмотр: рамка, интроскоп, ячейки
G='v70'
with at(78.0,58.3,Z1,90):
    for s in (-1,1): box(s*.42,-.28,0,s*.56,.28,2.15,'cream',.03,seg=3,solid=True); box(s*.418,-.2,.3,s*.42,.2,1.9,'darksteel')
    box(-.56,-.28,2.05,.56,.28,2.25,'cream',.03,seg=3,solid=True); box(-.2,.281,2.1,.2,.285,2.2,'glow_green')
with at(78.0,56.7,Z1,90):
    box(-.45,-.65,.25,.45,.65,1.45,'cream',.04,seg=3); box(-.32,-.66,.78,.32,.66,1.25,'black'); box(-.36,-1.55,.62,.36,1.55,.76,'darksteel',.01); box(-.31,-1.55,.76,.31,1.55,.775,'black')
    for s in (-1,1):
        for y in (-1.45,1.45): rod((s*.32,y,0),(s*.32,y,.64),.022,'steel')
        for k in range(8): cyl(-.31,s*(.75+k*.105),.765,.022,.62,'steel',10,'X')
    box(.45,-.62,1.05,.5,-.22,1.35,'black',.01); sign(.502,-.42,1.2,.36,.27,90,'scr_xray',1.0); col(-.45,-1.55,0,.5,1.55,1.45)
with at(75.05,57.75,Z1,180):
    box(-.4,-1.2,0,.2,1.2,1.75,'cream',.01); col(-.42,-1.2,0,.2,1.2,1.75)
    for i in range(6):
        for j in range(5): box(-.415,-1.17+i*.39,.07+j*.33,-.4,-.81+i*.39,.37+j*.33,'walnut',.005); cyl(-.425,-.87+i*.39,.22+j*.33,.012,.012,'brass',10,'X')
sign(75.50,57.75,Z1+1.95,1.5,.22,90,'lockers',.3); box(74.86,56.55,Z1+1.75,75.46,58.95,Z1+2.14,'cream',.01); box(75.46,56.95,Z1+1.83,75.49,58.55,Z1+2.07,'walnut') 
sign(89.82,55.6,Z1+1.75,1.5,1.0,270,'map1',.5); box(89.835,54.8,Z1+1.2,89.85,56.4,Z1+2.3,'brass',.004)
G='v70'                                                  # барьер досмотра в проёме x=78
for a,b in ((52.4,56.2),(57.2,57.72),(58.88,59.4)):
    box(77.992,a,Z1+.05,78.008,b,Z1+2.2,'glass',solid=True); box(77.975,a,Z1,78.025,b,Z1+.06,'steel',.004); box(77.975,a,Z1+2.18,78.025,b,Z1+2.23,'steel',.004)
    for y in (a,b): box(77.97,y-.025,Z1,78.03,y+.025,Z1+2.23,'steel',.004,solid=True)
frame('x',60,75.7,76.9,Z1,Z1+2.15,'steelpaint'); door('evk1','x',60,75.7,76.9,Z1,2.15,'steel',1,'a',txt='аварийный выход в коридор К1'); exitsign(76.3,59.83,Z1+2.42,0); sign(76.3,59.60,Z1+1.35,.5,.16,0,'alarm') if False else None
sign(76.35,50.18,Z1+1.95,2.6,1.2,180,'welcome',.25); reader(77.93,57.46,Z1+1.05,-90); camera(75.1,59.6,Z1+3.3,150); ext(77.3,59.6,Z1)
sign(89.82,58.6,Z1+2.2,.62,.62,270,'clock',.35)
camera(78.4,59.6,Z1+H,150); camera(89.6,50.4,Z1+H,-40); exitsign(84.6,59.83,Z1+3.25,0,'exit_l')

# ---------- ярус −2: коридор К2 и пост охраны 7.3
lobby(Z2,60,3.0,'terrazzo','plaster',None); alcove(Z2,3.0,'carpetg','oak','brass')
corridor(Z2,'k2',20,100,3.0,[],[(59.4,60.6,Z2+2.15),(27.4,28.6,Z2+2.15)],'terrazzo',wm='plaster',skirt=None,solidw='open')
k2ops=[(58.9,60.0,Z2+2.15),(61.85,62.95,Z2+2.2),(66.7,67.8,Z2+2.15),(74.95,77.75,Z2+2.6),(85.35,86.65,Z2+2.2),(97.4,98.5,Z2+2.15)]
wall('x',60,56,100,Z2,Z2+3.75,'cream','plaster',k2ops); ceil_ac(20,60.15,100,64,Z2+3.0)
G='lob6'; wall('x',50,XL,78,Z2,Z2+3.3,'concrete','walnut',[(75.8,77.0,Z2+2.15)],skpos='brass'); lining('y',78,50.0,59.85,Z2,3.0,'cream',-1); sign(77.82,55.2,Z2+1.75,2.2,1.4,270,'dir2',.25); box(77.835,54.05,Z2+1.0,77.85,56.35,Z2+2.5,'brass',.004); plant(77.4,57.6,Z2,1.6); plant(75.3,59.2,Z2,1.4)
frame('x',50,75.8,77.0,Z2,Z2+2.15,'walnut'); door('c60','x',50,75.8,77.0,Z2,2.15,'wood',-1,'a',txt='6 Научный совет'); sign(77.35,50.17,Z2+1.5,.34,.2,180,'r60')
G='alc6'; box(82.3,66.5,Z2,86.4,67.0,Z2+.86,'walnut',.01); box(82.28,66.45,Z2+.86,86.42,67.0,Z2+.90,'creamtop',.008); COLS.append([82.28,66.4,Z2,86.42,67,Z2+.95]); box(82.6,66.6,Z2+.9,83.1,66.95,Z2+1.35,'darksteel',.03); box(82.68,66.595,Z2+1.05,83.02,66.60,Z2+1.25,'glow_warm'); [cyl(83.5+k*.12,66.7,Z2+.9,.038,.09,'cream',18) for k in range(8)]; box(85.4,66.6,Z2+.9,86.1,66.95,Z2+1.3,'steel',.02)
for x in (83.2,86.6): cyl(x,65.2,Z2+.72,.36,.03,'walnut',36,bev=.006); cyl(x,65.2,Z2,.2,.02,'steel',28); cyl(x,65.2,Z2+.02,.03,.70,'steel',14); COLS.append([x-.3,64.9,Z2,x+.3,65.5,Z2+.75])
[lampdisc(x,65.6,Z2+3.0,.34,.9,5) for x in (83.5,86.5)]; sign(85,66.98,Z2+1.9,2.4,.9,0,'cafe',.2)
G='k2'
for x in (22,25.5,29,32.5,36,39.5,43,46.5,50,54,58,61,64,67,70.3,73.6,76.6,79.6,82.6,85.6,88.6,91.6,94.6,97.6): lampdisc(x,62,Z2+3.0,.36,1.0,6)
for a,b,n,k in ((66.7,67.8,'72','r72'),(97.4,98.5,'713','r713')): frame('x',60,a,b,Z2,Z2+2.15,'walnut'); door(n,'x',60,a,b,Z2,2.15,'wood',-1,'a',txt={'72':'7.2 Начальник смены','713':'7.13 Серверная охраны'}[n]); sign(b+.4,60.16,Z2+1.5,.34,.2,180,k)
frame('x',60,58.9,60.0,Z2,Z2+2.15,'walnut'); door('71','x',60,58.9,60.0,Z2,2.15,'wood',-1,'a',txt='7.1 Операторские'); sign(60.4,60.16,Z2+1.5,.34,.2,180,'r71'); frame('x',64,59.4,60.6,Z2,Z2+2.15,'walnut'); door('c11','x',64,59.4,60.6,Z2,2.15,'wood',1,'a',txt='1.2 Галерея наблюдения'); sign(61.0,63.84,Z2+1.5,.34,.2,0,'r12'); sign(87.15,60.16,Z2+1.55,.42,.25,180,'r73'); reader(85.05,60.15,Z2+1.05,180); camera(84.4,60.35,Z2+3.0,200); ext(80.6,63.72,Z2); pass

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
sign(93.83,50.55,Z2+1.95,2.6,.9,270,'alarmboard',.9); box(93.835,49.2,Z2+1.46,93.85,51.9,Z2+2.44,'darksteel',.004)
# пульт на 3 места и место начальника
def desk(x,y,z,rot,n=1,key=('scr_log','scr_card','scr_map'),top='walnut'):   # человек сидит со стороны +y
    with at(x,y,z,rot):
        box(-.8,-.4,.72,.8,.4,.76,top,.008); box(-.8,-.38,0,-.76,.38,.72,top); box(.4,-.38,.0,.8,.38,.72,top,.005); [box(.42,.381,.05+k*.22,.78,.39,.25+k*.22,'creamtop',.004) for k in range(3)]; box(-.76,-.38,.2,.4,-.36,.72,top); col(-.8,-.4,0,.8,.4,.76)
        for k in range(n):
            with at((k-(n-1)/2)*.57,-.24+abs(k-(n-1)/2)*.06,0,(k-(n-1)/2)*-12): box(-.27,-.015,.9,.27,.015,1.22,'black',.01); sign(0,.018,1.06,.49,.275,180,key[k%len(key)],1.0); box(-.02,-.03,.76,.02,-.01,.95,'darksteel'); box(-.1,-.09,.76,.1,.07,.77,'darksteel')
        box(-.2,.03,.762,.2,.17,.782,'black',.006); box(.27,.05,.762,.33,.15,.785,'black',.012); box(-.72,.0,.762,-.50,.2,.815,'cream',.015); rod((-.70,.05,.845),(-.52,.05,.845),.018,'cream'); [sph(-u,.05,.84,.026,'cream') for u in (.70,.52)]
def console(x,y,w,n,screens,z=Z2,live=False):
    with at(x,y,z):
        for s in (-1,1): box(s*w/2,-.45,0,s*(w/2-.05),.45,.74,'walnut',.01)
        box(-w/2,-.45,.05,w/2,-.40,.70,'consgrey',.004); box(-w/2-.02,-.50,.72,w/2+.02,.48,.765,'creamtop',.012,seg=3); box(-w/2,-.50,.765,w/2,-.22,.80,'consgrey',.008)
        col(-w/2,-.5,0,w/2,.45,.77 if live else 1.0)
        for i in range(n):
            cx=-w/2+(i+.5)*w/n
            for k in range(screens):
                sx=cx+(k-(screens-1)/2)*(.553 if live else .60); an=(k-(screens-1)/2)*-14
                with at(sx,-.33+abs(k-(screens-1)/2)*.07,0,an): box(-.265 if live else -.29,-.03,.88 if live else .86,.265 if live else .29,.0,1.18 if live else 1.2,'black',.01); sign(0,.004,1.03,.545,.305,180,('scr_cam','scr_card','scr_log','scr_map')[(i+k)%4],1.1) if not live else None; box(-.025,-.05,.78,.025,-.03,.98,'darksteel'); box(-.1,-.1,.80,.1,.02,.81,'darksteel',.003)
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
box(87.9,59.5,Z2+1.6,93.6,59.84,Z2+2.3,'cream',.008); box(87.6,59.17,Z2,87.9,59.85,Z2+.90,'consgrey'); box(87.6,59.17,Z2+.86,87.9,59.85,Z2+.901,'creamtop'); box(87.6,59.5,Z2+1.6,87.905,59.84,Z2+2.3,'cream'); [box(87.93+k*.71,59.48,Z2+1.63,88.60+k*.71,59.5,Z2+2.27,'walnut',.005) for k in range(8)]
for x,y in ((80.5,50.2),(80.5,54.4),(91.5,50.2),(91.5,54.4)): lampdisc(x,y,Z2+3.45,.34,.75,6,'warm')
for x in (83.4,86,88.6): lampdisc(x,54.0,Z2+3.45,.26,.6,5,'warm',x==86)
seat(78.65,54.9,90); seat(78.65,55.7,90); plant(78.6,53.9,Z2,1.4); camera(93.6,59.0,Z2+3.45,-40); ext(93.6,48.3,Z2); voprpanel(93.845,57.3,Z2,-90); exitsign(86,57.05,Z2+2.45,0); COLS.append([93.5,56.1,Z2,93.75,56.3,Z2+.8])
for k in range(7): x=79.5+k*2.2; box(x-.18,48.6,Z2+3.42,x+.18,49.2,Z2+3.448,'darksteel',.004)


# ================================================================ проба 2: 7.8, 7.4, 7.2, 7.13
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
G='r78'; H=3.7; box(90,48,Z1-.3,104,60,Z1-.012,'concrete',solid=True); box(90,48,Z1-.012,104,60,Z1,'carpetg',solid=True); ceil_pl(90,48,104,60,Z1+H)
wall('x',48,90,104,Z1,Z1+3.9,'concrete','plaster'); wall('y',104,48,60,Z1,Z1+3.9,'plaster','concrete',[(53.2,54.4,Z1+2.1)]); wall('y',90,48,50,Z1,Z1+3.9,'concrete','concrete'); wall('x',60,100,104,Z1,Z1+3.9,'cream','concrete')
lining('y',90,48.15,59.85,Z1,H,'plaster',1,sk=None); lining('x',60,90.15,103.85,Z1,H,'plaster',-1,[(96.4,97.5,Z1+2.15)],sk=None); exitsign(96.95,59.80,Z1+2.46,0)
box(93.9,53,Z1+.70,100.1,55,Z1+.75,'oak',.01); [cyl(x,54,Z1+.70,1.0,.05,'oak',48,bev=.01) for x in (93.9,100.1)]; box(94.2,53.88,Z1+.751,99.8,54.12,Z1+.754,'black')
for x in (94.4,97,99.6): box(x-.10,53.4,Z1,x+.10,54.6,Z1+.70,'oak',.02); box(x-.16,53.3,Z1,x+.16,54.7,Z1+.03,'brass',.006)
COLS.append([92.95,53,Z1,101.05,55,Z1+.76])
for i in range(6):
    x=94.25+i*1.1; ochair(x,52.45,Z1,180+(i%3-1)*5,'leather'); ochair(x,55.55,Z1,(i%3-1)*-6,'leather'); 
    for y,s in ((53.22,1),(54.78,-1)): box(x-.105,y-.148,Z1+.751,x+.105,y+.148,Z1+.756,'paper'); rod((x+.15,y-.07,Z1+.756),(x+.15,y+.07,Z1+.756),.004,'black',6); cyl(x-.18,y+s*.10,Z1+.75,.032,.11,'glass',18)
ochair(101.5,54,Z1,-90,'leather')
for x in (95.2,97,98.8): cyl(x,54.0,Z1+.754,.05,.02,'black',20); rod((x,54,Z1+.77),(x+.02,54,Z1+.98),.005,'darksteel',6)
box(90.166,52.1,Z1+.95,90.20,55.9,Z1+3.1,'oak',.006); sign(90.205,54,Z1+2.02,3.5,1.97,90,'slide',.9); light(91.6,54,Z1+2.0,.35,4,'neutral',False)
box(96.0,53.82,Z1+3.25,96.45,54.18,Z1+3.42,'cream',.02); cyl(95.97,54,Z1+3.33,.045,.05,'black',20,'X'); rod((96.22,54,Z1+3.42),(96.22,54,Z1+H),.02,'steel')
for x in (92.4,97,101.6):
    for y in (50.4,57.2): lampop(x,y,Z1+H,.32,1.5,7,sh=(x==97))
for x in (94.6,97,99.4): cyl(x,54,Z1+2.62,.26,.16,'brass',32,r2=.10); cyl(x,54,Z1+2.612,.23,.01,'glow_warm',32); rod((x,54,Z1+2.78),(x,54,Z1+H),.006,'black',6); light(x,54,Z1+2.45,.7,4,'warm',False)
box(93.4,48.16,Z1+.12,100.6,48.62,Z1+.80,'oak',.01); box(93.35,48.15,Z1+.80,100.65,48.65,Z1+.83,'marbleb',.008); [box(93.45+i*.9,48.615,Z1+.16,94.29+i*.9,48.635,Z1+.76,'oak',.005) for i in range(8)]; COLS.append([93.35,48.15,Z1,100.65,48.66,Z1+.9])
cyl(94.4,48.4,Z1+.83,.09,.30,'steel',28,bev=.01); [cyl(94.75+i*.11,48.4,Z1+.83,.036,.09,'cream',18) for i in range(6)]; [cyl(96.2+i*.13,48.4,Z1+.83,.032,.24,'glass',16) for i in range(5)]
for i in range(3): sign(98.0+i*.95,48.175,Z1+2.15,.62,.62,180,('clock','clock_k','clock_u')[i],.35); sign(98.0+i*.95,48.175,Z1+1.68,.62,.15,180,f'tz{i}')
voprpanel(101.2,59.845,Z1,0); camera(103.5,48.6,Z1+H,40); ext(95.6,59.6,Z1); pass
# ---------- 7.4 аппаратная связи
G='r74'; H=3.5; box(92,64,Z1-.3,106,74,Z1-.012,'concrete',solid=True); box(92,64,Z1-.012,106,74,Z1,'terrazzo',solid=True); ceil_pl(92,64,106,74,Z1+H)
wall('x',74,92,106,Z1,Z1+3.8,'plaster','concrete'); wall('y',92,64,74,Z1,Z1+3.8,'concrete','plaster'); wall('y',106,64,74,Z1,Z1+3.8,'plaster','concrete'); wall('x',64,100,106,Z1,Z1+3.8,'concrete','concrete'); wall('x',64,92,100,Z1+3.3,Z1+3.8,'concrete','concrete')
lining('x',64,92.15,105.85,Z1,H,'plaster',1,[(98.4,99.5,Z1+2.15)],sk=None); exitsign(98.95,64.20,Z1+2.42,180)
for q,x in enumerate((94.3,97.8,101.3)):
    for i in range(7): rack(x,69.2+i*.6,Z1,90,q+i)
    COLS.append([x-.5,68.9,Z1,x+.52,73.1,Z1+2.1]); tray((x,67.0),(x,73.8),Z1+2.55); [rod((x+s*.17,y,Z1+2.55),(x+s*.17,y,Z1+H),.006,'steel',6) for s in (-1,1) for y in (67.4,70.2,73)]
    sign(x+.505,68.89,Z1+2.3,.1,.1,90,'tz0') if False else None; box(x-.3,68.86,Z1+1.5,x+.3,68.9,Z1+1.9,'black',.006); sign(x,68.855,Z1+1.7,.56,.36,0,f'row{q}',.5)
tray((92.2,67.2),(105.8,67.2),Z1+2.68,.4); tray((92.45,64.4),(92.45,73.6),Z1+2.68,.4)
for x in (96.05,99.55,103.4): lampop(x,70.9,Z1+H,.26,1.4,7); 
for x in (94.6,99.0,103.2): lampop(x,65.9,Z1+H,.26,1.3,7,sh=x==99.0)
console(103.2,64.75,3.8,2,2,Z1); ochair(102.25,65.75,Z1,5,'leather'); ochair(104.15,65.75,Z1,-8,'leather')
box(101.3,64.17,Z1+1.45,105.1,64.21,Z1+2.95,'black',.006); sign(103.2,64.215,Z1+2.2,3.7,1.4,180,'commboard',1.0); light(103.2,65.0,Z1+2.2,.35,3.5,'screen',False)
sign(100.4,64.175,Z1+2.3,.5,.5,180,'clock',.35); sign(100.4,64.175,Z1+1.92,.5,.12,180,'tz0')
box(92.17,65.2,Z1+.3,92.42,68.4,Z1+2.4,'consgrey',.008); COLS.append([92.15,65.2,Z1,92.45,68.4,Z1+2.4])   # ввод антенных кабелей
for i in range(16):
    for j in range(5): cyl(92.42,65.45+i*.18,Z1+.6+j*.36,.018,.05,'brass',10,'X'); 
for i in range(8): tube([(92.47,65.45+i*.36,Z1+.6+(i%5)*.36),(92.62,65.45+i*.36,Z1+.75+(i%5)*.36),(92.55,65.5+i*.36,Z1+2.68)],.013,('black','cable1','cable2')[i%3],8)
sign(92.425,66.8,Z1+2.22,1.6,.2,90,'antenna')
box(94.0,64.17,Z1,97.4,64.62,Z1+2.0,'cream',.01); [box(94.03+i*.565,64.62,Z1+.06,94.56+i*.565,64.64,Z1+1.95,'consgrey',.005) for i in range(6)]; COLS.append([94,64.15,Z1,97.4,64.66,Z1+2])
voprpanel(105.845,69.6,Z1,-90); ext(100.0,64.36,Z1); pass; camera(105.6,73.6,Z1+H,-140)
# ---------- 7.2 кабинет начальника смены (44 м²) и 7.2а планёрка смены
XF.append(Matrix.Translation((-6.8,0,0)))
G='g72'; H=3.45; shell(70,48,78,60,Z2,H,'carpet'); YP=54.4
wall('x',48,70,78,Z2,Z2+3.75,'concrete','walnut',skpos='brass'); wall('y',70,48,60,Z2,Z2+3.75,'concrete','cream',[(49.0,50.1,Z2+2.15)],skpos='walnut')
wall('y',78,48,60,Z2,Z2+3.75,'cream','concrete',skneg='walnut'); lining('x',60,70.15,77.85,Z2,H,'cream',-1,[(73.5,74.6,Z2+2.15)]); exitsign(74.05,59.80,Z2+2.42,0)
wall('x',YP,70.15,77.85,Z2,Z2+H,'cream','walnut',[(76.1,77.2,Z2+2.15)],t=.16,skneg='walnut',skpos='brass'); frame('x',YP,76.1,77.2,Z2,Z2+2.15,'walnut',t=.2); door('72a','x',YP,76.1,77.2,Z2,2.15,'wood',-1,'a',txt='7.2а Планёрка смены',off=.03)
frame('y',70,49.0,50.1,Z2,Z2+2.15,'walnut'); door('72w','y',70,49.0,50.1,Z2,2.15,'wood',1,'a',txt='7.1 Операторские')
desk(72.6,56.35,Z2,180,3); ochair(72.6,55.45,Z2,180); sign(72.9,YP+.10,Z2+2.15,2.9,1.45,180,'mimic',.7); box(71.4,YP+.08,Z2+1.38,74.4,YP+.095,Z2+2.92,'black',.004)
for x in (72.1,73.1): ochair(x,57.6,Z2,(x-72.6)*14)
voprpanel(70.155,58.3,Z2,90); sign(77.83,57.4,Z2+1.72,2.3,1.3,270,'board1',.12); box(77.835,56.2,Z2+1.02,77.85,58.6,Z2+2.42,'steel',.004); box(77.77,56.3,Z2+1.0,77.84,58.5,Z2+1.03,'steel')
box(75.0,59.32,Z2,77.6,59.84,Z2+1.05,'walnut',.008); [box(75.03+k*.645,59.30,Z2+.05,75.65+k*.645,59.322,Z2+1.0,'creamtop',.005) for k in range(4)]; col(75,59.3,Z2,77.6,59.85,Z2+1.05); [box(75.2+k*.075,59.45,Z2+1.05,75.26+k*.075,59.7,Z2+1.36,('binder','red','binder2')[k%3],.004) for k in range(14)]
sign(75.6,YP+.09,Z2+2.45,.5,.5,180,'clock',.35); plant(70.6,55.0,Z2,1.6); ext(72.6,59.6,Z2)
for x in (72.2,75.8): lampdisc(x,57.2,Z2+H,.4,1.15,6)
# планёрка
box(71.9,50.55,Z2+.70,76.1,51.85,Z2+.75,'walnut',.01); [box(x-.08,50.8,Z2,x+.08,51.6,Z2+.70,'walnut',.01) for x in (72.6,75.4)]; col(71.9,50.55,Z2,76.1,51.85,Z2+.76)
for i in range(3): ochair(72.75+i*1.25,49.95,Z2,180+(i-1)*5); ochair(72.75+i*1.25,52.45,Z2,(i-1)*-6)
ochair(76.65,51.2,Z2,-90); [box(72.65+i*1.25,51.45,Z2+.751,72.86+i*1.25,51.75,Z2+.756,'paper') for i in range(3)]
sign(73.0,48.175,Z2+1.75,2.6,1.45,180,'board2',.12); box(71.65,48.15,Z2+.98,74.35,48.17,Z2+2.52,'steel',.004); sign(76.2,48.175,Z2+1.75,2.0,1.27,180,'sched',.2); box(75.15,48.15,Z2+1.08,77.25,48.17,Z2+2.42,'walnut',.004)
voprpanel(70.155,52.4,Z2,90)
for x in (72.4,75.8): lampdisc(x,51.2,Z2+H,.4,1.15,6)
XF.pop()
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
voprpanel(96.0,59.845,Z2,0); ext(99.2,59.6,Z2); rack(100.7,59.33,Z2,0,1,.8,1.0); COLS.append([100.3,58.83,Z2,101.1,59.84,Z2+2.1]); sign(100.7,58.815,Z2+2.3,.8,.2,0,'vlink1',.3); box(100.3,58.82,Z2+2.18,101.1,58.86,Z2+2.42,'black',.004); tube([(100.7,59.4,Z2+2.1),(100.7,59.4,Z2+2.8),(100.7,57.4,Z2+2.8)],.05,'cable2',12); box(101.75,59.80,Z2+1.5,104.25,59.84,Z2+2.75,'black',.006); sign(103,59.795,Z2+2.125,2.42,1.17,0,'vlink2',.9); pass; camera(109.5,59.5,Z2+H,130); camera(94.5,48.5,Z2+H,-50)

# ---------- ярус −3: участок магистральной галереи 0.1: выработка в скале — бетонные стены, свод из набрызг-бетона на анкерах
import numpy as np
G='g01'; a0,a1=-46.0,198.0; LG=a1-a0; yc=60.0; W=3.95; rise=2.2
box(a0,56,-.6,a1,64,-.17,'concrete',solid=True); box(a0,57.05,-.17,a1,62.95,-.15,'floorc',solid=True)
for x0,x1,y0,y1 in ((a0,a1,56,57.0),(a0,30.2,63.0,64),(35.8,104.2,63.0,64),(109.8,a1,63.0,64)): box(x0,y0,-.17,x1,y1,0,'concrete',solid=True)
for u,v in ((30.2,35.8),(104.2,109.8)): poly([(u,63,-.15),(v,63,-.15),(v,64,0),(u,64,0)],'floorc',True); RAMPS.append([u,63,-.15,v,64,0]); box(u,63,-.6,v,64,-.17,'concrete',solid=True)
for x0,x1,y,s_ in ((a0,a1,57.0,1),(a0,30.2,63.0,-1),(35.8,104.2,63.0,-1),(109.8,a1,63.0,-1)): box(x0,y,-.17,x1,y+s_*.05,.004,'galv',solid=True)                       # стальной уголок бордюра
GAPS=[(a0,31.2),(34.8,105.2),(108.8,a1)]; box(a0,57.10,-.152,a1,57.28,-.146,'gratem'); [box(p,62.72,-.152,q,62.90,-.146,'gratem') for p,q in GAPS]
for k in range(48): x=-44+k*5; box(x-.012,57.3,-.1505,x+.012,62.7,-.1485,'black')                         # швы плиты
# рельсовый путь 1435 мм, утоплен в пол: лоток, головка 75 мм, жёлоб для гребня
def rail_x(x0,x1,y,z,s_):
    box(x0,y-.11,z-.002,x1,y+.11,z+.002,'darksteel'); box(x0,y-.045,z,x1,y+.045,z+.012,'railtop',.004); g=y-s_*.082; box(x0,g-.034,z+.0015,x1,g+.034,z+.0032,'black')
def rail_y(y0,y1,x,z,s_):
    box(x-.11,y0,z-.002,x+.11,y1,z+.002,'darksteel'); box(x-.045,y0,z,x+.045,y1,z+.012,'railtop',.004); g=x-s_*.082; box(g-.034,y0,z+.0015,g+.034,y1,z+.0032,'black')
RD=2.35; TT=(33.0,107.0); GA=.7525                       # поворотные круги у ворот залов 1 и 3
_xs=[a0]+[v for t in TT for v in (t-RD-.05,t+RD+.05)]+[a1-.2]
for s_ in (-1,1):
    for u in range(0,len(_xs),2): rail_x(_xs[u],_xs[u+1],yc+s_*GA,-.149,s_)
for t in TT:
    cyl(t,yc,-.1515,RD+.07,.003,'black',72); cyl(t,yc,-.1505,RD,.004,'galv',72); [cyl(t+(RD-.14)*math.cos(q),yc+(RD-.14)*math.sin(q),-.147,.03,.006,'darksteel',8) for q in [k*math.pi/12 for k in range(24)]]
    for s_ in (-1,1):
        L_=math.sqrt(RD*RD-GA*GA)-.02
        rail_x(t-L_,t+L_,yc+s_*GA,-.1455,s_); rail_y(yc-L_,yc+L_,t+s_*GA,-.1450,s_)
        rail_y(yc+math.sqrt((RD+.07)**2-GA*GA),63.0,t+s_*GA,-.149,s_)      # от круга до подъёма
        XF.append(Matrix.Translation((t+s_*GA,63.0,-.15))@Matrix.Rotation(math.atan(.15),4,'X')); rail_y(0,1.0112,0,.0015,s_); XF.pop()
    box(t-.35,yc-.12,-.1445,t+.35,yc+.12,-.142,'yellow') if False else None
box(a0,57.42,-.1505,a1,57.50,-.1488,'yellow'); [box(p,62.50,-.1505,q,62.58,-.1488,'yellow') for p,q in GAPS]
ops=[(30.2,35.8,3.4),(56.3,58.7,2.7),(72.9,74.1,2.15),(76.30,77.50,2.15),(80.4,81.5,2.15),(82.2,87.8,2.8),(104.2,109.8,3.4),(142.4,146.6,3.4),(15.3,17.7,2.4),(43.4,44.6,2.1),(151.3,152.7,2.2),(170.0,173.0,3.0),(190.0,193.0,3.0)]
NS=[(14.9,15.9,2.15),(154.5,155.5,2.15),(-44.5,-41.5,2.35),(-33.5,-30.5,2.35),(-22.8,-19.2,2.35),(-2.7,-1.3,2.2),(9.5,12.5,2.35),(147.5,150.5,2.35),(161.3,162.7,2.2),(171.2,174.8,2.35),(190.5,193.5,2.35),(129.0,130.2,2.1)]; inS=lambda x: any(a-.45<x<b+.45 for a,b in [(q[0],q[1]) for q in NS]+[(37.45,38.55),(68.0,69.1),(83.0,84.1),(95.0,96.1),(107.0,108.1),(119.0,120.1)])
SD=[(37.45,38.55,'g53','5.3 — кабельный этаж'),(68.0,69.1,'g121',None),(83.0,84.1,'g122',None),(95.0,96.1,'g123',None),(107.0,108.1,'g124',None),(119.0,120.1,'g125',None)]; TN={'g121':'12.1 Технический отдел','g122':'12.2 Лаборатории ремонта','g123':'12.3 Мастерская криотехники','g124':'12.4 Кибербезопасность','g125':'12.5 Разбор неисправностей'}
wall('x',64.0,a0,a1,-.2,3.4,'concrete','concrete',ops,t=.3); wall('x',55.85,a0,a1,-.2,3.4,'concrete','concrete',[(p_,q_,2.15) for p_,q_,_a,_b in SD]+[(56.5,61.5,2.35),(74.95,77.75,2.35),(134.5,139.5,2.35)]+NS,t=.3)
for p_,q_,id_,tx in SD: frame('x',55.85,p_,q_,0,2.15,'steelpaint'); door(id_,'x',55.85,p_,q_,0,2.15,'steel',-1,'a',txt=TN.get(id_,'5.3 Кабельный этаж')); sign(q_+.35,56.07,1.5,.34,.2,180,'r'+id_[1:])
frame('x',64,72.9,74.1,0,2.15,'steelpaint'); door('g11','x',64,72.9,74.1,0,2.15,'steel',1,'a',txt='1.1 Аналоговый отсек'); door('g12c','x',64,80.4,81.5,0,2.15,'steel',1,'a',txt='3.3 Криооператорская'); frame('x',64,80.4,81.5,0,2.15,'steelpaint'); sign(79.5,63.84,1.5,.34,.2,0,'r33'); sign(74.45,63.84,1.5,.34,.2,0,'r11')
frame('x',55.85,56.5,61.5,0,2.35,'galv'); [door(f'g03{h_}','x',55.85,p_,q_,0,2.35,'steel',-1,h_,txt='0.3 Поперечная галерея',dbl=True) for p_,q_,h_ in ((56.5,59,'a'),(59,61.5,'b'))]
frame('x',55.85,134.5,139.5,0,2.35,'galv'); [door(f'g04{h_}','x',55.85,p_,q_,0,2.35,'steel',-1,h_,txt='0.4 Поперечная галерея',dbl=True) for p_,q_,h_ in ((134.5,137,'a'),(137,139.5,'b'))]; frame('x',55.85,74.95,77.75,0,2.35,'steelpaint')
# сборные стеновые щиты 3 м: выступ 6 см, между ними шов
def panels(y,s_,spans):
    for p,q in spans:
        x=p
        while x<q-.3:
            e=min(x+3,q); box(x+.02,y,.06,e-.02,y+s_*.06,1.66,'concrete',.018); box(x+.02,y,1.70,e-.02,y+s_*.06,3.20,'concrete',.018); x=e
def cutsp(S,C):
    for a,b,_ in [(a_,b_+.5,0) for a_,b_,_q in C]:
        N=[]
        for p,q in S: N+=[(p,q)] if b+.3<=p or a-.3>=q else [z for z in ((p,a-.3),(b+.3,q)) if z[1]-z[0]>.3]
        S=N
    return S
panels(56.0,1,cutsp(((-45.85,36.9),(39.2,56.0),(62,67.6),(69.7,74.6),(78.1,82.5),(84.8,94.5),(96.8,106.5),(108.8,118.5),(120.8,134.1),(139.9,197.85)),NS)); panels(63.85,-1,cutsp(((-45.85,29.6),(36.4,55.8),(59.2,72.4),(89,103.6),(110.4,141.9),(147.1,197.85)),[q for q in ops if q[0] in (15.3,43.4,151.3,170.0,190.0)]))
for x0,x1,y,s_ in ((a0,a1,56.0,1),(a0,30.0,63.85,-1),(36.0,104.0,63.85,-1),(110.0,142.0,63.85,-1),(147.0,a1,63.85,-1)): box(x0,y-s_*.05,3.24,x1,y+s_*.16,3.46,'concrete',.02,solid=True)
for x0,x1 in ((29.65,30.2),(35.8,36.35),(55.85,56.3),(58.7,59.15),(103.65,104.2),(109.8,110.35),(141.95,142.4),(146.6,147.05)): box(x0,63.55,0,x1,63.86,3.24 if (50<x0<60) else 3.42,'concrete',.03,solid=True)       # пята свода
for x0,x1 in ((75.45,75.75),(88.65,88.95)): box(x0,63.55,0,x1,63.86,3.24,'concrete',.03,solid=True)      # портал у лифтов и лестницы
# свод: неровный набрызг-бетон
def shotvault(xa,xb,yc,W,rise,zs,nx,nq,amp,seed):
    rg=np.random.default_rng(seed)
    def nz(kx,kq):
        g_=rg.random((kq+3,kx+3)); X=np.linspace(0,kx,nx+1); Q=np.linspace(0,kq,nq+1); ix=X.astype(int); iq=Q.astype(int); f=lambda t:t*t*(3-2*t); fx=f(X-ix)[None]; fq=f(Q-iq)[:,None]
        a=g_[np.ix_(iq,ix)]; b_=g_[np.ix_(iq,ix+1)]; c=g_[np.ix_(iq+1,ix)]; d=g_[np.ix_(iq+1,ix+1)]; return (a*(1-fx)+b_*fx)*(1-fq)+(c*(1-fx)+d*fx)*fq
    L=xb-xa; H_=math.pi*(W+rise)/2; dsp=amp*(.13*nz(int(L/2.1),int(H_/1.7))+.07*nz(int(L/.75),int(H_/.62))+.035*nz(int(L/.3),int(H_/.27)))
    ang=lambda i: math.pi*i/nq
    vp=lambda x,q,o: (x,yc-(W-o)*math.cos(q),zs+(rise-o)*math.sin(q))
    bm=bmesh.new(); vv=[[bm.verts.new(vp(xa+L*k/nx,ang(i),dsp[i,k]*(.25+.75*min(1,4*math.sin(ang(i)))))) for k in range(nx+1)] for i in range(nq+1)]
    for i in range(nq):
        for k in range(nx): bm.faces.new((vv[i][k],vv[i+1][k],vv[i+1][k+1],vv[i][k+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.faces.ensure_lookup_table(); c=bm.faces[(nq//2)*nx+nx//2]
    if c.normal.z>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    _add(bm,'shot',True)
    dq=lambda x,q: dsp[min(nq,int(round(q/math.pi*nq))),min(nx,max(0,int(round((x-xa)/L*nx))))]
    def innorm(q): ny,nz_=math.cos(q)/W,-math.sin(q)/rise; l=math.hypot(ny,nz_); return ny/l,nz_/l
    return ang,vp,dq,innorm
def bolts(xa,xb,V,m0):
    ang,vp,dq,innorm=V
    for k in range(int((xb-xa-.8)/1.8)+1):
        x=xa+.7+k*1.8
        for m in range(m0 if k%2 else m0-1):
            q=math.pi*((m+.5)/m0 if k%2 else (m+1)/m0)
            if not .22<q<math.pi-.22: continue
            o=dq(x,q)+.012; px,py,pz=vp(x,q,o); ny,nz_=innorm(q); th=math.degrees(math.atan2(-ny,nz_))
            box(px-.10,py-.10,pz-.006,px+.10,py+.10,pz+.006,'galv',.003,rot=('X',th)); rod((px,py,pz),(px,py+ny*.045,pz+nz_*.045),.028,'galv',6); rod((px,py,pz),(px,py+ny*.10,pz+nz_*.10),.016,'galv',8)
nq=56; VG=shotvault(a0,a1,yc,W,rise,3.42,1220,nq,1.0,11); ang,vp,dq,innorm=VG
# анкеры: шаг 1,8 м, в шахматном порядке (по расчёту крепи)
bolts(a0,a1,VG,6)
# дренажные полосы: вода со скалы уходит в лоток
for x in (-39.6,-28.6,-13.6,3.4,19.6,28.6,41.6,50.6,64.6,73.6,82.6,91.6,100.6,115.6,124.6,131.6,153.6,157.6,167.6,182.6):
    for i in range(3,nq-3):
        q0,q1=ang(i),ang(i+1); o=max(dq(x,q0),dq(x,q1))+.035; p,q_=vp(x,q0,o),vp(x,q1,o); m=bmesh.new(); m.faces.new([m.verts.new(v) for v in ((x-.16,p[1],p[2]),(x-.16,q_[1],q_[2]),(x+.16,q_[1],q_[2]),(x+.16,p[1],p[2]))]); m.faces.ensure_lookup_table()
        m.normal_update()
        if m.faces[0].normal.dot(Vector((0,*innorm(q0))))<0: bmesh.ops.reverse_faces(m,faces=m.faces)
        _add(m,'drain',False)
        if i%6==0: box(x-.19,p[1]-.02,p[2]-.004,x+.19,p[1]+.02,p[2]+.004,'galv',rot=('X',math.degrees(math.atan2(-innorm(q0)[0],innorm(q0)[1]))))
    rod((x,56.13,3.3),(x,56.13,.0),.045,'galv',14); [box(x-.07,56.06,zz,x+.07,56.19,zz+.03,'darksteel') for zz in (.5,1.6,2.7)]
# эстакада труб у южной стены: стойки из швеллера, консоли, хомуты
def ring(x,y,z,r,w,mat): cyl(x-w/2,y,z,r,w,mat,28,'X')
for k in range(int(LG/3)+1):
    x=min(max(a0+k*3.0,a0+.35),a1-.35)
    if not (inS(x) or 56.3<x<61.7 or 74.8<x<77.9 or 134.3<x<139.7): box(x-.05,56.06,0,x+.05,56.14,3.2,'galv',.004); box(x-.10,56.06,0,x+.10,56.22,.02,'galv')
    else: box(x-.05,56.0,2.38,x+.05,56.14,3.2,'galv',.004)
    for z,l in ((2.80,.72),(2.46,.62)): box(x-.035,56.14,z-.06,x+.035,56.14+l,z,'galv',.004)
cyl(a0,56.50,3.00,.20,LG,'alu',36,'X'); [ring(a0+.5+k*1.0,56.50,3.00,.206,.03,'galv') for k in range(int(LG))]
cyl(a0,56.42,2.545,.085,LG,'pipered',28,'X'); [ring(a0+1.2+k*3,56.42,2.545,.115,.09,'pipered') for k in range(int(LG/3))]
cyl(a0,56.62,2.505,.045,LG,'galv',18,'X'); cyl(a0,56.24,2.50,.04,LG,'alu',18,'X')
for x in (24.4,49.4,79.4,93.4,113.4,127.4,153.4):                                                                                # задвижки с маховиком
    cyl(x-.16,56.42,2.545,.13,.32,'consgrey',24,'X',bev=.01); [ring(x+s_*.17,56.42,2.545,.15,.03,'consgrey') for s_ in (-1,1)]; rod((x,56.5,2.545),(x,56.90,2.545),.016,'galv',10)
    pts=[(x+.13*math.cos(t),56.90,2.545+.13*math.sin(t)) for t in [i*math.pi/10 for i in range(21)]]; tube(pts,.011,'pipered',8); [rod((x,56.90,2.545),(x+.13*math.cos(t),56.90,2.545+.13*math.sin(t)),.008,'pipered',6) for t in (0,math.pi*2/3,math.pi*4/3)]
for k in range(29): x=-40.0+k*8; sign(x,56.705,3.00,.55,.11,180,'pipe_cold'); sign(x+1.3,56.508,2.545,.42,.075,180,'pipe_fire')
# кабельные лестницы у северной стены: с перекладинами, на консолях и подвесах
for z,wd in ((3.62,.55),(3.98,.55)):
    y=63.02; [box(a0,y+s_*wd/2-.012,z,a1,y+s_*wd/2+.012,z+.09,'galv') for s_ in (-1,1)]
    for k in range(int(LG/.3)): box(a0+.15+k*.3-.015,y-wd/2,z+.01,a0+.15+k*.3+.015,y+wd/2,z+.03,'galv')
    for q in range(7): r_=(.030,.022,.030,.018,.026,.018,.022)[q]; cyl(a0,y-.21+q*.07+.004*(q%2),z+.03+r_,r_,LG,('black','cable1','black','black','cable2','black','cable1')[q],10,'X')
for k in range(int(LG/2)): x=a0+1.0+k*2; [rod((x,63.02+s_*.30,3.58),(x,63.02+s_*.30,4.6-.18*(s_>0)*2),.008,'galv',6) for s_ in (-1,1)]; [box(x-.02,62.68,z-.04,x+.02,63.36,z,'galv') for z in (3.62,3.98)]
# воздуховод: прямоугольный, оцинкованный, с фланцами и решётками
box(a0,57.95,4.22,a1,58.95,4.72,'galv')
for k in range(int(LG/1.25)): x=a0+.62+k*1.25; box(x-.02,57.915,4.185,x+.02,58.985,4.755,'galv',.003); 
for k in range(int(LG/2.5)): x=a0+1.25+k*2.5; [rod((x,y,4.16),(x,y,5.25),.007,'galv',6) for y in (57.88,59.02)]; box(x-.02,57.84,4.13,x+.02,59.06,4.17,'galv')
for k in range(47):
    x=-41.4+k*5; box(x-.4,58.95,4.30,x+.4,58.965,4.62,'darksteel'); [box(x-.38,58.962,4.32+m*.042,x+.38,58.975,4.34+m*.042,'galv') for m in range(7)]
# свет: линейные светильники на шинопроводе
box(a0,60.57,4.86,a1,60.63,4.92,'galv')
for k in range(int(LG/2)): x=a0+1+k*2; rod((x,60.6,4.92),(x,60.6,5.5),.006,'galv',6)
for k in range(int(LG/3)): x=a0+1.5+k*3; box(x-.75,60.52,4.78,x+.75,60.68,4.86,'steelpaint',.008); box(x-.73,60.535,4.762,x+.73,60.665,4.782,'glow_neutral',.006); light(x,60.6,4.5,2.0,9.5,'neutral',k%3==0,far=1)
# торцевые ворота: броневые, откатные, в бетонном портале
for xx,s_ in ((a0,1),(a1,-1)):
    if xx==a0: [box(xx-.15,p,-.2,xx+.15,q_,5.9,'concrete',solid=True) for p,q_ in ((55.6,57.35),(62.65,64.4))]; box(xx-.15,57.35,4.50,xx+.15,62.65,5.9,'concrete',solid=True); box(xx-.15,57.35,-.6,xx+.15,62.65,-.15,'asphalt',solid=True); box(xx+.15,56.9,5.00,xx+.5,63.1,5.9,'concrete',solid=True)
    else:
        for q_ in ((55.6,-.2,57.0,5.9),(58.4,-.2,64.4,5.9),(57.0,2.2,58.4,5.9)): box(xx-.15,q_[0],q_[1],xx+.15,q_[2],q_[3],'concrete',solid=True)
        continue
    for y0,y1 in ((56.9,57.35),(62.65,63.1)): box(xx+s_*.15,y0,-.17,xx+s_*.75,y1,5.0,'concrete',.03,solid=True)
    box(xx+s_*.15,56.9,4.50,xx+s_*.75,63.1,5.0,'concrete',.03,solid=True); gx=xx+s_*.36
    if xx==a0: continue
    box(xx+s_*.16,57.35,-.15,gx,62.65,3.55,'armor',.01); 
    for z in (.25,.95,1.65,2.35,3.05): box(gx,57.40,z-.06,gx+s_*.07,62.60,z+.06,'armor',.012)
    for y in (57.45,58.7,60,61.3,62.55): box(gx,y-.06,-.12,gx+s_*.09,y+.06,3.5,'armor',.012)
    for y in (58.1,59.35,60.65,61.9):
        for z in (.6,1.3,2.0,2.7): [cyl(gx if s_>0 else gx-.014,y+u,z+v,.018,.014,'galv',8,'X') for u in (-.45,.45) for v in (-.22,.22)]
    [box(gx+s_*.091,57.4+q*.4,-.14,gx+s_*.093,57.6+q*.4,.12,'yellow') for q in range(13)]; box(xx+s_*.16,57.2,-.151,xx+s_*.78,62.8,-.145,'galv')
    cyl(xx+(.75 if s_>0 else -.87),62.88,2.5,.07,.12,'glow_warm',20,'X')
sign(a0+.76,60,3.80,3.2,.36,90,'to_portal',.35); pass
# трафареты, щитки, связь
for k,x in enumerate((71.0,86.5,92.5,44.5,26.5)): sign(x,56.064,.95,1.5,.42,180,f'st_pk{k}')
for x in (80.0,89.5,47.5,23.5,113.5,123.6,154.5): 
    box(x-.3,56.06,.75,x+.3,56.28,1.25,'consgrey',.012); box(x-.27,56.28,.78,x+.27,56.285,1.22,'steelpaint'); sign(x,56.29,1.08,.16,.14,180,'volt'); [rod((x+u,56.12,0),(x+u,56.12,.75),.018,'galv',10) for u in (-.18,-.08,.08)]
box(74.9,56.90,2.62,77.8,56.94,2.98,'black'); sign(76.35,56.945,2.80,2.8,.32,180,'g01lift',.7); sign(76.35,56.895,2.80,2.8,.32,0,'g01lift',.7); exitsign(76.90,63.82,2.42,0); sign(77.95,63.84,1.5,.26,.26,0,'L1')
frame('x',64,76.30,77.50,0,2.15,'steelpaint'); door('g01_L1','x',64,76.30,77.50,0,2.15,'steel',1,'a')
for x in (78.9,81.9,88.3): box(x-.09,63.74,2.45,x+.09,63.85,2.70,'darksteel',.01); box(x-.06,63.725,2.48,x+.06,63.742,2.62,'glow_warm'); light(x,63.5,2.45,.55,3.2,'warm',False)
with at(91.2,63.79,0): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
with at(89.9,63.79,0): box(-.14,-.12,1.2,.14,0,1.6,'yellow',.02); box(-.05,-.17,1.27,.05,-.12,1.53,'black',.02)
for x in (74,86,96,120,140): camera(x,63.6,3.2,150)
ext(90.4,63.7,0); ext(37.2,63.7,0); ext(54.8,63.7,0); ext(112.4,63.7,0); ext(141.5,63.7,0)
sign(33,63.53,3.62,3.4,.34,0,'to_hall',.6) if False else None; sign(36.75,63.78,2.0,.75,.42,0,'r1'); sign(59.6,63.78,1.9,.75,.42,0,'r1')
# ================================================================ сбойки с1, с2 и машинный зал 1
lobby(0,55.7,3.0,'epoxy','cream','darksteel','neutral'); G='lob0'; wall('x',50,XL,78,0,3.3,'concrete','cream',skpos='darksteel'); wall('y',78,50,55.7,0,3.3,'cream','concrete',skneg='darksteel'); sign(77.82,52.9,1.75,2.2,1.4,270,'dir3',.25); box(77.835,51.75,1.0,77.85,54.05,2.5,'steel',.004); box(74.95,55.68,-.012,77.75,56.02,0,'epoxy',solid=True)
alcove(0,2.95,'epoxy','cream','darksteel'); G='alc0'
with at(82.15,65.0,0,-90): ext(0,.1,0)
def cart(x,y,rot):                                       # электрокар для коридоров
    with at(x,y,0,rot):
        box(-.6,-1.15,.28,.6,1.15,.42,'yellow',.03); box(-.58,-1.2,.42,.58,-.75,.95,'yellow',.05); box(-.5,.15,.42,.5,.62,.60,'black',.03,seg=3); box(-.5,.60,.55,.5,.70,1.1,'black',.03,seg=3); box(-.55,.72,.42,.55,1.15,.62,'steelpaint',.02)
        for sx in (-1,1):
            for sy in (-.72,.78): cyl(sx*.52-.07,sy,.24,.24,.14,'black',24,'X'); cyl(sx*.60-.01,sy,.24,.12,.02,'steel',16,'X')
        rod((0,-.72,.9),(0,-.45,1.02),.02,'black'); tube([(.17*math.cos(t),-.45+.05*math.sin(t),1.02+.16*math.sin(t)) for t in [k*math.pi/8 for k in range(17)]],.014,'black',8); [cyl(sx*.4-.06,-1.215,.72,.05,.02,'glow_neutral',14,'Y') for sx in (-1,1)]; col(-.62,-1.2,0,.62,1.15,1.05)
for x in (83.4,85.0,86.6): cart(x,65.75,0); box(x-.18,67.0,.9,x+.18,67.14,1.4,'consgrey',.01); box(x-.05,66.995,1.2,x+.05,67.0,1.3,'glow_green')
[lamptube(x,65.6,2.95,1.4,'x',1.0,6,'neutral',False) for x in (83.6,86.4)]
G='sb'
def sboika(x0,x1,h,op):
    box(x0,63.85,-.3,x1,82,-.012,'concrete',solid=True); box(x0,63.85,-.012,x1,82.15,0,'floorc',solid=True); box(x0-.3,64.15,h,x1+.3,82,h+.3,'concrete',solid=True)
    for x,m in ((x0-.15,1),(x1+.15,-1)): box(x-.15,64.0,-.3,x+.15,82,h,'concrete',solid=True)
    for k in range(6):
        y=64.4+k*2.95; [box(x0,y,.06,x0+.05,y+2.9,2.3,'concrete',.015),box(x1-.05,y,.06,x1,y+2.9,2.3,'concrete',.015)]
sboika(30,36,4.5,0); sboika(56.3,58.7,3.0,0)
sboika(104,110,4.5,0); sboika(142.3,146.7,4.0,0); [rail_y(64.0,86.9,107+s_*GA,.0015,s_) for s_ in (-1,1)]; [lamptube(107,y,4.5,1.6,'x',1.8,9,'neutral',y==72) for y in (67,72,77.5)]; [lamptube(144.5,y,4.0,1.4,'x',1.4,7,'neutral',False) for y in (67,72,77.5)]
box(142,64.0,3.4,147,64.15,4.8,'concrete',solid=True); box(141.9,63.62,3.4,147.1,64.15,3.52,'concrete',solid=True); box(104,64.0,3.4,110,64.15,4.8,'concrete',solid=True); box(103.9,63.62,3.4,110.1,64.15,3.52,'concrete',solid=True)
box(30,64.0,3.4,36,64.15,4.8,'concrete',solid=True); box(29.9,63.62,3.4,36.1,64.15,3.52,'concrete',solid=True)
for y in (67,72,77.5): lamptube(33,y,4.5,1.6,'x',1.8,9,'neutral',y==72); lamptube(57.5,y,3.0,1.2,'y',1.1,6,'neutral',y==72)
for s_ in (-1,1): rail_y(64.0,86.9,33+s_*GA,.0015,s_)
for x in (30.4,35.6): cyl(x,70,3.95,.14,.0001,'galv',12) if False else None
[cyl(30.35,64.2,3.9-.32*i,.10,17.8,'alu' if i==0 else 'pipered',24,'Y') for i in range(2)]; tray((35.55,64.2),(35.55,81.9),3.7,.5)
G='hall'; X0,X1,Y0,Y1=20.0,68.0,82.0,106.0; ZS=13.0
box(X0,Y0,-.4,X1,Y1,-.012,'concrete',solid=True); box(X0,Y0,-.012,X1,Y1,0,'epoxy',solid=True)
wall('x',Y0,X0,X1,0,6.0,'concrete','concrete',[(30.5,35.5,4.2),(56.9,58.1,2.15)]); wall('x',Y0,X0,X1,6.0,ZS,'cream','concrete',[(22,66,9.4,6.9)])
wall('x',Y1,X0,X1,0,ZS,'concrete','concrete'); wall('y',X0,Y0,Y1,0,18.4,'concrete','concrete',[(84.6,85.8,2.2)]); wall('y',X1,Y0,Y1,0,18.4,'concrete','concrete',[(89.4,90.6,2.15)])
box(X0,Y0-.6,ZS,X1,Y0+.15,ZS+.35,'concrete',solid=True); box(X0,Y1-.15,ZS,X1,Y1+.6,ZS+.35,'concrete',solid=True)
VH=shotvault(X0,X1,94.0,11.85,5.0,ZS+.05,180,90,1.6,23); bolts(X0,X1,VH,14)
frame('x',Y0,56.9,58.1,0,2.15,'steelpaint'); door('h2','x',Y0,56.9,58.1,0,2.15,'steel',1,'a',txt='1 Машинный зал ВОПР'); exitsign(57.5,Y0+.17,2.42,180)
frame('y',X1,89.4,90.6,0,2.15,'steelpaint'); door('h11','y',X1,89.4,90.6,0,2.15,'steel',1,'a',txt='1.1 Аналоговый отсек'); sign(67.84,91.2,1.5,.5,.28,270,'r11')
# щиты стен, пояс, колонны и подкрановые балки
def hpan(ax,c,s_,spans,z0,z1):
    for p,q_ in spans:
        n=max(1,int(round((q_-p)/4))); w=(q_-p)/n
        for i in range(n): a,b=p+i*w+.02,p+(i+1)*w-.02; box(*((a,c,z0,b,c+s_*.06,z1) if ax=='x' else (c,a,z0,c+s_*.06,b,z1)),'concrete',.02)
for z0,z1 in ((.1,2.9),(2.94,5.8)): hpan('x',Y0+.15,1,((20.2,30.0),(36,56.5),(58.5,67.8)) if z0<1 else ((20.2,30.0),(36,67.8)),z0,z1); hpan('x',Y1-.15,-1,((20.2,67.8),),z0,z1); hpan('y',X0+.15,1,((86.1,105.8),) if z0<1 else ((82.2,105.8),),z0,z1); hpan('y',X1-.15,-1,((82.2,89.0),(91.0,105.8)) if z0<1 else ((82.2,105.8),),z0,z1)
for z0,z1 in ((5.84,8.8),(8.84,11.6)): hpan('x',Y1-.15,-1,((20.2,67.8),),z0,z1); hpan('y',X0+.15,1,((86.1,105.8),) if z0<1 else ((82.2,105.8),),z0,z1); hpan('y',X1-.15,-1,((82.2,105.8),),z0,z1)
CLX=(20.55,26.0,42.0,50.0,62.0,67.45)
for x in CLX:
    for y,s_ in ((Y0+.15,1),(Y1-.15,-1)): box(x-.3,y,0,x+.3,y+s_*.55,11.3,'concrete',.03,solid=True); box(x-.3,y,10.7,x+.3,y+s_*1.0,11.3,'concrete',.03); box(x-.34,y,0,x+.34,y+s_*.59,.25,'yellow',.02)
for y in (Y0+.85,Y1-.85):
    box(X0+.15,y-.18,11.3,X1-.15,y+.18,11.36,'steelpaint'); box(X0+.15,y-.02,11.36,X1-.15,y+.02,11.96,'steelpaint'); box(X0+.15,y-.18,11.96,X1-.15,y+.18,12.02,'steelpaint'); box(X0+.15,y-.035,12.02,X1-.15,y+.035,12.12,'railtop')
# мостовой кран 20 т
cx0=60.2
for x in (cx0,cx0+2.0): box(x-.22,Y0+.6,12.35,x+.22,Y1-.6,13.25,'yellow',.02); [box(x-.225,Y0+1+k*2.2,12.36,x-.235 if x==cx0 else x+.235,Y0+1.03+k*2.2,13.24,'yellow') for k in range(11)]
for y in (Y0+.85,Y1-.85): box(cx0-.8,y-.2,12.14,cx0+2.8,y+.2,12.55,'yellow',.03); [cyl(x,y-.06,12.28,.16,.12,'steel',20,'Y') for x in (cx0-.5,cx0+2.5)]
box(cx0-.1,93.0,13.25,cx0+2.1,95.4,13.45,'steelpaint',.02); cyl(cx0+.2,94.2,13.85,.32,1.6,'steelpaint',28,'X'); box(cx0+.1,93.2,13.45,cx0+.7,93.8,14.0,'consgrey',.03)
[rod((cx0+1+u,94.2+v,13.4),(cx0+1+u,94.2+v,10.6),.012,'black',6) for u in (-.12,.12) for v in (-.08,.08)]; box(cx0+.75,94.0,10.1,cx0+1.25,94.4,10.6,'yellow',.05); tube([(cx0+1,94.2,10.1),(cx0+1,94.2,9.85),(cx0+1.12,94.2,9.72),(cx0+1.02,94.2,9.6),(cx0+.88,94.2,9.68)],.035,'steel',12); sign(cx0-.23,94.2,12.8,3.2,.5,270,'crane')
# свет: подвесные светильники под сводом
for i in range(6):
    for y in (88.0,100.0):
        x=24+i*8; rod((x,y,14.6),(x,y,17.0 if 0 else 16.2),.012,'black',6); cyl(x,y,14.25,.42,.35,'lampbody',32,r2=.16); cyl(x,y,14.235,.38,.02,'glow_neutral',32); light(x,y,13.9,6.5,17,'neutral',i in(1,3,5),far=1)
for x in CLX[1:5]+(35.9,):                                     # прожекторы на колоннах
    for y,s_ in ((Y0+.70,1),(Y1-.70,-1)): box(x-.22,y,6.1,x+.22,y+s_*.16,6.42,'darksteel',.02); box(x-.19,y+s_*.16,6.13,x+.19,y+s_*.17,6.39,'glow_neutral'); light(x,y+s_*1.0,6.1,2.6,10.5,'neutral',False,far=1)
for x in (36.4,49.6): light(x,95.5,8.6,2.2,11,'neutral',False,far=1)
# ворота сбойки с1: броневой щит откачен вбок
box(36.2,82.42,.08,41.4,82.62,4.35,'armor',.02,solid=True) # между колоннами 26 и 42
for z in (.5,1.5,2.5,3.5): box(36.25,82.62,z-.07,41.35,82.70,z+.07,'armor',.015)
for x in (36.4,37.6,38.8,40.0,41.2): box(x-.06,82.62,.15,x+.06,82.72,4.3,'armor',.015)
box(29.9,82.36,4.45,41.6,82.46,4.62,'galv'); [box(36.3+q_*.5,82.721,.12,36.55+q_*.5,82.723,.40,'yellow') for q_ in range(10)]; frame('x',Y0,30.5,35.5,0,4.2,'galv',t=.42,w=.12); exitsign(33,Y0+.24,4.75,180); sign(35.9,82.17,2.0,.5,.28,180,'r1') if False else None
with at(33,85.0,0):                                      # рельсовая тележка с ложементом
    box(-1.05,-1.6,.34,1.05,1.6,.50,'yellow',.02); [box(sx*.55-.08,-1.6,.22,sx*.55+.08,1.6,.34,'steelpaint') for sx in (-1,1)]
    for sx in (-1,1):
        for sy in (-1.0,1.0): cyl(sx*GA-.05,sy,.185,.17,.10,'steel',28,'X'); cyl(sx*(GA-.07)-.015,sy,.185,.20,.03,'steel',28,'X'); box(sx*GA-.08,sy-.14,.18,sx*GA+.08,sy+.14,.36,'darksteel',.01)
    for sy in (-.95,.95): poly([(-.95,sy-.06,.5),(.95,sy-.06,.5),(.95,sy-.06,1.0),(.55,sy-.06,.72),(0,sy-.06,.62),(-.55,sy-.06,.72),(-.95,sy-.06,1.0)],'steelpaint'); poly([(-.95,sy+.06,.5),(.95,sy+.06,.5),(.95,sy+.06,1.0),(.55,sy+.06,.72),(0,sy+.06,.62),(-.55,sy+.06,.72),(-.95,sy+.06,1.0)][::-1],'steelpaint'); [box(sx*.95-.05,sy-.06,.5,sx*.95+.05,sy+.06,1.0,'black') for sx in (-1,1)]
    col(-1.05,-1.6,0,1.05,1.6,1.0)
for t in TT:
    y=87.0; [box(t+s_*GA-.10,y-.05,0,t+s_*GA+.10,y+.25,.42,'red',.02) for s_ in (-1,1)]; box(t-GA,y+.02,.28,t+GA,y+.14,.40,'steelpaint',.01); COLS.append([t-.9,y-.05,0,t+.9,y+.25,.45]) if t<100 else None
# --------- криостат: сосуд Дьюара с раскрывающимся кожухом
def dewar(cx,cy,n,work=True):
    with at(cx,cy,0):
        cyl(0,0,0,1.95,.02,'concrete',64)
        N_=72
        for i in range(N_):
            a,b=2*math.pi*i/N_,2*math.pi*(i+1)/N_
            if work or i%6<4: poly([(2.35*math.cos(a),2.35*math.sin(a),.004),(2.35*math.cos(b),2.35*math.sin(b),.004),(2.25*math.cos(b),2.25*math.sin(b),.004),(2.25*math.cos(a),2.25*math.sin(a),.004)][::-1],'yellow')
        for i in range(6): a=math.pi/6+i*math.pi/3; c_,s_=math.cos(a)*1.32,math.sin(a)*1.32; cyl(c_,s_,.02,.20,.03,'steel',24); cyl(c_,s_,.05,.085,1.05,'steel',24); [cyl(c_+.15*math.cos(t),s_+.15*math.sin(t),.05,.018,.04,'galv',6) for t in (0,math.pi/2,math.pi,3*math.pi/2)]
        sph(0,0,1.05,1.5,'inox',(1,1,.30),64); cyl(0,0,1.05,1.5,3.9,'inox',96,solid=True); sph(0,0,4.95,1.5,'inox',(1,1,.30),64)
        for z in (1.05,4.95):
            cyl(0,0,z-.075,1.60,.07,'steel',96,bev=.008); cyl(0,0,z+.005,1.60,.07,'steel',96,bev=.008)
            for i in range(40): a=2*math.pi*(i+.5)/40; cyl(1.55*math.cos(a),1.55*math.sin(a),z-.105,.016,.21,'galv',6)
        for z in (2.35,3.65): cyl(0,0,z-.02,1.507,.04,'steel',96)
        for a in (0,math.pi):                                    # вертикальный разъём: створки кожуха
            c_=math.cos(a); box(c_*1.48,-.075,1.13,c_*1.62,-.008,4.87,'steel',.006); box(c_*1.48,.008,1.13,c_*1.62,.075,4.87,'steel',.006); [cyl(c_*1.57,-.11,1.25+k*.177,.014,.22,'galv',6,'Y') for k in range(21)]
        for z in (1.7,3.0,4.3): cyl(0,1.56,z-.14,.055,.28,'darksteel',16); box(-.32,1.47,z-.06,.32,1.55,z+.06,'steel',.01)      # петли сзади
        for x,z in ((-.75,1.75),(.75,1.75)):                     # смотровые фланцы
            y=-math.sqrt(1.5**2-x*x); cyl(x,y-.16,z,.17,.24,'steel',32,'Y'); cyl(x,y-.20,z,.22,.045,'steel',32,'Y'); [cyl(x+.19*math.cos(t),y-.215,z+.19*math.sin(t),.011,.06,'galv',6,'Y') for t in [k*math.pi/6 for k in range(12)]]
        box(-.52,-1.56,3.02,.52,-1.44,3.56,'black',.01); sign(0,-1.565,3.29,.98,.48,0,f'dn{n}',.3)
        cyl(0,0,5.36,.50,.42,'inox',48); cyl(0,0,5.76,.60,.05,'steel',48); cyl(0,0,5.82,.60,.05,'steel',48); [cyl(.55*math.cos(t),.55*math.sin(t),5.735,.014,.16,'galv',6) for t in [k*math.pi/12 for k in range(24)]]; cyl(0,0,5.87,.22,.18,'steel',32)
        d=1 if cy<95 else -1; yl=(93.95 if d>0 else 97.05)-cy
        for x,r_,m,zt in ((-.85,.11,'steel',7.30),(.85,.085,'steel',7.80)):       # гелий: подача и возврат в вакуумной рубашке
            yt=(94.95 if x<0 else 96.05)-cy                 # подача слева, возврат справа, каждый в свой коллектор
            tube([(x,d*.35,5.1),(x,d*.35,zt),(x,yt,zt)]+([(x,yt,7.30)] if zt>7.5 else []),r_,m,24); cyl(x-.0,yt,7.18 if zt<7.5 else 7.48,r_+.04,.05,'galv',24) if zt>7.5 else None; cyl(x,d*.35,5.30,r_+.05,.06,'steel',28); cyl(x,d*.35,5.95,r_+.04,.05,'steel',28); cyl(x,d*.35,6.25,r_+.02,.26,'consgrey',20)
        tube([(-.35,-d*.9,5.15),(-.35,-d*.9,5.6),(-1.2,-d*.9,5.6),(-1.2,-d*.9,6.90),(-1.2,95.5-cy,6.90)],.05,'pipeblue',16)
        for k in range(9): tube([(.10+k*.045,d*.75,5.2),(.10+k*.045,d*1.0,6.0),(.10+k*.045,yl-d*.42,6.68),(.10+k*.045,yl-d*.20,6.66),(.10+k*.045,yl+d*(-.14+k*.035),6.56),(2.4+k*.1,yl+d*(-.14+k*.035),6.54)],.014,('black','cable1','black','cable2')[k%4],8)
        cyl(.27,d*.72,5.12,.26,.14,'black',28)
        # вакуумный насос и щит управления
        tube([(-1.35,-.75,.95),(-1.75,-1.0,.95)],.10,'steel',20); cyl(-1.85,-1.06,.45,.17,.62,'steel',28); cyl(-1.85,-1.06,.42,.20,.05,'steel',28); box(-2.10,-1.30,0,-1.60,-.82,.42,'consgrey',.02); col(-2.1,-1.3,0,-1.6,-.8,1.1)
        box(1.62,-1.72,0,2.12,-1.42,1.62,'consgrey',.012); box(1.66,-1.735,.98,2.08,-1.72,1.54,'black',.004); sign(1.87,-1.738,1.26,.39,.50,0,f'cr{n}',1.0); [cyl(1.72+k*.10,-1.735,.84,.022,.02,('glow_green' if work else 'glow_warm','creamtop','creamtop','red')[k],14,'Y') for k in range(4)]; cyl(1.87,-1.57,1.62,.02,.35,'steel',12); cyl(1.87,-1.57,1.97,.05,.16,'glow_green' if work else 'glow_amber',20); col(1.62,-1.74,0,2.12,-1.42,1.62)
        tube([(1.87,-1.42,.3),(1.87,-1.2,.3),(1.35,-.75,.3),(1.35,-.75,1.2)],.03,'black',10)
        col(-1.15,-1.15,0,1.15,1.15,1.2); col(-1.45,-.5,0,1.45,.5,1.2); col(-.5,-1.45,0,.5,1.45,1.2)
        if not work:                                            # резерв: жёлтый пояс, ограждение цепью
            cyl(0,0,2.52,1.512,.22,'yellow',96); P_=[(2.7*math.cos(a),2.7*math.sin(a)) for a in [math.pi/8+k*math.pi/4 for k in range(8)]]
            for k,(x,y) in enumerate(P_):
                cyl(x,y,0,.16,.025,'black',24); cyl(x,y,.02,.025,.95,'yellow',14)
                if k!=5: x2,y2=P_[(k+1)%8]; tube([(x+(x2-x)*t/8,y+(y2-y)*t/8,.92-.16*4*(t/8)*(1-t/8)) for t in range(9)],.011,'yellow',6)
            sign(-1.03,-2.52,.60,.0001,.0001,0,'dn7') if False else None
CX=[26.5+6.6*i for i in range(6)]; CY=(90.5,100.5)
for n,(i,j_) in enumerate(((1,0),(2,0),(3,0),(1,1),(2,1),(3,1))): dewar(CX[i],CY[j_],n+1)
dewar(CX[4],CY[0],7,False)
for m_,(i,j_) in enumerate(((4,1),(0,0),(0,1),(5,0),(5,1))):   # пустые места под рост
    if i==5: continue
    x,y=CX[i],CY[j_]; cyl(x,y,0,1.95,.012,'concrete',64); [cyl(x+1.32*math.cos(a),y+1.32*math.sin(a),.012,.20,.012,'galv',24) for a in [math.pi/6+k*math.pi/3 for k in range(6)]]; cyl(x+1.8,y-1.6,0,.12,.02,'black',20); cyl(x+1.8,y-1.6,0,.02,1.05,'steel',12); box(x+1.55,y-1.63,1.05,x+2.05,y-1.60,1.33,'cream',.004); sign(x+1.8,y-1.632,1.19,.48,.26,0,f'pl{m_}'); col(x+1.7,y-1.7,0,x+1.9,y-1.5,1.3)
# коллекторы гелия и азота над мостиком
xh0,xh1=30.6,67.85
for y,z,r_,m in ((94.95,7.30,.20,'steel'),(96.05,7.30,.20,'steel'),(95.5,6.90,.10,'pipeblue')):
    if r_>.01: cyl(xh0,y,z,r_,xh1-xh0,m,28,'X'); [cyl(xh0+.6+k*2.2,y,z,r_+.025,.05,'galv',28,'X') for k in range(int((xh1-xh0)/2.2))]; sph(xh0,y,z,r_,m,seg=24)
for y,x_ in ((94.95,38.0),(95.5,44.8),(96.05,51.0)): sign(x_,94.74 if y<95 else 96.26 if y>96 else 95.39,7.30 if y!=95.5 else 6.90,.9,.16,0 if y<96 else 180,'he_s' if y<95 else 'he_r' if y>96 else 'n2')
# мостик обслуживания на +4,2
G='bridge'; zb=4.2; bx0,bx1=30.4,57.4
box(bx0,94.7,zb-.03,bx1,96.3,zb,'gratem',solid=True); [box(bx0,y-.05,zb-.22,bx1,y+.05,zb+.02,'steelpaint') for y in (94.7,96.3)]; [box(bx0+k*1.8,94.7,zb-.16,bx0+k*1.8+.06,96.3,zb-.04,'steelpaint') for k in range(16)]
def rail(p,q_):
    L_=math.dist(p,q_); n=max(1,int(round(L_/1.4))); dx,dy=(q_[0]-p[0])/n,(q_[1]-p[1])/n
    for z in (.55,1.1): rod((*p,zb+z),(*q_,zb+z),.021,'yellow' if z>1 else 'galv',12)
    [rod((p[0]+dx*k,p[1]+dy*k,zb),(p[0]+dx*k,p[1]+dy*k,zb+1.1),.021,'yellow',12) for k in range(n+1)]
    COLS.append([min(p[0],q_[0])-.03,min(p[1],q_[1])-.03,zb,max(p[0],q_[0])+.03,max(p[1],q_[1])+.03,zb+1.1]); a,b=(p[0],q_[0]) if dy==0 else (p[1],q_[1]); box(*((p[0],p[1]-.01,zb,q_[0],p[1]+.01,zb+.12) if dy==0 else (p[0]-.01,p[1],zb,p[0]+.01,q_[1],zb+.12)),'yellow')
bay=[(CX[i],j_) for i in (1,2,3,4) for j_ in (0,1) if not (i==4 and j_==1)]
for j_,ye,yv in ((0,94.7,92.15),(1,96.3,98.85)):
    pos=bx0
    for cx,jj in bay:
        if jj!=j_: continue
        a,b=cx-1.05,cx+1.05; rail((pos,ye),(a,ye)); rail((a,ye),(a,yv)); rail((b,ye),(b,yv)); pos=b
        box(a,min(ye,yv),zb-.03,b,max(ye,yv),zb,'gratem',solid=True); [box(x-.04,min(ye,yv),zb-.18,x+.04,max(ye,yv),zb+.02,'steelpaint') for x in (a,b)]; rail((a,yv),(cx-.42,yv)); rail((cx+.42,yv),(b,yv)); rod((cx-.42,yv,zb+1.1),(cx+.42,yv,zb+1.1),.015,'yellow',8); COLS.append([cx-.45,yv-.03,zb,cx+.45,yv+.03,zb+1.1])
    rail((pos,ye),(bx1,ye))
rail((bx1,94.7),(bx1,96.3))
for x in (30.6,36.4,43.0,49.6,57.2):
    for y in (94.75,96.25): box(x-.08,y-.08,0,x+.08,y+.08,7.98,'steelpaint',.006,solid=True); box(x-.16,y-.16,0,x+.16,y+.16,.03,'steelpaint')
    box(x-.06,94.6,7.94,x+.06,96.4,8.04,'steelpaint'); box(x-.05,94.7,7.02,x+.05,96.3,7.08,'galv'); box(x-.05,94.7,6.74,x+.05,96.3,6.79,'galv'); box(x-.05,93.6,6.40,x+.05,97.4,6.45,'galv')
tray((30.6,93.95),(66.5,93.95),6.46,.5); tray((30.6,97.05),(66.5,97.05),6.46,.5)
ns=24; xs0,xs1=23.4,bx0                                       # лестница на мостик, 25 ступеней
for k in range(ns): x=xs0+(xs1-xs0)*k/ns; z=zb*(k+1)/(ns+1); box(x,94.85,z-.03,x+.30,96.15,z,'gratem'); box(x,94.85,z-.05,x+.03,96.15,z,'yellow')
RY=(94.8,96.2)
b_=[]
for y in RY: 
    m=bmesh.new(); vs=[m.verts.new(v) for v in ((xs0-.1,y,-.0),(xs0+.2,y,0),(xs1,y,zb-.25),(xs1,y,zb+.02))]; m.faces.new(vs); _add(m,'steelpaint',False); m=bmesh.new(); vs=[m.verts.new(v) for v in ((xs0-.1,y,-.0),(xs0+.2,y,0),(xs1,y,zb-.25),(xs1,y,zb+.02))][::-1]; m.faces.new(vs); _add(m,'steelpaint',False)
    for h_ in (.55,1.1): rod((xs0,y,h_+.1),(xs1,y,zb+h_),.021,'yellow' if h_>1 else 'galv',12)
    [rod((xs0+(xs1-xs0)*k/5,y,.1+(zb-.1)*k/5),(xs0+(xs1-xs0)*k/5,y,1.2+(zb-.1)*k/5),.021,'yellow',12) for k in range(5)]
XRAMP=[xs0-.15,94.85,0,xs1+.02,96.15,zb]
for y in RY: XWALL=globals().get('XWALL',[])+[[xs0,y,xs1]]
# стойки сопряжения с внешним миром
G='hall'
for q_,y in enumerate((85.6,90.0,99.6,103.4)):
    for i in range(8): rack(61.3+i*.6,y,0,0 if q_<2 else 180,q_+i)
    COLS.append([61.0,y-.52,0,65.8,y+.52,2.1]); tray((60.8,y),(66.4,y),2.62); [rod((x,y+s_*.15,2.62),(x,y+s_*.15,6.4),.006,'galv',6) for x in (61.2,65.9) for s_ in (-1,1)]
    box(60.92,y-.3,1.5,60.96,y+.3,1.9,'black'); sign(60.915,y,1.7,.56,.36,270,f'if{q_}',.5)
tray((66.6,84.8),(66.6,104.2),6.46,.5); [tube([(66.4,y,2.7),(66.6,y,3.2),(66.6,y,6.46)],.06,'cable2',12) for y in (85.6,90.0,99.6,103.4)]
# датчики кислорода, табло, пожарная часть, разметка проходов
def o2(x,y,z,rot):
    with at(x,y,z,rot): box(-.09,-.07,-.13,.09,0,.13,'cream',.01); cyl(0,-.085,-.05,.035,.03,'black',18,'Y'); box(.03,-.074,.06,.06,-.069,.09,'glow_green')
for x,y,a in ((22.4,105.78,0),(33.2,105.78,0),(49.6,105.78,0),(64.2,105.78,0),(20.22,88,90),(20.22,101,90),(48,82.22,180),(67.78,97,-90)): o2(x,y,.35,a); o2(x,y,9.9,a) if y>105 else None
for x,w_ in ((44.6,0),(60.0,0)): box(x-1.0,82.21,2.75,x+1.0,82.30,3.35,'black',.01); sign(x,82.305,3.05,1.9,.52,180,'o2ok',1.0)
ext(36.0,105.0,0) if False else None
for x in (26,42,63.5):
    with at(x,105.79,0): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
for y in (86.9,87.0+0): pass
for x0,x1,y in ((36.2,60.4,87.05),(20.6,31.6,87.05),(20.6,60.4,104.0)): box(x0,y,.001,x1,y+.08,.004,'yellow')
sign(20.22,94,6.6,5.2,2.6,90,'hallname'); [box(20.21,91.2,z,20.25,96.8,z+.03,'brass') for z in (5.2,7.98)]
camera(21,105.4,5.6,150); camera(67.4,82.8,5.6,-40)
# ================================================================ 1.2 галерея наблюдения и проход с11
G='g12'; shell(20,76,68,81.85,Z2,3.4,'carpet')
wall('x',76,20,68,Z2,Z2+3.7,'concrete','walnut',[(27.4,28.6,Z2+2.15),(59.0,61.0,Z2+2.6)],skpos='brass'); wall('y',20,76,82,Z2,Z2+3.7,'concrete','cream',skpos='walnut'); wall('y',68,76,82,Z2,Z2+3.7,'cream','concrete',skneg='walnut')
box(22,81.985,6.9,66,82.015,9.4,'glass',solid=True); [box(x-.05,81.84,6.88,x+.05,82.16,9.42,'darksteel',.006) for x in [22+4*k for k in range(12)]]; box(20.15,81.70,6.84,67.85,82.17,6.92,'walnut',.01); box(22,81.86,9.38,66,82.16,9.44,'darksteel'); box(20.15,81.83,6.0,67.85,81.86,6.84,'walnut')
rod((20.3,81.55,7.05),(67.7,81.55,7.05),.022,'brass',14); [rod((20.8+k*2.35,81.55,7.05),(20.8+k*2.35,81.80,6.98),.012,'brass',10) for k in range(20)]; COLS.append([20.15,81.5,Z2,67.85,81.85,Z2+1.1])
for k in range(8): lampdisc(23+k*6,78.8,Z2+3.4,.34,.75,6,'warm',k%2==0)
frame('x',76,27.4,28.6,Z2,Z2+2.15,'walnut'); door('c10','x',76,27.4,28.6,Z2,2.15,'wood',-1,'a',txt='К операционному залу 5')
for gx_ in (24.2,42.0,52.6):                                # группы: четыре кресла вокруг стола, лицом к залу и друг к другу
    seat(gx_-.95,77.55,205,'chair',Z2); seat(gx_+.95,77.55,155,'chair',Z2); cyl(gx_,78.05,Z2+.42,.42,.03,'walnut',40,bev=.008); cyl(gx_,78.05,Z2,.22,.02,'brass',28); cyl(gx_,78.05,Z2+.02,.03,.40,'brass',14); COLS.append([gx_-.35,77.7,Z2,gx_+.35,78.4,Z2+.45])
    box(gx_-.12,77.95,Z2+.45,gx_+.1,78.2,Z2+.457,'paper2'); cyl(gx_+.2,78.2,Z2+.45,.035,.09,'cream',18); box(gx_-1.75,76.6,Z2+.001,gx_+1.75,79.1,Z2+.012,'seat',.004); plant(gx_+2.1,76.65,Z2,1.7)
def viewer(x):                                          # обзорный прибор у стекла
    with at(x,80.95,Z2,180): cyl(0,0,0,.20,.03,'brass',32); cyl(0,0,.03,.035,1.15,'steelpaint',18); box(-.10,-.16,1.18,.10,.16,1.36,'consgrey',.04,seg=3); [cyl(sx*.045,-.24,1.28,.036,.10,'black',18,'Y') for sx in (-1,1)]; [cyl(sx*.045,.14,1.28,.028,.08,'black',18,'Y') for sx in (-1,1)]; col(-.15,-.2,0,.15,.2,1.4)
for x in (31,39,47,55): viewer(x)
def showcase(x,y,k):                                    # витрина с платами
    with at(x,y,Z2):
        box(-.7,-.4,0,.7,.4,.82,'walnut',.012); box(-.72,-.42,.82,.72,.42,.85,'brass',.004); [box(sx*.70-.01,sy*.40-.01,.85,sx*.70+.01,sy*.40+.01,1.25,'brass') for sx in (-1,1) for sy in (-1,1)]; box(-.71,-.41,1.24,.71,.41,1.26,'glass'); [box(-.70,sy*.40-.003,.85,.70,sy*.40+.003,1.24,'glass') for sy in (-1,1)]; [box(sx*.70-.003,-.40,.85,sx*.70+.003,.40,1.24,'glass') for sx in (-1,1)]
        if k==0:
            box(-.42,-.28,.86,.42,.28,.875,'pcb',.002); [cyl(-.34+u*.115,-.2+v*.13,.875,.016,.03,('steel','brass')[(u+v)%2],12) for u in range(7) for v in range(4)]; [box(-.34+u*.17,.0+v*.12,.875,-.24+u*.17,.05+v*.12,.90,'black',.003) for u in range(4) for v in range(2)]
        else:
            cyl(0,0,.86,.30,.012,'brass',48); [box(-.21+u*.15,-.21+v*.15,.872,-.10+u*.15,-.10+v*.15,.888,'black',.002) for u in range(3) for v in range(3)]; [rod((.26*math.cos(t),.26*math.sin(t),.87),(.26*math.cos(t),.26*math.sin(t),1.12),.008,'brass',8) for t in [q*math.pi/3 for q in range(6)]]
        sign(0,.405,.52,1.1,.30,180,f'case{k}',.1); col(-.72,-.42,0,.72,.42,1.3); light(0,0,1.7,.35,1.8,'warm',False)
showcase(29.8,77.2,0); showcase(48.0,77.2,1)
sign(20.18,79,Z2+1.85,4.6,1.7,90,'timeline',.2); box(20.15,76.6,Z2+.95,20.17,81.4,Z2+2.75,'walnut',.004); sign(60.0,76.18,Z2+2.85,.01,.01,180,'clock') if False else None
for x,k_ in ((37.7,'info1'),(46.3,'info2')): sign(x,76.18,Z2+1.72,2.9,1.65,180,k_,.25); box(x-1.5,76.15,Z2+.86,x+1.5,76.17,Z2+2.58,'brass',.004)
voprpanel(56.6,76.155,Z2,180)
# макет криостата в разрезе 1:3
with at(64.8,78.9,Z2):
    box(-.75,-.75,0,.75,.75,.75,'walnut',.015); box(-.78,-.78,.75,.78,.78,.79,'brass',.006); col(-.78,-.78,0,.78,.78,2.6); [box(sx*.74-.012,sy*.74-.012,.79,sx*.74+.012,sy*.74+.012,2.65,'brass') for sx in (-1,1) for sy in (-1,1)]; box(-.76,-.76,2.65,.76,.76,2.68,'brass')
    for a in (0,90,180,270):
        with at(0,0,0,a): box(-.73,-.745,.79,.73,-.740,2.65,'glass')
    def half(r0,z0,z1,mat,n=36):                             # половина цилиндра, открыта к окну и к зрителю
        for i in range(n):
            a,b=math.radians(265+i*230/n),math.radians(265+(i+1)*230/n); q_=[(r0*math.cos(a),r0*math.sin(a),z0),(r0*math.cos(b),r0*math.sin(b),z0),(r0*math.cos(b),r0*math.sin(b),z1),(r0*math.cos(a),r0*math.sin(a),z1)]; poly(q_,mat); poly(q_[::-1],mat)
    half(.50,.95,2.35,'inox'); half(.44,1.0,2.28,'galv'); half(.385,1.05,2.20,'brass')
    cyl(0,0,.90,.50,.05,'steel',48); cyl(0,0,2.35,.50,.05,'steel',48); cyl(0,0,2.40,.16,.16,'steel',32)
    for k in range(8):
        z=1.12+k*.115; cyl(0,0,z,.31,.012,'brass',48); [box(-.21+u*.15,-.21+v*.15,z+.012,-.10+u*.15,-.10+v*.15,z+.022,'black',.002) for u in range(3) for v in range(3)]
    [rod((.27*math.cos(t),.27*math.sin(t),1.08),(.27*math.cos(t),.27*math.sin(t),2.35),.010,'brass',10) for t in [k*math.pi/3 for k in range(6)]]
    sign(0,-.755,.45,1.1,.42,0,'maket',.1); sign(-.755,0,.45,1.1,.42,270,'maket',.1); light(0,-.4,2.5,.7,2.2,'warm',False)
G='c11'; box(58,64,Z2-.3,62,76.15,Z2-.012,'concrete',solid=True); box(58,64,Z2-.012,62,76.15,Z2,'carpet',solid=True); ceil_ac(58,64.15,62,75.85,Z2+3.0)
wall('y',58,64.15,75.85,Z2,Z2+3.3,'concrete','cream',skpos='walnut'); wall('y',62,64.15,75.85,Z2,Z2+3.3,'cream','concrete',skneg='walnut'); lining('x',64,58.15,61.85,Z2,3.0,'cream',1,[(59.4,60.6,Z2+2.15)]); lining('x',76,58.15,61.85,Z2,3.0,'cream',-1,[(59.0,61.0,Z2+2.6)])
frame('x',76,59.0,61.0,Z2,Z2+2.6,'walnut'); box(59,75.85,Z2-.012,61,76.15,Z2+.003,'brass'); [lampdisc(60,y,Z2+3.0,.34,.9,6) for y in (67,73)]; [box(x,64.4,Z2+.95,x+.03,75.6,Z2+1.0,'brass',.003) for x in (58.15,61.82)]

# ================================================================ проба 5: 1.1, 3, 3.1, 3.2, 3.3, технический отдел, Научный совет
def anal(x,y,z,rot,k):                                  # шкаф аналоговых карт, лицо на -y
    with at(x,y,z,rot): box(-.297,-.35,.0,.297,.35,2.15,'consgrey',.008); sign(0,-.354,1.12,.56,2.0,0,'ana'+'AB'[k%2],.4); box(-.297,-.36,2.08,.297,-.35,2.15,'walnut')
def lab_table(x,y,z,w,rot,kit=0):                        # верстак 0.8 м глубиной, человек со стороны +y
    with at(x,y,z,rot):
        box(-w/2,-.4,.86,w/2,.4,.91,'creamtop',.008); [box(sx*(w/2-.03)-.03,-.36,0,sx*(w/2-.03)+.03,.36,.86,'steelpaint',.006) for sx in (-1,1)]; box(-w/2+.1,-.3,.2,w/2-.1,.2,.23,'steelpaint'); box(-w/2,-.4,1.38,w/2,-.12,1.41,'steelpaint'); [box(sx*(w/2-.03)-.02,-.4,.91,sx*(w/2-.03)+.02,-.36,1.41,'steelpaint') for sx in (-1,1)]; col(-w/2,-.4,0,w/2,.4,1.4)
        n=int(w/.62)
        for k in range(n):
            x_=-w/2+.35+k*(w-.7)/max(1,n-1)
            if (k+kit)%3==0: box(x_-.2,-.36,.91,x_+.2,-.02,1.17,'consgrey',.01); sign(x_-.05,-.015,1.05,.25,.19,180,'scope',1.0); [cyl(x_+.13,-.02,.96+q*.06,.016,.02,'black',12,'Y') for q in range(3)]
            elif (k+kit)%3==1: box(x_-.16,-.1,.912,x_+.16,.12,.922,'pcb',.002); [box(x_-.12+q*.08,-.06,.922,x_-.07+q*.08,-.01,.94,'black',.003) for q in range(3)]; rod((x_+.2,.1,.95),(x_+.25,.25,.93),.008,'red',8)
            else: box(x_-.14,-.36,.91,x_+.14,-.1,1.02,'steelpaint',.01); box(x_-.12,-.098,.94,x_+.02,-.095,.99,'glow_green'); box(x_-.18,-.38,1.41,x_+.12,-.14,1.62,('binder','red','cream')[k%3],.01)
def room_walls(x0,y0,x1,y1,z,H,inn,sk,S=(),N=(),W=(),E=(),skip=''):
    if 'S' not in skip: wall('x',y0,x0,x1,z,z+H+.3,'concrete',inn,S,skpos=sk)
    if 'N' not in skip: wall('x',y1,x0,x1,z,z+H+.3,inn,'concrete',N,skneg=sk)
    if 'W' not in skip: wall('y',x0,y0,y1,z,z+H+.3,'concrete',inn,W,skpos=sk)
    if 'E' not in skip: wall('y',x1,y0,y1,z,z+H+.3,inn,'concrete',E,skneg=sk)
# ---------- 1.1 аналоговый отсек
G='r11'; H=5.2; shell(68,82,80,106,0,H,'raised'); box(67.85,89.4,-.012,68.15,90.6,0,'darksteel',solid=True)
room_walls(68,82,80,106,0,H,'cream','darksteel',S=[(73.0,74.1,2.15)],E=[(93.4,94.6,2.15)],skip='W'); lining('y',68,82.15,105.85,0,H,'cream',1,[(89.4,90.6,2.15)],'darksteel')
frame('x',82,73.0,74.1,0,2.15,'steelpaint'); door('s11','x',82,73.0,74.1,0,2.15,'steel',1,'a',txt='Запасной выход в с3'); exitsign(68.2,90,2.42,90)
frame('y',80,93.4,94.6,0,2.15,'steelpaint'); door('h32','y',80,93.4,94.6,0,2.15,'steel',1,'a',txt='3.2 Криогенная галерея'); exitsign(79.82,94,2.42,270)
for q,y in enumerate((84.2,86.9,97.2,99.9,102.6)):
    for i in range(12): anal(70.7+i*.6,y,0,0 if q%2 else 180,q+i)
    COLS.append([70.4,y-.36,0,77.6,y+.36,2.15]); tray((69.0,y),(79.4,y),2.72); [rod((x,y+s_*.15,2.72),(x,y+s_*.15,H),.006,'galv',6) for x in (71,74,77) for s_ in (-1,1)]
tray((69.0,82.6),(69.0,105.4),2.86,.4)
for x in (71.5,76.5):
    for y in (85.5,90.5,95.6,98.5,101.2,104.6): lamptube(x,y,H,1.6,'x',1.35,8,'neutral',y in(90.5,101.2))
with at(74,91.6,0): console(0,0,3.6,2,2,0); ochair(-.9,1.0,0,4); ochair(.9,1.0,0,-6)
sign(79.82,99,2.2,3.6,1.7,270,'anastat',.9); box(79.835,97.1,1.3,79.85,100.9,3.1,'black',.004); voprpanel(68.17,94.6,0,90); ext(75.6,82.3,0); camera(69,105,H,150)
for y,z in ((94.95,4.35),(96.05,4.35)): cyl(68.15,y,z,.20,11.7,'steel',28,'X'); [cyl(69+k*2.4,y,z,.225,.05,'galv',28,'X') for k in range(5)]
cyl(68.15,95.5,4.0,.10,11.7,'pipeblue',20,'X')
# ---------- 3.2 криогенная галерея
G='r32'; H=4.0; shell(80,92,90,96,0,H,'raised'); room_walls(80,92,90,96,0,H+.4,'concrete','darksteel',S=[(84.4,85.6,2.15)],E=[(93.4,94.6,2.15)],skip='W'); lining('y',80,92.15,95.85,0,H,'cream',1,[(93.4,94.6,2.15)],'darksteel')
for y,z,r_,m in ((95.35,3.35,.20,'steel'),(95.35,2.80,.20,'steel'),(95.45,2.40,.10,'pipeblue'),(95.45,2.12,.07,'galv')):
    cyl(80.15,y,z,r_,9.7,m,28,'X'); [cyl(81+k*1.8,y,z,r_+.025,.05,'galv',28,'X') for k in range(5)]
for x in (81.5,84.5,87.5): box(x-.04,95.0,1.9,x+.04,95.85,1.96,'galv'); box(x-.04,95.78,1.2,x+.04,95.85,3.7,'galv'); lamptube(x,93.6,H,1.4,'x',1.1,6,'neutral',x==84.5)
frame('x',92,84.4,85.6,0,2.15,'steelpaint'); door('p33n','x',92,84.4,85.6,0,2.15,'steel',-1,'a',txt='3.3 Криооператорская'); frame('y',90,93.4,94.6,0,2.15,'steelpaint'); door('h3w','y',90,93.4,94.6,0,2.15,'steel',1,'a',txt='3 Криостанция'); sign(86.0,92.16,1.5,.34,.2,180,'r33'); sign(89.84,93.0,1.5,.34,.2,270,'r3')
# ---------- 3.3 криооператорская
G='r33'; H=3.6; shell(80,82,90,92,0,H,'carpet')
room_walls(80,82,90,92,0,H,'cream','walnut',S=[(80.4,81.5,2.15)],E=[(83.2,84.4,2.15),(85.6,91.2,2.7,.95)],skip='N'); lining('x',92,80.15,89.85,0,H,'cream',-1,[(84.4,85.6,2.15)])
box(89.985,85.6,.95,90.015,91.2,2.7,'glass',solid=True); [box(89.86,y-.04,.94,90.14,y+.04,2.72,'darksteel') for y in (85.6,87.45,89.3,91.2)]; box(89.8,85.56,.91,90.2,91.24,.96,'walnut',.006)
frame('x',82,80.4,81.5,0,2.15,'walnut'); door('p33s','x',82,80.4,81.5,0,2.15,'wood',1,'a',txt='выход в галерею 0.1'); exitsign(80.95,82.18,2.42,180); frame('y',90,83.2,84.4,0,2.15,'steelpaint'); door('p33e','y',90,83.2,84.4,0,2.15,'steel',1,'a',txt='3 Криостанция')
with at(88.55,88.4,0,90): console(0,0,5.0,3,3,0,True); [ochair((k-1)*1.66,1.02,0,(5,-4,7)[k]) for k in range(3)]
box(80.15,84.6,.95,80.17,89.4,3.05,'black',.004); light(81.6,87,2.0,.5,4.5,'screen',False)
desk(83.6,84.2,0,180,2,('scr_log','scr_map')); ochair(83.6,83.3,0,180); sign(86.6,82.18,1.85,1.9,1.2,180,'sched',.2); box(85.6,82.15,1.2,87.6,82.17,2.5,'walnut',.004); sign(88.6,82.18,2.3,.5,.5,180,'clock',.35)
# рабочие вещи смены
box(89.78,85.72,2.76,89.86,91.08,3.50,'darksteel',.006)                                       # короб светового табло над окном
for i in range(3):                                          # таблички мест и суфлёры на пульте
    y=88.4+(i-1)*1.6667; box(88.98,y-.36,1.235,89.00,y+.36,1.335,'black',.004); sign(88.975,y,1.285,.68,.085,270,f'kr{i+1}',.8)
    box(88.10,y-.80,.766,88.32,y-.49,.772,'paper'); sign(88.21,y-.645,.774,.01,.01,0,'clock') if False else None
box(89.05,85.98,.80,89.35,86.0,1.02,'yellow',.01) if False else None
# западная стена: журнал, карты действий, наряды
box(80.15,90.05,.90,80.19,91.55,2.35,'steel',.004); sign(80.195,90.8,1.62,1.42,1.38,90,'shiftboard',.12)
box(80.15,83.25,.80,80.55,84.52,.84,'walnut',.008); [box(80.18,83.28+k*.115,.84,80.46,83.38+k*.115,1.16,('red','binder','binder2')[k%3],.004) for k in range(6)]; [sign(80.465,83.33+k*.115,1.02,.085,.20,90,f'kn{k+1}',.1) for k in range(6)]; col(80.15,83.25,.8,80.55,84.52,1.16)
box(80.20,84.0,.841,80.52,84.44,.862,'binder',.004); box(80.21,84.01,.862,80.51,84.43,.868,'paper'); cyl(80.47,84.15,.846,.006,.15,'black',8,'Y'); [box(80.17,83.29+k*1.14,0,80.50,83.35+k*1.14,.80,'walnut') for k in (0,1)]
for k,(key,w_) in enumerate((('card1',.62),('card2',.62),('card3',.62))): box(80.15,82.66+k*.66,1.32,80.17,83.28+k*.66,2.20,'walnut',.004); sign(80.175,82.97+k*.66,1.76,.58,.82,90,key,.15)
# северная стена: анализаторы на зарядке, фонари, перчатки и щитки, ключи и наряды, душ для глаз
box(83.55,91.74,1.02,84.25,91.85,1.52,'consgrey',.01); [(box(83.62+k*.16,91.66,1.10,83.73+k*.16,91.75,1.30,'yellow',.012),box(83.64+k*.16,91.655,1.21,83.71+k*.16,91.66,1.27,'glow_green'),cyl(83.675+k*.16,91.72,1.38,.012,.012,'glow_green',10)) for k in range(4)]; sign(83.9,91.735,1.66,.7,.14,0,'lbl_o2')
box(85.75,91.70,1.0,86.85,91.85,1.08,'walnut',.006); [ (box(85.82+k*.26,91.66,.72,85.98+k*.26,91.76,1.02,'pipeblue',.03)) for k in range(4)]; [sph(85.95+k*.36,91.72,1.24,.12,'glass',(1,.6,1.1),20) for k in range(3)]; [box(85.84+k*.36,91.66,1.30,86.06+k*.36,91.78,1.36,'yellow',.02) for k in range(3)]; sign(86.3,91.835,1.60,1.0,.14,0,'lbl_ppe')
# телефон прямой связи и тревожный блок у двери в криостанцию
box(89.74,84.62,1.05,89.86,85.32,1.62,'cream',.015); [box(89.715,84.70+k*.15,1.12,89.745,84.81+k*.15,1.20,('creamtop','creamtop','red','creamtop')[k],.006) for k in range(4)]; sign(89.735,84.97,1.44,.60,.26,270,'hotline',.2); sign(89.83,84.0,2.33,1.05,.20,270,'two')
box(89.76,82.72,1.05,89.86,82.98,1.40,'yellow',.01); cyl(89.70,82.85,1.225,.055,.06,'red',28,'X'); sign(89.755,82.85,1.52,.30,.14,270,'n2stop')
cyl(89.45,85.42,0,.05,.02,'darksteel',20) if False else None
for k,m_ in enumerate(('glow_green','glow_amber','glow_red')): cyl(89.62,85.30,1.80+k*.11,.045,.10,'black',20)
cyl(89.62,85.30,1.70,.05,.10,'darksteel',20)
box(81.7,85.9,0,82.9,86.9,.001,'carpet') if False else None
[box(88.9+k*0,87.55+k*1.67,.80,88.96,87.60+k*1.67,.80,'black') for k in range(0)]
voprpanel(82.6,91.845,0,0); box(87.0,91.35,0,89.4,91.84,2.0,'cream',.01); [box(87.03+k*.795,91.33,.06,87.79+k*.795,91.352,1.95,'yellow' if k==0 else 'consgrey',.005) for k in range(3)]; sign(87.41,91.325,1.5,.6,.3,0,'mask'); COLS.append([87,91.3,0,89.4,91.85,2])
for x in (82.6,86.8):
    for y in (84.6,88.6): lampdisc(x,y,H,.4,1.1,6,sh=(y>88))
ext(82.6,82.3,0); camera(89.4,82.6,H,-40)
G='s12'; box(80.2,64,-.3,81.8,82,-.012,'concrete',solid=True); box(80.2,63.99,-.012,81.8,82.15,0,'floorc',solid=True); box(80.0,64.15,2.8,82,82,3.1,'concrete',solid=True); box(79.9,65.8,-.3,80.2,82,3,'concrete',solid=True); box(79.9,64.6,2.2,80.2,65.8,3,'concrete',solid=True); box(80.0,64.6,-.3,80.25,65.8,0,'concrete',solid=True); box(81.8,64.15,-.3,82.1,82,3,'concrete',solid=True); [lamptube(81,y,2.8,1.2,'y',.9,6,'neutral',False) for y in (68,73.5,79)]
# ---------- 3 криостанция
G='r3'; H=10.0; box(90,82,-.4,130,106,-.012,'concrete',solid=True); box(90,82,-.012,130,106,0,'epoxy',solid=True)
wall('x',82,90,130,0,7.2,'concrete','concrete',[(104.5,109.5,4.2)]); wall('x',106,90,130,0,7.2,'concrete','concrete'); wall('y',90,82,106,0,10.4,'concrete','concrete',[(93.4,94.6,2.15),(83.2,84.4,2.15),(85.6,91.2,2.7,.95)]) if False else None
for y0,y1,z0,z1 in ((82,83.2,0,10.4),(84.4,85.6,0,10.4),(91.2,93.4,0,10.4),(94.6,106,0,10.4),(83.2,84.4,2.15,10.4),(85.6,91.2,2.7,10.4),(85.6,91.2,0,.95),(93.4,94.6,2.15,10.4)): box(90.0,y0,z0,90.17,y1,z1,'concrete',solid=True)
wall('y',130,82,106,0,10.4,'concrete','concrete',[(84.6,85.8,2.15)])
box(90,81.4,7.0,130,82.34,7.42,'concrete',solid=True); box(90,105.66,7.0,130,106.6,7.42,'concrete',solid=True); V3=shotvault(90,130,94,11.85,3.0,7.05,150,80,1.3,31); bolts(90,130,V3,14)
for z0,z1 in ((.1,2.9),(2.94,5.8)): hpan('x',82.15,1,((90.3,104.0),(110,129.8)) if z0<3 else ((90.3,104.0),(110,129.8)),z0,z1); hpan('x',105.85,-1,((90.3,129.8),),z0,z1); hpan('y',129.85,-1,((82.2,84.2),(86.2,105.8)) if z0<1 else ((82.2,105.8),),z0,z1)
frame('x',82,104.5,109.5,0,4.2,'galv',t=.42,w=.12); exitsign(107,82.24,4.75,180); box(110.2,82.42,.08,115.4,82.62,4.35,'armor',.02,solid=True); [box(110.25,82.62,z-.07,115.35,82.70,z+.07,'armor',.015) for z in (.5,1.5,2.5,3.5)]; [box(x-.06,82.62,.15,x+.06,82.72,4.3,'armor',.015) for x in (110.4,111.6,112.8,114.0,115.2)]; box(103.9,82.36,4.45,115.6,82.46,4.62,'galv')
frame('y',130,84.6,85.8,0,2.15,'steelpaint'); door('h31','y',130,84.6,85.8,0,2.15,'steel',1,'a',txt='3.1 Хранилище азота и гелия'); exitsign(129.82,85.2,2.42,270); sign(129.82,86.5,1.5,.5,.28,270,'r31')
def coldbox(cx,cy,n,work):                               # гелиевый ожижитель: горизонтальный вакуумный кожух на опорах
    with at(cx,cy,0):
        for x in (-2.2,2.2): box(x-.18,-1.15,0,x+.18,1.15,.62,'steelpaint',.02); box(x-.3,-1.3,0,x+.3,1.3,.06,'steelpaint')
        cyl(-2.9,0,1.72,1.32,5.8,'cream',72,'X'); [sph(s_*2.9,0,1.72,1.32,'cream',(.28,1,1),48) for s_ in (-1,1)]
        for x in (-2.9,-.95,.95,2.85): cyl(x,0,1.72,1.40,.05,'steel',72,'X'); cyl(x+.055,0,1.72,1.40,.05,'steel',72,'X'); [cyl(x-.02,1.36*math.cos(t),1.72+1.36*math.sin(t),.014,.15,'galv',6,'X') for t in [k*math.pi/16 for k in range(32)]]
        cyl(-1.9,0,1.72,1.325,.5,'pipeblue',72,'X')
        for x in (-1.9,-.3,.5): cyl(x,0,2.95,.20,.34,'steel',28); cyl(x,0,3.27,.27,.05,'steel',28); cyl(x,0,3.32,.12,.30,'consgrey',20)          # турбодетандеры
        for x in (1.5,2.2): tube([(x,.2,2.9),(x,.2,5.55),(x,2.0 if x<2 else 1.4,5.55)],.13,'steel',22); cyl(x,.2,3.4,.17,.05,'steel',24); cyl(x,.2,4.2,.19,.3,'consgrey',20)
        box(-1.0,-1.98,0,1.0,-1.62,1.9,'consgrey',.012); sign(-.45,-1.985,1.35,.80,.62,0,f'cb{n}',.95); [cyl(.2+q%4*.2,-1.99,1.55-(q//4)*.22,.028,.02,('glow_green' if work else 'glow_warm','creamtop','red','creamtop')[q%4],14,'Y') for q in range(8)]; [cyl(.22+q*.26,-1.99,.92,.085,.02,'cream',24,'Y') for q in range(3)]; [rod((.22+q*.26,-2.0,.92),(.27+q*.26,-2.0,.97),.004,'black',6) for q in range(3)]
        for x in (-.8,-.4,0,.4,.8): tube([(x,-1.62,.4),(x,-1.35,.4),(x,-1.2,1.0)],.022,'galv',10)
        sign(-1.9,-1.335,1.85,.42,.42,0,f'no{n}'); col(-3.25,-1.35,0,3.25,1.35,3.0); col(-1,-2,0,1,-1.6,1.9)
for n,x in enumerate((97.6,108.6,119.6)): coldbox(x,95.2,n+1,n<2)
def skid(cx,cy,w,kind,n):                                # компрессорная установка на раме
    with at(cx,cy,0):
        box(-w/2,-1.45,.04,w/2,1.45,.22,'steelpaint',.01); m='pipeblue' if kind=='he' else 'consgrey'
        cyl(-w/2+.3,-.55,.92,.46,1.5,m,40,'X',bev=.02); [box(-w/2+.35+q*.13,-1.02,.55,-w/2+.38+q*.13,-.08,1.30,m) for q in range(11)]; box(-w/2+.5,-.95,.22,-w/2+1.6,-.15,.5,'steelpaint')
        cyl(-w/2+1.8,-.55,.92,.12,.35,'yellow',20,'X'); cyl(-w/2+2.15,-.55,.92,.40,1.1,'galv',36,'X',bev=.02); box(-w/2+2.3,-.9,.22,-w/2+3.1,-.2,.55,'steelpaint')
        for q,x in enumerate((-w/2+.6,-w/2+1.7)): cyl(x,.85,.22,.36,1.7,'cream' if kind=='he' else 'inox',36); sph(x,.85,1.92,.36,'cream' if kind=='he' else 'inox',(1,1,.5),30); cyl(x,.85,2.08,.05,.25,'steel',14); cyl(x,.85,1.2,.367,.03,'steel',36)
        tube([(-w/2+2.7,-.55,1.32),(-w/2+2.7,-.55,2.1),(-w/2+2.7,.85,2.1),(-w/2+1.7,.85,2.32)],.08,'galv',16); tube([(-w/2+.6,.85,2.3),(-w/2+.6,.85,3.2),(-w/2+.6,1.55,3.2)],.09,'galv',16)
        box(w/2-1.0,.3,.22,w/2-.1,1.3,1.75,'consgrey',.015); [box(w/2-.95,.285,.5+q*.09,w/2-.15,.30,.54+q*.09,'black') for q in range(8)]; box(w/2-.9,.28,1.35,w/2-.45,.30,1.65,'black'); box(w/2-.85,.275,1.42,w/2-.6,.28,1.55,'glow_green' if n<2 else 'glow_warm')
        sign(-w/2+1.05,-1.03,.92,.36,.36,0,f'{kind}{n+1}'); col(-w/2,-1.45,0,w/2,1.45,2.2)
for n in range(3): skid(93.9+n*6.0,103.6,4.8,'he',n); skid(112.6+n*5.9,103.6,4.8,'n2',n)
# коллекторы вдоль зала
for y,z,r_,m in ((97.2,5.55,.18,'steel'),(96.6,5.55,.18,'steel'),(105.15,3.2,.14,'galv'),(105.15,3.65,.14,'pipeblue')): cyl(90.2,y,z,r_,39.5,m,28,'X'); [cyl(91.5+k*3,y,z,r_+.025,.05,'galv',28,'X') for k in range(13)]
[tube([(90.17,95.35,z),(90.9,95.35,z),(90.9,y,z),(90.9,y,5.55)],.18,'steel',24) for y,z in ((97.2,3.35),(96.6,2.80))]
for x in range(93,130,6): box(x-.06,96.2,0,x+.06,96.32,5.3,'steelpaint') if False else None; [rod((x,y,5.4),(x,y,9.2),.012,'galv',8) for y in (96.3,97.5)]; box(x-.03,96.25,5.33,x+.03,97.55,5.38,'galv')
with at(119,86.4,0):                                      # очистка и сбор гелия
    box(-2.1,-1.0,.0,2.1,1.0,.14,'steelpaint',.01); [ (cyl(-1.5+q*1.0,.2,.14,.36,2.3,'inox',36), sph(-1.5+q*1.0,.2,2.44,.36,'inox',(1,1,.5),30), cyl(-1.5+q*1.0,.2,1.3,.367,.03,'steel',36), cyl(-1.5+q*1.0,.2,2.6,.05,.3,'steel',14)) for q in range(4)]; tube([(-1.5,.2,2.85),(1.5,.2,2.85)],.05,'galv',14); box(-.6,-.95,.14,.6,-.7,1.6,'consgrey',.01); sign(0,-.955,1.2,.9,.4,0,'purify',.4); col(-2.1,-1,0,2.1,1,2.4)
def fan(cx,cy):
    with at(cx,cy,0): box(-1.0,-1.0,0,1.0,1.0,.2,'steelpaint'); cyl(-.9,0,1.25,.95,1.3,'pipered',48,'X',bev=.03); box(-.3,0,1.3,.5,.95,2.6,'pipered',.02); cyl(.4,0,1.25,.30,.6,'consgrey',28,'X'); box(-.25,.1,2.6,.45,.85,6.8,'galv'); box(-.3,.05,2.55,.5,.9,2.65,'galv'); col(-1,-1,0,1.1,1,2.6)

for x in (96,104,112,120,127):
    for y in (88.5,100.2): rod((x,y,7.6),(x,y,9.4),.012,'black',6); cyl(x,y,7.3,.36,.30,'lampbody',32,r2=.15); cyl(x,y,7.285,.32,.02,'glow_neutral',32); light(x,y,7.0,4.0,12.5,'neutral',x in(104,120),far=1)
for x,y,a in ((92,105.78,0),(118,105.78,0),(98,82.22,180),(124,82.22,180),(129.78,99,-90)): o2(x,y,.35,a); o2(x,y,6.6,a)
box(101.2,82.21,2.75,103.2,82.30,3.35,'black',.01); sign(102.2,82.305,3.05,1.9,.52,180,'o2ok',1.0)
for x0,x1,y in ((90.6,125.5,92.35),(90.6,129,100.9),(90.6,104,87.0)): box(x0,y,.001,x1,y+.08,.004,'yellow')
for x in (99.5,122.8):
    with at(x,82.21,0,180): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); box(-.34,-.225,.86,.34,-.219,1.64,'steelpaint',.004); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3); col(-.4,-.22,.8,.4,0,1.7)
camera(91,105.3,6.0,150); camera(129,82.8,6.0,-40)
# ---------- с9 и 3.1 хранилище
G='s9'; box(130,84,-.3,134,87,-.012,'concrete',solid=True); box(130,84,-.012,134.15,87,0,'floorc',solid=True); box(130,83.8,3.2,134,87.2,3.5,'concrete',solid=True); [box(130.15,y-.15,-.3,133.85,y+.15,3.4,'concrete',solid=True) for y in (83.85,87.15)]; lamptube(132,85.5,3.2,1.4,'x',.9,6,'neutral',False)
G='r31'; H=9.6; box(134,82,-.4,158,96,-.012,'concrete',solid=True); box(134,82,-.012,158,96,0,'epoxy',solid=True); box(134,82,H,158,96,H+.4,'concrete',solid=True)
wall('x',82,134,158,0,H,'concrete','concrete',[(142.4,146.6,3.4)]); wall('x',96,134,158,0,H,'concrete','concrete',[(142.7,143.9,2.15)]); wall('y',134,82,96,0,H,'concrete','concrete',[(84.6,85.8,2.15)]); wall('y',158,82,96,0,H,'concrete','concrete')
for z0,z1 in ((.1,2.9),(2.94,5.8),(5.84,9.4)): hpan('x',95.85,-1,((134.3,142.55),(144.05,157.7)) if z0<1 else ((134.3,157.7),),z0,z1); hpan('y',157.85,-1,((82.2,95.8),),z0,z1)
frame('y',134,84.6,85.8,0,2.15,'steelpaint'); door('i31','y',134,84.6,85.8,0,2.15,'steel',1,'a',txt='3.1 Хранилище азота и гелия'); frame('x',82,142.4,146.6,0,3.4,'steelpaint'); door('s5b','x',82,144.5,146.6,0,3.4,'steel',-1,'b',txt='выход в галерею 0.1',dbl=True); door('s5','x',82,142.4,144.5,0,3.4,'steel',-1,'a',dbl=True,txt='выход в галерею 0.1'); exitsign(144.5,82.18,3.62,180); exitsign(134.18,85.2,2.42,90)
def tank(cx,cy,r_,h,key,band):
    with at(cx,cy,0):
        for a in [k*math.pi/2+math.pi/4 for k in range(4)]: c_,s_=math.cos(a)*r_*.86,math.sin(a)*r_*.86; box(c_-.14,s_-.14,0,c_+.14,s_+.14,1.1,'steelpaint',.01); box(c_-.25,s_-.25,0,c_+.25,s_+.25,.03,'steelpaint')
        sph(0,0,1.15,r_,'white',(1,1,.32),56); cyl(0,0,1.15,r_,h-1.6,'white',84,solid=True); sph(0,0,h-.45,r_,'white',(1,1,.32),56); cyl(0,0,h*.62,r_+.004,.35,band,84); [cyl(0,0,z,r_+.012,.03,'steel',84) for z in (1.15,h*.45,h-.46)]
        cyl(0,0,h+r_*.25,.16,.35,'steel',24); y=-r_
        sign(0,y-.03,h*.5,1.5 if r_>2 else 1.2,.5,0,key); box(-.77 if r_>2 else -.62,y-.02,h*.5-.27,.77 if r_>2 else .62,y+.12,h*.5+.27,'black',.01)
        tube([(.5,-r_*.75,1.0),(.5,-r_*.75,.6),(.5,-r_-.35,.6),(.5,-r_-.35,1.3)],.06,'steel',16); tube([(-.5,-r_*.75,1.0),(-.5,-r_*.75,.45),(-.5,-r_-.35,.45),(-.5,-r_-.35,1.3)],.05,'steel',16); box(-.7,-r_-.42,1.3,.7,-r_-.28,1.75,'consgrey',.01); [cyl(-.45+q*.3,-r_-.43,1.52,.07,.02,'cream',22,'Y') for q in range(4)]
        a=math.radians(200); lx,ly=math.cos(a)*(r_+.12),math.sin(a)*(r_+.12); [rod((lx-.0,ly+s_*.22,.2),(lx,ly+s_*.22,h),.02,'yellow',10) for s_ in (-1,1)]; [rod((lx,ly-.22,.4+k*.3),(lx,ly+.22,.4+k*.3),.012,'yellow',8) for k in range(int((h-.5)/.3))]
        col(-r_*.72,-r_*.72,0,r_*.72,r_*.72,1.3); col(-.75,-r_-.45,0,.75,-r_,1.8)
for k,(x_,y_,h_) in enumerate(((139.4,88,8.7),(147.5,88,8.7),(151.5,88,8.7),(155.5,88,8.7),(139.4,93.0,7.5))): tank(x_,y_,1.6,h_,f'tk{min(k,2)}','pipeblue')     # пять узких вместо трёх широких: проходят в ворота
for k in range(3): tank(147.5+k*4,93.0,1.6,5.2,f'tk{k+3}','yellow')
for x0,y0,x1,y1 in ((137.2,84.9,137.35,95.6),(157.2,84.9,157.35,95.6),(137.2,84.75,157.35,84.9)): box(x0,y0,0,x1,y1,.22,'concrete',.01,solid=True)
[RAMPS.append([137.2,y,0,157.35,yy,.22]) for y,yy in ((84.35,84.76),)]
for x in (138,146,154): lamptube(x,84.0,H-.0,1.8,'x',2.6,12,'neutral',x==146); lamptube(x,91,H,1.8,'x',2.6,12,'neutral',False)
for x in (138,154): o2(x,82.22,.35,180); o2(x,82.22,6.4,180)
ext(148.2,82.3,0); camera(134.6,95.4,6,150); [cyl(134.2,y,z,.10,23.6,m,20,'X') for y,z,m in ((82.6,5.2,'pipeblue'),(82.6,5.6,'steel'),(82.6,6.0,'steel'))]
# ================================================================ 12 технический отдел
def tech(x0,y0,x1,y1,key,doorx,W=(),E=(),floor='epoxy',skip=''):
    global G
    G=key; H=4.2; shell(x0,y0,x1,y1,0,H,floor); wall('x',y0,x0,x1,0,H+.3,'concrete','cream',skpos='darksteel')
    if 'W' not in skip: wall('y',x0,y0,y1,0,H+.3,'concrete','cream',W,skpos='darksteel')
    else: lining('y',x0,y0+.15,y1-.15,0,H,'cream',1,W,'darksteel')
    wall('y',x1,y0,y1,0,H+.3,'cream','concrete',E,skneg='darksteel'); box(x0,55.70,3.4,x1,56.0,H+.3,'concrete',solid=True); wall('x',55.69,x0+.15,x1-.15,0,H,'cream','cream',[(doorx,doorx+1.1,2.15)],t=.02,skneg='darksteel'); exitsign(doorx+.55,55.66,2.42,0); ext(doorx+1.7,55.6,0) if False else None
    n=max(1,int((x1-x0)/4)); [lamptube(x0+(k+.5)*(x1-x0)/n,y,H,1.6,'x',1.25,7.5,'neutral',k==0 and i_==0) for k in range(n) for i_,y in enumerate([y0+2.2,(y0+y1)/2+.2,y1-2.2])]
D47=[(47,48.1,2.15)]
def inner(x,id_,txt): frame('y',x,47,48.1,0,2.15,'steelpaint'); door(id_,'y',x,47,48.1,0,2.15,'steel',1,'a',txt=txt)
tech(62.3,42,71.2,56,'t121',68.0)
sign(66.75,42.18,2.15,6.4,2.3,180,'faults',.95); box(63.4,42.15,.95,70.1,42.17,3.35,'black',.004); light(66.75,43.4,2.2,.6,5,'screen',False)
with at(66.75,44.7,0): console(0,0,5.0,3,2,0); [ochair((k-1)*1.66,1.0,0,(-5,4,8)[k]) for k in range(3)]
for x,y in ((64.0,49.0),(67.2,49.0),(64.0,52.0),(67.2,52.0)): desk(x,y,0,0,2); ochair(x,y+.9,0,3)
voprpanel(62.47,46.9,0,90); sign(71.02,47.5,1.8,2.6,1.45,270,'board2',.12); box(71.035,46.15,1.02,71.05,48.85,2.58,'steel',.004); plant(70.6,43.0,0,1.6); box(70.65,50.2,0,71.03,53.8,2.0,'consgrey',.01); [box(70.63,50.22+k*.72,.06,70.652,50.88+k*.72,1.95,'cream',.005) for k in range(5)]; COLS.append([70.6,50.2,0,71.05,53.8,2]); sign(63.9,55.66,2.3,.5,.5,0,'clock',.35)
tech(78.3,44,90,56,'t122',83.0,E=D47)
for x,k in ((81.0,0),(85.6,1)): lab_table(x,46.6,0,3.6,0,k); lab_table(x,50.2,0,3.6,0,k+1); [ochair(x+u,yy,0,5) for u in (-.8,.8) for yy in (47.5,51.1)]
sign(81.5,44.18,1.9,4.4,1.6,180,'labwall',.15); box(79.2,44.15,1.05,83.8,44.17,2.75,'walnut',.004); [rack(79.0+k*.62,54.6,0,0,k) for k in range(5)]; COLS.append([78.7,54.1,0,81.8,55.1,2.1]); voprpanel(78.47,49.0,0,90); inner(90,'t23','12.3 Мастерская криотехники')
tech(90,44,102,56,'t123',95.0,E=D47,skip='W',W=D47)
lab_table(93.0,45.0,0,4.4,180,2); lab_table(99.2,45.0,0,3.6,180,0); sign(96.2,44.18,2.45,3.6,1.3,180,'toolwall',.1)
with at(94.2,50.6,0):                                      # стенд проверки: малый криостат под колпаком
    box(-.9,-.9,0,.9,.9,.16,'steelpaint',.01); cyl(0,0,.16,.62,1.5,'inox',56,solid=True); sph(0,0,1.66,.62,'inox',(1,1,.4),40); [cyl(0,0,z,.68,.06,'steel',56) for z in (.16,1.2,1.62)]; cyl(0,0,1.86,.14,.3,'steel',24); tube([(0,0,2.1),(0,0,2.7),(1.4,0,2.7),(1.4,0,1.2)],.05,'galv',14); box(1.1,-.35,0,1.7,.35,1.2,'consgrey',.015); box(1.2,-.36,.8,1.6,-.35,1.1,'black'); box(1.25,-.365,.85,1.42,-.36,.95,'glow_green'); col(-.9,-.9,0,1.7,.9,1.8)
with at(99.4,50.8,0): box(-1.1,-.5,.78,1.1,.5,.84,'darksteel',.01); [box(sx*1.0-.05,sy*.4-.05,0,sx*1.0+.05,sy*.4+.05,.78,'steelpaint') for sx in (-1,1) for sy in (-1,1)]; cyl(-.3,0,.84,.32,.5,'inox',40); cyl(-.3,0,1.34,.36,.05,'steel',40); box(.4,-.3,.84,.95,.3,1.0,'yellow',.02); col(-1.1,-.5,0,1.1,.5,1.3)
box(90.3,53.0,3.86,101.7,53.12,4.02,'yellow',.004); box(95.9,52.9,3.55,96.4,53.22,3.86,'yellow',.02); rod((96.15,53.06,3.55),(96.15,53.06,2.5),.01,'black',6); tube([(96.15,53.06,2.5),(96.15,53.06,2.35),(96.22,53.06,2.28),(96.15,53.06,2.2)],.02,'steel',10)
for k in range(4): cyl(100.9,53.2+k*.0+k*.52,0,.12,1.45,('consgrey','pipeblue','pipered','consgrey')[k],24,bev=.02); cyl(100.9,53.2+k*.52,1.45,.05,.12,'brass',14)
box(101.0,53.0,1.0,101.05,55.0,1.05,'galv'); COLS.append([100.7,53.0,0,101.2,55.0,1.6]); inner(102,'t34','12.4 Кибербезопасность'); voprpanel(91.8,55.67,0,0)
tech(102,44,112,56,'t124',107.0,E=D47,skip='W',W=D47,floor='carpet')
sign(107,44.18,2.2,6.6,2.4,180,'cyber',.95); box(103.6,44.15,.95,110.4,44.17,3.45,'black',.004); light(107,45.4,2.2,.6,5,'screen',False)
with at(107,46.9,0): console(0,0,5.4,3,3,0); [ochair((k-1)*1.8,1.0,0,(6,-4,3)[k]) for k in range(3)]
[rack(110.9,50.0+k*.62,0,-90,k) for k in range(5)]; COLS.append([110.4,49.7,0,111.4,52.8,2.1]); [(box(x_,49.4,0,x_+.03,53.1,2.6,'steel') if False else None) for x_ in (110,)]; desk(104.4,51.6,0,90,3,('scr_card','scr_log','scr_map')); ochair(103.5,51.6,0,90); sign(111.3,54.4,.01,.01,.01,270,'clock') if False else None; box(109.95,49.45,0,110.0,53.05,2.4,'glass',solid=True); [box(109.94,y-.02,0,110.01,y+.02,2.42,'steel') for y in (49.45,51.25,53.05)]; inner(112,'t45','12.5 Консультанты')
tech(112,44,124,56,'t125',119.0,skip='W',W=D47,floor='carpet')
box(114.6,47.6,.70,120.4,49.2,.75,'walnut',.01); [box(x-.08,47.9,0,x+.08,48.9,.70,'walnut',.01) for x in (115.6,119.4)]; COLS.append([114.6,47.6,0,120.4,49.2,.76]); [ochair(115.4+i*1.4,47.0,0,180) for i in range(4)]; [ochair(115.4+i*1.4,49.85,0,0) for i in range(4)]
sign(116,44.18,1.85,3.0,1.6,180,'board1',.12); box(114.45,44.15,1.0,117.55,44.17,2.7,'steel',.004); sign(120,44.18,1.85,3.0,1.6,180,'board2',.12); box(118.45,44.15,1.0,121.55,44.17,2.7,'steel',.004); voprpanel(123.84,48.4,0,-90)
for x in (113.4,114.3): seat(x,54.9,0,'seat',0)
seat(123.2,53.6,-90,'seat',0); seat(123.2,52.7,-90,'seat',0); cyl(121.9,53.2,.40,.40,.03,'walnut',36,bev=.008); cyl(121.9,53.2,0,.2,.02,'brass',24); cyl(121.9,53.2,.02,.03,.38,'brass',14); plant(123.4,54.9,0,1.7); plant(112.7,45.0,0,1.5)
# ================================================================ 6 Научный совет, подземные комнаты (ярус −2)
G='c60'; H=3.2; shell(XL,43,78,50,Z2,H,'terrazzo'); room_walls(XL,43,78,50,Z2,H,'cream','walnut',S=[(75.8,77.0,Z2+2.15)],W=[(45.2,46.6,Z2+2.3)],E=[(44.6,45.7,Z2+2.1)],skip='N'); lining('x',50,74.85,77.85,Z2,H,'cream',-1,[(75.8,77.0,Z2+2.15)])
box(77.80,45.9,Z2+.1,77.85,48.5,Z2+3.1,'walnut',.004); [box(77.79,y_-.012,Z2+.1,77.80,y_+.012,Z2+3.1,'brass') for y_ in (45.9,48.5)]; sign(77.79,47.2,Z2+1.9,2.3,.73,270,'emblem',.35); [lampdisc(76.4,y,Z2+H,.36,1.0,5) for y in (45,48)]; plant(75.25,43.65,Z2,1.6); exitsign(76.4,49.80,Z2+2.42,0)
G='c61'; H=3.8; shell(61,36,XL,47.7,Z2,H,'carpet'); wall('x',36,61,XL,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('x',47.7,61,XL,Z2,Z2+H+.3,'walnut','concrete',[(61.85,62.95,Z2+2.2)],skneg='brass'); wall('y',61,36,47.7,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('y',XL,36,43,Z2,Z2+H+.3,'cream','cream',[(39.6,40.8,Z2+2.15)],skneg='walnut',skpos='walnut'); lining('y',XL,43,47.55,Z2,H,'cream',-1,[(45.2,46.6,Z2+2.3)])
frame('y',XL,45.2,46.6,Z2,Z2+2.3,'walnut'); [door(f'c61{h_}','y',XL,p,q_,Z2,2.3,'wood',-1,h_,txt='6.1 Конференц-зал совета',dbl=True) for p,q_,h_ in ((45.2,45.9,'a'),(45.9,46.6,'b'))]; frame('y',XL,39.6,40.8,Z2,Z2+2.15,'walnut'); door('c612','y',XL,39.6,40.8,Z2,2.15,'wood',1,'a',txt='6.2 Комната отдыха'); exitsign(74.5,45.9,Z2+2.6,270)
cxr,cyr=67.6,41.6                                          # овальный стол на 14 мест
def ringtab(rx,ry,r0x,r0y,z,mat,n=64):
    b=bmesh.new(); P=lambda a,x_,y_,zz: b.verts.new((cxr+x_*math.cos(a),cyr+y_*math.sin(a),zz)); R_=[[P(2*math.pi*i/n,x_,y_,zz) for i in range(n)] for x_,y_,zz in ((rx,ry,z),(rx,ry,z-.06),(r0x,r0y,z-.06),(r0x,r0y,z))]
    for q in range(4):
        for i in range(n): b.faces.new((R_[q][i],R_[(q+1)%4][i],R_[(q+1)%4][(i+1)%n],R_[q][(i+1)%n]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); _add(b,mat,False)
ringtab(4.0,2.7,2.9,1.6,Z2+.75,'walnut'); ringtab(3.25,1.95,3.18,1.88,Z2+.69,'walnut'); 
for i in range(16):
    a=2*math.pi*(i+.5)/16; box(cxr+3.4*math.cos(a)-.05,cyr+2.1*math.sin(a)-.05,Z2,cxr+3.4*math.cos(a)+.05,cyr+2.1*math.sin(a)+.05,Z2+.69,'brass'); 
for i in range(14):
    a=2*math.pi*(i+.5)/14; x,y=cxr+4.62*math.cos(a),cyr+3.32*math.sin(a); nx_,ny_=math.cos(a)/4.62,math.sin(a)/3.32; ochair(x,y,Z2,math.degrees(math.atan2(-nx_,ny_)))
    px,py=cxr+3.55*math.cos(a),cyr+2.25*math.sin(a)
    with at(px,py,Z2+.75,math.degrees(math.atan2(-nx_,ny_))): box(-.11,-.08,0,.11,.22,.006,'paper'); box(-.13,-.24,0,.13,-.18,.10,'brass',.006); cyl(.22,.02,0,.032,.11,'glass',16)
COLS+=[[cxr-2.8,cyr-2.6,Z2,cxr+2.8,cyr+2.6,Z2+.76],[cxr-3.8,cyr-1.3,Z2,cxr+3.8,cyr+1.3,Z2+.76]]; cyl(cxr,cyr,Z2,.9,.05,'brass',56); cyl(cxr,cyr,Z2+.05,.55,.55,'cream',48); plant(cxr,cyr,Z2+.35,1.0)
sign(61.18,41.8,Z2+2.05,4.4,2.45,90,'slide',.9); box(61.15,39.5,Z2+.75,61.17,44.1,Z2+3.35,'brass',.004); voprpanel(61.17,46.6,Z2,90); sign(67.6,36.18,Z2+2.35,4.2,1.35,180,'emblem',.35); [sign(71.6+i*.95,36.18,Z2+2.2,.62,.62,180,('clock','clock_k','clock_u')[i],.35) for i in range(3)]; [sign(71.6+i*.95,36.18,Z2+1.73,.62,.15,180,f'tz{i}') for i in range(3)]
box(63.0,47.1,Z2,71.5,47.54,Z2+.80,'walnut',.01); box(62.95,47.05,Z2+.80,71.55,47.55,Z2+.83,'creamtop',.008); [box(63.05+i*.94,47.08,Z2+.06,63.93+i*.94,47.1,Z2+.76,'cream',.005) for i in range(9)]; COLS.append([62.95,47.03,Z2,71.55,47.55,Z2+.9]); [cyl(64+i*.13,47.3,Z2+.83,.032,.24,'glass',16) for i in range(6)]; plant(73.9,36.8,Z2,1.9); plant(61.8,36.8,Z2,1.9)
cyl(cxr,cyr,Z2+H-.32,1.5,.30,'cream',72,bev=.03); cyl(cxr,cyr,Z2+H-.335,1.42,.02,'glow_warm',72); light(cxr,cyr,Z2+H-.7,2.4,9,'warm',True); [lampdisc(x,y,Z2+H,.36,1.0,6,sh=False) for x in (62.9,72.6) for y in (37.6,45.6)]
G='c62'; H=3.2; shell(XL,33,88,43,Z2,H,'carpet'); wall('x',33,XL,88,Z2,Z2+H+.3,'concrete','walnut',skpos='brass'); wall('x',43,78,88,Z2,Z2+H+.3,'cream','concrete',skneg='walnut'); lining('x',43,74.85,78,Z2,H,'cream',-1,[(75.8,77.0,Z2+2.15)]); wall('y',XL,33,36,Z2,Z2+H+.3,'concrete','cream',skpos='walnut'); wall('y',88,33,43,Z2,Z2+H+.3,'cream','concrete',skneg='walnut')
frame('x',43,75.8,77.0,Z2,Z2+2.15,'walnut'); door('c62','x',43,75.8,77.0,Z2,2.15,'wood',-1,'a',txt='6.2 Комната отдыха совета'); exitsign(76.4,42.83,Z2+2.42,0)
def group(x,y,z):
    box(x-1.9,y-1.6,z+.001,x+1.9,y+1.6,z+.012,'seat',.004); seat(x-1.3,y-.45,90,'chair',z); seat(x-1.3,y+.45,90,'chair',z); seat(x+1.3,y-.45,-90,'chair',z); seat(x+1.3,y+.45,-90,'chair',z); cyl(x,y,z+.40,.48,.03,'walnut',44,bev=.008); cyl(x,y,z,.24,.02,'brass',28); cyl(x,y,z+.02,.03,.38,'brass',14); COLS.append([x-.4,y-.4,z,x+.4,y+.4,z+.45]); box(x-.15,y-.1,z+.43,x+.1,y+.12,z+.437,'paper2'); cyl(x+.25,y+.1,z+.43,.035,.09,'cream',18)
group(79.6,36.2,Z2); group(84.6,36.2,Z2)
box(80.2,42.3,Z2,86.0,42.84,Z2+.92,'walnut',.01); box(80.15,42.25,Z2+.92,86.05,42.85,Z2+.96,'creamtop',.008); COLS.append([80.15,42.2,Z2,86.05,42.85,Z2+1]); box(80.5,42.45,Z2+.96,81.0,42.8,Z2+1.42,'darksteel',.03); box(80.58,42.44,Z2+1.1,80.92,42.45,Z2+1.3,'glow_warm'); [cyl(81.4+k*.12,42.6,Z2+.96,.038,.09,'cream',18) for k in range(8)]; [box(82.8+k*.55,42.5,Z2+1.6,83.3+k*.55,42.84,Z2+2.3,'walnut',.01) for k in range(6)]
def bookcase(n):
  for k in range(n):
      y0=34.0+k*1.6; y1=y0+1.56; box(87.80,y0,Z2,87.84,y1,Z2+2.42,'walnut'); [box(87.46,a,Z2,87.82,a+.035,Z2+2.42,'walnut',.004) for a in (y0,y1-.035)]; box(87.44,y0-.01,Z2+2.40,87.84,y1+.01,Z2+2.45,'walnut',.006); box(87.50,y0,Z2,87.82,y1,Z2+.10,'walnut')
      for z_ in range(5):
          zs_=Z2+.10+z_*.46; box(87.47,y0+.03,zs_,87.81,y1-.03,zs_+.025,'walnut',.003); yy=y0+.05
          while yy<y1-.12:
              w_=.022+.030*random.random(); h_=.23+.13*random.random(); d_=.18+.05*random.random(); box(87.53,yy,zs_+.025,87.53+d_,yy+w_,zs_+.025+h_,random.choice(('binder','red','binder2','cream','leaf','paper2','consgrey')),.002); yy+=w_+.0015+(.16 if random.random()<.03 else 0)

bookcase(5); COLS.append([87.4,34,Z2,87.85,42,Z2+2.4]); voprpanel(74.87,34.6,Z2,90); sign(81.4,33.18,Z2+1.9,5.6,1.7,180,'alps',.12); box(78.55,33.15,Z2+1.0,84.25,33.17,Z2+2.8,'brass',.004); plant(75.3,36.9,Z2,1.7); plant(86.9,33.8,Z2,1.6)
for x in (77,81,85.4):
    for y in (35.4,40): lampdisc(x,y,Z2+H,.36,.85,6,sh=(y<36 and x==81))
cyl(82.1,39.9,Z2+.74,.55,.04,'walnut',44,bev=.008); cyl(82.1,39.9,Z2,.3,.02,'brass',28); cyl(82.1,39.9,Z2+.02,.04,.72,'brass',14); COLS.append([81.7,39.5,Z2,82.5,40.3,Z2+.78]); [ochair(82.1+1.0*math.cos(q),39.9+1.0*math.sin(q),Z2,math.degrees(q)-90) for q in (0.2,2.3,4.3)]
[box(81.9+u*.05,39.7+v*.05,Z2+.782,81.95+u*.05,39.75+v*.05,Z2+.786,('black','cream')[(u+v)%2]) for u in range(8) for v in range(8)]
PROBES+=[[74,94,0,11.8,23.8,5.2],[85,94,0,9.8,3.8,4],[85,87,0,9.8,9.8,3.6],[110,94,0,39.8,23.8,9.5],[146,89,0,23.8,13.8,9.6],[66.7,49,0,8.7,13.7,4.2],[84.1,50,0,11.4,11.7,4.2],[96,50,0,11.7,11.7,4.2],[107,50,0,9.7,11.7,4.2],[118,50,0,11.7,11.7,4.2],[67.8,41.8,6,13.4,11.4,3.8],[81.3,38,6,13,9.7,3.2],[76.4,55,12,3,9.7,3.3],[76.4,51.5,6,3,17,3.0],[120,60,-.2,79.8,8,5.9]]

# ================================================================ проба 6: запад — зал 5, галерея 5.1/5.2, 7.1, 7.7, директор 7.18, консультанты 7.19
TDS=__import__("json").load(open("/home/claude/css3d/steps.json"))
G='c10'; box(26,64,Z2-.3,30,76.15,Z2-.012,'concrete',solid=True); box(26,64,Z2-.012,30,76.15,Z2,'carpet',solid=True); ceil_ac(26,64.15,30,75.85,Z2+3.0)
wall('y',26,64.15,75.85,Z2,Z2+3.3,'concrete','cream',skpos='walnut'); wall('y',30,64.15,75.85,Z2,Z2+3.3,'cream','concrete',skneg='walnut'); lining('x',64,26.15,29.85,Z2,3.0,'cream',1,[(27.4,28.6,Z2+2.15)]); lining('x',76,26.15,29.85,Z2,3.0,'cream',-1,[(27.4,28.6,Z2+2.15)])
frame('x',64,27.4,28.6,Z2,Z2+2.15,'walnut'); door('c10a','x',64,27.4,28.6,Z2,2.15,'wood',1,'a',txt='1.2 Галерея наблюдения'); sign(29.0,63.84,Z2+1.5,.34,.2,0,'r12'); [lampdisc(28,y,Z2+3.0,.34,.9,6) for y in (67,73)]; [box(x,64.4,Z2+.95,x+.03,75.6,Z2+1.0,'brass',.003) for x in (26.15,29.82)]
G='k2'; sign(38,60.17,Z2+1.75,3.4,1.1,180,'emblem',.35); box(36.2,60.15,Z2+1.05,39.8,60.165,Z2+2.45,'walnut',.004); exitsign(76.0,60.2,0,0) if False else None; ext(33.0,63.72,Z2); ext(52.2,60.28,Z2); camera(20.4,63.6,Z2+3.0,-120)
G='k1'; ext(56.8,63.72,Z1); camera(14.4,63.6,Z1+3.0,-120)
for x,k_ in ((26.2,'vis1'),(33,'vis2'),(41,'timeline'),(49.0,'alps')): w_=4.0 if k_ in('timeline','alps') else 3.0; h_=w_*{'timeline':1.7/4.6,'alps':1.7/5.6}.get(k_,1.85/3.3); sign(x,60.18,Z1+2.02,w_*.86,h_*.86,180,k_,.2); box(x-w_*.43-.05,60.15,Z1+2.02-h_*.43-.05,x+w_*.43+.05,60.17,Z1+2.02+h_*.43+.05,'oak',.004)
exec(open('zal15.py').read())
exec(open('rooms10.py').read())
# ================================================================ посты, зоны
POSTS=[dict(p=[37.2,38.9,Z2+1.8],n='РУКОВОДИТЕЛЬ СМЕНЫ ЗАЛА'),dict(p=[66.5,69.0,Z1],n='ДИРЕКТОР КОМПЛЕКСА'),dict(p=[59.4,70.6,Z1],n='СЕКРЕТАРЬ ДИРЕКТОРА'),dict(p=[85,51.6,Z1],n='ПОСТ 1 · Дежурный вестибюля'),dict(p=[79.6,55.9,Z1],n='ПОСТ 2 · Досмотр'),dict(p=[83.6,53.6,Z2],n='ПОСТ 3 · Оператор камер'),dict(p=[83.9,56.2,Z2],n='ПОСТ 4 · Старший поста'),dict(p=[88.4,53.6,Z2],n='ПОСТ 5 · Оператор доступа'),dict(p=[79.25,58.9,Z2],n='НАЧАЛЬНИК СМЕНЫ ОХРАНЫ'),dict(p=[65.8,55.45,Z2],n='НАЧАЛЬНИК СМЕНЫ (7.2)'),dict(p=[102.25,65.75,Z1],n='ДЕЖУРНЫЕ СВЯЗИ (2)'),dict(p=[87.5,88.4,0],n='КРИООПЕРАТОРЫ (3)'),dict(p=[66.75,45.8,0],n='ДЕЖУРНЫЕ ИНЖЕНЕРЫ (3)'),dict(p=[107,48.0,0],n='ДЕЖУРНЫЕ КИБЕРБЕЗОПАСНОСТИ (3)'),dict(p=[43.0,87.6,0],n='ДЕЖУРНЫЙ ИНЖЕНЕР ЗАЛА'),dict(p=[33,61,0],n='ПОСТ 7 · Въезд в машинный зал'),dict(p=[81,61.2,0],n='ПОСТ 6 · Обход яруса −3')]
AREAS=[[24,32,Z2,52,60,'5 — Операционный зал'],[24,32,Z1,52,38,'5.1 — Галерея для посетителей'],[14,32,Z1,24,60,'5.2 — Фойе и коридор посетителей'],[56,48,Z1,71.2,60,'7.7 — Конференц-зал 1'],[56,64,Z1,62,74,'7.18 — Приёмная директора'],[62,64,Z1,72,74,'7.18 — Кабинет директора комплекса'],[40,64,Z1,56,74,'7.19 — Консультанты и посланники центров'],[52,48,Z2,61.6,60,'7.1 — Операторские по направлениям'],[26,64,Z2,30,76,'с10 — Проход к галерее наблюдения'],[78,50,Z1,90,60,'7.0 — Вестибюль у лифтов, проверка карт'],[74.7,50,Z1,78,60,'Лифтовой холл яруса −1'],[74.7,50,Z2,78,60,'Лифтовой холл яруса −2'],[74.7,50,0,78,56,'Лифтовой холл яруса −3'],[82,64,Z1,88,67.2,'Зона ожидания'],[82,64,Z2,88,67.2,'Буфет смены'],[82,64,0,88,67.2,'Стоянка электрокаров'],[80.5,60,Z1,89.5,64,'К1 — Коридор у вестибюля'],[14,60,Z1,100,64,'К1 — Коридор яруса −1'],[84.4,57.2,Z2,87.6,60,'7.3 — Шлюз поста охраны'],[78,57.2,Z2,84.3,60,'7.3 — Начальник смены охраны'],[78,48,Z2,94,60,'7.3 — Центральный пост охраны'],[90,48,Z1,104,60,'7.8 — Конференц-зал 2'],[92,64,Z1,106,74,'7.4 — Аппаратная связи'],[63.2,54.5,Z2,71.2,60,'7.2 — Кабинет начальника смены'],[63.2,48,Z2,71.2,54.3,'7.2а — Планёрка смены'],[94,48,Z2,110,60,'7.13 — Серверная охраны, архив камер'],[20,60,Z2,100,64,'К2 — Коридор яруса −2'],[76,64,0,80,70,'Л1 — Лестница (эвакуация)'],[-46,56,0,198,64,'0.1 — Магистральная галерея'],[68,82,0,80,106,'1.1 — Аналоговый отсек'],[80,92,0,90,96,'3.2 — Криогенная галерея'],[80,82,0,90,92,'3.3 — Криооператорская'],[90,82,0,130,106,'3 — Криостанция'],[134,82,0,158,96,'3.1 — Хранилище азота и гелия'],[104,64,0,110,82,'с4 — Проезд в криостанцию'],[80.3,64,0,81.7,82,'с12 — Выход из криооператорской'],[62.3,42,0,71.2,56,'12.1 — Технический отдел, инженерный зал'],[78.3,44,0,90,56,'12.2 — Лаборатории ремонта'],[90,44,0,102,56,'12.3 — Мастерская криотехники'],[102,44,0,112,56,'12.4 — Кибербезопасность'],[112,44,0,124,56,'12.5 — Разбор неисправностей'],[74.7,43,Z2,78,50,'6 — Научный совет, холл'],[61,36,Z2,74.7,47.7,'6.1 — Конференц-зал Научного совета'],[74.7,33,Z2,88,43,'6.2 — Комната отдыха совета'],[30,64,0,36,82,'с1 — Проезд в машинный зал'],[56.3,64,0,58.7,82,'с2 — Проход в машинный зал'],[20,82,0,68,106,'1 — Машинный зал ВОПР'],[20,76,Z2,68,82,'1.2 — Галерея наблюдения'],[58,64,Z2,62,76,'с11 — Проход к галерее наблюдения']]

exec(open('new8.py').read())
exec(open('zh15.py').read())
import re; exec(open('k1_10.py').read())
exec(open('fond14.py').read())
exec(open('doch14.py').read())
exec(open('yar15.py').read())
exec(open('vent16.py').read())
exec(open('gaz18.py').read())
exec(open('voda21.py').read())
exec(open('shaht22.py').read())
exec(open('ohr23.py').read())
exec(open('vent17.py').read())
exec(open('vent18.py').read())
exec(open('elek26.py').read())
exec(open('col20.py').read())
exec(open('ukaz25w.py').read())
# ================================================================ экспорт
for (g_,m,s),b in BK.items():
    dyn=g_.startswith(('DOOR_','CAR','LAND_'))
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5) if False else None
    me=bpy.data.meshes.new(f'{g_}__{m}'); b.to_mesh(me); b.free(); mt=bpy.data.materials.get(m) or bpy.data.materials.new(m); me.materials.append(mt)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38))
    o=bpy.data.objects.new(f'{g_}__{m}'+('-col' if s and not dyn else ''),me); bpy.context.scene.collection.objects.link(o)
import pickle; pickle.dump(PRIM,open('prim_world.pkl','wb'))
bpy.ops.export_scene.gltf(filepath='raw/world.glb',export_format='GLB',export_apply=False,export_yup=True,export_texcoords=False,export_materials='EXPORT')
json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,signs=SIGNS,posts=POSTS,areas=AREAS,ramps=RAMPS,xramps=[XRAMP]+XR16,xwalls=XWALL,chairs=CHAIRS,lifts=LIFTS,stops=STOPS,probes=PROBES),open('godot/world.json','w'),ensure_ascii=False)
tri=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects); print('объектов',len(bpy.data.objects),'треугольников',tri,'светильников',len(LIGHTS),'дверей',len(DOORS),'табличек',len(SIGNS)); print(sorted({s['key'] for s in SIGNS})); print(sorted({k[1] for k in BK}))
