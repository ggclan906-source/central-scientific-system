import re
def S(t,a,c,k=1): assert t.count(a)==k,(t.count(a),a[:110]); return t.replace(a,c)
L=open('bak18/visit9.py').read().split('\n')
o=[]
for i,l in enumerate(L,1):
    if i in(25,26,29,30) and 0: continue
    o.append(l)
v='\n'.join(o)
# старая пристройка П1 убирается, на её месте крыло для прессы
i=v.index("G='visit1'; ax0,ay0"); j=v.index("frame('y',X0,100.0,101.1",i); v=v[:i]+"ax0,ay0,ay1,ah=-637.0,96.5,107.5,3.2\n"+v[j:]
v=S(v,"txt='П1 Консультанты по связям с общественностью'","txt='Комнаты для прессы П1–П5'"); v=S(v,"sign(X0+.17,101.75,z+1.5,.5,.29,90,'rp1')","sign(X0+.17,101.75,z+1.5,.5,.3,90,'qПП')",2)
i=v.index("# П1: два стола"); j=v.index("# зал\n",i); v=v[:i]+v[j:]
v=re.sub(r"\[lampop\(-634\.5.*?\]; G='visit'","G='visit'",v)
a="wall('x',Y1,X0,X1,z,z+H,'plaster','concrete')"; v=S(v,a,"wall('x',Y1,X0,X1,z,z+H,'plaster','plaster',[(-623.1,-621.3,z+2.4),(-614.9,-613.1,z+2.4)])")
v=S(v,"wall('y',X1,Y0,Y1,z,z+H,'plaster','concrete')","wall('y',X1,Y0,Y1,z,z+H,'plaster','plaster',[(95.0,96.0,z+2.15)])")
v=S(v,"larch('y',X0-.15,Y0,96.35,z,z+H,-1); larch('y',X0-.15,107.65,Y1,z,z+H,-1); ","")
v=S(v,"larch('y',X1+.15,Y0,Y1,z,z+H,1)","larch('y',X1+.15,99.65,109.0,z,z+H,1)")
v=S(v,"('x',Y1-.15,-1,X0+.15,X1-.15,[])","('x',Y1-.15,-1,X0+.15,X1-.15,[(-623.1,-621.3),(-614.9,-613.1)])"); v=S(v,"('y',X1-.15,-1,Y0+.15,Y1-.15,[])","('y',X1-.15,-1,Y0+.15,Y1-.15,[(95.0,96.0)])")
v=S(v,"(-604.7,94.8,1.6),(-622.3,108.3,1.5),(-613.7,108.3,1.5),","")
v=v.replace("info2',-606.8","info2',-606.8")
open('visit9.py','w').write(v)
s=open('bak18/surf9.py').read()
s=S(s,"exec(open('visit9.py').read()); XF.pop()","exec(open('visit9.py').read()); exec(open('visit19.py').read()); XF.pop()")
s=S(s,"[-637+DX9,96.5+DY9,zy+.15,-632+DX9,107.5+DY9,'П1 — Консультанты по связям с общественностью'],","*AR19,"); s=S(s,"'П — Центр посетителей'","'П — Зал и выставка'")
s=S(s,"# ---------- машины\n","exec(open('perim19.py').read())\n# ---------- машины\n"); open('surf9.py','w').write(s)
m=open('mkout17.py').read(); 
if 'PL+=' not in m:
    m+='''
s=open('outside.py').read(); a="KIO=[]"; assert s.count(a)==1; s=s.replace(a,"_zc=float(L9.roads(np.array([48.]),np.array([56.6]),natural(np.array([48.]),np.array([56.6])))[0]); PL+=[(-804,115.5,-744,153.5,L9.VC[2]-.12,5.0),(-748,115.5,-742.5,126,L9.VC[2]-.12,5.0),(43.0,59.9,53.5,66,_zc,2.0)]\\n"+a)
a="hz=np.where((T_[:,0]>-898)"; assert s.count(a)==1; s=s.replace(a,"from shapely.geometry import LineString as LS_; T_=T_[[all(f_.distance(Point(t[0],t[1]))>3.2 for f_ in FLN) for t in T_]]; "+a)
s=s.replace("(-735<t[0]<-640 and 25<t[1]<95)","(-815<t[0]<-640 and 25<t[1]<165)"); open('outside.py','w').write(s)
'''
    open('mkout17.py','w').write(m)
n=open('new8.py').read()
if "'П2'" not in n: n=S(n,"'3.4':'Газ","'ПП':'Комнаты для прессы: П1–П5','П1':'Консультанты по связям','П2':'Комната прессы','П3':'Интервью','П4':'Студия для съёмки','П5':'Встреча с сотрудником','П6':'Лекционный зал','П7':'Кафе','П8':'Санузлы','П9':'Охрана','КПП-С':'Научный совет. Вход по приглашению','ЦП':'Центр посетителей. Открыто для всех','3.4':'Газ"); open('new8.py','w').write(n)
g=open('godot/main.gd').read(); g=S(g,"(p.x > -781.2 and p.x < -747.8 and -p.z > 118.3 and -p.z < 133.7 and","((p.x > -800.2 and p.x < -775 and -p.z > 118.3 and -p.z < 133.7 or p.x > -776.2 and p.x < -747.8 and -p.z > 118.3 and -p.z < 149.2 or p.x > -749 and p.x < -743.3 and -p.z > 118.3 and -p.z < 124.2) and"); g=g.replace('проба 18','проба 19'); open('godot/main.gd','w').write(g)
