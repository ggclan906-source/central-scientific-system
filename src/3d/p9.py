# проба 9: build.py -> сбор простых тел для столкновений, ножки столов и т. п.
s=open('build.py').read()
if 'PRIM=[]' not in s:
    a="def _add(tmp,mat,solid,grp=None):\n"; assert a in s
    s=s.replace(a,'''PRIM=[]; import numpy as _np
_DIR=_np.array([(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,0,1) if (x,y,z)!=(0,0,0)],float); _DIR/=_np.linalg.norm(_DIR,axis=1)[:,None]
NOC=('glow_','leaf','cable','paper','yellow','white')
def _prim(tmp,mat,solid,grp):
    g=grp or G
    if g.startswith(('DOOR_','CAR','LAND_','GATE_','AUTO','TREE','ROCKM','HOUSE','SECT')) or (not solid and mat.startswith(NOC)): return
    V=_np.array([v.co for v in tmp.verts],float)
    if not len(V): return
    lo,hi=V.min(0),V.max(0); d=hi-lo
    if not solid and d.max()<.22: return
    M=_np.array(XF[-1]); vol=abs(tmp.calc_volume()) if len(V)>=6 else 0; pr=float(d.prod())
    if len(V)>=8 and pr>0 and vol>.90*pr: P=_np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]); k='b'
    elif len(V)<400 and vol>0:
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
def _add(tmp,mat,solid,grp=None):
    _prim(tmp,mat,solid,grp)
''')
    s=s.replace("bpy.ops.export_scene.gltf(filepath='godot/world.glb'","import pickle; pickle.dump(PRIM,open('prim_world.pkl','wb'))\nbpy.ops.export_scene.gltf(filepath='raw/world.glb'")
    s=s.replace("(d['w']","(d['w']")
    open('build.py','w').write(s)
o=open('mkout8.py').read()
if 'prim_out' not in o:
    print('экспорт в mkout8:', o.count("filepath='godot/out.glb'"), open('outside.py').read().count("filepath='godot/out.glb'"))
