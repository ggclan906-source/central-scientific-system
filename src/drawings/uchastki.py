exec(open('/home/claude/tsns/vent14s.py').read().split("import vent14 as V")[0])
import matplotlib.pyplot as plt, numpy as np, math
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from site18 import HS,RO,road,LD,sb,Polygon,Point
RED,BL,GR,OR='#b3261e','#1d6fb8','#2f7d4f','#b4531a'; pdf=PdfPages('/mnt/user-data/outputs/CSS_uchastki_eskiz.pdf')
def fr(t,n,sc):
    fig,ax=frame(t,n,sc)
    for q in list(ax.texts)+list(fig.texts): q.set_text(q.get_text().replace('24.12.2026','27.12.2026').replace('ред. 13','участки, эскиз').replace('Листов 22','Листов 3').replace('CSS-HQ-AR-001','CSS-HQ-G-001').replace('Подземный комплекс','Поверхность'))
    return fig,ax
def out(n): pdf.savefig(fig); fig.savefig(f'uch_{n}.png',dpi=110); plt.close(fig)
def base(x0,x1,y0,y1,ox,oy,k):
    P=lambda x,y:(ox+(x-x0)*k,oy+(y-y0)*k); w=sb(x0,y0,x1,y1); ax.add_patch(Rectangle((ox,oy),(x1-x0)*k,(y1-y0)*k,fc='#f3f6ee',ec='#999',lw=.6,zorder=1))
    X,Y=np.meshgrid(np.linspace(x0,x1,120),np.linspace(y0,y1,100)); Z=LD.nat(X.ravel(),Y.ravel()).reshape(X.shape); ax.contour(ox+(X-x0)*k,oy+(Y-y0)*k,Z,np.arange(-20,200,2),colors='#c9bfa6',linewidths=.5,zorder=2)
    def fill(g,**a):
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon' and p.area>.1: ax.fill(*zip(*[P(*q) for q in p.exterior.coords]),**a)
    for r in RO: fill(road(r).intersection(w),fc='#d9d9d9' if r[2]!='css' else '#c3c9dc',ec='#999',lw=.4,zorder=3)
    for h in HS: fill(h.intersection(w),fc='#e7c9c4',ec='#a77',lw=.6,zorder=4)
    return P,fill
def R(P,k,x0,y0,x1,y1,t='',fc='white',ec='k',lw=1.2,fs=6.4,z=6,rot=0): ax.add_patch(Rectangle(P(x0,y0),(x1-x0)*k,(y1-y0)*k,fc=fc,ec=ec,lw=lw,zorder=z)); a,b=P((x0+x1)/2,(y0+y1)/2); ax.text(a,b,t,fontsize=fs,ha='center',va='center',zorder=z+6,rotation=rot,linespacing=1.2)
def nt(P,x,y,t,c='#222',fs=6.6): a,b=P(x,y); ax.text(a,b,t,fontsize=fs,color=c,ha='center',va='center',zorder=15,linespacing=1.2,bbox=dict(boxstyle='round,pad=.22',fc='white',ec=c,lw=.6))
def cam(P,pts):
    n=0
    for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
        L=math.hypot(c-a,d-b); m=max(1,round(L/30))
        for i in range(m): p,q=P(a+(c-a)*i/m,b+(d-b)*i/m); ax.plot(p,q,marker='o',ms=5,color=BL,mec='k',mew=.4,zorder=12); n+=1
    return n
def way(P,p,c,lw=1.6): q=[P(*v) for v in p]; ax.plot(*zip(*q),color=c,lw=lw,ls=(0,(4,2)),zorder=11); ax.annotate('',xy=q[-1],xytext=q[-2],arrowprops=dict(arrowstyle='-|>',color=c,lw=lw),zorder=11)
def leg(x,y,L):
    for i,(c,t,m) in enumerate(L):
        if m=='o': ax.plot(x+5,y-i*6,marker='o',ms=5,color=c,mec='k',mew=.4)
        elif m=='r': ax.add_patch(Rectangle((x,y-i*6-1.6),10,3.2,fc=c,ec='#888',lw=.5))
        else: ax.plot([x,x+10],[y-i*6]*2,color=c,lw=2.2,ls='-' if m=='-' else (0,(4,2)))
        ax.text(x+13,y-i*6,t,fontsize=6.8,va='center')
