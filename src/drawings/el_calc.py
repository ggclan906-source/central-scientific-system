"""Электрика штаб-квартиры CSS: нагрузки снизу вверх, щиты, кабели, розетки. Один источник для листов и для 3D."""
import json,math
from collections import defaultdict,OrderedDict
W=json.load(open('/home/claude/css3d/godot/world.json')); O=json.load(open('/home/claude/css3d/godot/out.json')); V=json.load(open('/home/claude/tsns/vopr_calc.json'))
SKIP=('Т1','Т2','Лаз','x','Служебный','Площадка','Проход к шахте','с26т','Вертол','Радиотел','Мачта')
A=[]
seen=set()
for a in W['areas']+O['areas']:
    n=a[5]; no=n.split(' — ')[0]
    if n.startswith(SKIP) or no.startswith(('12.2','12.4','12.5')) and a[2]<1 or ' — ' not in n and 'холл' not in n and 'Буфет' not in n and 'ожидания' not in n and 'электрокаров' not in n: continue
    if 'выход на поверхность' in n or 'Газгольдер' in n and 0: continue
    x0,y0,z,x1,y1=a[:5]
    if no=='12.3' and z<1: x0,x1=78.3,102
    if (no,z,round(x0),round(y0)) in seen: continue
    seen.add((no,z,round(x0),round(y0))); A.append(dict(no=no,n=n,x0=x0,y0=y0,x1=x1,y1=y1,z=z,S=(x1-x0)*(y1-y0)))
CH=[c for c in W['chairs']+O['chairs']]
for r in A: r['ch']=sum(r['x0']<=c[0]<=r['x1'] and r['y0']<=c[1]<=r['y1'] and abs(r['z']-c[2])<1.6 for c in CH)
def cls(r):
    n=r['n'].lower(); no=r['no']
    if no in('8.2','8.4','8.6','8.8','3.1','3.4'): return 'опасн'
    if any(k in n for k in('лестни','тамбур','сбойка','проход','проезд','галерея','коридор','выход из','второй выход','запасной')) and no not in('5.1','1.2') : return 'проход'
    if any(k in n for k in('санузл','душев','гардероб')): return 'мокро'
    if 'ожидания' in n and no.startswith('Ж'): return 'ж'
    if no in('1','1.1','3','3.2','4','4.1','5.3','8.1','8.5','8.3','8.7','9.1','9.2','9.3','9.4','10','12.3','12.1') or 'гараж' in n: return 'техн'
    if any(k in n for k in('холл','вестибюль','фойе','зона ожидания','стоянка электрокаров','зал и выставка')): return 'холл'
    return 'комн'
LW={'проход':4,'комн':9,'мокро':7,'техн':6,'холл':7,'ж':5,'опасн':5}   # Вт/м² света, светодиоды
WORK=('5 ','7.1 ','7.2 ','7.2а','7.3','7.4','7.5','7.6','7.10','7.19','7.18','Ф.2','Ф.3','Ф.4','Ф.5','Д1.3','Д1.5','Д1.8','Д1.9','Д1.12','Д1.13','Д1.1 ','Д2.3','Д2.5','Д2.8','Д2.9','Д2.12','Д2.13','Д2.1 ','12.','3.3','С.4','С.5','С.6','С.11','П1 ','П4','П9','6.3','5.7','5.5','10 ','9.3','КПП','7.13','С.7','П2')
for r in A:
    r['c']=cls(r); r['L']=r['S']*LW[r['c']]/1000
    r['wp']=r['ch'] if r['c'] in('комн','техн') and any((r['no']+' ').startswith(w) for w in WORK) else 0
    r['R']=r['wp']*.30+(r['S']*4/1000 if r['c'] in('комн','техн','холл') else 0)     # место 300 Вт; прочие розетки 4 Вт/м²
def pan(r):
    z=r['z']; x=(r['x0']+r['x1'])/2
    if z>100: return 'ЩС' if r['no']!='КПП-С' else 'ЩС'
    if r['x1']<-600: return 'ЩП'
    if r['no'].startswith('Д1'): return 'ЩД1'
    if r['no'].startswith('Д2'): return 'ЩД2'
    if z<1: return 'ЩЭ-3З' if x<83 else 'ЩЭ-3В'
    if z<7: return 'ЩЭ-2З' if x<78 else 'ЩЭ-2В'
    return 'ЩЭ-1З' if x<78 else 'ЩЭ-1В'
