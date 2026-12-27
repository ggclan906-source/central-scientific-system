# ================================================================ проба 8: всё остальное из планов ред. 11 (черновая отделка)
import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import tsns11 as TP
FURN={'7.5','7.6','7.17','7.9','7.10','7.12','7.14','7.15','7.16','6.3','0.9','0.10'}
DET={'1','1.1','3','3.1','3.2','3.3','12.1','12.2','12.3','12.4','12.5','2.3','0.5','2','Л1','с1','с2','с4','с5','с9','с12','0.1','1.2','с10','с11','7.1','7.2','7.2а','7.3','7.13','6','6.1','6.2','5','2.2','К2.1','5.1','5.2','7.7','7.8','7.0','2.1','К1.1','7.4','7.18','7.18а','7.19'}
SKP={'с18','с20','В1','В2','В3','Д1','Д2','Д3','вД1','вД2','вД3','Л4','Л5','с21','с22'}   # дочерние теперь на ярусе −1 (doch14.py)
TP.STAIR['Л4']['rise']=105.0
for r in TP.R:
    if r['no']=='0.7': r['w']=8.0
    if r['no']=='8.1': r['hgt']=5.6                        # иначе крыша 8.1 выступает в пол санузлов 7.16
for o in TP.O:
    if o['typ']=='door' and 'n' in o: d_=next(d for d in TP.DOORS if d['n']==o['n']); o['h']=d_['h']
RO={(r['no'],r['tier']):r for r in TP.R}; K1=RO[('К1',2)]; K2=RO[('К2',1)]
DETR=[(r['x'],r['y'],r['x']+r['w'],r['y']+r['h'],t) for r in TP.R if r['no'] in DET for t in range(3) if r['tier']==t or (r['kind'] in('lift','stair'))]+[(14,60,100,64,2),(20,60,100,64,1)]
NEWR=[r for r in TP.R if r['no'] not in DET and r['no'] not in SKP and r['no'] not in ('К1','К2')]
for no,t,x0,x1 in (('К1',2,100,156),('К2',1,100,156),('К2',1,14,20)): q=dict(RO[(no,t)]); q.update(x=x0,w=x1-x0); NEWR.append(q)
_R=TP.R[:]; TP.R[:]=[r for r in TP.R if r['no'] not in('К1','К2')]+NEWR[-3:]; WS=[w for w in TP.walls() if w['room'] in {r['no'] for r in NEWR}]; TP.R[:]=_R
NOP=[(t_,True,64,154.6,155.8) for t_ in (1,2)]+[(t_,False,15,79.0,80.2) for t_ in (0,1,2)]+[(t_,False,100,60.1,63.9) for t_ in (1,2)]
def clipd(t,c,a,b,hz):                                    # вырезать участки, где стена уже есть у готового помещения
    S=[(a,b)]
    for x0,y0,x1,y1,tt in DETR:
        if tt!=t: continue
        for cc,u,v in (((y0,x0,x1),(y1,x0,x1)) if hz else ((x0,y0,y1),(x1,y0,y1))):
            if abs(cc-c)<.01:
                N=[]
                for p,q in S:
                    if v<=p or u>=q: N.append((p,q)); continue
                    if u>p: N.append((p,u))
                    if v<q: N.append((v,q))
                S=N
    for tt,h_,c_,u,v in NOP:                                # проёмы, добавленные в ред. 13
        if tt==t and h_==hz and abs(c_-c)<.01: S=[r for p,q in S for r in ((p,min(q,u)),(max(p,v),q)) if r[1]-r[0]>.01]
    return S
LN={}
for w in WS:
    x0,y0,x1,y1=w['s']; hz=y0==y1; c=y0 if hz else x0; a,b=sorted((x0,x1) if hz else (y0,y1)); LN.setdefault((w['tier'],hz,round(c,3),round(w['z'][0],2),round(w['z'][1],2),next((r['tier'] for r in NEWR if r['no']==w['room'] and (r['tier']==w['tier'] or r['tier']==0)),w['tier'])),[]).append((a,b))
