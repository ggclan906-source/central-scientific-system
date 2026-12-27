import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np
TD=sys.modules.get('tsns13') or __import__('tsns13')
from skimage.graph import MCP_Geometric
S=.25
PASS=[]
def field(t):
    x0,x1,y0,y1=-48,336,6,118; nx,ny=int((x1-x0)/S),int((y1-y0)/S); C=np.full((ny,nx),-1.); 
    ij=lambda x,y:(int(round((y-y0)/S)),int(round((x-x0)/S)))
    for r,k in TD.rooms_on(t):
        if k=='own' or r['kind'] in('stair',):
            a,b=ij(r['x'],r['y']); c,d=ij(r['x']+r['w'],r['y']+r['h']); C[a:c,b:d]=1
    for w in TD.walls():
        if w['tier']!=t or w['z'][0]>TD.TIERS[t][2]+1: continue
        a,b=ij(w['s'][0],w['s'][1]); c,d=ij(w['s'][2],w['s'][3])
        if a==c: C[max(a-1,0):a+1,b:d]=-1
        else: C[a:c,max(b-1,0):b+1]=-1
    st=[]
    if t==0:
        for r in TD.R:                                   # насквозь через энергоотсеки не ходят: каждая половина выходит в свою галерею
            if r['no'].startswith('8.'): a,b=ij(r['x'],45); c,d=ij(r['x']+r['w'],45.6); C[a:c,b:d]=-1
    for o in TD.O:                                       # двери защищённых проходов = начало лестницы; ворота в тоннель = выход
        s=o['seg']; mx,my=(s[0]+s[2])/2,(s[1]+s[3])/2
        if o['tier']==t and o['typ']=='door' and ((abs(mx-16.5)<.1 and my==64) or (t==0 and (mx,my) in ((203,34),(-46,60),(198,57.7)) ) or (t==0 and abs(mx-162)<.1 and abs(my-89.9)<.1)): p=ij(mx,my); st.append(p); C[p]=1
        if o['tier']==t==2 and o['typ']=='door' and (abs(mx-200)<.1 and my==60 or mx in(188,192) and abs(my-92.7)<.1): p=ij(mx,my); st.append(p); C[p]=1
    for r in TD.R:
        if r['kind']=='stair' and (r['tier']==t or r['tier']==0 and r['hgt']>10):
            a,b=ij(r['x']+r['w']/2,r['y']+r['h']/2); 
            door=[o for o in TD.O if o['tier']==t and o['typ']=='door' and min(o['seg'][0],o['seg'][2])>=r['x']-.1 and max(o['seg'][0],o['seg'][2])<=r['x']+r['w']+.1 and min(o['seg'][1],o['seg'][3])>=r['y']-.1 and max(o['seg'][1],o['seg'][3])<=r['y']+r['h']+.1]
            for o in door: s=o['seg']; p=ij((s[0]+s[2])/2,(s[1]+s[3])/2); st.append(p); C[p]=1
    m=MCP_Geometric(C); F,_=m.find_costs(st); F=np.where(np.isfinite(F),F*S,np.nan); return F,(x0,x1,y0,y1),C
if __name__=='__main__':
    for t in range(3):
        F,e,C=field(t); out=[]
        for r in TD.R:
            if r['tier']!=t or r['kind'] not in('room','corr'): continue
            a,b=int((r['y']-e[2])/S),int((r['x']-e[0])/S); q=F[a+1:a+int(r['h']/S)-1,b+1:b+int(r['w']/S)-1]; ok=C[a+1:a+int(r['h']/S)-1,b+1:b+int(r['w']/S)-1]>0
            out.append((round(float(np.nanmax(q)) if np.isfinite(q).any() else -1),r['no'],int((ok&~np.isfinite(q)).sum())))
        out.sort(reverse=True); print(TD.TIERS[t][1],out[:26],'недоступно',[o for o in out if o[2]>20])
