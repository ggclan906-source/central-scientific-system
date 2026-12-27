import sys, json, math, random
sys.path.insert(0,'/home/claude/tsns'); import tsns_data as TD
from PIL import Image, ImageDraw, ImageFont
import os; os.makedirs('godot/sign',exist_ok=True)
S=json.load(open('godot/world.json'))['signs']+(json.load(open('godot/out.json'))['signs'] if __import__('os').path.exists('godot/out.json') else []); size=type('SZ',(dict,),{'__missing__':lambda self,k:(2.0,1.0)})()
for s in S: size.setdefault(s['key'],(s['w'],s['h']))
F=lambda n,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),int(n)); FM=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',int(n))
def new(key,H,bg): w,h=size[key]; im=Image.new('RGBA',(int(H*w/h),H),bg); return im,ImageDraw.Draw(im)
def fit(d,t,w,n,b=True):
    while d.textlength(t,font=F(n,b))>w: n-=1
    return F(n,b)
CR,DK,BR=(238,230,208,255),(34,30,26,255),(196,150,70,255)
def plate(key,no,txt,H=256,bg=CR,fg=DK):
    im,d=new(key,H,bg); W=im.width; d.rectangle([0,0,W,H*.07],fill=BR); d.text((H*.12,H*.14),no,font=F(H*.36),fill=fg)
    y=H*.60; line=''; f=F(H*.115,False)
    for w in txt.split()+[None]:
        if w is None or d.textlength(line+w,font=f)>W-H*.24: d.text((H*.12,y),line,font=f,fill=fg); y+=H*.15; line=''
        if w: line+=w+' '
    im.save(f'godot/sign/{key}.png')
def bar(key,txt,bg,fg,H=128,b=True,center=True):
    if key not in size: return
    im,d=new(key,H,bg); f=fit(d,txt,im.width-H*.4,H*.5,b); w=d.textlength(txt,font=f); d.text(((im.width-w)/2 if center else H*.2,H/2),txt,font=f,fill=fg,anchor='lm'); im.save(f'godot/sign/{key}.png')
plate('r78','7.8','Конференц-зал 2'); plate('r74','7.4','Аппаратная связи'); plate('r72','7.2','Начальник смены'); plate('r713','7.13','Серверная охраны'); plate('r73','7.3','Пост охраны. Вход через шлюз',320); plate('chief','НСО','Начальник смены охраны')
GR,WH=(18,120,62,255),(255,255,255,255)
def exit_(key,left):
    im,d=new(key,200,GR); W=im.width; x=W*.70 if left else W*.30; 
    d.ellipse([x-12,28,x+12,52],fill=WH); d.line([(x,56),(x-6,105)],fill=WH,width=20); d.line([(x-6,105),(x-34,130),(x-40,168)],fill=WH,width=13); d.line([(x-4,105),(x+26,135),(x+14,170)],fill=WH,width=13); d.line([(x-2,66),(x-34,82),(x-44,104)],fill=WH,width=9); d.line([(x+2,66),(x+30,88)],fill=WH,width=9)
    a=W*.30 if left else W*.70; k=-1 if left else 1; d.line([(a-k*50,100),(a+k*30,100)],fill=WH,width=18); d.polygon([(a+k*58,100),(a+k*18,66),(a+k*18,134)],fill=WH); im.save(f'godot/sign/{key}.png')
exit_('exit',False); exit_('exit_l',True)
bar('L1','Л1',GR,WH,200); bar('to_surface','ВЫШЕ — К ПОВЕРХНОСТИ, СЛЕДУЮЩИЙ ЭТАП',(196,150,30,255),DK); bar('to_portal','←  К ПОРТАЛУ  ·  600 м',(24,72,130,255),WH); bar('to_power','ЭНЕРГОЦЕНТР · АРХИВ · ДОЧЕРНИЕ Д1–Д3',(24,72,130,255),WH); bar('g01lift','ЛИФТЫ   ↑ −2 ПОСТ ОХРАНЫ   ↑ −1 ВЕСТИБЮЛЬ',(10,12,14,255),(255,190,80,255)); bar('lockers','ТЕЛЕФОНЫ И ЛИЧНЫЕ ВЕЩИ',(0,0,0,0),(240,214,150,255)); bar('keys','КЛЮЧИ',CR,DK); bar('hydrant','ПОЖАРНЫЙ КРАН',(170,24,20,255),WH); bar('pipe_cold','ВОДА ОХЛ. →',(30,80,140,255),WH); bar('pipe_fire','ПОЖАРНАЯ →',(160,30,24,255),WH); bar('desk','ДЕЖУРНЫЙ',(0,0,0,0),(214,170,90,255))
im,d=new('airlock',300,CR); d.rectangle([0,0,im.width,54],fill=(170,40,30)); d.text((im.width/2,27),'ШЛЮЗ',font=F(36),fill=WH,anchor='mm')
for i,t in enumerate(('Двери открываются','только по очереди.','Приложите карту.')): d.text((im.width/2,105+i*62),t,font=F(38,False),fill=DK,anchor='mm')
im.save('godot/sign/airlock.png')
# эмблема
im,d=new('emblem',512,(0,0,0,0)); B=(226,184,104,255); cx,cy,r=260,256,215
d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=B,width=12); d.polygon([(cx-165,cy+95),(cx-62,cy-70),(cx-20,cy-8),(cx+38,cy-110),(cx+165,cy+95)],outline=B,width=11)
for q in (-25,35): 
    o=Image.new('RGBA',im.size,(0,0,0,0)); od=ImageDraw.Draw(o); od.ellipse([cx-195,cy-62,cx+195,cy+62],outline=B,width=6); im.alpha_composite(o.rotate(q,center=(cx,cy),resample=Image.BICUBIC))
d=ImageDraw.Draw(im); d.ellipse([cx-17,cy-17,cx+17,cy+17],fill=B); d.text((540,150),'CSS',font=F(230),fill=B,anchor='lm'); d.text((548,318),'CENTRAL SCIENTIFIC SYSTEM',font=fit(d,'CENTRAL SCIENTIFIC SYSTEM',1000,90),fill=B,anchor='lm'); d.text((548,395),'ШТАБ-КВАРТИРА · ИННЕРТКИРХЕН',font=fit(d,'ШТАБ-КВАРТИРА · ИННЕРТКИРХЕН',1000,60,False),fill=B,anchor='lm'); im.save('godot/sign/emblem.png')
# часы
for ck,hh in (('clock',10),('clock_k',11),('clock_u',9)):
    im,d=new(ck,512,(0,0,0,0)); d.ellipse([6,6,506,506],fill=(244,238,222,255),outline=BR,width=18)
    for i in range(60): a=i*math.pi/30; q=205 if i%5 else 180; d.line([(256+225*math.sin(a),256-225*math.cos(a)),(256+q*math.sin(a),256-q*math.cos(a))],fill=DK,width=12 if i%5==0 else 4)
    for a,l,w in ((math.radians(hh*30+4),125,20),(math.radians(8*6),190,13)): d.line([(256,256),(256+l*math.sin(a),256-l*math.cos(a))],fill=DK,width=w)
    d.ellipse([240,240,272,272],fill=(180,40,30)); im.save(f'godot/sign/{ck}.png')
# схемы ярусов из общих данных
def tier(d,t,x,y,k,line,fill,num=None,hot=()):
    for r,kind in TD.rooms_on(t):
        if t and kind!='own' and (r['y']<30 or r['y']>=80 or r['x']>160): continue
        b=[x+(r['x']+28)*k,y+(109-r['y']-r['h'])*k,x+(r['x']+r['w']+28)*k,y+(109-r['y'])*k]; c=hot.get(r['no']) if hot else None
        d.rectangle(b,outline=line,width=2,fill=c or (fill if kind=='own' else None))
        if num and kind=='own' and r['w']*k>34 and r['kind']!='conn': d.text(((b[0]+b[2])/2,(b[1]+b[3])/2),r['no'],font=F(num,False),fill=line,anchor='mm')
im,d=new('mimic',900,(8,14,16,255)); W=im.width; k=W*.94/230
d.text((30,18),'КОНТРОЛЬ ДОСТУПА · СХЕМА КОМПЛЕКСА',font=F(40),fill=(120,235,170))
H_={'7.3':(30,110,70),'3':(120,84,16),'2':(30,110,70)}
for i,t in enumerate((2,1)): k=W*.46/150; d.text((30,84+i*405),'ЯРУС '+TD.TIERS[t][1],font=F(30),fill=(255,196,90)); tier(d,t,20-40*k,110+i*400-14*k,k,(70,200,140),(12,40,34),19,H_)
k=W*.49/230; d.text((W*.5,84),'ЯРУС −3',font=F(30),fill=(255,196,90)); tier(d,0,W*.5,130,k,(70,200,140),(12,40,34),17,H_)
for i,(c,t) in enumerate((((30,110,70),'доступ открыт'),((120,84,16),'особый допуск'))): d.rectangle([W*.52,560+i*60,W*.52+50,600+i*60],fill=c,outline=(70,200,140)); d.text((W*.52+70,580+i*60),t,font=F(28,False),fill=(150,235,190),anchor='lm')
im.save('godot/sign/mimic.png')
im,d=new('map1',800,CR); d.rectangle([0,0,im.width,90],fill=DK); d.text((40,45),'ЯРУС −1 · ВЫ ЗДЕСЬ',font=F(50),fill=CR,anchor='lm'); k=(im.width-60)/150
for r in TD.R:
    if r['tier']==2 or r['kind'] in('lift','stair'):
        b=[30+(r['x']-12)*k,150+(76-r['y']-r['h'])*k,30+(r['x']+r['w']-12)*k,150+(76-r['y'])*k]; d.rectangle(b,outline=DK,width=4,fill={'7.0':(226,184,104),'lift':(150,150,150)}.get(r['no'] if r['no']=='7.0' else r['kind'],(250,246,232))); d.text(((b[0]+b[2])/2,(b[1]+b[3])/2),r['no'],font=F(24 if r['w']>9 else 16),fill=DK,anchor='mm')
