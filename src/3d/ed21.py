def S(t,a,c,k=1): assert t.count(a)==k,(t.count(a),a[:110]); return t.replace(a,c)
l=open('land9.py').read()
l=S(l,"SP=np.vstack([np.c_[r[0],np.full(len(r[0]),r[1])","""# ---------- тропы обходят новый периметр совета (26.12)
from shapely.geometry import Polygon as _Pg, Point as _Pt
FC21=[(-26,40),(-26,62),(0,62),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(213,101),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(6,15.5)]
_in=_Pg(FC21).buffer(1.5); _new=[]
for r in list(RD):
    if r[2]!='2m': continue
    k=np.array([_in.contains(_Pt(p[0],p[1])) for p in r[0]])
    if not k.any(): continue
    RD.pop(next(i for i,q in enumerate(RD) if q is r)); s=0; idx=np.where(~k)[0]
    for part in (np.split(idx,np.where(np.diff(idx)>1)[0]+1) if len(idx) else []):
        if len(part)>3: RD.append([r[0][part],r[1],r[2],r[3]])
_z=lambda x,y: float(np.vstack([q[0] for q in RD if q[2]=='2m'])[np.argmin(np.hypot(np.vstack([q[0] for q in RD if q[2]=='2m'])[:,0]-x,np.vstack([q[0] for q in RD if q[2]=='2m'])[:,1]-y))][2])
_n=lambda x,y: float(nat(np.array([x]),np.array([y]))[0])
own([(29,9.5),(5,10.5),(-30.5,37),(-30.5,66),(-19,85)],2.2,'2m',[(29,9.5,_n(29,9.5)),(-19,85,_n(-19,85))],'n'); own([(-12,87),(3,102),(20,106.5),(33.5,107)],2.2,'2m',[(-12,87,_n(-12,87)),(33.5,107,_n(33.5,107))],'n')
SP=np.vstack([np.c_[r[0],np.full(len(r[0]),r[1])"""); open('land9.py','w').write(l)
p=open('perim19.py').read()
i=p.index("FC19=["); j=p.index("; FV19=["); p=p[:i]+"FC19=L9.FC21; GX,GY=0.0,72.2"+p[j:]
p=S(p,"fence(FC19,g='ogrC',closed=False)","""WK=[('kalL8','x',15.5,15.4,16.5),('kalL7','y',213,60,61.1),('kalL4','x',101,204,205.1)]      # калитки у лестниц: изнутри открываются без ключа
def seg(P): fence(P,g='ogrC',closed=False)
seg([(0,75.6+1.35),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(203.9,101)]); seg([(205.2,101),(213,101),(213,61.2)]); seg([(213,59.9),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(16.6,15.5)]); seg([(15.3,15.5),(6,15.5),(-26,40),(-26,62),(0,62),(0,68.8)])
for i_,ax,c,a,b in WK:
    G='ogrC'; m_=(a+b)/2; z_=float(HI((c,m_))) if ax=='x' else float(HI((m_,c))); B_=lambda u0,u1,z0,z1,m,w=.05,s=False: box(*((u0,c-w,z0,u1,c+w,z1) if ax=='x' else (c-w,u0,z0,c+w,u1,z1)),m,solid=s)
    B_(a-.10,a,z_-.7,z_+2.45,'darksteel',s=True); B_(b,b+.10,z_-.7,z_+2.45,'darksteel',s=True); B_(a-.1,b+.1,z_+2.14,z_+2.28,'darksteel'); B_(a-.7,b+.7,z_-.7,z_+.02,'concrete',.75,True); door(i_,ax,c,a,b,z_+.02,2.12,'steel',1,'a',txt='Калитка: выход от лестницы')""")
p=S(p,"NC=cams(FC19,108,52,'ogrC')","NC=cams(FC19+FC19[:1],100,55,'ogrC')")
p=S(p,"G='ogrC'; zc=float(HI((56.5,44.0))); zp=float(HI((63,48.0)))","G='ogrC'; zc=float(HI((GY,GX))); zp=float(HI((GY+6.4,GX+4))); XF.append(XF[-1]@Matrix.Translation((GX-44,GY-56.6,0)))")
p=S(p,"p=[44.35,56.5,zc+1.25]","p=[GX+.35,GY-.1,zc+1.25]")
p=S(p,"G='GATE_gc'; [box(","XF.append(Matrix.Identity(4)); G='GATE_gc'; [box("); p=S(p,"'yellow',.01)\nG='kppC'","'yellow',.01); XF.pop()\nG='kppC'")
p=S(p,"AREAS9.append([a0,b0,q,a1,b1,'КПП-С — пост охраны Научного совета']); POSTS.append(dict(p=[48.8,60.8,zp],n='КПП-С · Научный совет')); lamp_post(46.2,66.6,zp-.1,-90); G='ogrC'","XF.pop(); AREAS9.append([a0+GX-44,b0+GY-56.6,q,a1+GX-44,b1+GY-56.6,'КПП-С — пост охраны Научного совета']); POSTS.append(dict(p=[GX+4.8,GY+4.2,zp],n='КПП-С · Научный совет')); lamp_post(GX+2.2,GY+10,zp-.1,-90); G='ogrC'")
open('perim19.py','w').write(p)
m=open('mkout17.py').read(); m=S(m,"_zc=float(L9.roads(np.array([48.]),np.array([56.6]),natural(np.array([48.]),np.array([56.6])))[0])","_zc=float(L9.roads(np.array([4.]),np.array([70.5]),natural(np.array([4.]),np.array([70.5])))[0])"); m=S(m,"(43.0,59.9,53.5,66,_zc,2.0)","(-1.0,75.6,9.5,81.8,_zc,2.0)")
m+="""
s=open('outside.py').read(); a="m=np.vstack(A); c9=m.mean(0);"; assert s.count(a)>=2; s=s.replace(a,"m=np.vstack(A); c9=m.mean(0)\\n    if abs(c9[0]-187)<4 and abs(c9[1]-107)<4: continue          # сарай выкуплен и снесён\\n   "); open('outside.py','w').write(s)
"""; open('mkout17.py','w').write(m)
# ---------- станции 9.3 и 9.4
t=open('../tsns/tsns11.py').read(); t=S(t,"room('11', 'Убежище и резервный пункт управления', 62, 10, 30, 16, 'Жизнеобеспечение', 0, 4)","room('11', 'Водная станция и насосная стоков', 62, 10, 30, 16, 'Жизнеобеспечение', 0, 5.4)"); t=S(t,"'Шлюз убежища'","'Тамбур водной станции'"); open('../tsns/tsns11.py','w').write(t)
f=open('furn9.py').read(); i=f.index("G='q11'"); j=f.index("G='q10'",i); f=f[:i]+f[j:]; open('furn9.py','w').write(f)
b=open('build.py').read(); b=S(b,"exec(open('gaz18.py').read())","exec(open('gaz18.py').read())\nexec(open('voda21.py').read())"); open('build.py','w').write(b)
n=open('new8.py').read(); n=S(n,"'КПП-С':'","'9.3':'Водная станция','9.4':'Насосная стоков','ПДВ':'Дренажные насосы: вода из скалы','КПП-С':'"); open('new8.py','w').write(n)
