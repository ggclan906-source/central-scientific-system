import sys; sys.path.insert(0,'/home/claude/tsns/geo')
import numpy as np
from sitelib import H,sl
from PIL import Image
im=np.asarray(Image.open('/home/claude/tsns/geo/pk_crop.png').convert('RGB')).astype(int); dark=(im.max(2)<60)
from scipy.ndimage import uniform_filter
X,Y=np.meshgrid(np.arange(-46,365,12.),np.arange(8,108,12.)); tx=np.arange(-46,-900,-4.); fx,fy=np.meshgrid(np.linspace(71,100,5),np.linspace(34,78,6)); r=[]
for ang in range(306,352,3):
  c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang))
  for bE in range(2660560,2660960,10):
    for bN in range(1171180,1171520,10):
      e=bE-(85*c-55*s); n=bN-(85*s+55*c); T=lambda x,y:(e+x*c-y*s,n+x*s+y*c)
      E,N=T(fx,fy); f=H(E,N); 
      if f.max()-f.min()>9: continue
      px=((E-2657500)/1.25).astype(int); py=((1175000-N)/1.25).astype(int)
      if dark[py,px].any(): continue
      z0=795; hb=np.median(f)
      if not 85<hb-z0<125: continue
      h=H(*T(X,Y)); 
      if h.min()<z0+50: continue
      ht=H(*T(tx,np.full_like(tx,60.))); i=np.where(ht<z0+.01*tx+5)[0]
      if not len(i): continue
      L=-tx[i[0]]; p=T(np.array([-L]),np.array([60.])); road=min(np.hypot(p[0][0]-a,p[1][0]-b) for a,b in ((2660190,1171600),(2660195,1171650),(2660120,1171450),(2660060,1171380)))
      r.append((float((f.max()-f.min())*6+road*.6+max(0,L-450)*.1+float(sl(*p)[0])),ang,bE,bN,round(float(f.max()-f.min()),1),round(float(hb),1),round(float(h.min()-z0)),round(L),round(road),round(float(sl(*p)[0])),round(float(p[0][0])),round(float(p[1][0]))))
r.sort(); print(len(r)); [print(q[1:]) for q in r[:14]]
