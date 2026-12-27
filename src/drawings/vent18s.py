# лист 22, ред. 14: схема вентиляции с расчётом
import contextlib,io,math
with contextlib.redirect_stdout(io.StringIO()):
    src=open('/home/claude/tsns/plan13.py').read(); i=src.index("exec(open('/home/claude/tsns/sheets13.py')"); exec(src[:i]); s2=open('/home/claude/tsns/sheets13.py').read(); exec(s2[:s2.index("if __name__ == '__main__'")])
import vent14 as V, vent15 as V5
Q=V5.Q; Q['3.4',0].update(V=319*8.5,s=319*8.5,e=319*8.5,S=319,rect=(134,100,156,114.5))
for q in Q.values(): q.setdefault('kind','room')
IN,OUT,CR,EN,ST='#1d6fb8','#b4531a','#7c3aed','#555','#0f766e'
S_=lambda f,k='s': sum(q[k] for q in Q.values() if f(q))
W=lambda x:x<83
r_={(r['no'],r['tier']):r for r in TD.R}; cy=0
def grp(q):
    if q['T']: return 'В7' if W(q['x']) else 'В6'
    if q['no'] in('8.5','8.6','8.7','8.8','0.6','0.8','Ж8') : return 'запад'
    if q['no'] in('9.1','9.2','10','8.1','8.2','8.3','8.4','0.2','Ж6','Ж7','с23','с24'): return 'у 0.2'
    return '0.3' if W(q['x']) else '0.4'
F={k:{g:sum(q[k] for q in Q.values() if grp(q)==g) for g in('В6','В7','запад','у 0.2','0.3','0.4')} for k in 'se'}
cry=sum(Q[n,0]['s'] for n in('3','3.1','3.4'))
F['e']['0.4']-=cry                                       # криозона уходит в В1
tot={k:sum(F[k].values()) for k in 'se'}
STD=[.2,.25,.3,.4,.5,.6,.7,.8,.9,1.0,1.2,1.4,1.6,1.8,2.0]
def duct(q,v,hmax):
    A=q/3600/v; b=None
    for h in STD:
        if h>hmax: break
        for w in STD:
            if w>=h and w<=3*h and w*h>=A*.97 and (b is None or w*h<b[0]*b[1]-1e-6): b=(w,h)
    return b
T=lambda d:f'{d[0]*1000:.0f}×{d[1]*1000:.0f}'
seg={}
for k in 'se':
    f=F[k]; a=tot[k]-f['у 0.2']*.6; b=f['0.3']+f['В7']+f['запад']; seg[k]=dict(M1=a,M2=b+f['у 0.2']*.2,M3=f['В7']+f['запад'],R6=max(f['В6'],(f['В6']+f['В7'])/2),R7=max(f['В7'],(f['В6']+f['В7'])/2),G4=f['0.4'],G3=f['0.3'],WW=f['запад'])
    for t_,nm in ((1,'К2'),(2,'К1')):
        for g,xx in (('В6',141.5),('В7',22)):
            L=[q for q in Q.values() if q['T']==t_ and grp(q)==g]; lf=sum(q[k] for q in L if q['x']<xx); rt=sum(q[k] for q in L if q['x']>=xx); seg[k][nm+g]=max(lf,rt)
D={k:{n:duct(q,{'M':8,'R':6.5,'G':6.5,'W':6.5,'К':5}[n[0]],1.4 if n[0]=='M' else .6 if n[0]=='К' else 1.0) for n,q in v.items()} for k,v in seg.items()}
for k,a,b in (('s',(1.9,1.4),(1.5,1.0)),('e',(1.6,1.4),(1.5,1.0))): D[k]['M1'],D[k]['M2']=a,b
if __name__=='__main__':
    for k in 'se': print(k,round(tot[k]),{n:round(v) for n,v in F[k].items()}); print({n:(round(seg[k][n]),T(D[k][n]) if D[k][n] else None) for n in seg[k]})
    em=12*(Q['3',0]['V']+Q['3.1',0]['V']+Q['3.4',0]['V']); print('крио',cry,'авария',em,em/3600/16,'м/с'); print('тепло',tot['s']*.34*35/1000,'кВт; вент',tot['s']/3600*1.2/.65,tot['e']/3600*1.2/.65); print('шахта В4',tot['s']/3600/16)
