import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np,pickle
from sitelib import H,sl
from shapely.geometry import MultiPoint,Polygon,Point,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
R=pickle.load(open('/home/claude/tsns/geo/bld/b.pkl','rb')); B=[]
for q in R['Floor']:
    ps=[Polygon(t[:,:2]) for t in q['t']]; ps=[p for p in ps if p.is_valid and p.area>.01]; u=unary_union(ps)
    if u.area>4: B.append(u)
T=STRtree(B); print(len(B),'зданий')
import tsns11 as TD
st={r['no']:(r['x']+r['w']/2,r['y']+r['h']/2) for r in TD.R if r['kind'] in('stair','shaft')}
def near(g): i=T.nearest(g); return g.distance(B[i])
def evalp(ang,bE,bN,z0=795,full=False):
    c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang)); e=bE-(85*c-55*s); n=bN-(85*s+55*c); W=lambda x,y:(e+np.asarray(x)*c-np.asarray(y)*s,n+np.asarray(x)*s+np.asarray(y)*c)
    q=W([71,100,100,71],[34,34,78,78]); cp=Polygon(zip(*q)); d={'совет':near(cp)}
    for k,(x,y) in st.items():
        if k!='Л1': a=W(x,y); d[k]=near(Point(float(a[0]),float(a[1])))
    return d,W,cp
if __name__=='__main__':
    d,W,cp=evalp(TD.ANG,TD.BE,TD.BN); print('сейчас',{k:round(v) for k,v in d.items()})
    P=W([-676,-676,-690],[60,60,60]); p=Point(P[0][0],P[1][0]); print('портал до дома',round(near(p),1))
    X,Y=np.meshgrid(np.arange(-46,340,12.),np.arange(8,108,12.)); tx=np.arange(-46,-1000,-4.); fx,fy=np.meshgrid(np.linspace(71,100,5),np.linspace(34,78,6)); r=[]
    for ang in list(range(300,361,3)):
      for bE in range(2660540,2661000,10):
        for bN in range(1171050,1171540,10):
          d,W,cp=evalp(ang,bE,bN)
          if d['совет']<22 or min(v for k,v in d.items() if k!='совет')<12: continue
          f=H(*W(fx,fy)); rg=float(f.max()-f.min())
          if rg>9: continue
          h=H(*W(X,Y)).min()
          for z0 in (785,790,795,800):
            if h<z0+50 or not 80<np.median(f)-z0<130: continue
            ht=H(*W(tx,np.full_like(tx,60.))); i=np.where(ht<z0+.01*tx+5)[0]
            if not len(i): continue
            L=-tx[i[0]]; a=W(-L,60.); mouth=Polygon(zip(*W([-L-25,-L+6,-L+6,-L-25],[53,53,67,67]))); dm=near(mouth); road=min(np.hypot(a[0]-u,a[1]-v) for u,v in ((2660190,1171600),(2660195,1171650),(2660120,1171450),(2660060,1171380),(2660000,1171340)))
            if dm<12: continue
            r.append((rg*6+road*.5+max(0,L-500)*.08+float(sl([a[0]],[a[1]])[0])*.6-min(d.values())*.7-min(dm,30)*.5,ang,bE,bN,z0,round(rg,1),round(float(np.median(f)),1),round(float(h-z0)),round(L),round(road),round(dm),round(float(sl([a[0]],[a[1]])[0])),{k:round(v) for k,v in d.items()}))
    r.sort(key=lambda q:q[0]); print(len(r)); [print(q[1:]) for q in r[:12]]
