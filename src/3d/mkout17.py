s=open('outside.py').read(); i=s.index("for no in ('В1','В2','В3'):\n"); j=s.index("def auto(g):",i); s=s[:i]+"exec(open('heads17.py').read())\n"+s[j:]; open('outside.py','w').write(s)

s=open('outside.py').read(); a="T_=T_[ok]; dd="; assert s.count(a)==1; s=s.replace(a,"T_=T_[ok]; T_=T_[~np.any([(T_[:,0]>q[0]-4)&(T_[:,0]<q[2]+4)&(T_[:,1]>q[1]-4)&(T_[:,1]<q[3]+4) for q in YARDS],0)]; dd="); open('outside.py','w').write(s)

s=open('outside.py').read(); a="KIO=[]"; assert s.count(a)==1; s=s.replace(a,"_zc=float(L9.roads(np.array([4.]),np.array([70.5]),natural(np.array([4.]),np.array([70.5])))[0]); PL+=[(-804,115.5,-744,153.5,L9.VC[2]-.12,5.0),(-748,115.5,-742.5,126,L9.VC[2]-.12,5.0),(-1.0,75.6,9.5,81.8,_zc,2.0)]\n"+a)
a="hz=np.where((T_[:,0]>-898)"; assert s.count(a)==1; s=s.replace(a,"from shapely.geometry import LineString as LS_; T_=T_[[all(f_.distance(Point(t[0],t[1]))>3.2 for f_ in FLN) for t in T_]]; "+a)
s=s.replace("(-735<t[0]<-640 and 25<t[1]<95)","(-815<t[0]<-640 and 25<t[1]<165)"); open('outside.py','w').write(s)

s=open('outside.py').read(); a="m=np.vstack(A); c9=m.mean(0);"; assert s.count(a)>=2; s=s.replace(a,"m=np.vstack(A); c9=m.mean(0)\n    if abs(c9[0]-187)<4 and abs(c9[1]-107)<4: continue          # сарай выкуплен и снесён\n   "); open('outside.py','w').write(s)
