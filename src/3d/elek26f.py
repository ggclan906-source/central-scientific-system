# общие части электрики: шкафы, лотки, розетки (для комплекса и для поверхности)
ELS={}; EL26=json.load(open('/home/claude/tsns/el.json'))
def esign(x,y,z,w,h,a,kind,*t):                           # таблички: рисует mksigns.py по el_signs.json
    k=('eo%d' if OUT26 else 'el%d')%len(ELS); ELS[k]=[kind,*t]; sign(x,y,z,w,h,a,k)
# ---------- шкаф щита: слева АВР (сам выбирает ввод А или Б), справа автоматы. Точка — на стене, лицо по rot
def shkaf(x,y,z,rot,name,w=2.0,d=.45,h=2.1,klass=False,top=None,a='А',b='Б'):
    q=.8
    with at(x,y,z,rot):
        if klass:                                         # ярусы -2, -1 и совет: дубовый шкаф с латунью
            box(-w/2-.05,-d-.02,0,w/2+.05,0,.12,'marbleb',.006); box(-w/2,-d,.12,w/2,0,h,'oak',.008); box(-w/2-.06,-d-.05,h,w/2+.06,0,h+.07,'oak',.02)
            for u0,u1 in ((-w/2+.04,-w/2+q-.03),(-w/2+q+.03,(-w/2+q+w/2)/2-.015),((-w/2+q+w/2)/2+.015,w/2-.04)):
                box(u0,-d-.014,.18,u1,-d,h-.06,'oak',.006); box(u0+.07,-d-.020,.26,u1-.07,-d-.012,.98,'walnut',.004); box(u0+.07,-d-.020,1.06,u1-.07,-d-.012,h-.14,'walnut',.004); cyl(u1-.035,-d-.03,1.02,.014,.03,'gold',14,'Y')
        else:
            box(-w/2,-d,.10,w/2,0,h,'consgrey',.008); box(-w/2+.03,-d+.04,0,w/2-.03,-.02,.10,'black')
            for u0,u1 in ((-w/2+.02,-w/2+q-.01),(-w/2+q+.01,(-w/2+q+w/2)/2-.01),((-w/2+q+w/2)/2+.01,w/2-.02)): box(u0,-d-.014,.14,u1,-d,h-.03,'steelpaint',.006); box(u1-.07,-d-.03,1.0,u1-.04,-d-.014,1.16,'steel',.004)
            for u in (-w/2+q+.14,w/2-.30): [box(u+j*.032,-d-.017,.32+0*j,u+j*.032+.016,-d-.013,.52,'black') for j in range(6)]
        u=-w/2+q/2; box(u-.24,-d-.026,1.40,u+.24,-d-.012,1.86,'black',.004)
        esign(u,-d-.028,1.63,.46,.44,0,'avr',a,b)
        [cyl(u+s_*.13,-d-.02,1.27,.022,.03,c_,16,'Y') for s_,c_ in ((-1,'glow_green'),(1,'glow_amber'))]
        esign(w/2-(w-q)/2,-d-.028,1.74,.62,.20,0,'name',name,'400 В')
        box(w/2-(w-q)/2-.17,-d-.024,1.36,w/2-(w-q)/2+.17,-d-.013,1.56,'black',.003); esign(w/2-(w-q)/2,-d-.026,1.46,.32,.18,0,'meter')
        esign(w/2-(w-q)/2,-d-.024,1.18,.16,.14,0,'volt')
        if top: box(-.32,-.16,h,.32,0,top-z,'oak' if klass else 'galv',.006)
        col(-w/2,-d,0,w/2,0,h)
    AREAS_E.append((name,x,y,z))
AREAS_E=[]
def lot(P,w=.36,side='А',br=2.0,n=6,rod_=None):           # лоток с кабелями по ломаной; side: цвет меток
    c='red' if side=='А' else 'pipeblue'
    for (x0,y0,z0),(x1,y1,z1) in zip(P,P[1:]):
        L=max(abs(x1-x0),abs(y1-y0),abs(z1-z0)); ax=0 if abs(x1-x0)==L else 1 if abs(y1-y0)==L else 2
        if L<.05: continue
        lo=[min(p,q) for p,q in zip((x0,y0,z0),(x1,y1,z1))]; hi=[max(p,q) for p,q in zip((x0,y0,z0),(x1,y1,z1))]
        if ax==2:
            box(lo[0]-w/2,lo[1]-.02,lo[2],lo[0]+w/2,lo[1]+.02,hi[2],'galv'); [rod((lo[0]-w/2+.05+i*(w-.1)/(n-1),lo[1]-.05,lo[2]),(lo[0]-w/2+.05+i*(w-.1)/(n-1),lo[1]-.05,hi[2]),.024,('black','cable1','black','cable2')[i%4],8) for i in range(n)]
            [box(lo[0]-w/2+.02,lo[1]-.08,z_,lo[0]+w/2-.02,lo[1]-.07,z_+.05,c) for z_ in np.arange(lo[2]+1.0,hi[2],2.4)]; continue
        u=1-ax; e=[lo[0],lo[1],hi[0],hi[1]]; e[u]-=w/2; e[u+2]+=w/2; e[ax]-=w/2*(0 if (x0,y0,z0)==P[0] or 1 else 1)
        box(e[0],e[1],z0,e[2],e[3],z0+.012,'galv'); 
        for s_ in (0,1): f=e[:]; f[u+(0 if s_ else 2)]=f[u+(2 if s_ else 0)]+(-.012 if s_ else .012); box(min(f[0],f[2]),min(f[1],f[3]),z0,max(f[0],f[2]),max(f[1],f[3]),z0+.07,'galv')
        for i in range(n):
            v=lo[u]-w/2+.05+i*(w-.1)/(n-1); p=[0,0]; p[u]=v; p[ax]=lo[ax]; q=p[:]; q[ax]=hi[ax]; rod((*p,z0+.036),(*q,z0+.036),.022,('black','cable1','black','cable2')[i%4],8)
        for t in np.arange(lo[ax]+br/2,hi[ax],br):
            p=[0,0]; p[ax]=t; p[u]=lo[u]
            if rod_=='up': [rod((p[0]+(0 if ax==0 else s_*(w/2+.02)),p[1]+(s_*(w/2+.02) if ax==0 else 0),z0),(p[0]+(0 if ax==0 else s_*(w/2+.02)),p[1]+(s_*(w/2+.02) if ax==0 else 0),z0+.45),.006,'galv',6) for s_ in (-1,1)]
            a_=p[:]; b_=p[:]; a_[u]-=w/2+.03; b_[u]+=w/2+.03; a_[ax]-=.015; b_[ax]+=.015; box(a_[0],a_[1],z0-.03,b_[0],b_[1],z0,'galv')
        for t in np.arange(lo[ax]+3,hi[ax],9): p=[0,0]; p[ax]=t; p[u]=lo[u]; a_=p[:]; b_=p[:]; a_[u]-=w/2-.02; b_[u]+=w/2-.02; b_[ax]+=.10; box(a_[0],a_[1],z0+.055,b_[0],b_[1],z0+.075,c)
def vvod(x,y,z,ax,w=.5,h=.3):                             # проход лотка через стену: огнестойкая плита
    box(*((x-.20,y-w/2,z-.09,x+.20,y+w/2,z+h-.09) if ax=='x' else (x-w/2,y-.20,z-.09,x+w/2,y+.20,z+h-.09)),'red',.01)
