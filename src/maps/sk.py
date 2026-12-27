import sys; sys.path[:0]=['/home/claude/tsns/geo','/home/claude/tsns','/home/claude/css3d']
import pickle,numpy as np,rasterio,math,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from rasterio.windows import from_bounds; from shapely.geometry import Polygon,LineString
import tsns11 as T, land9 as L9
plt.rcParams['font.family']='DejaVu Sans'
A,C,V,S=pickle.load(open('terr_n.pkl','rb')); px=lambda *P:[(2659300+x*1.25,1171900-y*1.25) for x,y in P]; PA,PC=Polygon(A),Polygon(C)
RDV=LineString(px((545,462),(556,482),(640,412),(700,391),(778,368),(800,345),(835,300),(838,268),(880,235))); PB=Polygon(px((552,440),(430,720),(400,1000),(560,1130),(860,1150),(900,1250),(1190,1290),(1320,1360),(1450,960),(1402,690),(1200,560),(900,560),(640,560))).difference(PA).difference(PC); PB=max(PB.geoms,key=lambda g:g.area) if PB.geom_type!='Polygon' else PB
b=(2659050,2661450,1168950,1171950); fig=plt.figure(figsize=(16.5,11.7)); a=fig.add_axes([.03,.05,.70*11.7/16.5*1.03,.89])
for f in ('/home/claude/tsns/geo/pk.tif','/home/claude/tsns/geo/pk1230.tif'):
    r=rasterio.open(f); cm=r.colormap(1); L=np.array([cm[i][:3] for i in range(256)],'u1'); y0,y1=max(b[2],r.bounds.bottom),min(b[3],r.bounds.top); im=L[r.read(1,window=from_bounds(b[0],y0,b[1],y1,r.transform))]; a.imshow(im,extent=(b[0],b[1],y0,y1),interpolation='antialiased')
def pol(P,fc,al,ec,ls,lw,hatch=None): x,y=P.exterior.xy; a.fill(x,y,fc=fc,alpha=al,ec='none',zorder=3); a.plot(x,y,color=ec,ls=ls,lw=lw,zorder=5)
pol(PB,'#2e8b3d',.20,'#1d6b2b',(0,(6,4)),1.6); a.plot(*RDV.xy,color='w',lw=8,zorder=5.5); a.plot(*RDV.xy,color='#333',lw=2.2,zorder=5.6); pol(PA,'#c81e1e',.16,'#b01212','-',2.6); pol(PC,'#1f4fa3',.16,'#b01212','-',2.6)
def sm(P): k=np.array([1,2,3,2,1])/9; Q=np.pad(P,((2,2),(0,0)),'edge'); return np.c_[np.convolve(Q[:,0],k,'valid'),np.convolve(Q[:,1],k,'valid')]
VP,SP=sm(V[0]),sm(S[0]); a.plot(*VP.T,color='w',lw=5,zorder=6); a.plot(*VP.T,color='#e07b00',lw=2.8,zorder=7); a.plot(*SP.T,color='w',lw=5,zorder=6); a.plot(*SP.T,color='#6a1b9a',lw=2.8,zorder=8)
ex=np.array(px((1256,560),(1190,520),(1110,510),(1050,440),(1000,405),(940,400),(895,440),(880,490),(850,515),(800,525),(720,590),(655,668))); a.plot(*ex.T,color='#6a1b9a',lw=2.2,ls=(0,(4,2)),zorder=7)
def gate(ln,P,off,t):
    I=LineString(ln).intersection(P.exterior); I=[I] if I.geom_type=='Point' else list(getattr(I,'geoms',[]))
    for q in I[-1:]: mark(q.x,q.y,t,off,'s','#b01212')
