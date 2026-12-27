import sys; sys.path[:0]=['/home/claude/css3d','/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np,rasterio,math,cv2,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from rasterio.windows import from_bounds
import tsns11 as T, land9 as L9
from sitelib import D,E0,N0
from scipy.ndimage import gaussian_filter
plt.rcParams['font.family']='DejaVu Sans'
r=rasterio.open('/home/claude/tsns/geo/pk.tif'); cm=r.colormap(1) if r.count==1 else None
LUT=np.array([cm[i][:3] for i in range(256)],'u1')
main=[q for q in L9.RD if q[2]=='css'][0][0]
from matplotlib.colors import LinearSegmentedColormap as LC
HYP=LC.from_list('h',['#8fbf7f','#c4d993','#f1e3a0','#e0b872','#b98757','#a08072','#f4f1ee'])
def W(x,y): return T.world(x,y)
RE,RN=W(main[:,0],main[:,1]); cp=W(85,55); vc=W(-734,90); tp=W(-660,60)
P=[('Научный совет',cp),('КПП совета',W(5,77)),('Портал, КПП',tp)]
def marks(a,s=1):
    a.plot(RE,RN,color='#c81e1e',lw=2.2*s,zorder=5)
    for n,(e,k) in P:
        if n=='КПП совета' and BIG[0]>1800: continue
        a.plot(e,k,'o',ms=6*s,mfc='#c81e1e',mec='w',zorder=6); a.annotate(n,(float(e),float(k)),xytext=(7,7 if n!='КПП совета' else -13),textcoords='offset points',fontsize=8.5*s,weight='bold',color='#7a0c0c',bbox=dict(fc='w',ec='none',alpha=.8,pad=1.2),zorder=7)
def fin(a,x0,x1,y0,y1,t,src):
    a.set_xlim(x0,x1); a.set_ylim(y0,y1); a.set_aspect('equal'); a.set_title(t,fontsize=14,weight='bold',loc='left')
    st=1000 if x1-x0>3000 else 500 if x1-x0>1800 else 200; a.set_xticks(np.arange(math.ceil(x0/st)*st,x1+1,st)); a.set_yticks(np.arange(math.ceil(y0/st)*st,y1+1,st)); a.tick_params(labelsize=7); a.ticklabel_format(useOffset=False,style='plain'); a.grid(color='k',alpha=.18,lw=.5)
    L=st; bx=x0+(x1-x0)*.03; by=y0+(y1-y0)*.03; a.plot([bx,bx+L],[by,by],color='k',lw=4,zorder=9,solid_capstyle='butt'); a.text(bx+L/2,by+(y1-y0)*.012,f'{L} м' if L<1000 else '1 км',ha='center',fontsize=9,weight='bold',bbox=dict(fc='w',ec='none',pad=1),zorder=9)
    a.annotate('С',xy=(.965,.97),xytext=(.965,.90),xycoords='axes fraction',ha='center',fontsize=12,weight='bold',arrowprops=dict(arrowstyle='-|>',lw=2,color='k'),bbox=dict(fc='w',ec='none',pad=1)); a.set_xlabel('координаты LV95, метры · '+src,fontsize=7.5)
def topo(a,b):
    w=from_bounds(b[0],b[2],b[1],b[3],r.transform); im=LUT[r.read(1,window=w)] if r.count==1 else np.moveaxis(r.read(window=w),0,-1); a.imshow(im,extent=(b[0],b[1],b[2],b[3]),interpolation='antialiased')
def dem(b):
    j0,j1=int((b[0]-E0)/2),int((b[1]-E0)/2); i0,i1=int((N0-b[3])/2),int((N0-b[2])/2); return D[max(i0,0):i1,max(j0,0):j1].astype('f4'),(E0+max(j0,0)*2,E0+min(j1,3500)*2,N0-min(i1,3500)*2,N0-max(i0,0)*2)
def shade(z,az=315,al=45): gy,gx=np.gradient(z,2.0); gy=-gy; s=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,-gy); return np.clip(math.sin(math.radians(al))*np.cos(s)+math.cos(math.radians(al))*np.sin(s)*np.cos(math.radians(az)-asp),0,1),np.degrees(s)
def cont(a,z,e,st,lab):
    zz=gaussian_filter(z,1.5); k=max(1,int(max(z.shape)/900)); zz=zz[::k,::k]; X=np.linspace(e[0],e[1],zz.shape[1]); Y=np.linspace(e[3],e[2],zz.shape[0]); a.contour(X,Y,zz,np.arange(600,2800,st),colors='#5b3a1c',linewidths=.35,alpha=.6); c=a.contour(X,Y,zz,np.arange(600,2800,lab),colors='#4a2a10',linewidths=.9); a.clabel(c,fmt='%d',fontsize=7)
