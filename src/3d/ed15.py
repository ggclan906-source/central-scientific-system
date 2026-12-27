import re
b=open('build.py').read()
def S(t,a,c,k=1): assert t.count(a)==k,(t.count(a),a[:110]); return t.replace(a,c)
# --- замена материалов на ярусе −2
b=S(b,"def _add(tmp,mat,solid,grp=None):\n","CL2={'lob6','alc6','k2','g12','c10','c11','c60','c61','c62','g72','g73','r71'}; CLQ={'q7.14','q7.15','q7.16','q6.3'}   # ярус −2: классический стиль\nMP2={'walnut':'oak','cream':'plaster','acoustic':'plaster','carpet':'parquet','chair':'leather'}; MPQ={'walnut':'oak','chair':'leather'}\ndef _add(tmp,mat,solid,grp=None):\n    if G in CL2: mat=MP2.get(mat,mat)\n    elif G in CLQ: mat=MPQ.get(mat,mat)\n")
b=S(b,"def lampdisc(x,y,z,r=.42,e=1.3,rg=6.5,c='warm',sh=True):\n","def lampdisc(x,y,z,r=.42,e=1.3,rg=6.5,c='warm',sh=True):\n    if G in CL2: return lampop(x,y,z,r*.75,e,rg,c,sh)\n")
b=S(b,"    w=b-a-(.07 if dbl else .13); _x=XF[:]","    if kind=='wood' and abs(z-6)<.5: kind='oak'\n    w=b-a-(.07 if dbl else .13); _x=XF[:]")
b=S(b,"def frame(ax,c,a,b,z0,ztop,mat,t=.34,w=.06):\n","def frame(ax,c,a,b,z0,ztop,mat,t=.34,w=.06):\n    if mat=='walnut' and abs(z0-6)<.5: mat='oak'\n")
b=S(b,"lobby(Z2,60,3.0,'terrazzo','cream','walnut'); alcove(Z2,3.0,'carpet','cream','walnut')","lobby(Z2,60,3.0,'terrazzo','plaster',None); alcove(Z2,3.0,'carpetg','oak','brass')")
b=S(b,"(59.4,60.6,Z2+2.15),(27.4,28.6,Z2+2.15)],'terrazzo',solidw='open')","(59.4,60.6,Z2+2.15),(27.4,28.6,Z2+2.15)],'terrazzo',wm='plaster',skirt=None,solidw='open')")
b=S(b,"(82.2,87.8,z+2.8)]+north_ops","(82.2,87.8,z+2.8),(73.8,75.0,z+2.2)]+north_ops")
b=S(b,"k2ops=[(58.9,60.0,Z2+2.15),","k2ops=[(58.9,60.0,Z2+2.15),(61.85,62.95,Z2+2.2),")
b=S(b,"wall('x',60,56,100,Z2,Z2+3.75,'cream','cream',k2ops,skpos='walnut')","wall('x',60,56,100,Z2,Z2+3.75,'cream','plaster',k2ops)")
b,n=re.subn(r"\[box\(p,60\.15,Z2\+\.95,q,60\.18,Z2\+1\.0,'brass',\.003\)[^\n]*\n","\n",b); assert n==1
b=S(b,"[box(p,60.15,Z2,q,60.165,Z2+.1,'walnut') for p,q in ((20.15,20.6),(22.6,53.4),(55.4,56))]; ","")
b=S(b,"wall('x',47.7,61,XL,Z2,Z2+H+.3,'walnut','concrete',skneg='brass')","wall('x',47.7,61,XL,Z2,Z2+H+.3,'walnut','concrete',[(61.85,62.95,Z2+2.2)],skneg='brass')")
i=b.index("# ---------- зал 5\n"); j=b.index("exec(open('rooms10.py').read())"); h=b[i:j]; b=b[:i]+"exec(open('zal15.py').read())\n"+b[j:]
b=S(b,"[20,32,Z2,56,60,'5 — Операционный зал'],[20,32,Z1,56,38,'5.1 — Галерея для посетителей'],[14,32,Z1,20,60,'5.2 — Коридор посетителей']","[24,32,Z2,52,60,'5 — Операционный зал'],[24,32,Z1,52,38,'5.1 — Галерея для посетителей'],[14,32,Z1,24,60,'5.2 — Фойе и коридор посетителей']")
b=S(b,"[56,48,Z2,63.2,60,'7.1","[52,48,Z2,61.6,60,'7.1")
b=S(b,"exec(open('new8.py').read())\n","exec(open('new8.py').read())\nexec(open('zh15.py').read())\n"); b=S(b,"exec(open('doch14.py').read())","exec(open('doch14.py').read())\nexec(open('yar15.py').read())")
open('build.py','w').write(b)
# --- зал 5: ширина 28 м (x 24–52)
k=h.index("# ---------- 5.1 галерея"); z=h[:k]
def R(a,c,n=1):
    global z; z=S(z,a,c,n)
