s=open('bak7/outside.py').read()
def cut(a,b): i=s.index(a); return s[i:s.index(b,i)]
head=s[:s.index("R=np.random.default_rng(77)")].replace("ZT=104.0","ZT=108.0")
o=head+r'''
import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import tsns11 as TP, pickle
STAIRS=json.load(open('stairs.json')); R=np.random.default_rng(77); GR=.003; PXM=-662.0; ZY=-1.95; DXP=PXM+600.0; DZP=4.2
from scipy.interpolate import RegularGridInterpolator
Z0=TP.Z0
def fb(x,y,s,octv,seed): return np.zeros_like(x)
def natural(x,y): return TP._H(*TP.world(x,y))-Z0
PL=[(-722,45,-662.2,75,ZY-.05,5.0),(60,24,111,88,ZT-.15,16.0)]                      # площадка у портала; площадка здания совета
KIO=[]                                                                             # домики над лестницами: ровное место перед дверью
for x0,y0,x1,y1,top,no,yf,d in STAIRS:
    if no!='Л1': f=yf-d*5.5; PL.append((x0-1.2,min(f,yf+d*7),x1+1.2,max(f,yf+d*7),top-.05,7.0)); KIO.append((x0,yf,d,top,no))
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def height(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); h=natural(x,y)
    for x0,y0,x1,y1,z,b in PL:
        dx=np.maximum(np.maximum(x0-x,x-x1),0); dy=np.maximum(np.maximum(y0-y,y-y1),0); e=np.hypot(dx,dy); w=sm(e/b)
        if z<0: w=np.where(x>x1,1,w)
        h=z*(1-w)+h*w
    return h
G='TERR'; KR=[(q[0]-.3,q[1]-.3,q[2]+.3,q[3]+.3) for q in STAIRS if q[5]!='Л1']+[(70.9,33.9,100.1,78.1)]; mrg=lambda g,E: np.array(sorted([v for v in g if min(abs(v-e) for e in E)>.6]+sorted(set(E)))); xs=mrg(np.arange(-900,561,4.0),[v for q in KR for v in (q[0],q[2])]); ys=mrg(np.arange(-330,471,4.0),[v for q in KR for v in (q[1],q[3])]); X,Y=np.meshgrid(xs,ys); Zt=height(X,Y); HI=RegularGridInterpolator((ys,xs),Zt,bounds_error=False,fill_value=0)
'''+cut("def grid(xs,ys,Z,name,col,drop=None):","def hole(c,vf):")+r'''
def hole(c,vf): return np.any([(c[:,0]>q[0])&(c[:,0]<q[2])&(c[:,1]>q[1])&(c[:,1]<q[3]) for q in KR],axis=0)|((c[:,0]>-666)&(c[:,0]<-630)&(np.abs(c[:,1]-60)<9)&(vf[:,:,2].min(1)<7.5))
grid(xs,ys,Zt,'TERR__near',True,hole)
fx=np.arange(-3300,3301,40.0); FX,FY=np.meshgrid(fx,fx); FZ=natural(FX,FY); inn=(FX>-880)&(FX<540)&(FY>-310)&(FY<450); FZ=np.where(inn,FZ-200,FZ)
def farhole(c,vf): return (vf[:,:,2].min(1)<-450)|(vf[:,:,2]< -260).any(1)&~((c[:,0]>-1200)&(c[:,0]<800)&(np.abs(c[:,1])<900))
grid(fx,fx,FZ,'TERR__far',False,farhole)
G='SECT'; bx=np.arange(-722,346,6.0); hz=HI(np.c_[np.full_like(bx,112.0),bx]); b=bmesh.new(); lo=[b.verts.new((x,112,-40)) for x in bx]; hi=[b.verts.new((x,112,z)) for x,z in zip(bx,hz)]
for i in range(len(bx)-1): b.faces.new((lo[i],lo[i+1],hi[i+1],hi[i]))
_add(b,'section',False)
# ---------- настоящие дома: swissBUILDINGS3D
BL=pickle.load(open('/home/claude/tsns/geo/bld/b.pkl','rb')); c_,s_=TP._c,TP._s; NB=0
def plan(P): e=P[:,0]-TP.OE; n=P[:,1]-TP.ON; return np.c_[e*c_+n*s_,-e*s_+n*c_,P[:,2]-Z0]
for kind,mat in (('Wall','housew'),('Roof','houser')):
    for q in BL[kind]:
        A=[plan(t) for t in q['t']]; m=np.vstack(A).mean(0); near=-880<m[0]<540 and -310<m[1]<450; b=bmesh.new()
        for t in A:
            if len(t)<3: continue
            for T_ in (t,t[::-1]):
                try: b.faces.new([b.verts.new(p) for p in T_])
                except ValueError: pass
        G='TERR'; _add(b,mat,near); NB+=1
print('домов',len(BL['Wall']))
'''
P=cut("# портал: защитная галерея 16 м и оголовок","G='GATE_bar'")
P=P.replace("G='portal'; px=-600.0; zp=-6.0","G='portal'; px=-600.0; zp=-6.0; zy=-6.15; XF.append(Matrix.Translation((DXP,0,DZP))); LG0=len(LIGHTS)")
P=P.replace("bx_=np.arange(","XF.append(Matrix.Identity(4)); px=PXM\nbx_=np.arange(").replace("BZ=np.maximum(BZ+.06,3.5+","BZ=np.maximum(BZ+.06,3.5+DZP+").replace("grid(bx_,by_,BZ,'TERR__berm',True)","grid(bx_,by_,BZ,'TERR__berm',True); XF.pop(); px=-600.0; G='portal'")
i=P.index("GATES=["); j=P.index("\n",i); P=P[:i]+"XF.pop(); px=PXM; zy=ZY\nGATES=[dict(id='gw',p=[-45.74,60,1.70],s=[.22,5.3,3.72],mv=[0,0,3.75],r=11,grp='GATE_gw'),dict(id='gp',p=[px+.9,60,-3.55+DZP],s=[.24,8.0,5.2],mv=[0,0,5.1],r=15,grp='GATE_gp')]"+P[j:]
o+=P+r'''
G='yard'; zy=ZY; box(-722,46,zy-1.4,PXM-.1,74,zy,'asphalt',solid=True); XR=[]
XR.append([-734,52,-3.25,-722,68,zy]); poly([(-734,52,-3.24),(-722,52,zy+.004),(-722,68,zy+.004),(-734,68,-3.24)][::1],'asphalt')
[box(-716+k*6,59.92,zy+.004,-713+k*6,60.08,zy+.012,'white') for k in range(9)]; [box(-712+k*3.0,69.0,zy+.004,-711.9+k*3.0,73.6,zy+.012,'white') for k in range(8)]
'''
o+=cut("def lamp_post(","for x,y,r_ in ((-612")+"for x,y,r_ in ((-672,47,90),(-672,73,-90),(-700,47,90),(-700,73,-90)): lamp_post(x,y,zy,r_)\n"
o+=cut("# ---------- стеклянные стены","# ================================================================ центр посетителей")
# здание совета по листу 8
o+=r'''
G='plat'; z=ZT; H=3.8; bx0,bx1,by0,by1=71.0,100.0,34.0,78.0
for q in ((61,25,110,33.85),(61,78.15,110,87),(61,33.85,70.85,78.15),(100.15,33.85,110,78.15)): box(q[0],q[1],ZT-1.2,q[2],q[3],ZT-.15,'paving',solid=True)
for q in ((70.85,33.85,100.15,49.9),(70.85,56.0,100.15,64.0),(74.7,49.9,100.15,56.0),(70.85,70.0,100.15,78.15),(70.85,64,76.0,70),(80.0,64,100.15,70)): box(q[0],q[1],ZT-1.0,q[2],q[3],z-.012,'concrete',solid=True)
G='sov'
for q,m in (((74.7,34,86,48),'terrazzo'),((74.7,48,86,58),'terrazzo'),((86,34,100,56),'carpet'),((86,56,100,63),'carpet'),((86,63,100,71.5),'carpet'),((86,71.5,100,78),'carpet'),((71,70,82,78),'carpet'),((71,34,74.7,49.9),'epoxy'),((82,58,86,78),'terrazzo'),((71,56,76,70),'carpet'),((76,58,82,64),'carpet'),((80,64,82,70),'terrazzo'),((74.7,56,76,58),'terrazzo')): box(*q[:2],z-.012,*q[2:],z,m,solid=True)
box(bx0-1.6,by0-1.6,z+H+.04,bx1+1.6,by1+1.6,z+H+.62,'concrete',.05,solid=True); box(bx0-1.65,by0-1.65,z+H+.62,bx1+1.65,by1+1.65,z+H+.74,'darksteel',.02); ceil_ac(bx0,by0,bx1,by1,z+H-.27)
box(70.9,49.6,z+H+.6,75.1,56.2,z+H+3.6,'concrete',.03,solid=True)
box(71.3,49.75,z-.8,74.55,49.95,z+H+.5,'concrete',solid=True); box(71.3,55.85,z-.8,74.55,56.05,z+H+.5,'concrete',solid=True); box(71.2,49.75,z-.8,71.4,56.05,z+H+.5,'concrete',solid=True); box(71.4,52.8,z-.6,74.6,53.0,z+H+.4,'concrete',solid=True)
wall('y',74.7,49.75,56.05,z,z+H,'concrete','walnut',[(cy-.72,cy+.72,z+2.25) for cy in LY],skpos='brass'); landing(z); G='sov'
def ow(ax,c,a,b,s_,ops=()): wall(ax,c,a,b,z,z+H,*(('concrete','cream') if s_<0 else ('cream','concrete')),ops)
ow('y',71,34,78,-1); ow('x',34,71,86,-1,[(78.5,82.0,z+2.6)]); ow('x',78,71,100,1,[(83.3,84.7,z+2.2)]); ow('y',100,56,78,1,[(58,61.4,z+2.6,z+.9),(65,70,z+2.6,z+.9),(73,76.6,z+2.6,z+.9)]); [box(99.99,a,z+.9,100.01,b,z+2.6,'glass',solid=True) for a,b in ((58,61.4),(65,70),(73,76.6))]
glazing('x',34,86.15,99.85,z,z+H-.3,1.96); glazing('y',100,34.15,43.9,z,z+H-.3,1.95); glazing('y',100,46.1,55.85,z,z+H-.3,1.95); box(99.94,43.9,z+2.3,100.06,46.1,z+H-.27,'darksteel',solid=True)
gdoor('sov','x',34,79.25,81.25,z); [box(p,33.99,z,q,34.01,z+2.6,'glass',solid=True) for p,q in ((78.5,79.25),(81.25,82.0))]
cw='cream'
def iw(ax,c,a,b,ops=(),m1=cw,m2=cw): wall(ax,c,a,b,z,z+H-.3,m1,m2,ops,t=.2)
iw('y',86,34,78,[(39,41,z+2.3),(49.5,51.5,z+2.3),(59,60.2,z+2.1),(66,67.2,z+2.1),(74,75.2,z+2.1)],'walnut'); iw('x',48,74.7,86,[(78.5,82,z+2.6)]); iw('y',74.7,34,49.75,[(42,43.2,z+2.1)]); iw('x',56,86,100); iw('x',63,86,100,[(91,92.2,z+2.1)]); iw('x',71.5,86,100,[(91,92.2,z+2.1)])
iw('x',58,76,86,[(77.8,79,z+2.1),(82.8,85.2,z+2.3)]); iw('y',74.7,56.05,58); iw('x',58,74.7,76); iw('y',76,58,64,[(60.6,61.8,z+2.1)]); iw('y',82,58,78,[(66.2,67.6,z+2.2),(73,74.4,z+2.1)]); iw('x',70,71,82,[(72.5,73.7,z+2.1)]); iw('x',64,80.1,82)
for c_n,(ax,c,a,b,h_,t_) in enumerate((('y',86,39,41,2.3,'С.3 Зал заседаний'),('y',86,49.5,51.5,2.3,'С.3 Зал заседаний'),('y',86,59,60.2,2.1,'С.4 Юристы'),('y',86,66,67.2,2.1,'С.5 Совет по связям с общественностью'),('y',86,74,75.2,2.1,'С.6 Научные консультанты'),('y',74.7,42,43.2,2.1,'С.8 Гардероб, санузлы'),('x',63,91,92.2,2.1,'С.4 – С.5'),('x',71.5,91,92.2,2.1,'С.5 – С.6'),('x',58,77.8,79,2.1,'С.11 Охрана'),('x',58,82.8,85.2,2.3,'С.9 Коридор'),('y',76,60.6,61.8,2.1,'С.10 Отдых'),('y',82,66.2,67.6,2.2,'К лестнице Л1'),('y',82,73,74.4,2.1,'С.7 Комната для прессы'),('x',70,72.5,73.7,2.1,'С.7'),('x',78,83.3,84.7,2.2,'Выход наружу'),('y',100,43.9,46.1,2.3,'Запасной выход'))):
    k_='steel' if 'ыход' in t_ or 'Л1' in t_ else 'wood'; frame(ax,c,a,b,z,z+h_,'walnut' if k_=='wood' else 'steelpaint',t=.24 if c not in(78,100) else .34)
    if b-a>1.65: m=(a+b)/2; door(f'sv{c_n}a',ax,c,a,m,z,h_,k_,1,'a',txt=t_,dbl=True,off=.07); door(f'sv{c_n}b',ax,c,m,b,z,h_,k_,1,'b',txt=t_,dbl=True,off=.07)
    else: door(f'sv{c_n}',ax,c,a,b,z,h_,k_,1,'a',txt=t_,off=.07)
# стены Л1 внутри здания
box(75.85,63.85,z,76.15,70.15,z+H,'concrete',solid=True); box(76,69.85,z,80,70.15,z+H,'concrete',solid=True); wall('y',80,64,70.15,z,z+H,'concrete','concrete',[(64.4,65.7,z+2.2)]); box(76,63.85,z,80,64.15,z+H,'concrete',solid=True); frame('y',80,64.4,65.7,z,z+2.2,'steelpaint'); door('n_L1top','y',80,64.4,65.7,z,2.2,'steel',1,'a',txt='Л1 Лестница вниз')
xc,yc_=93.0,45.0
'''
o+=cut("def ringtab2(","for i in range(16):").replace("xc+","xc+")+r'''
for i in range(16):
    a=2*math.pi*(i+.5)/16; ochair(xc+4.35*math.cos(a),yc_+4.35*math.sin(a),z,math.degrees(a)-90)
COLS+=[[xc-2.6,yc_-2.6,z,xc+2.6,yc_+2.6,z+.76],[xc-3.6,yc_-1.2,z,xc+3.6,yc_+1.2,z+.76],[xc-1.2,yc_-3.6,z,xc+1.2,yc_+3.6,z+.76]]; cyl(xc,yc_,z+H-.615,1.8,.02,'glow_warm',80); light(xc,yc_,z+H-1.0,2.6,10,'warm',True)
sign(93,55.88,z+2.0,5.0,1.7,0,'emblem',.35); sign(80.25,47.88,z+3.05,4.2,.42,0,'welcome',.2) if False else None
for x,y in ((88,58.2),(92,58.2),(96,58.2),(88.4,65),(93,65),(97.4,65),(88.4,73.6),(93.6,76),(97.6,73.6)): desk(x,y,z,0,2); ochair(x,y+.85,z,0)
for x in (73,75.5,78): [ochair(x,y,z,180) for y in (72,73.4,74.8)]
sign(76.5,77.84,z+2.0,4.0,1.35,0,'emblem',.35); seat(72,58.4,90,'seat',z); seat(72,60,90,'seat',z); seat(72,65,90,'seat',z); desk(79,61.6,z,180,2); ochair(79,60.7,z,180); plant(75.4,47.3,z,1.8); plant(85.2,35.2,z,1.9); plant(99,34.9,z,2.0); plant(87,55.2,z,1.9)
with at(80.3,44.6,z,0): box(-2.2,-.35,0,2.2,.35,1.08,'walnut',.02); box(-2.3,-.45,1.08,2.3,.42,1.13,'creamtop',.012); col(-2.25,-.42,0,2.25,.42,1.13)
ochair(80.3,45.6,z,0)
for x in (77,80.4,83.8):
    for y in (36.5,41,46,50.5,55.5): lampdisc(x,y,z+H-.27,.42,1.1,7,sh=False)
for x,y in ((88.5,37),(97.5,37),(88.5,53),(97.5,53),(88.5,45),(97.8,45),(89,59.5),(96.5,59.5),(89,67),(96.5,67),(89,74.7),(96.5,74.7),(84,61),(84,66),(84,71),(84,76),(74,74),(79,74),(73.5,59),(73.5,65),(79,61),(81,67),(72.8,38),(72.8,45),(78,67)): lampdisc(x,y,z+H-.27,.38,1.05,6.5,sh=False)
for x,y,r_ in ((108,36,180),(108,76,180),(63,36,0),(63,76,0),(86,27,90),(86,86,-90)): lamp_post(x,y,ZT-.15,r_)
RAMPS.append([78,32.6,ZT-.15,82.5,33.9,ZT]); RAMPS.append([83,79.6,ZT-.15,85,78.1,ZT]); XR.append([100.1,43.6,ZT,101.4,46.4,ZT-.15]); poly([(78,32.6,ZT-.149),(82.5,32.6,ZT-.149),(82.5,33.9,ZT),(78,33.9,ZT)],'paving')
sign(80.25,33.83,z+3.2,6.0,.42,0,'sovhead',.5)
AREAS_T=[[74.7,34,ZT,86,48,'С.1 — Вестибюль, досмотр'],[74.7,48,ZT,86,58,'С.2 — Лифтовой холл'],[86,34,ZT,100,56,'С.3 — Зал заседаний Научного совета'],[86,56,ZT,100,63,'С.4 — Юристы'],[86,63,ZT,100,71.5,'С.5 — Совет по связям с общественностью'],[86,71.5,ZT,100,78,'С.6 — Научные консультанты совета по связям'],[71,70,ZT,82,78,'С.7 — Комната для прессы'],[71,34,ZT,74.7,50,'С.8 — Гардероб, санузлы'],[82,58,ZT,86,78,'С.9 — Коридор'],[71,56,ZT,76,70,'С.10 — Отдых'],[76,58,ZT,82,64,'С.11 — Охрана']]
# ---------- домики над лестницами и оголовки шахт
for x0,yf,d,top,no in KIO:
    G='kio'+no; Yk=lambda v: yf+d*v
    def kb(a,u,z0,b_,v,z1,m,s=True): box(a,min(Yk(u),Yk(v)),z0,b_,max(Yk(u),Yk(v)),z1,m,.02,solid=s)
    for xx in (x0-.15,x0+4.15): kb(xx-.16,-.32,top-3,xx+.16,6.32,top+2.9,'concrete')
    kb(x0-.3,6.0,top-3,x0+4.3,6.33,top+2.9,'concrete'); kb(x0-.6,-1.6,top+2.9,x0+4.6,6.7,top+3.2,'concrete')
    c=yf-d*.16; wall('x',c,x0-.3,x0+4.3,top-.2,top+2.9,'concrete','concrete',[(x0+1.3,x0+2.7,top+2.2)]); kb(x0-.3,-5.4,top-1.5,x0+4.3,-.02,top-.02,'paving'); kb(x0+1.0,-.40,top-.3,x0+3.0,.5,top,'darksteel')
    frame('x',c,x0+1.3,x0+2.7,top,top+2.2,'steelpaint'); door('nt'+no,'x',c,x0+1.3,x0+2.7,top,2.2,'steel',-d,'a',txt=no+' — выход на поверхность' ); sign(x0+3.4,yf-d*.36,top+1.7,.7,.4,0 if d>0 else 180,'q'+no); lamptube(x0+2,Yk(3),top+2.9,1.1,'x',1.2,6,'cool',False); light(x0+2,Yk(-1.2),top+2.5,1.4,6,'warm',False,far=1); box(x0+1.7,min(Yk(-.36),Yk(-.5)),top+2.5,x0+2.3,max(Yk(-.36),Yk(-.5)),top+2.6,'glow_warm')
for no in ('В1','В2','В3'):
    r=next(r for r in TP.R if r['no']==no); x,y=r['x']+r['w']/2,r['y']+r['h']/2; g_=float(HI([[y,x]])[0]); G='vent'; box(x-2.2,y-2.0,g_-3,x+2.2,y+2.0,g_+3.4,'concrete',.04,solid=True); [box(x-2.24,y-1.7,g_+1.2+k*.28,x-2.19,y+1.7,g_+1.35+k*.28,'darksteel') for k in range(7)]; box(x-2.5,y-2.3,g_+3.4,x+2.5,y+2.3,g_+3.6,'concrete',.03)
'''
A=cut("def auto(g):","CARS=["); A=A[:A.index("for i,(x,y,z_,a) in enumerate(((-679.4")]
o+=A+"zt=ZT-.15\nfor i,(x,y,z_,a) in enumerate(((-706.5,71.2,zy,0),(-703.5,71.2,zy,0),(66,45,zt,0))):\n"+cut("    with at(x,y,z_,a): auto('parked')","CARS=[")+"CARS=[[-30.5,58.45,-.15,90],[-690,64,zy,90],[66.0,56,zt,0]]\n"
o+=cut("# ================================================================ участок тоннеля 30 м","n=60000; px_=R.uniform")
o+=r'''
D8='/home/claude/tsns/geo/bld/'; import rasterio
from scipy.ndimage import maximum_filter
T_=[]
for k in ('2660-1170','2660-1171','2661-1170','2661-1171'):
    r=rasterio.open(D8+k+'_dsm.tif'); a=r.read(1)[::2,::2]; n=a.shape[0]; e=r.bounds.left+(np.arange(n)+.5)*(1000/n); q=r.bounds.top-(np.arange(n)+.5)*(1000/n); E,N=np.meshgrid(e,q); h=a-TP._H(E.ravel(),N.ravel()).reshape(E.shape); pk=(maximum_filter(h,5)==h)&(h>5)&(h<42); T_.append(np.c_[E[pk],N[pk],h[pk]])
T_=np.vstack(T_); p=plan(np.c_[T_[:,0],T_[:,1],np.zeros(len(T_))]); T_=np.c_[p[:,0],p[:,1],T_[:,2]]; ok=(T_[:,0]>-890)&(T_[:,0]<550)&(T_[:,1]>-320)&(T_[:,1]<460)
for x0,y0,x1,y1,z_,b_ in PL: ok&=~((T_[:,0]>x0-3)&(T_[:,0]<x1+3)&(T_[:,1]>y0-3)&(T_[:,1]<y1+3))
from shapely.geometry import Point; from shapely import contains_xy; from shapely.ops import unary_union; from shapely.geometry import Polygon
for q in BL['Floor']:
    m=np.vstack([plan(t) for t in q['t']]); x0,y0=m.min(0)[:2]-1.5; x1,y1=m.max(0)[:2]+1.5; ok&=~((T_[:,0]>x0)&(T_[:,0]<x1)&(T_[:,1]>y0)&(T_[:,1]<y1))
T_=T_[ok]; dd=np.minimum(np.hypot(np.maximum(np.maximum(-46-T_[:,0],T_[:,0]-340),0),np.maximum(np.maximum(0-T_[:,1],T_[:,1]-110),0)),np.hypot(T_[:,0]+690,T_[:,1]-60)); T_=T_[np.argsort(dd)][:9000]; print('деревьев по лазерному скану',len(T_))
hz=HI(np.c_[T_[:,1],T_[:,0]]); TREES=[[round(float(a),1),round(float(b_),1),round(float(z_)-.1,2),round(float(h/8.4),2),round(float(R.uniform(0,6.28)),2)] for (a,b_,h),z_ in zip(T_,hz)]
[TCOL.append([t[0]-.25,t[1]-.25,t[2]-.5,t[0]+.25,t[1]+.25,t[2]+3]) for t in TREES if (-20<t[0]<345 and 0<t[1]<115) or (-735<t[0]<-640 and 25<t[1]<95)]
ROCKS=[]; HOUSES=[]; RU=np.zeros((9,2))
AREAS=AREAS_T+[[-722,46,zy,-662,74,'Площадка у портала'],[61,25,ZT-.15,110,87,'Площадка здания совета']]+[[x0-.3,min(yf-d*5.5,yf+d*6.3),top,x0+4.3,max(yf-d*5.5,yf+d*6.3),no+' — выход на поверхность'] for x0,yf,d,top,no in KIO]
POSTS+=[dict(p=[-664.5,54,zy],n='ПОСТ 9 · Портал'),dict(p=[80.3,45.6,ZT],n='Досмотр совета')]
'''+s[s.index("# экспорт\nfor (g_,m,s),b"):].replace("xr=XR,","xr=XR,stairs=STAIRS,").replace("bpy.ops.export_scene.gltf(filepath='godot/out.glb'","import pickle; pickle.dump(PRIM,open('prim_out.pkl','wb'))\nbpy.ops.export_scene.gltf(filepath='raw/out.glb'").replace("areas=AREAS,ramps","areas=AREAS,tcol=TCOL,ramps")
open('outside.py','w').write(o)
