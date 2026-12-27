# ================================================================ проба 25: дорожные указатели, щиты «территория CSS», таблички на оградах
UK={}
def ukey(spec):
    for k,v in UK.items():
        if v==spec: return k
    k='uko%d'%len(UK); UK[k]=spec; return k
USTAND=[]; _hb=np.array([[*Q.min(0)[:2],*Q.max(0)[:2]] for g_,m_,s_,k_,Q in PRIM if g_.startswith('HSE')])
def spot(x,y,face,w):                                         # сдвинуть щит вдоль дороги, если он попал в дом, на дорогу или на соседний щит
    a=math.radians(face); fx,fy=math.sin(a),-math.cos(a); tx,ty=math.cos(a),math.sin(a)
    for d in [0]+[s*q for q in range(1,31) for s in (1,-1)]:
        u,v=x+fx*d,y+fy*d; C=[(u+tx*q*w/2,v+ty*q*w/2) for q in (-1,-.5,0,.5,1)]; x0,x1=min(c[0] for c in C)-.8,max(c[0] for c in C)+.8; y0,y1=min(c[1] for c in C)-.8,max(c[1] for c in C)+.8
        if ((_hb[:,0]<x1)&(_hb[:,2]>x0)&(_hb[:,1]<y1)&(_hb[:,3]>y0)).any(): continue
        r=[L9.KD.query(c) for c in C]
        if any(q<L9.SP[i,3]+.35 for q,i in r) or any(math.hypot(u-p[0],v-p[1])<6 and math.hypot(u-p[0],v-p[1])>.1 for p in USTAND): continue
        if d: print('щит сдвинут на',d,'м',[round(u),round(v)])
        return u,v
    print('щиту нет места',x,y); return x,y
def stand(x,y,face,w,h,spec,zb=1.25,back=True,z=None,g='yard'):       # щит на двух стойках, лицом по углу face (0 — на юг, 90 — на восток)
    if z is None: x,y=spot(x,y,face,w); USTAND.append((x,y,face))
    global G; g0=G; G=g; gz=float(HI((y,x))) if z is None else z; a=math.radians(face); lo=min(float(HI((y+math.sin(a)*s*w/2.4,x+math.cos(a)*s*w/2.4))) for s in (-1,1)) if z is None else gz
    with at(x,y,gz,face):
        for s in (-1,1): rod((s*w*.36,.05,lo-gz-.5),(s*w*.36,.05,zb+h+.06),.038,'galv',14); cyl(s*w*.36,.05,zb+h+.06,.045,.02,'darksteel',14)
        box(-w/2-.02,-.02,zb-.02,w/2+.02,.012,zb+h+.02,'darksteel',.006,solid=True); [box(-w/2+.1,.012,zb+h*q-.03,w/2-.1,.045,zb+h*q+.03,'galv') for q in (.22,.78)]
        sign(0,-.060,zb+h/2,w,h,0,ukey(spec),.06)
    G=g0
import networkx as nx
_G=nx.Graph(); _P=[]; _own=[]
for i_,(q,hw,c,pv) in enumerate(L9.RD):
    if c=='path': continue
    b_=len(_P)
    for p in q: _P.append(p); _own.append((i_,hw))
    [_G.add_edge(b_+k,b_+k+1,w=float(np.hypot(*(q[k+1]-q[k])[:2]))) for k in range(len(q)-1)]
_P=np.array(_P); _T=cKDTree(_P[:,:2]); st=0
for i_,(q,hw,c,pv) in enumerate(L9.RD):
    if c=='path': continue
    for e in (st,st+len(q)-1): [_G.add_edge(e,j,w=float(np.hypot(*(_P[e]-_P[j])[:2])+.1)) for j in _T.query_ball_point(_P[e,:2],5.0) if _own[j][0]!=i_]
    st+=len(q)
