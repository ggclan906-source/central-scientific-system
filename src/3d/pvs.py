# расчёт видимости: из каждой клетки 4x4x3 м — какие помещения видны и через какие двери
import json,struct,math,time,sys, numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
t0=time.time(); D=json.load(open('godot/world.json')); O=json.load(open('godot/out.json')); rng=np.random.default_rng(5)
def glb(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); dt={5126:'f4',5125:'u4',5123:'u2'}[a['componentType']]; k={'SCALAR':1,'VEC3':3}[a['type']]
        return np.frombuffer(B,dt,a['count']*k,o).reshape(-1,k)
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        assert not any(k in nd for k in('matrix','rotation','scale')),nd
        T=np.array(nd.get('translation',[0,0,0]))
        for p in j['meshes'][nd['mesh']]['primitives']: yield nd['name'],j['materials'][p['material']]['name'],acc(p['attributes']['POSITION'])+T,acc(p['indices']).reshape(-1,3)
names=[]; idx={}
def gid(n):
    if n not in idx: idx[n]=len(names); names.append(n)
    return idx[n]
V=[]; F=[]; GI=[]; nv=0; SKIP=('DOOR_','GATE_','LAND_','CAR','AUTO','TERR','TREE','ROCKM','HOUSE','SECT','parked','HSE','ROADS','fence')
def add(v,f,g):
    global nv
    V.append(np.asarray(v,'f4')); F.append(np.asarray(f,'i4')+nv); GI.append(np.full(len(f),g,'i4')); nv+=len(v)
for fn in ('world','out'):
    for n,m,v,f in glb(f'godot/{fn}.glb'):
        g=n.split('__')[0]
        if g.startswith(SKIP) or m in('glass','gratem'): continue
        if g=='TUN':
            for k in range(20): add(v+np.array([-46-30*k,-.09*k,0]),f,gid('TUN'))
        else: add(v,f,gid(g))
def quad(c,a,w,h):
    a=math.radians(a); r=np.array([math.cos(a),0,-math.sin(a)]); u=np.array([0,1,0]); c=np.array(c); return [c-r*w/2-u*h/2,c+r*w/2-u*h/2,c+r*w/2+u*h/2,c-r*w/2+u*h/2]
for s in D['signs']: p=s['p']; add(quad((p[0],p[2],-p[1]),s['a'],s['w'],s['h']),[[0,1,2],[0,2,3]],gid(s['g']))
NG=len(names)                                               # дальше — двери
DR=[]; BF=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
def boxm(c,ax,sx,sy,sz,off):
    P=[]
    for i in (0,1):
        for j in (0,1):
            for k in (0,1): P.append(np.array(c)+ax[0]*(off[0]+i*sx)+np.array([0,1,0])*(off[1]+j*sy)+ax[1]*(off[2]+k*sz))
    return P
for d in D['doors']:
    a=math.radians(d['base']); X=np.array([math.cos(a),0,-math.sin(a)]); Z=np.array([math.sin(a),0,math.cos(a)]); p=d['p']; DR.append(d['id']); add(boxm((p[0],p[2],-p[1]),(X,Z),d['w'],d['h'],.03,(0,0,-.015)),BF,NG+len(DR)-1)