per=lambda q:sum(math.hypot(c-a,d-b) for (a,b),(c,d) in zip(q,q[1:]+q[:1]))
# ---------- 1 участок Научного совета, периметр 26.12: все лестницы и шахты внутри
FC=[(-26,40),(-26,62),(0,62),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(213,101),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(6,15.5)]; pc=Polygon(FC); LSV=LD.nat
assert not any(pc.intersects(h) for h in HS); obj=dict(Л1=(76,64,80,70),Л2=(149.7,58.5,154.3,70.3),Л3=(15.7,78.5,20.3,90.3),Л4=(187.7,83.7,192.3,95.5),Л6=(133.7,23.7,138.3,35.5),Л7=(201.2,44.5,205.8,56.3),Л8=(13.7,23.7,18.3,35.5),В1=(127,87,137,97),В2=(175.5,48.2,186.5,59.2),В3=(-18.5,48.2,-7.5,59.2),В45=(168.5,4.5,199.5,16.5))
for n_,q in obj.items(): assert pc.contains(sb(*q)),n_; print(n_,round(sb(*q).distance(pc.exterior),1),end='; ')
near=sorted([(pc.distance(h),h) for h in HS if pc.distance(h)<25],key=lambda q:q[0]); print([(round(a,1),round(h.area),[round(v) for v in h.centroid.coords[0]]) for a,h in near])
fig,ax=fr('Участок Научного совета: новый периметр',1,'1:770'); k=1.3; ax.text(28,284,'Теперь внутри ограды все лестницы и все вентиляционные шахты. Старая ограда из пробы 19 показана пунктиром, её убираем.',fontsize=7.6,va='center')
P,fill=base(-58,238,-28,126,28,72,k); ax.fill(*zip(*[P(*q) for q in FC]),fc='#fff3f0',ec='none',alpha=.55,zorder=2.5); ax.plot(*zip(*[P(*q) for q in FC+FC[:1]]),color=RED,lw=2.6,zorder=10); nc=cam(P,FC); Lc=per(FC)
O_=[(44,30),(66,21),(104,20),(146,14),(179,18),(178,46.4),(147,56),(112,92),(62,92),(44,74)]; ax.plot(*zip(*[P(*q) for q in O_+O_[:1]]),color='#999',lw=1.2,ls=(0,(4,3)),zorder=5)
BUY=[h for a,h in near if a<=16]
for h in BUY: fill(h,fc='#ffd24d',ec='#8a5a00',lw=1.2,zorder=6)
R(P,k,71,34,100,78,'Здание\nНаучного совета',fc='#fff7e6',fs=8); R(P,k,149,20,175,46,'Вертолёт',fc='#e6ebf2',fs=7)
for n_,q in obj.items(): R(P,k,*q,n_ if n_!='В45' else 'В4, В5',fc='#d6ecd9' if n_[0]=='Л' else '#e4e4e4',fs=6.2,lw=1,z=7)
R(P,k,3,77.6,8,80.8,'',fc='#fff',lw=1.2,z=11); nt(P,38,84,'КПП-С переезжает сюда:\nворота 5 м, калитка, пост',RED); a,b=P(0,72.2); ax.plot([a,a],[b-4.4,b+4.4],color=OR,lw=3.4,zorder=11); way(P,[(-56,70),(-24,86),(-3,72.2),(20,66),(60,56)],GR)
way(P,[(34,8),(4,10),(-31,37),(-31,66),(-17,81)],'#6b4fa0',1.4); nt(P,-32,20,'Тропу ведём\nвокруг ограды','#6b4fa0'); [ax.plot(*P(*q_),marker='s',ms=6,color=OR,mec='k',mew=.5,zorder=13) for q_ in ((16,15.5),(213,60.5),(204.6,101))]; nt(P,60,112,f'Ограда 2,4 м, длина {round(Lc,-1):.0f} м, камер {nc}',RED); nt(P,152,118 if False else 80,'На каждой лестнице выход в ограду.\nКалитка наружу открывается\nизнутри без ключа','#2f7d4f')
yy=table(ax,28,62,[('Дом',12),('Размер, м²',22),('До ограды, м',24),('Что с ним делаем',84)],[(str(i+1),f'{h.area:.0f}',f'{pc.distance(h):.0f}',('выкупаем: дежурная смена охраны, 24 часа' if h.area>55 else 'выкупаем: склад и мастерская участка' if h.area>30 else 'сарай: выкупаем и сносим' if h.area<15 else 'половина дома: выкупаем обе, комнаты охраны')) for i,h in enumerate(BUY)],4.6,6.4)
for i,h in enumerate(BUY): a,b=P(*h.centroid.coords[0]); ax.text(a,b,str(i+1),fontsize=7,weight='bold',ha='center',va='center',zorder=16)
ax.text(28,yy-5,'Жёлтые дома ближе 16 м к ограде. Большой дом на западе дальше, его не трогаем.',fontsize=6.6,va='center'); out(1)
# ---------- 2 участок центра посетителей
FV=[(-806,112),(-770,112),(-770,76),(-717,76),(-717,155),(-806,155)]; pv=Polygon(FV); assert not any(pv.intersects(h) for h in HS)
fig,ax=fr('Участок здания для посетителей',2,'1:555'); k=1.8; ax.text(28,284,'Сюда может прийти любой человек. Днём ворота открыты, ночью закрыты. Прохода отсюда в подземный комплекс нет.',fontsize=7.6,va='center')
P,fill=base(-822,-640,27,157,28,46,k); ax.plot(*zip(*[P(*q) for q in FV+FV[:1]]),color=RED,lw=2.0,zorder=10); nv=cam(P,FV)
R(P,k,-776,118.5,-748,133.5,'Зал\nи выставка',fc='#fff7e6',fs=8); R(P,k,-800,118.5,-776,133.5,'Крыло для прессы\n(новое)',fc='#e8f1fa',fs=7.4); R(P,k,-776,133.5,-748,149,'Лекционный зал, кафе\n(новое)',fc='#e8f1fa',fs=7.4)
R(P,k,-745,80,-722,104,'Стоянка',fc='#e9e9e9',fs=7); R(P,k,-696,76,-678,91,'Гараж',fs=7); R(P,k,-702,31.5,-678,45,'Дом\nохладителей',fc='#eaf1fb',fs=6.4); ax.plot(*zip(*[P(*q) for q in ((-704.5,54.4),(-704.5,29.5),(-676.5,29.5),(-676.5,44),(-660.5,44),(-660.5,93),(-698.5,93),(-698.5,75),(-704.5,75),(-704.5,65.6))]),color=RED,lw=1.4,ls=(0,(5,2)),zorder=10); R(P,k,-703,45.5,-662,74.5,'Площадка у портала\n(вход только по пропускам)',fs=7); R(P,k,-701.6,50.6,-696.6,53.8,'',fc='#ddd')
way(P,[(-704,150),(-703,117),(-717,109),(-740,105),(-762,114),(-762,118.3)],GR); nt(P,-733,113.5,'ворота и калитка',OR); a,b=P(-717,109.3); ax.plot([a,a],[b-6,b+6],color=OR,lw=3.4,zorder=11); nt(P,-790,115.3,'служебный двор, вход сотрудников','#444'); nt(P,-740,151.5,f'Ограда 2 м, длина {round(per(FV),-1):.0f} м, камер {nv}',RED)
out(2)
# ---------- 3 план здания и кто куда
fig,ax=fr('Здание для посетителей: план и кто куда идёт',3,'1:270'); k=3.7; P=lambda x,y:(34+(x+800)*k,150+(y-118.5)*k)
ax.text(28,284,'Слева работа с прессой, в середине выставка для всех, сзади лекционный зал и кафе. Старый зал 28 × 15 м остаётся, крылья пристраиваются.',fontsize=7.6,va='center')
Q=[(-776,118.5,-748,133.5,'П\nЗал и выставка\n420 м²\nмакет горы, витрины, экраны\nсправочная','#fff7e6'),(-748,118.5,-743.5,124,'П9\nОхрана','#eee'),(-792,118.5,-776,124.8,'П2 Комната прессы\n10 рабочих мест','#e8f1fa'),(-800,118.5,-792,124.8,'П3\nИнтервью','#e8f1fa'),(-800,124.8,-776,127.2,'коридор','#f4f4f4'),(-786,127.2,-776,133.5,'П1\nКонсультанты\nпо связям','#e8f1fa'),(-793,127.2,-786,133.5,'П4\nСтудия\nдля съёмки','#e8f1fa'),(-800,127.2,-793,133.5,'П5\nВстреча\nс сотрудником','#e8f1fa'),(-776,133.5,-760,149,'П6\nЛекционный зал\n70 мест, экран\nпресс-конференции,\nфильм о проекте','#eef7ee'),(-760,133.5,-757.5,149,'проход','#f4f4f4'),(-757.5,133.5,-748,142.5,'П7\nКафе, 24 места','#eef7ee'),(-757.5,142.5,-748,149,'П8\nСанузлы','#eef7ee')]
for x0,y0,x1,y1,t,c in Q: R(P,k,x0,y0,x1,y1,t,fc=c,lw=2,fs=7 if (x1-x0)*(y1-y0)>45 else 5.8,rot=90 if t=='проход' else 0,z=7 if t[:2]=='П9' else 6)
def dr(x,y,ax_,w=1.2):
    a,b=P(x,y); d=w*k/2; ax.plot([a-d,a+d] if ax_=='x' else [a,a],[b,b] if ax_=='x' else [b-d,b+d],color='white',lw=4,zorder=13); ax.plot([a-d,a+d] if ax_=='x' else [a,a],[b,b] if ax_=='x' else [b-d,b+d],color=OR,lw=1.6,zorder=14)
