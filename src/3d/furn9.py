# ================================================================ проба 9: мебель и техника пустых комнат
def work(x,y,z,rot,n=2,key=('scr_log','scr_card','scr_map'),top='walnut'):          # стол с тумбой, экранами, клавиатурой, лампой и креслом
    desk(x,y,z,rot,n,key,top)
    with at(x,y,z,rot):
        box(-.24,.02,.76,.20,.16,.78,'black',.005); box(.28,.04,.76,.34,.14,.785,'black',.01); box(-.68,.0,.76,-.46,.30,.772,'paper'); cyl(.62,-.18,.76,.035,.09,'cream',14)
        ochair(0,.85,0,0)
def shelf(x,y,z,rot,w,h=2.1,d=.36,fill=.85,mat='walnut'):                           # стеллаж: спина на y, лицо в сторону −y, w — ширина
    with at(x,y,z,rot):
        box(-w/2,-.02,0,w/2,0,h,mat); n=max(1,round(w/.9)); s=w/n
        for i in range(n+1): u=-w/2+i*s; box(u-(0 if i==0 else .015 if i<n else .03),-d,0,u+(.03 if i==0 else .015 if i<n else 0),-.02,h,mat)
        m=int(h/.38)
        for j in range(m+1):
            zz=min(.06+j*(h-.09)/m,h-.03); box(-w/2+.03,-d+.01,zz,w/2-.03,-.02,zz+.025,mat)
            if j==m: break
            for i in range(n):
                u=-w/2+i*s+.05; e=-w/2+(i+1)*s-.05
                while u<e-.07:
                    k=random.random(); b=.045+.05*random.random() if k<fill else .22
                    if u+b>e: break
                    if k<fill: box(u,-d+.05,zz+.025,u+b-.006,-.05,zz+.025+.25+.05*random.random(),random.choice(('binder','binder2','consgrey','creamtop','red','pipeblue','paper2')))
                    elif k<.94: box(u,-d+.06,zz+.025,u+b-.02,-.06,zz+.18,'creamtop',.01)
                    u+=b
        col(-w/2,-d,0,w/2,0,h)
def lowcab(x,y,z,rot,w,h=.78,d=.45,mat='walnut'):                                    # тумба вдоль стены
    with at(x,y,z,rot):
        box(-w/2,-d,.06,w/2,0,h,mat,.006); box(-w/2+.03,-d+.04,0,w/2-.03,-.02,.06,'black'); n=max(1,round(w/.6)); [box(-w/2+(i+.5)*w/n-.005,-d-.004,.1,-w/2+(i+.5)*w/n+.005,-d+.004,h-.04,'black') for i in range(n)]; [box(-w/2+i*w/n+.12,-d-.018,h-.12,-w/2+i*w/n+.22,-d-.004,h-.105,'steel') for i in range(n)]
def board(x,y,z,face,w,h,key,e=.12):                                                 # доска или картина на стене; точка — центр
    sign(x,y,z,w,h,face,key,e); a=math.radians(face); nx,ny=math.sin(a),-math.cos(a); al=abs(nx)>.5
    q=.018
    if al: xx=x-nx*.012; box(xx-.01,y-w/2-q,z-h/2-q,xx+.01,y+w/2+q,z+h/2+q,'steel')
    else: yy=y-ny*.012; box(x-w/2-q,yy-.01,z-h/2-q,x+w/2+q,yy+.01,z+h/2+q,'steel')
def lockers(x,y,z,rot,n,m='consgrey'):
    with at(x,y,z,rot):
        w=n*.4; box(-w/2,-.5,.08,w/2,0,1.95,m,.006); box(-w/2+.03,-.46,0,w/2-.03,-.02,.08,'black')
        for i in range(n):
            u=-w/2+i*.4; box(u+.012,-.514,.10,u+.388,-.5,1.93,m,.004); [box(u+.1,-.518,zz,u+.3,-.513,zz+.012,'black') for zz in (1.70,1.74,1.78,.2,.24)]; box(u+.33,-.53,1.0,u+.35,-.512,1.12,'steel')
