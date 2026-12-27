import re
o=open('outside.py').read() if False else None
import subprocess; subprocess.run(['python3','mkout8.py'],check=True); s=open('outside.py').read()
def cut(a,b): i=s.index(a); return i,s.index(b,i)
def rep(a,b,new): global s; i,j=cut(a,b); s=s[:i]+new+s[j:]
def R(a,b,n=1): global s; c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
R("import tsns11 as TP, pickle\n","import tsns11 as TP, pickle\nimport land9 as L9\n")
# ---- рельеф
rep("PL=[(-722,45","KIO=[]","PL=[(L9.VC[0]-17,L9.VC[1]-15,L9.VC[0]+17,L9.VC[1]+12,L9.VC[2]-.12,5.0),(-772,43,-737.6,61.5,L9.GH[2]-.12,5.0),(280,-45,300,-25,109.4,9.0),(147,18,177,48,106.55,8.0),(171.5,4.5,178.5,15.5,106.7,5.0),(189.5,4.5,196.5,15.5,106.7,5.0),(31,114,39,122,117.7,4.0),(-745,80,-722,101,-3.80,4.0),(-703,45.5,-662,74.5,ZY-.05,1.0),(60,24,111,88,ZT-.15,16.0)]\n")
rep("def height(x,y):","G='TERR'; KR=","""def height(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); h=L9.roads(x,y,natural(x,y))
    for x0,y0,x1,y1,z,b in PL:
        dx=np.maximum(np.maximum(x0-x,x-x1),0); dy=np.maximum(np.maximum(y0-y,y-y1),0); e=np.hypot(dx,dy); w=sm(e/b)
        if x0==-703: w=np.where((x>x1)|(y<y0)|(y>y1),1,w)
        h=z*(1-w)+h*w
    return h
""")
R("KR=[(q[0]-.3,q[1]-.3,q[2]+.3,q[3]+.3) for q in STAIRS if q[5]!='Л1']+[(70.9,33.9,100.1,78.1)]","KR=[(q[0]-.3,q[1]-.3,q[2]+.3,q[3]+.3) for q in STAIRS if q[5]!='Л1']+[(70.9,33.9,100.1,78.1),(-662.0,50.5,-641.0,69.5)]")
R("min(abs(v-e) for e in E)>.6]","min(abs(v-e) for e in E)>.35]")
R("np.arange(-900,561,4.0),[v for q in KR for v in (q[0],q[2])]","np.arange(-900,561,2.0),[v for q in KR for v in (q[0],q[2])]+[-703.,-702.95]"); R("np.arange(-330,471,4.0),[v for q in KR for v in (q[1],q[3])]","np.arange(-330,471,2.0),[v for q in KR for v in (q[1],q[3])]+[45.45,45.5,74.5,74.55]")
R("|((c[:,0]>-666)&(c[:,0]<-630)&(np.abs(c[:,1]-60)<9)&(vf[:,:,2].min(1)<7.5))","")
rep("fx=np.arange(-3300","G='SECT'","""mx9,my9=np.arange(-1700,1361,10.0),np.arange(-1130,1271,10.0); MX,MY=np.meshgrid(mx9,my9); MZ=natural(MX,MY); inn=(MX>-895)&(MX<555)&(MY>-325)&(MY<465); MZ=np.where(inn,MZ-60,MZ); MZ=np.where((MX<-895)|(MX>555)|(MY<-325)|(MY>465),MZ-.0,MZ)
def midhole(c,vf): return (c[:,0]>-890)&(c[:,0]<550)&(c[:,1]>-320)&(c[:,1]<460)
grid(mx9,my9,MZ,'TERR__mid',False,midhole)
fx=np.arange(-3300,3301,25.0); FX,FY=np.meshgrid(fx,fx); FZ=natural(FX,FY)-1.0
def farhole(c,vf): return (c[:,0]>-1685)&(c[:,0]<1345)&(c[:,1]>-1115)&(c[:,1]<1255)|(vf[:,:,2]<-700).any(1)
grid(fx,fx,FZ,'TERR__far',False,farhole)
# ---------- дороги
def strip(q,off0,off1,dz0,dz1,mat,solid=False,G_='ROADS'):
    global G; g0=G; G=G_; t=np.gradient(q[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; n=np.c_[-t[:,1],t[:,0]]; b=bmesh.new(); A=[b.verts.new((p[0]+m[0]*off0,p[1]+m[1]*off0,p[2]+dz0)) for p,m in zip(q,n)]; B=[b.verts.new((p[0]+m[0]*off1,p[1]+m[1]*off1,p[2]+dz1)) for p,m in zip(q,n)]
    for i in range(len(q)-1): b.faces.new((A[i+1],A[i],B[i],B[i+1]))
    b.normal_update(); b.faces.ensure_lookup_table()
    if b.faces[0].normal.z<0: bmesh.ops.reverse_faces(b,faces=b.faces)
    _add(b,mat,solid); G=g0
ROADQ=[]
for k9,(q,hw,cl,pv) in enumerate(L9.RD):
    q=q.copy(); ok=~np.array([any(a[0]-.2<p[0]<a[2]+.2 and a[1]-.2<p[1]<a[3]+.2 for a in ((-702.8,45,-640,75),(61,25,110,87))) for p in q]); q=q[ok]
    if len(q)<3: continue
    e9=.002*(k9%7); ROADQ.append((q,hw,cl,pv))
    if cl=='2m' and pv=='n':
        for s_ in (-1,1): strip(q,s_*.65-.42,s_*.65+.42,.05+e9,.05+e9,'gravel')
    elif cl=='2m': strip(q,-hw,hw,.03+e9,.03+e9,'asphalt',True)
    else:
        z9={'3m':.035,'4m':.04,'6m':.05,'8m':.055,'css':.06}.get(cl,.05)+e9; strip(q,-hw,hw,z9,z9,'asphalt',True); [strip(q,s_*hw,s_*(hw+.55),z9-.01,-.10,'gravel',True) for s_ in (-1,1)]
        if hw>2.0: [strip(q,s_*(hw-.22)-.05,s_*(hw-.22)+.05,z9+.012,z9+.012,'white') for s_ in (-1,1)]
        if hw>2.6: [strip(q[i:i+3],-.05,.05,z9+.012,z9+.012,'white') for i in range(0,len(q)-3,6)]
        if cl in('3m','4m','6m','css') and len(q)>30:                       # полосатые столбики у дороги, как в Швейцарии
            t9=np.gradient(q[:,:2],axis=0); t9/=np.linalg.norm(t9,axis=1)[:,None]; G='ROADS'
            for i in range(10,len(q)-8,22):
                for s_ in (-1,1): x,y=q[i,0]-t9[i,1]*s_*(hw+.8),q[i,1]+t9[i,0]*s_*(hw+.8); z=q[i,2]; (math.hypot(x,y-75.7)<5 or math.hypot(x+700,y-60)<9) or [box(x-.05,y-.05,z-.3,x+.05,y+.05,z+.95,'white',.01), box(x-.052,y-.052,z+.62,x+.052,y+.052,z+.82,'black')]
""")
# ---- дома: белёный низ, деревянный верх, окна со ставнями, крыша
rep("for kind,mat in (('Wall','housew')","# портал: защитная","""from shapely.geometry import Polygon as SP_, box as sb_; from shapely.ops import unary_union as uu_
import mapbox_earcut as ec9
def facet(o9,u9,g,mat,off,n9,near):
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.02: continue
        r=[np.array(q.coords)[:-1] for q in (p.exterior,*p.interiors)]; v=np.concatenate(r); e=ec9.triangulate_float64(v,np.cumsum([len(q) for q in r]).astype('u4')).reshape(-1,3); b=bmesh.new(); V=[b.verts.new(tuple(o9+u9*a+np.array([0,0,1.])*c+n9*off)) for a,c in v]
        for t in e:
            P=np.array([V[i].co for i in t]); f=t if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),n9)>0 else t[::-1]; b.faces.new([V[i] for i in f])
        _add(b,mat,near)
NW9=0
for iq,q in enumerate(BL['Wall']):
    A=[plan(t) for t in q['t'] if len(t)>2]; m=np.vstack(A); c9=m.mean(0); near=-880<c9[0]<540 and -310<c9[1]<450; G='HSE%d'%(int((c9[0]+4000)//160)*100+int((c9[1]+4000)//160)); pl9={}
    ctr=c9[:2]
    for t in A:
        n=np.cross(t[1]-t[0],t[2]-t[0]); l=np.linalg.norm(n)
        if l<1e-6 or abs(n[2]/l)>.2: continue
        n/=l; n[2]=0; n/=np.linalg.norm(n)
        if np.dot(n[:2],t.mean(0)[:2]-ctr)<0: n=-n
        pl9.setdefault((round(math.atan2(n[1],n[0]),1),round(float(np.dot(n[:2],t[0,:2]-ctr)),1)),[]).append((t,n))
    bz=m[:,2].min(); gz=[float(v) for v in natural(m[:,0],m[:,1])]; g0=min(gz) if near else bz; area=0
    st=['housew','houset','houseb'][iq%3]
    for L_ in pl9.values():
        n9=L_[0][1]; u9=np.array([-n9[1],n9[0],0.]); o9=np.array([*L_[0][0][0][:2],0.]); poly_=uu_([p for p in (SP_([(float(np.dot(p[:2]-o9[:2],u9[:2])),p[2]) for p in t]).buffer(0) for t,_ in L_) if p.area>.01])
        if poly_.is_empty: continue
        a0_,z0_,a1_,z1_=poly_.bounds; base=max(z0_,g0); big=z1_-base>4.2 and a1_-a0_>3
        cutz=base+2.5 if big else z0_+.6; low=poly_.intersection(sb_(-1e3,-1e4,1e3,cutz)); up=poly_.difference(sb_(-1e3,-1e4,1e3,cutz)); W9=[]
        z=base+.95
        while z+1.15<z1_ and a1_-a0_>2.2:
            nn=max(1,int((a1_-a0_-1.0)/2.5)); 
            for i in range(nn):
                u=a0_+(i+.5)*(a1_-a0_)/nn; w=.5 if big else .4; r=sb_(u-w,z,u+w,z+1.15)
                if poly_.buffer(-.35).contains(r) and z>g0+.4: W9.append((u,z,w))
            z+=2.6
        if len(m)<60 and a1_-a0_<5 and not big: W9=W9[:1]
        facet(o9,u9,low,'housep' if big else 'houses',0,n9,near); facet(o9,u9,up,st,.0,n9,near)
        for u,z,w in W9:
            NW9+=1; facet(o9,u9,sb_(u-w-.08,z-.08,u+w+.08,z+1.23),'white',.03,n9,False); [facet(o9,u9,sb_(u+s_-w/2+.03,z,u+s_+w/2-.03,z+1.15),'winglass',.045,n9,False) for s_ in (-w/2,w/2)]
            if big: [facet(o9,u9,sb_(u+s_*(w+.30)-.21,z-.04,u+s_*(w+.30)+.21,z+1.19),('greenstripe','pipered','bark')[iq%3],.05,n9,False) for s_ in (-1,1)]
for iq,q in enumerate(BL['Roof']):
    A=[plan(t) for t in q['t'] if len(t)>2]; m=np.vstack(A); c9=m.mean(0); near=-880<c9[0]<540 and -310<c9[1]<450; G='HSE%d'%(int((c9[0]+4000)//160)*100+int((c9[1]+4000)//160)); b=bmesh.new()
    for t in A:
        t=t.copy(); d=t[:,:2]-c9[:2]; l=np.linalg.norm(d,axis=1)[:,None]+1e-6
        for T_,dz in ((t,0.),(t[::-1],-.0)):
            try: b.faces.new([b.verts.new((p[0],p[1],p[2]+dz)) for p in T_])
            except ValueError: pass
    _add(b,('houser','houser2')[iq%2],near)
print('домов',len(BL['Wall']),'окон',NW9)
""")
# ---- двор у портала
rep("G='yard'; zy=ZY; box(-722,46","def lamp_post(","""G='yard'; zy=ZY; XR=[]; box(-702.8,45.5,zy-1.4,PXM-.1,74.5,zy,'asphalt',solid=True)
for y,s_ in ((45.5,-1),(74.5,1)):                                # подпорные стены по высоте склона
    for k in range(14):
        x0=-703+k*41/14; x1=x0+41/14; h=max(float(natural(np.array([u]),np.array([y+s_*v]))[0]) for u in (x0,(x0+x1)/2,x1) for v in (.4,1.5)); t=max(zy+.9,h+.55); box(x0,min(y,y+s_*.45),zy-1.6,x1,max(y,y+s_*.45),t,'concrete',.02,solid=True); box(x0-.02,min(y-s_*.05,y+s_*.5),t,x1+.02,max(y-s_*.05,y+s_*.5),t+.12,'concrete',.02,solid=True)
for y0,y1 in ((45.05,50.55),(69.45,74.95)):
    h=max(float(natural(np.array([u]),np.array([v]))[0]) for u in (-662,-661) for v in np.linspace(y0,y1,5)); box(PXM-1.0,y0,zy-1.6,PXM,y1,max(h+.6,8.75),'concrete',.02,solid=True)
[box(-700+k*6,59.92,zy+.004,-697+k*6,60.08,zy+.012,'white') for k in range(6)]; [box(-698+k*3.0,69.4,zy+.004,-697.9+k*3.0,74.0,zy+.012,'white') for k in range(9)]
# забор, ворота со шлагбаумом и КПП
for y0,y1 in ((45.5,54.6),(65.4,74.5)):
    n=int((y1-y0)/2.2); [box(-702.94,y0+i*(y1-y0)/n-.04,zy-.3,-702.86,y0+i*(y1-y0)/n+.04,zy+2.3,'steelpaint') for i in range(n+1)]; [box(-702.92,y0,zy+z_,-702.88,y1,zy+z_+.04,'steelpaint') for z_ in (.15,1.2,2.2)]; [box(-702.905,y0+i*.12,zy+.15,-702.895,y0+i*.12+.012,zy+2.2,'steelpaint') for i in range(int((y1-y0)/.12))]; box(-702.93,y0,zy,-702.87,y1,zy+2.2,'glass',solid=True)
G='kpp'; kx0,kx1,ky0,ky1=-701.6,-696.6,50.6,53.8
wall('x',ky0,kx0,kx1,zy,zy+2.8,'concrete','cream',[(-700.7,-697.5,zy+2.2,zy+1.0)]); wall('x',ky1,kx0,kx1,zy,zy+2.8,'cream','concrete',[(-701.1,-698.9,zy+2.2,zy+1.0),(-698.3,-697.2,zy+2.1)]); wall('y',kx0,ky0,ky1,zy,zy+2.8,'concrete','cream',[(51.1,53.3,zy+2.2,zy+1.0)]); wall('y',kx1,ky0,ky1,zy,zy+2.8,'cream','concrete',[(51.1,53.3,zy+2.2,zy+1.0)])
box(kx0-.8,ky0-.8,zy+2.8,kx1+.8,ky1+1.4,zy+3.05,'concrete',.03,solid=True); [box(*q,'glass',solid=True) for q in ((-700.7,ky0-.01,zy+1,-697.5,ky0+.01,zy+2.2),(-701.1,ky1-.01,zy+1,-698.9,ky1+.01,zy+2.2),(kx0-.01,51.1,zy+1,kx0+.01,53.3,zy+2.2),(kx1-.01,51.1,zy+1,kx1+.01,53.3,zy+2.2))]
box(-701.3,53.05,zy,-698.8,53.6,zy+.85,'walnut',.01); [ (box(-700.9+i*.75,53.3,zy+.9,-700.4+i*.75,53.34,zy+1.2,'black'),sign(-700.65+i*.75,53.29,zy+1.05,.46,.27,0,('scr_cam','scr_card')[i],1.0)) for i in (0,1)]; ochair(-700.2,52.3,zy,180); shelf(-697.2,50.76,zy,180,.9,1.9); lampdisc(-699,52.2,zy+2.8,.3,.9,5); sign(-699,ky1+1.42,zy+2.92,3.2,.2,180,'kpp',.4); sign(kx0-.82,52.2,zy+2.92,3.2,.2,270,'kpp',.4); frame('x',ky1,-698.3,-697.2,zy,zy+2.1,'steelpaint'); door('kpp','x',ky1,-698.3,-697.2,zy,2.1,'steel',1,'a',txt='КПП')
box(-700.3,54.75,zy-.3,-699.8,55.1,zy+1.15,'consgrey',.02,solid=True); box(-700.2,64.9,zy-.3,-699.8,65.2,zy+1.05,'consgrey',.02,solid=True)
""")
R("((-672,47,90),(-672,73,-90),(-700,47,90),(-700,73,-90))","((-672,46.6,90),(-672,73.4,-90),(-690,46.6,90),(-690,73.4,-90))")
R("dict(id='gp',p=[px+.9,60,-3.55+DZP],s=[.24,8.0,5.2],mv=[0,0,5.1],r=15,grp='GATE_gp')]","dict(id='gp',p=[px+.9,60,-3.55+DZP],s=[.24,8.0,5.2],mv=[0,0,5.1],r=15,grp='GATE_gp'),dict(id='bar',p=[-700.05,60.0,ZY+1.0],s=[.12,9.6,.12],hl=4.7,mv=[0,0,0],rot=78,r=11,grp='GATE_bar')]")
R("gatemesh('GATE_gw',5.3,3.72,5); gatemesh('GATE_gp',8.0,5.2,7)","gatemesh('GATE_gw',5.3,3.72,5); gatemesh('GATE_gp',8.0,5.2,7)\nG='GATE_bar'; [box(-.05,k*1.0-4.8,-.06,.05,min(k*1.0-3.8,4.8),.06,'red' if k%2 else 'white') for k in range(10)]\nexec(open('furn9.py').read().split('# ---------------------------------------------------------------- ярус −1')[0])")
R("((-706.5,71.2,zy,0),(-703.5,71.2,zy,0),(66,45,zt,0))","((-696.4,71.7,zy,0),(-693.4,71.7,zy,0),(-687.4,71.7,zy,0),(-678.4,71.7,zy,0),(66,45,zt,0),(66,48.2,zt,0) if False else (107.5,60,zt,0))")
R("[-690,64,zy,90]","[-688,64,zy,90]")
R("[[-722,46,zy,-662,74,'Площадка у портала']","[[-703,45.5,zy,-662,74.5,'Площадка у портала'],[kx0,ky0,zy,kx1,ky1,'КПП — пропускной пункт']]+AREAS9+[[0,0,-99,0,0,'x']")
R("# стены Л1 внутри здания\n","# стены Л1 внутри здания\n") if '# стены Л1 внутри здания\n' in s else None
# здание совета: снаружи дерево и камень, внутри мебель
R("for x in (73,75.5,78): [ochair(x,y,z,180) for y in (72,73.4,74.8)]","exec(open('sov9.py').read())")
# ---- новые наземные постройки
R("sg=len(SIGNS); auto('AUTO0')","exec(open('surf9.py').read())\nsg=len(SIGNS); auto('AUTO0')")
# деревья: больше, без тех, что на дорогах
R("T_=T_[np.argsort(dd)][:9000]","T_=T_[np.argsort(dd)]")
R("T_=T_[ok]; dd=","dr,ir=L9.KD.query(T_[:,:2]); ok&=dr>L9.SP[ir,3]+2.6\nT_=T_[ok]; dd=")
R("ok=(T_[:,0]>-890)&(T_[:,0]<550)&(T_[:,1]>-320)&(T_[:,1]<460)","ok=(T_[:,0]>-1400)&(T_[:,0]<1200)&(T_[:,1]>-900)&(T_[:,1]<1000)")
R("hz=HI(np.c_[T_[:,1],T_[:,0]]); TREES","hz=np.where((T_[:,0]>-898)&(T_[:,0]<558)&(T_[:,1]>-328)&(T_[:,1]<468),HI(np.c_[T_[:,1],T_[:,0]]),natural(T_[:,0],T_[:,1])); TREES")
R("ROCKS=[]; HOUSES=[]","GRASS=[]\nfor x0,y0,x1,y1,z_,b_ in PL:\n    g=np.c_[R.uniform(x0-24,x1+24,2600),R.uniform(y0-24,y1+24,2600)]; ing=np.zeros(len(g),bool)\n    for a0_,b0_,a1_,b1_,*_q in PL: ing|=(g[:,0]>a0_-.3)&(g[:,0]<a1_+.3)&(g[:,1]>b0_-.3)&(g[:,1]<b1_+.3)\n    dq_,iq_=L9.KD.query(g); ing|=dq_<L9.SP[iq_,3]+.75; ing|=(g[:,0]>-664)&(g[:,0]<-638)&(np.abs(g[:,1]-60)<11); g=g[~ing]; hh=HI(np.c_[g[:,1],g[:,0]]); GRASS+=[[round(float(a),2),round(float(b),2),round(float(h),2),round(float(R.uniform(0,6.28)),2),round(float(R.uniform(.7,1.5)),2)] for (a,b),h in zip(g,hh)]\nprint('травы',len(GRASS))\nROCKS=[]; HOUSES=[]"); R("trees=TREES,","trees=TREES,grass=GRASS,")
i,j=cut("G='TREE'\n","D8='/home"); s=s[:i]+s[j:]
s=s.replace("'TREE','ROCKM','HOUSE','SECT'","'SECT'")
open('outside.py','w').write(s)