def mark(x,y,t,off,m='o',c='#b01212'): a.plot(x,y,m,ms=9,mfc=c,mec='w',zorder=10); a.annotate(t,(x,y),xytext=off,textcoords='offset points',fontsize=9,weight='bold',color='#222',bbox=dict(fc='w',ec=c,alpha=.93,pad=2),arrowprops=dict(arrowstyle='-',color=c),zorder=11)
gate(VP,PC,(-120,-30),'КПП наверху'); mark(*S[0][0],'КПП в лес',(-95,-22),'s')
cp=T.world(85,55); tp=T.world(-660,60); mark(*[float(v) for v in cp],'Научный совет',(35,18)); mark(*[float(v) for v in tp],'Портал тоннеля',(-120,30)); mark(*px((835,300))[0],'Дорога деревни\nостаётся общей',(-40,42),'o','#333'); mark(2660800,1170010,'Общественная приёмная\n(центр посетителей)',(28,-44),'D','#1f4fa3'); mark(2659985,1171290,'Въезд посетителей\nс дороги в долине',(-150,8),'s','#e07b00')
for t,x,y,c in (('А',2660560,1171290,'#b01212'),('Б',2660420,1170880,'#1d6b2b'),('В',2660520,1170480,'#1f4fa3')): a.text(x,y,t,fontsize=24,weight='bold',color=c,ha='center',va='center',zorder=9,bbox=dict(boxstyle='circle',fc='w',ec=c,lw=2,alpha=.9))
a.set_xlim(b[0],b[1]); a.set_ylim(b[2],b[3]); a.set_xticks([]); a.set_yticks([]); a.plot([2659120,2659620],[1169040]*2,color='k',lw=5,solid_capstyle='butt',zorder=12); a.text(2659370,1169065,'500 м',ha='center',fontsize=11,weight='bold',zorder=12,bbox=dict(fc='w',ec='none',pad=1)); a.annotate('С',xy=(2661380,1171900),xytext=(2661380,1171740),ha='center',fontsize=14,weight='bold',arrowprops=dict(arrowstyle='-|>',lw=2.5),bbox=dict(fc='w',ec='none',pad=1),zorder=12)
x=.555; fig.text(x,.925,'Штаб-квартира CSS, версия 2',fontsize=19,weight='bold'); fig.text(x,.898,'Эскиз границ территории, редакция 2 · на утверждение',fontsize=13,color='#444')
rows=[('#b01212','А. Закрытая территория внизу','%.0f га. От портала почти по прямой до Научного совета.\nДеревня остаётся жить. Выкупаются 33 постройки на\nверхнем краю, вместе с сараями. Дорога деревни общая.'%(PA.area/1e4)),
('#1d6b2b','Б. Лес Understockwald','%.0f га. Земля наша, но лес открыт: пройти можно с запада\nна восток. Забор стоит по его северному и южному краю,\nпоэтому из леса нельзя выйти ни к деревне, ни к вершине.'%(PB.area/1e4)),
('#1f4fa3','В. Верх: Лоибсток и поляна Ufem Stock','%.0f га в ограде. Поляна 1,9 га с уклоном до 17°, высота\n1580–1635 м. Здесь стоит общественная приёмная.'%(PC.area/1e4)),
('#e07b00','Дорога посетителей','8,4 км, подъём с 803 до 1621 м, уклон до 12 %%.\nИдёт в обход закрытой территории.'.replace('%%','%')),
('#6a1b9a','Служебная дорога от совета','По существующей дороге до КПП в лес, затем 0,9 км новой\nдо общей дороги наверх.')]
y=.855
for c,h,t in rows: fig.patches.append(plt.Rectangle((x,y-.012),.012,.024,transform=fig.transFigure,fc=c)); fig.text(x+.02,y,h,fontsize=13,weight='bold',va='center'); fig.text(x+.02,y-.020,t,fontsize=11,va='top',linespacing=1.4); y-=.046+.021*(t.count('\n')+1)
q=fig.add_axes([x+.035,.205,.375,.140]); d=np.r_[0,np.cumsum(V[3])]/1000; q.fill_between(d,V[1],750,color='#c9b48f'); q.plot(d,V[2],color='#e07b00',lw=2.2); q.set_xlim(0,d[-1]); q.set_ylim(750,1700); q.set_title('Профиль дороги посетителей: высота, м, и путь, км',fontsize=11,loc='left',weight='bold'); q.grid(alpha=.3); q.tick_params(labelsize=9)
fig.text(x,.155,'Трудные места',fontsize=13,weight='bold'); st=V[4]; ln=V[3]
fig.text(x,.140,'• 1,2 км дороги идёт по склону круче 35°, из них 0,5 км круче 40°: там нужны\n  подпорные стены, короткие мосты или галереи от камней и лавин.\n• Под вершиной дорога обходит скалы с юго-запада, короче не выходит.\n• Лес вырубать нельзя без разрешения: под дорогу и приёмную нужна замена посадкой.',fontsize=10.5,va='top',linespacing=1.45)
fig.text(x,.035,'Карта и высоты: swisstopo. Трасса рассчитана по высотам с шагом 10 м, предварительная.\nСоставлено совместно: задание и решения — И. С., чертёж построен программой. 27.12.2026',fontsize=8.5,color='#555')
fig.savefig('sk.jpg',dpi=75); fig.savefig('/tmp/k/sk_big.jpg',dpi=190,pil_kwargs=dict(quality=85))
from PIL import Image; Image.open('/tmp/k/sk_big.jpg').save('/mnt/user-data/outputs/CSS_v2_territoriya_eskiz.pdf',resolution=190,quality=85); print('Б га',PB.area/1e4,'А+Б+В',(PA.area+PB.area+PC.area)/1e4)