def bench(x,y,z,rot,w):
    with at(x,y,z,rot): box(-w/2,-.18,.40,w/2,.18,.45,'walnut',.01); [box(s_*(w/2-.15)-.02,-.15,0,s_*(w/2-.15)+.02,.15,.40,'steelpaint') for s_ in (-1,1)]
def sofa(x,y,z,rot,n=3,c='chair'):                                                   # спинка на +y
    with at(x,y,z,rot):
        w=n*.62; box(-w/2,-.38,.14,w/2,.40,.30,c,.03); [box(-w/2+i*.62+.01,-.40,.28,-w/2+(i+1)*.62-.01,.22,.44,c,.045,seg=3) for i in range(n)]; [box(-w/2+i*.62+.01,.20,.40,-w/2+(i+1)*.62-.01,.40,.84,c,.05,seg=3) for i in range(n)]; [box(s_*w/2-(.0 if s_>0 else .14),-.40,.12,s_*w/2+(.14 if s_>0 else 0),.40,.60,'walnut',.02) for s_ in (-1,1)]; [box(u-.02,v-.02,0,u+.02,v+.02,.14,'darksteel') for u in (-w/2,w/2) for v in (-.33,.33)]
def lowtable(x,y,z,w=1.1,d=.6): box(x-w/2,y-d/2,z+.38,x+w/2,y+d/2,z+.42,'walnut',.008); [box(x+u*(w/2-.06)-.02,y+v*(d/2-.06)-.02,z,x+u*(w/2-.06)+.02,y+v*(d/2-.06)+.02,z+.38,'darksteel') for u in (-1,1) for v in (-1,1)]; box(x-.2,y-.12,z+.42,x+.02,y+.14,z+.43,'paper2'); cyl(x+.25,y+.05,z+.42,.035,.09,'cream',14)
def table(x0,y0,x1,y1,z,top='walnut',ch=True,step=.8,ends=False):                    # стол на четырёх ножках с креслами
    box(x0,y0,z+.71,x1,y1,z+.75,top,.008); [box(u-.03,v-.03,z,u+.03,v+.03,z+.71,'darksteel') for u in (x0+.08,x1-.08) for v in (y0+.08,y1-.08)]; box(x0+.08,y0+.1,z+.64,x1-.08,y0+.13,z+.71,'darksteel'); box(x0+.08,y1-.13,z+.64,x1-.08,y1-.1,z+.71,'darksteel')
    if x1-x0>3: [box((x0+x1)/2-.03,v-.03,z,(x0+x1)/2+.03,v+.03,z+.71,'darksteel') for v in (y0+.08,y1-.08)]
    if ch:
        n=max(1,int((x1-x0)/step)); [ochair(x0+(i+.5)*(x1-x0)/n,v,z,a) for i in range(n) for v,a in ((y0-.42,180),(y1+.42,0))]
    if ends: ochair(x0-.45,(y0+y1)/2,z,90); ochair(x1+.45,(y0+y1)/2,z,-90)
def tv(x,y,z,face,w,h,key,e=1.0):
    a=math.radians(face); nx,ny=math.sin(a),-math.cos(a)
    if abs(nx)>.5: box(x-.03,y-w/2-.03,z-h/2-.03,x+.03,y+w/2+.03,z+h/2+.03,'black',.008); sign(x+nx*.034,y,z,w,h,face,key,e)
    else: box(x-w/2-.03,y-.03,z-h/2-.03,x+w/2+.03,y+.03,z+h/2+.03,'black',.008); sign(x,y+ny*.034,z,w,h,face,key,e)
