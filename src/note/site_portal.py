exec(open('/tmp/look.py').read().split("print('дороги')")[0].split("from shapely.geometry import box as B_")[0]); import pickle
X,Y=np.meshgrid(np.linspace(-732,-640,140),np.linspace(22,100,120)); Z=LD.nat(X.ravel(),Y.ravel()).reshape(X.shape); w=sb(-732,22,-640,100)
o={'c':(X,Y,Z),'road':[],'css':[]}
for r in RO:
    g=road(r).intersection(w)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>.1: o['css' if r[2]=='css' else 'road'].append(list(p.exterior.coords))
pickle.dump(o,open('/home/claude/pz/site.pkl','wb')); S=sb(-702,31.5,-678,45); g=sb(-700,76,-682,91); print(sorted(round(h.distance(S)) for h in HS)[:3],sorted(round(h.distance(g)) for h in HS)[:3],round(float(Z.max())))
q=LD.nat(*[v.ravel() for v in np.meshgrid(np.linspace(-702,-678,20),np.linspace(31.5,45,12))]); print('земля у дома охладителей',q.min(),q.max(),'выемка',round(float(np.maximum(q+1.95,0).mean()*324)))