R("box(20,32,Z2-.3,56,60,Z2-.012,'concrete',solid=True); box(20,32,Z2-.012,56,60,Z2,'carpet',solid=True); box(20,32,HT,56,60,HT+.3,'concrete',solid=True); box(20.15,32.15,HT-.05,55.85,59.85,HT,'black')","box(24,32,Z2-.3,52,60,Z2-.012,'concrete',solid=True); box(24,32,Z2-.012,52,60,Z2,'carpet',solid=True); box(24,32,HT,52,60,HT+.3,'concrete',solid=True); box(24.15,32.15,HT-.05,51.85,59.85,HT,'black')")
R("box(20.15+k*1.2,32.15,HT-.45,20.21+k*1.2,59.85,HT-.05,'acoustic') for k in range(30)","box(24.35+k*1.2,32.15,HT-.45,24.41+k*1.2,59.85,HT-.05,'acoustic') for k in range(23)"); R("box(20.15,33+k*3.0,HT-.52,55.85,","box(24.15,33+k*3.0,HT-.52,51.85,")
R("HD=((20.6,22.6),(53.4,55.4)); wall('x',60,20,56,Z2,HT+.3,'cream','cream',","HD=((24.6,26.6),(49.4,51.4)); wall('x',60,24,52,Z2,HT+.3,'cream','plaster',"); R("wall('x',32,20,56,","wall('x',32,24,52,")
R("wall('y',20,32,60,Z2,HT+.3,'cream','cream',[(33.4,35.0,Z1+2.4,Z1)],skpos='walnut'); wall('y',56,32,60,Z2,HT+.3,'cream','cream',[(51.6,57.6,Z2+2.6,Z2+.9)],skneg='walnut')",
  "wall('y',24,32,60,Z2,HT+.3,'plaster','cream',[(33.4,35.0,Z1+2.4,Z1),(54.0,55.2,Z2+2.2)],skpos='walnut'); wall('y',52,32,60,Z2,HT+.3,'cream','plaster',[(34.0,35.2,Z1+2.2,Z1),(46.75,47.85,Z2+.45+2.15,Z2+.45),(51.6,57.6,Z2+2.6,Z2+.9)],skneg='walnut')")
