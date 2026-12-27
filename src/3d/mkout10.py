# после mkout9.py: здание Научного совета по ред. 13 (sov10.py) вместо старого
s=open('outside.py').read()
a=s.index("G='sov'\nfor q,m in (((74.7,34,86,48),'terrazzo')"); b=s.index("for x,y,r_ in ((108,36,180)")
new='''G='sov'
for q in ((71.3,49.75,74.55,49.95),(71.3,55.85,74.55,56.05),(71.2,49.75,71.4,56.05),(71.4,52.8,74.6,53.0)): box(q[0],q[1],z-.8,q[2],q[3],z+8.9,'concrete',solid=True)
wall('y',74.66,49.75,56.05,z,z+8.9,'concrete','concrete',[(cy-.72,cy+.72,z+2.25) for cy in LY],t=.2) if False else None
for zt_ in (z,z+4.8): wall('y',74.66,49.75,56.05,zt_,zt_+(4.8 if zt_==z else 4.1),'concrete','concrete',[(cy-.72,cy+.72,zt_+2.25) for cy in LY],t=.2); landing(zt_)
box(71.2,49.75,z+8.6,74.6,56.05,z+8.8,'concrete')
G='sov'; XF.append(Matrix.Translation((0,0,z))); ns10=dict(globals()); exec(open('sov10.py').read(),ns10); XF.pop(); G='plat'; AR10=ns10['AR10']
'''
s=s[:a]+new+s[b:]
a=s.index("sign(80.25,33.83,z+3.2,6.0,.42,0,'sovhead',.5)"); b=s.index("\n",s.index("AREAS_T=[[74.7,34",a)); s=s[:a]+"AREAS_T=[[q[0],q[1],q[2]+ZT,q[3],q[4],q[5]] for q in AR10]"+s[b:]
s=s.replace("RAMPS.append([78,32.6,ZT-.15,82.5,33.9,ZT])","RAMPS.append([78.6,32.4,ZT-.15,82.9,33.6,ZT]); poly([(78.6,32.4,ZT-.149),(82.9,32.4,ZT-.149),(82.9,33.6,ZT),(78.6,33.6,ZT)],'paving')").replace("poly([(78,32.6,ZT-.149),(82.5,32.6,ZT-.149),(82.5,33.9,ZT),(78,33.9,ZT)],'paving')","None")
s=s.replace("dict(p=[80.3,45.6,ZT],n='Досмотр совета')","dict(p=[84.7,43.7,ZT],n='Досмотр совета')")
a="    q=q.copy(); ok=~np.array("; assert s.count(a)==1
s=s.replace("for k9,(q,hw,cl,pv) in enumerate(L9.RD):","KQ=[(x0-1.6,min(yf-d*5.6,yf+d*6.8),x0+5.6,max(yf-d*5.6,yf+d*6.8)) for x0,yf,d,top,no in KIO]; RD10=[]\nfor q_,hw_,cl_,pv_ in L9.RD:\n    b_=np.array([any(k[0]-hw_<p[0]<k[2]+hw_ and k[1]-hw_<p[1]<k[3]+hw_ for k in KQ) for p in q_]); b_|=(L9._ck.query(q_[:,:2])[0]<3.2+hw_*.5) if cl_=='2m' else False; i_=0\n    if b_.any(): print('дорога обрезана у лестницы',cl_,int(b_.sum()))\n    for j_ in list(np.where(b_)[0])+[len(q_)]:\n        if j_-i_>2: RD10.append((q_[i_:j_],hw_,cl_,pv_))\n        i_=j_+1\nfor k9,(q,hw,cl,pv) in enumerate(RD10):",1)
a="print('травы',len(GRASS))"; assert s.count(a)==1
s=s.replace(a,"""FB=np.array([[*Q_.min(0),*Q_.max(0)] for g_,m_,s_,k_,Q_ in PRIM if s_ and k_ in 'bh' and not g_.startswith(('TERR','TUN','ROADS')) and (Q_.max(0)-Q_.min(0))[:2].min()>1.2]); g9=len(GRASS)   # трава под полом не растёт
GRASS=[g for g in GRASS if not ((g[0]>FB[:,0]-.25)&(g[0]<FB[:,3]+.25)&(g[1]>FB[:,1]-.25)&(g[1]<FB[:,4]+.25)&(FB[:,5]>g[2]-.35)&(FB[:,2]<g[2]+.6)).any()]; print('травы',len(GRASS),'убрано из-под полов',g9-len(GRASS))""")
assert 'sov9.py' not in s; open('outside.py','w').write(s)
