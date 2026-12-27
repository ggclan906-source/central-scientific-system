import pickle,numpy as np,cv2
F=pickle.load(open('/home/claude/tsns/geo/tlm/bbw.pkl','rb'))+pickle.load(open('/home/claude/tsns/geo/tlm/bbo.pkl','rb')); RO=pickle.load(open('/home/claude/tsns/geo/tlm/road.pkl','rb')); RV=pickle.load(open('/home/claude/tsns/geo/tlm/river.pkl','rb'))
def mk(name,E0,N1,S,n):
    s=n/S; M=np.zeros((n,n,3),'u1'); T=lambda P: np.round(np.c_[(P[:,0]-E0)*s,(N1-P[:,1])*s]*16).astype(np.int32)
    def poly(kinds,ch,v):
        for (pr,P),a in F:
            if a['OBJEKTART'] in kinds: rs=[T(P[i:j]) for i,j in zip(pr,list(pr[1:])+[len(P)])]; L=np.zeros((n,n),'u1') if False else None; b=M[...,ch].copy(); cv2.fillPoly(b,rs,v,cv2.LINE_AA,4); M[...,ch]=np.maximum(M[...,ch],b)
    poly(('Wald','Gebueschwald'),0,255); poly(('Wald offen','Gehoelzflaeche'),0,170); poly(('Fels','Felsbloecke'),1,255); poly(('Fels locker','Lockergestein','Lockergestein locker','Felsbloecke locker'),1,128)
    b=M[...,2].copy()
    for (pr,P),a in RO:
        o=a['OBJEKTART']; w={'1m':.9,'2m':2.,'3m':3.4,'4m':4.2,'6m':6,'8m':7.5,'10':9}.get(o[:2])
        if w is None or a['KUNSTBAUTE']=='Tunnel': continue
        v=255 if a['BELAGSART']=='Hart' else 120
        if name=='maskn' and o[:2]!='1m': continue                 # у этих дорог есть своя геометрия
        for i,j in zip(pr,list(pr[1:])+[len(P)]): cv2.polylines(b,[T(P[i:j])],False,v,max(1,round(w*s)),cv2.LINE_AA,4)
    M[...,2]=b; M=cv2.GaussianBlur(M,(0,0),1.1); cv2.imwrite(f'godot/tex/{name}.png',M[...,::-1])
mk('maskn',2660000,1172000,2000,2048); mk('maskf',2657000,1176000,7000,4096)
