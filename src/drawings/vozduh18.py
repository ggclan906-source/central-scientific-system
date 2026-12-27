exec(open('/home/claude/tsns/vent18s.py').read().split("if __name__=='__main__':")[0])
import matplotlib.pyplot as plt, math
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch
NS=6; K1=lambda v:f'{round(v/10)*10:,.0f}'.replace(',','\u2009')
def fr(t,n,sc):
    fig,ax=frame(t,n,sc)
    for q in list(ax.texts)+list(fig.texts):
        q.set_text(q.get_text().replace('24.12.2026','25.12.2026').replace('ред. 13','схема воздуха').replace('Листов 22',f'Листов {NS}').replace('CSS-HQ-AR-001','CSS-HQ-V-001'))
    return fig,ax
def ln(P,pts,c,lw=2.0,ls='-'): ax.plot(*zip(*[P(*p) for p in pts]),lw=lw,color=c,zorder=7,solid_joinstyle='round',solid_capstyle='butt',ls=ls)
def lab(P,t,k,fs,x0,x1):
    for (no,tt),q in Q.items():
        if tt!=t: continue
        r=r_.get((no,t)); 
        if r is None: continue
        cx,cy_=r['x']+r['w']/2,r['y']+r['h']/2
        if not x0<cx<x1 or r['kind'] not in('room','corr') or no in('0.1','0.2','0.6','К1','К2') : continue
        big=min(r['w'],r['h'])*k; tb=dict(fc='white',ec='none',pad=.7) if no in('5.4','5.5','7.16','0.3','0.4','7.11') else None
        if no=='0.4': continue
        s=0 if no in EXO_ else q['s']; e=q['e']; a,b=P(cx,cy_); f=fs if big>9 else fs*.8
        ax.text(a,b+f*.42,no,fontsize=f,weight='bold',ha='center',va='center',zorder=12,bbox=tb)
        if no in('8.3','8.7'): ax.text(a,b-f*.25,'своя шахта',fontsize=f*.72,ha='center',va='center',zorder=12,bbox=tb); continue
        if big<7: continue
        ax.text(a,b-f*.12,'+'+K1(s) if s else '+0',fontsize=f*.86,color=IN,ha='center',va='center',zorder=12,bbox=tb); ax.text(a,b-f*.56,'−'+K1(e),fontsize=f*.86,color=CR if no in('3','3.1') else OUT,ha='center',va='center',zorder=12,bbox=tb)
EXO_={'7.12','7.16','0.9','0.10'}
def note(P,x,y,t,c='#222',fs=6.8,ha='center'): a,b=P(x,y); ax.text(a,b,t,fontsize=fs,color=c,ha=ha,va='center',zorder=14,linespacing=1.2,bbox=dict(boxstyle='round,pad=.25',fc='white',ec=c,lw=.6))
def shaft_(P,k,no,c,dx=0,dy=0,fs=8):
    r=next(r for r in TD.R if r['no']==no); ax.add_patch(Rectangle(P(r['x'],r['y']),r['w']*k,r['h']*k,fc=c,ec='k',lw=.4,zorder=9)); a,b=P(r['x']+r['w']/2,r['y']+r['h']/2); ax.text(a+dx,b+dy,no,fontsize=fs,weight='bold',color=c,ha='center',va='center',zorder=13)
