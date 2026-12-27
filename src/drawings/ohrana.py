exec(open('uchastki.py').read().split('def base(')[0].replace('CSS_uchastki_eskiz','CSS_ohrana_shema').replace('участки, эскиз','охрана').replace('CSS-HQ-G-001','CSS-HQ-S-001').replace("uch_{n}","ohr_{n}").replace(".replace('Подземный комплекс','Поверхность')",""))
exec('def base('+open('uchastki.py').read().split('def base(')[1].split('def cam(')[0])
import json
N=[q for q in json.load(open('/home/claude/css3d/godot/npcs.json')) if q['c']]; W=json.load(open('/home/claude/css3d/godot/world.json')); AR=W['areas']+json.load(open('/home/claude/css3d/godot/out.json'))['areas']
for q_ in N:                                   # гараж переехал к порталу 27.12, посты вместе с ним
    if q_['p'][0]<-745 and q_['p'][0]>-775 and 44<q_['p'][1]<62:
        q_['p']=[q_['p'][0]+73,q_['p'][1]+30.5,*q_['p'][2:]]
        if q_['w']: q_['w']=[[a_+73,b_+30.5] for a_,b_ in q_['w']]
KC={'О':'#c62828','В':'#c62828','Б':'#0e7c86','П':'#1d6fb8','Г':'#d98200','Ц':'#2f7d4f'}; FC=[(-26,40),(-26,62),(0,62),(0,84),(8,98),(60,102),(108,102),(140,104),(180,101),(213,101),(213,38),(206,-2),(160,-2),(128,16),(100,20),(56,20),(26,15.5),(6,15.5)]; FV=[(-717,113.6),(-717,155),(-806,155),(-806,112),(-770,112),(-770,76),(-717,76),(-717,105.0)]
def tier(q):
    z=q['p'][2]
    if z is None or z>96 or q['p'][0]<-640: return 'П'
    if q.get('gr')=='Тоннель': return 'Т'
    return {12:'1',6:'2'}.get(z,'3')
def dots(ax,P,sel,r=2.5,fs=5.6,off={}):
    done={}
    for q in N:
        if not sel(q): continue
        c=KC[q['c'][0]]
        if q['w']: ax.plot(*zip(*[P(a,b) for a,b in q['w']]),color=c,lw=1.8,ls=(0,(3,1.6)),zorder=18)
        x,y=(q['p'][0],q['p'][1]) if not q['w'] else ((q['w'][0][0]+q['w'][-1][0])/2,(q['w'][0][1]+q['w'][-1][1])/2); a,b=P(x,y); dx,dy=off.get(q['c'],(0,0)); k=q['c']
        
        near=[v for kk,v in done.items() if kk[0]==k and math.hypot(a-v[0],b-v[1])<(4.2 if q['m']!='sit' else 5)]
        if near and k!='О1' and k!='О15' and k!='О16' or k=='Г' and near: continue
        done[(k,len(done))]=(a,b)
        if dx or dy: ax.plot([a,a+dx],[b,b+dy],color=c,lw=.8,zorder=18); ax.plot(a,b,'o',ms=3,color=c,zorder=19)
        ax.add_patch(plt.Circle((a+dx,b+dy),r,fc=c,ec='white',lw=.7,zorder=20)); ax.text(a+dx,b+dy-.05,k,fontsize=fs,weight='bold',color='white',ha='center',va='center',zorder=21)
def rooms(ax,P,k,z,fs=3.7):
    for a in AR:
        if abs(a[2]-z)>.2 or a[3]-a[0]<2.6 or a[0]<-47: continue
        t=a[5].split(' — ')[0]; hot=t in('7.3','7.20','7.21','7.0','6','6.1','С'); w_,h_=(a[3]-a[0])*k,(a[4]-a[1])*k
        ax.add_patch(Rectangle(P(a[0],a[1]),w_,h_,fc='#fff3cf' if hot else '#fbfaf6',ec='#555',lw=.5,zorder=5)); 
        if w_>4 and h_>2.5 and len(t)<6: ax.text(*P((a[0]+a[3])/2,(a[1]+a[4])/2),t,fontsize=fs,ha='center',va='center',color='#777',zorder=6)
