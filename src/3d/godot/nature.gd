extends RefCounted
# деревья, трава: ближние — настоящие ветки, дальние — силуэты
var m
func _mat(tex: String, sc := .45, tint := Color.WHITE) -> StandardMaterial3D:
	var t := StandardMaterial3D.new(); t.albedo_texture = load("res://tex/%s.png" % tex); t.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR; t.alpha_scissor_threshold = sc; t.cull_mode = BaseMaterial3D.CULL_DISABLED; t.roughness = .95; t.metallic_specular = .1; t.albedo_color = tint; t.vertex_color_use_as_albedo = true
	t.backlight_enabled = true; t.backlight = Color(.07, .11, .03); t.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC; return t
func _quad(st: SurfaceTool, a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3):   # a,b — низ, c,d — верх
	var P := [a, b, c, a, c, d]; var U := [Vector2(0, 1), Vector2(1, 1), Vector2(1, 0), Vector2(0, 1), Vector2(1, 0), Vector2(0, 0)]
	for i in 6: st.set_normal(n); st.set_uv(U[i]); st.add_vertex(P[i])
func _fir(seed_: int) -> ArrayMesh:                       # ель: много коротких лап, каждая со своим наклоном
	var r := RandomNumberGenerator.new(); r.seed = seed_; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var H := 8.4; var L := 21
	for k in L:
		var t := float(k) / L; var y := .55 + pow(t, .92) * (H - 1.0); var R := lerpf(1.9, .22, pow(t, .9)) * r.randf_range(.9, 1.08); var n := 8 if t < .45 else (6 if t < .8 else 4); var a0 := r.randf() * TAU
		for i in n:
			var a := a0 + TAU * i / n + r.randf_range(-.28, .28); var q := R * r.randf_range(.72, 1.18); var o := Vector3(cos(a), 0, sin(a)); var s := Vector3(-sin(a), 0, cos(a)) * q * r.randf_range(.40, .52); var y1 := y + r.randf_range(-.16, .16); var dr := q * lerpf(.46, .05, t) + r.randf_range(-.06, .10); var tw := r.randf_range(-.16, .16) * q
			_quad(st, Vector3(0, y1, 0) - s * .8, Vector3(0, y1, 0) + s * .8, o * q + s + Vector3(0, y1 - dr + tw, 0), o * q - s + Vector3(0, y1 - dr - tw, 0), (o * .75 + Vector3.UP * .65).normalized())
	for i in 3: var a := PI * i / 3.0; var s := Vector3(cos(a), 0, sin(a)) * .30; _quad(st, Vector3(0, H - 1.3, 0) - s, Vector3(0, H - 1.3, 0) + s, Vector3(0, H + .1, 0) + s, Vector3(0, H + .1, 0) - s, Vector3(s.z, .5, -s.x).normalized())
	return st.commit()
func _broad(seed_: int) -> ArrayMesh:                     # лиственное: крона из отдельных ветвей-шапок
	var r := RandomNumberGenerator.new(); r.seed = seed_; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var C := [[Vector3(0, 6.5, 0), 1.25]]
	for i in 8: var a := TAU * i / 8.0 + r.randf_range(-.3, .3); var lo := i % 2; C.append([Vector3(cos(a) * r.randf_range(1.05, 1.65), (3.7 if lo else 5.1) + r.randf_range(-.4, .5), sin(a) * r.randf_range(1.05, 1.65)), r.randf_range(.85, 1.25)])
	for q0 in C:
		var c: Vector3 = q0[0]; var R: float = q0[1]
		for i in 13:
			var cz := 1.0 - 2.0 * (i + .5) / 13.0; var a := i * 2.39996 + r.randf() * .6; var rr := sqrt(1 - cz * cz); var o := Vector3(rr * cos(a), cz, rr * sin(a)); var p := c + o * R * r.randf_range(.45, .85) * Vector3(1, .8, 1); var ax := (o + Vector3(r.randf_range(-.6, .6), r.randf_range(-.6, .6), r.randf_range(-.6, .6))).normalized(); var u := ax.cross(Vector3.UP if absf(ax.y) < .9 else Vector3.RIGHT).normalized().rotated(ax, r.randf() * TAU); var v := ax.cross(u); var q := r.randf_range(.55, .85)
			_quad(st, p - u * q - v * q, p + u * q - v * q, p + u * q + v * q, p - u * q + v * q, ((p - Vector3(0, 4.4, 0)).normalized() + Vector3.UP * .45).normalized())
	return st.commit()
func _btrunk() -> ArrayMesh:                               # ствол с ветками
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var tube := func(a0: Vector3, b0: Vector3, r0: float, r1: float):
		var d := (b0 - a0).normalized(); var u := d.cross(Vector3.RIGHT if absf(d.x) < .8 else Vector3.UP).normalized(); var v := d.cross(u)
		for i in 6: var a := TAU * i / 6.0; var b := TAU * (i + 1) / 6.0; var A := u * cos(a) + v * sin(a); var B := u * cos(b) + v * sin(b); _quad(st, a0 + B * r0, a0 + A * r0, b0 + A * r1, b0 + B * r1, (A + B).normalized())
	tube.call(Vector3(0, -.6, 0), Vector3(.06, 2.7, 0), .22, .14); tube.call(Vector3(.06, 2.7, 0), Vector3(0, 6.2, .05), .14, .04)
	for i in 6: var a := TAU * i / 6.0 + .4; tube.call(Vector3(.05, 2.2 + i * .28, 0), Vector3(cos(a) * 1.35, 3.6 + i * .38, sin(a) * 1.35), .075, .025)
	return st.commit()