LEG='Синее число — сколько воздуха подаём в комнату, рыжее — сколько забираем. Всё в м³/ч. Фиолетовое — уходит в шахту криозоны В1.'
pdf=PdfPages('/mnt/user-data/outputs/CSS_vozduh_shema.pdf')
def out(n): pdf.savefig(fig); fig.savefig(f'/home/claude/tsns/voz18_{n}.png',dpi=110); plt.close(fig)
# ---------- 1. ярус −3
fig,ax=fr('Ярус −3: распределение воздуха',1,'1:710'); k=1.42; P=mini(ax,0,-46,212,6,108,28,125,k,.6,names=False); ax.text(28,281,'Ярус −3. '+LEG,fontsize=7.4,va='center'); lab(P,0,k,8,-46,212)
g=lambda kk,n:f"{K1(seg[kk][n])} м³/ч · {T(D[kk][n])} мм"; K=lambda v:K1(round(v/100)*100)
N_,Sx=33.0,31.0
ln(P,[(175,10),(175,15)],IN,4); ln(P,[(190,24),(190,N_)],IN,5); ln(P,[(190,N_),(137,N_)],IN,5); ln(P,[(137,N_),(57,N_)],IN,3.6); ln(P,[(57,N_),(24.4,N_),(24.4,28)],IN,2.6); ln(P,[(24.4,N_),(-38,N_)],IN,1.6); ln(P,[(141.8,N_),(141.8,41)],IN,2.4); ln(P,[(135.2,N_),(135.2,58.4)],IN,2.6); ln(P,[(56.9,N_),(56.9,58.4)],IN,2.4); ln(P,[(-40,58.4),(192,58.4)],IN,2.0)
ln(P,[(193,10),(193,15)],OUT,4); ln(P,[(183,24),(183,Sx)],OUT,5); ln(P,[(183,Sx),(139.4,Sx)],OUT,5); ln(P,[(139.4,Sx),(61.4,Sx)],OUT,3.6); ln(P,[(61.4,Sx),(25.6,Sx),(25.6,28)],OUT,2.6); ln(P,[(142.6,Sx),(142.6,41)],OUT,2.6); ln(P,[(139.35,Sx),(139.35,61.6)],OUT,1.8); ln(P,[(61.4,Sx),(61.4,61.6)],OUT,2.4); ln(P,[(-40,61.6),(190,61.6)],OUT,1.8)
ln(P,[(94,97),(126,97),(131,92)],CR,4); ln(P,[(156,93),(133,93)],CR,3)
for q,c,dx,dy in (('В1',CR,-11,0),('В2',EN,-9,0),('В3',EN,9,0),('В4',IN,-9,0),('В5',OUT,9,0),('В6',ST,-9,-4),('В7',ST,0,-7)): shaft_(P,k,q,c,dx,dy)
note(P,112,22 if False else 14,'','#222') if False else None
note(P,72,19,f"Главные трубы в галерее 0.2, у камеры 9.2:\nприток {K(seg['s']['M1'])} м³/ч · 1900×1400 мм\nвытяжка {K(seg['e']['M1'])} м³/ч · 1600×1400 мм"); note(P,10,19,f"Дальше на запад:\nприток {K(seg['s']['M2'])} м³/ч · 1500×1000 мм\nвытяжка {K(seg['e']['M2'])} м³/ч · 1500×1000 мм")
note(P,108,103.6,'авария: 190 000 м³/ч, забор сверху (гелий) и у пола (азот)',CR,6.4)
for x in (145.4,159.2,189.3,7.4,-4.8,-34.7): a,b=P(x,37.4); ax.add_patch(Rectangle((a-1.6,b-1.0),3.2,2.0,fc='#c81e1e',ec='k',lw=.4,zorder=13))
for x in (152.6,164.8,194.8,14.6,.8,-29.2,180.7,182.3,-13.3,-11.7): a,b=P(x,52.6); ax.add_patch(Rectangle((a-1.6,b-1.0),3.2,2.0,fc='#c81e1e',ec='k',lw=.4,zorder=13))
rr=(134,100,22,14.5); ax.add_patch(Rectangle(P(rr[0],rr[1]),rr[2]*k,rr[3]*k,fc='#f5effe',ec='k',lw=1.2,zorder=8)); a,b=P(145,107); ax.text(a,b+3,'3.4',fontsize=8,weight='bold',ha='center',va='center',zorder=12); ax.text(a,b-1.5,'+'+K1(Q['3.4',0]['s']),fontsize=6.9,color=IN,ha='center',va='center',zorder=12); ax.text(a,b-5.5,'−'+K1(Q['3.4',0]['e']),fontsize=6.9,color=CR,ha='center',va='center',zorder=12); ln(P,[(143.3,96),(143.3,100)],'k',3); ln(P,[(134,104),(131,104),(131,95)],CR,2.4)
yy=108
for i,(c,t) in enumerate(((IN,'приток'),(OUT,'вытяжка'),(CR,'криозона, только через В1'),(ST,'стояки на ярусы −2 и −1'),('#c81e1e','противовзрывной и герметический клапан'))): ax.plot([28,38],[yy-i*6.5]*2,lw=4,color=c); ax.text(41,yy-i*6.5,t,fontsize=7.4,va='center')
R_=[('Поступает через В4',K(tot['s'])),('Уходит через В5',K(tot['e'])),('Уходит через В1',K(cry)),('Подсос из тоннеля',K(tot['e']+cry-tot['s']))]
table(ax,150,112,[('Баланс, обычная работа',62),('м³/ч',22)],R_,5.4,7.4); ax.text(150,76,'Вытяжка немного больше притока: воздух идёт\nв комплекс, а не наружу через ворота.',fontsize=7,linespacing=1.3,va='top'); out(1)
# ---------- 2, 3. ярусы −2 и −1
def up(t,n,k,x1,y1,name,c):
    global fig,ax
    fig,ax=fr(f'Ярус {name}: распределение воздуха',n,'1:%d'%(1000/k)); P=mini(ax,t,10,x1,24,y1,28,104 if t==1 else 118,k,.8,names=False); ax.text(28,283,f'Ярус {name}. '+LEG,fontsize=7.4,va='center'); lab(P,t,k,10 if t==1 else 8,10,x1); e=154 if t==1 else 208
    ln(P,[(24.5,28),(21.4,28),(21.4,60.7)],IN,2.4); ln(P,[(15,60.7),(e,60.7)],IN,3); ln(P,[(141.3,42),(141.3,60.7)],IN,2.4); ln(P,[(25.5,27),(22.6,27),(22.6,63.3)],OUT,2.4); ln(P,[(15,63.3),(e,63.3)],OUT,3); ln(P,[(142.7,42),(142.7,63.3)],OUT,2.4); shaft_(P,k,'В6',ST,11,0); shaft_(P,k,'В7',ST,12,-3)
    q=Q[('К2' if t==1 else 'К1'),t]; a,b=P(100,62); ax.text(a,b,f"{c}   +{K1(q['s'])}  −{K1(q['e'])}",fontsize=7.4,weight='bold',ha='center',va='center',zorder=14,bbox=dict(fc='white',ec='none',pad=.8)); L=[q for q in Q.values() if q['T']==t]
    note(P,116 if t==1 else 178,33,'От В6: приток '+g('s',c+'В6')+'\nвытяжка '+g('e',c+'В6')); note(P,88 if t==1 else 88,29.5,'От В7: приток '+g('s',c+'В7')+'\nвытяжка '+g('e',c+'В7'))
    rows=[('Людей одновременно',sum(q['n'] for q in L)),('Приток, м³/ч',K(sum(q['s'] for q in L))),('Вытяжка, м³/ч',K(sum(q['e'] for q in L)))]; table(ax,28,92 if t==1 else 100,[(f'Весь ярус {name}',58),('',20)],rows,5.4,7.4)
    return P
