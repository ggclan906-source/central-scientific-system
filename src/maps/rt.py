import sys; sys.path[:0]=['/home/claude/tsns/geo']
import numpy as np,ctypes as C,pickle,time
from sitelib import D,E0,N0
from scipy.ndimage import gaussian_filter,uniform_filter
E1,E2,N1,N2=2658400,2662400,1169010,1171500; c=10
j0=int((E1-E0)/2); i0=int((N0-N2)/2); W=(E2-E1)//c; H=(N2-N1)//c; raw=D[i0:i0+H*5,j0:j0+W*5].astype('f4'); g=gaussian_filter(raw,2.0); gy,gx=np.gradient(g,2); S=np.degrees(np.arctan(np.hypot(gx,gy)))
z=g.reshape(H,5,W,5).mean((1,3)).astype('f4'); s=S.reshape(H,5,W,5).mean((1,3)).astype('f4')
L=C.CDLL('/tmp/k/rt.so'); f=np.ctypeslib.ndpointer('f4',flags='C'); L.route.argtypes=[C.c_int,C.c_int,C.c_double,f,f,f,C.c_int,C.c_int,C.c_double,np.ctypeslib.ndpointer('i4'),C.c_int]
idx=lambda e,n:(int((N2-n)/c))*W+int((e-E1)/c); mul=np.ones_like(z)
R={}
for nm,a,b in (('служебная',(2660118,1171063),(2660790,1170030)),('вар. восток',(2661100,1170700),(2660790,1170030)),('Гостальден',(2660118,1171063),(2659915,1170680))):
  for gm in (.12,.14):
    o=np.zeros(20000,'i4'); t=time.time(); m=L.route(W,H,c,z.copy(),s.copy(),mul.copy(),idx(*a),idx(*b),gm,o,20000)
    if not m: print(nm,gm,'нет пути'); continue
    q=o[:m][::-1]; P=np.c_[E1+(q%W+.5)*c,N2-(q//W+.5)*c]; Z=z.ravel()[q]; ln=np.hypot(*np.diff(P,axis=0).T); 
    from scipy.optimize import linprog
    d=np.r_[0,np.cumsum(ln)]; zr=Z.copy().astype(float)
    for it in range(3000):
        zr=zr*.98+Z*.02; dz=np.diff(zr); ex=np.sign(dz)*np.maximum(np.abs(dz)-gm*ln,0)/2; zr[:-1]+=ex; zr[1:]-=ex
    print('   после выемок: уклон макс %.0f %%, выемка/насыпь: 95%% до %.1f м, макс %.1f м'%(100*(np.abs(np.diff(zr))/ln).max(),np.percentile(np.abs(zr-Z),95),np.abs(zr-Z).max())); print(nm,gm,'длина %.0f м, подъём %.0f→%.0f, ср. уклон %.1f %%, участков круче 35°: %.0f м, круче 40°: %.0f м'%(ln.sum(),Z[0],Z[-1],100*(Z[-1]-Z[0])/ln.sum(),ln[s.ravel()[q][1:]>35].sum(),ln[s.ravel()[q][1:]>40].sum()),round(time.time()-t,1),'с; крайние E',P[:,0].min(),P[:,0].max(),'N',P[:,1].min()); R[nm,gm]=(P,Z,zr)
pickle.dump(R,open('/tmp/k/r.pkl','wb'))