R("sign(m_+(1.45 if k==0 else -1.45)","sign(m_+(1.5 if k==0 else -1.5)")
R("((20.15,1),(55.85,-1))","((24.15,1),(51.85,-1))")
R("((32.2,59.8,Z2+.1,Z2+3.2),) if s_>0 else ((32.2,51.4,Z2+.1,Z2+3.2),","((32.2,53.9,Z2+.1,Z2+3.2),(55.3,59.8,Z2+.1,Z2+3.2),(53.9,55.3,Z2+2.28,Z2+3.2)) if s_>0 else ((32.2,46.65,Z2+.1,Z2+3.2),(47.95,51.4,Z2+.1,Z2+3.2),(46.65,47.95,Z2+2.68,Z2+3.2),")
R("if s_>0 and 32<32.4+k*3.05<36 and q in(1,2): continue","if 32<32.4+k*3.05<36 and q in(1,2): continue")
R("box(55.99,51.6,Z2+.9,56.01,","box(51.99,51.6,Z2+.9,52.01,"); R("box(55.82,y-.03,Z2+.88,56.18,","box(51.82,y-.03,Z2+.88,52.18,"); R("box(55.80,51.6,z_,56.20,","box(51.80,51.6,z_,52.20,")
R("x0,y0,x1,y1,z_=st_['x0'],st_['y0'],st_['x1'],st_['y1'],Z2+st_['z']","x0,y0,x1,y1,z_=[(24 if v==20 else 52 if v==56 else v+4 if v<30 else v-4) if q in(0,2) else v for q,v in enumerate((st_['x0'],st_['y0'],st_['x1'],st_['y1'],Z2+st_['z']))]")
R("[box(23.3+k*1.5,y1+.012,z_-.30,24.0+k*1.5,y1+.018,z_-.27,'glow_warm') for k in range(20)]","[box(27.3+k*1.5,y1+.012,z_-.30,28.0+k*1.5,y1+.018,z_-.27,'glow_warm') for k in range(14)]")
R("((21.0,23.0),(53.0,55.0))","((25.0,27.0),(49.0,51.0))"); R("((23.2,52.8),)","((27.2,48.8),)"); R("[rod((23.2+k*2.96,ya_,z_),(23.2+k*2.96,ya_,z_+.86),.016,'brass',10) for k in range(11)]; COLS.append([23.15,ya_-.05,z_,52.85,","[rod((27.2+k*2.7,ya_,z_),(27.2+k*2.7,ya_,z_+.86),.016,'brass',10) for k in range(9)]; COLS.append([27.15,ya_-.05,z_,48.85,"); R("(20.22,55.78)","(24.22,51.78)")
R("rod((xr_,y1-.3,z_+.9),(xr_,y1+1.0,z_+.45),.02,'brass',12)","rod((xr_,y1-.3,z_+.9),(xr_,y1+1.0,z_+.45),.02,'brass',12) if not(xr_>40 and i==1) else None")
R("enumerate((17,16,15,13))","enumerate((13,12,11,10))"); z=re.sub(r"box\(36\.4,38\.6,Z2[^\n]*\n","",z)
R("box(23.6,59.35,Z2+.75,52.4,59.80,Z2+8.75,'black',.03,solid=True); [box(23.55,59.30,z_,52.45,59.36,z_+.10,'darksteel',.01) for z_ in (Z2+.72,Z2+8.66)]; [box(x-.05,59.30,Z2+.75,x+.05,59.36,Z2+8.7,'darksteel') for x in (23.6,31.75,44.25,52.4)]","box(27.2,59.35,Z2+.75,48.8,59.80,Z2+7.25,'black',.03,solid=True); [box(27.15,59.30,z_,48.85,59.36,z_+.10,'darksteel',.01) for z_ in (Z2+.72,Z2+7.16)]; [box(x-.05,59.30,Z2+.75,x+.05,59.36,Z2+7.2,'darksteel') for x in (27.2,33.3,42.7,48.8)]")
R("((27.7,7.9,'wallA'),(38,12.3,'wallB'),(48.3,7.9,'wallC')): sign(x,59.34,Z2+4.72,w_,7.6,0,k_,.95)","((30.25,5.95,'wallA'),(38,9.25,'wallB'),(45.75,5.95,'wallC')): sign(x,59.34,Z2+4.0,w_,5.72,0,k_,.95)")
R("box(23.6,59.4,Z2,52.4,59.8,","box(27.2,59.4,Z2,48.8,59.8,"); R("Z2+9.05,47.4,59.84,Z2+10.05","Z2+7.65,47.4,59.84,Z2+8.65"); R("Z2+9.62","Z2+8.22"); R("Z2+9.22","Z2+7.82")
R("for x in (28.5,38,47.5)","for x in (30.5,38,45.5)"); R("(24.5,31.2,38,44.8,51.5)","(27.0,32.5,38,43.5,49.0)"); R("in ((31.2,46.4),(44.8,46.4))","in ((32.5,46.4),(43.5,46.4))"); R("for x in (24,31,38,45,52)","for x in (27,32.5,38,43.5,49)"); R("((21,-150),(55,150))","((25,-150),(51,150))"); R("for x in (21.5,54.5): plant(x,33.0","for x in (25.2,50.8): plant(x,33.0")
z=z.replace("sign(38,32.18,Z2+3.85,.01,.01,180,'clock') if False else None; ","")
z+='''# ---------- 5.1 галерея для посетителей: балкон за стеклом
G='g51'; box(24,32,Z1-.3,52,38.06,Z1-.012,'concrete',solid=True); box(24,32,Z1-.012,52,38.0,Z1,'parquet',solid=True); box(24,37.9,Z1-.55,52,38.08,Z1+.10,'oak',.01,solid=True)
box(24.15,37.98,Z1+.1,51.85,38.0,HT-.05,'glass',solid=True); [box(24.15+k*2.77-.025,37.94,Z1+.1,24.15+k*2.77+.025,38.05,HT-.05,'darksteel') for k in range(11)]; box(24.15,37.92,Z1+2.6,51.85,38.06,Z1+2.66,'darksteel'); rod((24.3,37.72,Z1+1.0),(51.7,37.72,Z1+1.0),.024,'brass',12); [rod((24.6+k*2.42,37.72,Z1),(24.6+k*2.42,37.72,Z1+1.0),.014,'brass',8) for k in range(12)]; COLS.append([24.15,37.65,Z1,51.85,37.95,Z1+1.1])
for k in range(5):
    x=27.8+k*5.1; [seat(x+u,35.3,180,'leather',Z1) for u in (-.85,0,.85)]
for x in (30.5,38,45.5): sign(x,32.18,Z1+1.95,3.0,1.7,180,('ops_info','info2','vis1')[int((x-30)//7.4)],.25); box(x-1.55,32.15,Z1+1.05,x+1.55,32.17,Z1+2.85,'oak',.004)
[lampop(x,34.6,Z1+3.4,.28,.9,6.5,'warm',k%2==0) for k,x in enumerate((26.4,31,35.6,40.4,45,49.6))]; [rod((x,34.6,Z1+3.4),(x,34.6,HT-.05),.012,'gold',6) for x in (26.4,31,35.6,40.4,45,49.6)]; voprpanel(48.6,32.16,Z1,180); exitsign(24.18,34.2,Z1+2.62,90); exitsign(51.82,34.6,Z1+2.42,270)
frame('y',24,33.4,35.0,Z1,Z1+2.4,'oak'); [door(f'g51{h_}','y',24,p,q_,Z1,2.4,'oak',-1,h_,txt='5.1 Галерея для посетителей',dbl=True) for p,q_,h_ in ((33.4,34.2,'a'),(34.2,35.0,'b'))]; sign(23.83,35.7,Z1+1.5,.34,.2,270,'r51')
frame('y',52,34.0,35.2,Z1,Z1+2.2,'steelpaint'); door('g51e','y',52,34.0,35.2,Z1,2.2,'steel',1,'a',txt='с20 Второй выход галереи')
# ---------- 5.2 фойе и коридор посетителей, 10 м
G='g52'; box(14,32,Z1-.3,24,60.15,Z1-.012,'concrete',solid=True); box(14,32,Z1-.012,24,60.15,Z1,'terrazzo',solid=True); ceil_pl(14,32,24,60.15,Z1+3.4)
wall('y',14,32,60,Z1,Z1+3.7,'concrete','plaster'); wall('x',32,14,24,Z1,Z1+3.7,'concrete','plaster'); wall('x',60,14,24,Z1,Z1+3.9,'plaster','plaster',[(14.6,23.4,Z1+2.7)])
for y,k_ in ((38,'info1'),(44,'ops_info'),(50,'vis2'),(56,'info2')): sign(14.20,y,Z1+2.0,3.0,1.68,90,k_,.25); box(14.17,y-1.55,Z1+1.1,14.19,y+1.55,Z1+2.9,'oak',.004)
_z=Z2; Z2=Z1; [showcase(x,y,k%2) for k,(x,y) in enumerate(((17.0,43.2),(21.0,46.8),(17.0,50.4),(21.0,54.0)))]; Z2=_z
[lampop(x,y,Z1+3.4,.28,1.2,7,'warm',False) for x in (16.6,21.4) for y in (35,39.5,44,48.5,53,57.3)]
# ---------- 7.1 операторские (шире прежнего) и проход с18
G='r71'; H=3.45; shell(52,48,61.6,60,Z2,H,'carpet'); wall('x',48,52,61.6,Z2,Z2+H+.3,'concrete','plaster',[(54.0,55.2,Z2+2.15)]); wall('x',60,52,56,Z2,Z2+3.75,'cream','plaster'); wall('y',61.6,47.85,60,Z2,Z2+H+.3,'plaster','plaster',[(51.5,52.6,Z2+2.15)]); exitsign(59.45,59.80,Z2+2.42,0)
for i,(x,y) in enumerate(((54.4,51.6),(54.4,54.2),(54.4,56.8),(57.4,51.9),(57.4,54.4),(57.4,56.9))): desk(x,y,Z2,-90,3); ochair(x+.85,y,Z2,-90); box(x-.28,y-.42,Z2+1.30,x-.25,y+.42,Z2+1.46,'black',.004) ; sign(x-.245,y,Z2+1.38,.80,.13,90,f'pos{(4,5,6,7,1,8)[i]}',.8); [rod((x-.265,y+u,Z2+.76),(x-.265,y+u,Z2+1.30),.008,'darksteel',6) for u in (-.36,.36)]
sign(58.0,48.18,Z2+1.95,3.0,1.64,180,'board2',.15); box(56.45,48.15,Z2+1.09,59.55,48.17,Z2+2.8,'steel',.004); voprpanel(57.6,59.845,Z2,0); [lampdisc(x,y,Z2+H,.36,1.0,6.5) for x in (54.2,59.0) for y in (51,54.4,57.8)]
frame('x',48,54.0,55.2,Z2,Z2+2.15,'walnut'); door('56','x',48,54.0,55.2,Z2,2.15,'wood',-1,'a',txt='5.6 Комната отдыха операторов'); frame('y',61.6,51.5,52.6,Z2,Z2+2.15,'walnut'); door('71s','y',61.6,51.5,52.6,Z2,2.15,'wood',-1,'a',txt='с18 Второй выход')
CL2.add('c18'); G='c18'; H=3.0; shell(61.6,47.7,63.2,60,Z2,H,'terrazzo'); box(63.04,50.2,Z2,63.056,59.85,Z2+3.0,'plaster'); [lampdisc(62.4,y,Z2+H,.28,.8,5,'warm',False) for y in (50,54,58)]
for i_,y_,s_ in (('c18a',47.7,1),('c18b',60,-1)): frame('x',y_,61.85,62.95,Z2,Z2+2.2,'steelpaint'); door(i_,'x',y_,61.85,62.95,Z2,2.2,'steel',s_,'a',txt='с18 Второй выход конференц-зала' if y_<50 else 'К2 Коридор яруса −2')
'''
open('zal15.py','w').write(z)
# --- 7.7: окна кабин переводчиков; К1: новые проёмы
r=open('rooms10.py').read(); r=S(r,"box(56.15,48.15,Z1,56.157,59.85,Z1+H,'plaster')","[box(56.15,a_,Z1+c_,56.157,b_,Z1+d_,'plaster') for a_,b_,c_,d_ in ((48.15,48.9,0,H),(48.9,50.6,0,1.15),(48.9,50.6,2.15,H),(50.6,57.3,0,H),(57.3,59.0,0,1.15),(57.3,59.0,2.15,H),(59.0,59.85,0,H))]"); open('rooms10.py','w').write(r)
c=open('k1_10.py').read(); c=S(c,"S=[(14.6,19.4,2.7),","S=[(14.6,23.4,2.7),(52.2,53.4,2.2),(54.4,55.5,2.15),"); c=S(c,"(58.4,59.5,2.15),(76.3","(58.4,59.5,2.15),(73.8,75.0,2.2),(76.3"); c=S(c,"box(20,60.15,0,56,60.157,3.0,'plaster'); ",""); open('k1_10.py','w').write(c)
b=open('build.py').read(); b=S(b,"((25,'vis1'),(33,'vis2'),(41,'timeline'),(50,'alps')): w_=4.0","((26.2,'vis1'),(33,'vis2'),(41,'timeline'),(49.0,'alps')): w_=4.0"); b=S(b,"sign(x,60.175,Z1+1.95,w_,h_,180,k_,.2)","sign(x,60.18,Z1+2.02,w_*.86,h_*.86,180,k_,.2)"); b=S(b,"box(x-w_/2-.05,60.15,Z1+1.95-h_/2-.05,x+w_/2+.05,60.17,Z1+1.95+h_/2+.05,'walnut',.004)","box(x-w_*.43-.05,60.15,Z1+2.02-h_*.43-.05,x+w_*.43+.05,60.17,Z1+2.02+h_*.43+.05,'oak',.004)"); open('build.py','w').write(b)
# --- new8: проёмы, лестница Л7, комнаты яруса −2
n=open('new8.py').read()
n=S(n,"OPN=[(o['tier'],o['seg'],o['typ'],o['h']) for o in TP.O]","OPN=[(o['tier'],o['seg'],o['typ'],o['h']) for o in TP.O]+[(t_,(154.6,64,155.8,64),'door',2.2) for t_ in (1,2)]+[(t_,(15,79,15,80.2),'door',2.2) for t_ in (0,1,2)]")
n=S(n,"        for xx in (x0,x0+4): bb(xx-.15,-.15,a,xx+.15,6.15,b_,'concrete',True)\n","""        for xx in (x0,x0+4):
            if no=='Л7' and xx==x0 and a-.01<=12<b_: wall('y',xx,min(Y(-.15),Y(6.15)),max(Y(-.15),Y(6.15)),a,b_,'concrete','concrete',[(50.3,51.6,14.2,12.0)]); continue
            bb(xx-.15,-.15,a,xx+.15,6.15,b_,'concrete',True)
""")
n=S(n,"'7.12':'terrazzo'}","'7.12':'terrazzo','7.14':'terrazzo','7.15':'terrazzo','7.16':'terrazzo','6.3':'parquet'}"); n=S(n,"r['no'] not in('7.5','7.6','7.12')","r['no'] not in('7.5','7.6','7.12','7.14','7.15','7.16','6.3')"); n=S(n,"if r['no']=='К1': lampop","if r['no'] in('К1','К2'): lampop")
q="**{f'dd{k}'"; T=dict([('5.4','Инструктаж смены перед залом'),('5.5','Журналы и архив смены'),('5.6','Комната отдыха операторов'),('5.7','Синхронный перевод, проектор'),('Ж1','Защищённая комната ожидания у Л1'),('Ж2','Защищённая комната ожидания у Л2'),('Ж3','Защищённая комната ожидания у Л3'),('Ж7','Защищённая комната ожидания у Л7')])
n=S(n,q,"**{'q'+k_:(k_,v_) for k_,v_ in "+repr(T)+".items()},"+q); open('new8.py','w').write(n)
f=open('fond14.py').read(); f=S(f,"wl('x',60,156,210.15,KO)","wl('x',60,156,210.15,KO+[(199.3,200.7,2.2)])"); f=S(f,"[('S',*o) for o in KO]+","[('S',*o) for o in KO]+[('S',199.3,200.7,2.2)]+"); open('fond14.py','w').write(f); print('ок')
