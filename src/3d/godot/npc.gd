extends Node3D
# охранники на постах. Модели людей: Microsoft Rocketbox, лицензия MIT
var m; var list := []; var mats := {}; var t0 := 0.0; var seed_ := 7; var ready_ := false; var packs := {}
const FEMALE := ["sf", "bf2", "bf4", "f9", "f15", "d2", "cf"]
func _mat(n: String) -> Material:
	if mats.has(n): return mats[n]
	var s := StandardMaterial3D.new(); var f := "vest" if n == "npc_vest" else n
	if n.ends_with("opacity"): s.albedo_texture = load("res://npc/%s.png" % f); s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.cull_mode = BaseMaterial3D.CULL_DISABLED
	else: s.albedo_texture = load("res://npc/%s.jpg" % f)
	if ResourceLoader.exists("res://npc/%s_n.jpg" % f): s.normal_enabled = true; s.normal_texture = load("res://npc/%s_n.jpg" % f)
	s.cull_mode = BaseMaterial3D.CULL_DISABLED if n.begins_with("f") or n.begins_with("d") else s.cull_mode; s.roughness = .58 if n.ends_with("head") else (.5 if n.ends_with("pistol") else .82); s.metallic_specular = .35; mats[n] = s; return s
var blob: GradientTexture2D; var grp := {}; const SIT := .06
func _kind(k: String) -> PackedScene:
	if not packs.has(k): packs[k] = load("res://npc/%s.glb" % k)
	return packs[k]
var libs := {}
func _lib(f: bool) -> AnimationLibrary:                    # движения общие: мужские и женские
	if libs.has(f): return libs[f]
	var t: Node = _kind("sf" if f else "sm").instantiate(); var ap: AnimationPlayer = t.find_children("*", "AnimationPlayer", true, false)[0]; var L := AnimationLibrary.new()
	for a in ap.get_animation_list(): var A: Animation = ap.get_animation(a).duplicate(); A.loop_mode = Animation.LOOP_NONE if a in ["look", "look2", "sitlook"] else Animation.LOOP_LINEAR; L.add_animation(a, A)
	t.free(); libs[f] = L; return L
func build(mm):
	m = mm; blob = GradientTexture2D.new(); var g := Gradient.new(); g.colors = PackedColorArray([Color(0, 0, 0, .62), Color(0, 0, 0, .30), Color(0, 0, 0, 0)]); g.offsets = PackedFloat32Array([0, .45, 1]); blob.gradient = g; blob.fill = GradientTexture2D.FILL_RADIAL; blob.fill_from = Vector2(.5, .5); blob.fill_to = Vector2(1, .5); blob.width = 64; blob.height = 64
	for q in JSON.parse_string(FileAccess.get_file_as_string("res://npcs.json")):
		var n := AnimatableBody3D.new(); n.sync_to_physics = false; add_child(n); var i := list.size(); n.set_meta("npc", i); var yaw := deg_to_rad(q.a)
		var c := CollisionShape3D.new(); var cp := CapsuleShape3D.new(); cp.radius = .24; cp.height = 1.25 if q.m == "sit" else 1.75; c.shape = cp; c.position.y = cp.height / 2 + .02; n.add_child(c)
		var z: float = q.p[2] if q.p[2] != null else 0.0; n.position = Vector3(q.p[0], z, -q.p[1]); n.rotation.y = yaw
		if q.m == "sit": n.position += Vector3(-sin(yaw), 0, -cos(yaw)) * SIT      # таз ближе к краю сиденья: спина не уходит в спинку стула
		seed_ = (seed_ * 7919 + 104729) % 1000003
		var w := []; for v in q.w: w.append(Vector3(v[0], z, -v[1]))
		list.append({"q": q, "n": n, "sc": null, "out": q.p[2] == null, "ray": q.p[2] == null or q.has("ray"), "w": w, "wi": 0, "wait": float(seed_ % 50) / 10.0, "st": "", "t": float(seed_ % 90) / 10.0, "yaw": yaw, "home": yaw, "vis": false, "fem": q.k in FEMALE, "say": 0.0, "sd": seed_, "gone": 0.0, "mul": 1.0})
	for k in packs.keys(): pass
	for k in list: _kind(k.q.k)
	_lib(true); _lib(false); _ground.call_deferred()
