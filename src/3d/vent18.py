# ================================================================ приток и вытяжка в каждой комнате (расчёт vent15), решётки против проникновения (25.12)
import sys as _s; _s.path.insert(0,'/home/claude/tsns')
FLW=json.load(open('/home/claude/tsns/flow15.json')); BB=_aabb()
def ceil_at(x,y,z,r=.36):                                  # низ потолка над точкой и свободно ли место для решётки
    m=(BB[:,0]<x+r)&(BB[:,3]>x-r)&(BB[:,1]<y+r)&(BB[:,4]>y-r)&(BB[:,5]>z+2.2)&(BB[:,2]<z+13); B=BB[m]
    if not len(B): return None
    lo=B[B[:,2]>z+2.2]; 
    if len(B)!=len(lo): return None
    k=lo[:,2].min(); big=lo[lo[:,2]<k+.02]; full=big[(big[:,0]<=x-r)&(big[:,3]>=x+r)&(big[:,1]<=y-r)&(big[:,4]>=y+r)]
    return float(k) if len(full) and ((full[:,3]-full[:,0])*(full[:,4]-full[:,1])).max()>3 else None
def anem(x,y,z,cl):                                        # приток: круглый диффузор
    t='gold' if cl else 'galv'
    for r0,r1,h in ((.30,.27,.035),(.21,.185,.05),(.12,.10,.062)): lathe(x,y,z-h,((r1,0),(r0,.012),(r0+.012,h)),t if r0>.29 else 'creamtop',36)
    cyl(x,y,z-.07,.05,.02,t,18)
def exg(x,y,z,cl):                                         # вытяжка: квадратная решётка
    t='gold' if cl else 'galv'; box(x-.29,y-.29,z-.012,x+.29,y+.29,z+.004,'black'); [box(*q,t) for q in ((x-.32,y-.32,z-.03,x+.32,y-.28,z),(x-.32,y+.28,z-.03,x+.32,y+.32,z),(x-.32,y-.28,z-.03,x-.28,y+.28,z),(x+.28,y-.28,z-.03,x+.32,y+.28,z))]; [box(x-.28,y-.25+k*.062,z-.026,x+.28,y-.225+k*.062,z-.004,t if k%2==0 else 'creamtop') for k in range(9)]
RP=[]; DONE=set()
GRP={}
for g,m,s,k,P in PRIM: GRP.setdefault(g,[]).append((np.min(P,0),np.max(P,0)))
def grp_at(x,y,z):                                         # к какой группе относится пол под точкой
    best=None
    for g,L in GRP.items():
        if g.startswith(('DOOR','sl')): continue
        for lo,hi in L:
            if lo[0]<=x<=hi[0] and lo[1]<=y<=hi[1] and abs(hi[2]-z)<.02 and (hi-lo)[0]*(hi-lo)[1]>2:
                a=(hi-lo)[0]*(hi-lo)[1]
                if best is None or a<best[0]: best=(a,g)
    return best[1] if best else None
