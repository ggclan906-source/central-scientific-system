import sys,json,math; sys.path.insert(0,'/home/claude/tsns')
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,PathPatch,FancyBboxPatch; from matplotlib.path import Path
import tsns13 as T; from cost import *
import os,matplotlib.text as _mt
EN=os.environ.get('EN'); PX='en_' if EN else ''
if EN:
    FT=json.load(open('fig_en.json')); _o=_mt.Text.set_text; MISS=set()
    def _st(self,s):
        import re
        if isinstance(s,str) and re.search('[А-Яа-я]',s):
            if s in FT: s=FT[s]
            else: MISS.add(s)
        elif isinstance(s,str) and EN: pass
        return _o(self,s)
    _mt.Text.set_text=_st
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'axes.spines.top':False,'axes.spines.right':False}); A='#1F3A6E'; RK='#d8d2c6'; CN='#8c8c8c'; RD='#b3261e'; BL='#1d6fb8'; GN='#2f7d4f'
def sv(n): plt.savefig(PX+n+'.pdf',bbox_inches='tight'); plt.savefig(PX+n+'.png',dpi=80,bbox_inches='tight'); plt.close()
NM={'0.1':'галерея 0.1','1':'1  зал ВОПР','5.3':'5.3','5':'5  операционный зал','1.2':'1.2','К2':'К2','5.1':'5.1','К1':'К1','7.19':'7.19','0.6':'0.6','0.9':'0.9','0.2':'0.2','3':'3  криостанция','7.13':'7.13','7.4':'7.4','7.8':'7.8','12.3':'12.3','10':'10  склад'}
fig,ax=plt.subplots(2,1,figsize=(8.6,7.6))
for a,x,tt in ((ax[0],40,'Разрез по x = 40 м: операционный зал и зал ВОПР'),(ax[1],100,'Разрез по x = 100 м: обычные комнаты и криостанция')):
    a.add_patch(Rectangle((6,-5),108,39,fc=RK)); L=[r for r in T.R if r['x']<=x<r['x']+r['w'] and r['kind']!='lift']
    # общая выработка середины
    y0,y1=(31.4,74.6) if x==40 else (43.4,74.6); mid=(y0+y1)/2; top=17.6 if x==40 else 16.6
    a.add_patch(Rectangle((y0,-.6),64.6-y0,top+.6-0,fc='#bdb8ae')); a.add_patch(Rectangle((64.6,11.4),10,5,fc='#bdb8ae'))
    sp=[(y0,60.3 if x==40 else 64.6)]+([(60.3,74.6)] if x==40 else [(64.6,74.6)])
    big=[(82,106,18 if x==40 else 10,0)]+[((r['y'],r['y']+r['h'],r['hgt'],r['z0'])) for r in L if r['no'] in('10','0.2','0.6')]
    for b0,b1,h,z in big+[(p,q,top-1,0) for p,q in sp[:1]]:
        t=np.linspace(0,math.pi,40); r=(b1-b0)/2; c=(b0+b1)/2; ri=min(.22*(b1-b0),5.5); X=c-(r+.5)*np.cos(t); Z=z+h+.3+ri*np.sin(t); a.fill(np.r_[X,b1+.5,b0-.5],np.r_[Z,z-.5,z-.5] if (b0,b1) not in sp else np.r_[Z,z+h,z+h],fc='#bdb8ae'); a.plot(X,Z,color='#555',lw=1.6)
        n=int((b1-b0)/3)+1; Lb=2+.15*(b1-b0)/.8
        for q in np.linspace(.18,math.pi-.18,n): px,pz=c-(r+.5)*math.cos(q),z+h+.3+ri*math.sin(q); dx,dz=-math.cos(q)/(r+.5),math.sin(q)/max(ri,1); k=math.hypot(dx,dz); a.plot([px,px+dx/k*Lb],[pz,pz+dz/k*Lb],color=RD,lw=.8)
    for r in L:
        a.add_patch(Rectangle((r['y'],r['z0']),r['h'],r['hgt'],fc='white',ec='#444',lw=.7,zorder=5))
        if r['no'] in NM and r['h']>=4: a.text(r['y']+r['h']/2,r['z0']+r['hgt']/2,NM[r['no']],ha='center',va='center',fontsize=7 if r['h']>8 else 5.6,zorder=8)
    for y_,z0,z1 in (((60,.0,17),(31.7,6,17)) if x==40 else ((60,6,16),(48,6,16),(64.2,6,16))): a.add_patch(Rectangle((y_-.25,z0),.5,z1-z0,fc='#555',zorder=6))
    a.set_xlim(6,114); a.set_ylim(-5,34); a.set_aspect('equal'); a.set_title(tt,loc='left',fontsize=9.5,color=A,weight='bold'); a.set_xlabel('юг  →  север, м'); a.set_ylabel('высота от пола −3, м')
    a.text(8,31.4,'скала (гнейс); до поверхности ещё около 80–100 м',fontsize=7.5); a.plot([88,91],[31.9,31.9],color=RD,lw=1); a.text(92,31.4,'анкеры',fontsize=7.5)
