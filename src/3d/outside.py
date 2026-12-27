# Внешняя часть: тоннель к порталу, гора, дороги, центр посетителей, здание Научного совета, машина
src=open('build.py').read(); exec(src[:src.index("# ---------- шахты лифтов и лестница")])
import re, numpy as np
from scipy.spatial import cKDTree
def grab(name,end="\ndef |\n[A-Za-z#(\\[]"):             # взять функцию из build.py
    i=src.index("def "+name+"("); m=re.search(r"\n(?=[^ \n])",src[i:]); return src[i:i+m.start()+1]
XL=74.7; LY=(51.45,54.35); OY=64.0; ZT=108.0
for f in ('landing','seat','plant','ochair','desk','shotvault','bolts','rack','console','lab_table'): exec(grab(f),globals())
exec(grab('showcase'),globals()); exec(grab('group'),globals())

import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import tsns11 as TP, pickle
import land9 as L9
STAIRS=json.load(open('stairs.json')); R=np.random.default_rng(77); GR=.003; PXM=-662.0; ZY=-1.95; DXP=PXM+600.0; DZP=4.2
from scipy.interpolate import RegularGridInterpolator
Z0=TP.Z0
def fb(x,y,s,octv,seed): return np.zeros_like(x)
def natural(x,y): return TP._H(*TP.world(x,y))-Z0
PL=[(L9.VC[0]-17,L9.VC[1]-15,L9.VC[0]+17,L9.VC[1]+12,L9.VC[2]-.12,5.0),(-698.6,74.6,-663.2,92.8,L9.GH[2]-.12,3.0),(-703.4,30.2,-676.8,46,ZY-.12,1.2),(280,-45,300,-25,109.4,9.0),(147,18,177,48,106.55,8.0),(171.5,4.5,178.5,15.5,106.7,5.0),(189.5,4.5,196.5,15.5,106.7,5.0),(31,114,39,122,117.7,4.0),(-745,80,-722,101,-3.80,4.0),(-703,45.5,-662,74.5,ZY-.05,1.0),(60,24,111,88,ZT-.15,16.0)]
_zc=float(L9.roads(np.array([4.]),np.array([70.5]),natural(np.array([4.]),np.array([70.5])))[0]); PL+=[(-804,115.5,-744,153.5,L9.VC[2]-.12,5.0),(-748,115.5,-742.5,126,L9.VC[2]-.12,5.0),(-1.0,75.6,9.5,81.8,_zc,2.0)]
KIO=[]                                                                             # домики над лестницами: ровное место перед дверью
for x0,y0,x1,y1,top,no,yf,d in STAIRS:
    if no!='Л1': f=yf-d*5.5; PL.append((x0-1.2,min(f,yf+d*7),x1+1.2,max(f,yf+d*7),top-.05,7.0)); KIO.append((x0,yf,d,top,no))
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
from scipy.interpolate import RBFInterpolator
from shapely.geometry import Polygon as _P5, Point as _T5
from shapely import contains_xy as _cxy, points as _pts, distance as _dst
from scipy.ndimage import gaussian_filter1d as _g1
Z5=_P5(L9.FC21).buffer(5,join_style=1); _r=Z5.exterior; _n5=int(_r.length/5); _b=np.array([_r.interpolate(i*_r.length/_n5).coords[0][:2] for i in range(_n5)]); _bz=_g1(natural(_b[:,0],_b[:,1]),3,mode='wrap')
_c=[np.c_[_b,_bz,np.zeros(_n5)]]
for x0,y0,x1,y1,z,b in PL:                                  # площадки зданий, лестниц, вертолётов
    if _P5([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]).intersects(Z5): X_,Y_=np.meshgrid(np.linspace(x0-1.5,x1+1.5,max(3,int((x1-x0)/6)+2)),np.linspace(y0-1.5,y1+1.5,max(3,int((y1-y0)/6)+2))); _c.append(np.c_[X_.ravel(),Y_.ravel(),np.full(X_.size,z),np.zeros(X_.size)])
for q_,hw_,cl_,pv_ in L9.RD:                                 # дороги: ось и обочины
    m_=_cxy(Z5,q_[:,0],q_[:,1]); q5=q_[m_][::4]
    if len(q5)>2 and cl_ in('css','path'): t5=np.gradient(q5[:,:2],axis=0); t5/=np.linalg.norm(t5,axis=1)[:,None]+1e-9; n5=np.c_[-t5[:,1],t5[:,0]]; _c+=[np.c_[q5[:,:2]+n5*o_,q5[:,2],np.zeros(len(q5))] for o_ in (0,hw_+2,-hw_-2)]
_c=np.vstack(_c); _,_u=np.unique(_c[:,:2].round(0),axis=0,return_index=True); _c=_c[_u]; _rb=RBFInterpolator(_c[:,:2],_c[:,2],kernel='thin_plate_spline',smoothing=6.0,neighbors=90); print('планировка: опорных точек',len(_c))
_gx,_gy=np.arange(-40,226,2.0),np.arange(-14,118,2.0); _GX,_GY=np.meshgrid(_gx,_gy); _GZ=_rb(np.c_[_GX.ravel(),_GY.ravel()]).reshape(_GX.shape); _GN=natural(_GX,_GY); _d5=np.where(_cxy(Z5,_GX.ravel(),_GY.ravel()),0,_dst(Z5,_pts(np.c_[_GX.ravel(),_GY.ravel()]))).reshape(_GX.shape); _w5=np.clip(1-_d5/9.0,0,1); _w5=_w5*_w5*(3-2*_w5)
print('бугры срезаны: в среднем %.2f м, больше всего %.1f м'%(np.abs(_GZ-_GN)[_d5==0].mean(),np.abs(_GZ-_GN)[_d5==0].max())); _gi=RegularGridInterpolator((_gy,_gx),(_GZ-_GN)*_w5,bounds_error=False,fill_value=0)
def graded(x,y): x=np.asarray(x,float); y=np.asarray(y,float); return natural(x,y)+_gi(np.c_[y.ravel(),x.ravel()]).reshape(x.shape)
_rp=[]
for q_,hw_,cl_,pv_ in L9.RD:
    if cl_=='2m': continue
    d_=np.r_[0,np.cumsum(np.hypot(*np.diff(q_[:,:2],axis=0).T))]; t_=np.arange(0,d_[-1]+.2,.4); _rp.append(np.c_[[np.interp(t_,d_,q_[:,k]) for k in range(3)]].T); _rp[-1]=np.c_[_rp[-1],np.full(len(t_),hw_)]
RP25=np.vstack(_rp); KD25=L9.cKDTree(RP25[:,:2])
def height(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); h=L9.roads(x,y,graded(x,y))
    for x0,y0,x1,y1,z,b in PL:
        dx=np.maximum(np.maximum(x0-x,x-x1),0); dy=np.maximum(np.maximum(y0-y,y-y1),0); e=np.hypot(dx,dy); w=sm(e/b)
        if x0==-703: w=np.where((x>x1)|(y<y0)|(y>y1),1,w)
        h=z*(1-w)+h*w
    q=np.c_[x.ravel(),y.ravel()]; H=np.array(h,float).ravel(); d,i=KD25.query(q); inp=np.zeros(len(q),bool)
    for x0,y0,x1,y1,z,b in PL: inp|=(q[:,0]>=x0-.1)&(q[:,0]<=x1+.1)&(q[:,1]>=y0-.1)&(q[:,1]<=y1+.1)
    e=d-RP25[i,3]; m=(e<2.6)&~inp; H[m]=np.minimum(H[m],RP25[i[m],2]-.10+np.maximum(e[m]-1.5,0)*.5)      # земля нигде не выше полотна
    return H.reshape(np.shape(h))