for a in AREAS:
    x0,y0,z,x1,y1,nm=a[:6]
    if round(z) not in(0,6,12) or abs(z-round(z))>.05: continue
    no=nm.split(' ')[0]; f=None
    for k,q in FLW.items():
        n_,t_=k.split('|')
        if t_==str(int(round(z/6))) and (n_==no or q.get('rect') and max(abs(u-v) for u,v in zip(q['rect'],(x0,y0,x1,y1)))<.2): f=q; no=n_
    if f is None or no[0] in 'Л' or no.startswith('0.') and no not in('0.9','0.10') or no in('1','3','3.1','5.1','8.1','8.2','8.3','8.4','8.5','8.6','8.7','8.8','9.1','9.2','4','4.1','10'): continue
    ar=(x1-x0)*(y1-y0); tot_=max(.1,f['S']); sh=min(1,ar/tot_); cl=z>5
    ks=max(1,round(f['s']*sh/320)) if f['s'] else 0; ke=max(1,round(f['e']*sh/320))
    cand=[]
    for i in range(1,40):
        u=x0+.7+(x1-x0-1.4)*((i*.6180339)%1)
        for j in (0,.33,.66):
            v=y0+.7+(y1-y0-1.4)*((i*.754877+j)%1)
            if not (no=='5.2' and u<17.3 and 51.9<v<56.5): cand.append((u,v))       # угол фойе занят кабельной шахтой
    got=[]
    if x1-x0<1.3 or y1-y0<1.3: RP.append(no+':узко'); continue
    want=[]                                                # приток и вытяжка разнесены: приток у дальнего края, вытяжка у двери
    lx,ly=x1-x0,y1-y0; al=lx>=ly
    for kind,n,side in (('s',ks,.30),('e',ke,.72)):
        for i in range(n):
            q=(i+.5)/n; want.append((kind,(x0+lx*q,y0+ly*side) if al else (x0+lx*side,y0+ly*q)))
    G_=grp_at((x0+x1)/2,(y0+y1)/2,round(z)) or grp_at(x0+1,y0+1,round(z))
    if G_ is None: RP.append(no+':группа'); continue
    cnt={'s':0,'e':0}
    for kind,(u,v) in want:
        best=None
        for r in np.arange(0,2.6,.2):
            for t in np.arange(0,6.28,.52):
                p,q=u+r*math.cos(t),v+r*math.sin(t)
                if not(x0+.6<p<x1-.6 and y0+.6<q<y1-.6) or any(math.hypot(p-g[0],q-g[1])<.9 for g in got): continue
                c=ceil_at(p,q,round(z))
                if c: best=(p,q,c); break
                if r==0: break
            if best: break
        if not best: continue
        G=G_; (anem if kind=='s' else exg)(*best,cl); got.append(best); cnt[kind]+=1
    if (ks and not cnt['s']) or not cnt['e']: RP.append(f"{no}:{cnt['s']}/{ks},{cnt['e']}/{ke}")
    DONE.add(no)
print('решётки в комнатах:',len(DONE),'не встали:',RP)
# ---------- защита от проникновения: стальная решётка в трубе, датчик, камера
def rsh(ax,u,c,z0,w,h,lab=True):
    P=lambda u0,u1,v0,v1,z0_,z1_,m,bv=0: box(*((u0,v0,z0_,u1,v1,z1_) if ax=='x' else (v0,u0,z0_,v1,u1,z1_)),m,bv)
    P(u-.09,u+.09,c-w/2-.09,c+w/2+.09,z0-.09,z0+h+.09,'armor',.01); n=max(2,int((w+.1)/.3)); [P(u-.10,u+.10,c-w/2+(i+.5)*w/n-.03,c-w/2+(i+.5)*w/n+.03,z0-.115,z0-.088,'steel') for i in range(n)]
    P(u-.08,u+.08,c-.14,c+.14,z0-.24,z0-.09,'white',.01); P(u-.082,u+.082,c-.02,c+.02,z0-.20,z0-.16,'glow_green')
G='q9.2'; rsh('y',13.0,174.9,3.4,2.6,1.1); rsh('y',13.0,193.0,4.6,2.0,1.05); rsh('y',29.4,190.0,3.0,1.9,1.4); sign(176.95,12.18,2.3,.62,.30,180,'qРШ')
G='q0.2'; rsh('x',62.6,33.1,3.42,1.5,1.0); rsh('x',62.9,30.92,3.42,1.5,1.0); rsh('y',32.6,141.55,2.58,2.3,.38)
G='q0.6'; rsh('x',27.0,33.4,3.65,.9,.7); rsh('x',27.0,30.62,3.65,.9,.7); rsh('x',23.0,33.55,3.85,.5,.5)
G='r3'; rsh('x',128.45,92.0,4.7,6.0,2.4)
for g,xs,ws,hs,xe,we,he in (('q0.3',56.85,.9,.6,61.4,.95,.6),('q0.4',135.2,1.0,.7,139.35,.6,.5)): G=g; rsh('y',36.2,xs,3.75,ws,hs); rsh('y',36.2,xe,3.75,we,he)
