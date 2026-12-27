# ================================================================ проба 24: четыре смотровые вышки по углам площадки совета
VYSH=[]
for nv,cx,cy,sx in ((1,13.0,93.6,1),(2,208.0,96.0,-1),(3,202.0,4.0,-1),(4,9.0,20.4,1)):          # номер, центр, с какой стороны лестница (внутрь площадки)
    G='ogrC'; hh=lambda u,v: float(HI((v,u))); gz=[hh(cx+a,cy+b) for a in (-1.4,0,1.4) for b in (-1.4,0,1.4)]; zb=max(gz); lo=min(gz); T=zb+5.0; W=1.35
    for a in (-1,1):
        for b in (-1,1): x,y=cx+a*(W-.08),cy+b*(W-.08); box(x-.25,y-.25,lo-1.0,x+.25,y+.25,hh(x,y)+.22,'concrete',.02,solid=True); box(x-.075,y-.075,lo-.6,x+.075,y+.075,T+2.45,'darksteel',.006,solid=True)
    zs=[zb+.35,zb+2.6,T-.25]
    for z0_,z1_ in zip(zs,zs[1:]):
        for b in (-1,1): y=cy+b*(W-.08); rod((cx-W+.08,y,z0_),(cx+W-.08,y,z1_),.022,'darksteel',8); rod((cx+W-.08,y,z0_),(cx-W+.08,y,z1_),.022,'darksteel',8)
        x=cx-sx*(W-.08); rod((x,cy-W+.08,z0_),(x,cy+W-.08,z1_),.022,'darksteel',8); rod((x,cy+W-.08,z0_),(x,cy-W+.08,z1_),.022,'darksteel',8)
    for z_ in zs[1:]: [box(*q,'darksteel') for q in ((cx-W,cy-W,z_-.05,cx+W,cy-W+.1,z_+.05),(cx-W,cy+W-.1,z_-.05,cx+W,cy+W,z_+.05),(cx-W,cy-W,z_-.05,cx-W+.1,cy+W,z_+.05),(cx+W-.1,cy-W,z_-.05,cx+W,cy+W,z_+.05))]
    box(cx-W-.05,cy-W-.05,T-.12,cx+W+.05,cy+W+.05,T,'gratem',solid=True); xi,xo=sorted((cx+sx*(W-.06),cx+sx*W)); xb,xc=sorted((cx-sx*(W-.06),cx-sx*W))
    box(cx-W,cy-W,T,cx+W,cy-W+.06,T+1.05,'steelpaint',.006,solid=True); box(cx-W,cy+W-.06,T,cx+W,cy+W,T+1.05,'steelpaint',.006,solid=True); box(xb,cy-W,T,xc,cy+W,T+1.05,'steelpaint',.006,solid=True)
    box(xi,cy-W,T,xo,cy-.42,T+1.05,'steelpaint',.006,solid=True); box(xi,cy+.42,T,xo,cy+W,T+1.05,'steelpaint',.006,solid=True)                                  # проём 0,84 м у лестницы
    for q in ((cx-W+.15,cy-W+.02,cx+W-.15,cy-W+.035),(cx-W+.15,cy+W-.035,cx+W-.15,cy+W-.02)): box(q[0],q[1],T+1.05,q[2],q[3],T+2.0,'glass',solid=True)
    box(cx-sx*(W-.02)-.008,cy-W+.15,T+1.05,cx-sx*(W-.02)+.008,cy+W-.15,T+2.0,'glass',solid=True)
    box(cx-W-.35,cy-W-.35,T+2.42,cx+W+.35,cy+W+.35,T+2.52,'houser2',solid=True); box(cx-W,cy-W,T+2.36,cx+W,cy+W,T+2.42,'cream')
    for a,b in ((-1,-1),(1,1)): rod((cx+a*1.0,cy+b*1.0,T+2.5),(cx+a*1.0,cy+b*1.0,T+2.85),.03,'darksteel',10); box(cx+a*1.0-.16,cy+b*1.0-.12,T+2.8,cx+a*1.0+.16,cy+b*1.0+.12,T+3.02,'darksteel',.02); box(cx+a*1.0-.13,cy+b*1.0+b*.121-.004,T+2.83,cx+a*1.0+.13,cy+b*1.0+b*.121+.004,T+2.99,'glow_neutral')
    rod((cx,cy,T+2.5),(cx,cy,T+4.3),.014,'black',6); lampdisc(cx,cy,T+2.36,.16,.8,5,sh=False); light(cx-sx*3.2,cy,zb+4.2,1.6,13,'neutral',False)
    yy=cy-W+.36; box(cx-.5,cy-W+.08,T+.72,cx+.5,cy-W+.46,T+.76,'walnut',.006); box(cx-.35,cy-W+.12,T+.76,cx-.05,cy-W+.34,T+.80,'binder'); rod((cx+.2,cy-W+.2,T+.80),(cx+.2,cy-W+.36,T+.84),.035,'black',12); rod((cx+.29,cy-W+.2,T+.80),(cx+.29,cy-W+.36,T+.84),.035,'black',12)      # полка: журнал и бинокль
    lx=cx+sx*(W+.14); bx=cx+sx*(W+.60); z0=hh(bx,cy)+.10; box(min(bx-.5,bx+.5),cy-.55,z0-.9,max(bx-.5,bx+.5),cy+.55,z0,'concrete',.01,solid=True)
    [rod((lx,cy+s*.22,z0),(lx,cy+s*.22,T+1.1),.022,'steel',10) for s in (-1,1)]; [rod((lx,cy-.22,z),(lx,cy+.22,z),.014,'steel',8) for z in np.arange(z0+.3,T+.02,.3)]
    for z in np.arange(z0+2.6,T+1.0,.85): tube([(lx,cy-.36,z),(lx+sx*.45,cy-.36,z),(lx+sx*.75,cy-.15,z),(lx+sx*.75,cy+.15,z),(lx+sx*.45,cy+.36,z),(lx,cy+.36,z)],.012,'steel',6)
    sign(cx-sx*(W+.012),cy,T+.62,.9,.5,90 if sx>0 else 270,'qВ%d'%nv,.25)
    VYSH.append(dict(n=nv,x=cx,y=cy,z=round(T,3),sx=sx,lad=dict(x=lx,y=cy,z0=round(z0,3),z1=round(T,3),bx=bx,ex=cx+sx*.55))); print('вышка',nv,'земля',round(lo,1),round(zb,1),'пол',round(T,1))
G='yard'
json.dump(VYSH,open('godot/vysh.json','w'))