OPN=[(o['tier'],o['seg'],o['typ'],o['h']) for o in TP.O]+[(t_,(154.6,64,155.8,64),'door',2.2) for t_ in (1,2)]+[(t_,(15,79,15,80.2),'door',2.2) for t_ in (0,1,2)]
def flo(no,t): return ('floorc','concrete') if t==0 and no[0] in 'ст08вВ' or no in('0.6','0.7','0.2') else ('epoxy','cream') if t==0 else ('terrazzo','cream') if no[0]=='К' or no[:2]=='с1' else ('carpet','cream')
nw=0
for (t,hz,c,z0,z1,ty),L in LN.items():
    L.sort(); M=[]
    for a,b in L:
        if M and a<=M[-1][1]+1e-6: M[-1][1]=max(M[-1][1],b)
        else: M.append([a,b])
    G=f'n{t}w'
    for a,b in M:
        for p,q in clipd(t,c,a,b,hz):
            # угол закрыть на полтолщины, если рядом нет проёма
            fr=lambda v,s: 0 if any(oo[0]==t and ((abs(oo[1][1]-c)<.01 and abs(oo[1][3]-c)<.01 and min(abs(oo[1][0]-v),abs(oo[1][2]-v))<.02) if hz else (abs(oo[1][0]-c)<.01 and abs(oo[1][2]-c)<.01 and min(abs(oo[1][1]-v),abs(oo[1][3]-v))<.02)) for oo in OPN) else .148
            if t==2 and not hz and abs(c-156)<.01 and p<63.9 and q>60.1: continue       # здесь коридор идёт дальше (fond14.py)
            p_,q_=p-(fr(p,0) if z1-z0>2.8 else 0),q+(fr(q,0) if z1-z0>2.8 else 0); G=f'n{t}_{int((p+q)/2//24) if hz else int(c//24)}_{int(c//16) if hz else int((p+q)/2//16)}'
            m='concrete' if ty==0 else 'cream'; box(*((p_,c-.15,z0,q_,c+.15,z1) if hz else (c-.15,p_,z0,c+.15,q_,z1)),m,solid=True); nw+=1
print('новых стен',nw)
AREAS+=[[r['x'],r['y'],r['z0'],r['x']+r['w'],r['y']+r['h'],r['no']+' — '+r['name']] for r in NEWR if r['kind'] in('room','corr','pass','conn')]
RM12={'7.9':'parquet','7.10':'parquet','7.11':'terrazzo','7.17':'parquet','7.5':'parquet','7.6':'parquet','7.12':'terrazzo','7.14':'terrazzo','7.15':'terrazzo','7.16':'terrazzo','6.3':'parquet'}      # комнаты в новой отделке (rooms12.py)
for r in NEWR:                                            # полы, потолки, свет
    if r['kind'] in('stair','shaft'): continue
    t=r['tier']; x0,y0,x1,y1=r['x'],r['y'],r['x']+r['w'],r['y']+r['h']; z=r['z0']; H=r['hgt']; f_,_w=flo(r['no'],t); f_=RM12.get(r['no'],f_); G='q'+r['no']+('' if r['no'] not in('с13','К2') else str(t)+str(int(x0)))
    box(x0,y0,z-.3,x1,y1,z-.012,'concrete',solid=True); box(x0,y0,z-.012,x1,y1,z,f_,solid=True); [box(*q[:2],z+H,*q[2:],z+H+.3,'concrete',solid=True) for q in (((x0-.15,y0-.15,150.2,y1+.15),(151.6,y0-.15,x1+.15,y1+.15),(150.2,y0-.15,151.6,61.35),(150.2,62.65,151.6,y1+.15)) if r['no']=='К2' and x0==100 else ((x0-.15,y0-.15,x1+.15,y1+.15),))]
    if r['no'][0]=='Д': continue
    dx,dy=((6,5) if t==0 else (5,4.6)); hh=min(H,4.6); nx_=max(1,round(r['w']/dx)); ny_=max(1,round(r['h']/dy))
    if t: box(x0,y0,z+hh-(.07 if r['no'] in RM12 else .05),x1,y1,z+hh,'plaster' if r['no'] in RM12 else 'acoustic') if r['kind']=='room' else None
    for i in range(nx_):
        for j in range(ny_):
            x,y=x0+(i+.5)*r['w']/nx_,y0+(j+.5)*r['h']/ny_
            if r['no']=='0.2': y=31.95; hh=2.92 if x>136 else H       # между воздуховодами
            if r['no']=='9.2' and abs(y-21)<9: x+=.0
            if r['no'] in('К1','К2'): lampop(x,y,z+hh-.02,.26,1.4,7,sh=False)
            elif r['no'] in RM12: lampop(x,y,z+3.43,.28,1.45,7,sh=False)
            elif t==0 or r['kind']!='room': lamptube(x,y,z+hh-(0 if hh==H else 0),1.4,'x' if r['w']>=r['h'] else 'y',1.5 if r['w']*r['h']>60 else 1.0,7.5,'neutral',False)
            else: lampdisc(x,y,z+hh-.05,.38,1.1,6.5,sh=False)
            if hh<H: [rod((x+s_*.5,y,z+hh),(x+s_*.5,y,z+H),.008,'galv',6) for s_ in (-1,1)]
