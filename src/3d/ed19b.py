def S(t,a,c,k=1): assert t.count(a)==k,(t.count(a),a[:110]); return t.replace(a,c)
g=open('godot/main.gd').read()
g=S(g,"	var g := n.get_slice(\"__\", 0); if g","	var g := n.get_slice(\"__\", 0); if g.begins_with(\"v\"): return 1 << 19 if g == \"vrs\" else 1 << (2 + (12 if g == \"visit\" else int(g.substr(2))))      # центр посетителей: тот же приём\n	if g")
g=S(g,"		if \"glass\" in c.name or \"glow_\" in c.name","		if String(c.name).begins_with(\"vr\") or String(c.name).begins_with(\"visit\"): c.layers = _roombit(String(c.name)); if not (String(c.name).begins_with(\"vrs\") or String(c.name).begins_with(\"visit\")): c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF\n		if \"glass\" in c.name or \"glow_\" in c.name")
g=S(g,"	if l.has(\"scr\"): o.light_specular = 0.0","	if String(l.get(\"g\", \"\")).begins_with(\"vr\") or String(l.get(\"g\", \"\")) == \"visit\": o.light_cull_mask = 1 | _roombit(l.g) | 1 << 19; o.shadow_enabled = l.sh and l.g == \"visit\"; o.shadow_caster_mask = 1 | 1 << 14; l.sh = true\n	if l.has(\"scr\"): o.light_specular = 0.0")
open('godot/main.gd','w').write(g)
v=open('visit19.py').read()
import re
v=S(v,"def ar(x0","RN=dict(P1=1,P2=2,P3=3,P4=4,P5=5,KO=6,LE=7,PA=8,CA=9,WC=10,OX=11)\ndef rm(n):\n    global G; G='vr%d'%RN[n]\ndef ar(x0")
v=S(v,"G='vpr'; h=3.2;","G='vrs'; h=3.2;")
i=v.index("flo(PX,94,-632,99.3,'parquet')"); j=v.index("dv('p3'",i)
v=v[:i]+"""for n_,x0,y0,x1,y1,m in (('P3',PX,94,-648,99.3,'parquet'),('P2',-648,94,-632,99.3,'parquet'),('KO',PX,99.3,-632,101.8,'terrazzo'),('P5',PX,101.8,-649,109,'parquet'),('P4',-649,101.8,-642,109,'parquet'),('P1',-642,101.8,-632,109,'parquet')): rm(n_); flo(x0,y0,x1,y1,m); ceil9(x0,y0,x1,y1,h)
G='vrs'
"""+v[j:]
for a,n in (("fin(PX,94,-648","P3"),("fin(-648,94","P2"),("fin(PX,101.8","P5"),("fin(-649,101.8","P4"),("fin(-642,101.8","P1"),("fin(PX,99.3","KO")): v=S(v,a,f"rm('{n}'); "+a)
v=S(v,"box(-646.4,94.22,.71","rm('P2'); box(-646.4,94.22,.71"); v=S(v,"rug(-654.6,95.0","rm('P3'); rug(-654.6,95.0"); v=S(v,"box(-648.6,108.70","rm('P4'); box(-648.6,108.70"); v=S(v,"kt(-652.6,105.8","rm('P5'); kt(-652.6,105.8"); v=S(v,"[xdesk(x,106.6","rm('P1'); [xdesk(x,106.6")
i=v.index("for x,y,r_ in ((-652,96.7,6)"); j=v.index("for a in ((PX,94,",i)
v=v[:i]+"""for n_,x,y in (('P3',-652,96.7),('P2',-645.5,96.7),('P2',-640,96.7),('P2',-634.8,96.7),('P5',-652.5,105.4),('P4',-645.5,104.6),('P1',-639.4,105.4),('P1',-634.4,105.4)): rm(n_); lampop(x,y,h,.26,1.35,6,sh=False)
rm('KO')
for x in (-653,-647,-641,-635): lampop(x,100.55,h,.18,.8,5,sh=False)
"""+v[j:]
v=v.replace("G='vlc'","G='vrs'")
i=v.index("flo(-632,109.15,-615.5,PY,'parquet')"); j=v.index("box(-623.1,108.85,-.012",i)
v=v[:i]+"""for n_,x0,y0,x1,y1,m in (('LE',-632,109.15,-615.5,PY,'parquet'),('PA',-615.5,109.15,-612.5,PY,'terrazzo'),('CA',-612.5,109.15,-604,118,'terrazzo'),('WC',-612.5,118,-604,PY,'terrazzo')): rm(n_); flo(x0,y0,x1,y1,m); ceil9(x0,y0,x1,y1,h)
G='vrs'
"""+v[j:]
for a,n in (("fin(-632,109","LE"),("fin(-615.5,109","PA"),("fin(-612.5,109","CA")): v=S(v,a,f"rm('{n}'); "+a)
v=S(v,"for r in range(7): [seat","rm('LE')\nfor r in range(7): [seat"); v=S(v,"box(-614.5,109.4","rm('PA'); box(-614.5,109.4"); v=S(v,"[kt(x,y,4,.40","rm('CA'); [kt(x,y,4,.40"); v=S(v,"for y,s_,ys in","rm('WC')\nfor y,s_,ys in")
v=S(v,",sh=(x==-622.2))",",sh=False)"); v=S(v,"lampop(-608.2,115.9,h,.26,1.3,6)","lampop(-608.2,115.9,h,.26,1.3,6,sh=False)"); v=S(v,"lampop(-608.5,(y+ys)/2,h,.26,1.3,6)","lampop(-608.5,(y+ys)/2,h,.26,1.3,6,sh=False)")
v=S(v,"G='vsec'; h=3.0;","G='vrs'; h=3.0;"); v=S(v,"flo(-604,94,x9,99.5,'parquet')","rm('OX'); flo(-604,94,x9,99.5,'parquet'); ceil9(-603.85,94,x9,99.5,h); G='vrs'"); v=S(v,"solid=True); ceil9(-603.85,94,x9,99.5,h)\n","solid=True)\n")
v=S(v,"work(-601.4","rm('OX'); work(-601.4"); v=S(v,"lampop(-601.7,96.7,h,.26,1.4,6)","lampop(-601.7,96.7,h,.26,1.4,6,sh=False)")
open('visit19.py','w').write(v)
p=open('perim19.py').read(); open('perim19.py','w').write(p.replace("lampdisc(49.4,63.6,q+2.8,.3,1.1,5)","lampdisc(49.4,63.6,q+2.8,.3,1.1,5,sh=False)"))
