# ================================================================ центр посетителей (связь с общественностью)
G='visit'; z=zy+.15; X0,X1,Y0,Y1=-632,-604,94,109; H=4.0
box(X0-1,Y0-2.5,zy-.4,X1+1,Y1+.5,z-.012,'concrete',solid=True); box(X0,Y0,z-.012,X1,Y1,z,'terrazzo',solid=True); box(X0-1.6,Y0-3.0,z+H+.04,X1+1.6,Y1+.8,z+H+.55,'concrete',.04,solid=True); ceil_pl(X0,Y0,X1,Y1,z+H-.27)
wall('x',Y1,X0,X1,z,z+H,'plaster','plaster',[(-623.1,-621.3,z+2.4),(-614.9,-613.1,z+2.4)]); wall('y',X0,Y0,Y1,z,z+H,'plaster','plaster',[(100.0,101.1,z+2.15)]); wall('y',X1,Y0,Y1,z,z+H,'plaster','plaster',[(95.0,96.0,z+2.15)]); larch('y',X1+.15,99.65,109.0,z,z+H,1)
glazing('x',Y0,X0+.15,X1-.15,z,z+H-.3,1.98,((-619.98,-616.02),)); box(-619.98,Y0-.05,z+2.62,-616.02,Y0+.05,z+H-.3,'darksteel',.004); gdoor('vis','x',Y0,-619,-617,z); [box(*q,'glass',solid=True) for q in ((-619.98,Y0-.01,z,-619,Y0+.01,z+2.6),(-617,Y0-.01,z,-616.02,Y0+.01,z+2.6))]
for x in (X0-.6,-626.5,-621.4,-614.6,-609.5,X1+.6): box(x-.18,Y0-2.4,z-.1,x+.18,Y0-2.04,z+H+.04,'concrete',.02,solid=True)
RAMPS.append([-623+DX9,Y0-3.6+DY9,zy,-613+DX9,Y0-2.5+DY9,z]); poly([(-623,Y0-3.6,zy+.003),(-613,Y0-3.6,zy+.003),(-613,Y0-2.5,z-.01),(-623,Y0-2.5,z-.01)],'concrete')
sign(-618,Y0-3.03,z+H+.30,9.5,.42,0,'vishead',.5); None
with at(-618,Y1-3.2,z,180): box(-2.0,-.3,0,2.0,.3,1.05,'oak',.02); box(-2.08,-.38,1.05,2.08,.36,1.1,'marbleb',.01); box(-.9,-.2,1.1,-.45,-.16,1.4,'black'); col(-2.05,-.35,0,2.05,.35,1.1); [box(-1.9+k*.96,.295,.16,-1.02+k*.96,.312,.94,'oak',.008) for k in range(4)]
ochair(-618,Y1-2.2,z,0,'leather')
for i,(k_,x) in enumerate((('vis1',-629.2),('vis2',-625.4),('info1',-610.6),('info2',-606.8))): sign(x,Y1-.185,z+2.10,3.3,1.85,0,k_,.2); box(x-1.74,Y1-.18,z+1.09,x+1.74,Y1-.15,z+3.11,'oak',.006)
Z2_=Z2; Z2=z; showcase(-627.5,100,0); showcase(-625,100,1); Z2=Z2_
with at(-609.5,100.5,z):                                   # макет горы с комплексом
    box(-2.2,-1.4,0,2.2,1.4,.8,'oak',.015); box(-2.22,-1.42,.8,2.22,1.42,.84,'brass',.006); col(-2.2,-1.4,0,2.2,1.4,1.9)
    gx_=np.linspace(-700,340,60); gy_=np.linspace(72,440,30); GX,GY=np.meshgrid(gx_,gy_); GZ=HI(np.c_[GY.ravel(),GX.ravel()]).reshape(GX.shape); k_=4.2/1050; mx=lambda x:(x+180)*k_; mz=lambda z_:.92+(z_+20)*.0050; my=lambda y:-.05+(y-72)*.0036; mr=lambda y:-.05+(y-108)*.0105
    b=bmesh.new(); vv=[[b.verts.new((mx(GX[j,i]),my(GY[j,i]),min(1.98,mz(GZ[j,i])))) for i in range(60)] for j in range(30)]; [b.faces.new((vv[j][i],vv[j][i+1],vv[j+1][i+1],vv[j+1][i])) for j in range(29) for i in range(59)]; _add(b,'modelgreen',False)
    def skirt(L):
        b=bmesh.new(); hi=[b.verts.new(p) for p in L]; lo=[b.verts.new((p[0],p[1],.84)) for p in L]; [b.faces.new((lo[i],lo[i+1],hi[i+1],hi[i])) for i in range(len(L)-1)]; _add(b,'walnut',False)
    P_=[[tuple(v.co) for v in row] for row in [[type('V',(),dict(co=(mx(GX[j,i]),my(GY[j,i]),min(1.98,mz(GZ[j,i]))))) for i in range(60)] for j in range(30)]]; skirt(P_[0]); skirt(P_[-1][::-1]); skirt([q[-1] for q in P_]); skirt([q[0] for q in P_][::-1])
    rd=[(mx(p[0]),my(p[1]),mz(float(HI((p[1],p[0]))))+.012) for p in L9.RD[-1][0][:0]]
    for x0,y0,z0,x1,y1,z1,m in ((-662,56,-3,-46,64,5,'cream'),(-46,56,0,198,64,6,'creamtop'),(20,82,0,68,106,18,'red'),(90,82,0,130,106,10,'pipeblue'),(56,60,6,156,64,10,'cream'),(63,48,6,110,60,10,'creamtop'),(72,60,12,156,64,16,'cream'),(78,48,12,104,60,16,'creamtop'),(71,52,0,78,56,104,'steel'),(22,30,102,140,106,104,'consgrey'),(71,46,104,100,76,110,'walnut'),(144,34,0,196,56,6,'yellow'),(-36,34,0,16,56,6,'yellow'),(208,40,0,238,94,5,'cream'),(242,40,0,272,94,5,'cream'),(300,40,0,330,94,5,'cream')): box(mx(x0),mr(y0),mz(z0),mx(x1),mr(y1),mz(z1),m,.001)
    box(mx(-690),mr(20),.842,mx(-600),mr(104),.90,'consgrey',.001) if False else None
    for s_ in (-1,1): box(-2.18,s_*1.38-.004,.84,2.18,s_*1.38+.004,2.02,'glass'); box(s_*2.18-.004,-1.38,.84,s_*2.18+.004,1.38,2.02,'glass')
