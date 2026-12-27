# расчёт расхода воздуха по комнатам (предварительно). Места — по креслам 3D-модели плюс стоячие
import json,sys,contextlib,io,math
sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
with contextlib.redirect_stdout(io.StringIO()): import tsns13 as t
D=json.load(open('/home/claude/css3d/godot/world.json')); C=[c[:3] for c in D['chairs']]
P={'5.1':20,'5.2':20,'7.7':36,'7.11':66,'7.17':12,'6.2':14,'7.14':20,'7.15':6,'7.3':8,'К1':30,'К2':20,'0.1':10,'1':6,'3':4,'10':8,'1.2':12,'7.0':10,'2.1':8,'2.2':8,'4':2,'5':50}
EXO={'7.12':12,'7.16':9,'0.9':6,'0.10':7}                       # санузлы: приборов
out={}
for r in t.R:
    if r['kind'] in('stair','shaft','lift'): continue
    no,S,T=r['no'],r['w']*r['h'],r['tier']; n=sum(r['x']<=x<=r['x']+r['w'] and r['y']<=y<=r['y']+r['h'] and r['z0']-.2<=z<=r['z0']+2.2 for x,y,z in C); n=max(n,P.get(no,0)); V=S*r['hgt']
    if no[0] in 'Ж': s=e=30*max(4,S/1.5)/2; why='свой воздух'      # подпор
    elif no in EXO: s,e,why=0,EXO[no]*100,'100 на прибор'
    elif no in('8.3','8.7'): s=e=0; why='своя шахта'
    elif no in('8.4','8.8'): s=e=5*V; why='5 обменов/ч'
    elif no in('8.2','8.6'): s=e=2*V; why='2 обмена/ч'
    elif no=='3.1' or no=='3': s=e=1.0*V; why='1 обмен/ч'
    elif no=='9.1': s=e=2*V; why='2 обмена/ч'
    elif no=='7.11': s,e,why=66*36,66*36+2500,'люди + кухонный зонт'
    elif r['kind']=='room' or no[0] in 'К0': s=e=max(36*n,(2.0 if T else 2.5)*S); why='люди' if 36*n>=2*S else 'площадь'
    else: s=e=1.0*V; why='1 обмен/ч'
    out[no,T]=dict(no=no,T=T,n=n,S=S,V=V,s=s,e=e,why=why,x=r['x']+r['w']/2,name=r['name'],kind=r['kind'])
if __name__=='__main__':
    for T in (2,1,0):
        L=[q for (n,tt),q in out.items() if tt==T]; print('ярус',T-3,'людей',sum(q['n'] for q in L),'приток',round(sum(q['s'] for q in L)),'вытяжка',round(sum(q['e'] for q in L)))
        for side,f in (('запад',lambda x:x<83),('восток',lambda x:x>=83)): print('  ',side,round(sum(q['s'] for q in L if f(q['x']))),round(sum(q['e'] for q in L if f(q['x']))))
    print('без крио',sum(q['s'] for q in out.values() if q['no'] not in('3','3.1')),sum(q['n'] for q in out.values()))
    for q in sorted(out.values(),key=lambda q:-q['s'])[:22]: print(q['no'],q['T']-3,q['n'],round(q['s']),round(q['e']),q['why'])
