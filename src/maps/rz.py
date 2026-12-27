import io,sys,zipfile,urllib.request
class H(io.RawIOBase):
    def __init__(s,u): s.u=u; s.p=0; s.n=int(urllib.request.urlopen(urllib.request.Request(u,method='HEAD')).headers['Content-Length'])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        if n==0 or s.p>=s.n: return b''
        e=min(s.p+n,s.n)-1; r=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}'}),timeout=120).read(); s.p+=len(r); return r
    def readinto(s,b): r=s.read(len(b)); b[:len(r)]=r; return len(r)
if __name__=='__main__':
    h=H(sys.argv[1]); print(h.n/1e9); z=zipfile.ZipFile(io.BufferedReader(h,1<<20))
    for i in z.infolist(): print(i.filename,round(i.compress_size/1e6),round(i.file_size/1e6))
