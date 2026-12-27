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