cx,cy=(float(cp[0])+float(tp[0]))/2,(float(cp[1])+float(tp[1]))/2
B1=(2657000,2664000,1169000,1176000); B2=(cx-1500,cx+1500,cy-1300,cy+1300); B3=(cx-850,cx+850,cy-750,cy+750)
sT='карта swisstopo'; sD='высоты swisstopo, swissALTI3D 2 м'
print('центр',cx,cy,'совет',cp,'портал',tp)
pg=[]; BIG=[0]
def page(b,t,f,src,sz=(16.5,11.7)):
    ra=(b[1]-b[0])/(b[3]-b[2]); fig=plt.figure(figsize=(11.7*ra*.93+1.2,11.7)); a=fig.add_axes([.07,.055,.90,.90]); BIG[0]=b[1]-b[0]; f(a,b); fin(a,*b,t,src); fig.savefig(f'{len(pg)+1}.jpg',dpi=200,pil_kwargs=dict(quality=82)); pg.append(t); plt.close(fig)
def f1(a,b): topo(a,b); marks(a,.8)
def f3(a,b):
    z,e=dem(b); s,_=shade(z); a.imshow(z,extent=e,cmap=HYP,vmin=590,vmax=2500 if b[1]-b[0]>5000 else 1700); a.imshow(np.dstack([np.zeros_like(s)]*3+[(1-s)*.62]),extent=e); w=b[1]-b[0]; cont(a,z,e,*((50,200) if w>5000 else (5,25))); marks(a,.8)
def f4(a,b):
    z,e=dem(b); s,sl=shade(gaussian_filter(z,1.2)); C=np.array([[214,232,196],[250,240,170],[250,200,120],[238,130,84],[170,60,60]],'f4'); k=np.digitize(sl,[8,15,25,35]); im=C[k]*(.55+.45*s[...,None])/255; a.imshow(np.clip(im,0,1),extent=e); cont(a,z,e,10 if b[1]-b[0]<5000 else 100,50 if b[1]-b[0]<5000 else 200); marks(a,.8)
    H=[plt.Rectangle((0,0),1,1,fc=c/255) for c in C]; a.legend(H,['до 8° — почти ровно, строить легко','8–15° — строить можно, нужна планировка','15–25° — только с подпорными стенами','25–35° — опасно лавинами и оползнями','круче 35° — скалы, не строить'],loc='lower right',fontsize=9,framealpha=.95)
if 1:
    page(B1,'1. Обзорная карта · 7 × 7 км',f1,sT); page(B2,'2. Карта местности · 3 × 2,6 км',f1,sT); page(B1,'3. Рельеф всей долины · горизонтали через 50 м',f3,sD); page(B2,'4. Рельеф у комплекса · горизонтали через 5 м',f3,sD); page(B2,'5. Уклоны: где можно строить',f4,sD); page(B3,'6. Крупно: от портала до совета',f1,sT)
    # профиль
    fig,a=plt.subplots(figsize=(14,6)); d=np.r_[0,np.cumsum(np.hypot(np.diff(main[:,0]),np.diff(main[:,1])))]; from sitelib import H as HH; g=HH(RE,RN); z0=float(np.median(g[60:-60]-main[60:-60,2])); a.fill_between(d,g,g.min()-15,color='#c9b48f',label='земля'); a.plot(d,main[:,2]+z0,color='#c81e1e',lw=2.5,label='дорога'); a.set_title('7. Профиль собственной дороги к совету',fontsize=14,weight='bold',loc='left'); a.set_xlabel('путь, м'); a.set_ylabel('высота над морем, м'); a.legend(); a.grid(alpha=.3); a.set_xlim(0,d[-1]); fig.tight_layout(); fig.savefig('7.jpg',dpi=150); print('дорога',d[-1].round(),'м, начало/конец',main[0].round(),main[-1].round(),'z0',z0)
    z,e=dem(B2); _,sl=shade(gaussian_filter(z,1.2)); print('доли уклонов B2',[(round(100*float(((sl>=lo)&(sl<hi)).mean()))) for lo,hi in((0,8),(8,15),(15,25),(25,35),(35,90))])

from PIL import Image
I=[Image.open(f'{i}.jpg').convert('RGB') for i in range(1,8)]; I[0].save('/mnt/user-data/outputs/CSS_karty_mestnosti.pdf',save_all=True,append_images=I[1:],resolution=200,quality=82)