G='g01'; box(-46,55.70,3.4,198,55.85,6.0,'concrete',solid=True); [box(a,64.0,3.4,b,64.15,4.9,'concrete',solid=True) for a,b in ((-46,30),(36,75.8),(88.2,104),(110,149.8),(154.2,198))]
# ---------- двери
TXT={r['no']:r['no']+' '+r['name'] for r in TP.R}; EX=[(d['p'][0],d['p'][1],d['p'][2]) for d in DOORS]; ND=0; DTEST=[]
for d in TP.DOORS:
    A={d['a'],d['b']}
    if A&SKP or d['ty'] in('Л0','В1') or A<=DET and d['n'] not in () and not A&{'с13','К1'}: continue
    a,b,c_,e_=d['seg']; hz=b==e_; mx,my=(a+c_)/2,(b+e_)/2; z=d['tier']*6.0
    if any(abs(q[2]-z)<.3 and math.hypot(q[0]-mx,q[1]-my)<1.9 for q in EX) or (d['tier'],round(mx),round(my)) in((0,-46,60),(0,59,56),(0,137,56),(1,103,60),(1,64,60),(2,57,60)): continue
    if A&{'К1','К2'} and not (A&{r['no'] for r in NEWR}-{'К1','К2'}): continue
    p,q=(min(a,c_),max(a,c_)) if hz else (min(b,e_),max(b,e_)); c=b if hz else a; h=d['h']
    if hz and c==56 and z==0: c=55.85; h=min(h,2.35)
    kind='armor' if d['ty'] in('П1','Б1') else 'wood' if d['ty']=='К1' and z>0 else 'steel'; oth=[x for x in (d['b'],d['a']) if x not in('0.1','0.2','0.6','0.7','К1','К2','—')]; txt=TXT.get(oth[0] if oth else d['b'],''); ax='x' if hz else 'y'; G='dr'; G=f'n{d["tier"]}f_{int(mx//24)}'
    kind='oak' if kind=='wood' and z==12 else kind; frame(ax,c,p,q,z,z+h,{'wood':'walnut','oak':'oak'}.get(kind,'steelpaint')); sw=1
    if q-p>1.65: m=(p+q)/2; door(f'n{d["n"]}a',ax,c,p,m,z,h,kind,sw,'a',txt=txt,dbl=True); door(f'n{d["n"]}b',ax,c,m,q,z,h,kind,sw,'b',txt=txt,dbl=True)
    else: door(f'n{d["n"]}',ax,c,p,q,z,h,kind,sw,'a',txt=txt)
    DTEST.append([d['n'],2 if q-p>1.65 else 1,(p+q)/2 if hz else c,c if hz else (p+q)/2,z,1 if hz else 0,f"{d['a']}–{d['b']}"]); ND+=1; o0=oth[0] if oth else None
    if o0 and (o0[0] in '0123456789ДЛ' or o0[0]=='т'):
        nm=(('8.'+o0[1]) if o0[0]=='т' and o0[1:3]!='11' else '11' if o0[0]=='т' else o0); r=next((r for r in TP.R if r['no']==nm),None)
        if r:
            side=-1 if hz and r['y']+r['h']/2>c else 1; zz=z+1.55
            if hz: sign(q+.42,c+side*.17+(.05 if False else 0),zz,.52,.3,0 if side<0 else 180,'q'+nm)
            else: side=-1 if r['x']+r['w']/2>c else 1; sign(c+side*.17,q+.42,zz,.52,.3,270 if side<0 else 90,'q'+nm)