G='TERR'; KR=[(q[0]-.3,q[1]-.3,q[2]+.3,q[3]+.3) for q in STAIRS if q[5]!='Л1']+[(70.9,33.9,100.1,78.1),(-662.0,50.5,-641.0,69.5)]; mrg=lambda g,E: np.array(sorted([v for v in g if min(abs(v-e) for e in E)>.35]+sorted(set(E)))); xs=mrg(np.arange(-900,561,2.0),[v for q in KR for v in (q[0],q[2])]+[-703.,-702.95]); ys=mrg(np.arange(-330,471,2.0),[v for q in KR for v in (q[1],q[3])]+[45.45,45.5,74.5,74.55]); X,Y=np.meshgrid(xs,ys); Zt=height(X,Y); HI=RegularGridInterpolator((ys,xs),Zt,bounds_error=False,fill_value=0)
def grid(xs,ys,Z,name,col,drop=None):
    ny,nx=Z.shape; X,Y=np.meshgrid(xs,ys); v=np.c_[X.ravel(),Y.ravel(),Z.ravel()]; i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel(); f=np.c_[i,i+1,i+nx+1,i+nx]
    if drop is not None: f=f[~drop(v[f].mean(1),v[f])]
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); m=bpy.data.materials.get('terrain') or bpy.data.materials.new('terrain'); me.materials.append(m); o=bpy.data.objects.new(name+('-col' if col else ''),me); bpy.context.scene.collection.objects.link(o)

def hole(c,vf): return np.any([(c[:,0]>q[0])&(c[:,0]<q[2])&(c[:,1]>q[1])&(c[:,1]<q[3]) for q in KR],axis=0)
grid(xs,ys,Zt,'TERR__near',True,hole)
mx9,my9=np.arange(-1700,1361,10.0),np.arange(-1130,1271,10.0); MX,MY=np.meshgrid(mx9,my9); MZ=natural(MX,MY); inn=(MX>-895)&(MX<555)&(MY>-325)&(MY<465); MZ=np.where(inn,MZ-60,MZ); MZ=np.where((MX<-895)|(MX>555)|(MY<-325)|(MY>465),MZ-.0,MZ)
def midhole(c,vf): return (c[:,0]>-890)&(c[:,0]<550)&(c[:,1]>-320)&(c[:,1]<460)
grid(mx9,my9,MZ,'TERR__mid',False,midhole)
fx=np.arange(-3300,3301,25.0); FX,FY=np.meshgrid(fx,fx); FZ=natural(FX,FY)-1.0
def farhole(c,vf): return (c[:,0]>-1685)&(c[:,0]<1345)&(c[:,1]>-1115)&(c[:,1]<1255)|(vf[:,:,2]<-700).any(1)
grid(fx,fx,FZ,'TERR__far',False,farhole)
# ---------- дороги
def strip(q,off0,off1,dz0,dz1,mat,solid=False,G_='ROADS'):
    global G; g0=G; G=G_; t=np.gradient(q[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; n=np.c_[-t[:,1],t[:,0]]; b=bmesh.new(); A=[b.verts.new((p[0]+m[0]*off0,p[1]+m[1]*off0,p[2]+dz0)) for p,m in zip(q,n)]; B=[b.verts.new((p[0]+m[0]*off1,p[1]+m[1]*off1,p[2]+dz1)) for p,m in zip(q,n)]
    for i in range(len(q)-1): b.faces.new((A[i+1],A[i],B[i],B[i+1]))
    b.normal_update(); b.faces.ensure_lookup_table()
    if b.faces[0].normal.z<0: bmesh.ops.reverse_faces(b,faces=b.faces)
    _add(b,mat,solid); G=g0
ROADQ=[]
KQ=[(x0-1.6,min(yf-d*5.6,yf+d*6.8),x0+5.6,max(yf-d*5.6,yf+d*6.8)) for x0,yf,d,top,no in KIO]; RD10=[]
for q_,hw_,cl_,pv_ in L9.RD:
    b_=np.array([any(k[0]-hw_<p[0]<k[2]+hw_ and k[1]-hw_<p[1]<k[3]+hw_ for k in KQ) for p in q_]); b_|=(L9._ck.query(q_[:,:2])[0]<3.2+hw_*.5) if cl_=='2m' else False; i_=0
    if b_.any(): print('дорога обрезана у лестницы',cl_,int(b_.sum()))
    for j_ in list(np.where(b_)[0])+[len(q_)]:
        if j_-i_>2: RD10.append((q_[i_:j_],hw_,cl_,pv_))
        i_=j_+1
for k9,(q,hw,cl,pv) in enumerate(RD10):
    q=q.copy(); ok=~np.array([any(a[0]-.2<p[0]<a[2]+.2 and a[1]-.2<p[1]<a[3]+.2 for a in ((-702.8,45,-640,75),(61,25,110,87))) for p in q]); q=q[ok]
    if len(q)<3: continue
    e9=.002*(k9%7); ROADQ.append((q,hw,cl,pv))
    if cl=='2m' and pv=='n':
        for s_ in (-1,1): strip(q,s_*.65-.42,s_*.65+.42,.05+e9,.05+e9,'gravel')
    elif cl=='2m': strip(q,-hw,hw,.03+e9,.03+e9,'asphalt',True)
    else:
        z9={'3m':.035,'4m':.04,'6m':.05,'8m':.055,'css':.06}.get(cl,.05)+e9; strip(q,-hw,hw,z9,z9,'asphalt',True); [strip(q,s_*hw,s_*(hw+.55),z9-.01,-.10,'gravel',True) for s_ in (-1,1)]
        if hw>2.0: [strip(q,s_*(hw-.22)-.05,s_*(hw-.22)+.05,z9+.012,z9+.012,'white') for s_ in (-1,1)]
        if hw>2.6: [strip(q[i:i+3],-.05,.05,z9+.012,z9+.012,'white') for i in range(0,len(q)-3,6)]
        if cl in('3m','4m','6m','css') and len(q)>30:                       # полосатые столбики у дороги, как в Швейцарии
            t9=np.gradient(q[:,:2],axis=0); t9/=np.linalg.norm(t9,axis=1)[:,None]; G='ROADS'
            for i in range(10,len(q)-8,22):
                for s_ in (-1,1): x,y=q[i,0]-t9[i,1]*s_*(hw+.8),q[i,1]+t9[i,0]*s_*(hw+.8); z=q[i,2]; (math.hypot(x,y-75.7)<5 or math.hypot(x+700,y-60)<9) or [box(x-.05,y-.05,z-.3,x+.05,y+.05,z+.95,'white',.01), box(x-.052,y-.052,z+.62,x+.052,y+.052,z+.82,'black')]
G='SECT'; bx=np.arange(-722,346,6.0); hz=HI(np.c_[np.full_like(bx,112.0),bx]); b=bmesh.new(); lo=[b.verts.new((x,112,-40)) for x in bx]; hi=[b.verts.new((x,112,z)) for x,z in zip(bx,hz)]
for i in range(len(bx)-1): b.faces.new((lo[i],lo[i+1],hi[i+1],hi[i]))
_add(b,'section',False)
# ---------- настоящие дома: swissBUILDINGS3D
BL=pickle.load(open('/home/claude/tsns/geo/bld/b.pkl','rb')); c_,s_=TP._c,TP._s; NB=0
def plan(P): e=P[:,0]-TP.OE; n=P[:,1]-TP.ON; return np.c_[e*c_+n*s_,-e*s_+n*c_,P[:,2]-Z0]
from shapely.geometry import Polygon as SP_, box as sb_; from shapely.ops import unary_union as uu_
import mapbox_earcut as ec9
def facet(o9,u9,g,mat,off,n9,near):
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.02: continue
        r=[np.array(q.coords)[:-1] for q in (p.exterior,*p.interiors)]; v=np.concatenate(r); e=ec9.triangulate_float64(v,np.cumsum([len(q) for q in r]).astype('u4')).reshape(-1,3); b=bmesh.new(); V=[b.verts.new(tuple(o9+u9*a+np.array([0,0,1.])*c+n9*off)) for a,c in v]
        for t in e:
            P=np.array([V[i].co for i in t]); f=t if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),n9)>0 else t[::-1]; b.faces.new([V[i] for i in f])
        _add(b,mat,near)
