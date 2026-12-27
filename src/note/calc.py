import sys,math,json; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo','/tmp/ghn/src/maps']
import numpy as np, tsns13 as T
from skimage.graph import MCP_Geometric
D={}
exec(open('/home/claude/tsns/vent18s.py').read().split("if __name__=='__main__':")[0]) if 'Q' not in globals() else None
import tsns13 as T
D={}
src=open('/tmp/ghn/src/maps/evac13.py').read().split("if __name__")[0].replace("m=MCP_Geometric(C); F,_=m.find_costs(st); F=np.where(np.isfinite(F),F*S,np.nan); return F,(x0,x1,y0,y1),C","return st,C,(x0,x1,y0,y1)")
G_={}; exec(src,G_); field=G_['field']; S_=.25
# --- эвакуация
EV={}; MAPS={}
for t in range(3):
    st,C,e=field(t); st=list(dict.fromkeys(st))
    def run(st):
        m=MCP_Geometric(C); F,_=m.find_costs(st); return m,np.where(np.isfinite(F),F*S_,np.nan)
    xy=[(e[0]+j*S_,e[2]+i*S_) for i,j in st]
    # выходы одной лестницы объединяю
    grp=[]
    for p in xy:
        s=min((r for r in T.R if r['kind']=='stair'),key=lambda r:math.hypot(r['x']+r['w']/2-p[0],r['y']+r['h']/2-p[1])); g=s['no']
        if t==0 and p[0]<-40: g='тоннель'
        grp.append(g)
    peo=[]
    for r in T.R:
        if r['tier']!=t or r['kind'] not in('room','corr'): continue
        n=sum(q['n'] for (no,tt),q in Q.items() if tt==t and (no==r['no'] or no.startswith(r['no']+'.') and r['no'].startswith('Д')))
        peo.append((r,n))
    def scen(cl):
        keep=[k for k,g in enumerate(grp) if g!=cl]; m,F=run([st[k] for k in keep]); L={}; far=(0,'')
        dist={}
        for r,n in peo:
            a,b=int((r['y']-e[2])/S_),int((r['x']-e[0])/S_); f=F[a+1:a+int(r['h']/S_)-1,b+1:b+int(r['w']/S_)-1]
            if not np.isfinite(f).any(): continue
            d=float(np.nanmax(f)); dist[r['no']]=d
            if n:
                i=np.unravel_index(np.nanargmax(np.where(np.isfinite(f),f,-1)),f.shape); p=m.traceback((a+1+i[0],b+1+i[1]))[0]
                g=grp[st.index(tuple(p))]; L.setdefault(g,[0,0]); L[g][0]+=n; L[g][1]=max(L[g][1],d)
        W={'Л1':1.4,'Л2':1.4,'Л3':1.3,'Л4':1.4*2,'Л6':1.4,'Л7':1.4,'Л8':1.4,'тоннель':5}
        tm={g:max(d/1.2, 0)+0 if n==0 else max(d/1.2, n/((W[g]-.3)*1.3)+15) for g,(n,d) in L.items()}
        return dist,L,tm,F
    base=scen(None); worst=max(((g,scen(g)) for g in set(grp)),key=lambda q:max(q[1][2].values()))
    EV[t]=dict(n=sum(n for _,n in peo),dist=base[0],load={g:(n,round(d)) for g,(n,d) in base[1].items()},t=round(max(base[2].values())),wg=worst[0],wt=round(max(worst[1][2].values())),wd=round(max(d for n,d in worst[1][1].values())),wload={g:(n,round(d)) for g,(n,d) in worst[1][1].items()})
    MAPS[t]=(base[3],e,xy,grp)
np.save('maps.npy',np.array([MAPS],dtype=object),allow_pickle=True)
D['ev']=EV
# --- объёмы выработок: вокселы 0,5 м
nx,ny,nz=int((230+50)*2),int((118-4)*2),int(26*2); V=np.zeros((nx,ny,nz),bool); 
def put(V,x0,y0,z0,x1,y1,z1): V[max(0,int((x0+50)*2)):int((x1+50)*2),max(0,int((y0-4)*2)):int((y1-4)*2),max(0,int((z0+2)*2)):int((z1+2)*2)]=1
net=0; up=0
for r in T.R:
    if r['kind'] in('stair','shaft','lift'): continue
    h=r['hgt'] or 3.2; net+=r['w']*r['h']*h; put(V,r['x']-.5,r['y']-.5,r['z0']-.5,r['x']+r['w']+.5,r['y']+r['h']+.5,r['z0']+h+(.5 if min(r['w'],r['h'])<9 else min(13 if r['no'][0]=='Д' else 99,r['w'],r['h'])*.10))