x,y=30+(84-12)*k,150+(76-57)*k; d.ellipse([x-13,y-13,x+13,y+13],fill=(200,40,30))
for i,t in enumerate(('7.4 Связь · 7.5 Шифровальная · 7.6 Радио · 7.17 Отдых смены','7.7, 7.8 Конференц-залы · 7.9 Переговорные · 7.10 Юристы','7.11 Столовая · 5.1 Галерея посетителей','Выходы: лестницы Л1 и Л2')): d.text((40,150+48*k+22+i*46),t,font=F(27,False),fill=DK)
im.save('godot/sign/map1.png')
im,d=new('alarmboard',560,(12,12,14,255)); names=['ПОРТАЛ','ТОННЕЛЬ','ЛИФТЫ','ВЕСТИБЮЛЬ','ЗАЛ ВОПР','КРИОСТАНЦИЯ','O₂ ЗОНА 3','O₂ ЗОНА 1','АРХИВ','ДИЗЕЛИ','ТОПЛИВО','СВЯЗЬ','ШИФРОВ.','ОПЕР. ЗАЛ','ПОЖАР −1','ПОЖАР −2','ПОЖАР −3','ВЫХОД Л1','ВЫХОД Л2','ПЕРИМЕТР']
W=im.width; cw=(W-40)/5
for i,nm in enumerate(names): x=20+(i%5)*cw; y=20+(i//5)*130; on=i==5; d.rectangle([x+5,y+5,x+cw-5,y+122],fill=(220,150,30) if on else (22,74,46),outline=(90,90,90),width=3); d.text((x+cw/2,y+64),nm,font=fit(d,nm,cw-30,34),fill=(20,14,0) if on else (150,240,180),anchor='mm')
im.save('godot/sign/alarmboard.png')
# экраны
def scr(key,H=360,bg=(7,16,20,255)): return new(key,H,bg)
im,d=scr('scr_card'); d.text((20,14),'КАРТЫ ДОСТУПА',font=F(26),fill=(255,196,90)); r=random.Random(2)
for i in range(11): d.text((20,56+i*26),f'18:{40-i*3:02d}  №{r.randint(100,499)}  '+r.choice(['ВХОД −1  ','ЛИФТ А   ','К2       ','ПОСТ 7.3 '])+('ОТКАЗ' if i==4 else 'ПРОПУСК'),font=FM(20),fill=(255,110,90) if i==4 else (140,235,180))
im.save('godot/sign/scr_card.png')
im,d=scr('scr_log'); d.text((20,14),'ЖУРНАЛ СМЕНЫ · 26 ЧЕЛОВЕК',font=F(24),fill=(255,196,90))
for i,t in enumerate(['Портал и тоннель ........ 4','Научный совет ........... 3','Вестибюль ............... 2','Центральный пост ........ 3','Обход ярусов ............ 6','Наружный обход .......... 3','Группа реагирования ..... 4','Начальник смены ......... 1']): d.text((20,62+i*34),t,font=FM(21),fill=(150,225,255))
im.save('godot/sign/scr_log.png')
im,d=scr('scr_map'); d.text((16,10),'ОБХОД · ЯРУС −3',font=F(24),fill=(255,196,90)); tier(d,0,8,30,(im.width-16)/230,(80,190,230),(10,34,44)); 
for x,y in ((12,60),(100,60),(150,32)): k=(im.width-16)/230; X,Y=8+(x+28)*k,30+(109-y)*k; d.ellipse([X-6,Y-6,X+6,Y+6],fill=(120,255,140))
im.save('godot/sign/scr_map.png')
im,d=scr('scr_xray',360,(235,240,238,255)); d.rounded_rectangle([90,90,390,290],30,outline=(200,120,40),width=10,fill=(250,220,170)); d.rectangle([140,140,240,230],fill=(110,160,110)); d.ellipse([270,150,350,230],fill=(60,90,170)); d.line([(180,120),(320,260)],fill=(30,50,120),width=9); im.save('godot/sign/scr_xray.png')
bar('lift0','−1',(8,8,8,255),(255,120,40)); bar('lift1','−1',(8,8,8,255),(255,120,40))
# камеры: кадры из прежней 3D-модели как «изображение с камер»
import glob, os
src=[p for p in ['hall','ops','tunnel','cryo','cryoin','gate','store','gens','archive','obs','gallery','corr','lobby','amph','opsfront'] if os.path.exists(f'/home/claude/tsns/shots/{p}.jpg')]
names2={'hall':'ЗАЛ ВОПР','ops':'ОПЕР. ЗАЛ','tunnel':'ТОННЕЛЬ','cryo':'КРИО 1','cryoin':'КРИО ВХОД','gate':'ВОРОТА 1','store':'АЗОТ','gens':'ДИЗЕЛИ','archive':'АРХИВ','obs':'ГАЛЕРЕЯ 1.2','gallery':'ГАЛЕРЕЯ 5.1','corr':'К1','lobby':'ВЕСТИБЮЛЬ','amph':'ЗАЛ 5 ЗАПАД','opsfront':'ЗАЛ 5'}
from PIL import ImageOps, ImageEnhance
def cam(p,n,W,H):
    a=Image.open(f'/home/claude/tsns/shots/{p}.jpg').convert('L').crop((0,70,960,610)); a=ImageEnhance.Contrast(ImageOps.fit(a,(W,H))).enhance(1.15); a=ImageOps.colorize(a,(6,14,12),(205,232,220)); d=ImageDraw.Draw(a)
    for y in range(0,H,3): d.line([(0,y),(W,y)],fill=(8,18,16)) if y%6==0 else None
    a=Image.blend(ImageOps.fit(Image.open(f'/home/claude/tsns/shots/{p}.jpg').convert('L').crop((0,70,960,610)),(W,H)).convert('RGB'),a,.75); d=ImageDraw.Draw(a); d.text((14,10),f'КАМ {n:02d}  {names2[p]}',font=F(H*.055),fill=(150,255,170)); d.text((W-14,H-12),'23.12.2026 18:52:07',font=FM(H*.045),fill=(220,230,220),anchor='rs'); return a
for i in range(15): cam(src[i%len(src)],i+1,640,356).save(f'godot/sign/wall{i}.png')
im,_=scr('scr_cam'); w,h=im.size
for i in range(4): im.paste(cam(src[(i*3+1)%len(src)],i*3+2,w//2-3,h//2-3),((i%2)*(w//2)+1,(i//2)*(h//2)+1))
im.save('godot/sign/scr_cam.png')
# ---- проба 2
for i,t in enumerate(('БЕРН','КИЕВ','UTC')): bar(f'tz{i}',t,CR,DK)
for i,t in enumerate(('A · ИНТЕРНЕТ','B · СПУТНИК','C · СВОЯ СЕТЬ')): bar(f'row{i}',t,(12,14,16,255),(255,196,90),200)
for i,t in enumerate(('1 · КАМЕРЫ −1','2 · КАМЕРЫ −2','3 · КАМЕРЫ −3','4 · КАРТЫ')): bar(f'srv{i}',t,(12,14,16,255),(120,235,170),200)
bar('antenna','ВВОД АНТЕННЫХ КАБЕЛЕЙ',CR,DK)
for K in 'ABC':
    im,d=new('rack'+K,1200,(20,21,23,255)); W=im.width; r=random.Random(ord(K)); y=14
    while y<1180:
        u=r.choice([1,1,2,2,4] if K!='B' else [1,1,1,2]); h=u*27-3
        if y+h>1186: break
        g=r.choice([24,30,38,46]); d.rectangle([8,y,W-8,y+h],fill=(g,g+1,g+4),outline=(9,9,10)); [d.ellipse([12,y+q-3,18,y+q+3],fill=(120,120,120)) for q in (h//2,)]
        if K=='A':
            for a in range(12): d.rectangle([40+a*20,y+5,53+a*20,y+min(h-4,17)],fill=(6,6,7)); d.rectangle([42+a*20,y+3,46+a*20,y+5],fill=r.choice([(60,255,110),(60,255,110),(255,170,40),(30,40,30)]))
        elif K=='B':
            for a in range(6): d.rectangle([34+a*42,y+4,70+a*42,y+h-3],fill=(12,12,14),outline=(70,70,74)); d.rectangle([37+a*42,y+h-8,41+a*42,y+h-5],fill=r.choice([(70,170,255),(60,255,110)]))
        else:
            for q in range(y+5,y+h-3,5): d.line([(34,q),(W-90,q)],fill=(8,8,9),width=2)
            d.rectangle([W-80,y+5,W-26,y+min(h-4,20)],fill=(6,30,22)); d.text((W-76,y+4),f'{r.randint(18,64)}°C',font=FM(13),fill=(110,255,170))
        d.rectangle([W-22,y+h//2-3,W-16,y+h//2+3],fill=r.choice([(60,255,110)]*5+[(255,170,40)])); y+=h+4
    im.save(f'godot/sign/rack{K}.png')
im,d=new('commboard',620,(7,14,20,255)); W=im.width; d.text((30,18),'СВЯЗЬ · СОСТОЯНИЕ КАНАЛОВ',font=F(44),fill=(255,196,90))
rows=[('Интернет, ввод А','РАБОТАЕТ','18 мс'),('Интернет, ввод Б','РЕЗЕРВ','21 мс'),('Спутник 1','РАБОТАЕТ','610 мс'),('Своя сеть · центры','РАБОТАЕТ','—'),('УКВ · Хаслиталь','РАБОТАЕТ','—'),('КВ · дальняя связь','ДЕЖУРНЫЙ ПРИЁМ','—'),('СДВ','ДЕЖУРНЫЙ ПРИЁМ','—')]
for i,(a,b,c) in enumerate(rows):
    y=105+i*70; col_={'РАБОТАЕТ':(110,240,160),'РЕЗЕРВ':(120,190,255)}.get(b,(255,196,90)); d.ellipse([34,y+8,64,y+38],fill=col_); d.text((90,y),a,font=F(36,False),fill=(215,230,235)); d.text((W*.50,y),b,font=F(34),fill=col_); d.text((W-40,y),c,font=FM(34),fill=(150,175,185),anchor='ra')
im.save('godot/sign/commboard.png')
im,d=new('slide',900,(244,241,232,255)); W=im.width; d.rectangle([0,0,W,120],fill=(31,58,95)); d.text((50,60),'Программа наблюдений · I квартал 2027',font=F(52),fill=WH,anchor='lm')
import numpy as np
X=np.linspace(0,1,700); rn=np.random.default_rng(3); Y=.12*rn.normal(size=700)+1.0*np.exp(-((X-.52)/.018)**2)+.45*np.exp(-((X-.63)/.012)**2)
gx,gy,gw,gh=90,190,W*.55,560; d.rectangle([gx,gy,gx+gw,gy+gh],outline=(90,90,90),width=3)
for q in range(1,6): d.line([(gx+gw*q/6,gy),(gx+gw*q/6,gy+gh)],fill=(215,212,204),width=2); d.line([(gx,gy+gh*q/6),(gx+gw,gy+gh*q/6)],fill=(215,212,204),width=2)
d.line([(gx+gw*a,gy+gh*.80-gh*.60*b) for a,b in zip(X,Y)],fill=(190,60,40),width=4); d.text((gx+gw/2,gy+gh+45),'Частота, МГц (линия водорода 1420,4)',font=F(30,False),fill=(60,60,60),anchor='mm')
for i,t in enumerate(('1. Обзор на 1420 МГц','2. Сверка часов центров','3. Проверка данных ВОПР','4. Очередь экспериментов')): d.text((W*.66,230+i*120),t,font=fit(d,t,W*.32,40,False),fill=(35,35,35))
im.save('godot/sign/slide.png')
im,d=new('sched',900,(250,248,240,255)); W=im.width; d.rectangle([0,0,W,100],fill=(31,58,95)); d.text((40,50),'ГРАФИК СМЕН · НЕДЕЛЯ 52',font=F(48),fill=WH,anchor='lm'); cw=(W-260)/7
for j,t in enumerate(('Пн','Вт','Ср','Чт','Пт','Сб','Вс')): d.text((250+cw*(j+.5),140),t,font=F(38),fill=DK,anchor='mm')
for i in range(5):
    d.text((40,225+i*130),f'Смена {i+1}',font=F(36),fill=DK,anchor='lm')
    for j in range(7): k_=(j+i*2)%5; c,t=[((255,214,120),'День'),((150,180,225),'Вечер'),((80,96,140),'Ночь'),((228,226,218),'—'),((228,226,218),'—')][k_]; d.rectangle([254+cw*j,170+i*130,246+cw*(j+1),282+i*130],fill=c); d.text((250+cw*(j+.5),226+i*130),t,font=F(28,False),fill=WH if k_==2 else DK,anchor='mm')
im.save('godot/sign/sched.png')
im,d=new('gas',400,(240,190,30,255)); W=im.width; d.rectangle([10,10,W-10,390],outline=(20,20,20),width=10); d.text((W/2,90),'ГАЗОВОЕ ПОЖАРОТУШЕНИЕ',font=fit(d,'ГАЗОВОЕ ПОЖАРОТУШЕНИЕ',W-90,80),fill=(20,20,20),anchor='mm'); d.text((W/2,210),'По сигналу сирены — выйти',font=fit(d,'По сигналу сирены — выйти',W-120,64,False),fill=(20,20,20),anchor='mm'); d.text((W/2,300),'и закрыть дверь',font=F(56,False),fill=(20,20,20),anchor='mm'); im.save('godot/sign/gas.png')
# ---- проба 3
im,d=new('fire',256,(190,28,22,255)); d.rectangle([92,96,150,226],fill=WH); d.rectangle([108,66,134,96],fill=WH); d.line([(121,62),(170,50)],fill=WH,width=12); d.line([(108,80),(72,96),(66,150)],fill=WH,width=11); d.rectangle([6,6,249,249],outline=WH,width=6); im.save('godot/sign/fire.png')
im,d=new('volt',256,(240,190,30,255)); W=im.width; d.polygon([(W*.55,30),(W*.36,140),(W*.50,140),(W*.42,226),(W*.66,112),(W*.52,112)],fill=(15,15,15)); im.save('godot/sign/volt.png')
for i,t in enumerate(('0.1 · ПК 0+70','0.1 · ПК 0+85','0.1 · ПК 0+92')):
    im,d=new(f'st_pk{i}',256,(0,0,0,0)); f=fit(d,t,im.width-40,150); d.text((im.width/2,128),t,font=f,fill=(24,24,24,225),anchor='mm'); im.save(f'godot/sign/st_pk{i}.png')
bar('vlink1','ЛИНИЯ К ВОПР',(12,14,16,255),(120,235,170),200)
im,d=new('vlink2',620,(7,14,20,255)); W=im.width; d.text((34,22),'СЕРВЕРНАЯ 7.13  ↔  ВОПР',font=F(50),fill=(255,196,90))
for i,(a,b,c_) in enumerate((('7.13 → ВОПР','копия видео и журнала карт','РАБОТАЕТ'),('ВОПР → пост 7.3','отметки «проверить»','РАБОТАЕТ'),('ВОПР остановлен','запись и карты работают сами','РЕЗЕРВ ГОТОВ'))):
    y=125+i*158; d.rounded_rectangle([30,y,W-30,y+138],14,outline=(60,110,120),width=3); d.text((56,y+18),a,font=F(42),fill=(215,235,240)); d.text((56,y+80),b,font=F(34,False),fill=(150,180,190)); d.text((W-56,y+68),c_,font=F(36),fill=(110,240,160) if i<2 else (120,190,255),anchor='rm')
im.save('godot/sign/vlink2.png')
# ---- проба 4
plate('r71','7.1','Операторские'); plate('r12','1.2','Галерея наблюдения'); plate('r53','5.3','Кабельный этаж'); plate('r11','1.1','Аналоговый отсек ВОПР'); plate('r121','12.1','Технический отдел'); plate('r122','12.2','Лаборатории ремонта'); plate('r123','12.3','Мастерская криотехники'); plate('r1','1','Машинный зал ВОПР')
im,d=new('r72',256,CR); d.rectangle([0,0,im.width,18],fill=BR); d.text((30,36),'7.2',font=F(92),fill=DK)
for i,t in enumerate(('Кабинет','начальника смены')): d.text((30,154+i*38),t,font=F(30,False),fill=DK)
im.save('godot/sign/r72.png')
for i,t in enumerate(('0.1 · ПК 0+45','0.1 · ПК 0+27')):
    im,d=new(f'st_pk{i+3}',256,(0,0,0,0)); d.text((im.width/2,128),t,font=fit(d,t,im.width-40,150),fill=(24,24,24,225),anchor='mm'); im.save(f'godot/sign/st_pk{i+3}.png')
for n in range(1,8):
    im,d=new(f'dn{n}',400,(236,232,220,255) if n<7 else (232,180,30,255)); W=im.width; d.rectangle([8,8,W-8,392],outline=DK,width=8); d.text((W*.17,200),str(n),font=F(270),fill=DK,anchor='mm')
    L=('КРИОСТАТ','рабочий') if n<7 else ('РЕЗЕРВ','не работает'); d.text((W*.33,140),L[0],font=fit(d,L[0],W*.62,110),fill=DK,anchor='lm'); d.text((W*.33,268),L[1],font=fit(d,L[1],W*.62,86,False),fill=DK,anchor='lm'); im.save(f'godot/sign/dn{n}.png')
    im,d=new(f'cr{n}',560,(7,16,20,255)); W=im.width; g_=(110,240,160) if n<7 else (255,190,60); d.text((22,16),f'КРИОСТАТ {n}',font=F(46),fill=(255,196,90)); d.rounded_rectangle([20,84,W-20,150],12,fill=(16,80,48) if n<7 else (120,80,10)); t='РАБОТАЕТ' if n<7 else 'РЕЗЕРВ · СТОИТ'; d.text((W/2,117),t,font=fit(d,t,W-70,40),fill=WH,anchor='mm')
    rows=(('ядро',f'{4.18+n*.007:.2f} K'),('экран','77 K'),('вакуум','в норме'),('платы','8 из 8'),('гелий','норма')) if n<7 else (('ядро','77 K'),('экран','77 K'),('вакуум','в норме'),('платы','8 из 8'),('пуск','готов'))
    for i,(a,b) in enumerate(rows): d.text((24,176+i*72),a,font=F(38,False),fill=(170,200,205)); d.text((W-24,176+i*72),b,font=F(38),fill=g_,anchor='ra')
    im.save(f'godot/sign/cr{n}.png')
for i,n in enumerate((8,9,10)):
    im,d=new(f'pl{i}',256,CR); W=im.width; d.text((W/2,92),f'МЕСТО {n}',font=fit(d,f'МЕСТО {n}',W-50,100),fill=DK,anchor='mm'); d.text((W/2,185),'под рост',font=F(60,False),fill=DK,anchor='mm'); im.save(f'godot/sign/pl{i}.png')
bar('he_s','ГЕЛИЙ 4,5 K · ПОДАЧА  ←',(196,150,40,255),DK); bar('he_r','ГЕЛИЙ · ВОЗВРАТ  →',(196,150,40,255),DK); bar('n2','АЗОТ 77 K',(24,72,130,255),WH); bar('crane','20 т',(200,150,30,255),DK,200)
for i,t in enumerate(('СОПРЯЖЕНИЕ 1','СОПРЯЖЕНИЕ 2','СОПРЯЖЕНИЕ 3','ЧАСЫ 30 ГГц')): bar(f'if{i}',t,(12,14,16,255),(120,235,170),200)
bar('vlogo','ВОПР',BR,DK)
im,d=new('o2ok',256,(6,20,14,255)); W=im.width; d.text((40,128),'O₂ 20,9 %',font=F(110),fill=(110,240,160),anchor='lm'); d.text((W-40,128),'ВХОД РАЗРЕШЁН',font=fit(d,'ВХОД РАЗРЕШЁН',W*.42,64),fill=(110,240,160),anchor='rm'); im.save('godot/sign/o2ok.png')
im,d=new('hallname',1000,(0,0,0,0)); W=im.width; d.text((W/2,420),'ВОПР',font=F(560),fill=(196,150,80,255),anchor='mm'); t='МАШИННЫЙ ЗАЛ 1'; d.text((W/2,830),t,font=fit(d,t,W*.8,150),fill=(196,150,80,255),anchor='mm'); im.save('godot/sign/hallname.png')
im,d=new('vterm',700,(6,15,20,255)); W=im.width; d.rectangle([0,0,W,84],fill=(20,60,64)); d.text((30,42),'ВОПР · ОБЩАЯ СИСТЕМА',font=F(42),fill=(255,206,110),anchor='lm'); d.text((W-30,42),'10:08',font=FM(40),fill=(200,230,230),anchor='rm')
for i,(a,b) in enumerate((('ОБЩИЕ ФАЙЛЫ','папки отделов'),('СХЕМЫ','комплекс, блоки ВОПР'),('ДИАГРАММЫ','вывести на панель'),('ЗАДАЧИ СМЕНЫ','8 открытых'),('НЕИСПРАВНОСТИ','нет'),('ВЫЗОВ','технический отдел'))):
    x=30+(i%2)*(W-60)/2; y=112+(i//2)*188; d.rounded_rectangle([x+6,y,x+(W-60)/2-10,y+170],12,fill=(12,40,46),outline=(70,190,170),width=3); d.text((x+30,y+34),a,font=fit(d,a,(W-60)/2-70,42),fill=(180,245,215)); d.text((x+30,y+102),b,font=F(32,False),fill=(120,175,170))
im.save('godot/sign/vterm.png')
im,d=new('board1',900,(243,243,238,255)); W=im.width; B1,R1=(30,60,130),(185,40,35); d.text((50,30),'Смена 1 · план на сутки',font=F(56),fill=B1)
for i,(t,a,b) in enumerate((('Обзор 1420 МГц',.05,.45),('Проверка данных',.30,.62),('Обслуживание крио 3',.55,.75),('Передача смены',.84,.95))):
    y=150+i*105; d.text((50,y+30),t,font=F(36,False),fill=DK[:3],anchor='lm'); x0=W*.40; w=W*.56; d.rectangle([x0+w*a,y,x0+w*b,y+58],fill=(120,150,205) if i!=2 else (225,160,70)); d.line([(x0,y+80),(x0+w,y+80)],fill=(200,200,195),width=2)
pts=[(80+i*(W-160)/9,790-v) for i,v in enumerate((20,60,45,95,120,90,150,170,140,200))]; d.line(pts,fill=R1,width=7); d.line([(70,560),(70,820),(W-60,820)],fill=DK[:3],width=5); d.text((95,565),'загрузка ВОПР',font=F(34,False),fill=R1); im.save('godot/sign/board1.png')
im,d=new('board2',900,(243,243,238,255)); W=im.width; d.text((50,30),'Неисправность: кто что делает',font=F(54),fill=B1)
N_=[('ВОПР находит сбой',.05,.22),('Обход на резерв',.37,.22),('Начальник смены',.69,.22),('Технический отдел',.69,.54),('Ремонт и проверка',.37,.54),('Блок снова в работе',.05,.54)]
for t,x,y in N_: X,Y=W*x,900*y; d.rounded_rectangle([X,Y,X+W*.26,Y+150],16,outline=B1,width=6); w1=t.split(' ',1); [d.text((X+W*.13,Y+48+q*52),a,font=fit(d,a,W*.24,40,False),fill=DK[:3],anchor='mm') for q,a in enumerate(w1)]
for (x0,y0,x1,y1) in ((.31,.303,.37,.303),(.63,.303,.69,.303),(.82,.387,.82,.54),(.69,.623,.63,.623),(.37,.623,.31,.623)):
    a,b=(W*x0,900*y0),(W*x1,900*y1); d.line([a,b],fill=R1,width=7); an=math.atan2(b[1]-a[1],b[0]-a[0]); d.polygon([b,(b[0]-24*math.cos(an-.45),b[1]-24*math.sin(an-.45)),(b[0]-24*math.cos(an+.45),b[1]-24*math.sin(an+.45))],fill=R1)
im.save('godot/sign/board2.png')
def info(key,title,lines):
    im,d=new(key,900,CR); W=im.width; d.rectangle([0,0,W,110],fill=(31,58,95)); d.text((40,55),title,font=fit(d,title,W-80,56),fill=WH,anchor='lm'); return im,d,W
im,d,W=info('info1','Как устроен криостат',0); cx,cy=W*.24,500
for r_,c_ in ((165,(150,155,160)),(140,(244,240,228)),(125,(196,150,70)),(105,(244,240,228)),(92,(70,120,190))): d.rounded_rectangle([cx-r_,cy-r_*1.75,cx+r_,cy+r_*1.75],70,fill=c_)
for k in range(8): d.rectangle([cx-66,cy-118+k*31,cx+66,cy-106+k*31],fill=(240,200,90))
for i,t in enumerate(('Стальной кожух, Ø 3 м','Вакуум: не пускает тепло','Экран 77 K, жидкий азот','Сосуд с гелием, 4,2 K','8 плат по 100 кристаллов')): y=190+i*130; d.ellipse([W*.47,y+6,W*.47+34,y+40],fill=((150,155,160),(225,220,205),(196,150,70),(70,120,190),(240,200,90))[i],outline=DK,width=3); d.text((W*.52,y+23),t,font=fit(d,t,W*.45,44,False),fill=DK,anchor='lm')
im.save('godot/sign/info1.png')
im,d,W=info('info2','Машинный зал ВОПР',0)
for i,(a,b) in enumerate((('6 + 1','криостатов: рабочие и резервный'),('4 630','сверхпроводящих кристаллов'),('30 ГГц','частота вычислителей'),('4·10¹⁶','операций в секунду'),('12','мест, пять свободны под рост'))): y=160+i*142; d.text((50,y+50),a,font=F(76),fill=(31,58,95),anchor='lm'); d.text((W*.36,y+52),b,font=fit(d,b,W*.6,46,False),fill=DK,anchor='lm')
im.save('godot/sign/info2.png')
im,d=new('maket',400,CR); W=im.width; d.text((W/2,130),'КРИОСТАТ ВОПР В РАЗРЕЗЕ',font=fit(d,'КРИОСТАТ ВОПР В РАЗРЕЗЕ',W-80,80),fill=DK,anchor='mm'); d.text((W/2,260),'макет 1:3',font=F(70,False),fill=DK,anchor='mm'); im.save('godot/sign/maket.png')
# ---- проба 5
# ---- проба 6: экраны зала 5
OR,CY,GN,DM=(255,176,70),(120,205,255),(110,240,160),(60,90,104)
for i,t in enumerate(('СВЯЗЬ','ВОПР','КРИО','ЭНЕРГИЯ','РАДИОАСТРОНОМИЯ','ФИЗИКА','ХИМИЯ','ЦЕНТРЫ','СЕТЬ','ОХРАНА','АРХИВ','ПОГОДА')): bar(f'pos{i}',t,(14,16,18,255),(255,196,90),120)
for i,(a,b) in enumerate((('19:04:36','БЕРН'),('20:04:36','КИЕВ'),('18:04:36','UTC'),('12:41:08','СМЕНА ИДЁТ'),('00:36:52','ДО СЕАНСА АНТЕННЫ'),('06 : 06','КРИОСТАТЫ'))): bar(f'tm{i}',a,(6,8,10,255),OR if i<3 else GN if i!=4 else CY,220); bar(f'tn{i}',b,(6,8,10,255),(200,210,214),110)
def land(d,W,H,x0,y0,x1,y1,lo0,lo1,la0,la1,fill,line,wd):     # карта суши из world-atlas (Natural Earth), равнопромежуточная
    T=json.load(open('wa/package/countries-50m.json')); sx,sy=T['transform']['scale']; tx,ty=T['transform']['translate']; A=[]
    for a in T['arcs']:
        x=y=0; o=[]
        for p in a: x+=p[0]; y+=p[1]; o.append((x*sx+tx,y*sy+ty))
        A.append(o)
    P=lambda q:(x0+(q[0]-lo0)/(lo1-lo0)*(x1-x0),y1-(q[1]-la0)/(la1-la0)*(y1-y0))
    for g in T['objects']['countries']['geometries']:
        for poly_ in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']] if g['type']=='Polygon' else []):
            L=[]
            for i in poly_[0]: a=A[i] if i>=0 else A[~i][::-1]; L+=a[1 if L else 0:]
            if max(abs(L[k+1][0]-L[k][0]) for k in range(len(L)-1))>180: continue
            Q=[P(q) for q in L]
            if max(q[0] for q in Q)<x0-50 or min(q[0] for q in Q)>x1+50 or max(q[1] for q in Q)<y0-50 or min(q[1] for q in Q)>y1+50: continue
            d.polygon(Q,fill=fill); d.line(Q+[Q[0]],fill=line,width=wd)
    return P
def screen(key,H,title,sub=''):
    im,d=new(key,H,(5,12,18,255)); W=im.width; return im,d,W,H
def titlebar(d,W,H,t,s_=''): d.rectangle([0,0,W,H*.085],fill=(10,26,36)); d.text((H*.03,H*.043),t,font=fit(d,t,W*.72,H*.052),fill=OR,anchor='lm'); d.text((W-H*.03,H*.043),s_,font=F(H*.034,False),fill=CY,anchor='rm'); d.line([(0,H*.085),(W,H*.085)],fill=DM,width=4)
CENTERS=[('ШТАБ-КВАРТИРА',8.2,46.7),('Ц-1 · Юра',6.4,46.6),('Ц-2 · Тироль',11.3,47.0),('Ц-3 · Бавария',12.2,48.9),('Ц-4 · Шотландия',-4.0,57.0)]
im,d,W,H=screen('wallB',1500,''); P=land(d,W,H,0,H*.085,W,H,-22,38,35,35+60*(H*.915)/W*1/1.45,(16,44,52),(64,128,136),3)
for k in range(-20,40,5): d.line([P((k,20)),P((k,80))],fill=(20,46,56),width=2)
for k in range(35,75,5): d.line([P((-22,k)),P((38,k))],fill=(20,46,56),width=2)
hq=P(CENTERS[0][1:]); OF=[(170,170),(-560,60),(420,-40),(330,-230),(-420,-120)]
for (n,lo,la),(ox,oy) in zip(CENTERS,OF):
    p=P((lo,la)); c=OR if n.startswith('Ш') else GN; d.line([hq,p],fill=CY,width=5) if p!=hq else None
    q=(p[0]+ox,p[1]+oy); d.line([p,q],fill=c,width=3); d.ellipse([p[0]-14,p[1]-14,p[0]+14,p[1]+14],fill=c); f=F(44); w=d.textlength(n,font=f); d.rounded_rectangle([q[0]-14,q[1]-34,q[0]+w+14,q[1]+34],8,fill=(6,16,22),outline=c,width=4); d.text((q[0],q[1]),n,font=f,fill=c,anchor='lm')
titlebar(d,W,H,'СЕТЬ НАУЧНЫХ ЦЕНТРОВ','4 центра на связи · план размещения'); d.rectangle([0,H*.93,W,H],fill=(8,20,28)); d.text((40,H*.965),'Линии: своя сеть, спутник, КВ   ·   Задержка до 38 мс   ·   Указания центрам даёт только Научный совет',font=F(42,False),fill=(200,214,220),anchor='lm'); im.save('godot/sign/wallB.png')
im,d,W,H=screen('wallA',1500,''); titlebar(d,W,H,'ВОПР · ЗАГРУЗКА','6 + 1 резерв'); r=random.Random(3)
for i in range(7):
    y=H*.13+i*H*.075; d.text((40,y+30),f'Криостат {i+1}',font=F(44),fill=(214,226,230) if i<6 else OR,anchor='lm'); v=(.71,.68,.74,.70,.66,.72,0)[i]; d.rectangle([W*.30,y,W*.84,y+60],fill=(14,34,42)); d.rectangle([W*.30,y,W*.30+W*.54*v,y+60],fill=(40,170,110)) if v else d.text((W*.32,y+30),'резерв, 77 K',font=F(38,False),fill=OR,anchor='lm'); d.text((W-30,y+30),f'{int(v*100)} %' if v else '—',font=F(44),fill=GN if v else OR,anchor='rm')
y0=H*.70; d.text((40,y0),'Задачи за сутки',font=F(48),fill=OR,anchor='lm'); d.line([(60,H*.95),(W-40,H*.95)],fill=DM,width=4)
pts=[(60+q*(W-100)/60,H*.93-H*.17*(.45+.28*math.sin(q/7)+.12*math.sin(q/2.3)+.06*r.random())) for q in range(61)]; d.line(pts,fill=CY,width=8); im.save('godot/sign/wallA.png')
im,d,W,H=screen('wallC',1500,''); titlebar(d,W,H,'РАДИОАСТРОНОМИЯ','сеанс 14'); cx,cy,R0=W*.5,H*.40,H*.27
for q in range(1,4): d.ellipse([cx-R0*q/3,cy-R0*q/3,cx+R0*q/3,cy+R0*q/3],outline=DM,width=4)
for q in range(12): a=q*math.pi/6; d.line([(cx,cy),(cx+R0*math.cos(a),cy+R0*math.sin(a))],fill=(28,54,64),width=3)
for q in range(170): a=r.random()*6.283; t=R0*math.sqrt(r.random()); z_=r.choice((3,4,5,8)); d.ellipse([cx+t*math.cos(a)-z_,cy+t*math.sin(a)-z_,cx+t*math.cos(a)+z_,cy+t*math.sin(a)+z_],fill=(220,232,240))
tr=[(cx+R0*.85*math.cos(2.6-q*.035),cy-R0*.55+R0*.55*math.sin(q*.035)) for q in range(60)]; d.line(tr,fill=OR,width=8); d.ellipse([tr[24][0]-22,tr[24][1]-22,tr[24][0]+22,tr[24][1]+22],outline=GN,width=7)
d.text((cx,H*.715),'Небо над штаб-квартирой',font=F(42,False),fill=(200,214,220),anchor='mm'); sp=[(40+q*(W-80)/300,H*.95-H*.05*r.random()-H*.14*math.exp(-((q-170)/5)**2)-H*.06*math.exp(-((q-90)/9)**2)) for q in range(301)]; d.line(sp,fill=GN,width=5); d.text((40,H*.775),'Спектр, линия водорода 1420 МГц',font=F(42),fill=OR,anchor='lm'); im.save('godot/sign/wallC.png')
for k,t in (('op_a','ПОТОКИ ДАННЫХ'),('op_b','ТЕМПЕРАТУРЫ'),('op_c','ОЧЕРЕДЬ ЗАДАЧ'),('op_d','ПИТАНИЕ')):
    im,d=new(k,400,(6,16,16,255)); W=im.width; H=400; d.text((16,30),t,font=F(38),fill=OR,anchor='lm'); d.line([(0,58),(W,58)],fill=DM,width=3)
    if k in('op_a','op_b'): [d.line([(20+q*(W-40)/60,120+b*110-34*math.sin(q/(4+b)+b)*(.6+.4*r.random())) for q in range(61)],fill=(GN,CY,OR)[b],width=5) for b in range(3)]
    elif k=='op_c': [(d.text((20,92+q*44),f'{1204+q}  '+r.choice(('радиокарта','кристаллы','спектр','сверка','погода')),font=F(30,False),fill=(206,220,224),anchor='lm'),d.text((W-20,92+q*44),r.choice(('готово','идёт','ждёт')),font=F(30),fill=GN,anchor='rm')) for q in range(7)]
    else: [(d.rectangle([40+q*(W-80)/8,360-250*v,40+q*(W-80)/8+(W-80)/8-18,360],fill=GN if v<.8 else OR)) for q,v in enumerate((.5,.62,.44,.71,.83,.58,.36,.66))]
    im.save(f'godot/sign/{k}.png')
im,d,W=info('ops_info','Операционный зал 5',0)
for i,(a,b) in enumerate((('61','рабочее место в четырёх рядах'),('24 ч','смены без перерыва'),('28 м','ширина экранной стены'),('0,45 м','подъём каждого ряда'),('4','научных центра на связи'))): d.text((W*.05,250+i*118),a,font=F(70),fill=(31,58,95),anchor='lm'); d.text((W*.34,250+i*118),b,font=fit(d,b,W*.62,44,False),fill=DK,anchor='lm')
im.save('godot/sign/ops_info.png')
im,d=new('centres',1100,CR); W=im.width; H=1100; d.rectangle([0,0,W,H*.12],fill=(31,58,95)); d.text((40,H*.06),'НАУЧНЫЕ ЦЕНТРЫ CSS · план размещения',font=fit(d,'НАУЧНЫЕ ЦЕНТРЫ CSS · план размещения',W-80,70),fill=WH,anchor='lm'); P=None
im2=Image.new('RGBA',(W,int(H*.88)),(196,212,220,255)); d2=ImageDraw.Draw(im2); P=land(d2,W,im2.height,0,0,W,im2.height,-10,22,41,41+32*im2.height/W/1.45,(236,228,204),(150,140,120),2)
for n,lo,la in CENTERS: p=P((lo,la)); d2.ellipse([p[0]-14,p[1]-14,p[0]+14,p[1]+14],fill=(190,50,30) if n[0]=='Ш' else (31,58,95)); up={'ШТАБ-КВАРТИРА':(26,54),'Ц-1 · Юра':(-250,-6),'Ц-3 · Бавария':(24,-34)}.get(n,(26,-4)); d2.text((p[0]+up[0],p[1]+up[1]),n,font=F(42),fill=DK,anchor='lm')
im.paste(im2,(0,int(H*.12))); im.save('godot/sign/centres.png')
for k,a,b in (('r3','3','Криостанция'),('r31','3.1','Хранилище азота и гелия'),('r33','3.3','Криооператорская'),('r60','6','Научный совет'),('r124','12.4','Кибербезопасность'),('r125','12.5','Разбор неисправностей'),('r5','5','Операционный зал'),('r51','5.1','Галерея для посетителей'),('r77','7.7','Конференц-зал 1'),('r718','7.18','Директор комплекса'),('r719','7.19','Консультанты, посланники'),('rp1','П1','Консультанты по связям с общественностью')): plate(k,a,b)
im,d=new('o2ok',256,(6,20,14,255)); W=im.width; d.text((40,128),'O₂ 20,9 %',font=fit(d,'O₂ 20,9 %',W*.44,110),fill=(110,240,160),anchor='lm'); d.text((W-40,128),'ВХОД РАЗРЕШЁН',font=fit(d,'ВХОД РАЗРЕШЁН',W*.42,64),fill=(110,240,160),anchor='rm'); im.save('godot/sign/o2ok.png')
bar('exhaust','ВЫТЯЖКА → ШАХТА В1',(190,40,30,255),WH); bar('mask','ДЫХАТЕЛЬНЫЕ АППАРАТЫ',(240,190,30,255),DK); bar('purify','ОЧИСТКА ГЕЛИЯ',(12,14,16,255),(120,235,170))
for i,t in enumerate(('АЗОТ 77 K','АЗОТ 77 K','АЗОТ · РЕЗЕРВ','ГЕЛИЙ 4,2 K','ГЕЛИЙ 4,2 K','ГЕЛИЙ · РЕЗЕРВ')): bar(f'tk{i}',t,CR,DK,200)
for n in range(1,4):
    for k in ('no','he','n2'):
        im,d=new(f'{k}{n}',256,(0,0,0,0)); d.ellipse([4,4,252,252],fill=CR,outline=DK,width=10); d.text((128,130),str(n),font=F(160),fill=DK,anchor='mm'); im.save(f'godot/sign/{k}{n}.png')
    im,d=new(f'cb{n}',420,(7,16,20,255)); W=im.width; ok=n<3; d.text((20,14),f'ОЖИЖИТЕЛЬ {n}',font=F(44),fill=(255,196,90)); d.rounded_rectangle([18,78,W-18,142],12,fill=(16,80,48) if ok else (120,80,10)); t='РАБОТАЕТ' if ok else 'РЕЗЕРВ'; d.text((W/2,110),t,font=F(40),fill=WH,anchor='mm')
    for i,(a,b) in enumerate((('холод','0,52 кВт' if ok else '0'),('выход','4,5 K' if ok else '290 K'),('турбины','3 из 3' if ok else 'стоят'),('масло','норма'))): d.text((22,164+i*60),a,font=F(34,False),fill=(170,200,205)); d.text((W-22,164+i*60),b,font=F(34),fill=(110,240,160) if ok else (255,190,60),anchor='ra')
    im.save(f'godot/sign/cb{n}.png')
for K in 'AB':                                                                   # аналоговые шкафы: ручки, гнёзда, стрелочные приборы
    im,d=new('ana'+K,1600,(196,186,160,255)); W=im.width; r=random.Random(ord(K)+7)
    for row in range(7):
        y=18+row*224; d.rectangle([12,y,W-12,y+208],fill=(44,48,48),outline=(20,20,20),width=3); kind=(row+(K=='B'))%3
        if kind==0:
            for a in range(3): x=70+a*(W-140)/2; d.ellipse([x-54,y+18,x+54,y+126],fill=(238,232,214),outline=(15,15,15),width=5); an=math.radians(r.uniform(-50,50)); d.line([(x,y+100),(x+58*math.sin(an),y+100-58*math.cos(an))],fill=(170,30,25),width=4); d.arc([x-42,y+34,x+42,y+118],200,340,fill=(30,30,30),width=3)
            for a in range(8): x=40+a*(W-80)/7; d.ellipse([x-13,y+156,x+13,y+182],fill=(20,20,22),outline=(150,150,150),width=3)
        elif kind==1:
            for a in range(9):
                for b in range(5): x=36+a*(W-72)/8; yy=y+30+b*37; d.ellipse([x-9,yy-9,x+9,yy+9],fill=(8,8,8),outline=r.choice([(200,60,40),(60,120,200),(210,170,60),(220,220,215)]),width=4)
            for _ in range(7):
                x0,y0,x1,y1=[r.uniform(36,W-36),y+30+37*r.randint(0,4),r.uniform(36,W-36),y+30+37*r.randint(0,4)]; pts=[(x0+(x1-x0)*t/14,y0+(y1-y0)*t/14+46*math.sin(math.pi*t/14)) for t in range(15)]; d.line(pts,fill=r.choice([(190,50,35),(50,100,180),(200,160,50),(60,130,80)]),width=6)
        else:
            for a in range(5):
                for b in range(2): x=54+a*(W-108)/4; yy=y+58+b*92; d.ellipse([x-30,yy-30,x+30,yy+30],fill=(16,16,18),outline=(180,176,160),width=4); an=r.uniform(0,6.28); d.line([(x,yy),(x+26*math.cos(an),yy+26*math.sin(an))],fill=(240,235,220),width=5)
    im.save(f'godot/sign/ana{K}.png')
im,d=new('anastat',760,(7,14,20,255)); W=im.width; d.text((30,20),'АНАЛОГОВЫЙ ОТСЕК · СВЕРКА С ЭТАЛОНОМ',font=fit(d,'АНАЛОГОВЫЙ ОТСЕК · СВЕРКА С ЭТАЛОНОМ',W-60,52),fill=(255,196,90)); r=random.Random(5)
for i in range(5):
    y=130+i*118; d.text((30,y+34),f'Ряд {i+1}',font=F(36),fill=(215,230,235),anchor='lm'); [d.rectangle([W*.16+a*W*.052,y+6,W*.16+a*W*.052+W*.043,y+62],fill=(26,120,74) if (i,a)!=(3,7) else (190,130,20)) for a in range(12)]; d.text((W-30,y+34),'норма' if i!=3 else 'карта 8: поправка',font=fit(d,'норма' if i!=3 else 'карта 8: поправка',W*.19,34,False),fill=(110,240,160) if i!=3 else (255,196,90),anchor='rm')
im.save('godot/sign/anastat.png')
im,d=new('scope',300,(6,24,18,255)); W=im.width; [d.line([(0,q*300/6),(W,q*300/6)],fill=(20,70,50),width=2) for q in range(7)]; [d.line([(q*W/8,0),(q*W/8,300)],fill=(20,70,50),width=2) for q in range(9)]; d.line([(x,150-90*math.sin(x/22)*math.exp(-((x-W/2)/(W/3))**2)) for x in range(0,W,3)],fill=(120,255,150),width=5); im.save('godot/sign/scope.png')
size.setdefault('cryomimic',(4.6,2.0)); im,d=new('cryomimic',900,(8,14,18,255)); W=im.width; d.text((30,16),'КРИОСИСТЕМА ВОПР',font=F(56),fill=(255,196,90)); d.text((W-30,48),'мощность 4 K: 0,55 из 2 кВт',font=F(38),fill=(120,235,170),anchor='rm')
B2=(90,170,235); Y2=(235,190,80); G2=(80,210,140)
for i in range(3): x=60+i*230; d.rounded_rectangle([x,130,x+200,250],14,outline=B2,width=5,fill=(12,30,44)); d.text((x+100,168),f'АЗОТ {i+1}',font=F(34),fill=B2,anchor='mm'); d.text((x+100,215),('74 %','81 %','96 %')[i],font=F(32,False),fill=WH,anchor='mm'); x=760+i*230; d.rounded_rectangle([x,130,x+200,250],14,outline=Y2,width=5,fill=(40,32,12)); d.text((x+100,168),f'ГЕЛИЙ {i+1}',font=F(34),fill=Y2,anchor='mm'); d.text((x+100,215),('66 %','71 %','98 %')[i],font=F(32,False),fill=WH,anchor='mm')
for i in range(3): x=1500+i*0; y=100+i*118; ok=i<2; c=G2 if ok else (200,150,60); d.rounded_rectangle([x,y,x+500,y+104],14,outline=c,width=5,fill=(12,40,30) if ok else (40,30,10)); d.text((x+20,y+31),f'ОЖИЖИТЕЛЬ {i+1}',font=F(36),fill=c,anchor='lm'); d.text((x+20,y+77),'4,5 K · 0,28 кВт' if ok else 'резерв, стоит',font=F(32,False),fill=WH,anchor='lm')
d.line([(60,330),(1470,330)],fill=Y2,width=9); d.line([(60,370),(1470,370)],fill=B2,width=9); [d.line([(160+i*230,250),(160+i*230,370)],fill=B2,width=6) for i in range(3)]; [d.line([(860+i*230,250),(860+i*230,330)],fill=Y2,width=6) for i in range(3)]; d.line([(1470,150),(1470,490)],fill=Y2,width=9); [d.line([(1470,y),(1500,y)],fill=Y2,width=6) for y in (152,270,388)]; d.line([(160,490),(1852,490)],fill=Y2,width=9)
for i in range(7): x=50+i*282; ok=i<6; c=G2 if ok else (230,170,60); d.line([(x+110,490),(x+110,542)],fill=Y2,width=6); d.ellipse([x,540,x+220,600],outline=c,width=5); d.rectangle([x,570,x+220,790],outline=c,width=5,fill=(12,40,30) if ok else (40,30,10)); d.text((x+110,630),f'КРИО {i+1}',font=F(40),fill=c,anchor='mm'); d.text((x+110,690),f'{4.18+(i+1)*.007:.2f} K' if ok else '77 K',font=F(38),fill=WH,anchor='mm'); d.text((x+110,745),'работает' if ok else 'резерв',font=F(30,False),fill=c,anchor='mm')
d.text((30,850),'O₂: зал 1 — 20,9 %   ·   криостанция — 20,9 %   ·   хранилище — 20,8 %   ·   вытяжка готова',font=F(36,False),fill=G2,anchor='lm'); im.save('godot/sign/cryomimic.png')
im,d=new('faults',800,(8,14,18,255)); W=im.width; d.text((30,16),'ПУЛЬТ НЕИСПРАВНОСТЕЙ ВОПР И КОМПЛЕКСА',font=fit(d,'ПУЛЬТ НЕИСПРАВНОСТЕЙ ВОПР И КОМПЛЕКСА',W*.66,56),fill=(255,196,90)); r=random.Random(9)
for i in range(7):
    x=30+i*W*.092; d.text((x+W*.04,120),f'К{i+1}',font=F(38),fill=(215,230,235),anchor='mm')
    for a in range(8):
        for b in range(5): bad=(i,a,b)==(2,5,3); d.rectangle([x+b*W*.0165,150+a*62,x+b*W*.0165+W*.0140,150+a*62+50],fill=(220,150,30) if bad else (26,118,72) if i<6 else (70,80,84))
for i,(t,s_,c) in enumerate((('Криостат 3, плата 6, кристалл 64','элемент обойдён, работает запасной',(255,196,90)),('Аналоговый ряд 4, карта 8','введена поправка 0,0004 %',(255,196,90)),('Холод, азот, гелий','норма',(110,240,160)),('Дизели, батареи','норма',(110,240,160)),('Сеть и связь','норма',(110,240,160)),('Лифты, двери, вентиляция','норма',(110,240,160)))): y=120+i*104; d.text((W*.69,y),t,font=fit(d,t,W*.29,34),fill=WH); d.text((W*.69,y+44),s_,font=fit(d,s_,W*.29,30,False),fill=c)
d.text((30,730),'Жёлтый: обойдено, работает резерв. Красный: нужен человек.',font=F(34,False),fill=(170,190,195)); im.save('godot/sign/faults.png')
im,d=new('cyber',800,(6,10,18,255)); W=im.width; d.text((30,16),'СЕТЬ CSS · ЗАЩИТА',font=F(54),fill=(120,200,255)); r=random.Random(12)
N2_=[('ВОПР',W*.33,420),('ШЛЮЗ',W*.15,420),('ИНТЕРНЕТ',W*.05,250),('СВЯЗЬ 7.4',W*.15,650),('ОХРАНА 7.13',W*.33,680),('ЦЕНТРЫ',W*.05,560),('АРХИВ 4',W*.50,300),('ОПЕР. ЗАЛ 5',W*.50,540)]
for a,b in ((0,1),(1,2),(1,3),(0,4),(3,5),(0,6),(0,7)): d.line([N2_[a][1:],N2_[b][1:]],fill=(60,120,170),width=6)
for t,x,y in N2_: x=max(x,120); d.rounded_rectangle([x-110,y-42,x+110,y+42],12,fill=(14,34,54),outline=(110,240,160) if t!='ИНТЕРНЕТ' else (255,120,90),width=5); d.text((x,y),t,font=fit(d,t,196,34),fill=WH,anchor='mm')
d.text((W*.64,110),'ПОСЛЕДНИЕ СОБЫТИЯ',font=F(38),fill=(255,196,90))
for i,(a,b,c) in enumerate((('10:02','чужое сканирование портов: отброшено',(255,196,90)),('09:47','карта №318 на закрытой двери: отказ',(255,196,90)),('09:30','сверка контрольных сумм: сошлась',(110,240,160)),('09:12','копия журнала ушла в архив',(110,240,160)),('08:55','ключи смены заменены',(110,240,160)),('08:00','смена 1 приняла дежурство',(170,200,220)))): y=180+i*88; d.text((W*.64,y),a,font=FM(32),fill=(170,190,205)); d.text((W*.70,y),b,font=fit(d,b,W*.28,32,False),fill=c)
im.save('godot/sign/cyber.png')
def board(key,title,H=700): im,d=new(key,H,CR); W=im.width; d.rectangle([0,0,W,H*.14],fill=(31,58,95)); d.text((36,H*.07),title,font=fit(d,title,W-72,H*.075),fill=WH,anchor='lm'); return im,d,W,H
im,d,W,H=board('labwall','ПОРЯДОК РЕМОНТА ПЛАТ')
for i,t in enumerate(('1. Записать номер и адрес блока','2. Снять питание, надеть браслет','3. Повторить сбой на стенде','4. Заменить, проверить 24 часа','5. Вернуть на склад как запас')): d.text((40,150+i*105),t,font=fit(d,t,W*.60,48,False),fill=DK)
for a in range(3): x=W*(.68+a*.10); d.rounded_rectangle([x,170,x+W*.085,560],10,fill=(30,90,60),outline=DK,width=4); [d.rectangle([x+14,200+b*60,x+W*.085-14,235+b*60],fill=(20,20,22)) for b in range(5)]
im.save('godot/sign/labwall.png')
im,d=new('toolwall',700,(150,120,84,255)); W=im.width; r=random.Random(4)
for a in range(16): x=60+a*(W-120)/15; h=r.randint(200,430); d.line([(x,90),(x,90+h)],fill=(70,74,78),width=20); d.ellipse([x-26,60,x+26,112],outline=(70,74,78),width=14) if a%3 else d.rectangle([x-34,60,x+34,104],fill=(180,40,30))
[d.rectangle([60+a*(W-120)/8,560,60+a*(W-120)/8+(W-120)/8-18,660],fill=r.choice([(40,70,110),(150,40,30),(60,64,66)])) for a in range(8)]; im.save('godot/sign/toolwall.png')
for k,t,L in (('dir2','ЯРУС −2',(('←','Коридор К2: пост охраны 7.3, серверная 7.13'),('←','Кабинет 7.2, операторские 7.1, зал 5'),('←','Галерея наблюдения 1.2'),('→','Научный совет 6'))),('dir3','ЯРУС −3',(('←','Галерея 0.1'),('←','Налево: машинный зал 1, портал'),('←','Направо: криостанция 3, архив, энергоцентр'),('←','Технический отдел 12')))):
    im,d,W,H=board(k,t)
    for i,(a,b) in enumerate(L): y=170+i*130; d.rounded_rectangle([36,y,136,y+96],14,fill=(31,58,95)); d.text((86,y+48),a,font=F(64),fill=WH,anchor='mm'); d.text((166,y+48),b,font=fit(d,b,W-210,46,False),fill=DK,anchor='lm')
    im.save(f'godot/sign/{k}.png')
im,d,W,H=board('welcome','ДОБРО ПОЖАЛОВАТЬ В CSS')
for i,t in enumerate(('1. Оставьте телефон в ячейке','2. Положите сумку на ленту','3. Пройдите через рамку с картой','4. Гостей встречает дежурный')): d.text((44,150+i*130),t,font=fit(d,t,W-90,62,False),fill=DK)
im.save('godot/sign/welcome.png')
im,d,W,H=board('cafe','БУФЕТ СМЕНЫ · КРУГЛОСУТОЧНО',500)
for i,t in enumerate(('Кофе, чай, вода','Супы и бутерброды: 11–14 и 20–23','Посуду — в мойку, пожалуйста')): d.text((40,110+i*120),t,font=fit(d,t,W-80,60,False),fill=DK)
im.save('godot/sign/cafe.png')
im,d=new('case0',200,CR); d.text((im.width/2,100),'Аналоговая карта ВОПР',font=fit(d,'Аналоговая карта ВОПР',im.width-40,60),fill=DK,anchor='mm'); im.save('godot/sign/case0.png')
im,d=new('case1',200,CR); d.text((im.width/2,100),'Плата: 100 кристаллов, 30 ГГц',font=fit(d,'Плата: 100 кристаллов, 30 ГГц',im.width-40,60),fill=DK,anchor='mm'); im.save('godot/sign/case1.png')
im,d,W,H=board('timeline','КАК РОС ВОПР')
d.line([(60,400),(W-60,400)],fill=BR,width=12)
for i,(a,b) in enumerate((('Protovision 360','первая аналого-цифровая машина'),('Protovision 400','транзисторная логика, память'),('Protovision 5500','настольная ЭВМ'),('ВОПР','сверхпроводящее ядро, 30 ГГц'),('ЦНС','сеть научных центров'))): x=W*(.10+i*.20); d.ellipse([x-24,376,x+24,424],fill=(31,58,95)); d.text((x,320),a,font=fit(d,a,W*.18,46),fill=DK,anchor='mm'); d.text((x,480),b,font=fit(d,b,W*.185,34,False),fill=DK,anchor='mm')
im.save('godot/sign/timeline.png')
import numpy as np                                                               # панорама гор: собственный рисунок
im,d=new('alps',900,(0,0,0,255)); W=im.width; A=np.zeros((900,W,3),np.float32); t_=np.linspace(0,1,900)[:,None]; A[:]=((1-t_)*np.array([96,140,190])+t_*np.array([236,214,186]))[:,None,:]
rr=np.random.default_rng(8); X=np.arange(W)
for L_,(base,amp,colr) in enumerate(((430,190,(150,166,190)),(540,200,(104,122,148)),(660,170,(62,80,96)),(790,110,(34,52,46)))):
    y=np.zeros(W)
    for o in range(1,8): ph=rr.uniform(0,6.28); y+=np.abs(((X/W*2.2*2**o*.55+ph)%2)-1)*amp/1.75**o
    top=base-y+amp*.35; yy=np.arange(900)[:,None]; mk=yy>top[None,:]; sn=(yy-top[None,:])<(70+40*np.sin(X/37)+25*np.sin(X/11))[None,:]; A[mk]=colr
    if L_<3: A[mk&sn]=np.array(colr)*.35+np.array([236,240,248])*.65
Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save('godot/sign/alps.png')
# ---- снаружи
if 'portal' in size:
    bar('portal','ТОННЕЛЬ ШТАБ-КВАРТИРЫ · 616 м · 30 км/ч',(24,72,130,255),WH); bar('kpp','КПП · CSS',(31,58,95,255),WH); bar('ventsign','ШАХТА В1 · НЕ ЗАГОРАЖИВАТЬ',(240,190,30,255),DK); bar('plate','CSS · 001',(244,244,238,255),DK)
    for k,t in (('vishead','ЦЕНТР ПОСЕТИТЕЛЕЙ · СВЯЗЬ С ОБЩЕСТВЕННОСТЬЮ'),('sovhead','НАУЧНЫЙ СОВЕТ CSS'),('carlogo','CSS')):
        im,d=new(k,256,(0,0,0,0)); d.text((im.width/2,128),t,font=fit(d,t,im.width*.96,190),fill=(226,184,104,255) if k!='carlogo' else (31,58,95,255),anchor='mm'); im.save(f'godot/sign/{k}.png')
    im,d=new('cardash',256,(6,14,18,255)); W=im.width; d.text((W*.5,70),'CSS · 87 %',font=F(54),fill=(110,240,160),anchor='mm'); d.rectangle([40,130,W-40,170],outline=(110,240,160),width=5); d.rectangle([48,138,40+(W-80)*.87,162],fill=(110,240,160)); d.text((W*.5,215),'W A S D · E — выйти',font=F(32,False),fill=(180,210,215),anchor='mm'); im.save('godot/sign/cardash.png')
    im,d,W,H=board('vis1','ЧТО ТАКОЕ CSS')
    for i,t in enumerate(('Сеть научных центров по всему миру','Радиоастрономия и физика','Некоммерческий фонд','Работа — только через собеседование','Штаб-квартира — внутри этой горы')): d.text((44,140+i*108),t,font=fit(d,t,W-90,56,False),fill=DK)
    im.save('godot/sign/vis1.png')
    im,d,W,H=board('vis2','ЧТО ВНУТРИ ГОРЫ')
    for i,(a,b) in enumerate((('−1','вестибюль, связь, переговорные'),('−2','операционный зал, охрана, совет'),('−3','ВОПР, криостанция, архив, энергия'),('100 м','скалы над машинным залом'),('600 м','тоннель до портала'))): y=140+i*108; d.text((44,y),a,font=fit(d,a,W*.20,56),fill=(31,58,95)); d.text((W*.27,y+4),b,font=fit(d,b,W*.69,50,False),fill=DK)
    im.save('godot/sign/vis2.png')
miss=[k for k in size if not os.path.exists(f'godot/sign/{k}.png')]; print('нет картинок:',miss)

# ---- проба 7: криооператорская 3.3
for i,t in enumerate(('КР-1 · ГЕЛИЙ 4 K','КР-2 · АЗОТ 77 K','КР-3 · ВОЗДУХ И ЛЮДИ')): bar(f'kr{i+1}',t,(14,16,18,255),(255,196,90),120)
for i in range(6): im,d=new(f'kn{i+1}',240,CR); d.text((im.width/2,70),f'К-0{i+1}',font=fit(d,f'К-0{i+1}',im.width-10,44),fill=DK,anchor='mm'); d.rectangle([8,130,im.width-8,136],fill=BR); im.save(f'godot/sign/kn{i+1}.png')
bar('lbl_o2','АНАЛИЗАТОРЫ O₂ · БРАТЬ КАЖДОМУ',CR,DK); bar('lbl_ppe','КРИОПЕРЧАТКИ · ЩИТКИ',CR,DK); bar('two','В КРИОСТАНЦИЮ ТОЛЬКО ВДВОЁМ',(240,190,30,255),(20,20,20,255),160); bar('n2stop','СТОП АЗОТ',(190,30,24,255),WH,160)
im,d=new('hotline',420,CR); [d.text((im.width*(.02+.245*k),y),t,font=fit(d,t,im.width*.235,44),fill=DK) for y,L in ((60,('7.2','7.3','Спасатели','12.1')),(130,('смена','охрана','112','техотдел'))) for k,t in enumerate(L)]; d.text((im.width/2,300),'ПРЯМАЯ СВЯЗЬ · СНЯТЬ ТРУБКУ',font=fit(d,'ПРЯМАЯ СВЯЗЬ · СНЯТЬ ТРУБКУ',im.width-40,50),fill=(170,30,24),anchor='mm'); im.save('godot/sign/hotline.png')
CARDS=(('card1','К-01','СТОП ОЖИЖИТЕЛЯ',('Принять тревогу','Пустить резервный','Вызвать 12.1','Доложить в 7.2','Записать время')),('card2','К-02','РАЗЛИВ АЗОТА',('Сирена: все выходят','Закрыть клапан А1','Включить вытяжку','Вызвать спасателей','Доложить в 7.2','Вход при O₂ > 19,5 %')),('card3','К-03','КРИОСТАТ: ВАКУУМ',('Принять тревогу','Отсечь криостат','7.2: перенести задачи','Холод на резерв 7','Включить вытяжку')))
for k,no,t,L in CARDS:
    im,d=new(k,1100,CR); W=im.width; d.rectangle([0,0,W,190],fill=(170,34,26)); d.text((30,60),no,font=F(74),fill=WH,anchor='lm'); d.text((30,142),t,font=fit(d,t,W-60,60),fill=WH,anchor='lm')
    for i,s_ in enumerate(L): y=270+i*130; d.ellipse([28,y-40,108,y+40],fill=(31,58,95)); d.text((68,y),str(i+1),font=F(50),fill=WH,anchor='mm'); d.text((130,y),s_,font=fit(d,s_,W-160,48,False),fill=DK,anchor='lm')
    im.save(f'godot/sign/{k}.png')
im,d,W,H=board('shiftboard','СМЕНА · 24 ДЕКАБРЯ',900)
for i,s_ in enumerate(('КР-1 гелий — дежурный А','КР-2 азот — дежурный Б','КР-3 воздух — старший смены','','Ожижитель 3: проверен 22.12','Датчики O₂: 33 из 33','Наряд № 118: фильтр линии A2','Приём азота: 26.12, 09:00')): d.text((40,190+i*84),s_,font=fit(d,s_,W-80,54,False),fill=(30,60,140) if i<4 else (30,30,30),anchor='lm')
im.save('godot/sign/shiftboard.png')
# ---------- проба 8: таблички всех помещений и отметки на лестницах
SK=json.load(open('signkeys.json'))
for k_ in list(size):
    if k_ in SK: plate(k_,SK[k_][0] if not k_.startswith('dd') else '№ '+SK[k_][0],SK[k_][1].replace('Энергоцентр ','Энергоцентр ')[:70])
    elif k_.startswith('mark_'): bar(k_,'↑ %s м до выхода'%k_[5:],GR,WH)
# ---------- проба 9
if 'garage' in size: bar('garage','ДОРОЖНАЯ СЛУЖБА CSS · ГАРАЖ',(31,58,95,255),WH)
for k_ in ('tp1','tp2'):
    if k_ in size: bar(k_,'ТП-%s · 16 кВ · ВВОД %s'%(k_[2],'А' if k_=='tp2' else 'Б'),(244,244,238,255),DK)
if 'telesign' in size: bar('telesign','РАДИОТЕЛЕСКОП · ТЕЛЕФОНЫ ВЫКЛЮЧИТЬ',(31,58,95,255),WH)
if 'volt' in size:
    im,d=new('volt',360,(240,200,20,255)); W,H=im.size; d.polygon([(W*.56,H*.08),(W*.30,H*.55),(W*.48,H*.55),(W*.40,H*.92),(W*.72,H*.40),(W*.52,H*.40)],fill=(20,20,20,255)); d.rectangle([4,4,W-5,H-5],outline=(20,20,20,255),width=10); im.save('godot/sign/volt.png')
# ---------- проба 23: оружейная и посты
plate('r720','7.20','Оружейная') if 'r720' in size else None; plate('r721','7.21','Дежурная группа') if 'r721' in size else None
bar('dvekart','ДВЕ КАРТЫ: ДЕЖУРНЫЙ + НАЧАЛЬНИК СМЕНЫ',(170,34,26,255),WH); bar('vydacha','ВЫДАЧА И СДАЧА ОРУЖИЯ',(31,58,95,255),WH); bar('sejfpist','ПИСТОЛЕТЫ 9 мм · 50 МЕСТ',DK,CR); bar('sejfkart','РЕЗИНОВАЯ КАРТЕЧЬ · 2',DK,CR); bar('patrony','ПАТРОНЫ ОТДЕЛЬНО',(240,200,20,255),DK); bar('razryad','СТЕНД РАЗРЯЖАНИЯ',(170,34,26,255),WH); bar('chistka','ЧИСТКА И ОСМОТР · ТОЛЬКО РАЗРЯЖЕННОЕ',CR,DK); bar('cssvest','CSS',(22,26,34,255),(224,216,188,255))
if 'oruzhprav' in size:
    im,d=new('oruzhprav',900,CR); W=im.width; d.rectangle([0,0,W,120],fill=(31,58,95)); d.text((W/2,60),'ПРАВИЛА',font=F(64),fill=WH,anchor='mm')
    for i,s_ in enumerate(('Карта — фамилия — номер — подпись','Разрядить у стенда, показать','С оружием не выходить за зону поста','В зале ВОПР, криозоне и у топлива','оружия нет','Смена закрыта, когда сдано всё')):
        y=200+i*112; d.text((W*.5,y),s_,font=fit(d,s_,W-60,40,False),fill=DK,anchor='mm'); i!=3 and d.line((60,y+54,W-60,y+54),fill=BR,width=3)
    im.save('godot/sign/oruzhprav.png')
if 'scr_oruzh' in size:
    im,d=new('scr_oruzh',420,(7,16,20,255)); W=im.width; d.text((20,30),'ОРУЖЕЙНАЯ · ВЫДАНО 41 ИЗ 50',font=F(30),fill=(150,240,180),anchor='lm')
    for i,(n_,k_,p_,t_) in enumerate((('04','пост О1','выдан','06:55'),('09','вышка В2','выдан','06:57'),('17','портал О15','выдан','06:48'),('25','обход О7','выдан','07:01'),('32','дежурная группа','выдан','07:03'))): d.text((20,95+i*56),f'№ {n_}  {k_}',font=F(26,False),fill=(220,235,225),anchor='lm'); d.text((W-20,95+i*56),t_,font=F(26,False),fill=(240,200,90),anchor='rm')
    im.save('godot/sign/scr_oruzh.png')
if 'postyplan' in size and os.path.exists('postyplan_src.png'): Image.open('postyplan_src.png').convert('RGBA').save('godot/sign/postyplan.png')
elif 'postyplan' in size: bar('postyplan','ПОСТЫ',CR,DK)
# ---------- проба 25: указатели и щиты границ (ukaz25.py, ukaz25w.py)
UKS={}
for f_ in ('ukaz_o.json','ukaz_w.json'):
    if os.path.exists(f_): UKS.update(json.load(open(f_)))
_em=Image.open('godot/sign/emblem.png').convert('RGBA'); _bb0=_em.getchannel('A').getbbox() or (0,0,*_em.size); _em=_em.crop(_bb0)
def emb(im,x,y,h,col):
    e=_em.resize((int(_em.width*h/_em.height),int(h)),Image.LANCZOS); c=Image.new('RGBA',e.size,col); c.putalpha(e.getchannel('A')); im.paste(c,(int(x),int(y)),c); return e.width
NAVY,WHT,GLD=(22,46,84,255),(246,246,240,255),(222,186,104,255)
def arrow(d,cx,cy,r,a,col):                                       # стрелка рисуется, а не печатается: одинаково толстая на всех щитах
    import math as mm; t={'↑':[(0,1),(0,-1)],'↓':[(0,-1),(0,1)],'←':[(1,0),(-1,0)],'→':[(-1,0),(1,0)],'↰':[(.45,1),(.45,-.35),(-.9,-.35)],'↱':[(-.45,1),(-.45,-.35),(.9,-.35)]}[a]; P=[(cx+u*r,cy+v*r) for u,v in t]; w=max(3,int(r*.30))
    d.line(P,fill=col,width=w,joint='curve'); (x0,y0),(x1,y1)=P[-2],P[-1]; L=mm.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; q=r*.62; d.polygon([(x1+ux*r*.30,y1+uy*r*.30),(x1-ux*q-uy*q*.85,y1-uy*q+ux*q*.85),(x1-ux*q+uy*q*.85,y1-uy*q-ux*q*.85)],fill=col)
for k_,sp in UKS.items():
    if k_ not in size: continue
    ty=sp[0]; w,h=sp[-2],sp[-1]
    if ty in('dir','hang'):
        L=sp[1]; ph=(150 if ty=='dir' else 96); H=int(ph*len(L)+(ph*.55 if ty=='dir' and h>.6 else ph*.12)); W=int(H*w/h); im=Image.new('RGBA',(W,H),NAVY); d=ImageDraw.Draw(im); y0=0
        if ty=='dir':
            d.rounded_rectangle((6,6,W-7,H-7),18,outline=WHT,width=5)
            if h>.6: ew=emb(im,26,16,ph*.40,GLD); d.text((26+ew+14,16+ph*.20),'CENTRAL SCIENTIFIC SYSTEM',font=fit(d,'CENTRAL SCIENTIFIC SYSTEM',W-ew-80,int(ph*.24)),fill=GLD,anchor='lm'); y0=ph*.48; d.line((20,y0+2,W-20,y0+2),fill=GLD,width=3)
        rh0=(H-y0-ph*.08)/len(L); rh=min(rh0,W*.17); wd=max([d.textlength(l[2],font=F(rh*.36)) for l in L]+[0])
        for i,(a,t,m) in enumerate(L):
            y=y0+rh0*(i+.52); arrow(d,rh*.52+10,y,rh*.29,a,WHT); x=rh*1.02+12; ex='выход' in t.lower() and ty=='hang'; c=(150,240,170,255) if ex else WHT; d.text((x,y),t,font=fit(d,t,W-x-wd-(44 if wd else 24),int(rh*.46)),fill=c,anchor='lm'); m and d.text((W-24,y),m,font=F(rh*.36),fill=GLD,anchor='rm')
    elif ty=='terr':
        S_=520; im=Image.new('RGBA',(int(S_*w),int(S_*h)),WHT); d=ImageDraw.Draw(im); W,H=im.size; hh=H*.215; v=sp[1]; d.rectangle((0,0,W,hh),fill=NAVY); ew=emb(im,W*.03,hh*.14,hh*.72,GLD); d.text((W*.03+ew+W*.025,hh*.52),'CENTRAL SCIENTIFIC SYSTEM',font=fit(d,'CENTRAL SCIENTIFIC SYSTEM',W*.92-ew,int(hh*.52)),fill=WHT,anchor='lm')
        T=dict(closed=('ОХРАНЯЕМАЯ ТЕРРИТОРИЯ',['Территория принадлежит Central Scientific System.','Объект особой важности Швейцарской Конфедерации.'],['Вход и въезд только по пропускам','Ведётся видеонаблюдение, съёмка запрещена','Охрана вооружена. Выполняйте её требования','Нарушителям — штраф до 2000 франков (запрет суда, ст. 258 ZPO)'],['Gelände der Central Scientific System. Anlage von besonderer','Bedeutung für die Schweiz. Betreten verboten. Busse bis CHF 2000 (Art. 258 ZPO).']),
          road=('ЧАСТНАЯ ДОРОГА',['Дорога принадлежит Central Scientific System.','Ведёт на объект особой важности Швейцарской Конфедерации.'],['Проезд только по пропускам CSS','Пешеходам — по тропе вдоль ограды','Через 350 м — контрольно-пропускной пункт','Нарушителям — штраф до 2000 франков (запрет суда, ст. 258 ZPO)'],['Privatstrasse der Central Scientific System.','Unbefugten verboten. Busse bis CHF 2000 (Art. 258 ZPO).']),
          open=('ЦЕНТР ПОСЕТИТЕЛЕЙ',['Территория принадлежит Central Scientific System.'],['Вход свободный, каждый день с 9 до 18','Ведётся видеонаблюдение','Подземный комплекс посетителям закрыт'],['Besucherzentrum der Central Scientific System.','Eintritt frei, täglich 9 bis 18 Uhr.']),
          garage=('ГАРАЖ · ДОРОЖНАЯ СЛУЖБА',['Территория принадлежит Central Scientific System.'],['Въезд только служебным машинам','Ворота не загораживать: выезд спасателей'],['Gelände der Central Scientific System.','Ausfahrt der Rettungsdienste freihalten.']),
          tele=('НАУЧНОЕ ОБОРУДОВАНИЕ',['Территория принадлежит Central Scientific System.'],['Не подходить: высокое напряжение и излучение','Телефоны и рации выключить'],['Gelände der Central Scientific System.','Zutritt verboten. Funkgeräte ausschalten.']))[v]
        y=hh+H*.075; rc=(170,34,26,255) if v in('closed','road') else NAVY; d.text((W/2,y),T[0],font=fit(d,T[0],W*.9,int(H*.095)),fill=rc,anchor='mm'); y+=H*.085
        for t in T[1]: d.text((W/2,y),t,font=fit(d,t,W*.92,int(H*.052)),fill=DK,anchor='mm'); y+=H*.066
        d.line((W*.08,y-H*.012,W*.92,y-H*.012),fill=GLD,width=4); y+=H*.040
        for t in T[2]: d.ellipse((W*.075-H*.013,y-H*.013,W*.075+H*.013,y+H*.013),fill=rc); d.text((W*.105,y),t,font=fit(d,t,W*.85,int(H*.053),False),fill=DK,anchor='lm'); y+=H*(.066 if len(T[2])>3 else .074)
        y=H*.915-(H*.047 if len(T[3])>1 else 0); d.rectangle((0,y-H*.040,W,H),fill=(230,232,228,255))
        for t in T[3]: d.text((W/2,y),t,font=fit(d,t,W*.94,int(H*.036),False),fill=(70,72,76,255),anchor='mm'); y+=H*.047
        d.rectangle((0,0,W-1,H-1),outline=NAVY,width=8)
    elif ty=='plate':
        im=Image.new('RGBA',(540,360),WHT); d=ImageDraw.Draw(im); W,H=im.size; d.rectangle((0,0,W,92),fill=(170,34,26,255)); d.text((W/2,46),'ПРОХОД ЗАПРЕЩЁН',font=fit(d,'ПРОХОД ЗАПРЕЩЁН',W-40,56),fill=WHT,anchor='mm')
        for i,(t,n_,b_) in enumerate((('Территория принадлежит',32,False),('Central Scientific System',38,True),('Объект особой важности',30,False),('Zutritt verboten · Videoüberwachung',27,False))): d.text((W/2,134+i*56),t,font=fit(d,t,W-30,n_,b_),fill=DK,anchor='mm')
        d.rectangle((0,0,W-1,H-1),outline=(170,34,26,255),width=7)
    elif ty=='sbor':
        im=Image.new('RGBA',(512,512),(0,110,60,255)); d=ImageDraw.Draw(im); 
        for x,y in ((256,190),(190,215),(322,215)): d.ellipse((x-24,y-24,x+24,y+24),fill=WHT); d.rounded_rectangle((x-30,y+30,x+30,y+110),14,fill=WHT)
        for a,x,y in (('→',80,200),('←',432,200),('↑',256,385),('↓',256,80)): arrow(d,x,y,34,a,WHT)
        d.text((256,455),'СБОРНЫЙ ПУНКТ',font=fit(d,'СБОРНЫЙ ПУНКТ',470,54),fill=WHT,anchor='mm')
    im.save(f'godot/sign/{k_}.png')
# ---------- версия 1.2: электрика (elek26*.py)
for f_ in ('el_signs.json','el_signs_o.json'):
    if not os.path.exists(f_): continue
    for k_,(kd,*t) in json.load(open(f_)).items():
        if k_ not in size: continue
        RD_,BL_,DK_,CR_=(190,40,34,255),(30,100,170,255),(24,26,30,255),(238,233,218,255)
        if kd=='name': im,d=new(k_,220,CR_); d.rectangle([0,0,im.width-1,219],outline=DK_,width=8); d.text((im.width/2,88),t[0],font=fit(d,t[0],im.width-60,120),fill=DK_,anchor='mm'); d.text((im.width/2,178),t[1],font=F(48,False),fill=DK_,anchor='mm')
        elif kd=='avr':                                    # мнемосхема: два ввода и переключатель
            im,d=new(k_,360,(18,22,26,255)); W=im.width; c=W/2
            for x,cl,n_ in ((W*.26,RD_,t[0]),(W*.74,BL_,t[1])): d.line([(x,70),(x,170)],fill=cl,width=12); d.text((x,40),n_,font=F(52),fill=(255,255,255),anchor='mm'); d.ellipse([x-13,160,x+13,186],fill=cl)
            d.line([(W*.26,176),(c,262),(c,318)],fill=(120,230,140),width=12); d.ellipse([c-13,250,c+13,276],fill=(120,230,140)); d.text((c,338),'АВР',font=F(40),fill=(255,196,90),anchor='mm')
        elif kd=='meter': im,d=new(k_,200,(8,14,10,255)); d.text((im.width/2,62),'400 В',font=F(66),fill=(120,240,150),anchor='mm'); d.text((im.width/2,142),'50,0 Гц',font=F(56),fill=(120,240,150),anchor='mm')
        elif kd=='volt': im,d=new(k_,200,(250,205,40,255)); W=im.width; c=W/2; d.polygon([(c+14,18),(c-46,112),(c-4,112),(c-18,182),(c+46,84),(c+4,84)],fill=(20,20,20)); d.rectangle([0,0,W-1,199],outline=(20,20,20),width=8)
        elif kd=='room': im,d=new(k_,300,CR_); d.rectangle([0,0,im.width,22],fill=(31,58,95)); d.text((26,110),t[0],font=fit(d,t[0],im.width-52,110),fill=DK_,anchor='lm'); d.text((26,218),t[1],font=fit(d,t[1],im.width-52,54,False),fill=DK_,anchor='lm')
        elif kd=='hv': im,d=new(k_,160,(250,205,40,255)); d.text((im.width/2,82),t[0],font=fit(d,t[0],im.width-50,96),fill=(20,20,20),anchor='mm')
        elif kd=='big': im,d=new(k_,240,(31,58,95,255)); d.text((im.width/2,84),t[0],font=fit(d,t[0],im.width-50,110),fill=(255,255,255),anchor='mm'); d.text((im.width/2,186),t[1],font=fit(d,t[1],im.width-50,60,False),fill=(214,222,236),anchor='mm')
        elif kd=='mcp': im,d=new(k_,200,(200,30,28,255) if t[0]=='ПОЖАР' else (235,130,20,255)); W=im.width; d.rectangle([W*.2,60,W*.8,150],fill=(245,245,240)); d.ellipse([W/2-26,79,W/2+26,131],fill=(20,20,20)); d.text((W/2,31),t[0],font=fit(d,t[0],W-16,44),fill=(255,255,255),anchor='mm'); d.text((W/2,174),'НАЖАТЬ',font=fit(d,'НАЖАТЬ',W-24,34),fill=(255,255,255),anchor='mm')
        elif kd=='gnd':
            im,d=new(k_,220,(250,250,244,255)); d.rectangle([0,0,im.width-1,219],outline=(20,130,60),width=9); c=110
            d.line([(c,30),(c,105)],fill=(20,130,60),width=11); [d.line([(c-w_,y_),(c+w_,y_)],fill=(20,130,60),width=11) for w_,y_ in ((62,108),(40,138),(18,168))]
            d.text((205,82),t[0],font=fit(d,t[0],im.width-225,84),fill=DK_,anchor='lm'); d.text((205,160),t[1],font=fit(d,t[1],im.width-225,44,False),fill=DK_,anchor='lm')
        elif kd=='red': im,d=new(k_,220,RD_); d.text((im.width/2,78),t[0],font=fit(d,t[0],im.width-40,96),fill=(255,255,255),anchor='mm'); d.text((im.width/2,168),t[1],font=fit(d,t[1],im.width-40,52,False),fill=(255,232,224),anchor='mm')
        elif kd=='fp':                                     # экран пожарного пульта: ярусы и зоны
            im,d=new(k_,420,(12,18,22,255)); W=im.width; d.text((20,34),'ПОЖАР  0     НЕИСПРАВНОСТЬ  0',font=fit(d,'ПОЖАР  0     НЕИСПРАВНОСТЬ  0',W-40,40),fill=(130,235,150),anchor='lm')
            for r_,(n_,q_) in enumerate((('С',6),('−1',14),('−2',11),('−3',18))):
                y_=92+r_*80; d.text((20,y_+26),n_,font=F(38),fill=(235,235,225),anchor='lm'); w_=(W-110)/q_; [d.rectangle([92+j*w_,y_,92+j*w_+w_-7,y_+52],fill=(36,110,66),outline=(120,220,150),width=2) for j in range(q_)]
        elif kd=='rack':                                   # лицо узла связи: ряды огоньков
            im,d=new(k_,420,(16,18,22,255)); W=im.width; rnd=__import__('random').Random(5)
            for r_ in range(7): d.rectangle([14,14+r_*58,W-14,60+r_*58],fill=(34,38,46)); [d.ellipse([30+c_*22,30+r_*58,40+c_*22,40+r_*58],fill=rnd.choice(((90,230,120),(90,230,120),(250,180,60),(60,70,80)))) for c_ in range(int((W-60)/22))]
        im.save(f'godot/sign/{k_}.png')