func _spawn(x):
	var q = x.q; var sc: Node3D = _kind(q.k).instantiate(); sc.rotation.y = PI; x.n.add_child(sc); x.sc = sc; x.me = sc.find_children("*", "MeshInstance3D", true, false); x.st = ""
	for a in sc.find_children("*", "AnimationPlayer", true, false): a.get_parent().remove_child(a); a.free()
	var ap := AnimationPlayer.new(); sc.add_child(ap); ap.root_node = ap.get_path_to(sc); ap.add_animation_library("", _lib(x.fem)); x.ap = ap; var sk: Skeleton3D = sc.find_children("*", "Skeleton3D", true, false)[0]
	for e in x.me:
		for k in e.mesh.get_surface_count(): e.set_surface_override_material(k, _mat(e.mesh.surface_get_material(k).resource_name))
		e.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; e.custom_aabb = AABB(Vector3(-.8, -.1, -.8), Vector3(1.6, 2.1, 1.6))
	x.hd = load("res://npc_head.gd").new(); sk.add_child(x.hd)
	if q.m != "sit": var d := Decal.new(); d.size = Vector3(.95, .5, .75); d.position.y = .05; d.texture_albedo = blob; d.upper_fade = .1; d.lower_fade = .1; d.distance_fade_enabled = true; d.distance_fade_begin = 18; d.distance_fade_length = 6; sc.add_child(d)
	_play(x, {"sit": "sit", "talk": "talk", "listen": "listen"}.get(q.m, "idle"), 0.0); ap.speed_scale = .92 + float(x.sd % 17) / 100.0; ap.seek(fmod(float(x.sd % 977) / 40.0, ap.current_animation_length), true)
func _drop(x): x.sc.queue_free(); x.sc = null; x.st = ""
func _groups():                                            # комната каждого человека: рисуем его, только если видна сама комната
	var ix := {}; for i in m.PV.groups.size(): ix[m.PV.groups[i]] = i
	for x in list: if x.q.has("g") and ix.has(x.q.g) and m.vgroups[ix[x.q.g]].size() > 0: x.gn = m.vgroups[ix[x.q.g]][0]
func _ground():                                           # высота постов снаружи берётся с поверхности
	await get_tree().physics_frame; await get_tree().physics_frame; await get_tree().physics_frame
	_groups()
	for x in list:
		if x.ray: var y = _gy(x.n.position, 200.0 if x.out else 1.0); if y != null: x.n.position.y = y
	ready_ = true
func _gy(p: Vector3, up: float):
	var ex := [m.player.get_rid()]; for x in list: ex.append(x.n.get_rid())
	if up < 50.0:
		var r := PhysicsRayQueryParameters3D.create(p + Vector3.UP * up, p + Vector3.DOWN * 3.0); r.exclude = ex; var h := get_world_3d().direct_space_state.intersect_ray(r); return h.position.y if h else null
	var r2 := PhysicsRayQueryParameters3D.create(Vector3(p.x, 175.0 if p.x > -100 else 1.2, p.z), Vector3(p.x, -30.0, p.z)); r2.exclude = ex; var h2 := get_world_3d().direct_space_state.intersect_ray(r2); return h2.position.y if h2 else null
func _play(x, a: String, bl := .35):
	if not x.ap.has_animation(a): a = {"breathe": "idle", "look2": "look", "stroll": "walk", "sitlook": "sit", "work": "idle"}.get(a, "idle")
	if x.st == a and x.ap.is_playing(): return
	x.st = a; x.ap.play(a, bl)