print('новых дверей',ND)
# ---------- лестницы до поверхности: те же марши, что в Л1
STAIRS=[]; ZC=108.0
def shaft(no,x0,yf,d,first,lv):                           # yf — передняя стена с дверями, d — куда уходит марш (+1 на север)
    r=next(r for r in TP.R if r['no']==no); n=int(round(TP.STAIR[no]['rise']/3)) if no!='Л1' else int(ZC/3); top=n*3.0; X0,X1=x0+.15,x0+3.85; Y=lambda v: yf+d*v; tr,ri=.28,1.5/9; ya,yb=1.88,1.88+8*.28; ye=5.85
    def bb(a,u,z0,b_,v,z1,m,s=False): box(a,min(Y(u),Y(v)),z0,b_,max(Y(u),Y(v)),z1,m,solid=s)
    global G
    for k in range(first,n+1):
        G=f'st{no}_{k//4}'; z=k*3.0
        if k>first or no=='Л1': bb(X0,.15,z-.2,X1,ya,z,'concrete',True)
        else: bb(X0,-.15,z-.4,X1,ye+.3,z,'concrete',True)
        if k==n: break
        bb(X0,yb,z+1.3,X1,ye,z+1.5,'concrete',True)
        for fl,(xa,xb) in enumerate(((X0,X0+1.7),(X1-1.7,X1))):
            zz0=z+fl*1.5
            for j in range(8): u=ya+j*tr if fl==0 else yb-(j+1)*tr; zz=zz0+(j+1)*ri; bb(xa,u,zz-ri-.02,xb,u+tr,zz,'concrete'); bb(xa,u-.0 if fl==0 else u+tr-.03,zz,xb,u+.03 if fl==0 else u+tr,zz+.003,'yellow')
            a,b_=(ya,yb) if fl==0 else (yb,ya); RAMPS.append([xa,Y(a),zz0,xb,Y(b_),zz0+1.5]); P=[(xa,Y(a),zz0-.16),(xb,Y(a),zz0-.16),(xb,Y(b_),zz0+1.3),(xa,Y(b_),zz0+1.3)]; poly(P,'concrete'); poly(P[::-1],'concrete')
            for xs in (xa,xb): Q=[(xs,Y(a),zz0-.16),(xs,Y(b_),zz0+1.3),(xs,Y(b_),zz0+1.5),(xs,Y(a),zz0+.02)]; poly(Q,'concrete'); poly(Q[::-1],'concrete')
            xr=xb-.06 if fl==0 else xa+.06; rod((xr,Y(a),zz0+1.02),(xr,Y(b_),zz0+2.48),.024,'steel',8); rod((xr,Y(a),zz0+.52),(xr,Y(b_),zz0+1.98),.012,'steel',6); [rod((xr,Y(a+(b_-a)*q/3),zz0+1.5*q/3),(xr,Y(a+(b_-a)*q/3),zz0+1.0+1.48*q/3),.012,'steel',6) for q in range(4)]
        for u,zz in ((yb-.02,z+1.5),(ya+.02,z+3.0)): rod((X0+1.64,Y(u),zz+1.0),(X1-1.64,Y(u),zz+1.0),.024,'steel',8)
        cyl_=None; lamptube(x0+2,Y(ye-.10),z+3.75 if k<n-1 else z+3.7,1.1,'x',1.1,6.5,'cool',False)
    te=top+2.9 if no!='Л1' else top-.012
    for a in np.arange(lv,te,15.0):                    # стены ствола выше ярусов
        b_=min(a+15,te); G=f'st{no}_{int(a//12)}'
        for xx in (x0,x0+4):
            if no=='Л7' and xx==x0 and a-.01<=12<b_: wall('y',xx,min(Y(-.15),Y(6.15)),max(Y(-.15),Y(6.15)),a,b_,'concrete','concrete',[(50.3,51.6,14.2,12.0)]); continue
            bb(xx-.15,-.15,a,xx+.15,6.15,b_,'concrete',True)
        bb(x0,5.85,a,x0+4,6.15,b_,'concrete',True); bb(x0,-.15,a,x0+4,.15,min(b_,top-.2),'concrete',True) if a<top-.2 else None
    y0,y1=sorted((Y(0),Y(6))); STAIRS.append([x0,y0,x0+4,y1,top,no,yf,d]); [sign(x0+2,Y(.17),k*3.0+1.7,.7,.42,180 if d>0 else 0,'mark_%d'%(n*3-k*3)) for k in range(first+(0 if first else 7),n,4) if k*3>lv]
    if no!='Л1': AREAS.append([x0,y0,0,x0+4,y1,no+' — '+r['name']+f', подъём {n*3} м'])
