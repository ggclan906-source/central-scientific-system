# После построения: убирает наложенные поверхности из raw/*.glb -> godot/*.glb и собирает столкновения godot/coll.bin
import json,struct,pickle,time,collections,numpy as np, shapely, mapbox_earcut as ec
from shapely.ops import unary_union
t0=time.time(); R='/home/claude/css3d/'
def rd(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; out=[]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); dt={5126:'f4',5125:'u4',5123:'u2'}[a['componentType']]; k={'SCALAR':1,'VEC3':3}[a['type']]
        return np.frombuffer(B,dt,a['count']*k,o).reshape(-1,k)
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        assert not any(k in nd for k in('matrix','rotation','scale'))
        for p in j['meshes'][nd['mesh']]['primitives']: out.append([nd['name'],j['materials'][p['material']]['name'],acc(p['attributes']['POSITION'])+np.array(nd.get('translation',[0,0,0]),'f4'),acc(p['attributes']['NORMAL']).copy(),acc(p['indices']).reshape(-1,3).astype('u4').copy()])
    return out
def wr(f,ms):
    bl=[];off=0;V=[];A=[];M=[];N=[];mt={};ML=[]
    def put(a,t,ct,tg,mm=False):
        nonlocal off; b=a.tobytes(); b+=b'\0'*(-len(b)%4); V.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=tg)); off+=len(b); bl.append(b); d=dict(bufferView=len(V)-1,componentType=ct,count=len(a) if t!='SCALAR' else a.size,type=t)
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        A.append(d); return len(A)-1
    for n,m,v,nr,ix in ms:
        if not len(ix): continue
        u,inv=np.unique(ix.ravel(),return_inverse=True); v=v[u].astype('f4'); nr=nr[u].astype('f4'); ix=inv.reshape(-1).astype('u4')
        if m not in mt: mt[m]=len(ML); ML.append(dict(name=m,pbrMetallicRoughness={}))
        M.append(dict(name=n,primitives=[dict(attributes=dict(POSITION=put(v,'VEC3',5126,34962,True),NORMAL=put(nr,'VEC3',5126,34962)),indices=put(ix,'SCALAR',5125,34963),material=mt[m])])); N.append(dict(name=n,mesh=len(M)-1))
    B=b''.join(bl); j=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(N))))],nodes=N,meshes=M,materials=ML,accessors=A,bufferViews=V,buffers=[dict(byteLength=len(B))])).encode(); j+=b' '*(-len(j)%4)
    open(f,'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(B))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(B),0x004E4942)+B)
S={k:rd(R+f'raw/{k}.glb') for k in('world','out')}
ALL=[m for k in S for m in S[k]]; SK=('DOOR_','GATE_','LAND_','CAR','AUTO','TREE','ROCKM','HOUSE','SECT','TUN','TERR','HSE','ROADS','fence')
for m in ALL:
    if m[0].endswith('-col'): m[0]=m[0][:-4]; m.append(True)
    else: m.append(False)
# ---- перекраска: голый бетон внутри жилых помещений (новые комнаты ярусов −1/−2, дочерние, здание совета)
W=json.load(open(R+'godot/world.json')); O=json.load(open(R+'godot/out.json')); PA=json.load(open(R+'paint.json'))
AR=np.array([a[:7] for a in PA['rooms']],float) if PA['rooms'] else np.zeros((0,7))
rec=[]
for m in ALL:
    if m[0].split('__')[0].startswith(SK) or m[1]!='concrete': continue
    v=m[2]; ix=m[4]; T=v[ix]; c=T.mean(1); n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); L=np.linalg.norm(n,axis=1)+1e-12; n/=L[:,None]; vert=np.abs(n[:,1])<.05
    # проба: точка треугольника, чуть отодвинутая наружу; каждый треугольник — по трём внутренним точкам
    hit=np.zeros((3,len(ix)),bool)
    for q,w in enumerate(((.8,.1,.1),(.1,.8,.1),(.1,.1,.8))):
        p=(T*np.array(w)[None,:,None]).sum(1)+n*.06; x,y,z=p[:,0],-p[:,2],p[:,1]
        for a in AR: hit[q]|=(x>a[0]-.01)&(x<a[3]+.01)&(y>a[1]-.01)&(y<a[4]+.01)&(z>a[2]-.01)&(z<a[5])
    h=hit.all(0)&vert
    if h.any(): rec.append([m[0].split('__')[0]+'__cream',"cream",v,m[3],ix[h],False]); m[4]=ix[~h]