# П1 консультанты по связям с общественностью: пристройка с запада
ax0,ay0,ay1,ah=-637.0,96.5,107.5,3.2
frame('y',X0,100.0,101.1,z,z+2.15,'oak'); door('pr','y',X0,100.0,101.1,z,2.15,'oak',-1,'a',txt='Комнаты для прессы П1–П5'); sign(X0+.17,101.75,z+1.5,.5,.3,90,'qПП')
Nv=ns10; wains,casing2,simplecorn,spans,pot,arm,pic,xdesk,soft,shelf_,rug,lathe,lowcab=[Nv[k] for k in('wains','casing2','simplecorn','spans','pot','arm','pic','xdesk','soft','shelf_','rug','lathe','lowcab')]
def stol(x,y): lathe(x,y,0,((.22,0),(.22,.02),(.03,.05),(.03,.48),(.27,.51),(.27,.54)),'oak',32); box(x-.2,y-.12,.54,x-.02,y+.1,.546,'paper'); box(x+.02,y-.05,.54,x+.2,y+.16,.545,'paper2')
def emb(x,y,zz,w,h): box(x-w/2-.18,y+.004,zz-h/2-.14,x+w/2+.18,y+.03,zz+h/2+.14,'oak',.006); sign(x,y,zz,w,h,0,'emblem',.35)
XF.append(XF[-1]@Matrix.Translation((0,0,z)))
# зал
G='visit'
for ax,c,s_,a,b_,op in (('x',Y1-.15,-1,X0+.15,X1-.15,[(-623.1,-621.3),(-614.9,-613.1)]),('y',X0+.15,1,Y0+.15,Y1-.15,[(100.0,101.1)]),('y',X1-.15,-1,Y0+.15,Y1-.15,[(95.0,96.0)])):
    [wains(ax,c,s_,p,q) for p,q in spans(a,b_,op,.10)]; simplecorn(ax,c,s_,a,b_,H-.27)
casing2('y',X0+.15,1,100.0,101.1,2.15)
box(-619.0,94.5,0,-617.0,104.9,.028,'runner'); [box(x-.03,94.5,.028,x+.03,104.9,.032,'gold') for x in (-618.85,-617.15)]
emb(-618,Y1-.185,2.35,4.4,1.4); lathe(-619.5,105.75,1.1,((.07,0),(.07,.015),(.016,.03),(.012,.28)),'gold',18); box(-619.66,105.67,1.37,-619.34,105.83,1.44,'greenglass',.03,seg=3)
for x0 in (-624.2,-611.8):                                 # две группы кресел у окон: лицом друг к другу
    rug(x0-2.0,95.0,x0+2.0,98.4,0); arm(x0-1.35,96.7,90); arm(x0+1.35,96.7,-90); arm(x0,97.95,0); stol(x0,96.6)
shelf_(X0+.17,104.8,0,90,3.4); soft(X1-.58,105.4,0,-90,3); stol(X1-1.7,105.4); pic('y',X1-.15,-1,105.4,2.1,3.0,'alps4'); pic('y',X1-.15,-1,98.2,2.1,3.0,'alps2'); pic('y',X0+.15,1,96.9,2.0,2.4,'alps3')
[pot(x,y,h) for x,y,h in ((-631.3,94.8,1.6),(-631.3,108.3,1.4))]
XF.pop(); G='visit1'; sign(X0+.17,101.75,z+1.5,.5,.3,90,'qПП') if False else None
G='visit'
for x in (-628,-623,-618,-613,-608):
    for y in (97,101.5,106): lampop(x,y,z+H-.27,.32,1.4,7,sh=(y==101.5 and x in(-623,-613)))