for r in TP.R:
    if r['kind']=='stair' and r['no'] not in('Л1','Л4','Л5'): d=1 if r['no'] in('Л2','Л3','Л4','Л5','Л7') else -1; shaft(r['no'],r['x'],r['y'] if d>0 else r['y']+6,d,0,r['hgt'])
shaft('Л1',76.0,64.0,1,5,18.2)
shaft('Л4',188.0,90.0,-1,4,15.5)
# ---------- оборудование новых помещений
def cab(x0,y0,x1,y1,z,h,m='consgrey',led='glow_green',st=.8):    # ряд шкафов
    box(x0,y0,z+.08,x1,y1,z+h,m,.01); box(x0+.04,y0+.04,z,x1-.04,y1-.04,z+.08,'black'); COLS.append([x0,y0,z,x1,y1,z+h]); lx=x1-x0>y1-y0; n=max(1,int(((x1-x0) if lx else (y1-y0))/st))
    for i in range(n):
        for s_ in (0,1):
            u=(x0 if lx else y0)+(i+.5)*((x1-x0) if lx else (y1-y0))/n
            if lx: y=(y0-.004,y1+.004)[s_]; box(u-st*.42,min(y,y0),z+.2,u+st*.42,max(y,y1) if s_ else y0+.01,z+h-.15,'darksteel') if h>1.4 else None; box(u-.05,y-.006,z+h-.12,u+.05,y+.006,z+h-.09,led)
            else: x=(x0-.004,x1+.004)[s_]; box(x-.004,u-st*.42,z+.2,x+.004,u+st*.42,z+h-.15,'darksteel') if h>1.4 else None; box(x-.006,u-.05,z+h-.12,x+.006,u+.05,z+h-.09,led)