def route(a,b): p=nx.shortest_path(_G,int(_T.query(a)[1]),int(_T.query(b)[1]),weight='w'); q=_P[p]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,:2],axis=0).T))]; return q,d,[_own[i][1] for i in p]
q1,d1,w1=route((-712,60),(3,71)); LR=d1[-1]; q2,w2=q1[::-1],w1[::-1]; d2=LR-d1[::-1]; print('дорога портал — совет %.0f м'%LR); DS=lambda m: ('%.1f км'%(m/1000)).replace('.',',') if m>=950 else '%d м'%(round(m/50)*50 if m>=100 else round(m/10)*10)
def onway(q,d,w,s,lines,ww=2.3,off=1.7):                      # знак справа по ходу, лицом к едущему
    i=int(np.argmin(abs(d-s))); a,b=q[max(0,i-3)],q[min(len(q)-1,i+3)]; t=(b-a)[:2]; t=t/np.linalg.norm(t); n=np.array([t[1],-t[0]]); x,y=q[i][:2]+n*(w[i]+off+ww/2*.4); h=.36*len(lines)+.42; stand(x,y,math.degrees(math.atan2(-t[0],t[1])),ww,h,['dir',lines,ww,h],zb=1.5); return x,y
jB=float(d1[int(np.argmin(np.hypot(q1[:,0]+800,q1[:,1]+108)))]); jD=float(d1[int(np.argmin(np.hypot(q1[:,0]+353,q1[:,1]-131)))])
onway(q1,d1,w1,22,[['↑','Научный совет',DS(LR-22)]]); onway(q1,d1,w1,jB-32,[['↰','Научный совет',DS(LR-jB+32)],['↑','Долина Аре','']]); onway(q1,d1,w1,jB+210,[['↑','Научный совет',DS(LR-jB-210)]]); onway(q1,d1,w1,(jB+jD)/2+40,[['↑','Научный совет',DS(LR-(jB+jD)/2-40)]]); onway(q1,d1,w1,jD-150,[['↑','Научный совет',DS(LR-jD+150)]]); onway(q1,d1,w1,jD-30,[['↰','Научный совет',DS(LR-jD+30)],['↑','Дальше чужая дорога','']]); onway(q1,d1,w1,jD+190,[['↑','КПП Научного совета',DS(LR-jD-190)]])
onway(q2,d2,w2,26,[['↑','Портал, штаб-квартира',DS(LR-26)],['↑','Центр посетителей',DS(LR+60)]],2.7); onway(q2,d2,w2,LR-jD-24,[['↱','Портал, штаб-квартира',DS(jD+24)],['↱','Центр посетителей',DS(jD+110)]],2.7); onway(q2,d2,w2,LR-jB-150,[['↑','Портал, штаб-квартира',DS(jB+150)]],2.7); onway(q2,d2,w2,LR-jB-26,[['↱','Портал, штаб-квартира',DS(jB+26)],['↱','Центр посетителей',DS(jB+110)]],2.7)
qv,dv_,wv=route((-712,60),(-703,116)); onway(qv,dv_,wv,8,[['↑','Центр посетителей','60 м'],['↑','Иннерткирхен','']]); onway(qv,dv_,wv,dv_[-1]-12,[['↰','Центр посетителей','вход'],['↑','Иннерткирхен','']]) 
q_n,d_n,w_n=route((-705,250),(-712,60)); onway(q_n,d_n,w_n,30,[['↑','Штаб-квартира CSS',DS(d_n[-1]-30)],['↑','Центр посетителей',DS(d_n[-1]-85)]],2.6); onway(q_n,d_n,w_n,d_n[-1]-90,[['↱','Центр посетителей','30 м'],['↑','Портал, штаб-квартира','90 м'],['↑','Научный совет',DS(LR+90)]],2.7); onway(q_n,d_n,w_n,d_n[-1]-20,[['↰','Портал, штаб-квартира','20 м'],['↑','Научный совет',DS(LR+20)]],2.7)
q_s,d_s,w_s=route((-850,-175),(-712,60)); onway(q_s,d_s,w_s,12,[['↑','Штаб-квартира CSS',DS(d_s[-1]-12)],['↱','Научный совет',DS(LR-jB+70)]],2.6); onway(q_s,d_s,w_s,d_s[-1]-16,[['↱','Портал, штаб-квартира','20 м'],['↑','Центр посетителей','70 м']],2.7)
# ---------- щиты на границах
TR=['terr','closed',3.0,2.1]; TV=['terr','open',2.6,1.75]
stand(-705.6,49.2,270,3.0,2.1,TR,.9); stand(-705.6,70.9,270,3.0,2.1,TR,.9)                                    # перед порталом
i5=int(np.argmin(abs(d1-(LR-34)))); t5=(q1[i5+3]-q1[i5-3])[:2]; t5/=np.linalg.norm(t5); n5=np.array([t5[1],-t5[0]]); [stand(*(q1[i5][:2]+n5*s*(w1[i5]+2.6)),math.degrees(math.atan2(-t5[0],t5[1])),3.0,2.1,TR,.9) for s in (1,-1)]   # перед КПП-С
i6=int(np.argmin(abs(d1-(jD+22)))); t6=(q1[i6+3]-q1[i6-3])[:2]; t6/=np.linalg.norm(t6); n6=np.array([t6[1],-t6[0]]); stand(*(q1[i6][:2]+n6*(w1[i6]+2.6)),math.degrees(math.atan2(-t6[0],t6[1])),3.0,2.1,['terr','road',3.0,2.1],.9)       # начало своей дороги
stand(-714.6,101.4,90,2.6,1.75,TV,.9);  stand(277.6,-39.5,270,2.6,1.75,['terr','tele',2.6,1.75],.9); stand(29.6,110.6,0,2.2,1.5,['terr','tele',2.2,1.5],.9)
def plates(P,cx,cy,g,step=38):                                # таблички на самой ограде, лицом наружу
    n=0
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        L=math.hypot(c-a,d-b); m=max(1,round(L/step))
        if L<10: continue
        for i in range(m):
            t=(i+.5)/m; x,y=a+(c-a)*t,b+(d-b)*t; nx_,ny_=(d-b)/L,-(c-a)/L
            if nx_*(cx-x)+ny_*(cy-y)>0: nx_,ny_=-nx_,-ny_
            if any(math.hypot(x-q['p'][0],y-q['p'][1])<max(q['s'][0],q['s'][1])/2+.8 for q in GATES) or any(str(q['id']).startswith('kal') and math.hypot(x-q['p'][0],y-q['p'][1])<1.8 for q in DOORS) or (abs(x+717)<.5 and 104.5<y<114): print('табличка пропущена у проезда',round(x),round(y)); continue
            fa=math.degrees(math.atan2(nx_,-ny_)); z=min(float(HI((y+(d-b)/L*s,x+(c-a)/L*s))) for s in (-.5,.5))+1.35
            with at(x+nx_*.07,y+ny_*.07,z,fa): box(-.46,0,-.31,.46,.012,.31,'darksteel',.003); sign(0,-.025,0,.90,.60,0,ukey(['plate','closed',.90,.60]),.12)
            n+=1
    return n