print('перекрашено кусков',len(rec),sum(len(r[4]) for r in rec)); 
names_w={m[0].split('__')[0] for m in S['world']}
for r in rec: (S['world'] if r[0].split('__')[0] in names_w else S['out']).append(r)
ALL=[m for k in S for m in S[k]]
# ---- вырезание наложений
RK=['section','concrete','black','floorc','asphalt','paving','raised','epoxy','carpet','terrazzo','rubber','acoustic','larch','cream','creamtop','creamgreen','greenstripe','consgrey','walnut','bark','steelpaint','galv','darksteel','alu','steel','armor','brass','yellow','white','facade','plinth','slate','marbler','plaster','tilew','parquet','epoxyg','carpetg','rug','marbleb','marblew','runner','oak','leather','gold']; rk={m:i for i,m in enumerate(RK)}
P=[];I=[]; 
for i,m in enumerate(ALL):
    if m[0].split('__')[0].startswith(SK) or m[1] in('glass','gratem') or m[1].startswith('glow') and False: continue
    P.append(m[2][m[4]].astype('f8')); I.append(np.c_[np.full(len(m[4]),i),np.arange(len(m[4]))])
P=np.concatenate(P);I=np.concatenate(I); n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); L=np.linalg.norm(n,axis=1); ax=np.abs(n).argmax(1); r_=np.arange(len(n)); al=(L>1e-9)&(np.abs(n[r_,ax])>.99999*L); sg=np.sign(n[r_,ax]); d=P[r_,0,ax]; mr=np.array([rk.get(m[1],50+i%40) for i,m in enumerate(ALL)])[I[:,0]]
drop=collections.defaultdict(set); add=collections.defaultdict(list); nc=0; EPS=.0022
for a in range(3):
    o2=[i for i in range(3) if i!=a]
    for s in(1,-1):
        q=np.where(al&(ax==a)&(sg==s))[0]; q=q[np.argsort(d[q],kind='stable')]
        for g in np.split(q,np.where(np.diff(d[q])>EPS)[0]+1):
            ms=np.unique(mr[g])
            if len(ms)<2: continue
            pol=shapely.make_valid(shapely.polygons(P[g][:,:,o2])); by={m:unary_union(pol[mr[g]==m]) for m in ms}
            top=None
            for m in ms[::-1]:
                if top is not None:
                    shapely.prepare(top); k=np.where((mr[g]==m))[0]; k=k[shapely.intersects(top,pol[k])]
                    if len(k):
                        A=shapely.area(shapely.intersection(pol[k],top)); k=k[A>2e-5]
                        # группировать по сетке-хозяину
                        for mi in np.unique(I[g[k],0]):
                            kk=k[I[g[k],0]==mi]; U=unary_union(pol[kk]); rest=U.difference(top); nc+=1
                            drop[mi]|=set(I[g[kk],1].tolist()); dd=float(np.median(d[g[kk]]))
                            for po in getattr(rest,'geoms',[rest]):
                                if po.geom_type!='Polygon' or po.area<4e-6: continue
                                po=po.simplify(1e-5); rings=[np.array(r.coords)[:-1] for r in (po.exterior,*po.interiors)]; v2=np.concatenate(rings); e=ec.triangulate_float64(v2,np.cumsum([len(r) for r in rings]).astype('u4')).reshape(-1,3)
                                if not len(e): continue
                                v3=np.zeros((len(v2),3)); v3[:,o2[0]]=v2[:,0]; v3[:,o2[1]]=v2[:,1]; v3[:,a]=dd; t=v3[e]; nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])[:,a]; e[nn*s<0]=e[nn*s<0][:,::-1]; add[mi].append((v3,e,a,s))
                top=by[m] if top is None else top.union(by[m])
for mi in drop:
    m=ALL[mi]; k=np.ones(len(m[4]),bool); k[list(drop[mi])]=False; ix=[m[4][k]]; v=[m[2]]; nr=[m[3]]; o=len(m[2])
    for v3,e,a,s in add.get(mi,[]): nn=np.zeros_like(v3); nn[:,a]=s; v.append(v3.astype('f4')); nr.append(nn.astype('f4')); ix.append((e+o).astype('u4')); o+=len(v3)
    m[2]=np.concatenate(v); m[3]=np.concatenate(nr); m[4]=np.concatenate(ix)
