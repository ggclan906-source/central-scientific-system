import numpy as np
from scipy.ndimage import map_coordinates as mc, gaussian_filter, sobel
D=np.load('/home/claude/tsns/geo/dem.npy'); E0,N0=2657000.,1176000.
def H(E,N): return mc(D,[(N0-np.asarray(N))/2-.5,(np.asarray(E)-E0)/2-.5],order=1)
gx=sobel(gaussian_filter(D,3),1)/16; gy=sobel(gaussian_filter(D,3),0)/16; S=np.degrees(np.arctan(np.hypot(gx,gy)))
def sl(E,N): return mc(S,[(N0-np.asarray(N))/2-.5,(np.asarray(E)-E0)/2-.5],order=1)

if __name__=='__main__':
    X,Y=np.meshgrid(np.arange(-26,430,20.),np.arange(5,112,15.)); res=[]; tx=np.arange(-26,-1000,-8.)
    st=[(78,67),(152,67),(-20,67),(236,25),(424,25)]
    for ang in range(0,360,6):
        c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang))
        for bE in range(2660600,2661000,30):
            for bN in range(1171150,1171700,30):       # здание совета
                hb=float(H([bE],[bN])[0]); sb=float(sl([bE],[bN])[0])
                if sb>13: continue
                e=bE-(85*c-55*s); n=bN-(85*s+55*c); T=lambda x,y:(e+x*c-y*s,n+x*s+y*c)
                h=H(*T(X,Y)); ht=H(*T(tx,np.full_like(tx,60.)))
                for z0 in range(750,815,5):
                    if h.min()<z0+45 or not 85<=hb-z0<=130: continue
                    zt=z0-.01*(-tx-0); i=np.where(ht<zt+5)[0]
                    if not len(i): continue
                    L=-tx[i[0]]; pE,pN=T(np.array([-L]),np.array([60.])); road=min(np.hypot(pE[0]-a,pN[0]-b) for a,b in ((2660190,1171600),(2660120,1171450),(2660000,1171340),(2660060,1171380),(2661100,1171740),(2661090,1171770)))
                    res.append((L+road*1.5+abs(hb-z0-104)*3+sb*6,round(L),round(road),round(hb),round(sb,1),z0,round(h.min()-z0),ang,bE,bN,round(pE[0]),round(pN[0]),round(float(sl(pE,pN)[0]))))
    res.sort(); print(len(res)); [print(r) for r in res[:14]]
