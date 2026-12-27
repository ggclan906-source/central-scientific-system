# ред. 2 расчёта: 45 м³/ч на человека, не меньше 1,5 обмена в час в любой комнате; Д1, Д2 и Ф — по отдельным комнатам
import vent14 as V, json, re, copy
D=json.load(open('/home/claude/css3d/godot/world.json')); C=[c[:3] for c in D['chairs']]; Q={k:dict(q) for k,q in V.out.items()}
R={(r['no'],r['tier']):r for r in V.t.R}
import os
PER,ACH=45,float(os.environ.get('ACH','1.0'))
for (no,T),q in Q.items():
    if no[0]=='Ж' or no in V.EXO or no in('8.2','8.3','8.4','8.6','8.7','8.8','3','3.1','9.1'): continue
    if no=='7.11': q['s'],q['e'],q['why']=66*PER,66*PER+2500,'люди + кухонный зонт'; continue
    a,b=PER*q['n'],ACH*q['S']*min(4,R[no,T]['hgt'])
    if T==0 and (no.startswith('0.') or no in('1','5.3','10','4','4.1','3.2','8.1','8.5','9.2') or no[0]=='с'): b=V.out[no,T]['s']
    q['s']=q['e']=max(a,b); q['why']='люди' if a>=b else f'{ACH:g} обмен/ч'.replace('.',',') if T or b!=V.out[no,T]['s'] else V.out[no,T]['why']
for no,T in (('7.12',2),('7.16',1),('0.9',0),('0.10',0)): q=Q[no,T]; q['e']=max(V.EXO[no]*100,5*q['V']); q['why']='5 обменов/ч'
SUB={}
[Q.pop((n,2),0) for n in('вД1','вД2')]
for d in ('Д1','Д2'):
    base=Q.pop((d,2)); 
    for a in D['areas']:
        m=re.match(d+r'(\.\d+)? — (.*)',a[5])
        if not m or round(a[2])!=12: continue
        nm=m[2]; no=d+(m[1] or {'Дочерний комплекс, коридор':'.к','Вход':'.в','Проход к лестнице Л4':'.л'}[nm]); S=(a[3]-a[0])*(a[4]-a[1]); n=sum(a[0]<=x<=a[3] and a[1]<=y<=a[4] and abs(z-12)<.4 for x,y,z in C); vv=S*3.4
        s=max(PER*n,ACH*vv); e=s; w='люди' if PER*n>=ACH*vv else f'{ACH:g} обмен/ч'.replace('.',',')
        if no.endswith('.2'): s,e,w=.75*vv*2,7*100+300,'100 на прибор + гардероб'; s=300
        if no.endswith('.11'): e=s+400; w+=' + зонт'
        Q[no,2]=dict(no=no,T=2,n=n,S=S,V=vv,s=s,e=e,why=w,x=(a[0]+a[3])/2,name=nm,kind='room',rect=(a[0],a[1],a[3],a[4])); SUB.setdefault(d,[]).append(no)
g=22*13*8.5; Q['3.4',0]=dict(no='3.4',T=0,n=0,S=286,V=g,s=g,e=g,why='1 обмен/ч',x=145,name='Газгольдер гелия',kind='room',rect=(134,100,156,113))
if __name__=='__main__':
    for T in (2,1,0): L=[q for q in Q.values() if q['T']==T]; print(T-3,round(sum(q['s'] for q in L)),round(sum(q['e'] for q in L)),'чел',sum(q['n'] for q in L))
    print('всего',round(sum(q['s'] for q in Q.values())),round(sum(q['e'] for q in Q.values())))
    for d in SUB: print(d,round(sum(Q[n,2]['s'] for n in SUB[d])),round(sum(Q[n,2]['e'] for n in SUB[d])),[(n,Q[n,2]['n'],round(Q[n,2]['s']),round(Q[n,2]['e'])) for n in SUB[d]])
    print([(q['no'],q['n'],round(q['s']),round(q['e'])) for q in Q.values() if q['T']==2 and q['no'][0]!='Д'])