def legend(x,y):
    for i,(k,t) in enumerate((('О','Особый пост: жилет, рация, баллончик, дубинка, пистолет 9 мм'),('В','Вышка: то же самое'),('П','Обычный пост: жилет, рация, баллончик, дубинка'),('Б','Дежурная пара яруса: идёт на тревогу, посты с места не снимаются'),('Г','Дежурная группа, 6 человек: тяжёлые жилеты, щиты, 2 установки с резиновой картечью'),('Ц','Центральный пост 7.3 и оружейная 7.20'))): ax.add_patch(plt.Circle((x,y-i*5.6),2.4,fc=KC[k],ec='none')); ax.text(x,y-i*5.6-.05,k,fontsize=6,weight='bold',color='white',ha='center',va='center'); ax.text(x+5,y-i*5.6,t,fontsize=6.8,va='center')
    ax.plot([x-2.4,x+2.4],[y-34]*2,color='#444',lw=1.8,ls=(0,(3,1.6))); ax.text(x+5,y-34,'Путь обхода',fontsize=6.8,va='center')
# 1
fig,ax=fr('Посты охраны: поверхность',1,'схема'); k=1.02; P,fill=base(-34,222,-8,112,30,160,k); ax.text(30,286,'Площадка Научного совета: 25 особых постов, внутри здания 6 обычных',fontsize=8.5,weight='bold')
ax.plot(*zip(*[P(*p) for p in FC+FC[:1]]),color='k',lw=1.5,zorder=8); R(P,k,71,34,100,78,'Здание\nНаучного совета',fc='#fff3cf',fs=6.6)
for a in AR:
    if 'выход на поверхность' in a[5] or 'Вертолёт' in a[5] or 'Радиотел' in a[5]: a[3]<222 and R(P,k,a[0],a[1],a[3],a[4],a[5].split(' — ')[0].split(' (')[0].replace('Вертолётная площадка','Вертолёт'),fs=5,lw=.7)
dots(ax,P,lambda q: tier(q)=='П' and q['p'][0]>-100,r=2.2,fs=4.4,off={'О12':(5,0)})
k2=1.02; P2,f2=base(-812,-640,28,160,30,18,k2*.98); k2*=.98; ax.text(30,151,'Портал: 10 особых. Центр посетителей: 5 обычных. Гараж: 2 обычных',fontsize=8.5,weight='bold'); ax.plot(*zip(*[P2(*p) for p in FV]),color='k',lw=1.5,zorder=8)
R(P2,k2,-800,118.5,-743.5,149,'Центр посетителей',fc='#fff3cf'); R(P2,k2,-745,80,-722,104,'Стоянка',fs=5.6,lw=.7); R(P2,k2,-696,76,-678,91,'Гараж',fs=5.6,lw=.7); R(P2,k2,-702,31.5,-678,45,'Охладители',fs=4.6,lw=.7); R(P2,k2,-701.6,50.6,-696.6,53.8,'',lw=.8); R(P2,k2,-662,55,-645,65,'Тоннель',fs=5.6,fc='#ddd')
dots(ax,P2,lambda q: tier(q)=='П' and q['p'][0]<-640,r=2.1,fs=4.2); legend(215,146)
for i,t in enumerate(('О1  КПП-С: 6 человек, по обе стороны ворот','В1–В4  вышки по углам','О2–О9  обход ограды, 8 участков примерно по 60 м, со всеми лестницами','О10  вертолётная площадка, двое: порядок и мусор','О11  главный вход, О12  запасной, О13  стоянка, О14  лестница Л2','О15  въезд в тоннель, по 3 с каждой стороны','О16  пропускной пункт, по 2 с каждой стороны','П10  тоннель: два обходчика, каждый на своей половине')): ax.text(212,104-i*6,t,fontsize=7,va='center')
out(1)
# 2
def under(ax,x0,ys,k,fs=3.7,ttl=8.5,r_d=2.2,f_d=4.4):
    for z,y0,t in ((12,ys[0],'Ярус −1'),(6,ys[1],'Ярус −2'),(0,ys[2],'Ярус −3')):
        O={12:32,6:33,0:10}[z]; P=lambda x,y,y0=y0,O=O:(x0+(x+46)*k,y0+(y-O)*k); rooms(ax,P,k,z,fs); ax.text(x0,y0+(69-O)*k,t,fontsize=ttl,weight='bold')
        dots(ax,P,lambda q: tier(q)=={12:'1',6:'2',0:'3'}[z],r=r_d,fs=f_d,off={'Ц1':(-4,-9),'Ц2':(3,-10),'Ц3':(-8,-1),'Ц4':(11,-1),'Г':(11,-4)})