g0=G; G='ogrC'; n1_=plates(FC19,100,55,'ogrC'); G='ogrV'; n2_=plates(FV19[:-1],-760,115,'ogrV'); G=g0
# ---------- указатели на площадке совета
F=lambda x,y,f,L,w=2.2: stand(x,y,f,w,.36*len(L)+.42,['dir',L,w,.36*len(L)+.42],1.3)
F(56.5,61.5,270,[['↑','Стоянка, главный вход','60 м'],['↑','Вертолётная площадка','110 м'],['↰','Мачта связи','70 м']],2.6); F(67.5,31.0,270,[['→','Главный вход','15 м'],['↑','Вертолётная площадка','90 м'],['↑','Лестница Л6','70 м']],2.6)
F(108,60.8,90,[['↑','Здание Научного совета','10 м'],['↱','Лестница Л2','45 м']],2.6); F(114,49.5,270,[['↱','Вертолётная площадка','55 м'],['↰','Лестница Л2','45 м'],['↑','Лестница Л7','90 м']],2.6)
F(144.6,30.5,90,[['↑','Здание Научного совета','55 м'],['↰','Лестница Л6','8 м']],2.6); F(12.5,68.5,90,[['↑','КПП, выезд','12 м'],['↰','Лестница Л8','35 м'],['↱','Лестница Л3','15 м']],2.4); stand(113.5,66.5,90,1.5,1.5,['sbor','',1.5,1.5],1.0)
# ---------- центр посетителей и двор портала
F(-757.2,114.0,0,[['↑','Вход, выставка','5 м'],['↱','Лекционный зал, кафе','внутри'],['↰','Комнаты для прессы','внутри']],2.6); F(-747.5,104.8,0,[['↰','Центр посетителей','15 м'],['↓','Стоянка','']],2.2)
F(-684,48.0,0,[['→','Въезд в тоннель','20 м'],['←','Выезд','15 м']],2.2)
# ---------- тоннель: расстояния на стенах
for k in range(5):
    x=-120-k*110.0; z=-.15+(x+46)*.003+2.35
    for s,fa,yy in ((1,270,57.02),(-1,90,62.98)):                                       # лицом к идущему внутрь и к идущему наружу
        L=[['↑','Штаб-квартира',DS(-46-x)]] if s==1 else [['↑','Портал, выход',DS(x+662)]]
        with at(x,yy,z,fa): box(-.80,0,-.30,.80,.03,.30,'darksteel',.004); sign(0,-.020,0,1.56,.56,0,ukey(['dir',L,1.56,.56]),.6); rod((-.6,.03,0),(-.6,.30,0),.02,'galv',8); rod((.6,.03,0),(.6,.30,0),.02,'galv',8)
