import sys; sys.argv=['x']
src=open('/home/claude/tsns/uchastki.py').read().split('# ---------- 1')[0]
src=src.replace("/mnt/user-data/outputs/CSS_uchastki_eskiz.pdf","/tmp/u.pdf")
exec(src)
from shapely.geometry import box as B_
for h in HS:
    d=h.distance(B_(-700,46,-645,100))
    if d<90: print([round(v,1) for v in h.bounds],round(h.area),round(d,1))
print('дороги')
C=B_(-725,10,-640,110)
for i,r in enumerate(RO):
    g=road(r).intersection(C)
    if not g.is_empty: print(i,r[2] if len(r)>2 else '',[round(v,1) for v in g.bounds],round(g.area), str(r[0])[:200])
S=B_(-712,24,-674,44.5); print('пересечение юг',[(i,round(road(r).intersection(S).area)) for i,r in enumerate(RO) if road(r).intersects(S)], 'дома',sorted(round(h.distance(S)) for h in HS)[:5])
S=B_(-702,76,-666,96); print('север',[(i,round(road(r).intersection(S).area)) for i,r in enumerate(RO) if road(r).intersects(S)], sorted(round(h.distance(S)) for h in HS)[:5])
import numpy as np
for y in (24,30,36,44,76,84,92): print(y,[round(float(LD.nat(np.array([x*1.]),np.array([y*1.]))[0]),1) for x in range(-715,-655,6)])
from matplotlib.patches import Rectangle
fig,ax=plt.subplots(figsize=(9,8)); P,f=base(-780,-630,5,135,0,0,1); R(P,1,-703,45.5,-662,74.5); ax.set_aspect('equal'); ax.set_xlim(0,150); ax.set_ylim(0,130); fig.savefig('/tmp/site.png',dpi=80)