[dr(*q) for q in ((-762,118.5,'x',2.2),(-776,126,'y'),(-784,124.8,'x'),(-796,124.8,'x'),(-781,127.2,'x'),(-789.5,127.2,'x'),(-796.5,127.2,'x'),(-800,126,'y'),(-768,133.5,'x',1.8),(-758.7,133.5,'x',1.8),(-760,146.5,'y',1.6),(-757.5,138,'y',1.6),(-757.5,146,'y'),(-758.7,149,'x',1.6),(-748,120,'y'))]
a,b=P(-762,115.6); ax.text(a,b,'вход, рамка, шкафчики для сумок',fontsize=6.6,ha='center'); a,b=P(-801,126); ax.text(a-1,b,'сотрудники',fontsize=6.2,rotation=90,ha='right',va='center')
rows=[('Любой человек','Зал П, кафе, фильм в П6','Работник справочной','Ничего. Открыто днём'),('Школа, группа','Зал П, кафе, фильм в П6','Работник справочной','Запись заранее'),('Местный журналист','П2, П3, пресс-конференция в П6','Консультанты П1','Запись, карточка прессы'),('Ютубер, блогер','Студия П4, интервью П3','Консультанты П1, инженер в П5','Запись, что будет снимать'),('Известный журналист','Здание Научного совета, С.7','Совет по связям, руководители','Приглашение, список на КПП-С'),('Гость Научного совета','Зал заседаний С.3','Члены совета','Приглашение, список на КПП-С')]
yb=table(ax,28,132,[('Кто пришёл',42),('Куда идёт',56),('Кто встречает',52),('Что нужно',54)],rows,5.8,6.8)
para(ax,254,272,'Решено',['Внутри ограды совета здание, вертолётная площадка, все лестницы и шахты (лист 1, новый).','Экскурсий под землю нет. Посторонние в подземный комплекс не попадают.','Комнаты П1–П9 построены в пробе 19.'],72,7.4,4.8)
para(ax,254,214,'Охрана',['КПП-С: двое круглосуточно. Гостя сверяют со списком и провожают до С.1.','П9: один человек, пока открыто. Ночью участок под камерами.','Все камеры сводятся в пост охраны 7.3.'],72,7.4,4.8)
out(3); pdf.close(); print(round(Lc),nc,round(per(FV)),nv)
