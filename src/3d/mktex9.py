# бесшовные текстуры природы
import numpy as np,cv2
rng=np.random.default_rng(9); N=1024; D='godot/tex/'
def fn(b,seed,lo=1,hi=512):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)*N; k=np.hypot(*np.meshgrid(f,f)); k[0,0]=1; a=k**-b; a[(k<lo)|(k>hi)]=0; x=np.fft.ifft2(a*np.exp(2j*np.pi*r.random((N,N)))).real; x-=x.min(); return (x/x.max()).astype('f4')
def nrm(h,s):
    dx=np.roll(h,-1,1)-np.roll(h,1,1); dy=np.roll(h,-1,0)-np.roll(h,1,0); n=np.dstack([-dx*s,dy*s,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2)[...,None]; return ((n*.5+.5)*255).astype('u1')
def save(n,rgb): cv2.imwrite(D+n+'.png',cv2.cvtColor(np.clip(rgb*255,0,255).astype('u1'),cv2.COLOR_RGB2BGR))
def wrap(draw,img):
    for ox in(-N,0,N):
        for oy in(-N,0,N): draw(img,ox,oy)
def strokes(n,l0,l1,w,ang,seed,base=0.):
    r=np.random.default_rng(seed); im=np.full((N,N),base,'f4'); P=r.random((n,2))*N; A=ang[0]+r.random(n)*(ang[1]-ang[0]); L=l0+r.random(n)*(l1-l0); V=r.random(n)
    for p,a,l,v in zip(P,A,L,V):
        q=p+np.array([np.cos(a),np.sin(a)])*l
        for ox in(0,-N,N):
            for oy in(0,-N,N):
                if max(p[0],q[0])+ox<-2 or min(p[0],q[0])+ox>N+2 or max(p[1],q[1])+oy<-2 or min(p[1],q[1])+oy>N+2: continue
                cv2.line(im,(int((p[0]+ox)*8),int((p[1]+oy)*8)),(int((q[0]+ox)*8),int((q[1]+oy)*8)),float(v),w,cv2.LINE_AA,3)
    return im
# луг: травинки разной яркости, кочки, редкие цветы
g=strokes(26000,14,42,2,(0,6.28),1,.3); n1,n2=fn(1.3,2),fn(1.0,3,8); h=.55*g+.45*n1; c=np.array([.20,.30,.085])*(.45+1.0*h)[...,None]; c=c*(1-.35*n2[...,None])+np.array([.36,.34,.14])*(.35*n2*g)[...,None]
r=np.random.default_rng(4)
for _ in range(260): x,y=r.integers(4,N-4,2); cv2.circle(c,(int(x),int(y)),int(r.integers(1,3)),[(.85,.80,.25),(.85,.85,.82),(.62,.45,.72)][r.integers(3)],-1,cv2.LINE_AA)
save('grass_a',c); cv2.imwrite(D+'grass_n.png',cv2.cvtColor(nrm(cv2.GaussianBlur(h,(0,0),1.2),5),cv2.COLOR_RGB2BGR))
# лесная подстилка: хвоя, мох, ветки
g=strokes(30000,8,26,1,(0,6.28),5,.35); m=np.clip((fn(1.6,6)-.5)*4,0,1); h=.6*g+.4*fn(1.2,7); c=np.array([.17,.115,.065])*(.35+1.1*h)[...,None]; c=c*(1-m[...,None]*.7)+np.array([.10,.17,.045])*(m*(.5+h))[...,None]*.9; s=strokes(120,50,150,5,(0,6.28),8,0); c=c*(1-.6*(s>0)[...,None])+np.array([.13,.10,.07])*(.6*(s>0)*(.5+s))[...,None]
save('floor_a',c); cv2.imwrite(D+'floor_n.png',cv2.cvtColor(nrm(cv2.GaussianBlur(h+.3*s,(0,0),1.2),5),cv2.COLOR_RGB2BGR))
# скала: слои, трещины, лишайник
def vor(n,seed,sy=1.):
    r=np.random.default_rng(seed); P=r.random((n,2))*N; from scipy.spatial import cKDTree
    Q=np.vstack([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); I=np.tile(np.arange(n),9); Q[:,1]*=sy; Y,X=np.mgrid[0:N,0:N]; d,i=cKDTree(Q).query(np.c_[X.ravel(),Y.ravel()*sy],k=2); return (d[:,1]-d[:,0]).reshape(N,N).astype('f4'),I[i[:,0]].reshape(N,N),d[:,0].reshape(N,N).astype('f4')
w1,w2=fn(1.8,11)*70,fn(1.8,12)*70; e1,i1,_=vor(70,13,2.2); e2,i2,_=vor(700,14,1.7); Y,X=np.mgrid[0:N,0:N].astype('f4'); mp=lambda a: cv2.remap(np.tile(a.astype('f4'),(3,3)),X+w1-35+N,Y+w2-35+N,cv2.INTER_LINEAR)
e1,e2=mp(e1),mp(e2); lv=np.random.default_rng(15).random(700)[i2]; lv=cv2.GaussianBlur(mp(lv),(0,0),1.5); h=np.clip(e1/22,0,1)*.45+np.clip(e2/7,0,1)*.25+lv*.35+fn(1.1,16)*.5; h/=h.max(); c=np.array([.40,.385,.36])*(.25+1.05*h)[...,None]; q=np.clip((fn(1.5,17)-.55)*5,0,1)[...,None]; c=c*(1-.4*q)+np.array([.30,.31,.20])*(.4*q)*(.4+h[...,None]); o=np.clip((fn(1.6,18)-.6)*4,0,1)[...,None]; c=c*(1-.35*o)+np.array([.36,.26,.17])*(.35*o)*(.5+h[...,None])
save('rock_a',c); cv2.imwrite(D+'rock_n.png',cv2.cvtColor(nrm(cv2.GaussianBlur(h,(0,0),1.0),7),cv2.COLOR_RGB2BGR))
# щебень и осыпь
e,i,d=vor(5200,21); lv=np.random.default_rng(22).random(5200)[i]; h=np.clip(e/5,0,1)**.6*(.5+.5*lv); c=np.array([.46,.44,.41])*(.22+.95*h)[...,None]*(1+.18*(np.random.default_rng(23).random((5200,3))[i]-.5)); save('scree_a',c); cv2.imwrite(D+'scree_n.png',cv2.cvtColor(nrm(cv2.GaussianBlur(h,(0,0),1.0),4),cv2.COLOR_RGB2BGR))
# ветка ели, крона лиственного дерева, далёкие силуэты, пучок травы — с прозрачностью
def rgba(n,c,a): cv2.imwrite(D+n+'.png',np.dstack([np.clip(c[...,::-1]*255,0,255),np.clip(a*255,0,255)]).astype('u1'))
S=512; A=np.zeros((S,S),'f4'); V=np.zeros((S,S),'f4'); r=np.random.default_rng(31)
def tw(x,y,a,l,lev):
    q=(x+np.cos(a)*l,y+np.sin(a)*l); cv2.line(A,(int(x),int(y)),(int(q[0]),int(q[1])),1.,4 if lev==0 else 2,cv2.LINE_AA); n=int(l/3.2)
    for k in range(n):
        t=(k+.5)/n; px,py=x+(q[0]-x)*t,y+(q[1]-y)*t
        for s_ in(-1,1): b=a+s_*(1.0+.25*r.random()); m=(15 if lev else 12)*(1-.4*t); e=(int(px+np.cos(b)*m),int(py+np.sin(b)*m)); v=float(.45+.55*r.random()); cv2.line(A,(int(px),int(py)),e,1.,2,cv2.LINE_AA); cv2.line(V,(int(px),int(py)),e,v,2,cv2.LINE_AA)
tw(256,508,-np.pi/2,490,0)
for k in range(17):
    t=k/17; y=490-t*430; L=(210*(1-t)**.75+24)*(.85+.3*r.random())
    for s_ in(-1,1): tw(256,y,-np.pi/2+s_*(1.05-.25*t+.1*r.random()),L,1)
c=np.array([.055,.115,.045])*(.45+1.2*V)[...,None]; c[V<=0]=[.08,.055,.035]; rgba('fir',c,A)
A=np.zeros((S,S),'f4'); c=np.zeros((S,S,3),'f4'); c[:]=[.10,.16,.04]
for k in range(1500):
    a=r.random()*6.28; q=236*np.sqrt(r.random())*(.82+.18*np.sin(a*7)); x,y=256+q*np.cos(a),256+q*np.sin(a); an=r.random()*180; v=(.55+.7*r.random())*(1-.25*(y-256)/256); col=tuple(float(t*v) for t in((.15,.25,.055) if r.random()<.75 else (.22,.27,.06))); cv2.ellipse(c,(int(x),int(y)),(int(9+7*r.random()),int(5+3*r.random())),an,0,360,col,-1,cv2.LINE_AA); 
    if r.random()<.72: cv2.ellipse(A,(int(x),int(y)),(14,8),an,0,360,1.,-1,cv2.LINE_AA)
rgba('leafc',c,A)
W=256; A=np.zeros((S,W),'f4'); c=np.zeros((S,W,3),'f4'); c[:]=[.03,.06,.025]          # силуэт ели
for y in range(16,S-22): t=(y-16)/(S-38); jag=.72+.28*((y%26)/26); hw=104*t**.85*jag*(.92+.16*r.random()); cv2.line(A,(int(128-hw),y),(int(128+hw),y),1.,1); xs=np.arange(max(0,int(128-hw)),min(W,int(128+hw))); c[y,xs]=np.array([.045,.095,.038])*(.45+.55*((y%26)/26)+.5*r.random(len(xs)))[:,None]*(1.15-.5*np.abs(xs-128)/110)[:,None]
A[S-24:,122:134]=1; c[S-24:]=[.07,.05,.035]; rgba('firfar',c,A)
A=np.zeros((S,W),'f4'); c=np.zeros((S,W,3),'f4'); c[:]=[.08,.13,.035]
for k in range(1100): a=r.random()*6.28; q=np.sqrt(r.random()); x,y=128+q*104*np.cos(a),200+q*185*np.sin(a); v=(.5+.7*r.random())*(1.15-.55*(y/400)); cv2.circle(c,(int(x),int(y)),8,tuple(float(t*v) for t in(.14,.22,.05)),-1,cv2.LINE_AA); cv2.circle(A,(int(x),int(y)),9,1.,-1)
cv2.rectangle(A,(121,340),(135,S),1.,-1); c[380:]=[.09,.075,.06]; rgba('leaffar',c,A)
A=np.zeros((256,256),'f4'); c=np.zeros((256,256,3),'f4'); c[:]=[.14,.22,.06]
for k in range(70):
    x=128+r.normal()*44; b=x+r.normal()*46; h_=90+150*r.random(); pts=np.array([[x+(b-x)*t*t,255-h_*t] for t in np.linspace(0,1,9)],np.int32); v=.55+.75*r.random(); 
    for j in range(8): cv2.line(A,tuple(map(int,pts[j])),tuple(map(int,pts[j+1])),1.,max(1,4-j//2),cv2.LINE_AA); cv2.line(c,tuple(map(int,pts[j])),tuple(map(int,pts[j+1])),tuple(float(t*v*(.55+.06*j)) for t in(.24,.36,.10)),max(1,5-j//2),cv2.LINE_AA)
rgba('tuft',c,A)
# черепица
Y,X=np.mgrid[0:512,0:512]; row=(Y//64); xx=(X+(row%2)*32)%64; h=((Y%64)/64)*.7+.3; h=h*np.where(xx<3,.35,1.); v=np.random.default_rng(41).random((8,9))[row,((X+(row%2)*32)//64)%8]; c=np.ones((512,512,3))*(.30+.55*h*(.75+.5*v))[...,None]; save('tile_a',c.astype('f4')); cv2.imwrite(D+'tile_n.png',cv2.cvtColor(nrm(h.astype('f4'),2.0),cv2.COLOR_RGB2BGR))
print('ok')
