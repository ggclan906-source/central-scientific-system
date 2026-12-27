# ================================================================ криозона: сбор гелия, аварийная вытяжка через В1; трубы в залах яруса −3 (25.12)
G='r3'; C_=94.0
# вытяжка: верхний забор (гелий поднимается) и нижний (холодный азот лежит у пола) -> сборный короб -> 3 вентилятора -> шахта В1
box(124.5,89.0,4.7,126.3,95.0,7.1,'galv',.01); [box(x-.02,88.96,4.66,x+.02,95.04,7.14,'galv') for x in (124.5,125.4,126.3)]
for y in (90.05,92.0,93.95): cyl(126.3,y,5.9,.90,2.1,'pipered',48,'X'); [cyl(x,y,5.9,.95,.05,'darksteel',48,'X') for x in (126.32,127.3,128.33)]; box(126.9,y-.32,6.75,127.7,y+.32,7.1,'consgrey',.02); box(127.2,y-.05,6.75,127.3,y+.05,7.0,'black')
box(128.38,89.0,4.7,129.85,95.0,7.1,'galv',.01); box(129.74,89.9,4.6,129.86,94.1,7.2,'darksteel')
for y in (89.0,91.0,93.0,95.0): [box(x-.07,y-.07,0,x+.07,y+.07,4.7,'steelpaint',solid=True) for x in (124.7,128.6)]
for x in (124.7,128.6): box(x-.08,88.95,4.55,x+.08,95.05,4.7,'steelpaint')
sign(124.47,92.0,6.6,2.2,.5,270,'exhaust'); sign(124.47,92.0,5.55,.62,.30,270,'qВ1Ф')
dk('x',94,124.6,91.0,7.55,1.7,1.15,'e',None,step=2.0,band=10); riser(125.4,91.0,1.7,1.6,7.0,8.7)
for k in range(8): x=95.6+k*3.8; box(x-.8,90.35,7.50,x+.8,91.65,7.53,'black'); [box(x-.8,90.35+m*.13,7.47,x+.8,90.39+m*.13,7.52,'galv') for m in range(11)]
[rod((x,y,7.5),(x,y,9.3),.012,'galv',6) for x in range(95,125,4) for y in (90.05,91.95)]
for y in (88.35,95.62): box(124.7,y-.5,.35,125.9,y+.5,6.9,'galv',.01); [box(124.66,y-.54,z,125.94,y+.54,z+.05,'galv') for z in (.35,2.0,3.6,5.2,6.86)]; [box(124.66,y-.42,.5+m*.09,124.70,y+.42,.54+m*.09,'black') for m in range(8)]; col(124.7,y-.5,0,125.9,y+.5,6.9)
G='r31'
dk('x',134.2,155.6,93.0,8.35,1.5,.95,'e',9.6,step=2.0,band=9); [(box(x-.7,92.4,8.30,x+.7,93.6,8.33,'black'),[box(x-.7,92.4+m*.13,8.27,x+.7,92.44+m*.13,8.32,'galv') for m in range(10)]) for x in (138,143.5,149,154.5)]
box(134.4,92.5,.35,135.5,93.5,8.36,'galv',.01); [box(134.36,92.46,z,135.54,93.54,z+.05,'galv') for z in (.35,2.2,4.1,6.0,7.9)]; [box(135.5,92.6,.5+m*.09,135.54,93.4,.54+m*.09,'black') for m in range(8)]; col(134.4,92.5,0,135.5,93.5,8.3)
# ---------- проверка на столкновения: треугольники всего, что уже построено
def _aabb():
    A=[]
    for g,m,s,k,P in PRIM:
        if g.startswith(('DOOR_','sl')): continue
        P=np.asarray(P)
        if k=='t' and len(P)%3==0: T=P.reshape(-1,3,3); A.append(np.c_[T.min(1),T.max(1)])
        else: A.append(np.r_[P.min(0),P.max(0)][None])
    return np.concatenate(A)