NW9=0
for iq,q in enumerate(BL['Wall']):
    A=[plan(t) for t in q['t'] if len(t)>2]; m=np.vstack(A); c9=m.mean(0)
    if abs(c9[0]-187)<4 and abs(c9[1]-107)<4: continue          # сарай выкуплен и снесён
    near=-880<c9[0]<540 and -310<c9[1]<450; G='HSE%d'%(int((c9[0]+4000)//160)*100+int((c9[1]+4000)//160)); pl9={}
    ctr=c9[:2]
    for t in A:
        n=np.cross(t[1]-t[0],t[2]-t[0]); l=np.linalg.norm(n)
        if l<1e-6 or abs(n[2]/l)>.2: continue
        n/=l; n[2]=0; n/=np.linalg.norm(n)
        if np.dot(n[:2],t.mean(0)[:2]-ctr)<0: n=-n
        pl9.setdefault((round(math.atan2(n[1],n[0]),1),round(float(np.dot(n[:2],t[0,:2]-ctr)),1)),[]).append((t,n))
    bz=m[:,2].min(); gz=[float(v) for v in natural(m[:,0],m[:,1])]; g0=min(gz) if near else bz; area=0
    st=['housew','houset','houseb'][iq%3]
    for L_ in pl9.values():
        n9=L_[0][1]; u9=np.array([-n9[1],n9[0],0.]); o9=np.array([*L_[0][0][0][:2],0.]); poly_=uu_([p for p in (SP_([(float(np.dot(p[:2]-o9[:2],u9[:2])),p[2]) for p in t]).buffer(0) for t,_ in L_) if p.area>.01])
        if poly_.is_empty: continue
        a0_,z0_,a1_,z1_=poly_.bounds; base=max(z0_,g0); big=z1_-base>4.2 and a1_-a0_>3
        cutz=base+2.5 if big else z0_+.6; low=poly_.intersection(sb_(-1e3,-1e4,1e3,cutz)); up=poly_.difference(sb_(-1e3,-1e4,1e3,cutz)); W9=[]
        z=base+.95
        while z+1.15<z1_ and a1_-a0_>2.2:
            nn=max(1,int((a1_-a0_-1.0)/2.5)); 
            for i in range(nn):
                u=a0_+(i+.5)*(a1_-a0_)/nn; w=.5 if big else .4; r=sb_(u-w,z,u+w,z+1.15)
                if poly_.buffer(-.35).contains(r) and z>g0+.4: W9.append((u,z,w))
            z+=2.6
        if len(m)<60 and a1_-a0_<5 and not big: W9=W9[:1]
        facet(o9,u9,low,'housep' if big else 'houses',0,n9,near); facet(o9,u9,up,st,.0,n9,near)
        for u,z,w in W9:
            NW9+=1; facet(o9,u9,sb_(u-w-.08,z-.08,u+w+.08,z+1.23),'white',.03,n9,False); [facet(o9,u9,sb_(u+s_-w/2+.03,z,u+s_+w/2-.03,z+1.15),'winglass',.045,n9,False) for s_ in (-w/2,w/2)]
            if big: [facet(o9,u9,sb_(u+s_*(w+.30)-.21,z-.04,u+s_*(w+.30)+.21,z+1.19),('greenstripe','pipered','bark')[iq%3],.05,n9,False) for s_ in (-1,1)]
for iq,q in enumerate(BL['Roof']):
    A=[plan(t) for t in q['t'] if len(t)>2]; m=np.vstack(A); c9=m.mean(0)
    if abs(c9[0]-187)<4 and abs(c9[1]-107)<4: continue          # сарай выкуплен и снесён
    near=-880<c9[0]<540 and -310<c9[1]<450; G='HSE%d'%(int((c9[0]+4000)//160)*100+int((c9[1]+4000)//160)); b=bmesh.new()
    for t in A:
        t=t.copy(); d=t[:,:2]-c9[:2]; l=np.linalg.norm(d,axis=1)[:,None]+1e-6
        for T_,dz in ((t,0.),(t[::-1],-.0)):
            try: b.faces.new([b.verts.new((p[0],p[1],p[2]+dz)) for p in T_])
            except ValueError: pass
    _add(b,('houser','houser2')[iq%2],near)
print('домов',len(BL['Wall']),'окон',NW9)
# портал: защитная галерея 16 м и оголовок
G='portal'; px=-600.0; zp=-6.0; zy=-6.15; XF.append(Matrix.Translation((DXP,0,DZP))); LG0=len(LIGHTS)
for y0,y1 in ((55.2,56.0),(64.0,64.8)): box(px,y0,zy-.6,-583.5,y1,2.6,'concrete',solid=True)
box(px,55.2,1.0,-583.5,64.8,2.6,'concrete',solid=True); box(px,55.2,zy-.6,-583.5,64.8,zy-.16,'concrete',solid=True); box(px-.2,56,zy-.16,-583.5,64,zy-.0,'asphalt',solid=True)
box(px-1.2,50.5,zy-.6,px,56.0,4.4,'concrete',.05,solid=True); box(px-1.2,64.0,zy-.6,px,69.5,4.4,'concrete',.05,solid=True); box(px-1.2,56.0,-.9,px,64.0,4.4,'concrete',.05,solid=True); box(px-1.9,50.2,4.4,px+.6,69.8,4.9,'concrete',.05,solid=True)
for y in (50.2,69.2): box(px-.6,y,zy-1.5,px+21,y+.6,4.4,'concrete',.03,solid=True); box(px-.6,y-.1,4.4,px+21.1,y+.7,4.6,'concrete',.02,solid=True)
XF.append(Matrix.Identity(4)); px=PXM
bx_=np.arange(px-.1,px+26.1,1.3); by_=np.linspace(50.7,69.3,15); BX,BY=np.meshgrid(bx_,by_); BZ=HI(np.c_[BY.ravel(),BX.ravel()]).reshape(BX.shape); BZ=np.maximum(BZ+.06,3.5+DZP+.25*np.sin(BX*.7)*np.sin(BY*.5)-np.clip(BX-(px+20),0,9)*1.2); grid(bx_,by_,BZ,'TERR__berm',True); XF.pop(); px=-600.0; G='portal'
BZP=(by_.copy(),bx_.copy(),BZ.copy())
for i_ in range(40):
    q0,q1=math.pi*i_/40,math.pi*(i_+1)/40; Q=[(60-4.05*math.cos(q),-6.0+3.36+2.02*math.sin(q)) for q in (q0,q1)]
    for xx in (-583.52,-583.95): f=[(xx,Q[0][0],Q[0][1]),(xx,Q[1][0],Q[1][1]),(xx,Q[1][0],1.15),(xx,Q[0][0],1.15)]; poly(f,'concrete'); poly(f[::-1],'concrete')
for k in range(7): x=px+1.6+k*2.2; lamptube(x,60,1.0,1.4,'y',1.6,9,'neutral',False)
sign(px-1.23,60,2.7,8.6,2.75,270,'emblem',.4); sign(px-1.23,60,.05,7.4,.5,270,'portal',.6); [box(px-1.35,y-.12,-1.6,px-1.2,y+.12,-1.0,'glow_warm') for y in (55.2,64.8)]; [light(px-2.4,y,-1.6,2.2,9,'warm',False,far=1) for y in (55.2,64.8)]
XF.pop(); px=PXM; zy=ZY
GATES=[dict(id='gw',p=[-45.74,60,2.18],s=[.22,5.3,4.68],mv=[0,0,4.72],r=11,grp='GATE_gw'),dict(id='gp',p=[px+.9,60,-3.55+DZP],s=[.24,8.0,5.2],mv=[0,0,5.1],r=15,grp='GATE_gp'),dict(id='bar',p=[-700.05,60.0,ZY+1.0],s=[.12,9.6,.12],hl=4.7,mv=[0,0,0],rot=78,r=11,grp='GATE_bar')]
def gatemesh(g,w,h,nx_):
    global G; G=g; box(-.10,-w/2,-h/2,.10,w/2,h/2,'armor',.01)
    for s_ in (-1,1):
        for k in range(5): z=-h/2+.3+k*(h-.6)/4; box(s_*.10,-w/2+.05,z-.06,s_*.17,w/2-.05,z+.06,'armor',.012)
        for k in range(nx_): y=-w/2+.1+k*(w-.2)/(nx_-1); box(s_*.10,y-.06,-h/2+.03,s_*.18,y+.06,h/2-.05,'armor',.012)
        [box(s_*.182,-w/2+.05+q*.4,-h/2+.02,s_*.184,-w/2+.25+q*.4,-h/2+.28,'yellow') for q in range(int(w/.4))]
gatemesh('GATE_gw',5.3,4.68,5); gatemesh('GATE_gp',8.0,5.2,7)
G='GATE_bar'; [box(-.05,k*1.0-4.8,-.06,.05,min(k*1.0-3.8,4.8),.06,'red' if k%2 else 'white') for k in range(10)]
exec(open('furn9.py').read().split('# ---------------------------------------------------------------- ярус −1')[0])

G='yard'; zy=ZY; XR=[]; box(-702.8,45.5,zy-1.4,PXM-.1,74.5,zy,'asphalt',solid=True)
for y,s_ in ((45.5,-1),(74.5,1)):                                # подпорные стены по высоте склона
    for k in range(14):
        x0=-703+k*41/14; x1=x0+41/14
        if s_<0 and x1<-677.5 or s_>0 and -680.5<(x0+x1)/2<-667: continue      # здесь дом охладителей и въезд к гаражу
        h=max(float(natural(np.array([u]),np.array([y+s_*v]))[0]) for u in (x0,(x0+x1)/2,x1) for v in (.4,1.5)); t=max(zy+.9,h+.55); box(x0,min(y,y+s_*.45),zy-1.6,x1,max(y,y+s_*.45),t,'concrete',.02,solid=True); box(x0-.02,min(y-s_*.05,y+s_*.5),t,x1+.02,max(y-s_*.05,y+s_*.5),t+.12,'concrete',.02,solid=True)
for y0,y1 in ((45.05,50.55),(69.45,74.95)):
    h=max(float(natural(np.array([u]),np.array([v]))[0]) for u in (-662,-661) for v in np.linspace(y0,y1,5)); box(PXM-1.0,y0,zy-1.6,PXM,y1,max(h+.6,8.75),'concrete',.02,solid=True)
[box(-700+k*6,59.92,zy+.004,-697+k*6,60.08,zy+.012,'white') for k in range(6)]; [box(-698+k*3.0,69.4,zy+.004,-697.9+k*3.0,74.0,zy+.012,'white') for k in range(9)]
# забор, ворота со шлагбаумом и КПП
for y0,y1 in ((45.5,54.6),(65.4,74.5)):
    n=int((y1-y0)/2.2); [box(-702.94,y0+i*(y1-y0)/n-.04,zy-.3,-702.86,y0+i*(y1-y0)/n+.04,zy+2.3,'steelpaint') for i in range(n+1)]; [box(-702.92,y0,zy+z_,-702.88,y1,zy+z_+.04,'steelpaint') for z_ in (.15,1.2,2.2)]; [box(-702.905,y0+i*.12,zy+.15,-702.895,y0+i*.12+.012,zy+2.2,'steelpaint') for i in range(int((y1-y0)/.12))]; box(-702.93,y0,zy,-702.87,y1,zy+2.2,'glass',solid=True)
G='kpp'; kx0,kx1,ky0,ky1=-701.6,-696.6,50.6,53.8
wall('x',ky0,kx0,kx1,zy,zy+2.8,'concrete','cream',[(-700.7,-697.5,zy+2.2,zy+1.0)]); wall('x',ky1,kx0,kx1,zy,zy+2.8,'cream','concrete',[(-701.1,-698.9,zy+2.2,zy+1.0),(-698.3,-697.2,zy+2.1)]); wall('y',kx0,ky0,ky1,zy,zy+2.8,'concrete','cream',[(51.1,53.3,zy+2.2,zy+1.0)]); wall('y',kx1,ky0,ky1,zy,zy+2.8,'cream','concrete',[(51.1,53.3,zy+2.2,zy+1.0)])
box(kx0-.8,ky0-.8,zy+2.8,kx1+.8,ky1+1.4,zy+3.05,'concrete',.03,solid=True); [box(*q,'glass',solid=True) for q in ((-700.7,ky0-.01,zy+1,-697.5,ky0+.01,zy+2.2),(-701.1,ky1-.01,zy+1,-698.9,ky1+.01,zy+2.2),(kx0-.01,51.1,zy+1,kx0+.01,53.3,zy+2.2),(kx1-.01,51.1,zy+1,kx1+.01,53.3,zy+2.2))]
box(-701.3,53.05,zy,-698.8,53.6,zy+.85,'walnut',.01); [ (box(-700.9+i*.75,53.3,zy+.9,-700.4+i*.75,53.34,zy+1.2,'black'),sign(-700.65+i*.75,53.29,zy+1.05,.46,.27,0,('scr_cam','scr_card')[i],1.0)) for i in (0,1)]; ochair(-700.2,52.3,zy,180); shelf(-697.2,50.76,zy,180,.9,1.9); lampdisc(-699,52.2,zy+2.8,.3,.9,5); sign(-699,ky1+1.42,zy+2.92,3.2,.2,180,'kpp',.4); sign(kx0-.82,52.2,zy+2.92,3.2,.2,270,'kpp',.4); frame('x',ky1,-698.3,-697.2,zy,zy+2.1,'steelpaint'); door('kpp','x',ky1,-698.3,-697.2,zy,2.1,'steel',1,'a',txt='КПП')
box(-700.3,54.75,zy-.3,-699.8,55.1,zy+1.15,'consgrey',.02,solid=True); box(-700.2,64.9,zy-.3,-699.8,65.2,zy+1.05,'consgrey',.02,solid=True)
def lamp_post(x,y,z,rot=0,h=6.0,rg=17):
    with at(x,y,z,rot): cyl(0,0,-.3,.09,h+.3,'steelpaint',14,r2=.06); rod((0,0,h),(1.3,0,h+.25),.04,'steelpaint',10); box(.9,-.14,h+.14,1.7,.14,h+.26,'darksteel',.02); box(.95,-.11,h+.125,1.65,.11,h+.14,'glow_warm'); col(-.12,-.12,0,.12,.12,3)
    c_,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot)); light(x+1.3*c_,y+1.3*s_,z+h-.1,2.6,rg,'warm',False,far=1)
for x,y,r_ in ((-672,46.6,90),(-672,73.4,-90),(-690,46.6,90),(-690,73.4,-90)): lamp_post(x,y,zy,r_)
# ---------- стеклянные стены
def glazing(ax,c,a,b,z0,z1,step=1.5,ops=()):
    n=max(1,int(round((b-a)/step))); w=(b-a)/n
    for i in range(n):
        p,q=a+i*w,a+(i+1)*w
        if any(p>=u-.01 and q<=v+.01 for u,v in ops): continue
        box(*((p,c-.01,z0+.08,q,c+.01,z1-.08) if ax=='x' else (c-.01,p,z0+.08,c+.01,q,z1-.08)),'glass',solid=True)
    for i in range(n+1): p=a+i*w; box(*((p-.035,c-.07,z0,p+.035,c+.07,z1) if ax=='x' else (c-.07,p-.035,z0,c+.07,p+.035,z1)),'darksteel',.004)
    for z in (z0,z1-.09): 
        seg=[(a,b)] if z>z0 or not ops else [(a,ops[0][0]),(ops[0][1],b)]
        for p,q in seg: box(*((p,c-.07,z,q,c+.07,z+.09) if ax=='x' else (c-.07,p,z,c+.07,q,z+.09)),'darksteel',.004)
def gdoor(id_,ax,c,a,b,z): m=(a+b)/2; door(id_+'a',ax,c,a,m,z,2.5,'glass',1,'a',auto=True,slide=True); door(id_+'b',ax,c,m,b,z,2.5,'glass',1,'b',auto=True,slide=True); box(*((a,c-.05,z+2.5,b,c+.05,z+2.62) if ax=='x' else (c-.05,a,z+2.5,c+.05,b,z+2.62)),'darksteel',.004,solid=True)
def larch(ax,c,a,b,z0,z1,s_):                           # обшивка рейкой снаружи
    box(*((a,c-s_*.006,z0,b,c+s_*.004,z1) if ax=='x' else (c-s_*.006,a,z0,c+s_*.004,b,z1)),'soil')
    n=int((b-a)/.16); [box(*((a+i*.16+.01,c,z0,a+i*.16+.14,c+s_*.035,z1) if ax=='x' else (c,a+i*.16+.01,z0,c+s_*.035,a+i*.16+.14,z1)),'larch') for i in range(n)]

G='plat'; z=ZT; H=3.8; bx0,bx1,by0,by1=71.0,100.0,34.0,78.0
for q in ((61,25,110,33.85),(61,78.15,110,87),(61,33.85,70.85,78.15),(100.15,33.85,110,78.15)): box(q[0],q[1],ZT-1.2,q[2],q[3],ZT-.15,'paving',solid=True)
for q in ((70.85,33.85,100.15,49.9),(70.85,56.0,100.15,64.0),(74.7,49.9,100.15,56.0),(70.85,70.0,100.15,78.15),(70.85,64,76.0,70),(80.0,64,100.15,70)): box(q[0],q[1],ZT-1.0,q[2],q[3],z-.012,'concrete',solid=True)
G='sov'
for q in ((71.3,49.75,74.55,49.95),(71.3,55.85,74.55,56.05),(71.2,49.75,71.4,56.05),(71.4,52.8,74.6,53.0)): box(q[0],q[1],z-.8,q[2],q[3],z+8.9,'concrete',solid=True)
wall('y',74.66,49.75,56.05,z,z+8.9,'concrete','concrete',[(cy-.72,cy+.72,z+2.25) for cy in LY],t=.2) if False else None
for zt_ in (z,z+4.8): wall('y',74.66,49.75,56.05,zt_,zt_+(4.8 if zt_==z else 4.1),'concrete','concrete',[(cy-.72,cy+.72,zt_+2.25) for cy in LY],t=.2); landing(zt_)
box(71.2,49.75,z+8.6,74.6,56.05,z+8.8,'concrete')
G='sov'; XF.append(Matrix.Translation((0,0,z))); ns10=dict(globals()); exec(open('sov10.py').read(),ns10); XF.pop(); G='plat'; AR10=ns10['AR10']
for x,y,r_ in ((108,36,180),(108,76,180),(63,36,0),(63,76,0),(86,27,90),(86,86,-90)): lamp_post(x,y,ZT-.15,r_)
RAMPS.append([78.6,32.4,ZT-.15,82.9,33.6,ZT]); poly([(78.6,32.4,ZT-.149),(82.9,32.4,ZT-.149),(82.9,33.6,ZT),(78.6,33.6,ZT)],'paving'); RAMPS.append([83,79.6,ZT-.15,85,78.1,ZT]); XR.append([100.1,43.6,ZT,101.4,46.4,ZT-.15]); None
AREAS_T=[[q[0],q[1],q[2]+ZT,q[3],q[4],q[5]] for q in AR10]
# ---------- домики над лестницами и оголовки шахт
for x0,yf,d,top,no in KIO:
    G='kio'+no; Yk=lambda v: yf+d*v
    def kb(a,u,z0,b_,v,z1,m,s=True): box(a,min(Yk(u),Yk(v)),z0,b_,max(Yk(u),Yk(v)),z1,m,.02,solid=s)
    for xx in (x0-.15,x0+4.15): kb(xx-.16,-.32,top-3,xx+.16,6.32,top+2.9,'concrete')
    kb(x0-.3,6.0,top-3,x0+4.3,6.33,top+2.9,'concrete'); kb(x0-.6,-1.6,top+2.9,x0+4.6,6.7,top+3.2,'concrete')
    c=yf-d*.16; wall('x',c,x0-.3,x0+4.3,top-.2,top+2.9,'concrete','concrete',[(x0+1.3,x0+2.7,top+2.2)]); kb(x0-.3,-5.4,top-1.5,x0+4.3,-.02,top-.02,'paving'); kb(x0+1.0,-.40,top-.3,x0+3.0,.5,top,'darksteel')
    frame('x',c,x0+1.3,x0+2.7,top,top+2.2,'steelpaint'); door('nt'+no,'x',c,x0+1.3,x0+2.7,top,2.2,'steel',-d,'a',txt=no+' — выход на поверхность' ); sign(x0+3.4,yf-d*.36,top+1.7,.7,.4,0 if d>0 else 180,'q'+no); lamptube(x0+2,Yk(3),top+2.9,1.1,'x',1.2,6,'cool',False); light(x0+2,Yk(-1.2),top+2.5,1.4,6,'warm',False,far=1); box(x0+1.7,min(Yk(-.36),Yk(-.5)),top+2.5,x0+2.3,max(Yk(-.36),Yk(-.5)),top+2.6,'glow_warm')
exec(open('heads17.py').read())
def auto(g):
    global G; G=g
    box(-.92,-2.2,.42,.92,2.2,.86,'carpaint',.09,seg=3); box(-.90,1.15,.80,.90,2.12,1.10,'carpaint',.08,seg=3); box(-.88,-2.16,.80,.88,1.2,1.02,'carpaint',.06,seg=3)
    for sx in (-1,1):
        for y,w,z0,z1,t in ((1.02,.07,1.0,1.74,-.28),(.05,.07,1.0,1.80,0),(-1.0,.08,1.0,1.80,0),(-2.05,.08,1.0,1.78,.08)): rod((sx*.86,y,z0),(sx*.80,y+t,z1),.04,'black',10)
    box(-.84,-2.02,1.76,.84,.80,1.86,'carpaint',.05,seg=3); poly([(-.80,1.02,1.08),(.80,1.02,1.08),(.76,.74,1.76),(-.76,.74,1.76)],'glass'); poly([(-.80,-2.06,1.06),(.80,-2.06,1.06),(.76,-1.98,1.76),(-.76,-1.98,1.76)],'glass')
    for sx in (-1,1):
        for y0,y1 in ((.12,.98),(-.94,-.02),(-1.98,-1.08)): poly([(sx*.87,y0,1.04),(sx*.87,y1,1.04),(sx*.80,y1-(.24 if y1>.9 else 0),1.74),(sx*.80,y0,1.74)],'glass')
        box(sx*.90,-.95,.98,sx*.94,-.75,1.01,'black'); box(sx*.90,.15,.98,sx*.94,.35,1.01,'black'); box(sx*.55,2.17,.84,sx*.86,2.22,1.00,'glow_neutral',.01); box(sx*.60,-2.22,.86,sx*.88,-2.18,1.0,'glow_red',.01); box(sx*.92,.86,1.06,sx*1.10,.98,1.22,'black',.03)
        for y in (1.42,-1.38): cyl(sx*.80-.14,y,.40,.47,.28,'black',36,'X')
    box(-.45,2.19,.60,.45,2.235,.78,'black',.01); sign(0,2.24,.69,.52,.115,180,'plate'); sign(0,-2.24,.70,.52,.115,0,'plate'); box(-.95,2.05,.36,.95,2.28,.52,'black',.04); box(-.95,-2.28,.36,.95,-2.05,.52,'black',.04)
    box(-.86,-2.0,.50,.86,1.1,.56,'black'); box(-.84,.70,.80,.84,1.08,1.12,'black',.05,seg=3); box(-.06,.665,.98,.30,.70,1.18,'black',.01); sign(.12,.662,1.08,.33,.18,0,'cardash',1.0)
    for sx in (-1,1): 
        for y in (.05,-.95): box(sx*.40-.24,y-.26,.56,sx*.40+.24,y+.24,.82,'chair',.06,seg=3); box(sx*.40-.23,y-.36,.78,sx*.40+.23,y-.24,1.38,'chair',.05,seg=3)
    tube([(-.40+.19*math.cos(t),.50+.06*math.sin(t),1.10+.18*math.sin(t)) for t in [k*math.pi/12 for k in range(25)]],.016,'black',10); rod((-.40,.50,1.10),(-.40,.72,1.0),.03,'black'); box(-.58,.485,1.085,-.22,.515,1.115,'black',.01)
    sign(-.945,-.50,.72,.9,.30,270,'carlogo'); sign(.945,-.50,.72,.9,.30,90,'carlogo')
def wheel(g):
    global G; G=g; cyl(-.12,0,0,.40,.24,'rubber',36,'X',bev=.04); [cyl(s_*.121-.004,0,0,.25,.01,'steel',28,'X') for s_ in (-1,1)]; [box(-.13,.05*math.cos(a)-.02+.13*math.cos(a),.13*math.sin(a)-.02,.13,.05*math.cos(a)+.02+.13*math.cos(a),.13*math.sin(a)+.02,'black') for a in [k*math.pi*2/5 for k in range(5)]]
exec(open('surf9.py').read())
exec(open('elek26o.py').read())
sg=len(SIGNS); auto('AUTO0'); CARSIGNS=SIGNS[sg:]; del SIGNS[sg:]; wheel('AUTOW')
zt=ZT-.15
for i,(x,y,z_,a) in enumerate(((-696.4,71.7,zy,0),(-693.4,71.7,zy,0),(-687.4,71.7,zy,0),(-690.4,71.7,zy,0),(66,45,zt,0),(66,48.2,zt,0) if False else (107.5,60,zt,0))):
    with at(x,y,z_,a): auto('parked'); [ (cyl(sx*.80-.12,yy,.40,.40,.24,'rubber',30,'X'),cyl(sx*.925-.005,yy,.40,.25,.01,'steel',24,'X')) for sx in (-1,1) for yy in (1.42,-1.38)]; col(-.95,-2.25,0,.95,2.25,1.8)
CARS=[[-30.5,58.45,-.15,90],[-688,64,zy,90],[66.0,56,zt,0]]
# ================================================================ участок тоннеля 30 м (повторяется 20 раз с уклоном 1 %)
G='TUN'; lg=len(LIGHTS); ns=len(SIGNS); T0,T1=-30.0,0.0
box(T0,56,-.6,T1,64,-.17,'concrete',solid=True); box(T0,57.0,-.17,T1,63.0,-.15,'asphalt',solid=True); [box(T0,y0,-.17,T1,y1,.0,'concrete',solid=True) for y0,y1 in ((56,57),(63,64))]; [box(T0,y,-.152,T1,y+.18,-.146,'gratem') for y in (57.05,62.77)]
for k in range(5): box(T0+1.5+k*6,59.94,-.15,T0+4.5+k*6,60.06,-.147,'white')
for y in (57.35,62.55): box(T0,y,-.15,T1,y+.1,-.147,'white')
wall('x',64.15,T0,T1,-.2,3.4,'concrete','concrete',t=.3); wall('x',55.85,T0,T1,-.2,3.4,'concrete','concrete',t=.3)
for k in range(10):
    x=T0+k*3; [box(x+.02,y,.06,x+2.98,y+s_*.06,1.66,'concrete',.018) for y,s_ in ((56,1),(64,-1))]; [box(x+.02,y,1.70,x+2.98,y+s_*.06,3.20,'concrete',.018) for y,s_ in ((56,1),(64,-1))]
for y,s_ in ((56.0,1),(64.0,-1)): box(T0,y-s_*.05,3.24,T1,y+s_*.16,3.46,'concrete',.02,solid=True)
VT=shotvault(T0-.05,T1+.05,60,3.95,2.2,3.42,130,44,.8,51); bolts(T0,T1,VT,6)
for k in range(5): x=T0+3+k*6; rod((x,60,4.92),(x,60,5.5),.006,'galv',6); box(x-.75,59.92,4.78,x+.75,60.08,4.86,'steelpaint',.008); box(x-.73,59.935,4.762,x+.73,60.065,4.782,'glow_neutral',.006)
for k in (0,2,4): light(T0+3+k*6,60,4.5,2.3,11,'neutral',False,far=1)
cyl(T0,56.35,2.9,.10,30,'pipered',20,'X'); [cyl(T0,63.75-q*.07,3.12,.022,30,('black','cable1','cable2')[q%3],8,'X') for q in range(5)]; [box(T0+1+k*3,63.4,3.06,T0+1.05+k*3,63.94,3.10,'galv') for k in range(10)]; [box(T0+1+k*3,56.06,2.76,T0+1.05+k*3,56.45,2.80,'galv') for k in range(10)]
[box(T0+k*10+5-.03,y,.5,T0+k*10+5+.03,y+s_*.03,.7,'glow_warm') for k in range(3) for y,s_ in ((56.06,1),(63.94,-1))]
sign(-15,56.07,1.9,.46,.2,180,'exit',1.4); with_=None
with at(-15,63.93,0): box(-.4,-.22,.8,.4,0,1.7,'pipered',.012); sign(0,-.23,1.35,.44,.3,0,'hydrant',.3)
polosa(T0,56.168,T1,56.168,3.34); polosa(T0,63.832,T1,63.832,3.34)
rod((T0,60.30,5.05),(T1,60.30,5.05),.011,'red',8); rod((T0,60.46,4.97),(T1,60.46,4.97),.016,'black',10); [box(x-.012,60.0,5.062,x+.012,60.49,5.072,'galv') for x in np.arange(T0+3,T1,6)]
for x in (T0+7.5,T0+22.5):
    with at(x,56.06,2.2,180): box(-.13,-.13,-.085,.13,0,.085,'creamtop',.012); box(-.11,-.134,-.065,.11,-.128,.065,'black')
knopka((-14.2,63.94,1.40,0,'TUN')); G='TUN'
TUNL=LIGHTS[lg:]; del LIGHTS[lg:]; TUNS=SIGNS[ns:]; del SIGNS[ns:]
# ================================================================ лес, камни, дома в долине (точки для MultiMesh)
D8='/home/claude/tsns/geo/bld/'; import rasterio
from scipy.ndimage import maximum_filter
T_=[]
for k in ('2660-1170','2660-1171','2661-1170','2661-1171'):
    r=rasterio.open(D8+k+'_dsm.tif'); a=r.read(1)[::2,::2]; n=a.shape[0]; e=r.bounds.left+(np.arange(n)+.5)*(1000/n); q=r.bounds.top-(np.arange(n)+.5)*(1000/n); E,N=np.meshgrid(e,q); h=a-TP._H(E.ravel(),N.ravel()).reshape(E.shape); pk=(maximum_filter(h,5)==h)&(h>5)&(h<42); T_.append(np.c_[E[pk],N[pk],h[pk]])
T_=np.vstack(T_); p=plan(np.c_[T_[:,0],T_[:,1],np.zeros(len(T_))]); T_=np.c_[p[:,0],p[:,1],T_[:,2]]; ok=(T_[:,0]>-1400)&(T_[:,0]<1200)&(T_[:,1]>-900)&(T_[:,1]<1000)
for x0,y0,x1,y1,z_,b_ in PL: ok&=~((T_[:,0]>x0-3)&(T_[:,0]<x1+3)&(T_[:,1]>y0-3)&(T_[:,1]<y1+3))
from shapely.geometry import Point; from shapely import contains_xy; from shapely.ops import unary_union; from shapely.geometry import Polygon
for q in BL['Floor']:
    m=np.vstack([plan(t) for t in q['t']]); x0,y0=m.min(0)[:2]-1.5; x1,y1=m.max(0)[:2]+1.5; ok&=~((T_[:,0]>x0)&(T_[:,0]<x1)&(T_[:,1]>y0)&(T_[:,1]<y1))
dr,ir=L9.KD.query(T_[:,:2]); ok&=dr>L9.SP[ir,3]+2.6
T_=T_[ok]; T_=T_[~np.any([(T_[:,0]>q[0]-4)&(T_[:,0]<q[2]+4)&(T_[:,1]>q[1]-4)&(T_[:,1]<q[3]+4) for q in YARDS],0)]; dd=np.minimum(np.hypot(np.maximum(np.maximum(-46-T_[:,0],T_[:,0]-340),0),np.maximum(np.maximum(0-T_[:,1],T_[:,1]-110),0)),np.hypot(T_[:,0]+690,T_[:,1]-60)); T_=T_[np.argsort(dd)]; print('деревьев по лазерному скану',len(T_))
from shapely.geometry import LineString as LS_; T_=T_[[all(f_.distance(Point(t[0],t[1]))>3.2 for f_ in FLN) for t in T_]]; T_=T_[[not any(math.hypot(t[0]-u,t[1]-v)<3.2 or 0<(t[0]-u)*math.sin(math.radians(f))-(t[1]-v)*math.cos(math.radians(f))<16 and abs((t[0]-u)*math.cos(math.radians(f))+(t[1]-v)*math.sin(math.radians(f)))<3.6 for u,v,f in USTAND) for t in T_]]; hz=np.where((T_[:,0]>-898)&(T_[:,0]<558)&(T_[:,1]>-328)&(T_[:,1]<468),HI(np.c_[T_[:,1],T_[:,0]]),natural(T_[:,0],T_[:,1])); TREES=[[round(float(a),1),round(float(b_),1),round(float(z_)-.1,2),round(float(h/8.4),2),round(float(R.uniform(0,6.28)),2)] for (a,b_,h),z_ in zip(T_,hz)]
[TCOL.append([t[0]-.25,t[1]-.25,t[2]-.5,t[0]+.25,t[1]+.25,t[2]+3]) for t in TREES if (-20<t[0]<345 and 0<t[1]<115) or (-815<t[0]<-640 and 25<t[1]<165)]
GRASS=[]
for x0,y0,x1,y1,z_,b_ in PL:
    g=np.c_[R.uniform(x0-24,x1+24,2600),R.uniform(y0-24,y1+24,2600)]; ing=np.zeros(len(g),bool)
    for a0_,b0_,a1_,b1_,*_q in PL: ing|=(g[:,0]>a0_-.3)&(g[:,0]<a1_+.3)&(g[:,1]>b0_-.3)&(g[:,1]<b1_+.3)
    dq_,iq_=L9.KD.query(g); ing|=dq_<L9.SP[iq_,3]+.75; ing|=(g[:,0]>-664)&(g[:,0]<-638)&(np.abs(g[:,1]-60)<11); g=g[~ing]; hh=HI(np.c_[g[:,1],g[:,0]]); GRASS+=[[round(float(a),2),round(float(b),2),round(float(h),2),round(float(R.uniform(0,6.28)),2),round(float(R.uniform(.7,1.5)),2)] for (a,b),h in zip(g,hh)]
FB=np.array([[*Q_.min(0),*Q_.max(0)] for g_,m_,s_,k_,Q_ in PRIM if s_ and k_ in 'bh' and not g_.startswith(('TERR','TUN','ROADS')) and (Q_.max(0)-Q_.min(0))[:2].min()>1.2]); g9=len(GRASS)   # трава под полом не растёт
GRASS=[g for g in GRASS if not ((g[0]>FB[:,0]-.25)&(g[0]<FB[:,3]+.25)&(g[1]>FB[:,1]-.25)&(g[1]<FB[:,4]+.25)&(FB[:,5]>g[2]-.35)&(FB[:,2]<g[2]+.6)).any()]; print('травы',len(GRASS),'убрано из-под полов',g9-len(GRASS))
ROCKS=[]; HOUSES=[]; RU=np.zeros((9,2))
AREAS=AREAS_T+[[-703,45.5,zy,-662,74.5,'Площадка у портала'],[kx0,ky0,zy,kx1,ky1,'КПП — пропускной пункт']]+AREAS9+[[0,0,-99,0,0,'x'],[61,25,ZT-.15,110,87,'Площадка здания совета']]+[[x0-.3,min(yf-d*5.5,yf+d*6.3),top,x0+4.3,max(yf-d*5.5,yf+d*6.3),no+' — выход на поверхность'] for x0,yf,d,top,no in KIO]
POSTS+=[dict(p=[-664.5,54,zy],n='ПОСТ 9 · Портал'),dict(p=[84.7,43.7,ZT],n='Досмотр совета')]
# экспорт
for (g_,m,s),b in BK.items():
    dyn=g_.startswith(('DOOR_','CAR','LAND_','GATE_','AUTO','SECT')); me=bpy.data.meshes.new(f'{g_}__{m}'); b.to_mesh(me); b.free(); mt=bpy.data.materials.get(m) or bpy.data.materials.new(m); me.materials.append(mt)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38)); o=bpy.data.objects.new(f'{g_}__{m}'+('-col' if s and not dyn else ''),me); bpy.context.scene.collection.objects.link(o)