print('вырезано наложений',nc,round(time.time()-t0),'с',flush=True)
def tiles(ms,w=24.0):                                       # длинные галереи — по участкам, чтобы лампы не перерисовывали тенью всю длину
    for m in ms:
        if m[0].split('__')[0] not in('g01','q0.2','q0.6','sl1','sl2'): yield m; continue
        t=m[2][m[4]]; x=t[:,:,0]; q=np.floor(x.mean(1)/w).astype(int); q[np.ptp(x,axis=1)>w]=99
        for k in np.unique(q): yield [f'{m[0]}__{k+9}',m[1],m[2],m[3],m[4][q==k]]
for k in S: wr(R+f'godot/{k}.glb',list(tiles([m[:5] for m in S[k]])))
# ---- столкновения
from scipy.spatial import ConvexHull
FL=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
ST=[(q[0],q[1],q[2],q[3],q[4],q[5]) for q in O['stairs']]+[(76,64,80,70,18.3,'Л1н')]; RMP=[(min(r[0],r[3]),min(r[1],r[4]),min(r[2],r[5]),max(r[0],r[3]),max(r[1],r[4]),max(r[2],r[5])) for r in W['ramps']+O['ramps']+W['xramps']+O['xr']]
RMP=np.array(RMP); FZ=[0.,-.15,6.,12.,108.,112.8,107.85,-1.95]
CH=collections.defaultdict(list); cnt=collections.Counter()
for fn in('world','out'):
    for g,mat,sol,kind,Q in pickle.load(open(R+f'prim_{fn}.pkl','rb')):
        if g.startswith(('TUN','x')) and g=='x': continue
        lo,hi=Q.min(0),Q.max(0); dd=hi-lo
        if not sol:
            if mat=='gratem' or g=='plat' and False: pass
            z0=max([f for f in FZ if f<=lo[2]+.25],default=-9); 
            if hi[2]-z0<.05: cnt['тонкое на полу']+=1; continue
            if lo[2]-z0>2.7 and g[:4]!='hall' : cnt['высоко']+=1; continue
            if np.sort(dd)[1]<.035: cnt['тонкий прут']+=1; continue
            if np.sort(dd)[2]<.25: cnt['мелочь']+=1; continue
            c=(lo+hi)/2
            # ступени: по ним ведёт пандус
            r=RMP[(c[0]>RMP[:,0]-.1)&(c[0]<RMP[:,3]+.1)&(c[1]>RMP[:,1]-.1)&(c[1]<RMP[:,4]+.1)&(c[2]>RMP[:,2]-.5)&(c[2]<RMP[:,5]+.35)]
            if len(r) and dd[2]<.6: cnt['ступень']+=1; continue
            if dd[1]<1.0 and dd[0]<2.7 and ((c[0]>RMP[:,0]-.1)&(c[0]<RMP[:,3]+.1)&(c[1]>RMP[:,1]-.1)&(c[1]<RMP[:,4]+.1)&(hi[2]>RMP[:,2]-.05)&(hi[2]<RMP[:,5]+.05)).any() and lo[2]<=hi[2]-.2 and mat=='carpet': cnt['ступень']+=1; continue
        if kind=='t': T=Q.reshape(-1,3,3)
        elif kind=='b': 
            T=Q[FL]; c=Q.mean(0); nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); f=((T.mean(1)-c)*nn).sum(1)<0; T[f]=T[f][:,::-1]
        else:
            try: H=ConvexHull(Q)
            except Exception: continue
            T=Q[H.simplices]; nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); f=(nn*H.equations[:,:3]).sum(1)<0; T[f]=T[f][:,::-1]
        cnt['взято '+kind]+=1
        if g=='TUN': CH['TUN'].append(T); continue
        c=(lo+hi)/2; CH['w' if dd.max()>40 else f'{int(c[0]//24)}_{int(c[1]//24)}_{int(c[2]//40)}'].append(T)
for m in ALL:
    if m[5] and m[0].startswith('TERR'): CH['TERR'].append(np.stack([m[2][:,0],-m[2][:,2],m[2][:,1]],1)[m[4]])
idx={}; buf=[]; o=0
for k,v in CH.items():
    T=np.concatenate(v)[:,::-1]; G=np.stack([T[...,0],T[...,2],-T[...,1]],-1).reshape(-1,3)[:, :].astype('<f4'); idx[k]=[o,len(G)]; o+=len(G)*12; buf.append(G.tobytes())
open(R+'godot/coll.bin','wb').write(b''.join(buf)); json.dump(idx,open(R+'godot/coll.json','w')); print(dict(cnt)); print('треугольников столкновений',o//36,'кусков',len(idx),round(time.time()-t0),'с')