for e in TP.EQ:
    r=next((r for r in NEWR if r['tier']==e['tier'] and r['kind']=='room' and r['x']-.01<=e['x']<r['x']+r['w'] and r['y']-.01<=e['y']<r['y']+r['h']),None)
    if not r or r['no'] in RM12 and r['no'] not in('7.5','7.6','7.12','7.14','7.15','7.16','6.3') or e['pos'] is None or r['no'] in FURN and not(r['no']=='7.9' and e['pos']==22) or r['no']=='11': continue
    G='q'+r['no']; z=r['z0']; x0,y0,x1,y1=e['x'],e['y'],e['x']+e['w'],e['y']+e['h']; p=e['pos']; h=e['hgt']
    if p==8:                                              # дизель-генератор: рама, двигатель, генератор, радиатор, выхлоп
        cx=(x0+x1)/2; box(x0,y0,z,x1,y1,z+.35,'darksteel',.02); box(x0+.35,y0+2.6,z+.35,x1-.35,y0+6.3,z+1.9,'yellow',.05); box(x0+.2,y0+.2,z+.35,x1-.2,y0+2.2,z+2.5,'consgrey',.03); [box(x0+.3,y0+.14,z+.5+k*.16,x1-.3,y0+.2,z+.58+k*.16,'darksteel') for k in range(12)]; cyl(cx,y0+6.4,z+1.15,.62,1.9,'steelpaint',30,'Y',bev=.03)
        for k in range(8): [cyl(cx+s_*.42,y0+2.95+k*.42,z+1.9,.13,.28,'steelpaint',14) for s_ in (-1,1)]
        tube([(cx,y0+4.2,z+2.2),(cx,y0+4.2,z+4.0),(cx,51.6,z+4.0),(cx,51.6,z+7.8)],.17,'alu',16); COLS.append([x0,y0,z,x1,y1,z+2.4]); cab(x0+.3,y1+.1 if y1+.6<51.8 else y0-.5,x1-.3,y1+.5 if y1+.6<51.8 else y0-.1,z,1.7)
    elif p==9:
        box(x0,y0,z,x1,y1,z+.15,'darksteel'); [cyl(x0+.55+k*(x1-x0-1.1)/2,(y0+y1)/2,z+.3,.42,1.5,'red' if k==1 else 'pipered',28,bev=.02) for k in range(3)]; box(x0+.1,(y0+y1)/2-.18,z+.15,x1-.1,(y0+y1)/2+.18,z+.32,'steelpaint'); box(x0+.1,(y0+y1)/2-.18,z+1.8,x1-.1,(y0+y1)/2+.18,z+2.1,'steelpaint'); [rod((u,v,z),(u,v,z+1.1),.025,'yellow',8) for u in (x0,x1) for v in (y0,y1)]; [rod((x0,v,z+q_),(x1,v,z+q_),.02,'yellow',8) for v in (y0,y1) for q_ in (.55,1.1)]; [rod((u,y0,z+q_),(u,y1,z+q_),.02,'yellow',8) for u in (x0,x1) for q_ in (.55,1.1)]; COLS.append([x0,y0,z,x1,y1,z+2.1])
    elif p in(11,):
        cx=(x0+x1)/2; cyl(cx,y0,z+1.45,1.2,y1-y0,'steelpaint',40,'Y',bev=.12); [box(x0+.2,v-.12,z,x1-.2,v+.12,z+.8,'concrete',.02) for v in (y0+.9,y1-.9)]; [cyl(cx,v,z+1.45,1.215,.06,'pipered',40,'Y') for v in (y0+.9,y1-.96)]; cyl(cx,(y0+y1)/2,z+2.6,.2,.3,'darksteel',20); COLS.append([x0,y0,z,x1,y1,z+2.6])
    elif p==39: box(x0-.15,y0-.15,z,x1+.15,y1+.15,z+.3,'concrete',.02); cyl(x0+.1,(y0+y1)/2,z+.9,.5,x1-x0-.2,'steelpaint',28,'X',bev=.05); COLS.append([x0,y0,z,x1,y1,z+1.4])
    elif p==12: box(x0,y0,z,x1,y1,z+.25,'darksteel',.02); [cyl((x0+x1)/2+s_*(x1-x0)*.24,y0+.6,z+1.25,.85,y1-y0-1.2,'pipeblue' if s_<0 else 'alu',36,'Y',bev=.08) for s_ in (-1,1)]; box((x0+x1)/2-.7,y0+3,z+2.1,(x0+x1)/2+.7,y0+6,z+3.0,'consgrey',.04); COLS.append([x0,y0,z,x1,y1,z+2.6])
    elif p==13: pass
    elif p==1300: box(x0,y0,z+.2,x1,y1,z+h,'galv',.02); [box(x0-.01,y0+1+k*2.4,z+.5,x0,y0+2.8+k*2.4,z+h-.4,'darksteel') for k in range(4)]; cyl((x0+x1)/2,(y0+y1)/2,z+h,.8,1.6,'alu',36); COLS.append([x0,y0,z,x1,y1,z+h])
    elif p==14:
        for q_ in (.1,.75,1.4,2.05): box(x0,y0,z+q_,x1,y1,z+q_+.05,'steelpaint'); [box(x0+.1,y0+.3+k*1.1,z+q_+.05,x1-.1,y0+1.1+k*1.1,z+q_+.42,('consgrey','walnut','steelpaint')[k%3],.01) for k in range(int((y1-y0-.4)/1.1))]
        [box(u-.03,v-.03,z,u+.03,v+.03,z+2.5,'yellow') for u in (x0,x1) for v in np.linspace(y0,y1,5)]; COLS.append([x0,y0,z,x1,y1,z+2.5])
    elif p==10: cab(x0,y0,x1,y1,z,h)
    elif p in(6,7,26,38): cab(x0,y0,x1,y1,z,h,'darksteel' if p!=38 else 'consgrey')
    elif p==41: cx=(x0+x1)/2; [box(u-.02,y0,z+.15,u+.02,y1,z+2.0,'cream',solid=True) for u in (x0,x1)]; cyl(cx,(y0+y1)/2,z,.19,.42,'creamtop',24,bev=.03)
    elif p in(18,15,27,36): box(x0,y0,z+.70,x1,y1,z+.76,'walnut',.01); [box(u-.03,y0+.05,z,u+.03,y1-.05,z+.7,'darksteel') for u in (x0+.1,x1-.1)]; COLS.append([x0,y0,z,x1,y1,z+.8]); ochair((x0+x1)/2,y0-.55,z,180)
    elif p in(22,25): box(x0,y0,z+.70,x1,y1,z+.76,'walnut',.01); box(x0+.4,(y0+y1)/2-.2,z,x1-.4,(y0+y1)/2+.2,z+.7,'darksteel',.01); COLS.append([x0,y0,z,x1,y1,z+.8]); [ochair(u,v,z,a) for u in np.arange(x0+.6,x1-.3,.95) for v,a in ((y0-.5,180),(y1+.5,0))]
    elif p==37: box(x0,y0,z,x1,y1,z+h,'walnut',.01); COLS.append([x0,y0,z,x1,y1,z+h])
    elif p==40: [box(x0,y0,z+q_,x1,y1,z+q_+.12,'carpet',.02) for q_ in (.4,1.35)]; [box(u-.04,v-.04,z,u+.04,v+.04,z+1.8,'steelpaint') for u in np.linspace(x0,x1,5) for v in (y0,y1)]; COLS.append([x0,y0,z,x1,y1,z+1.8])
    else: box(x0,y0,z,x1,y1,z+h,'consgrey',.02); COLS.append([x0,y0,z,x1,y1,z+h])