plt.tight_layout(); sv('f_sect')
MAPS=np.load('maps.npy',allow_pickle=True)[0]
fig,ax=plt.subplots(3,1,figsize=(8.6,8.4)); 
for t,a in enumerate(ax):
    F,e,xy,g=MAPS[t]; im=a.imshow(F,origin='lower',extent=(e[0],e[0]+F.shape[1]*.25,e[2],e[2]+F.shape[0]*.25),cmap='YlGnBu',vmin=0,vmax=65,interpolation='nearest')
    a.contourf(np.linspace(e[0],e[0]+F.shape[1]*.25,F.shape[1]),np.linspace(e[2],e[2]+F.shape[0]*.25,F.shape[0]),np.where(F>50,1.,np.nan),levels=[.5,1.5],colors=[RD])
    for p,n in zip(xy,g): a.plot(*p,'o',ms=4.5,mfc=GN,mec='white',mew=.7)
    for n in set(g):
        P=[p for p,q in zip(xy,g) if q==n]; a.annotate(n,np.mean(P,0),xytext=(3,4),textcoords='offset points',fontsize=7.5,weight='bold',color=GN)
    a.set_title(f'Ярус −{3-t}',loc='left',fontsize=9.5,color=A,weight='bold'); a.set_xlim(-48,226); a.set_ylim(6,114); a.set_aspect('equal'); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
