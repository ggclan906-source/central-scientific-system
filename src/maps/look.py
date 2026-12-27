import glob,json,numpy as np,rasterio,urllib.request as u,re
from rasterio.merge import merge
from rasterio.windows import from_bounds
s=[rasterio.open(f) for f in sorted(glob.glob('t_*.tif'))]; D,tr=merge(s); D=D[0]; np.save('dem.npy',D.astype('f4')); json.dump([tr.c,tr.f,tr.a],open('tr.json','w')); print(D.shape,tr.c,tr.f,D[D>0].min(),D.max())
f=json.load(u.urlopen('https://data.geo.admin.ch/api/stac/v0.9/collections/ch.swisstopo.pixelkarte-farbe-pk25.noscale/items/swiss-map-raster25_2024_1210'))
h=[a['href'] for a in f['assets'].values() if 'komb' in a['href']][0]; print(h)
import subprocess; subprocess.run(['curl','-sS','-m','200','-o','pk.tif',h])
r=rasterio.open('pk.tif'); print(r.shape,r.bounds,r.count)
b=(2657500,1171000,2662500,1175000)
im=r.read(window=from_bounds(*b,r.transform))
if r.count==1:
    c=r.colormap(1); L=np.zeros((256,3),'u1'); [L.__setitem__(k,v[:3]) for k,v in c.items()]; im=L[im[0]]
else: im=im[:3].transpose(1,2,0)
from PIL import Image; I=Image.fromarray(im); print(I.size); I.save('pk_crop.png'); I.resize((2000,1600),Image.LANCZOS).save('pk_small.png')
