# рельеф с дорогами: дорога врезана в склон, у неё своя геометрия
import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np,pickle,tsns11 as TP
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
Z0=TP.Z0; _cc,_ss=TP._c,TP._s; ZT=108.0; ZY=-1.95
pl=lambda E,N:(lambda e,n: np.c_[e*_cc+n*_ss,-e*_ss+n*_cc])(np.asarray(E,float)-TP.OE,np.asarray(N,float)-TP.ON)
def nat(x,y): return np.asarray(TP._H(*TP.world(x,y)))-Z0
NB=(-900.,-330.,560.,470.)
def resample(q,st=1.5):
    for _ in range(2):                                   # сгладить углы
        if len(q)>2: a=q[:-1]*.75+q[1:]*.25; b=q[:-1]*.25+q[1:]*.75; m=np.empty((2*len(a),q.shape[1])); m[0::2]=a; m[1::2]=b; q=np.vstack([q[:1],m,q[-1:]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,:2],axis=0).T))]
    if d[-1]<1: return None
    s=np.linspace(0,d[-1],max(2,int(d[-1]/st)+1)); return np.c_[np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])]
RD=[]                                                    # (точки xyz, полуширина, класс, покрытие)
WD={'10':9.0,'8m':7.5,'6m':6.0,'4m':4.2,'3m':3.4,'2m':2.2}
for (pr,P),at in pickle.load(open('/home/claude/tsns/geo/tlm/road.pkl','rb')):
    o=at['OBJEKTART']; w=WD.get(o[:2]); 
    if not w or at['KUNSTBAUTE'] in('Tunnel','Unterfuehrung'): continue
    for a,b in zip(pr,list(pr[1:])+[len(P)]):
        q=pl(P[a:b,0],P[a:b,1])
        if q[:,0].max()<NB[0]-20 or q[:,0].min()>NB[2]+20 or q[:,1].max()<NB[1]-20 or q[:,1].min()>NB[3]+20: continue
        # наша подъездная дорога заменяет тропу к совету
        q=resample(q); 
        if q is None: continue
        z=nat(q[:,0],q[:,1]); z0,z1=z[0],z[-1]; zs=gaussian_filter1d(z,5,mode='nearest'); n=len(z); t=np.minimum(np.arange(n),np.arange(n)[::-1])/8.; t=np.clip(t,0,1); z=z*(1-t)+zs*t
        RD.append([np.c_[q,z],w/2,o[:2],'h' if at['BELAGSART']=='Hart' else 'n'])
def own(pts,w,name,z=None,pv='h'):
    q=resample(np.array(pts,float)); h=nat(q[:,0],q[:,1]); h=gaussian_filter1d(h,8,mode='nearest')
    if z is not None:                                    # продольный профиль по заданным отметкам
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=[d[np.argmin(np.hypot(q[:,0]-a,q[:,1]-b))] for a,b,_ in z]; h0=np.interp(d,k,[c for *_,c in z]); t=np.clip(np.minimum(np.arange(len(d)),np.arange(len(d))[::-1])/10.,0,1); h=h0*(1-t)+gaussian_filter1d(h0,6,mode='nearest')*t
    RD.append([np.c_[q,h],w/2,name,pv])
near=[r for r in RD if r[2]=='3m']; allp=np.vstack([r[0] for r in near]); KT=cKDTree(allp[:,:2])
def onroad(x,y): d,i=KT.query([x,y]); return allp[i]
RJ=onroad(-712,60)
# дорога CSS к зданию совета: по существующему пути, дальше новый участок
pth=[r for r in RD if r[2]=='2m' and r[3]=='h' and np.hypot(*(r[0][0,:2]-[-355,128])).min()<4 and np.hypot(*(r[0][-1,:2]-[-20,87])).min()<4]; assert len(pth)==1; P_=pth[0][0]; RD.remove(pth[0]) if False else [RD.pop(i) for i,r in enumerate(RD) if r is pth[0]]
k=int(np.argmin(np.hypot(P_[:,0]+30,P_[:,1]-86))); own([p[:2] for p in P_[:k:6]]+[(-24,88),(-14,84),(-4,75),(9,66),(28,59),(46,56.5),(60.5,56)],4.4,'css',[(P_[0,0],P_[0,1],P_[0,2])]+[(p[0],p[1],p[2]) for p in P_[6:k:10]]+[(-24,88,float(nat([-24.],[88.])[0])),(60.5,56,ZT-.15)])
# начало этой дороги на улице, съезды
VC=(-762.,126.,-4.05); GH=(-756.,53.,-3.2); own([RJ[:2],(-708,60),(-702.6,60)],9.0,'css',[tuple(RJ),(-702.6,60,ZY)])
a=onroad(-702,118); own([a[:2],(-712,112),(-728,106),(-742,104)],6.0,'css',[tuple(a),(-722,107.5,-3.75),(-742,104,-3.75)]); own([(-742,104),(-752,108.5),(-762,114)],3.0,'css',[(-742,104,-3.75),(-762,114,VC[2]-.05)])
a=onroad(-716,52); own([a[:2],(-724,53),(-737.5,53)],7.0,'css',[tuple(a),(-737.5,53,GH[2]-.1)])
own([(110.6,56),(125,48),(145,28),(161,10)],2.4,'path',[(110.6,56,ZT-.15),(161,10,106.75)])                      # к вертолётной площадке
tr=np.vstack([r[0] for r in RD if r[2]=='2m' and r[3]=='n']); a=tr[np.argmin(np.hypot(tr[:,0]-270,tr[:,1]+60))]; own([a[:2],(a[0]*.5+138,a[1]*.5-20),(281,-37)],2.2,'2m',[tuple(a),(281,-37,109.4)],'n')
b=onroad(0,0) if False else None; own([(21,60.5),(26,80),(33,100),(35,114)],2.2,'2m',None,'n')
# ---------- тропы обходят новый периметр совета (26.12)
from shapely.geometry import Polygon as _Pg, Point as _Pt
FC21=[(-26,40),(-26,62),(0,62),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(213,101),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(6,15.5)]
_in=_Pg(FC21).buffer(1.5); _new=[]
for r in list(RD):
    if r[2]!='2m': continue
    k=np.array([_in.contains(_Pt(p[0],p[1])) for p in r[0]])
    if not k.any(): continue
    RD.pop(next(i for i,q in enumerate(RD) if q is r)); s=0; idx=np.where(~k)[0]
    for part in (np.split(idx,np.where(np.diff(idx)>1)[0]+1) if len(idx) else []):
        if len(part)>3: RD.append([r[0][part],r[1],r[2],r[3]])