def kitchen(x,y,z,rot,w):                                                            # кухонная линия: спина на y, лицо −y
    with at(x,y,z,rot):
        box(-w/2,-.60,.10,w/2,0,.88,'cream',.004); box(-w/2+.02,-.55,0,w/2-.02,-.02,.10,'black'); box(-w/2,-.63,.88,w/2,0,.92,'steel',.006); n=max(2,round(w/.6)); [box(-w/2+i*w/n-.003,-.605,.12,-w/2+i*w/n+.003,-.598,.86,'black') for i in range(1,n)]; [box(-w/2+(i+.5)*w/n-.08,-.625,.80,-w/2+(i+.5)*w/n+.08,-.605,.815,'steel') for i in range(n)]
        box(-w/2,-.34,1.45,w/2,0,2.12,'cream',.004); [box(-w/2+i*w/n-.003,-.345,1.47,-w/2+i*w/n+.003,-.338,2.10,'black') for i in range(1,n)]
        box(-w/2+.15,-.5,.921,-w/2+.65,-.12,.924,'darksteel'); tube([(-w/2+.4,-.08,.92),(-w/2+.4,-.08,1.2),(-w/2+.4,-.26,1.24)],.012,'steel',8); box(w/2-1.15,-.52,.921,w/2-.6,-.08,.928,'black',.004); box(w/2-.5,-.45,.92,w/2-.05,-.08,1.20,'darksteel',.015); box(w/2-.47,-.455,.95,w/2-.18,-.45,1.17,'black'); cyl(-.1,-.25,.92,.08,.22,'steel',20,r2=.06)
def fridge(x,y,z,rot,w=.7,m='white'):
    with at(x,y,z,rot): box(-w/2,-.66,.04,w/2,0,1.95,m if m!='white' else 'creamtop',.02); box(-w/2+.005,-.665,.72,w/2-.005,-.655,.735,'black'); [box(-w/2+.05,-.70,a,-w/2+.075,-.66,b,'steel') for a,b in ((.35,.65),(.85,1.35))]
def vending(x,y,z,rot,c='pipered'):
    with at(x,y,z,rot): box(-.45,-.78,.05,.45,0,1.90,c,.02); box(-.38,-.79,.55,.18,-.775,1.75,'glass'); box(-.38,-.775,.55,.18,-.77,1.75,'black'); [box(-.36+i*.18,-.786,.62+j*.27,-.24+i*.18,-.777,.80+j*.27,('red','yellow','pipeblue','leaf','cream')[(i+j)%5]) for i in range(3) for j in range(4)]; box(.24,-.79,1.2,.39,-.775,1.5,'glow_cool'); box(-.38,-.792,.2,.18,-.775,.4,'black')
def wcrow(x0,y,z,n,s_,w=.95,d=1.5):                                                  # кабинки: задняя стена на y, выход в сторону s_
    ya=lambda v: y+s_*v
    for i in range(n+1): u=x0+i*w; box(u-.015,min(ya(.02),ya(d)),z+.12,u+.015,max(ya(.02),ya(d)),z+2.05,'cream'); box(u-.02,min(ya(d-.03),ya(d)),z,u+.02,max(ya(d-.03),ya(d)),z+2.05,'steel')
    for i in range(n):
        u=x0+i*w; box(u,min(ya(d-.03),ya(d)),z+.12,u+.17,max(ya(d-.03),ya(d)),z+2.05,'cream'); box(u+.05,min(ya(d-.66),ya(d-.04)),z+.12,u+.075,max(ya(d-.66),ya(d-.04)),z+2.0,'walnut',.004); box(u+.075,min(ya(d-.62),ya(d-.56)),z+1.0,u+.1,max(ya(d-.62),ya(d-.56)),z+1.1,'steel')
        c=u+w/2+.05; box(c-.19,min(ya(.01),ya(.17)),z+.40,c+.19,max(ya(.01),ya(.17)),z+.82,'white',.03,seg=3); cyl(c,ya(.40),z,.13,.36,'white',24,r2=.18); cyl(c,ya(.42),z+.36,.20,.05,'white',28,bev=.012); cyl(c,ya(.42),z+.411,.12,.003,'black',20); box(c+.26,min(ya(.45),ya(.6)),z+.65,c+.30,max(ya(.45),ya(.6)),z+.78,'steel',.01)