P=up(1,2,2.35,160,92,'−2','К2'); para(ax,28,62,'Как читать',['Трубы лежат в служебном этаже над коридором К2. В комнату уходит отвод, видна только решётка.','Санузлы 7.16: приток 0. Воздух заходит из коридора и уходит в вытяжку, поэтому запах не выходит.','Если один стояк закрыт, второй держит весь ярус на половине расхода.'],100,7.2,4.6); out(2)
P=up(2,3,1.72,226,114,'−1','К1'); 
for d,xc in (('Д1',173),('Д2',207)):
    L=[q for q in Q.values() if q['no'].startswith(d+'.')]; a,b=P(xc,90); ax.text(a,b+6,d,fontsize=11,weight='bold',ha='center',zorder=12); ax.text(a,b-1,'+'+K1(sum(q['s'] for q in L)),fontsize=8.6,color=IN,ha='center',zorder=12); ax.text(a,b-7,'−'+K1(sum(q['e'] for q in L)),fontsize=8.6,color=OUT,ha='center',zorder=12); ax.text(a,b-13,'по комнатам: лист 4',fontsize=6.6,ha='center',zorder=12)
para(ax,28,70,'Как читать',['Столовая 7.11: вытяжка больше притока из-за кухонного зонта. Недостающий воздух приходит из коридора.','Дочерние комплексы Д1 и Д2 разобраны по комнатам на листе 4.','Конференц-зал 7.7 и столовая 7.11: расход посчитан на полный зал. Когда там пусто, датчик углекислого газа прикрывает заслонку.'],110,7.2,4.6); out(3)
# ---------- 4. дочерний комплекс по комнатам
fig,ax=fr('Дочерний комплекс Д1 по комнатам (Д2 — зеркально такой же)',4,'1:200'); k=4.6; ox,oy=34,40
P=lambda x,y:(ox+(x-158)*k,oy+(y-64)*k); L=[q for q in Q.values() if q['no'].startswith('Д1.')]; ds=sum(q['s'] for q in L); de=sum(q['e'] for q in L)
ax.text(28,283,'Каждая комната закрыта, поэтому у каждой своя решётка притока и своя решётка вытяжки. Всё в м³/ч.',fontsize=8,va='center')
import math
for q in L:
    x0,y0,x1,y1=q['rect']; a,b=P(x0,y0); ax.add_patch(Rectangle((a,b),(x1-x0)*k,(y1-y0)*k,fc='#fbfaf6' if q['no'][-1] not in 'квл' else '#eeece4',ec='k',lw=1.5,zorder=3)); cx,cy=P((x0+x1)/2,(y0+y1)/2); W_,H_=(x1-x0)*k,(y1-y0)*k; no=q['no']; vert=no.endswith('.к')
    if no.endswith('.в') : ax.text(cx,cy+3,'вход',fontsize=6.4,ha='center',va='center',zorder=12); ax.text(cx,cy-2,'+%s −%s'%(K1(q['s']),K1(q['e'])),fontsize=5.6,ha='center',va='center',zorder=12); continue
    if vert: ax.text(cx,cy,'коридор   +%s  −%s'%(K1(q['s']),K1(q['e'])),fontsize=7.4,rotation=90,ha='center',va='center',zorder=12); continue
    if H_<14: ax.text(cx,cy,'проход к лестнице Л4   +%s  −%s'%(K1(q['s']),K1(q['e'])),fontsize=6,ha='center',va='center',zorder=12); continue
    small=W_<34; nm=textwrap.fill(q['name'],16 if small else 32); f=7.6 if not small else 6.4
    ax.text(cx,cy+H_*.26 if H_>30 else cy+H_*.30,no,fontsize=f+1.4,weight='bold',ha='center',va='center',zorder=12); ax.text(cx,cy+(H_*.02 if H_>30 else H_*.05),nm+(f"\nлюдей {q['n']}" if q['n'] else ''),fontsize=f-1,ha='center',va='center',zorder=12,linespacing=1.15)
    yb=cy-H_*.32; ax.text(cx-1.5,yb,'+'+K1(q['s']),fontsize=f+.6,color=IN,ha='right',va='center',zorder=12,weight='bold'); ax.text(cx+1.5,yb,'−'+K1(q['e']),fontsize=f+.6,color=OUT,ha='left',va='center',zorder=12,weight='bold')