for q in O['gates'][:2]: p,s=q['p'],q['s']; DR.append('GATE_'+q['id']); add(boxm((p[0]-s[0]/2,p[2]-s[2]/2,-p[1]-s[1]/2),(np.array([1,0,0]),np.array([0,0,1])),s[0],s[2],s[1],(0,0,0)),BF,NG+len(DR)-1)
GL={i for i,d in enumerate(D['doors']) if d['kind']=='glass' or d['auto']}
V=np.concatenate(V).astype('f4'); F=np.concatenate(F).astype('i4'); GI=np.concatenate(GI); sc=rs.EmbreeScene(); TriangleMesh(sc,V,F); print('треугольников',len(F),'групп',NG,'дверей',len(DR))
VX=.8
v_=V[F]; NN=np.cross(v_[:,1]-v_[:,0],v_[:,2]-v_[:,0]); NA=np.abs(NN).argmax(1); NK=(NA*2+(NN[np.arange(len(NN)),NA]>0)).astype('i8')
def vox(P,pr): q=np.floor(P/VX).astype('i8')+1200; return (q[:,0]*2500*2500+q[:,1]*2500+q[:,2])*6+NK[pr]
def trace(o,d,far=None):                                    # -> множество (группа, frozenset дверей)
    n=len(o); o=o.astype('f4').copy(); d=d.astype('f4'); alive=np.arange(n); dist=np.zeros(n); sets=np.zeros(n,'i8'); S=[frozenset()]; SI={S[0]:0}; out=set(); vx=[]
    for it in range(12):
        r=sc.run(o[alive],d[alive],output=True); h=r['primID']>=0; alive=alive[h]; t=r['tfar'][h]; pr=r['primID'][h]; dist[alive]+=t
        if far is not None: k=dist[alive]<=far[alive]; alive=alive[k]; t=t[k]; pr=pr[k]
        if not len(alive): break
        g=GI[pr]; 
        for a in np.unique(g*100000+sets[alive]): out.add((int(a//100000),S[int(a%100000)]))
        k=g<NG; P=o[alive[k]]+d[alive[k]]*(t[k]-.02)[:,None]; vx.append(np.unique(vox(P,pr[k])*1000+sets[alive[k]]))
        k=g>=NG; alive=alive[k]; g=g[k]-NG; t=t[k]
        if not len(alive): break
        for a in np.unique(g*100000+sets[alive]):
            dd,s=int(a//100000),int(a%100000); ns=S[s] if dd in GL else S[s]|{dd}
            if ns not in SI: SI[ns]=len(S); S.append(ns)
            sets[alive[(g==dd)&(sets[alive]==s)]]=SI[ns]+10**6
        sets[alive]-=10**6; o[alive]+=d[alive]*(t+.002)[:,None]; dist[alive]+=.002; lim=np.array([len(x)<=3 for x in S])[sets[alive]]; alive=alive[lim]
    vm={}
    for a in (np.unique(np.concatenate(vx)) if vx else []): vm.setdefault(int(a//1000),[]).append(S[int(a%1000)])
    return out,vm
def dirs(n): z=rng.uniform(-1,1,n); p=rng.uniform(0,2*math.pi,n); r=np.sqrt(1-z*z); return np.c_[r*np.cos(p),z,r*np.sin(p)]
def minimal(o):
    m={}
    for g,s in o: m.setdefault(g,[]).append(s)
    return {g:[sorted(a) for a in L if not any(b<a for b in L)] for g,L in m.items()}
# прямая проверка: видна ли закрытая створка из клетки (случайные лучи пропускали дальние двери)
DC=[]
for d in D['doors']: a_=math.radians(d['base']); X_=np.array([math.cos(a_),0,-math.sin(a_)]); Z_=np.array([math.sin(a_),0,math.cos(a_)]); p=np.array([d['p'][0],d['p'][2],-d['p'][1]]); DC.append((np.array([p+X_*d['w']*u+np.array([0,d['h']*v,0]) for u in (.15,.5,.85) for v in (.2,.55,.9)]),Z_))
DM=np.array([c.mean(0) for c,_ in DC]); addd=[0]
def seen_doors(q):
    q=q[rng.permutation(len(q))[:14]]; c=q.mean(0); near=np.where((np.hypot(DM[:,0]-c[0],DM[:,2]-c[2])<75)&(np.abs(DM[:,1]-c[1])<4.5))[0]; o=[];d_=[];L=[];I=[]
    for i in near:
        T,Z=DC[i]
        for p in q:
            s=1 if (p-T[4])@Z>0 else -1; v=T+Z*s*.05-p; l=np.linalg.norm(v,axis=1); o.append(np.repeat(p[None],9,0)); d_.append(v/l[:,None]); L.append(l); I.append(np.full(9,i))
    if not o: return []
    o,d_,L,I=np.concatenate(o),np.concatenate(d_),np.concatenate(L),np.concatenate(I); r=sc.run(o.astype('f4'),d_.astype('f4'),output=True); ok=(r['primID']<0)|(r['tfar']>=L-.03); s=set(I[ok].tolist()); addd[0]+=len(s); return s
C={}
def sample(x,y,feet):
    for h in (.9,1.64,2.35): C.setdefault((int(x//4),int(y//4),int((feet+.5)//3)),[]).append((x,feet+h,-y))
for a in D['areas']:
    if a[2]>50 or a[2]<-2: continue
    ft=[0,.45,.9,1.35,1.8] if a[5].startswith('5 ') else [0,1.4,2.8,4.2] if a[5].startswith('1 —') else [k*1.0 for k in range(16)] if a[5].startswith('Л1') else [0]
    if a[5][0]=='Л' and a[5][1].isdigit(): ft=[k*1.0 for k in range(int(next(q for q in O['stairs'] if q[5]==a[5].split(' ')[0])[4])+1)]
    st=1.3 if a[5][0]=='Л' and a[5][1].isdigit() else .9 if (a[3]-a[0])*(a[4]-a[1])<700 else 1.25
    for x in np.arange(a[0]+.08,a[3],st):
        for y in np.arange(a[1]+.08,a[4],st):
            for z in ft: sample(min(a[3]-.05,x+rng.uniform(0,st)),min(a[4]-.05,y+rng.uniform(0,st)),a[2]+z)
for L in D['lifts']:                                       # кабина и порог лифта
    for z in (0,6,12):
        for x in np.arange(71.8,74.9,.4):
            for y in (L[1]-.7,L[1],L[1]+.7): sample(x,y,z)
LV={}                                                      # воксель -> лампы, которые его освещают, и через какие двери
for n,l in enumerate(D['lights']+O['lights']):
    if l['p'][2]>140 or l['p'][0]<-46.2: continue
    p=l['p']; m=9000; _,vm=trace(np.repeat(np.array([[p[0],p[2],-p[1]]]),m,0),dirs(m),np.full(m,l['r']*.95))
    for v,L in vm.items(): LV.setdefault(v,[]).append((n,[x for x in L if not any(y<x for y in L)]))
def lights_for(vm):
    out={}
    for v,A in vm.items():
        A=[x for x in A if not any(y<x for y in A)]
        for n,B in LV.get(v,()):
            c=out.setdefault(n,set())
            if frozenset() in c: continue
            for x in A:
                for y in B:
                    if len(x|y)<=3: c.add(x|y)
    return {n:[sorted(a) for a in c if not any(b<a for b in c)] for n,c in out.items() if c}
CL={}
RAYS=1100; cells={}; nr=0
def clean(P):                                              # выбросить точки внутри стен и мебели
    n=48; o=np.repeat(P,n,0); d=np.tile(dirs(n),(len(P),1)); r=sc.run(o.astype('f4'),d.astype('f4'),output=True); ng=np.c_[r['Ng']] if 'Ng' in r else None
    v=V[F[np.maximum(r['primID'],0)]]; nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); back=((nn*d).sum(1)>0)&(r['primID']>=0); miss=r['primID']<0; return P[(back.reshape(-1,n).mean(1)<.30)&(miss.reshape(-1,n).mean(1)<.5)]
tot=drop=0
for k,P in C.items():
    P=np.array(P); q=clean(P); tot+=len(P); drop+=len(P)-len(q)
    if not len(q): continue
    a,vm=trace(np.repeat(q,RAYS,0),dirs(len(q)*RAYS)); cells[k]=minimal(a); CL[k]=lights_for(vm)
    for i in seen_doors(q): cells[k][NG+i]=[[]]
PR=[(i,j) for i in range(len(DM)) for j in range(i) if np.linalg.norm(DM[i]-DM[j])<1.6 and abs(abs(DC[i][1]@DC[j][1])-1)<.01 and abs((DM[i]-DM[j])@DC[i][1])<.05]
for m_ in cells.values():                                    # обе створки одного проёма видны вместе
    for i,j in PR:
        u=[frozenset(s)-{i,j} for s in m_.get(NG+i,[])+m_.get(NG+j,[])]
        if u: b=[sorted(x) for x in set(u) if not any(y<x for y in u)]; m_[NG+i]=b; m_[NG+j]=b
print('двери по прямой видимости',addd[0],'парных проёмов',len(PR))
P=np.array([(x,(x+46)*.003+1.6,-y) for x in np.arange(-658,-48,6) for y in (57.5,60,62.5)]); a,vm=trace(np.repeat(P,3000,0),dirs(len(P)*3000)); cells['tun']=minimal(a); CL['tun']=lights_for(vm)
f=lambda m:{str(g):s for g,s in m.items()}
json.dump(dict(groups=names+['DOOR_'+x if not x.startswith('GATE') else x for x in DR],doors=DR,cells={(k if isinstance(k,str) else '%d_%d_%d'%k):f(m) for k,m in cells.items()},lamps={(k if isinstance(k,str) else '%d_%d_%d'%k):f(m) for k,m in CL.items()},nl=len(D['lights']+O['lights'])),open('godot/pvs.json','w'),separators=(',',':'))
sz=[sum(1 for s in m.values() if [] in s) for m in cells.values()]; import os
ls=[sum(1 for x in m.values() if [] in x) for m in CL.values()]; print('ламп при закрытых дверях: среднее %.1f, макс %d'%(np.mean(ls),max(ls)))
print('клеток',len(cells),'точек',tot,'отброшено',drop,'видно групп при закрытых дверях: среднее %.1f, макс %d из %d'%(np.mean(sz),max(sz),len(names)+len(DR)),'файл',os.path.getsize('godot/pvs.json')//1024,'КБ','время %.0f с'%(time.time()-t0))