def sinks(x0,y,z,n,s_):                                                              # умывальники вдоль стены y
    w=n*.75; yy=lambda a,b: (min(y+s_*a,y+s_*b),max(y+s_*a,y+s_*b)); a,b=yy(0,.52); box(x0,a,z+.80,x0+w,b,z+.86,'creamtop',.01); box(x0+.05,a+.03,z+.45,x0+w-.05,b-.05,z+.80,'walnut'); a,b=yy(.002,.012); box(x0+.05,a,z+1.10,x0+w-.05,b,z+1.95,'steel'); a,b=yy(.0,.1); box(x0+.1,a,z+2.0,x0+w-.1,b,z+2.05,'glow_neutral')
    for i in range(n): c=x0+(i+.5)*.75; cyl(c,y+s_*.28,z+.861,.17,.012,'white',28); cyl(c,y+s_*.28,z+.874,.13,.002,'consgrey',28); tube([(c,y+s_*.06,z+.86),(c,y+s_*.06,z+1.02),(c,y+s_*.18,z+1.03)],.012,'steel',8)
    box(x0+w+.15,*[yy(0,.12)[0]],z+1.1,x0+w+.42,yy(0,.12)[1],z+1.5,'steel',.01)
def bed(x,y,z,rot):                                                                  # медицинская кровать, голова +y
    with at(x,y,z,rot): box(-.45,-1.0,.42,.45,1.0,.50,'steelpaint'); box(-.43,-.98,.50,.43,.98,.62,'white',.04,seg=3); box(-.3,.55,.62,.3,.92,.72,'creamtop',.04,seg=3); box(-.44,-.95,.60,.44,.35,.64,'pipeblue',.015); [box(-.45,s_*1.0-.02,.3,.45,s_*1.0+.02,.95,'cream',.01) for s_ in (-1,1)]; [rod((u,v,0),(u,v,.42),.02,'steel',8) for u in (-.4,.4) for v in (-.9,.9)]
def printer(x,y,z,rot):
    with at(x,y,z,rot): box(-.35,-.62,.05,.35,0,1.05,'consgrey',.02); box(-.36,-.63,.98,.36,.0,1.02,'darksteel'); box(-.3,-.5,1.05,.3,-.1,1.16,'darksteel',.02); box(-.2,-.634,.82,.1,-.62,.90,'paper'); box(.12,-.64,1.03,.32,-.5,1.08,'glow_cool')
def rackcab(x,y,z,rot,k): rack(x,y,z,rot,k); 
def coat(x,y,z): cyl(x,y,z,.20,.03,'darksteel',20); rod((x,y,z),(x,y,z+1.75),.02,'walnut',10); [rod((x,y,z+1.65),(x+.17*math.cos(a),y+.17*math.sin(a),z+1.75),.01,'brass',6) for a in [k*math.pi/3 for k in range(6)]]
# ---------------------------------------------------------------- ярус −1 (z=12)
Z=12.0
G='q7.5'; [rack(107.0+k*.62,73.33,Z,0,k) for k in range(8)]; box(106.3,69.4,Z,111.6,69.5,Z+3.05,'steel',solid=True) if False else None      # шифровальная: стойки, сейфы, два стола, уничтожитель
xdesk(108.2,69.4,Z,0,3,('scr_log','scr_card')); xdesk(110.6,69.4,Z,0,3,('scr_card','scr_log')); [ (box(115.0,65.0+i*1.0,Z,115.84,65.85+i*1.0,Z+1.45,'armor',.02),cyl(114.98,65.42+i*1.0,Z+.85,.07,.05,'steel',20,'X'),rod((114.95,65.3+i*1.0,Z+.62),(114.95,65.55+i*1.0,Z+.62),.012,'steel',8)) for i in range(4)]
otab(112.6,70.6,114.6,71.6,Z,step=1.0); box(106.2,65.0,Z,106.75,65.5,Z+.75,'darksteel',.02); box(106.3,65.1,Z+.75,106.65,65.4,Z+.78,'black'); lowcab(106.16,67.6,Z,90,2.4,mat='oak'); box(106.25,67.0,Z+.78,106.55,67.5,Z+1.1,'consgrey',.02); board(106.17,71.2,Z+1.8,90,1.8,1.0,'commboard',.5); voprpanel(113.6,73.84,Z,0); sign(108.5,64.17,Z+1.7,.5,.5,180,'clock',.35); camera(115.7,73.7,Z+3.05,-130)
G='q7.6'                                                                            # радиопультовая: четыре поста с приёмными стойками
for i in range(4):
    x=117.9+i*2.0; [box(x-.55+q*.56,72.9,Z,x-.02+q*.56,73.8,Z+1.9,'consgrey',.01) for q in (0,1)]
    for q in (0,1):
        for j in range(5): zz=Z+.35+j*.3; box(x-.52+q*.56,72.885,zz,x-.05+q*.56,72.90,zz+.27,'darksteel'); cyl(x-.42+q*.56,72.86,zz+.10,.035,.03,'black',16,'Y'); box(x-.33+q*.56,72.875,zz+.08,x-.10+q*.56,72.886,zz+.20,('glow_amber','glow_green','black')[(i+j+q)%3])