# поддоны у топлива, кровати медпункта, кабельный этаж
for n_ in ('8.4','8.8'):
    r=RO[(n_,0)]; G='q'+n_; [box(r['x']+.15,v-.1,0,r['x']+r['w']-.15,v+.1,.02,'yellow') for v in (r['y']+.6,r['y']+r['h']-.6)]
r=RO[('5.3',0)]; G='q5.3'
for y in (39.5,44,48.5,53): tray((21,y),(55,y),3.2,.6); tray((21,y),(55,y),2.6,.6)
for x in (26,34,42,50): tray((x,36),(x,55),3.7,.5)
exec(open('furn9.py').read())
exec(open('rooms12.py').read())
exec(open('furn9d.py').read())
# ---------- дочерние комплексы: комнаты по листу 3
L_=[(0,0,13,7),(0,7,13,8),(0,15,13,9),(0,24,13,10),(0,34,13,8),(0,42,13,12)]; R_=[(17,0,13,7),(17,9.2,13,11.6),(17,23,13,7),(17,30,13,5),(17,35,13,6),(17,41,13,7),(17,48,13,6)]; NM=['Охрана, приём','Гардероб, санузлы','Закупки и доставка','Инженеры: проверка качества','Видеосвязь с заводами','Архив образцов','Переговорная','Юристы, договоры','Бухгалтерия','Серверная','Кухня, отдых','Приёмная','Кабинет директора']
for no in ():
    r=RO[(no,0)]; mir=no=='Д2'; X=lambda v: r['x']+(30-v if mir else v); Y0_=r['y']; G='q'+no; H=3.4; box(r['x']+.15,Y0_+.15,H,r['x']+29.85,Y0_+53.85,H+.05,'acoustic',solid=True)
    for side,LL,cxw in ((0,L_,13),(1,R_,17)):
        hol=[(y+h_/2-.55,y+h_/2+.55) for x,y,w,h_ in LL]; ops=[(Y0_+a,Y0_+b,2.1) for a,b in hol]
        if side: ops+=[(Y0_+a+.0,Y0_+b-.0,2.6) for a,b in ((7.15,9.05),(20.95,22.85))]
        wall('y',X(cxw),Y0_,Y0_+54,0,H,'cream','cream',sorted(ops),t=.16)
        ed=sorted({y for x,y,w,h_ in LL}|{y+h_ for x,y,w,h_ in LL})
        for y in ed:
            if 0<y<54: a,b=sorted((X(0 if not side else 17),X(13 if not side else 30))); wall('x',Y0_+y,a,b,0,H,'cream','cream',t=.16)
        for i,(x,y,w,h_) in enumerate(LL):
            k=i+(6 if side else 0); cx,cy=X(x+w/2),Y0_+y+h_/2; a,b=hol[i]; frame('y',X(cxw),Y0_+a,Y0_+b,0,2.1,'walnut',t=.2); door(f'{no}_{k}','y',X(cxw),Y0_+a,Y0_+b,0,2.1,'wood',(1 if (side!=0)!=mir else -1),'a',txt=NM[k],off=.05); sign(X(cxw+(.09 if not side else -.09)),Y0_+b+.45,1.55,.52,.3,(90 if (side==0)!=mir else 270),f'dd{k}')
            AREAS.append([min(X(x),X(x+w)),Y0_+y,0,max(X(x),X(x+w)),Y0_+y+h_,f'{no}.{k+1} — {NM[k]}'])
            [lampdisc(cx+u,cy,H,.38,1.15,6.5,sh=False) for u in (-3.2,3.2)]
            q0=min(X(x),X(x+w)); D9(k,no,X,Y0_+y,mir)
    [lamptube(X(15),Y0_+3+q*6,H,1.4,'y',1.3,7.5,'neutral',False) for q in range(9)]
    for y in (8.1,21.9): lamptube(X(23.5),Y0_+y,H,1.2,'x',1.0,6.5,'neutral',False)