import pickle; pickle.dump(PRIM,open('prim_out.pkl','wb'))
bpy.ops.export_scene.gltf(filepath='raw/out.glb',export_format='GLB',export_apply=False,export_yup=True,export_texcoords=False,export_materials='EXPORT')
# ---------- карты для травы: высота (2 м) и где расти (0,5 м)
import cv2
X0,Y0,NX,NY=-900,-330,1460,800
hx_=np.arange(X0,X0+NX+.1,1.0); hy_=np.arange(Y0,Y0+NY+.1,1.0); HX,HY=np.meshgrid(hx_,hy_); HH=HI(np.c_[HY.ravel(),HX.ravel()]).reshape(HX.shape).astype('<f4'); _ii=RegularGridInterpolator(BZP[:2],BZP[2],bounds_error=False,fill_value=-1e9)(np.c_[HY.ravel(),HX.ravel()]).reshape(HH.shape); HH=np.maximum(HH,_ii).astype('<f4'); open('godot/hmap.bin','wb').write(HH.tobytes())      # трава растёт по насыпи над порталом, а не под ней
k5=2; M5=np.full((NY*k5,NX*k5),255,'u1'); px=lambda x,y: (int(round((x-X0)*k5)),int(round((y-Y0)*k5)))
gy_,gx_=np.gradient(HH); sl=1/np.sqrt(1+gx_**2+gy_**2); sl=cv2.resize(sl.astype('f4'),(NX*k5,NY*k5)); M5[sl<.74]=0
mn=cv2.imread('maskn_src.png')[...,::-1]; cx_=(np.arange(NX*k5)+.5)/k5+X0; cy_=(np.arange(NY*k5)+.5)/k5+Y0; CX,CY=np.meshgrid(cx_,cy_); ex=1771.725+CX*0.94551858+CY*0.32556815; ey=1175.670-CX*0.32556815+CY*0.94551858; u_=np.clip(((ex-1000)/2000*2048),0,2047).astype('f4'); v_=np.clip(((2000-ey)/2000*2048),0,2047).astype('f4'); mm=cv2.remap(mn,u_,v_,cv2.INTER_LINEAR)
td=np.zeros((NY,NX),'f4')
for t in TREES:
    i_,j_=int(t[1]-Y0),int(t[0]-X0)
    if 0<=i_<NY and 0<=j_<NX: td[i_,j_]+=1
