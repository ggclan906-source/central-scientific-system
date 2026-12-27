import sys; sys.path[:0]=['/tmp/k','/home/claude/tsns/geo','/home/claude/tsns','/home/claude/css3d']; import runpy,pickle,numpy as np,rasterio,math
from rasterio.windows import from_bounds
px=lambda *P:[(2659300+x*1.25,1171900-y*1.25) for x,y in P]
A=px((735,215),(722,165),(800,112),(850,60),(930,85),(1010,80),(1100,75),(1165,120),(1190,180),(1260,240),(1310,300),(1300,340),(1235,365),(1235,395),(1330,420),(1362,480),(1395,540),(1402,690),(1330,715),(1240,645),(1150,592),(1060,585),(960,540),(880,600),(780,600),(720,640),(662,690),(625,672),(665,610),(690,560),(655,500),(690,440),(640,405),(570,470),(552,440),(640,372),(684,300),(704,240))
C0=C=px((890,1010),(960,985),(1050,1010),(1130,1110),(1190,1290),(1320,1360),(1330,1500),(1300,1640),(1200,1720),(1050,1740),(930,1700),(860,1560),(820,1440),(850,1320),(880,1180))
from shapely.geometry import Polygon,LineString,Point
from shapely import contains_xy
PA,PC=Polygon(A),Polygon(C)
src=open('/tmp/k/rt.py').read().split("R={}")[0]; exec(src)
YY,XX=np.mgrid[0:H,0:W]; ex=E1+(XX+.5)*c; ny=N2-(YY+.5)*c
def go(a,b,gm,block):
    mu=np.ones_like(z); 
    if block is not None: mu[contains_xy(block,ex,ny)]=40
    o=np.zeros(20000,'i4'); m=L.route(W,H,c,z.copy(),s.copy(),mu,idx(*a),idx(*b),gm,o,20000); q=o[:m][::-1]; P=np.c_[E1+(q%W+.5)*c,N2-(q//W+.5)*c]; Z=z.ravel()[q].astype(float); ln=np.hypot(*np.diff(P,axis=0).T); zr=Z.copy()
    for it in range(4000): zr=zr*.985+Z*.015; dz=np.diff(zr); e=np.sign(dz)*np.maximum(np.abs(dz)-gm*ln,0)/2; zr[:-1]+=e; zr[1:]-=e
    st=s.ravel()[q][1:]; print('%.0f м; %.0f→%.0f; круче 35°: %.0f м; 40°: %.0f; выемки до %.1f (95%% %.1f)'%(ln.sum(),Z[0],Z[-1],ln[st>35].sum(),ln[st>40].sum(),abs(zr-Z).max(),np.percentile(abs(zr-Z),95))); return P,Z,zr,ln,st
VIS=go((2659985,1171290),(2660760,1170020),.12,PA)
# служебная: от 949 до ближайшей удобной точки дороги посетителей
best=None
for k in range(20,len(VIS[0])//2,25):
    pass
STF=go((2660100,1171035),tuple(VIS[0][int(np.argmin(np.hypot(VIS[0][:,0]-2659915,VIS[0][:,1]-1170680)))]),.12,PA)
B=pickle.load(open('/home/claude/tsns/geo/bld/b.pkl','rb')); print({k:len(v) for k,v in B.items()}); at=B['Building_solid'][0]['at'] if B['Building_solid'] else B['Floor'][0]['at']; print(at)
F=[np.vstack(b['t']) for b in (B['Building_solid'] or B['Floor'])]; ins=[q for q in F if PA.contains(Point(*q[:,:2].mean(0)))]; ar=[np.prod(np.ptp(q[:,:2],axis=0)) for q in ins]; print('зданий в А',len(ins),'крупнее 60 м²',sum(a>60 for a in ar)); print('площади: А %.1f га, В %.1f га'%(PA.area/1e4,PC.area/1e4))
from collections import Counter
print(Counter(b['at'].get('OBJEKTART') for b in (B['Building_solid'] or B['Floor']) if PA.contains(Point(*np.vstack(b['t'])[:,:2].mean(0)))))
pickle.dump((A,C0,VIS,STF),open('/tmp/k/terr.pkl','wb'))