func talk(i: int): var x = list[i]; m.say(x.q.s); m.msg_t = 5.0; x.say = 5.0
func step(dt: float):
	if not ready_: return
	var p: Vector3 = m.player.position; t0 += dt; var chk := t0 > .1; var born := 0; if chk: t0 = 0.0
	for x in list:
		var n: AnimatableBody3D = x.n; var d := p - n.position; var far := Vector2(d.x, d.z).length()
		if chk:
			var lim: float = 130.0 if (x.out or n.position.y > 96.0 or n.position.x < -640.0) and m.outk > .5 else 48.0
			var v: bool = far < lim and (absf(d.y) < 4.5 or m.outk > .5 and (x.out or n.position.y > 96.0) and absf(d.y) < 40.0) and not m.xr
			if v and x.has("gn") and m.outk < .5: v = x.gn.visible
			if v and x.sc == null: if born < 3: _spawn(x); born += 1
			else: v = false if x.sc == null else v
			if v: x.gone = 0.0
			elif x.sc != null: x.gone += .1; if x.gone > 6.0 or far > lim + 25.0: _drop(x)
			x.vis = v and x.sc != null; if x.sc != null: x.sc.visible = x.vis; x.ap.active = x.vis; x.hd.active = x.vis
			if x.vis:
				var sh: bool = m.outk > .5 and far < 45.0 and (x.out or x.q.has("sun"))
				if x.get("sh") != sh: x.sh = sh; for q in x.me: q.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if sh else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		x.say = maxf(0.0, x.say - dt); var near: bool = far < 2.6 and absf(d.y) < 1.2; var walk := false
		if x.w.size() > 1 and not (far < 1.5 and absf(d.y) < 1.2) and x.say <= 0.0:                       # обход
			if x.wait > 0.0: x.wait -= dt
			else:
				var tg: Vector3 = x.w[x.wi]; var e := Vector2(tg.x - n.position.x, tg.z - n.position.z)
				if e.length() < .15:
					x.wi += 1
					if x.wi >= x.w.size():
						if x.q.m == "loop": x.wi = 0
						else: x.w.reverse(); x.wi = 1
						x.wait = 5.0; if x.sc != null: _play(x, "look")
				else:
					walk = true; var ty := atan2(-e.x, -e.y); var df := wrapf(ty - x.yaw, -PI, PI); x.yaw += clampf(df, -dt * 2.6, dt * 2.6); n.rotation.y = x.yaw
					if absf(df) < .5: var s := (1.2 if x.fem else 1.0) * dt; n.position.x += e.normalized().x * s; n.position.z += e.normalized().y * s
					if x.ray and (x.vis or chk): var y = _gy(n.position, 1.0); if y != null: n.position.y = lerpf(n.position.y, y, .3)
		if not x.vis: continue
		if walk: _play(x, "walk", .25)
		elif x.q.m in ["talk", "listen"]: _play(x, x.q.m)
		elif x.q.m == "sit":
			x.t -= dt
			if x.t < 0.0: x.t = 14.0 + fmod(float(n.get_index()) * 3.7, 9.0); _play(x, "sitlook")
			elif not x.ap.is_playing(): _play(x, "sit", .5)
		else:
			x.t -= dt
			if x.st == "walk": _play(x, "idle")
			if x.t < 0.0: x.t = 9.0 + fmod(float(n.get_index()) * 2.9, 8.0); _play(x, "look" if int(x.t * 7) % 2 == 0 else "look2")
			elif not x.ap.is_playing(): _play(x, "idle", .5)
			var hy: float = atan2(-d.x, -d.z) if near and x.w.size() > 1 else (x.home if x.w.size() < 2 else x.yaw)
			if x.w.size() < 2 or near: x.yaw += clampf(wrapf(hy - x.yaw, -PI, PI), -dt * 1.8, dt * 1.8); n.rotation.y = x.yaw
		var a := 0.0; var pt := 0.0
		if far < 4.5 and far > .4 and absf(d.y) < 1.5:
			var r := wrapf(atan2(-d.x, -d.z) - n.rotation.y, -PI, PI)
			if absf(r) < 1.7: a = clampf(r, -1.05, 1.05); pt = clampf(-atan2(d.y + (.0 if x.q.m != "sit" else .45), far), -.35, .35)
		x.hd.ang = lerpf(x.hd.ang, a, 1.0 - exp(-dt * 5.0)); x.hd.pit = lerpf(x.hd.pit, pt, 1.0 - exp(-dt * 5.0))