rows=[(q['no'],textwrap.shorten(q['name'],34,placeholder='…'),q['n'] or '—',K1(q['s']),K1(q['e']),q['why']) for q in sorted(L,key=lambda q:(q['no'][3:].isdigit()==False,int(q['no'][3:]) if q['no'][3:].isdigit() else 99))]
y_=table(ax,190,272,[('№',14),('Комната',56),('Людей',14),('Приток',17),('Вытяжка',18),('По чему считал',48)],rows+[('Д1','Весь комплекс',sum(q['n'] for q in L),K1(ds),K1(de),'')],5.6,6.8)
para(ax,190,y_-10,'Как читать',[f'Раньше стояло «+2,6 −2,6». Это были тысячи: 2 640 м³/ч на весь комплекс. Теперь {K1(ds)} м³/ч, и расписано по комнатам.','Норма поднята с 36 до 45 м³/ч на человека. Углекислого газа при этом около 900 ppm, это хороший воздух для работы.','Даже в пустой комнате воздух меняется полностью раз в час.',f'Вытяжка больше притока на {K1(de-ds)} м³/ч: это санузлы и кухонный зонт. Недостающее приходит из коридора, поэтому запахи не выходят.','Одна решётка даёт до 320 м³/ч. Где нужно больше, их несколько: так не дует и не шумит.'],110,7.2,4.6); out(4)
# ---------- 4. гелий и шум
fig,ax=fr('Сбор гелия и защита от шума',5,'схема')
def bx(x,y,w,h,t,c,fs=7.2,fc='white',ls='-'): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=2',fc=fc,ec=c,lw=1.3,ls=ls,zorder=3)); ax.text(x+w/2,y+h/2,t,fontsize=fs,ha='center',va='center',zorder=4,linespacing=1.25)
def ar(p,q,c,ls='-',lw=1.8): ax.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='-|>',lw=lw,color=c,ls=ls,shrinkA=0,shrinkB=0),zorder=5)
ax.text(28,283,'Три пути гелия: первые два ничего не выбрасывают',fontsize=10,weight='bold')
ax.text(28,272,'1. Обычная работа',fontsize=8,weight='bold'); y=252
for i,t in enumerate(('Криостаты\nи баки 3.1','Испарённый\nгелий','Компрессоры\n(2 + 1 запасной)','Очистка','Ожижители','Снова жидкий\nв баки')): bx(28+i*44,y,37,14,t,IN,fc='#eef5fb'); ar((65+i*44,y+7),(72+i*44,y+7),IN) if i<5 else None
ax.text(28,244,'2. Сбой: сработал предохранительный клапан, криостат потерял вакуум',fontsize=8,weight='bold'); y=224
for i,t in enumerate(('Криостат 1000 л\n= 750 м³ газа','Закрытый\nколлектор','Подогреватель','Газгольдер\n800 м³ (3.4)','Компрессор,\nбаллоны','Очистка и\nожижители')): bx(28+i*44,y,37,14,t,'#0f766e',fc='#ecf7f4'); ar((65+i*44,y+7),(72+i*44,y+7),'#0f766e') if i<5 else None
ax.text(28,216,'3. Авария: труба лопнула прямо в зале, газ уже в воздухе',fontsize=8,weight='bold'); y=196
for i,t in enumerate(('Датчик O₂','Сирена, люди\nвыходят','Вытяжка В1\n190 000 м³/ч','Глушитель','Труба 9 м,\nструя вверх','Воздух с примесью\nгелия и азота')): bx(28+i*44,y,37,14,t,CR,fc='#f5effe'); ar((65+i*44,y+7),(72+i*44,y+7),CR) if i<5 else None
para(ax,300,270,'Почему третий путь нельзя закрыть',['190 000 м³/ч — это вдвое больше, чем обычный воздух всего комплекса. От одного криостата в нём 2–3 % гелия.','Гелий и азот не ядовиты и не греют климат: азота в воздухе и так 78 %.','Опасность другая: они вытесняют кислород. Если вытяжку закрыть, люди в зале задохнутся.','Гелий жаль терять: он дорогой и невосполнимый. Поэтому его ловят раньше, на путях 1 и 2.'],58,7.4,4.7)
ax.text(28,182,'Шум на поверхности',fontsize=10,weight='bold')
def nz(q,dp,r,sil): Lw=37+10*math.log10(q)+20*math.log10(dp)-5; a=Lw-8-20*math.log10(r); return round(Lw),round(a),round(a-sil)
rows=[]; tt=0
for no,wh,q,dp,r,sil,when in (('В4','приток',tot['s']/3600,1200,56,35,'всегда'),('В5','вытяжка',tot['e']/3600,1200,40,40,'всегда'),('В1','аварийная вытяжка',188000/3600,900,22,30,'авария; проверка днём'),('Л1–Л8','подпор лестниц',1.5,250,26,15,'пожар; проверка днём')):
    a,b,c=nz(q,dp,r,sil); rows.append((no,wh,a,r,b,sil,c,when)); tt+=10**(c/10) if when=='всегда' else 0
