import glob
n=0
for f in glob.glob('godot/tex/*.import')+glob.glob('godot/sign/*.import'):
    s=open(f).read(); t=s.replace('mipmaps/generate=false','mipmaps/generate=true').replace('detect_3d/compress_to=1','detect_3d/compress_to=0').replace('compress/mode=0','compress/mode=2')
    if '/sign/' in f or '/air' in f: t=t.replace('compress/high_quality=false','compress/high_quality=true')
    if t!=s: open(f,'w').write(t); n+=1
for f in('godot/world.glb.import','godot/out.glb.import'):
    s=open(f).read(); t=s.replace('meshes/create_shadow_meshes=true','meshes/create_shadow_meshes=false')
    if t!=s: open(f,'w').write(t); n+=1
print('mip',n)
