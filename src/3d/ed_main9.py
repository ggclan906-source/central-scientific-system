s=open('bak8/main.gd').read()
def R(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
i=s.index('	for b in D.cols: _shape(sb,'); j=s.index('\n',i)
s=s[:i]+'''	var ci: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://coll.json")); var fb := FileAccess.open("res://coll.bin", FileAccess.READ)
	for k in ci:                    # столкновения из видимой геометрии (fixglb.py)
		fb.seek(int(ci[k][0])); var fl := fb.get_buffer(int(ci[k][1]) * 12).to_float32_array(); var pv := PackedVector3Array(); pv.resize(int(ci[k][1]))
		for q in int(ci[k][1]): pv[q] = Vector3(fl[q * 3], fl[q * 3 + 1], fl[q * 3 + 2])
		if k == "TUN": tunc = pv; continue
		var cb := StaticBody3D.new(); cb.name = "coll_" + k; add_child(cb); var cc := CollisionShape3D.new(); var cp := ConcavePolygonShape3D.new(); cp.set_faces(pv); cc.shape = cp; cb.add_child(cc)
	for b in O.tcol: _shape(sb, Vector3((b[0] + b[3]) / 2, (b[2] + b[5]) / 2, -(b[1] + b[4]) / 2), Vector3(b[3] - b[0], b[5] - b[2], b[4] - b[1]))'''+s[j:]
R("var tmat","var tunc: PackedVector3Array; var tmat") if "var tmat" in s else R("var O; var world2;","var tunc: PackedVector3Array; var O; var world2;")
R('tmat.set_shader_parameter("rock", _tex("shot_a"));','for q in [["rock", "rock_a"], ["grass", "grass_a"], ["duff", "floor_a"], ["scree", "scree_a"], ["rock_n", "rock_n"], ["grass_n", "grass_n"], ["maskn", "maskn"], ["maskf", "maskf"]]: tmat.set_shader_parameter(q[0], _tex(q[1]));')
R('"drain": ["galv", 2.2]','"drain": ["galv", 2.2], "gravel": ["scree", 1.9], "housew": ["walnut", 2.6], "houset": ["walnut", 2.2], "houseb": ["walnut", 3.0], "houser": ["tile", 2.0], "houser2": ["tile", 2.0]')
R('_tex(t[0] + "_a"); m.roughness_texture = _tex(t[0] + "_r"); m.roughness = 1.0','_tex(t[0] + "_a"); if t[0] in ["scree", "tile"]: m.roughness = .92\n		else: m.roughness_texture = _tex(t[0] + "_r"); m.roughness = 1.0')
R('		if n == "terrazzo": m.metallic_specular = .55','''		if n == "terrazzo": m.metallic_specular = .55
		if n == "gravel": m.albedo_color = Color(1.05, .98, .86)
		if n.begins_with("house"): m.normal_scale = .5 if n.begins_with("houser") else .3; m.metallic_specular = .2; m.albedo_color = {"housew": Color(.85, .75, .62), "houset": Color(1.5, 1.35, 1.1), "houseb": Color(.5, .47, .44), "houser": Color(.42, .24, .18), "houser2": Color(.30, .29, .29)}[n]; if n.begins_with("houser"): m.cull_mode = BaseMaterial3D.CULL_DISABLED''')
R('var flat := {','var flat := {"housep": [Color(.80, .77, .70), .9, 0], "houses": [Color(.36, .34, .31), .95, 0], "winglass": [Color(.05, .07, .09), .08, .2], ')
R('var fl := [["П", TOP]','var fl := [["П", TOP]')
R('((a[2] == 0 and a[5].begins_with("Л"))','((a[2] == 0 and a[5].begins_with("Л") and a[5][1].is_valid_int())')
R('проба 8','проба 9')
R('player.position = Vector3(-700, float(O.cars[1][2]) + .1, -57.0)','player.position = Vector3(-690, float(O.cars[1][2]) + .1, -57.0)')
# лес
i=s.index("	# лес, камни, дома\n"); j=s.index('	for c in _find("TERR__") + _find("SECT__")'); s=s[:i]+'	nature = Node3D.new(); add_child(nature); load("res://nature.gd").new().build(self, nature)\n'+s[j:]
R('for c in _find("TERR__") + _find("SECT__")','for c in _find("TERR__") + _find("SECT__") + _find("HSE") + _find("ROADS__") + _find("fence__")')
R('		for c in src: seg.add_child(c.duplicate())\n','		for c in src: seg.add_child(c.duplicate())\n		var tb := StaticBody3D.new(); seg.add_child(tb); var tc := CollisionShape3D.new(); var tp := ConcavePolygonShape3D.new(); tp.set_faces(tunc); tc.shape = tp; tb.add_child(tc)\n')
R("n.global_position.x < -1290 or n.global_position.x > 960 or absf(n.global_position.z + 200) > 860","n.global_position.x < -885 or n.global_position.x > 545 or n.global_position.z > 315 or n.global_position.z < -455")
R('func _find(prefix: String) -> Array: return (world.get_children() + world2.get_children()).filter(func(c): return String(c.name).begins_with(prefix))','func _find(prefix: String) -> Array: return (world.get_children() + world2.get_children()).filter(func(c): return String(c.name).begins_with(prefix) and not c.is_queued_for_deletion())')
# на улице рисовать только то, что над землёй, и ближние лампы
R('	if xr or vall or not under: if vkey != "all": vkey = "all"; _vis_all(xr)\n	if xr or vall or not under: return\n','''	if xr or vall:
		if vkey != "all": vkey = "all"; _vis_all(xr)
		return
	if not under:
		var ok_ := "out_%d_%d" % [floori(player.position.x / 5.0), floori(player.position.z / 5.0)]
		if vkey != ok_: vkey = ok_; _vis_out()
		return
''')
R('func _vis_step(under: bool):','''func _above(p: Vector3, me: Vector3) -> bool:              # видно ли снаружи
	if p.x < -640 or p.y > 96: return true
	return Vector2(p.x - me.x, p.z - me.z).length() < 9.0 and absf(p.y - me.y) < 14.0 and p.y > 30.0
func _vis_out():
	var me := player.position; var n := 0; var st := ""
	for q in O.stairs: if Vector2(me.x - q[0] - 2.0, -me.z - (q[1] + q[3]) / 2).length() < 22.0 and me.y > q[4] - 12.0: st = "st" + String(q[5]) + "_"
	for c in vnodes:
		var v := false
		if c.get_parent() == world: v = st != "" and String(c.name).begins_with(st)
		elif c.get_parent() == world2: v = true
		else: v = _above(c.global_position, me)
		if c.visible != v: c.visible = v
		n += int(v)
	world2.get_meta("tun").visible = me.x < -600; vstat.g = n; vstat.l = 0; vstat.s = 0
	for i in int(PV.nl): var l = lights[i]; var v2: bool = l.global_position.distance_to(me) < 75.0 and _above(l.global_position, me); l.visible = v2; vstat.l += int(v2)
func _vis_step(under: bool):''')
R("world.visible = under or xr; world2.visible = true;","world.visible = true; world2.visible = true;")
R('wp.x > -725.0','wp.x > -703.0') if 'wp.x > -725.0' in s else None
open('godot/main.gd','w').write(s)
t=open('bak8/autotest.gd').read()
a='[[-60, 60], [-300, 60], [-600, 60], [-650, 60], [-690, 60], [-718, 60], [-730, 60]]'; assert a in t; t=t.replace(a,'[[-60, 60], [-300, 60], [-600, 60], [-650, 60], [-690, 60], [-706, 60], [-719, 45], [-740, 6], [-770, -45]]')
open('godot/autotest.gd','w').write(t)
p=open('pvs.py').read()
if "'HSE'" not in p: p=p.replace("'SECT','parked')","'SECT','parked','HSE','ROADS','fence')"); open('pvs.py','w').write(p)
m=open('mkout9.py').read()
if 'GRASS=' not in m:
    m=m.replace("i,j=cut(\"G='TREE'\\n\",\"D8='/home\")","""R("ROCKS=[]; HOUSES=[]","GRASS=[]\\nfor x0,y0,x1,y1,z_,b_ in PL:\\n    g=np.c_[R.uniform(x0-24,x1+24,2600),R.uniform(y0-24,y1+24,2600)]; ing=np.zeros(len(g),bool)\\n    for a0_,b0_,a1_,b1_,*_q in PL: ing|=(g[:,0]>a0_-.3)&(g[:,0]<a1_+.3)&(g[:,1]>b0_-.3)&(g[:,1]<b1_+.3)\\n    dq_,iq_=L9.KD.query(g); ing|=dq_<L9.SP[iq_,3]+.75; ing|=(g[:,0]>-664)&(g[:,0]<-638)&(np.abs(g[:,1]-60)<11); g=g[~ing]; hh=HI(np.c_[g[:,1],g[:,0]]); GRASS+=[[round(float(a),2),round(float(b),2),round(float(h),2),round(float(R.uniform(0,6.28)),2),round(float(R.uniform(.7,1.5)),2)] for (a,b),h in zip(g,hh)]\\nprint('травы',len(GRASS))\\nROCKS=[]; HOUSES=[]"); R("trees=TREES,","trees=TREES,grass=GRASS,")\ni,j=cut("G='TREE'\\n","D8='/home")""")
    open('mkout9.py','w').write(m)