BB=_aabb()
def hit(x0,y0,z0,x1,y1,z1,e=.03): return bool(np.any((BB[:,0]<x1-e)&(BB[:,3]>x0+e)&(BB[:,1]<y1-e)&(BB[:,4]>y0+e)&(BB[:,2]<z1-e)&(BB[:,5]>z0+e)))
AZ=[a for a in AREAS if a[2]==0]; REP=[]
def hall(no,gr,sw,sh,ew,eh,ztop,side):                     # приток и вытяжка вдоль длинных стен, отводы к галерее (side: S/N — где 0.1)
    global BB
    a=next(a for a in AZ if a[5].startswith(no+' —')); x0,y0,_,x1,y1,_=a; done=[]; H_=ztop
    for k,w,h,ys in (('s',sw,sh,(0,1)),('e',ew,eh,(1,0))):
        if k=='e' and no in('3','3.1'): continue                 # вытяжка криозоны — только через В1
        best=None
        for wl_ in ys:
            for off in (.55,.8,1.2,1.7,2.3):
                y=(y0+.15+off+w/2) if wl_==0 else (y1-.15-off-w/2)
                for z in np.arange(ztop-h-.25,2.75,-.15):
                    for cx0,cx1 in ((x0+1.2,x1-1.2),(x0+1.2,(x0+x1)/2+2),((x0+x1)/2-2,x1-1.2)):
                        if hit(cx0,y-w/2-.1,z-.1,cx1,y+w/2+.1,z+h+.1): continue
                        yw=y0 if side=='S' else y1; ya,yb=sorted((yw+(.16 if side=='S' else -.16),y))
                        for xs in np.arange(cx0+w/2,cx1-w/2,.8):
                            if yb-ya<w/2 or not hit(xs-w/2-.05,ya,z,xs+w/2+.05,yb-(w/2+.1 if side=='S' else 0),z+h): best=(cx1-cx0,y,z,cx0,cx1,xs,ya,yb,w,h); break
                        if best: break
                    if best: break
                if best: break
            if best: break
        if not best: REP.append((no,k,'нет места')); continue
        L,y,z,cx0,cx1,xs,ya,yb,w,h=best; globals()['G']=gr; dk('x',cx0,cx1,y,z,w,h,k,None,step=1.6,band=9); dk('y',ya,yb,xs,z,w,h,k,None,band=99); n=max(1,int(L/4)); s=1 if y<(y0+y1)/2 else -1
        [grille('x',y+s*w/2,s,cx0+(i+.5)*L/n,z+h/2,min(1.1,L/n-.4),h*.55) for i in range(n)]; [rod((u,v,z),(u,v,z+h+.35),.009,'galv',6) for u in np.arange(cx0+1,cx1,3) for v in (y-w/2-.04,y+w/2+.04)]
        BB=np.r_[BB,[[cx0,y-w/2,z,cx1,y+w/2,z+h],[xs-w/2,ya,z,xs+w/2,yb,z+h]]]; REP.append((no,k,round(z,2),round(L,1)))
for no,gr,sw,sh,ew,eh,zt_,sd in (('1','hall',.7,.4,.7,.4,12.0,'S'),('1.1','r11',.5,.3,.5,.3,5.2,'S'),('3','r3',.9,.6,.9,.6,6.6,'S'),('3.1','r31',.6,.4,.6,.4,8.0,'S'),('3.3','r33',.3,.2,.3,.2,3.6,'S'),('4','q4',.5,.3,.5,.3,5.0,'S'),('4.1','q4.1',.4,.25,.4,.25,5.0,'S'),('5.3','q5.3',.6,.25,.6,.25,4.95,'N'),('10','q10',.6,.35,.6,.35,5.0,'N'),('9.1','q9.1',.9,.5,.9,.5,6.0,'N')):
    hall(no,gr,sw,sh,ew,eh,zt_,sd)
for a in ():
    if a[5].split(' ')[0] in('12.1','12.3','0.9','0.10'): 
        q_={'12.1':'t121'}.get(a[5].split(' ')[0],'q'+a[5].split(' ')[0]); hall(a[5].split(' ')[0],q_,.4,.25,.4,.25,4.2 if a[5][0]=='1' else 3.0,'N' if a[1]<56 else 'S')
print('трубы: '+'; '.join(f'{q[0]}{q[1]} {float(q[2]):.1f} м' if len(q)>3 else f'{q[0]}{q[1]} НЕТ' for q in REP))
# низкие помещения, где труба не проходит: потолочные решётки, трубы за потолком
def cg(x,y,z,k):
    box(x-.32,y-.32,z-.04,x+.32,y+.32,z+.01,'galv',.006); [box(x-.28,y-.28+m*.07,z-.048,x+.28,y-.255+m*.07,z-.038,'black') for m in range(9)]; box(x+.33,y-.05,z-.03,x+.37,y+.05,z,BND[k])
for no,H_ in (('5.3',5.0),('12.1',4.2),('12.3',4.2),('0.9',3.0),('0.10',3.0)):
    a=next((a for a in AZ if a[5].startswith(no+' ')),None)
    if not a: print('нет зоны',no); continue
    x0,y0,_,x1,y1,_=a; G={'5.3':'q5.3','0.9':'q0.9','0.10':'q0.10'}.get(no,'t'+no.replace('.','')[:2]+no[-1]); n=max(1,int((x1-x0)/8))
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; cg(x-1.3,y0+(y1-y0)*.36,H_,'s') if no[0]!='0' else None; cg(x+1.3,y0+(y1-y0)*.66,H_,'e')