td=cv2.resize(np.clip(cv2.GaussianBlur(td,(0,0),6)*150,0,1),(NX*k5,NY*k5)); fo_=np.minimum(mm[...,0]/255.,td*1.4); M5[fo_>.5]=0; M5[mm[...,1]>110]=0
poly_=np.array([px(*q) for q in L9.FC21]); la=np.zeros_like(M5); cv2.fillPoly(la,[poly_],1); la[px(0,76)[1]:px(0,155)[1],px(-806,0)[0]:px(-717,0)[0]]=1; M5[(la>0)&(sl>.62)]=120
for q_,hw_,cl_,pv_ in L9.RD: cv2.polylines(M5,[np.array([px(*p[:2]) for p in q_])],False,0,max(2,int(round((2*hw_+1.0)*k5))))
for a_ in [(x0,y0,x1,y1) for x0,y0,x1,y1,z,b in PL if (x0,y0) in ((60,24),(-703,45.5),(-745,80))]: cv2.rectangle(M5,px(a_[0]+.5,a_[1]+.5),px(a_[2]-.5,a_[3]-.5),0,-1)
for q_ in STAIRS: cv2.rectangle(M5,px(q_[0]-.6,q_[1]-.6),px(q_[2]+.6,q_[3]+.6),0,-1)                 # в шахтах лестниц трава не растёт
cv2.rectangle(M5,px(-662.6,50.2),px(-634.6,69.8),0,-1); cv2.rectangle(M5,px(-659.6,52.4),px(-638.4,67.6),255,-1)
nn=0
for g_,m_,s_,k_,Q_ in PRIM:
    if g_.startswith(('TERR','TUN','ROADS','TREE')): continue
    lo,hi=Q_.min(0),Q_.max(0)
    if (hi-lo)[:2].max()>140 or lo[0]>X0+NX or hi[0]<X0 or (hi-lo)[:2].min()<.35: continue
    gz=float(HI((np.clip((lo[1]+hi[1])/2,-329,469),np.clip((lo[0]+hi[0])/2,-899,559))))
    if lo[2]<gz+.5 and hi[2]>gz-.6: nn+=1; cv2.fillConvexPoly(M5,cv2.convexHull(np.array([px(*p[:2]) for p in Q_])),0)