cb=fig.colorbar(im,ax=ax,shrink=.5,pad=.02); cb.set_label('метров до двери лестницы'); sv('f_evac')
def bx(a,x,y,w,h,t,c='#eef2f8',e=A,fs=8): a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=.6',fc=c,ec=e,lw=1,zorder=5)); a.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,linespacing=1.3,zorder=6)
def ar(a,p,q,c,l='',o=(0,.8),lw=2,ha='center'): a.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,shrinkA=0,shrinkB=0)); l and a.text((p[0]+q[0])/2+o[0],(p[1]+q[1])/2+o[1],l,ha=ha,va='center',fontsize=7.5,color=c)
def cv(h,w=100,f=8.6): fig,a=plt.subplots(figsize=(f,f*h/w)); a.set_xlim(0,w); a.set_ylim(0,h); a.axis('off'); a.set_aspect('equal'); return a
a=cv(44); H=D['heat']
bx(a,1,30,20,11,'ВОПР, холод,\nсерверы, свет, люди\n'+f"{H['tot']:.0f} кВт"); bx(a,34,30,18,11,'Холодильная\nстанция 9.1'); bx(a,66,31,30,9,'Сухие охладители у портала\n6 шт. по 350 кВт (один запасной)'); bx(a,66,17,30,9,'Зимой: тепловой насос\nи дома внизу, до 1,5 МВт','#eaf5ee',GN); bx(a,34,17,18,8,'Приточный воздух\nи горячая вода','#eaf5ee',GN); bx(a,32,3,22,8,'Баки холодной воды:\n10 минут без сети'); bx(a,66,3,30,8,'Авария охладителей:\nвода из скалы, до 200 кВт','#fdf1ea','#b4531a')
ar(a,(21,35.5),(34,35.5),RD,'18 °C'); ar(a,(52,35.5),(66,35.5),RD,'35 °C'); ar(a,(59,35.3),(66,22),GN,lw=1.6); ar(a,(43,30),(43,25),GN); ar(a,(43,17),(43,11),BL,lw=1.2); a.plot([59,59],[35,7],color='#b4531a',lw=1.2,ls='--'); ar(a,(59,7),(66,7),'#b4531a',lw=1.2); sv('f_heat')
a=cv(50,106); zs=[('Ярус −1',34),('Ярус −2',21),('Ярус −3',8)]
for n,y in zs: a.add_patch(Rectangle((10,y),66,9,fc='#f6f3ec',ec='#777')); a.text(11,y+7.4,n,fontsize=8,weight='bold')
a.add_patch(Rectangle((82,8),6,39,fc='#eee',ec='#777')); a.text(85,48.3,'В5, наверх',ha='center',fontsize=8); a.add_patch(Rectangle((1,8),5,39,fc='#eaf5ee',ec=GN)); a.text(3.5,48.3,'лестница',ha='center',fontsize=8,color=GN)
for n,y in zs: ar(a,(66,y+6),(82,y+6),RD,lw=2.4); ar(a,(6,y+3),(20,y+3),GN,lw=1.4)
ar(a,(85,12),(85,46),RD,lw=3); a.text(24,40.7,'горит одна зона:',fontsize=8); a.text(24,38.2,'дым уходит под потолком',fontsize=8,color=RD); a.text(24,27.8,'в лестницах давление на 50 Па выше,',fontsize=8,color=GN); a.text(24,25.3,'дым в них не попадает',fontsize=8,color=GN); a.text(89.5,27,'2 вентилятора\nпо 80 000 м³/ч,\n400 °C, 2 часа',fontsize=7,va='center'); ar(a,(10,1.8),(34,1.8),BL,'чистый воздух: тоннель и шахта В4',(0,1.6)); ar(a,(34,1.8),(34,8),BL,lw=1.4); sv('f_smoke')
a=cv(52); a.plot([12,88,88,12,12],[26,26,8,8,26],color=RD,lw=2.2); a.plot([13,87,87,13,13],[25,25,9,9,25],color=BL,lw=2.2)
for x,y,n in ((3,22.5,'Узел запад\nшахта КС-З'),(41,22.5,'Узел у лифтов\n→ здание совета'),(79,22.5,'Узел восток\nшахта КС-В'),(3,5.5,'Узел\nэнергоцентр Б'),(41,5.5,'Серверная 7.13\nАппаратная 7.4'),(79,5.5,'Узел\nэнергоцентр А')): bx(a,x,y,18,7,n,'white',fs=7.4)
bx(a,3,40,28,9,'Пост 7.3\nпожар, камеры, двери','#fdeeee',RD); bx(a,36,40,28,9,'Пульт 12.1\nнасосы, воздух, щиты, холод'); bx(a,69,40,28,9,'Зал 5\nтолько смотрит','#f4f4f4','#777')
for x in (17,50,83): a.plot([x,50],[40,29.5],color='#777',lw=1,ls=':')
a.text(50,16.3,'два кольца из стекловолокна разными путями: обрыв одного ничего не выключает',ha='center',fontsize=7.8); sv('f_lv')
a=cv(50); a.fill([0,100,100,0],[0,0,33,30],fc=RK); a.plot([0,100],[30,33],color='#6b8f5a',lw=2)
bx(a,36,32,16,7,'Здание совета'); a.plot([60,60],[32,46],color='#555',lw=2); a.text(61,45,'мачта',fontsize=7.5); a.add_patch(plt.Circle((74,34),3,fc='white',ec='#555')); a.text(78,36,'телескоп',fontsize=7.5)
a.plot([33,80],[29.6,31],color=GN,lw=2.5); a.text(82,29.5,'кольцо в земле',fontsize=7.5,color=GN)
for x in (36,44,52,60,74): a.plot([x,x],[31,24],color=GN,lw=1.5)
a.plot([44,44],[24,12],color=GN,lw=2.2); a.plot([64,64],[30,12],color=GN,lw=2.2); a.text(45,19,'два спуска в шахтах',fontsize=7.5,color=GN)
a.add_patch(Rectangle((22,5),56,7,fc='white',ec='#555')); a.plot([23,77,77,23,23],[5.7,5.7,6.4,6.4,5.7],color=GN,lw=1.6); a.text(50,9.3,'сетка в полу яруса −3, 12 100 м²',ha='center',fontsize=7.8); a.plot([2,22],[6,6],color=GN,lw=2.2); a.text(2,8,'лента в тоннеле, 616 м',fontsize=7.5,color=GN)
for x in (4,9,14): a.plot([x,x],[6,1],color=GN,lw=1.5)
a.text(2,14,'стержни в сырой\nскале у портала',fontsize=7.5,color=GN); sv('f_earth')
fig,a=plt.subplots(figsize=(8.2,3)); I=[(g[0],sum(q[2] for q in g[1])) for g in G]+[('Проектирование, 12 %',R['des']),('Запас, 25 %',R['res']),('Налог НДС, 8,1 %',R['vat']),('Криостанция и ВОПР,\nс запасом и налогом',R['wtot'])]
for i,(n,v) in enumerate(I): a.barh(i,v,color='#b4531a' if i==7 else A,height=.62); a.text(v+5,i,f'{v:.0f}',va='center')
a.set_yticks(range(8),[n for n,_ in I]); a.invert_yaxis(); a.set_xlabel('млн CHF'); sv('f_cost')
fig,a=plt.subplots(figsize=(8.2,2.9)); J=[('Разведка скалы, проект',0,2),('Разрешения',.7,3),('Тоннель и площадка',3,3.8),('Шахты и лестницы снизу вверх',3.6,5),('Залы и галереи',3.8,6),('Бетон, плёнка, перекрытия',4.5,6.8),('Здания наверху',5,7),('Вода, воздух, электрика, отделка',6,8),('ВОПР: разработка чипов',0.5,6.5),('ВОПР: сборка и пуск',7.4,9)]
for i,(n,p,q) in enumerate(J): a.barh(i,q-p,left=p,color='#b4531a' if 'ВОПР' in n else A,height=.6)
a.set_yticks(range(len(J)),[j[0] for j in J]); a.invert_yaxis(); a.set_xlim(0,9.5); a.set_xticks(range(10)); a.set_xlabel('год от начала'); a.grid(axis='x',alpha=.3); sv('f_plan')

