s=open('bak8/new8.py').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
R("import tsns11 as TP\n","import tsns11 as TP\nFURN={'7.5','7.6','7.17','7.9','7.10','7.12','7.14','7.15','7.16','6.3','0.9','0.10'}\n")
R("    if not r or e['pos'] is None: continue\n","    if not r or e['pos'] is None or r['no'] in FURN and not(r['no']=='7.9' and e['pos']==22) or r['no']=='11' and e['pos']==15: continue\n")
R("p_,q_=p-(fr(p,0) if z1-z0>2.8 else 0)","p_,q_=p-(fr(p,0) if z1-z0>2.8 else 0)")
# Л1: стены ствола до самого пола здания совета, без щели
R("te=top+2.9 if no!='Л1' else top-.9","te=top+2.9 if no!='Л1' else top-.012")
i=s.index("            if k in(6,): box(cx-2.4"); j=s.index("    [lamptube(X(15),Y0_+3+q*6")
s=s[:i]+'''            q0=min(X(x),X(x+w)); D9(k,no,X,Y0_+y,mir)
'''+s[j:]
k=s.index("# ---------- дочерние комплексы: комнаты по листу 3"); s=s[:k]+"exec(open('furn9.py').read())\nexec(open('furn9d.py').read())\n"+s[k:]
s=s.replace("json.dump(STAIRS,open('stairs.json','w'))","json.dump(STAIRS,open('stairs.json','w')); json.dump(dict(rooms=[[r['x'],r['y'],r['z0'],r['x']+r['w'],r['y']+r['h'],r['z0']+r['hgt']+.4,0] for r in NEWR if r['kind'] in('room','corr') and r['tier']>0]+[[RO[(n,0)]['x'],RO[(n,0)]['y'],0,RO[(n,0)]['x']+30,RO[(n,0)]['y']+54,3.45,0] for n in ('Д1','Д2','Д3')]+[[71,34,108,76.1,78,112,0],[80.1,34,108,100,78,112,0],[71,34,108,100,63.9,112,0],[71,70.1,108,100,78,112,0]]),open('paint.json','w'))")
open('new8.py','w').write(s)
b=open('build.py').read()
def B(a,c,n=1):
    global b
    if c in b and a not in b: return
    k=b.count(a); assert k==n,(k,a[:80]); b=b.replace(a,c)
B("inS=lambda x: any(a-.25<x<b+.25 for a,b,_ in NS)","inS=lambda x: any(a-.45<x<b+.45 for a,b in [(q[0],q[1]) for q in NS]+[(37.45,38.55),(68.0,69.1),(83.0,84.1),(95.0,96.1),(107.0,108.1),(119.0,120.1)])")
B("def cutsp(S,C):\n    for a,b,_ in C:\n","def cutsp(S,C):\n    for a,b,_ in [(a_,b_+.5,0) for a_,b_,_q in C]:\n")
open('build.py','w').write(b)
m=open('bak8/mkout8.py').read()
if "raw/out.glb" not in m:
    m=m.replace('.replace("xr=XR,","xr=XR,stairs=STAIRS,")','.replace("xr=XR,","xr=XR,stairs=STAIRS,").replace("bpy.ops.export_scene.gltf(filepath=\'godot/out.glb\'","import pickle; pickle.dump(PRIM,open(\'prim_out.pkl\',\'wb\'))\\nbpy.ops.export_scene.gltf(filepath=\'raw/out.glb\'").replace("areas=AREAS,ramps","areas=AREAS,tcol=TCOL,ramps")',1)
    m=m.replace("[COLS.append([t[0]-.25","TCOL=[]; [TCOL.append([t[0]-.25")
    open('mkout8.py','w').write(m)