for r in A: r['p']=pan(r)
# ---------- нагрузки: имя, расчётная кВт (одновременная), щит, класс надёжности (1 ИБП, 2 дизель, 3 можно отключить), источник
P1,P2,P3=1,2,3; LO=[]
def ld(g,n,p,b,k,src): LO.append(dict(g=g,n=n,p=p,b=b,k=k,src=src))
ld('ВОПР','Гелиевые машины, холод 4 К',V['Pel4_cons']/1000,'ЩК',P2,'расчёт ВОПР, осторожный'); ld('ВОПР','Азотные машины, холод 77 К',V['Pel77']/1000,'ЩК',P2,'расчёт ВОПР')
ld('ВОПР','Внешние серверы, сеть, шифрование',150,'ЩВ',P1,'расчёт ВОПР'); ld('ВОПР','Дисковый архив',V['P_hdd']/1000,'ЩВ',P1,'расчёт ВОПР'); ld('ВОПР','Аналоговый отсек',10,'ЩВ',P1,'расчёт ВОПР')
QC=V['P_cool_cons']/1000; ld('Холод и воздух','Компрессоры холода 9.1',QC*.8,'ЩХ',P2,'расчёт ВОПР, 80 %'); ld('Холод и воздух','Насосы холодной воды',QC*.2,'ЩН',P1,'расчёт ВОПР, 20 %')
ld('Холод и воздух','Вентиляторы 9.2, приток и вытяжка',50.4+47.3,'ЩН',P1,'схема воздуха: 98 200 и 92 300 м³/ч'); ld('Холод и воздух','Датчики газа, автоматика, клапаны',8,'ЩН',P1,'допущение')
ld('Вода','Насосы воды и стоков',4,'ЩН',P1,'схема воды'); ld('Вода','Горячая вода, баки 2 × 2 м³',24,'ЩН',P3,'допущение: 12 кВт на бак')
ld('Люди и связь','Экраны и пульты зала 5',35,'ЩЭ-2З',P1,'допущение'); ld('Люди и связь','Связь 7.4, шифры 7.5, радио 7.6',40,'ЩЭ-1В',P1,'допущение'); ld('Люди и связь','Охрана: камеры, двери, серверная 7.13',25,'ЩЭ-2В',P1,'допущение')
ld('Люди и связь','Кухня столовой 7.11',30,'ЩЭ-1В',P3,'допущение: плиты 60 кВт × 0,5'); ld('Люди и связь','Лифты, 2 шт.',18,'ЩС',P2,'допущение: 2 × 30 кВт × 0,3'); ld('Люди и связь','Зарядка электрокаров под землёй',12,'ЩЭ-3В',P3,'допущение'); ld('Люди и связь','Серверные Д1 и Д2',10,'ЩД',P1,'допущение: по 5 кВт')
S=lambda p,k,q=None:sum(r[k] for r in A if r['p']==p)
KL,KR=.75,.55
under=[p for p in ('ЩЭ-3З','ЩЭ-3В','ЩЭ-2З','ЩЭ-2В','ЩЭ-1З','ЩЭ-1В','ЩД1','ЩД2')]
for p in under+['ЩС','ЩП']:
    l,q=S(p,'L')*KL,S(p,'R')*KR; e=.25 if p!='ЩП' else .15
    ld('Свет и розетки',f'{p}: свет',l*(1-e),p,P2,'площадь × 4–9 Вт/м² × 0,75'); ld('Свет и розетки',f'{p}: аварийный свет',l*e,p,P1,'часть общего света'); w=sum(r['wp'] for r in A if r['p']==p)*.30*KR; ld('Свет и розетки',f'{p}: рабочие места',w,p,P1,'300 Вт × места × 0,55'); ld('Свет и розетки',f'{p}: прочие розетки',q-w,p,P3,'4 Вт/м² × 0,55')
