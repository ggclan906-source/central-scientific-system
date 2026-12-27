import json,urllib.request as u,re,os
B='https://data.geo.admin.ch/api/stac/v0.9/collections/'
def items(col,bbox):
    url=f'{B}{col}/items?bbox={bbox}&limit=100'; out=[]
    while url:
        d=json.load(u.urlopen(url,timeout=60)); out+=d['features']; url=next((l['href'] for l in d.get('links',[]) if l['rel']=='next'),None)
    return out
best={}
for f in items('ch.swisstopo.swissalti3d','8.185,46.675,8.275,46.730'):
    m=re.search(r'_(\d{4})_(\d{4}-\d{4})',f['id'])
    for a in f['assets'].values():
        if a['href'].endswith('.tif') and '_2_2056' in a['href']:
            if m[2] not in best or m[1]>best[m[2]][0]: best[m[2]]=(m[1],a['href'])
print(len(best),sorted(best)[0],sorted(best)[-1])
from concurrent.futures import ThreadPoolExecutor as T
def g(k):
    p=f't_{k}.tif'
    if not os.path.exists(p): u.urlretrieve(best[k][1],p)
list(T(8).map(g,best))
try:
    for f in items('ch.swisstopo.pixelkarte-farbe-pk25.noscale','8.22,46.70,8.23,46.71'):
        print(f['id'],[(a['href'].split('/')[-1]) for a in f['assets'].values()][:4])
except Exception as e: print('pk25',e)