[xdesk(118.4+i*2.6,70.2,Z,180,3,('scr_map','scr_log')) for i in range(5)]; otab(117.7,65.9,121.7,67.0,Z); shelf_(131.84,69.6,Z,-90,3.4); tv(116.19,69.6,Z+1.95,90,2.2,1.24,'scr_map',.9); board(127.6,64.18,Z+1.85,180,2.6,1.3,'map1',.35); lowcab(127.6,64.16,Z,180,2.6,mat='oak'); None; sign(120,64.17,Z+2.2,.5,.5,180,'clock',.35)
G='q7.12'; wcrow(144.6,50.16,Z,5,1); wcrow(149.4,50.16,Z,4,1); box(149.2,50.15,Z,149.3,56.0,Z+2.6,'cream',solid=True); sinks(144.6,59.84,Z,4,-1); sinks(150.2,59.84,Z,4,-1)
# ---------------------------------------------------------------- ярус −2 (z=6)
Z=6.0
G='q7.14'                                                                           # раздевалки: ряды шкафов со скамьями; отдых за перегородкой
for i in range(3): y=49.9+i*2.6; lockers(113.4,y,Z,0,14); lockers(113.4,y,Z,180,14); bench(113.4,y+1.3,Z,0,4.6)
box(118.9,48.15,Z,119.02,56.6,Z+2.6,'walnut',solid=True); sofa(120.0,51.6,Z,-90 if False else 90,3) if False else None
kitchen(122.6,48.16,Z,180,4.2); fridge(125.3,48.16,Z,180); table(121.0,51.0,124.4,52.1,Z); sofa(125.35,55.4,Z,-90,3); lowtable(123.9,55.4,Z,.6,1.1); sofa(122.4,55.4,Z,90,3); tv(119.05,55.0,Z+1.6,90,1.3,.75,'scr_cam',.9); board(125.83,58.4,Z+1.8,270,1.6,1.0,'board2'); lockers(111.9,59.84,Z,0,7); plant(125.3,59.3,Z,1.6); [box(110.16,50.0+i*2.6,Z+1.0,110.24,51.4+i*2.6,Z+1.9,'steel') for i in range(3)]
G='q7.15'                                                                           # медпункт: приём, осмотр, палата, аптека
box(126.15,53.6,Z,130.2,53.72,Z+2.6,'cream',solid=True); box(134.2,53.6,Z,137.85,53.72,Z+2.6,'cream',solid=True)
for x in (127.2,129.0,135.4,137.0): bed(x,49.6,Z,180)
for x in (128.1,136.2): box(x-.22,48.25,Z,x+.22,48.65,Z+.65,'creamtop',.01); rod((x+.3,48.5,Z),(x+.3,48.5,Z+1.9),.015,'steel',8); box(x+.24,48.4,Z+1.5,x+.36,48.5,Z+1.75,'paper',.01); box(x-.2,48.2,Z+1.25,x+.2,48.3,Z+1.55,'black',.01); sign(x,48.31,Z+1.40,.36,.24,180,'scr_log',.9)
[box(130.5+i*.95,48.2,Z,131.4+i*.95,48.62,Z+2.0,'creamtop',.008) for i in range(4)]; [box(130.55+i*.95,48.625,Z+.9,131.35+i*.95,48.63,Z+1.95,'glass') for i in range(4)]; [box(130.6+i*.95+q*.2,48.45,Z+1.0+j*.32,130.72+i*.95+q*.2,48.6,Z+1.14+j*.32,('white','red','pipeblue')[(i+j+q)%3]) for i in range(4) for q in range(4) for j in range(3)]
work(128.2,56.4,Z,0,2); [seat(133.6+i*.8,59.3,0,'chair',Z) for i in range(4)]; with_=at(136.6,55.8,Z,90)
with with_: box(-.95,-.35,.55,.95,.35,.66,'creamtop',.03,seg=3); box(-.9,-.3,0,.9,.3,.55,'steelpaint',.01); box(.55,-.3,.66,.9,.3,.72,'white',.02)
sinks(126.6,53.75,Z,1,1); board(126.17,58.0,Z+1.7,90,1.2,.8,'board1'); shelf(137.84,58.3,Z,-90,2.2,1.9,mat='creamtop'); [box(131.2,53.3,Z+2.35,133.2,53.36,Z+2.40,'steel')]; plant(127.0,59.3,Z,1.5); box(130.95,59.72,Z+1.2,130.95+.01,59.8,Z+1.21,'white')
G='q7.16'; wcrow(138.5,48.16,Z,7,1); sinks(138.5,59.84,Z,3,-1); sinks(143.0,59.84,Z,3,-1); box(138.2,54.5,Z+.35,138.55,57.8,Z+.4,'walnut'); [box(138.17,54.6+i*.7,Z+.55,138.5,55.0+i*.7,Z+1.25,'white',.05,seg=3) for i in range(5)]
G='q6.3'
for x in (80.6,83.4,86.0): work(x,46.0,Z,180)
[shelf(79.7+i*2.7,43.16,Z,180,2.6) for i in range(3)]; plant(87.4,47.0,Z,1.6); board(83.4,47.43,Z+1.95,0,2.2,.9,'board2') ; coat(78.6,46.9,Z)
# ---------------------------------------------------------------- ярус −3
Z=0.0
G='q0.9'; wcrow(40.3,69.84,0,7,-1); sinks(40.3,64.16,0,3,1); sinks(45.4,64.16,0,3,1)
G='q0.10'; wcrow(126.3,47.16,0,6,1,w=1.0); sinks(126.4,55.84,0,3,-1); sinks(130.6,55.84,0,2,-1)
G='q10'                                                                             # мастерская ремонта плат у восточной стены склада, приёмка у ворот
[lab_table(130.9,14.2+i*2.7,0,2.4,-90 if False else 90,1) for i in range(5)]; [ochair(129.9,14.2+i*2.7,0,90) for i in range(5)]; work(98.4,28.4,0,90,2); box(105.6,27.0,0,107.0,28.8,.15,'steelpaint',.01); box(105.6,28.7,.15,106.0,28.8,1.1,'steelpaint'); box(105.8,28.6,1.1,106.6,28.7,1.35,'black',.01)
[ (box(110.0+i*1.5,27.2,0,111.2+i*1.5,28.0,.14,'walnut'),[box(110.05+i*1.5+q*.4,27.25,.14+j*.35,110.41+i*1.5+q*.4,27.95,.47+j*.35,('creamtop','consgrey')[(q+j)%2],.01) for q in range(3) for j in range(2+i%2)]) for i in range(5)]
G='q8.1'; board(144.17,46.0,1.9,90,1.6,1.0,'board2'); ext(145.2,51.6,0) if False else None
# ---------------------------------------------------------------- здание совета: пресса, юристы, связи
def rows(xs,ys,z,a): [ochair(x,y,z,a) for x in xs for y in ys]