put(V,134,100,0,156,113,8.5)
# заполнить прослойки камня тоньше 3 м по вертикали
W=V.copy()
for g in range(1,7): W[:,:,g:-7]|=False
idx=np.argwhere(V.any(2))
for i,j in idx:
    c=V[i,j]; z=np.flatnonzero(c)
    for a,b in zip(z,z[1:]):
        if 1<b-a<=7: W[i,j,a:b]=1
D['net']=round(net); D['v0']=round(V.sum()/8); D['v1']=round(W.sum()/8); D['fill']=round((W.sum()-V.sum())/8)
sh=0
for r in T.R:
    if r['kind'] in('stair','shaft','lift') :
        H={'В6':16,'В7':16}.get(r['no'],T.STAIR.get(r['no'],{}).get('rise',108)); sh+=(r['w']+.8)*(r['h']+.8)*H
D['shafts']=round(sh); D['tunnel_len']=616; D['tunnel']=round(616*(9*6.3*.92))
D['ex']=D['v1']+D['shafts']+D['tunnel']; D['ex_over']=round(D['ex']*1.05)
D['area']=round(sum(r['w']*r['h'] for r in T.R if r['kind'] in('room','corr','conn','pass')))
surf=0; w=W
surf=sum(np.logical_xor(w.take(range(1,w.shape[a]),a),w.take(range(0,w.shape[a]-1),a)).sum() for a in range(3))*.25; D['rocksurf']=round(surf+ sum(2*(r['w']+r['h'])*108 for r in T.R if r['kind'] in('stair','shaft','lift')) + 616*22)
# --- Q
def Qv(R,Jn,Jr,Ja,Jw,SRF): return R/Jn*Jr/Ja*Jw/SRF
D['Q']={k:Qv(*v) for k,v in dict(good=(85,9,2,1,1,1),mid=(70,12,1.5,1,.66,1),bad=(40,12,1.5,2,.66,1.5)).items()}
D['P']={k:200/(2 if k=='good' else 1.5)*q**(-1/3) for k,q in D['Q'].items()}
D['bolt']={n:(B,H,2+.15*B/.8,2+.15*H/.8) for n,B,H in (('1',24,18),('3',24,10),('5',28,17),('8.3',14,8),('0.1',8,5.5),('Д1',13,4.5),('9.1',18,6),('10',18,5))}
def pil(wp,hp,trib,sv,ucs=120): 
    C=max(0,.46*math.log10(wp/hp+.75))**(1.4/(wp/hp)) if wp/hp+.75>1 else 0; k=math.tan(math.acos((1-C)/(1+C))); return sv*(1+trib/wp),.44*ucs*(.68+.52*k)
D['pil']={'3–3.1':pil(4,10,32,2.9),'8.1–8.2':pil(4,6,9,2.9),'8.2–8.3':pil(4,8,11,2.9),'1–0.1':pil(18,18,16,2.9),'7.x–1':pil(8,18,17,2.9)}
R=(14**2+36)/12; D['arch']=(R,.1*R,.1*R/.35)
# --- дым
def plume(Qk,z): qc=.7*Qk; m=.071*qc**(1/3)*z**(5/3)+.0018*qc; dT=qc/m/1.005; rho=1.2*293/(293+dT); return m,dT,m/rho*3600
D['smoke']={'комната 2,5 МВт':plume(2500,2.5),'зал 5, 1 МВт, z=8':plume(1000,8),'галерея 5 МВт z=3':plume(5000,3),'архив 2.5 z=3':plume(2500,3)}
D['stair_air']=1.4*2.1*1*3600+.83*.06*50**.5*3600
# --- тепло
P=1776; surf_=35.1+17+38+13; inn=P-surf_; ppl=sum(EV[t]['n'] for t in EV)*.1
D['heat']=dict(inn=inn,ppl=ppl,tot=inn+ppl,air=(inn+ppl)/(.34*12)*1000,flow=(inn+ppl)/(4.19*6),winter_air=.34*98200*30/1000,rec=.34*98200*30/1000*.3)
# --- радон
A=D['rocksurf']; D['radon']=(A,.02*A/(98200/3600))
# --- земля
rho=5000; Af=sum(r['w']*r['h'] for r in T.R if r['tier']==0 and r['kind']!='stair'); D['earth']=(Af,rho/4*(math.pi/Af)**.5)
# слаботочка
a=D['area']; D['lv']=dict(area=a,smoke=round(a/45),spk=round(a/35),mcp=len([d for d in T.DOORS if d['ty']=='Э1'])*2+round(sum(max(r['w'],r['h']) for r in T.R if r['kind']=='corr')/40)*2,doors=len(T.DOORS))
json.dump(D,open('calc.json','w'),ensure_ascii=False,indent=1,default=float); print(json.dumps({k:v for k,v in D.items() if k!='ev'},ensure_ascii=False,indent=0,default=float)); 
for t in EV: q=dict(EV[t]); q['dist']={k:round(v) for k,v in q['dist'].items() if v>49}; print(t,q)