# ---------- здание совета: стойка в вестибюле и подвесные в коридорах
stand(82.35,46.3,0,1.9,2.02,['dir',[['→','С.3 Зал заседаний совета','10 м'],['↑','Лифты, лестница Л1','15 м'],['↑','С.7 Пресса · С.5 Связи','15 м'],['←','С.8 Гардероб, санузлы','8 м'],['↑','2 этаж: 12.2, 12.4, 12.5','']],1.9,2.02],.5,z=108.0,g='sova')
def hang9(x,y,z,zt,L,face,g):
    global G; g0=G; G=g; h=.17*len(L)+.10
    with at(x,y,z,face): box(-1.2,0,0,1.2,.05,h,'oak',.004); sign(0,-.006,h/2,2.34,h-.04,0,ukey(['hang',L,2.34,h-.04]),.5); [rod((s*.9,.025,h),(s*.9,.025,zt-z),.010,'gold',8) for s in (-1,1)]
    G=g0
hang9(84,59.2,110.35,111.5,[['↱','С.7 Комната для прессы','2 м'],['↑','С.5 Совет по связям · С.6 Консультанты','10 м'],['↰','С.11 Охрана · лестница Л1','8 м'],['↰','С.4 Юристы','14 м']],0,'sova'); hang9(84,76.6,110.35,111.5,[['↑','Лифты, парадный вестибюль','20 м'],['↱','С.4 Юристы','3 м'],['↱','Лестница Л1, выход','10 м']],180,'sova')
hang9(84,59.2,115.0,116.2,[['↱','12.5 Разбор · 12.2 Ремонт плат','3 м'],['↑','С2.2 Инструмент · С2.3 Отдых','14 м'],['↰','Лестница Л1, выход','8 м']],0,'sova'); hang9(84,76.6,115.0,116.2,[['↑','Холл с галереей, лифты','20 м'],['↱','Лестница Л1, выход','10 м']],180,'sova')
json.dump(UK,open('ukaz_o.json','w'),ensure_ascii=False); print('указателей снаружи',len(UK),'видов; табличек на оградах',n1_,n2_); G='yard'
