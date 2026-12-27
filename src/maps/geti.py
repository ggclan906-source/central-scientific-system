import json,urllib.request as u,rasterio,numpy as np,glob
from rasterio.enums import Resampling
from concurrent.futures import ThreadPoolExecutor as T
F=json.load(u.urlopen('https://data.geo.admin.ch/api/stac/v0.9/collections/ch.swisstopo.swissimage-dop10/items?bbox=8.215,46.680,8.240,46.700&limit=100',timeout=60))['features']
def g(f):
    k=f['id'][-9:]
    if '_2024_' not in f['id'] or k not in('2660-1171','2661-1171','2660-1170','2661-1170','2659-1171'): return
    h=[a['href'] for a in f['assets'].values() if '_0.1_2056' in a['href']][0]; p=f'{k}_01.tif'; u.urlretrieve(h,p); r=rasterio.open(p); a=r.read(out_shape=(3,2500,2500),resampling=Resampling.average); np.save(f'{k}_04.npy',a); print(k,r.shape); import os; os.remove(p)
list(T(3).map(g,F))