fig,ax=fr('Посты охраны: три яруса под землёй',2,'схема'); under(ax,28,(206,152,48),.95)
ax.add_patch(Rectangle((302,128),110,64,fc='white',ec='#999',lw=.6,zorder=30))
for i,t in enumerate(('П11  вестибюль: стойка, досмотр, лифты','П12–П14  обходы К1    П15  связь, шифры','П16  галерея    П17  фонд    П18  Д1 и Д2','П19–П21  обходы К2    П22  зал 5, двое','П23  совет    П24  над залом 1    П25  серверная','П26–П28  обходы 0.1    П29–П31  обходы 0.6 и 0.2','П32, П33  галереи 0.8 и 0.4    П34  машинный зал','П35  криостанция    П36  архив    П37  тоннель')): ax.text(305,186-i*7.4,t,fontsize=6.8,va='center',zorder=31)
out(2)
# 3
fig,ax=fr('Оружейная 7.20, дежурная группа 7.21, расчёт людей',3,'1:100'); k=10; ox,oy=30,140; P=lambda x,y:(ox+(x-88)*k,oy+(y-33.4)*k*.95); 
r_=lambda x0,y0,x1,y1,t='',fc='#fbfaf6',lw=2.4,fs=6.6,ec='k',z=4: (ax.add_patch(Rectangle(P(x0,y0),(x1-x0)*k,(y1-y0)*k*.95,fc=fc,ec=ec,lw=lw,zorder=z)),t and ax.text(*P((x0+x1)/2,(y0+y1)/2),t,fontsize=fs,ha='center',va='center',zorder=z+5,linespacing=1.2))
r_(88.9,42,94,48,'7.20 выдача',fc='#fff3cf'); r_(94,42,102,48,'7.20 хранилище',fc='#ffe2d6'); r_(88.9,34,102,42,'',fc='#eef4ff'); ax.text(*P(95.4,39.6),'7.21 дежурная группа, 6 человек',fontsize=6.6,ha='center',zorder=9)
T_=dict(lw=.7,fs=5,z=8,fc='white'); r_(94.95,42.15,97.55,42.7,'пистолеты, 50 мест',**T_); r_(97.75,42.15,98.7,42.7,'патроны',**T_); r_(98.95,42.15,100.3,42.7,'картечь, 2',**T_); r_(101.2,42.95,101.85,46.15,'6 жи-\nлетов',**T_); r_(99.5,47,101.2,47.72,'4 щита',**T_); r_(96.3,47,98.5,47.8,'чистка',**T_); r_(94.2,44.45,94.95,46.55,'стол',**T_); r_(89.1,46.3,89.75,47.1,'раз-\nряд',**T_); r_(92.6,37.2,95.4,38.4,'стол',**T_); r_(90.1,34.2,93.1,34.8,'кухня',**T_); r_(96.4,41.3,99.6,41.83,'шкафы',**T_)
for x0,y0,x1,y1,t,dx,dy in ((91.2,48,92.3,48,'из поста 7.3',0,5),(94,42.45,94,43.55,'дверь на\nдве карты',9,2),(89.7,42,90.8,42,'',0,0)): ax.plot(*zip(P(x0,y0),P(x1,y1)),color='white',lw=4,zorder=10); ax.plot(*zip(P(x0,y0),P(x1,y1)),color='#c62828' if 'карты' in t else '#2f7d4f',lw=2.2,zorder=11); a,b=P((x0+x1)/2,(y0+y1)/2); t and ax.text(a+dx,b+dy,t,fontsize=6.2,ha='center',va='center',zorder=12)
ax.plot(*zip(P(94,44.5),P(94,46.5)),color='#1d6fb8',lw=4,zorder=11); a,b=P(94,45.5); ax.text(a-10,b,'окно\nвыдачи',fontsize=6.2,ha='center',va='center',color='#1d6fb8')
n24=sum(q['h']==24 for q in N); nd=len(N)-n24; a24=n24*5; ad=math.ceil(nd*2.5); print('всего',len(N),'сутки',n24,'день',nd,a24,ad)
x=190; ax.text(x,284,'Сколько людей нужно',fontsize=9.5,weight='bold'); L=[('Охранников на местах днём',str(len(N))),('из них круглосуточно',str(n24)),('только днём',str(nd)),('На одно круглосуточное место: 8760 ч в год / 1750 ч на человека','5 человек'),('Круглосуточные места',f'{n24} × 5 = {a24}'),('Дневные места: 12 ч × 365 / 1750 ч = 2,5',f'{nd} × 2,5 = {ad}'),('Всего нужно',f'{a24+ad} человек'),('Штат охраны, решён 26.12','470 человек'),('Запас сверх постов',f'{470-a24-ad} человека')]
for i,(p,q) in enumerate(L): y=275-i*7.6; ax.text(x,y,p,fontsize=7.6,va='center',weight='bold' if i in(6,8) else 'normal'); ax.text(x+214,y,q,fontsize=7.6,va='center',ha='right',weight='bold' if i in(6,8) else 'normal'); ax.plot([x,x+214],[y-3.8]*2,lw=.3,color='#999')
ax.text(x,199,'Порядок с оружием',fontsize=9.5,weight='bold')
for i,t in enumerate(('Пистолет выдаёт дежурный через окно: карта, фамилия, номер, подпись.','Дверь хранилища открывают двое: дежурный и начальник смены.','Пистолеты и патроны лежат в разных сейфах.','С оружием не выходят за зону своего поста.','Смена закрыта, когда сдано всё.','В машинном зале, криозоне и энергоцентрах оружия нет.')): ax.text(x,190-i*7,f'{i+1}.  {t}',fontsize=7.6,va='center')
ax.text(30,128,'Допущение проекта',fontsize=9.5,weight='bold'); ax.text(30,122,'Обычной частной охране в кантоне Берн пистолет для охраны здания не дают. Поэтому считаем, что власти\nпризнали CSS особо важным объектом и дали охране режим, похожий на режим охраны атомных станций\n(постановление VBWK). Автоматического оружия нет. Пока это допущение, а не готовое разрешение.',fontsize=7.6,va='top',linespacing=1.5)
ax.text(30,100,'Как охрана держит нападение',fontsize=9.5,weight='bold'); ax.text(30,94,'Ограда и камеры замечают людей заранее. Центральный пост запирает ворота, шлюзы и бронедвери и сразу\nвызывает полицию кантона. Люди уходят по эвакуационным путям. Дежурная пара яруса идёт на место, обходчики\nостаются на маршруте, особые посты и дежурная группа держат входы до приезда полиции.',fontsize=7.6,va='top',linespacing=1.5)
out(3); pdf.close()
# картина на стене 7.21
fig=plt.figure(figsize=(14.5,8.15)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,290); ax.set_ylim(0,163); ax.axis('off'); fig.patch.set_facecolor('#eee6d0'); ax.text(145,156,'РАССТАНОВКА ПОСТОВ',fontsize=26,weight='bold',ha='center',va='center')
under(ax,10,(98,64,2),.60,3,15,2.6,7)
for i,(c,t) in enumerate((('О','особые, пистолет'),('П','обычные'),('Ц','центральный пост'),('Г','дежурная группа'))): ax.add_patch(plt.Circle((205,60-i*14),4.5,fc=KC[c])); ax.text(205,59.8-i*14,c,fontsize=12,weight='bold',color='white',ha='center',va='center'); ax.text(213,60-i*14,t,fontsize=17,va='center')

fig.savefig('/home/claude/css3d/postyplan_src.png',dpi=110); plt.close(fig)