_z=lambda x,y: float(np.vstack([q[0] for q in RD if q[2]=='2m'])[np.argmin(np.hypot(np.vstack([q[0] for q in RD if q[2]=='2m'])[:,0]-x,np.vstack([q[0] for q in RD if q[2]=='2m'])[:,1]-y))][2])
_n=lambda x,y: float(nat(np.array([x]),np.array([y]))[0])
own([(29,9.5),(5,10.5),(-30.5,37),(-30.5,66),(-19,85)],2.2,'2m',None,'n'); own([(-12,87),(3,102),(20,106.5),(33.5,107)],2.2,'2m',None,'n')
# тропы и чужие проезды у нашей дороги опускаются на её уровень, иначе они поднимали землю на полотно (насыпь на выезде от совета)
_cs=[r for r in RD if r[2]=='css']; _cp=np.vstack([np.c_[r[0],np.full(len(r[0]),r[1])] for r in _cs]); _ck=cKDTree(_cp[:,:2])
for r in RD:
    if r[2]=='css': continue
    d_,i_=_ck.query(r[0][:,:2]); e_=np.clip((d_-_cp[i_,3]-r[1]-2.0)/12.0,0,1); e_=e_*e_*(3-2*e_); r[0]=r[0].copy(); r[0][:,2]=_cp[i_,2]*(1-e_)+r[0][:,2]*e_
SP=np.vstack([np.c_[r[0],np.full(len(r[0]),r[1]),np.full(len(r[0]),0.0 if r[2]=='2m' and r[3]=='n' else 1.0)] for r in RD]); KD=cKDTree(SP[:,:2])
def roads(x,y,h):
    sh=h.shape; q=np.c_[x.ravel(),y.ravel()]; H=h.ravel().copy(); d,i=KD.query(q,k=6,distance_upper_bound=26); W=np.zeros(len(q)); Zr=np.zeros(len(q)); sw=np.zeros(len(q))
    for j in range(6):
        ok=np.isfinite(d[:,j]); ii=np.where(ok,i[:,j],0); hw=SP[ii,3]; dz=np.abs(SP[ii,2]-H); b=2.0+1.4*np.minimum(dz,10); e=np.clip((d[:,j]-hw-.7)/b,0,1); w=np.where(ok,1-e*e*(3-2*e),0); g=np.where(ok,w/(.4+np.maximum(d[:,j]-0,0))**3,0); Zr+=g*SP[ii,2]; sw+=g; W=np.maximum(W,w)
    m=sw>0; H[m]=H[m]*(1-W[m])+(Zr[m]/sw[m])*W[m]; ins=(d[:,0]<np.where(np.isfinite(d[:,0]),SP[np.where(np.isfinite(d[:,0]),i[:,0],0),3],0)+.35); ins&=SP[np.where(np.isfinite(d[:,0]),i[:,0],0),4]>0; H[ins]-=.16
    return H.reshape(sh)
if __name__=='__main__':
    print(len(RD),'дорог; у портала',RJ); [print(r[2],len(r[0]),r[0][0].round(1),r[0][-1].round(1),'макс уклон %.0f%%'%(100*np.abs(np.diff(r[0][:,2])/np.hypot(*np.diff(r[0][:,:2],axis=0).T)).max())) for r in RD if r[2]=='css']
    for n,(x0,y0,x1,y1) in dict(центр=(-778,112,-740,142),гараж=(-770,44,-738,62),телескоп=(279,-46,301,-24),верт=(161,-6,189,22),мачта=(31,114,39,122),двор=(-703,45,-662,75)).items(): g=nat(*[v.ravel() for v in np.meshgrid(np.linspace(x0,x1,8),np.linspace(y0,y1,8))]); print(n,g.min().round(1),g.mean().round(1),g.max().round(1))