sc=sum(r['S'] for r in A if r['z']>100 and r['no']!='КПП-С'); sv=sum(r['S'] for r in A if r['no'].startswith('П') and r['z']<-3)
ld('Поверхность','Тепловой насос здания совета',sc*.045/3,'ЩС',P2,f'{sc:.0f} м² × 45 Вт/м², насос 1 : 3'); ld('Поверхность','Вентиляция здания совета',6,'ЩС',P2,'допущение'); ld('Поверхность','Ограда совета, вышки, ворота, камеры',14,'ЩС',P1,'допущение'); ld('Поверхность','Телескоп и мачта связи',25,'ЩС',P2,'допущение')
ld('Поверхность','Тепловой насос центра посетителей',sv*.045/3,'ЩП',P3,f'{sv:.0f} м² × 45 Вт/м²'); ld('Поверхность','Кафе центра посетителей',10,'ЩП',P3,'допущение'); ld('Поверхность','Гараж: обогрев и ворота',10,'ЩП',P3,'допущение'); ld('Поверхность','Портал, КПП, наружный свет',8,'ЩП',P1,'допущение'); ld('Поверхность','Зарядка машин: 8 мест',35,'ЩП',P3,'допущение: 8 × 11 кВт × 0,4'); ld('Поверхность','Тоннель 616 м: свет и вентиляторы',12,'ЩП',P2,'допущение')
base=sum(l['p'] for l in LO); u=sum(l['p'] for l in LO if l['k']==1); ld('Потери','Нагрев ИБП, трансформаторов и кабелей',u*.05+base*.02,'ГРЩ',P2,'5 % от ИБП и 2 % от всего')
G=OrderedDict()
for l in LO: G.setdefault(l['g'],[]).append(l)
TOT=sum(l['p'] for l in LO); K={k:sum(l['p'] for l in LO if l['k']==k) for k in(1,2,3)}
D=dict(TOT=TOT,K=K,groups={g:sum(l['p'] for l in v) for g,v in G.items()})
cosf=.95; D['S']=TOT/cosf; D['I16']=D['S']/(3**.5*16); D['tr_half']=D['S']/2/1600; D['tr_one']=D['S']/3200; D['I400']=1600/(3**.5*.4); D['Ik']=D['I400']/.06/1000
D['nodrop']=K[1]+K[2]; D['dg']=TOT/2500; D['dg2']=D['nodrop']/2500; D['Ibus']=D['S']/(3**.5*.4); D['fuel7']=TOT*168*.25; D['fuel_have']=70600; D['fuel_days']=70600/(TOT*.25*24); D['fuel_days2']=70600/(D['nodrop']*.25*24)
D['bat_use']=480*.8*.9; D['bat1']=D['bat_use']/K[1]*60; D['bat2']=2*D['bat1']; D['year']=TOT*.85*8760/1e6
# ---------- щиты и кабели
IZ={16:100,25:127,35:158,50:192,70:246,95:298,120:346,150:399,185:456,240:538}; RO=.0225; X=.08
PX=OrderedDict([('ЩЭ-3З',(60.6,54.6,0)),('ЩЭ-3В',(132.6,56.4,0)),('ЩЭ-2З',(15.4,59.0,6)),('ЩЭ-2В',(154.9,59.0,6)),('ЩЭ-1З',(15.4,57.0,12)),('ЩЭ-1В',(155.0,59.0,12)),('ЩД1',(173,67,12)),('ЩД2',(207,67,12)),('ЩС',(73,56.6,108)),('ЩВ',(70,84,0)),('ЩК',(108,81,0)),('ЩХ',(154,31,0)),('ЩН',(170,31,0))])
CP=OrderedDict((p,sum(l['p'] for l in LO if l['b']==p) + (sum(r_['p'] for r_ in LO if r_['b']=='ЩД')/2 if p in('ЩД1','ЩД2') else 0)) for p in PX)
KA,KB=(149,45,0),(11,45,0); KS={'з':(15.4,54.2),'в':(155,54.2)}
def length(src,p):
    x,y,z=PX[p]; sx,sy,_=src
    if z==0: return abs(sx-x)+abs(sy-(58 if src is KA else 32))+abs((58 if src is KA else 32)-y)+10
    k=KS['в'] if src is KA else KS['з']; L=abs(sx-k[0])+abs(sy-k[1])+min(z,12)+4
    if p=='ЩС': return L+abs(k[0]-73)+6+(108-16)+10
    return L+abs(k[0]-x)+abs(k[1]-y)+10