fig,a=plt.subplots(figsize=(8.6,6.2)); a.set_aspect('equal'); a.set_xlim(-732,-640); a.set_ylim(22,100); a.axis('off')
import pickle
G0=pickle.load(open('site.pkl','rb')); a.contour(*G0['c'],np.arange(-20,60,2),colors='#c9bfa6',linewidths=.6)
for p in G0['road']: a.fill(*zip(*p),fc='#d9d9d9',ec='#999',lw=.4)
for p in G0['css']: a.fill(*zip(*p),fc='#c3c9dc',ec='#999',lw=.4)
def rr(x0,y0,x1,y1,t='',c='white',fs=7,e='k',lw=1.2): a.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=c,ec=e,lw=lw,zorder=4)); a.text((x0+x1)/2,(y0+y1)/2,t,ha='center',va='center',fontsize=fs,zorder=9,linespacing=1.25)
rr(-703,45.5,-662,74.5,'','#eceff5'); a.text(-686,68.5,'площадка у портала,\nвход по пропускам',ha='center',va='center',fontsize=7.5,zorder=9); rr(-662,55,-641,65,'тоннель','#cfcfcf')
rr(-701.6,50.6,-696.6,53.8,'','#fff'); a.text(-694,49,'пропускной пункт',fontsize=6.5,zorder=9); rr(-664.4,66,-662.2,70,'','#f6d44a'); a.annotate('шкаф-подстанция',(-663,68),xytext=(-658,72),fontsize=6.5,zorder=9)
rr(-696,76,-678,91,'Гараж\n18 × 15 м','#fff3cf'); [rr(-694+k*5,75.6,-690+k*5,76.4,'',GN,lw=0) for k in range(3)]
rr(-702,31.5,-678,45,'','#eaf1fb')
for k in range(6): rr(-700.6+k*3.75,32.6,-698.2+k*3.75,39.6,'','#9db7da',lw=.7); a.add_patch(plt.Circle((-699.4+k*3.75,34.6),.9,fc='white',ec='#555',lw=.6,zorder=6)); a.add_patch(plt.Circle((-699.4+k*3.75,37.6),.9,fc='white',ec='#555',lw=.6,zorder=6))
a.text(-690,42.4,'Дом охладителей, 24 × 13,5 м',ha='center',fontsize=6.4,zorder=9)
a.plot([-680,-680,-662,-641],[42,57,57,57],color=RD,lw=2,zorder=8); a.plot([-679,-679,-662,-641],[42,58,58,58],color=BL,lw=2,zorder=8); a.text(-660,53,'две трубы DN 250 в комплекс',fontsize=6.5,color=RD,zorder=9)
a.plot([-698.5,-660.5,-660.5,-660.5,-676.5,-676.5,-704.5,-704.5],[93,93,66.5,44,44,29.5,29.5,54.4],color=RD,lw=1.3,ls=(0,(5,2)),zorder=7); a.plot([-704.5,-704.5,-698.5,-698.5],[65.6,75,75,93],color=RD,lw=1.3,ls=(0,(5,2)),zorder=7); a.text(-676,95,'ограда',color=RD,fontsize=7); a.annotate('',xy=(-650,34),xytext=(-650,26),arrowprops=dict(arrowstyle='-|>',lw=1.5)); a.text(-650,35,'С',ha='center',weight='bold'); a.plot([-730,-720],[25,25],color='k',lw=2); a.text(-725,26,'10 м',ha='center',fontsize=7); a.text(-722,58,'дорога\nдеревни',ha='center',fontsize=6.8); sv('f_portal')
EN and print('без перевода',MISS)
