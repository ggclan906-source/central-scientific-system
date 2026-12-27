import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np,tsns11 as TD
from fit import B
from PIL import Image,ImageDraw
D='/home/claude/tsns/geo/bld/'; M=np.zeros((5000,7500,3),'u1')       # 0,4 м: E 2659000–2662000, N 1170000–1172000
for k in ('2659-1171','2660-1171','2661-1171','2660-1170','2661-1170'):
    a=np.load(D+k+'_04.npy').transpose(1,2,0); e=(int(k[:4])-2659)*2500; n=(1171-int(k[5:]))*2500; M[n:n+2500,e:e+2500]=a
np.save(D+'air.npy',M); PX=lambda E,N:((E-2659000)/.4,(1172000-N)/.4)
def over(E0,E1,N0,N1,out,s=1):
    a,b=PX(E0,N1),PX(E1,N0); I=Image.fromarray(M).crop((int(a[0]),int(a[1]),int(b[0]),int(b[1]))); I=I.resize((I.width*s,I.height*s),3).convert('RGB'); d=ImageDraw.Draw(I,'RGBA'); q=lambda x,y:tuple((v-o)*s for v,o in zip(PX(*[float(t) for t in TD.world(x,y)]),a))
    for b_ in B:
        g=b_.geoms if hasattr(b_,'geoms') else [b_]
        for p in g: d.line([tuple((v-o)*s for v,o in zip(PX(*c),a)) for c in p.exterior.coords],fill=(255,60,60,255),width=2)
    for r in TD.R:
        if r['tier']==0 and r['kind'] in('room','corr'): d.polygon([q(r['x']+u*r['w'],r['y']+v*r['h']) for u,v in((0,0),(1,0),(1,1),(0,1))],outline=(80,170,255,255),fill=(40,90,200,50))
    d.line([q(-46,60),q(-714,60)],fill=(80,170,255,255),width=5); d.polygon([q(71,34),q(100,34),q(100,78),q(71,78)],fill=(255,140,0,170))
    for r in TD.R:
        if r['kind'] in('stair','shaft') and r['hgt']!=16: x,y=q(r['x']+r['w']/2,r['y']+r['h']/2); d.ellipse((x-9,y-9,x+9,y+9),fill=(30,220,80,255) if r['kind']=='stair' else (240,220,0,255)); d.text((x+11,y-6),r['no'],fill=(255,255,255,255))
    I.save(out)
if __name__=='__main__': over(2660090,2661290,1170950,1171700,'/tmp/air.png'); 
