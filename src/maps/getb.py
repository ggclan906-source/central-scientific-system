import json,urllib.request as u
B='https://data.geo.admin.ch/api/stac/v0.9/collections/'
def it(c): return json.load(u.urlopen(f'{B}{c}/items?bbox=8.215,46.686,8.238,46.700&limit=100',timeout=60))['features']
for f in it('ch.swisstopo.swissbuildings3d_3_0'):
    if '1210-34' in f['id'] and '2021' in f['id']:
        for a in f['assets'].values():
            if 'gdb' in a['href']: print(a['href']); u.urlretrieve(a['href'],'bld/b.zip')
for f in it('ch.swisstopo.swissimage-dop10'):
    if '_2024_' in f['id'] and f['id'].endswith(('2660-1171','2661-1171','2660-1170','2661-1170')):
        for a in f['assets'].values():
            if '_2_2056' in a['href']: u.urlretrieve(a['href'],'bld/'+f['id'][-9:]+'_im2.tif')
for f in it('ch.swisstopo.swisssurface3d-raster'):
    if f['id'].endswith(('2660-1171','2661-1171','2660-1170','2661-1170')):
        for a in f['assets'].values():
            if a['href'].endswith('.tif'): u.urlretrieve(a['href'],'bld/'+f['id'][-9:]+'_dsm.tif')
