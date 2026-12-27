# проба 25: площадка совета спланирована — ровные откосы вместо бугров; карта травы и высот для игры
s=open('outside.py').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R("def height(x,y):\n","""from scipy.interpolate import RBFInterpolator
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
def height(x,y):
""")
R("h=L9.roads(x,y,natural(x,y))\n    for x0,y0,x1,y1,z,b in PL:","h=L9.roads(x,y,graded(x,y))\n    for x0,y0,x1,y1,z,b in PL:")
R("json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,","""# ---------- карты для травы: высота (2 м) и где расти (0,5 м)
import cv2
X0,Y0,NX,NY=-900,-330,1460,800
hx_=np.arange(X0,X0+NX+.1,1.0); hy_=np.arange(Y0,Y0+NY+.1,1.0); HX,HY=np.meshgrid(hx_,hy_); HH=HI(np.c_[HY.ravel(),HX.ravel()]).reshape(HX.shape).astype('<f4'); open('godot/hmap.bin','wb').write(HH.tobytes())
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
json.dump(dict(cols=COLS,lights=LIGHTS,doors=DOORS,""")
R("T_=T_[[all(f_.distance(Point(t[0],t[1]))>3.2 for f_ in FLN) for t in T_]];","T_=T_[[all(f_.distance(Point(t[0],t[1]))>3.2 for f_ in FLN) for t in T_]]; T_=T_[[not any(math.hypot(t[0]-u,t[1]-v)<3.2 or 0<(t[0]-u)*math.sin(math.radians(f))-(t[1]-v)*math.cos(math.radians(f))<16 and abs((t[0]-u)*math.cos(math.radians(f))+(t[1]-v)*math.sin(math.radians(f)))<3.6 for u,v,f in USTAND) for t in T_]];")
R("        h=z*(1-w)+h*w\n    return h\n","""        h=z*(1-w)+h*w
    q=np.c_[x.ravel(),y.ravel()]; H=np.array(h,float).ravel(); d,i=KD25.query(q); inp=np.zeros(len(q),bool)
    for x0,y0,x1,y1,z,b in PL: inp|=(q[:,0]>=x0-.1)&(q[:,0]<=x1+.1)&(q[:,1]>=y0-.1)&(q[:,1]<=y1+.1)
    e=d-RP25[i,3]; m=(e<2.6)&~inp; H[m]=np.minimum(H[m],RP25[i[m],2]-.10+np.maximum(e[m]-1.5,0)*.5)      # земля нигде не выше полотна
    return H.reshape(np.shape(h))
""")
R("def height(x,y):\n","""_rp=[]
for q_,hw_,cl_,pv_ in L9.RD:
    if cl_=='2m': continue
    d_=np.r_[0,np.cumsum(np.hypot(*np.diff(q_[:,:2],axis=0).T))]; t_=np.arange(0,d_[-1]+.2,.4); _rp.append(np.c_[[np.interp(t_,d_,q_[:,k]) for k in range(3)]].T); _rp[-1]=np.c_[_rp[-1],np.full(len(t_),hw_)]
RP25=np.vstack(_rp); KD25=L9.cKDTree(RP25[:,:2])
def height(x,y):
""")
open('outside.py','w').write(s)
