import ctypes as C,glob,struct,json,numpy as np,sys
import pyogrio
g=C.CDLL(glob.glob('/usr/local/lib/python3.13/site-packages/pyogrio.libs/libgdal*.so*')[0]); P=C.c_void_p
def f(n,r,*a): q=getattr(g,n); q.restype=r; q.argtypes=a; return q
f('GDALAllRegister',None)(); op=f('GDALOpenEx',P,C.c_char_p,C.c_uint,P,P,P); ds=op(glob.glob('bld/g/*.gdb')[0].encode(),4,None,None,None)
gl=f('GDALDatasetGetLayerByName',P,P,C.c_char_p); nx=f('OGR_L_GetNextFeature',P,P); gr=f('OGR_F_GetGeometryRef',P,P); sz=f('OGR_G_WkbSize',C.c_int,P); ex=f('OGR_G_ExportToIsoWkb',C.c_int,P,C.c_int,C.c_char_p); fi=f('OGR_F_GetFieldCount',C.c_int,P); fs=f('OGR_F_GetFieldAsString',C.c_char_p,P,C.c_int); fd=f('OGR_F_GetFieldDefnRef',P,P,C.c_int); fnm=f('OGR_Fld_GetNameRef',C.c_char_p,P); des=f('OGR_F_Destroy',None,P)
def tris(b):
    o=[]
    def rd(p):
        e='<' if b[p]==1 else '>'; t,=struct.unpack_from(e+'I',b,p+1); p+=5; k=t%1000; z=t>=1000; 
        if k in (16,15,6,7,4):
            n,=struct.unpack_from(e+'I',b,p); p+=4
            for _ in range(n): p=rd(p)
        elif k in (17,3):
            n,=struct.unpack_from(e+'I',b,p); p+=4
            for _ in range(n):
                m,=struct.unpack_from(e+'I',b,p); p+=4; a=np.frombuffer(b,e+'f8',m*3,p).reshape(m,3); p+=m*24; o.append(a[:-1])
        return p
    rd(0); return o
def layer(n,E0,E1,N0,N1):
    L=gl(ds,n.encode()); out=[]
    while True:
        h=nx(L)
        if not h: break
        G=gr(h)
        if G:
            s=sz(G); buf=C.create_string_buffer(s); ex(G,1,buf); t=tris(buf.raw)
            if t:
                a=np.vstack(t); c=a.mean(0)
                if E0<c[0]<E1 and N0<c[1]<N1: out.append(dict(at={fnm(fd(h,i)).decode():(fs(h,i) or b'').decode('utf8','replace') for i in range(fi(h))},t=t))
        des(h)
    return out
if __name__=='__main__':
    import pickle; R={}
    for n in ('Roof','Wall','Floor','Building_solid'): R[n]=layer(n,2659300,2662000,1170400,1172400); print(n,len(R[n]),R[n][0]['at'] if R[n] else '')
    pickle.dump(R,open('bld/b.pkl','wb'))