func _trunk(h: float, r0: float) -> ArrayMesh:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 7:
		var a := TAU * i / 7.0; var b := TAU * (i + 1) / 7.0; var A := Vector3(cos(a), 0, sin(a)); var B := Vector3(cos(b), 0, sin(b)); _quad(st, B * r0 * 1.25 - Vector3(0, .6, 0), A * r0 * 1.25 - Vector3(0, .6, 0), A * r0 * .35 + Vector3(0, h, 0), B * r0 * .35 + Vector3(0, h, 0), (A + B).normalized())
	return st.commit()
func _cross(w: float, h: float) -> ArrayMesh:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 2: var a := PI * .5 * i; var s := Vector3(cos(a), 0, sin(a)) * w; _quad(st, -s - Vector3(0, .15, 0), s - Vector3(0, .15, 0), s + Vector3(0, h, 0), -s + Vector3(0, h, 0), Vector3(0, 1, 0))
	return st.commit()
func _mm(mesh: Mesh, mat: Material, xs: Array, par: Node3D, b0: float, b1: float, shadow: bool, front: bool):
	if xs.is_empty(): return
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = mesh; mm.use_colors = true; mm.instance_count = xs.size(); var c := Vector3.ZERO
	for x in xs: c += x.origin
	c /= xs.size()
	for i in xs.size(): mm.set_instance_transform(i, Transform3D(xs[i].basis, xs[i].origin - c)); var hh := fposmod(sin(xs[i].origin.x * 3.17 + xs[i].origin.z * 7.71) * 9131.7, 1.0); mm.set_instance_color(i, Color(.78 + .5 * hh, .82 + .34 * hh, .80 + .18 * hh))
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.material_override = mat; mi.position = c; mi.layers = 1 << 18; mi.visibility_range_begin = b0; mi.visibility_range_end = b1; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if shadow else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; par.add_child(mi)
	if front: mi.add_to_group("front")
func build(main, par: Node3D):
	m = main; var fir := [_fir(1), _fir(2)]; var br := _broad(3); var ft := _trunk(7.2, .15); var bt := _btrunk(); var mf := _mat("fir", .4, Color(1.5, 1.5, 1.45)); var ml := _mat("leafc", .5, Color(1.25, 1.2, 1.1)); var bark: Material = m._mat("bark"); var ff := _mat("firfar", .4, Color(1.35, 1.35, 1.3)); var fl := _mat("leaffar", .4, Color(1.2, 1.15, 1.05)); var cf := _cross(2.0, 8.5); var cl := _cross(2.3, 8.0)
	var cells := {}
	for t in m.O.trees:
		var fr: bool = t[1] < 114 and t[0] > -703 and t[0] < 346; var hs := fposmod(sin(float(t[0]) * 12.9898 + float(t[1]) * 78.233) * 43758.5, 1.0); var kind := 2 if hs < .34 else int(hs * 10) % 2; var k := [floori(t[0] / 60.0), floori(t[1] / 60.0), fr, kind]
		if not cells.has(k): cells[k] = []
		cells[k].append(Transform3D(Basis(Vector3.UP, t[4]).scaled(Vector3(1, 1, 1) * float(t[3]) * Vector3(1.0 + .25 * hs, 1, 1.0 + .25 * hs)), Vector3(t[0], t[2], -t[1])))
	for k in cells:
		var b: bool = k[3] == 2; _mm(br if b else fir[k[3]], ml if b else mf, cells[k], par, 0, 130, true, k[2]); _mm(bt if b else ft, bark, cells[k], par, 0, 90, true, k[2]); _mm(cl if b else cf, fl if b else ff, cells[k], par, 130, 0, false, k[2])
	_grass(par)
var gmat: ShaderMaterial; var gmm: MultiMesh
func _grass(par: Node3D):
	var fl := FileAccess.get_file_as_bytes("res://hmap.bin"); var im := Image.create_from_data(1461, 801, false, Image.FORMAT_RF, fl); gmat = ShaderMaterial.new(); gmat.shader = load("res://grass.gdshader"); gmat.set_shader_parameter("hm", ImageTexture.create_from_image(im)); gmat.set_shader_parameter("gm", load("res://tex/grassm.png")); gmat.set_shader_parameter("tuft", load("res://tex/tuft.png"))
	gmm = MultiMesh.new(); gmm.transform_format = MultiMesh.TRANSFORM_3D; gmm.use_custom_data = true; gmm.mesh = _cross(.30, .42); gmm.instance_count = 60000; var r := RandomNumberGenerator.new(); r.seed = 5
	for i in gmm.instance_count: gmm.set_instance_transform(i, Transform3D()); gmm.set_instance_custom_data(i, Color(r.randf(), r.randf(), r.randf(), r.randf()))
	var mi := MultiMeshInstance3D.new(); mi.multimesh = gmm; mi.material_override = gmat; mi.custom_aabb = AABB(Vector3(-900, -60, -470), Vector3(1460, 400, 800)); mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.layers = 1 << 18; par.add_child(mi); mi.add_to_group("front")
func step(eye: Vector3, q: int): gmat.set_shader_parameter("eye", eye); gmm.visible_instance_count = [14000, 34000, 60000][q]
