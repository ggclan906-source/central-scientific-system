# ================================================================ розетки
BX26=[(g,np.asarray(P).min(0),np.asarray(P).max(0)) for g,m,s,k,P in PRIM if k in 'b' and m not in('glass','gratem')]
GA26=[q[0] for q in BX26]; LO26=np.array([q[1] for q in BX26]); HI26=np.array([q[2] for q in BX26]); RM26={}
for a in (AREAS if not OUT26 else AR26): RM26.setdefault(round(a[2]),[]).append(a)
nr=nskip=0; DR26=[(d['p'][0],d['p'][1],d['p'][2],d['w']) for d in DOORS]
def face(x,y,z,nx,ny):                                    # лицо стены: идём от комнаты к стене и берём первую поверхность
    p=np.array([x+nx*.62,y+ny*.62]); ax=0 if nx else 1; s=nx or ny; o=1-ax; c=(x,y)
    m=(LO26[:,o]<c[o]-.09)&(HI26[:,o]>c[o]+.09)&(LO26[:,2]<z-.06)&(HI26[:,2]>z+.06)
    if s>0: v=HI26[:,ax]; m&=(v<c[ax]+.62)&(v>c[ax]-.2); i=np.flatnonzero(m); return (None,None) if not len(i) else (float(v[i].max()),GA26[i[v[i].argmax()]])
    v=LO26[:,ax]; m&=(v>c[ax]-.62)&(v<c[ax]+.2); i=np.flatnonzero(m); return (None,None) if not len(i) else (float(v[i].min()),GA26[i[v[i].argmin()]])
STY={0:('creamtop','steelpaint'),1:('gold','black')}
RZ26=[]
def sorted_box26(ax,f,s,x,y,W): q=[0]*4; q[1-ax]=(x,y)[1-ax]-W/2; q[3-ax]=(x,y)[1-ax]+W/2; q[ax],q[2+ax]=sorted((f,f+s*.08)); return q
def rozetka(x,y,z,nx,ny,t,kl):
    global G,nr
    f,g=face(x,y,z,nx,ny)
    if f is None: return False
    ax=0 if nx else 1; s=nx or ny
    if s*(f-(x,y)[ax])>.40 or g.startswith(('DOOR','porog','sl')): return False
    G=g; W,H_=(.16,.085) if t!='сил' else (.13,.17); d=.012 if t!='сил' else .07; pl='gold' if kl else 'red' if t=='сил' else 'creamtop'
    def b(u0,z0,u1,z1,d0,d1,m,bev=0): q=[0]*4; q[1-ax]=(x,y)[1-ax]+u0; q[3-ax]=(x,y)[1-ax]+u1; q[ax],q[2+ax]=sorted((f+s*d0,f+s*d1)); box(q[0],q[1],z0,q[2],q[3],z1,m,bev)
    n=4 if t=='раб' else 2; W=.30 if t=='раб' else W
    b(-W/2,z-H_/2,W/2,z+H_/2,0,d,pl)
    if t=='сил': b(-.045,z-.05,.045,z+.03,d,d+.03,'black')
    else:
        for i in range(n): u=-W/2+.04+i*(W-.08)/(n-1); b(u-.026,z-.026,u+.026,z+.026,d,d+.002,'black' if not(t=='раб' and i>1 or t=='ава') else 'glow_green' if False else ('leaf' if t!='ава' else 'red'))
        if t=='вл': b(-W/2,z+H_/2-.012,W/2,z+H_/2,d,d+.03,'consgrey')
    RZ26.append((*sorted_box26(ax,f,s,x,y,W),z-H_/2,z+H_/2)); nr+=1; return True
for q in EL26['sockets']:
    x,y,z0,t=q['x'],q['y'],q['z'],q['t']
    if OUT26 != (z0<-1 or z0>50): continue                # совет, портал, посетители: снаружи
    kl=z0>5 or z0>100; hh=z0+(.32 if t not in('вл','сил') else 1.15 if t=='вл' else .6)
    if t=='раб': 
        near=[]                                           # у стены — на стену, в середине комнаты — лючок в полу под столом
    c=[a for a in RM26.get(round(z0),[]) if a[0]-.02<=x<=a[3]+.02 and a[1]-.02<=y<=a[4]+.02]; ok=False
    if not c: nskip+=1; continue
    c=min(c,key=lambda a:(a[3]-a[0])*(a[4]-a[1])); D=[(abs(x-c[0]),1,0),(abs(x-c[3]),-1,0),(abs(y-c[1]),0,1),(abs(y-c[4]),0,-1)]; dm,nx,ny=min(D)
    if any(abs(d[2]-z0)<1 and math.hypot(d[0]-x,d[1]-y)<.35 for d in DR26): nskip+=1; continue
    if dm<.9: ok=rozetka(c[0] if nx>0 else c[3] if nx<0 else x,c[1] if ny>0 else c[4] if ny<0 else y,hh,nx,ny,t,kl)
    elif t=='раб': G=next((GA26[i] for i in np.flatnonzero((LO26[:,0]<x)&(HI26[:,0]>x)&(LO26[:,1]<y)&(HI26[:,1]>y)&(np.abs(HI26[:,2]-z0)<.03))),None); ok=G is not None
    if t=='раб' and dm>=.9 and ok: box(x-.15,y-.09,z0+.001,x+.15,y+.09,z0+.012,'gold' if kl else 'steelpaint',.004); [box(x-.12+i*.062,y-.026,z0+.012,x-.12+i*.062+.05,y+.026,z0+.014,('black','black','leaf','leaf')[i]) for i in range(4)]; nr+=1
    nskip+=not ok