for no,r in (('В2',51),('В3',26)): b=round(125-8-20*math.log10(r)); rows.append((no,'дизели',125,r,b,45,b-45,'нет сети; проверка днём'))
yy=table(ax,28,176,[('Шахта',16),('Что',34),('У вентилятора, дБ',28),('До дома, м',19),('У дома без защиты',30),('Глушитель, дБ',24),('У дома с глушителем',33),('Когда шумит',42)],rows,6.0,7.2)
NT=10*math.log10(tt); ax.text(28,yy-7,f'Ночью работают только В4 и В5: у ближайшего дома вместе около {NT:.0f} дБ. Это тише спокойной комнаты. Швейцарская норма ночью — 45 дБ (жилая зона).',fontsize=7.8,weight='bold')
para(ax,28,yy-18,'Чем глушим',['Вентиляторы стоят внизу, под 100 м скалы, на пружинных опорах.','Пластинчатые глушители в шахтах: внизу 3 м и наверху 2 м. Пластины из каменной ваты в стальных листах.','Наверху шумозащитные решётки, скорость воздуха в них не выше 2,5 м/с, поэтому они не свистят.','У дизелей двойные глушители выхлопа. Проверка раз в месяц, только днём.'],120,7.2,4.7)
ax.text(28,36,'Оценка по простым формулам: шум вентилятора по расходу и давлению, ослабление только расстоянием. Шум дизеля (125 дБ) и глушители — моё допущение.\nДля настоящего проекта нужен замер и расчёт акустика.',fontsize=6.4,linespacing=1.3); out(5)
# ---------- 6. таблица
fig,ax=fr('Ведомость расхода воздуха по комнатам',6,'—'); srt=lambda q:(-q['T'],[int(c) if c.isdigit() else ord(c[0])*10 for c in __import__('re').split(r'(\d+)',q['no'].replace('.','')) if c])
L=[q for q in Q.values() if (q['kind'] in('room','corr') or q['no'] in('с13',)) and q['no'][0]!='с' and not q['no'].startswith(('Д1.','Д2.')) and q['no'] not in('8.3','8.7')]; L.sort(key=srt); L0=[q for q in Q.values() if q['no'].startswith('Д1.')]; EXT=[('Д1','−1','Дочерний комплекс 1 (лист 4)',sum(q['n'] for q in L0),f'{K1(ds)}',f'{K1(de)}','сумма по комнатам')]; EXT+=[('Д2',)+EXT[0][1:2]+('Дочерний комплекс 2 (как Д1)',)+EXT[0][3:]]; rows=EXT+[(q['no'],['−3','−2','−1'][q['T']],textwrap.shorten(q['name'],38,placeholder='…'),q['n'] or '—',K1(q['s']),K1(q['e']),q['why']) for q in L]
h=-(-len(rows)//2); cols=[('№',11),('Ярус',10),('Помещение',62),('Людей',12),('Приток',14),('Вытяжка',15),('По чему считал',40)]; table(ax,28,286,cols,rows[:h],4.35,6.0); table(ax,212,286,cols,rows[h:],4.35,6.0); ax.text(28,286-4.35*(h+1)-7,'Комнаты Ж в обычное время проветриваются от общей системы, при пожаре — от своих баллонов.  Приток и вытяжка в м³/ч. 45 м³/ч на человека или один полный обмен в час, что больше.',fontsize=7); out(6); pdf.close(); print(rows and len(rows),NT)
