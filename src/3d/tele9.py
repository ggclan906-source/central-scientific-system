G='tele'; tx,ty=290.0,-35.0; zt=109.4
cyl(tx,ty,zt-.4,4.2,.6,'concrete',64,solid=True); cyl(tx,ty,zt+.2,2.6,3.4,'cream',56,r2=2.1,solid=True); cyl(tx,ty,zt+3.6,2.3,.5,'steelpaint',56); [box(tx+s_*1.7-.25,ty-.7,zt+4.1,tx+s_*1.7+.25,ty+.7,zt+8.2,'steelpaint',.04) for s_ in (-1,1)]
XF.append(Matrix.Translation((tx,ty,zt+7.6))@Matrix.Rotation(math.radians(35),4,'Z')@Matrix.Rotation(math.radians(-42),4,'X'))
Rd=9.0; F_=6.4; b=bmesh.new(); b2=bmesh.new(); ring_=lambda b,o: [[b.verts.new((q*math.cos(2*math.pi*i/72),q*math.sin(2*math.pi*i/72),q*q/(4*F_)+1.0-o)) for i in range(72)] for q in np.linspace(.25,Rd,14)]
for bb,o in ((b,0),(b2,.10)):
    rr=ring_(bb,o)
    for q in range(13):
        for i in range(72): f=(rr[q][i],rr[q][(i+1)%72],rr[q+1][(i+1)%72],rr[q+1][i]); bb.faces.new(f if o==0 else f[::-1])
for bb,up in ((b,1),(b2,-1)):
    bmesh.ops.recalc_face_normals(bb,faces=bb.faces); bb.faces.ensure_lookup_table()
    if bb.faces[5].normal.z*up<0: bmesh.ops.reverse_faces(bb,faces=bb.faces)
    _add(bb,'white',False)
for i in range(24): a=2*math.pi*i/24; tube([(q*math.cos(a),q*math.sin(a),q*q/(4*F_)+.72-.5*(1-q/Rd)) for q in (.6,3,6,Rd)],.06,'galv',8)
[rod((4.6*math.cos(a),4.6*math.sin(a),4.6**2/(4*F_)+1),(.3*math.cos(a),.3*math.sin(a),F_+1.0),.07,'white',10) for a in [math.pi/4+k*math.pi/2 for k in range(4)]]; cyl(0,0,F_+.6,.45,.9,'cream',28); cyl(0,0,.2,1.1,1.0,'steelpaint',40); box(-2.2,-.5,-.7,2.2,.5,.6,'steelpaint',.05); XF.pop(); COLS.append([tx-2.6,ty-2.6,zt,tx+2.6,ty+2.6,zt+8])
G='mast'; mx_,my_=35.0,118.0; zt=117.7
for k in range(12):
    z0=zt+k*3.0; w0=1.1-k*.075; w1=w0-.075
    for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)): rod((mx_+sx*w0,my_+sy*w0,z0),(mx_+sx*w1,my_+sy*w1,z0+3),.05,'galv',8)
    for (sx,sy),(tx_,ty_) in zip(((-1,-1),(1,-1),(1,1),(-1,1)),((1,-1),(1,1),(-1,1),(-1,-1))): rod((mx_+sx*w0,my_+sy*w0,z0),(mx_+tx_*w1,my_+ty_*w1,z0+3),.03,'galv',6); rod((mx_+sx*w0,my_+sy*w0,z0),(mx_+tx_*w0,my_+ty_*w0,z0),.03,'galv',6)
[cyl(mx_+.5*math.cos(a),my_+.5*math.sin(a),zt+28+k,.10,2.2,'white',14) for k,a in enumerate((0,2.1,4.2))]; cyl(mx_,my_,zt+36,.04,4,'galv',10); sph(mx_,my_,zt+40,.14,'glow_red'); COLS.append([mx_-1.2,my_-1.2,zt,mx_+1.2,my_+1.2,zt+30])
