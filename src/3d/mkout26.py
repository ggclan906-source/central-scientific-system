# версия 1.2: гараж и дом охладителей у портала, выше ворота тоннеля, электрика наверху
s=open('outside.py').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
R("dict(id='gw',p=[-45.74,60,1.70],s=[.22,5.3,3.72],mv=[0,0,3.75]","dict(id='gw',p=[-45.74,60,2.18],s=[.22,5.3,4.68],mv=[0,0,4.72]")
R("gatemesh('GATE_gw',5.3,3.72,5)","gatemesh('GATE_gw',5.3,4.68,5)")
R("(-772,43,-737.6,61.5,L9.GH[2]-.12,5.0)","(-698.6,74.6,-663.2,92.8,L9.GH[2]-.12,3.0),(-703.4,30.2,-676.8,46,ZY-.12,1.2)")
R("    for k in range(14):\n        x0=-703+k*41/14; x1=x0+41/14;","    for k in range(14):\n        x0=-703+k*41/14; x1=x0+41/14\n        if s_<0 and x1<-677.5 or s_>0 and -680.5<(x0+x1)/2<-667: continue      # здесь дом охладителей и въезд к гаражу\n       ")
R("(-678.4,71.7,zy,0)","(-690.4,71.7,zy,0)")
R("exec(open('ukaz25.py').read())\n","exec(open('ukaz25.py').read())\nexec(open('elek26o.py').read())\n") if "exec(open('ukaz25.py').read())\n" in s else None
if 'elek26o' not in s: R("exec(open('surf9.py').read())\n","exec(open('surf9.py').read())\nexec(open('elek26o.py').read())\n")
open('outside.py','w').write(s)
# ---------- версия 1.3
s=open('outside.py').read()
i=s.index("bx_=np.arange(px-.1,px+26.1,1.3)"); j=s.index('\n',i); s=s[:j+1]+"BZP=(by_.copy(),bx_.copy(),BZ.copy())\n"+s[j+1:]
R("open('godot/hmap.bin','wb').write(HH.tobytes())","""_ii=RegularGridInterpolator(BZP[:2],BZP[2],bounds_error=False,fill_value=-1e9)(np.c_[HY.ravel(),HX.ravel()]).reshape(HH.shape); HH=np.maximum(HH,_ii).astype('<f4'); open('godot/hmap.bin','wb').write(HH.tobytes())      # трава растёт по насыпи над порталом, а не под ней""")
R("nn=0\nfor g_,m_,s_,k_,Q_ in PRIM:","cv2.rectangle(M5,px(-662.6,50.2),px(-634.6,69.8),0,-1); cv2.rectangle(M5,px(-659.6,52.4),px(-638.4,67.6),255,-1)\nnn=0\nfor g_,m_,s_,k_,Q_ in PRIM:")
R("TUNL=LIGHTS[lg:]; del LIGHTS[lg:]","""polosa(T0,56.168,T1,56.168,3.34); polosa(T0,63.832,T1,63.832,3.34)
rod((T0,60.30,5.05),(T1,60.30,5.05),.011,'red',8); rod((T0,60.46,4.97),(T1,60.46,4.97),.016,'black',10); [box(x-.012,60.0,5.062,x+.012,60.49,5.072,'galv') for x in np.arange(T0+3,T1,6)]
for x in (T0+7.5,T0+22.5):
    with at(x,56.06,2.2,180): box(-.13,-.13,-.085,.13,0,.085,'creamtop',.012); box(-.11,-.134,-.065,.11,-.128,.065,'black')
knopka((-14.2,63.94,1.40,0,'TUN')); G='TUN'
TUNL=LIGHTS[lg:]; del LIGHTS[lg:]""")
open('outside.py','w').write(s)