SIGNKEYS={**{'q'+r['no']:(r['no'],r['name']) for r in TP.R},**{'qФ.%d'%i:('Ф.%d'%i,t_) for i,t_ in ((1,'Зал совета директоров'),(2,'Председатель совета директоров'),(3,'Приёмная фонда'),(4,'Председатель Научного совета'),(5,'Бухгалтерия и кадры'))},**{'q'+k_:(k_,v_) for k_,v_ in {'В1':'Аварийная вытяжка криозоны: гелий и азот. Не стоять рядом','В1Ф':'190 000 м³/ч: два вентилятора работают, третий запасной','В4':'Забор свежего воздуха','В5':'Выброс вытяжного воздуха','РШ':'Решётка и датчик проникновения. Тревога на пост охраны','ПП':'Комнаты для прессы: П1–П5','П1':'Консультанты по связям','П2':'Комната прессы','П3':'Интервью','П4':'Студия для съёмки','П5':'Встреча с сотрудником','П6':'Лекционный зал','П7':'Кафе','П8':'Санузлы','П9':'Охрана','9.3':'Водная станция','9.4':'Насосная стоков','ПЖ':'ПОЖАРНАЯ ВОДА 40 м³','ПТ':'ПИТЬЕВАЯ ВОДА 22 м³','ПДВ':'Аварийные насосы: вода из скалы','7.14а':'Душевая','Т1':'Шахта труб, восток','Т2':'Шахта труб, запад','с26т':'Проход к шахте Т2','В1':'Вышка, северо-запад','В2':'Вышка, северо-восток','В3':'Вышка, юго-восток','В4':'Вышка, юго-запад','КПП-С':'Научный совет. Вход по приглашению','ЦП':'Центр посетителей. Открыто для всех','3.4':'Газгольдер гелия, 800 м³. Датчик кислорода','ГЗ':'ГЕЛИЙ 800 м³','ПВК':'Противовзрывной клапан. Закрывается сам. Не загораживать','ГК':'Герметический клапан с приводом: дым, газ, пожар, взрыв','ПВ1':'Приток и вытяжка, 35 000 м³/ч','ПВ2':'Приток и вытяжка, 35 000 м³/ч','ПВ3':'Приток и вытяжка, 35 000 м³/ч','ПВ4':'ЗАПАСНАЯ. 35 000 м³/ч','5.4': 'Инструктаж смены перед залом', '5.5': 'Журналы и архив смены', '5.6': 'Комната отдыха операторов', '5.7': 'Синхронный перевод, проектор', 'Ж1': 'Защищённая комната ожидания у Л1', 'Ж2': 'Защищённая комната ожидания у Л2', 'Ж3': 'Защищённая комната ожидания у Л3', 'Ж7': 'Защищённая комната ожидания у Л7'}.items()},**{f'dd{k}':(str(k+1),NM[k]) for k in range(13)}}; json.dump(SIGNKEYS,open('signkeys.json','w'),ensure_ascii=False)
json.dump(STAIRS,open('stairs.json','w')); json.dump(dict(rooms=[[r['x'],r['y'],r['z0'],r['x']+r['w'],r['y']+r['h'],r['z0']+r['hgt']+.4,0] for r in NEWR if r['kind'] in('room','corr') and r['tier']>0]+[[71,34,108,76.1,78,112,0],[80.1,34,108,100,78,112,0],[71,34,108,100,63.9,112,0],[71,70.1,108,100,78,112,0]]),open('paint.json','w'))
json.dump(DTEST,open('godot/dtest.json','w'),ensure_ascii=False)
