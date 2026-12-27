import numpy as np, cv2
rng=np.random.default_rng(3); N=1024
def fbm(n,oct=6,base=4,seed=0):
    r=np.random.default_rng(seed); out=np.zeros((n,n),np.float32); a=1
    for o in range(oct):
        k=base*2**o; 
        if k>n: break
        g=r.random((k,k),dtype=np.float32); g=np.pad(g,2,mode='wrap'); s=n//k
        b=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[2*s:2*s+n,2*s:2*s+n]; out+=a*b; a*=.5
    out-=out.min(); return out/out.max()
def normal(h,k):
    gx=np.roll(h,-1,1)-np.roll(h,1,1); gy=np.roll(h,-1,0)-np.roll(h,1,0); n=np.dstack([-gx*k,gy*k,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype(np.uint8)
def save(name,col,rough,h,k):
    cv2.imwrite(f'tex/{name}_a.png',np.clip(col[...,::-1]*255,0,255).astype(np.uint8)); cv2.imwrite(f'tex/{name}_r.png',np.clip(rough*255,0,255).astype(np.uint8)); cv2.imwrite(f'tex/{name}_n.png',normal(h.astype(np.float32),k)[...,::-1])
def C(*c): return np.array(c,np.float32)[None,None]
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N
f1,f2,f3=fbm(N,7,4,1),fbm(N,7,8,2),fbm(N,4,128,3)
# бетон: щиты 1,5x1,5 м (плитка текстуры 3 м), швы, отверстия стяжек, потёки
h=.5+.05*(f1-.5)+.03*(f3-.5); tone=.50+.16*(f1-.5)+.05*(f3-.5)
stre=cv2.resize(fbm(N,5,16,9)[:32],(N,N),interpolation=cv2.INTER_CUBIC); tone-=.05*np.clip(stre-.55,0,1)*2
for i in range(2):
    for ax in (xx,yy):
        d=np.abs(ax-i*.5); d=np.minimum(d,1-d); j=np.exp(-(d*N/2.2)**2); h-=.10*j; tone-=.10*j
    for a in range(2):
        for bx in (.125,.375):
            for by in (.125,.375):
                r=np.hypot(xx-(i*.5+bx),yy-(a*.5+by))*N; m=1/(1+np.exp((r-6)*1.5)); h-=.35*m; tone-=.22*m
bub=(np.random.default_rng(5).random((N,N))>.9992).astype(np.float32); bub=cv2.GaussianBlur(bub,(0,0),1.6)*9; h-=.06*np.clip(bub,0,1); tone-=.05*np.clip(bub,0,1)
save('concrete',tone[...,None]*C(1.0,.985,.95),.80+.12*(f2-.5),h,14)
# покрашенная панель (кремовая) — лёгкая шагрень
save('paint',np.ones((N,N,3))*(.97+.03*f3[...,None]),.52+.08*f1,f3*.5+f2*.1,1.2)
# орех: вертикальные волокна
warp=.05*(fbm(N,4,4,11)-.5); u=xx+warp*np.sin(2*np.pi*yy)*.4
gr=cv2.resize(np.random.default_rng(7).random((8,N),dtype=np.float32),(N,N),interpolation=cv2.INTER_CUBIC); gr=cv2.GaussianBlur(gr,(0,0),.9); gr=(gr-gr.min())/(gr.max()-gr.min())
_s=fbm(N,4,8,12); _s=cv2.resize(np.vstack([_s[:128],_s[:128][::-1]]),(N,N),interpolation=cv2.INTER_CUBIC); ring=.5+.5*np.sin(2*np.pi*(7*xx+1.1*_s))
w=.45*gr+.55*ring; col=(1-w[...,None])*C(.20,.105,.05)+w[...,None]*C(.42,.245,.125); save('walnut',col,.38+.14*(1-gr),gr*.6,2)
# терраццо, плитка 1,2 м с латунным швом
base=np.ones((N,N,3),np.float32)*C(.70,.67,.61); r=np.random.default_rng(8); pal=[(.42,.38,.33),(.85,.82,.76),(.30,.29,.28),(.62,.50,.38),(.78,.74,.66)]
img=(base*255).astype(np.uint8).copy()
for i in range(5200):
    c=r.integers(0,N,2); k=r.integers(3,7); rad=r.uniform(2,8); an=np.sort(r.random(k)*2*np.pi); pts=(c+np.c_[np.cos(an),np.sin(an)]*rad*r.uniform(.6,1,(k,1))).astype(np.int32); p=pal[r.integers(5)]
    for ox in (-N,0,N):
        for oy in (-N,0,N):
            q=pts+[ox,oy]
            if q.max()>0 and q.min()<N: cv2.fillConvexPoly(img,q,[int(v*255) for v in p],cv2.LINE_AA)
t=img.astype(np.float32)/255; e=np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy))*N; m=(e<2.2)[...,None]; t=np.where(m,C(.55,.42,.20),t); save('terrazzo',t*.93,np.where(m[...,0],.35,.22+.08*f1),np.where(m[...,0],.45,.5),2)
# резиновый пол поста, ковролин
save('rubber',(np.ones((N,N))*.115+.03*(f3-.5))[...,None]*C(1,1.03,1.08),.72+.1*f3,f3,1.5)
c=np.random.default_rng(4).random((N,N)).astype(np.float32); c=cv2.GaussianBlur(c,(0,0),1.0); c=(c-c.min())/(c.max()-c.min()); save('carpet',(.7+.6*c)[...,None]*C(.20,.125,.075),np.ones((N,N))*.95,c,3)
# акустическая потолочная плита 0,6 м с перфорацией
h=np.ones((N,N),np.float32); k=32; px=((xx*k)%1-.5); py=((yy*k)%1-.5); ho=(np.hypot(px,py)<.17).astype(np.float32); ed=(e<9).astype(np.float32); ho*=1-(e<40); a=.86-.55*ho-.45*(e<4)+.02*(f3-.5); save('acoustic',a[...,None]*C(1,.985,.945),np.ones((N,N))*.9,1-.5*ho-.4*np.clip(1-e/9,0,1),3)
# шлифованная сталь
br=cv2.resize(np.random.default_rng(6).random((N,8),dtype=np.float32),(N,N),interpolation=cv2.INTER_CUBIC); save('steel',(.60+.07*(br-.5))[...,None]*C(.98,1,1.02),.30+.14*br,br,.5)
# асфальт
s=np.random.default_rng(2).random((N,N)).astype(np.float32); s=cv2.GaussianBlur(s,(0,0),1.3); s=(s-s.min())/(s.max()-s.min()); save('asphalt',(.13+.16*(s-.4)+.05*(f1-.5))[...,None]*C(1,1,1.02),.9-.1*s,s,4)
# решётка
gx=((xx*32)%1<.16)|((yy*10)%1<.07); np.save('/tmp/g.npy',gx); im=np.dstack([np.where(gx,150,0)]*3+[np.where(gx,255,0)]).astype(np.uint8); cv2.imwrite('tex/grate_a.png',im)
# набрызг-бетон: зернистый, с наплывами и мокрыми пятнами (плитка 2,4 м)
g1,g2,g3,g4=fbm(N,7,8,21),fbm(N,4,64,22),fbm(N,3,256,23),fbm(N,5,4,24)
h=.45*g1+.38*g2+.22*g3; tone=.43+.13*(g1-.5)+.16*(g2-.5)+.10*(g3-.5); wet=np.clip((g4-.60)*5,0,1); tone*=1-.17*wet
save('shot',tone[...,None]*C(1.0,.975,.93),.93-.22*wet-.05*g3,h,20)
# оцинковка: крупные кристаллы
r=np.random.default_rng(31); P=r.random((2600,2))*N; V=r.random(2600); lab=np.zeros((N,N),np.float32)
from scipy.spatial import cKDTree
PP=np.vstack([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); VV=np.tile(V,9); _,ix=cKDTree(PP).query(np.c_[(xx*N).ravel(),(yy*N).ravel()]); lab=VV[ix].reshape(N,N).astype(np.float32); lab=cv2.GaussianBlur(lab,(0,0),1.2)
save('galv',(.44+.045*(lab-.5)+.05*(f1-.5))[...,None]*C(.97,1,1.03),.42+.18*lab+.10*f1,lab,.6)
# пол галереи: шлифованный бетон, следы колёс
sc=np.zeros((N,N),np.float32); r=np.random.default_rng(33)
for i in range(260):
    p=r.integers(0,N,2); l=r.integers(30,260); a=r.normal(0,.12); cv2.line(sc,(int(p[0]),int(p[1])),(int(p[0]+l*np.cos(a)),int(p[1]+l*np.sin(a))),float(r.uniform(.2,1)),1,cv2.LINE_AA)
sp=fbm(N,6,4,34); tone=.27+.11*(f1-.5)+.05*(f3-.5)-.05*sc-.045*np.clip((sp-.55)*2.5,0,1)
save('floorc',tone[...,None]*C(1,.985,.95),.50+.22*(f1-.5)+.12*sc-.10*np.clip((sp-.55)*2.5,0,1),.4*f3,.8)
# нержавейка вальцованная: тонкая вертикальная шлифовка, лёгкие разводы; эпоксидный пол
br=cv2.resize(np.random.default_rng(61).random((8,N),dtype=np.float32),(N,N),interpolation=cv2.INTER_CUBIC); save('inox',(.60+.04*(br-.5)+.05*(f1-.5))[...,None]*C(1,1,1.01),.27+.07*br+.10*(f1-.5),br,.4)
save('epoxy',(.40+.03*(f1-.5)+.015*(f3-.5))[...,None]*C(.98,1.0,1.0),.26+.10*(f1-.5)+.05*f3,f1*.3,.6)
print('tex ok')