def cable(P,L):
    I=P/(3**.5*.4*.95)
    for par in (1,2,3,4,5,6):
        for s,iz in IZ.items():
            if s<50 and par>1: continue
            du=3**.5*(I/par)*L/1000*(RO*1000/s*.95+X*.31)/400*100
            if iz*.8*par>=I*1.25 and du<=3: return par,s,I,du
CB=[]
for p,P in CP.items():
    row=[p,P]
    for src in (KA,KB):
        L=length(src,p); c=cable(P,L); row+= [round(L),c]
    CB.append(row)
PQ=sum(l['p'] for l in LO if l['b']=='ЩП' and l['k']<3); D['ЩПрез']=PQ; IP=PQ/(3**.5*.4*.95); D['ЩПдU']={s_:round(3**.5*IP*.7*(RO*1000/s_*.95+X*.31)/400*100,2) for s_ in(70,95,120,150)}
D['ЩП']=sum(l['p'] for l in LO if l['b']=='ЩП'); D['vp_du']=3**.5*D['ЩП']/(3**.5*.4*.95)*700/1000*(RO*1000/240*.95+X*.31)/400*100/2
# ---------- розетки: точки на стенах, потом пойдут в 3D
DR=W['doors']+O['doors']; SO=[]
def near_door(x,y,z): return any(abs(d['p'][2]-z)<1.5 and math.hypot(d['p'][0]-x,d['p'][1]-y)<d['w']+.45 for d in DR)
inner=lambda x,y,z: sum(r['x0']+.05<x<r['x1']-.05 and r['y0']+.05<y<r['y1']-.05 and abs(r['z']-z)<.3 for r in A)
def walls(r,step,t,off=.0):
    x0,y0,x1,y1,z=r['x0'],r['y0'],r['x1'],r['y1'],r['z']; k=0
    for (a,b,c,d) in ((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)):
        L=math.hypot(c-a,d-b); m=int((L-1.2)//step)+1 if L>=1.6 else 0
        for i in range(m):
            f=(i+.5)/m
            for sh in (0,.7,-.7,1.3,-1.3):
                q=f+sh/L
                if not .3/L<q<1-.3/L: continue
                x,y=a+(c-a)*q,b+(d-b)*q; ix,iy=x+(-(d-b))/L*.1,y+(c-a)/L*.1
                if near_door(x,y,z): continue
                SO.append(dict(t=t,x=round(x,2),y=round(y,2),z=z,no=r['no'],p=r['p'])); k+=1; break
    return k
for r in A:
    c=r['c']; long=max(r['x1']-r['x0'],r['y1']-r['y0'])
    if r['no'].startswith('Л') and 'лест' in r['n'].lower() or c=='опасн' or r['no'].startswith('т') : continue
    if c in('комн','холл'): walls(r,4 if r['S']<200 else 6,'об')
    elif c=='проход' and long>5: walls(r,12 if long>14 else 8,'об') if min(r['x1']-r['x0'],r['y1']-r['y0'])>2.4 else None
    elif c=='мокро': walls(r,6,'вл')
    elif c=='ж': walls(r,5,'ава')
    elif c=='техн': walls(r,8,'об'); walls(r,16,'сил')
for r in A:
    if r['wp']:
        n=0
        for c in CH:
            if r['x0']<=c[0]<=r['x1'] and r['y0']<=c[1]<=r['y1'] and abs(r['z']-c[2])<1.6: SO.append(dict(t='раб',x=round(c[0],2),y=round(c[1],2),z=r['z'],no=r['no'],p=r['p']))
from collections import Counter
CS=Counter(q['t'] for q in SO)
json.dump(dict(sockets=SO,panels={k:v for k,v in PX.items()},loads=LO),open('/home/claude/tsns/el.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(CS)
    for g,v in G.items():
        print(g,round(sum(l['p'] for l in v)))
        for l in v: print('   ',l['n'],round(l['p'],1),l['b'],l['k'])
    for k,v in D.items(): print(k,v)
    for r in CB: print(r)
    print(Counter((q['p'],q['t']) for q in SO)); print(len(A),'комнат',sum(r['wp'] for r in A),'мест')