cv2.imwrite('godot/tex/grassm.png',M5[::-1]); print('карта травы: луг %.0f %%, построек %d'%(100*(M5>0).mean(),nn))
# лесная подстилка только там, где правда стоят деревья; внутри оград — газон
n2=mn.copy(); vv,uu=np.mgrid[0:2048,0:2048]; e_=1000+(uu+.5)/2048*2000-1771.725; n_=2000-(vv+.5)/2048*2000-1175.670; px_=e_*0.94551858-n_*0.32556815; py_=e_*0.32556815+n_*0.94551858; inb=(px_>X0+2)&(px_<X0+NX-2)&(py_>Y0+2)&(py_<Y0+NY-2); ii=np.clip(((py_-Y0)*k5).astype(int),0,NY*k5-1); jj=np.clip(((px_-X0)*k5).astype(int),0,NX*k5-1)
n2[...,0]=np.where(inb,np.minimum(n2[...,0],(np.clip(td*1.4,0,1)*255)[ii,jj]),n2[...,0]); n2[...,0]=np.where(inb&(la[ii,jj]>0),0,n2[...,0]); n2[...,1]=np.where(inb&(la[ii,jj]>0),0,n2[...,1]); cv2.imwrite('godot/tex/maskn.png',n2[...,::-1])
GRASS=[]
json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,signs=SIGNS+TUNS+CARSIGNS,ntun=len(TUNS),ncar=len(CARSIGNS),posts=POSTS,areas=AREAS,tcol=TCOL,ramps=RAMPS,xr=XR,stairs=STAIRS,chairs=CHAIRS,gates=GATES,cars=CARS,tunl=TUNL,ru=[[round(float(p[0]),1),round(float(p[1]),1)] for p in RU[::8]],trees=TREES,grass=GRASS,rocks=ROCKS,houses=HOUSES),open('godot/out.json','w'),ensure_ascii=False)
print('снаружи: объектов',len(bpy.data.objects),'треугольников',sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects),'огней',len(LIGHTS),'табличек',len(SIGNS)); print(sorted({k[1] for k in BK}))
