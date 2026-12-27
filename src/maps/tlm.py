import sys,io,zipfile,struct,pickle,numpy as np
from rz import H
U='https://data.geo.admin.ch/ch.swisstopo.swisstlm3d/swisstlm3d_2026-02/swisstlm3d_2026-02_2056_5728.shp.zip'
BB=(2657400,1167700,2664400,1174700)
name,out=sys.argv[1:3]; z=zipfile.ZipFile(io.BufferedReader(H(U),1<<24)); nm=[i.filename for i in z.infolist()]
f=lambda e: z.open(next(n for n in nm if n.endswith(name+e)))
keep={}
with f('.shp') as s:
    s=io.BufferedReader(s,1<<22); s.read(100)
    while True:
        h=s.read(8)
        if len(h)<8: break
        i,l=struct.unpack('>ii',h); b=s.read(l*2); t=struct.unpack('<i',b[:4])[0]
        if t==0: continue
        x0,y0,x1,y1=struct.unpack('<4d',b[4:36])
        if x1<BB[0] or x0>BB[2] or y1<BB[1] or y0>BB[3]: continue
        np_,n=struct.unpack('<ii',b[36:44]); pr=np.frombuffer(b,'<i4',np_,44); o=44+4*np_
        if t in(15,13,5,3):
            P=np.frombuffer(b,'<f8',2*n,o).reshape(-1,2); o+=16*n; Z=np.frombuffer(b,'<f8',n,o+16) if t in(13,15) else np.zeros(n)
            keep[i]=(pr.tolist(),np.c_[P,Z])
        else: print('тип',t); break
print(name,'взято',len(keep),flush=True)
att={}
with f('.dbf') as s:
    s=io.BufferedReader(s,1<<22); h=s.read(32); n,hl,rl=struct.unpack('<IHH',h[4:12]); d=s.read(hl-32); F=[]; o=1
    for k in range((hl-33)//32): q=d[k*32:k*32+32]; F.append((q[:11].split(b'\0')[0].decode(),o,q[16])); o+=q[16]
    print([a[0] for a in F]); m=max(keep) if keep else 0
    for i in range(1,m+1):
        r=s.read(rl)
        if i in keep: att[i]={a:r[p:p+l].decode('utf8','replace').strip() for a,p,l in F}
pickle.dump([(keep[i],att[i]) for i in keep],open(out,'wb'))
import collections; print(collections.Counter(a.get('OBJEKTART') for a in att.values()).most_common(30))
