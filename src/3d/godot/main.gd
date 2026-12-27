extends Node3D
const EYE := 1.64
var D: Dictionary
var mats := {}
var world: Node3D
var player: CharacterBody3D
var cam: Camera3D
var ray: RayCast3D
var torch: SpotLight3D
var doors := {}
var lifts := []
var posts: Node3D
var lights := []
var leaks := -1
var cryo
var npc
var ngen
var leakw := []
var PV: Dictionary; var vgroups := []; var vcells := {}; var vlamps := {}; var vnodes := []; var vkey := ""; var vall := false; var vstat := {"g": 0, "l": 0, "s": 0, "miss": 0}; var smat := {}; var smesh := {}; var gpu := 0.0; var auto_t := 0.0; var auto_on := true
var env: Environment
var ui := {}
var yaw := 0.0
var pitch := 0.0
var sens := 0.0022
var bob := 0.0
var step_acc := 0.0
var jump_q := 0.0
var steps_on := true
var quality := 1
var paused := false
var O; var world2; var nature: Node3D; var sun: DirectionalLight3D; var outk := 0.0; var gates := []; var cars := []; var drive = null; var look := Vector2.ZERO; var third := false; var xr := false; var xcam: Camera3D; var xlab: Node3D; var xo := Vector3(.42, .34, 420); var tunc: PackedVector3Array; var tmat: ShaderMaterial
const TOP := 108.0
var auto_move: Variant = null      # для автоматической проверки
var snd := {}
var msg_t := 0.0

func V(a) -> Vector3: return Vector3(a[0], a[2], -a[1])
func _tex(n): return load("res://tex/%s.png" % n)

func _mat(n: String) -> Material:
	if mats.has(n): return mats[n]
	if n == "terrain":
		tmat = ShaderMaterial.new(); tmat.shader = load("res://terrain.gdshader"); for q in [["rock", "rock_a"], ["grass", "grass_a"], ["duff", "floor_a"], ["scree", "scree_a"], ["rock_n", "rock_n"], ["grass_n", "grass_n"], ["maskn", "maskn"], ["maskf", "maskf"]]: tmat.set_shader_parameter(q[0], _tex(q[1]))
		tmat.set_shader_parameter("airn", _tex("airn")); tmat.set_shader_parameter("airf", _tex("airf")); mats[n] = tmat; return tmat
	var m := StandardMaterial3D.new()
	var cl := {"marblew": ["marblew", 1.7, .12, Color(1, 1, 1)], "marbleb": ["marbleb", 1.5, .10, Color(1, 1, 1)], "marbler": ["marbler", 1.6, .16, Color(1, 1, 1)], "oak": ["oak", 1.0, .38, Color(1, 1, 1)], "parquet": ["oak", .8, .45, Color(1.0, 1.05, 1.0)], "runner": ["carpet", .35, 1.0, Color(1.35, .20, .19)], "rug": ["carpet", .35, 1.0, Color(.35, .75, .55)], "carpetg": ["carpet", .5, 1.0, Color(.55, .85, 1.25)], "plinth": ["concrete", 1.8, .85, Color(.62, .60, .56)]}
	var cf := {"plaster": [Color(.86, .81, .70), .75, 0.0], "gold": [Color(.62, .42, .17), .34, .35], "leather": [Color(.17, .055, .03), .38, 0.0], "tilew": [Color(.84, .85, .80), .14, 0.0], "epoxyg": [Color(.40, .44, .40), .25, 0.0], "facade": [Color(.83, .77, .64), .9, 0.0]}
	var cg := {"opal": [Color(1, .86, .66), 2.4], "shade": [Color(1, .84, .60), 1.3], "greenglass": [Color(.05, .42, .16), .8]}
	if cl.has(n):
		var c = cl[n]; m.albedo_texture = _tex(c[0] + "_a"); m.albedo_color = c[3]; m.roughness = c[2]; m.uv1_triplanar = true; m.uv1_triplanar_sharpness = 12.0; m.uv1_scale = Vector3.ONE / c[1]; m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
		if c[0] in ["oak", "carpet", "concrete"]: m.normal_enabled = true; m.normal_texture = _tex(c[0] + "_n"); m.normal_scale = .5
		if n == "oak": m.metallic_specular = .45; m.clearcoat_enabled = true; m.clearcoat = .35; m.clearcoat_roughness = .25
		mats[n] = m; return m
	if cf.has(n): m.albedo_color = cf[n][0]; m.roughness = cf[n][1]; m.metallic = cf[n][2]; mats[n] = m; return m
	if cg.has(n): m.albedo_color = cg[n][0]; m.emission_enabled = true; m.emission = cg[n][0]; m.emission_energy_multiplier = cg[n][1]; mats[n] = m; return m
	if n == "crystal": m.albedo_color = Color(.9, .95, 1, .55); m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.roughness = .03; m.emission_enabled = true; m.emission = Color(1, .85, .6); m.emission_energy_multiplier = .5; mats[n] = m; return m
	var tx := {"concrete": ["concrete", 3.0], "walnut": ["walnut", 1.4], "terrazzo": ["terrazzo", 1.2], "rubber": ["rubber", 1.0], "acoustic": ["acoustic", 0.6], "steel": ["steel", 0.35], "asphalt": ["asphalt", 1.6], "darksteel": ["steel", 0.35], "seat": ["carpet", 0.35], "chair": ["carpet", 0.3], "carpet": ["carpet", 0.8], "shot": ["shot", 2.4], "galv": ["galv", 0.55], "alu": ["steel", 0.9], "floorc": ["floorc", 3.6], "inox": ["inox", 2.0], "epoxy": ["epoxy", 4.0], "paving": ["concrete", 1.5], "section": ["shot", 40.0], "drain": ["galv", 2.2], "gravel": ["scree", 1.9], "housew": ["walnut", 2.6], "houset": ["walnut", 2.2], "houseb": ["walnut", 3.0], "houser": ["tile", 2.0], "houser2": ["tile", 2.0]}
	var flat := {"housep": [Color(.80, .77, .70), .9, 0], "houses": [Color(.36, .34, .31), .95, 0], "winglass": [Color(.05, .07, .09), .08, .2], "cream": [Color(.80, .74, .60), .5, 0], "creamtop": [Color(.86, .82, .71), .28, 0], "lampbody": [Color(.80, .74, .60), .5, 0], "creamgreen": [Color(.62, .69, .60), .5, 0], "greenstripe": [Color(.12, .30, .22), .5, 0], "raised": [Color(.46, .48, .48), .42, 0], "railtop": [Color(.62, .61, .58), .25, .9], "pcb": [Color(.05, .22, .12), .4, 0], "snow": [Color(.80, .84, .90), .75, 0], "flagblue": [Color(.06, .14, .34), .8, 0], "carpaint": [Color(.88, .87, .82), .22, .1], "bark": [Color(.10, .065, .04), .9, 0], "fir": [Color(.030, .070, .040), .9, 0], "snowfir": [Color(.055, .115, .050), .9, 0], "rockm": [Color(.30, .29, .27), .95, 0], "housew": [Color(.42, .33, .24), .85, 0], "houser": [Color(.27, .19, .15), .8, 0], "snowroof": [Color(.84, .87, .92), .8, 0], "gravel": [Color(.42, .41, .40), .95, 0], "larch": [Color(.34, .20, .105), .75, 0], "modelgreen": [Color(.55, .60, .50), .8, 0], "slate": [Color(.10, .12, .14), .7, 0], "brass": [Color(.78, .56, .27), .28, 1], "black": [Color(.018, .018, .02), .38, 0], "steelpaint": [Color(.33, .38, .40), .45, .2], "consgrey": [Color(.36, .40, .40), .45, .1], "armor": [Color(.30, .36, .35), .42, .35], "red": [Color(.55, .04, .03), .35, 0], "yellow": [Color(.62, .43, .06), .55, 0], "white": [Color(.8, .8, .78), .6, 0], "leaf": [Color(.07, .20, .06), .5, 0], "soil": [Color(.05, .035, .025), .95, 0], "paper": [Color(.85, .83, .76), .8, 0], "paper2": [Color(.55, .68, .72), .8, 0], "binder": [Color(.08, .16, .28), .5, 0], "binder2": [Color(.14, .28, .18), .5, 0], "pipeblue": [Color(.10, .24, .40), .38, .1], "pipered": [Color(.30, .045, .035), .4, .1], "pipegrey": [Color(.55, .56, .55), .35, .3], "pipeyellow": [Color(.72, .50, .06), .4, .1], "cable1": [Color(.25, .05, .04), .6, 0], "cable2": [Color(.06, .10, .22), .6, 0], "duct": [Color(.62, .64, .65), .34, .85]}
	var glow := {"glow_warm": Color(1, .83, .60), "glow_neutral": Color(1, .93, .82), "glow_cool": Color(.86, .94, 1), "glow_green": Color(.15, 1, .35), "glow_amber": Color(1, .55, .08), "glow_red": Color(1, .06, .03), "creamglow": Color(1, .9, .7)}
	if tx.has(n):
		var t = tx[n]
		m.albedo_texture = _tex(t[0] + "_a"); if t[0] in ["scree", "tile"]: m.roughness = .92
		else: m.roughness_texture = _tex(t[0] + "_r"); m.roughness = 1.0
		m.normal_enabled = true; m.normal_texture = _tex(t[0] + "_n"); m.normal_scale = .8
		m.uv1_triplanar = true; m.uv1_triplanar_sharpness = 8.0; m.uv1_scale = Vector3.ONE / t[1]
		m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
		if n == "steel": m.metallic = .8; m.normal_scale = .10; m.albedo_color = Color(1.25, 1.25, 1.24)
		if n == "shot": m.normal_scale = 1.0; m.metallic_specular = .3
		if n == "galv": m.metallic = .25; m.normal_scale = .2; m.albedo_color = Color(.92, .93, .94)
		if n == "alu": m.metallic = .55; m.normal_scale = .06; m.albedo_color = Color(1.05, 1.05, 1.03)
		if n == "drain": m.metallic = .1; m.normal_scale = .2; m.albedo_color = Color(.62, .62, .60)
		if n == "inox": m.metallic = .55; m.normal_scale = .05; m.albedo_color = Color(1.35, 1.36, 1.38)
		if n == "epoxy": m.normal_scale = .25; m.metallic_specular = .6
		if n == "walnut": m.normal_scale = .25
		if n == "rubber": m.albedo_color = Color(2.6, 2.9, 3.1)
		if n == "darksteel": m.metallic = .6; m.normal_scale = .10; m.albedo_color = Color(.5, .53, .56)
		if n == "seat": m.albedo_color = Color(4.2, 2.0, 1.2)
		if n == "carpet": m.albedo_color = Color(1.3, 1.85, 2.1)
		if n == "chair": m.albedo_color = Color(1.3, 1.9, 2.2)
		if n == "terrazzo": m.metallic_specular = .55
		if n == "gravel": m.albedo_color = Color(1.05, .98, .86)
		if n.begins_with("house"): m.normal_scale = .5 if n.begins_with("houser") else .3; m.metallic_specular = .2; m.albedo_color = {"housew": Color(.85, .75, .62), "houset": Color(1.5, 1.35, 1.1), "houseb": Color(.5, .47, .44), "houser": Color(.42, .24, .18), "houser2": Color(.30, .29, .29)}[n]; if n.begins_with("houser"): m.cull_mode = BaseMaterial3D.CULL_DISABLED
	elif n == "glass":
		m.albedo_color = Color(.75, .88, .86, .10); m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.roughness = .03; m.metallic_specular = .25; m.specular_mode = BaseMaterial3D.SPECULAR_DISABLED; m.cull_mode = BaseMaterial3D.CULL_DISABLED
	elif n == "gratem":
		m.albedo_texture = _tex("grate_a"); m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR; m.uv1_triplanar = true; m.uv1_scale = Vector3.ONE * 1.6; m.metallic = .6; m.roughness = .5
	elif glow.has(n):
		m.albedo_color = glow[n]; m.emission_enabled = true; m.emission = glow[n]; m.emission_energy_multiplier = {"glow_green": 2.0, "creamglow": .15}.get(n, 2.6)
	elif flat.has(n):
		var f = flat[n]; m.albedo_color = f[0]; m.roughness = f[1]; m.metallic = f[2]
		if n in ["cream", "creamgreen", "armor", "consgrey", "steelpaint"]:
			m.normal_enabled = true; m.normal_texture = _tex("paint_n"); m.normal_scale = .35; m.uv1_triplanar = true; m.uv1_scale = Vector3.ONE * 1.5
		if n == "leaf": m.cull_mode = BaseMaterial3D.CULL_DISABLED; m.backlight_enabled = true; m.backlight = Color(.1, .2, .05)
	else: m.albedo_color = Color.MAGENTA; push_error("нет материала " + n)
	mats[n] = m; return m

func _ready():
	D = JSON.parse_string(FileAccess.get_file_as_string("res://world.json")); O = JSON.parse_string(FileAccess.get_file_as_string("res://out.json"))
	var ns: int = O.signs.size() - int(O.ntun) - int(O.ncar); O.tsigns = O.signs.slice(ns, ns + int(O.ntun)); O.csigns = O.signs.slice(ns + int(O.ntun)); D.signs += O.signs.slice(0, ns)
	for k in ["cols", "lights", "doors", "posts", "areas", "ramps"]: D[k] += O[k]
	PV = JSON.parse_string(FileAccess.get_file_as_string("res://pvs.json"))
	for n in ["step", "door", "slide", "ding", "beep", "deny", "hum"]: snd[n] = load("res://%s.wav" % n)
	_environment(); _world(); _lights(); _signs(); _doors(); _lifts(); _player(); _ui(); _posts(); _outer(); _vis_build(); cryo = load("res://cryo.gd").new(); add_child(cryo); cryo.build(self); npc = load("res://npc.gd").new(); add_child(npc); npc.build(self); _npc_labels(); _leak.call_deferred()
	set_quality(1); RenderingServer.viewport_set_measure_render_time(get_viewport().get_viewport_rid(), true)
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		var t = load("res://autotest.gd")
		if t: var n = Node.new(); n.set_script(t); n.set("m", self); n.set("args", a); add_child(n)
	else: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED

func _environment():
	env = Environment.new(); env.background_mode = Environment.BG_COLOR; env.background_color = Color(.01, .01, .012)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; env.ambient_light_color = Color(1, .93, .84); env.ambient_light_energy = .16
	env.tonemap_mode = Environment.TONE_MAPPER_AGX; env.tonemap_exposure = 1.15; env.tonemap_white = 6.0
	env.ssao_enabled = true; env.ssao_radius = .7; env.ssao_intensity = 2.2; env.ssao_power = 1.6
	env.glow_enabled = true; env.glow_intensity = .35; env.glow_bloom = .03; env.glow_hdr_threshold = 1.4
	var we := WorldEnvironment.new(); we.environment = env; add_child(we)

func _world():
	world = load("res://world.glb").instantiate(); add_child(world); world2 = load("res://out.glb").instantiate(); add_child(world2)
	for c in world.find_children("*", "MeshInstance3D", true, false) + world2.find_children("*", "MeshInstance3D", true, false):
		for i in c.mesh.get_surface_count(): c.set_surface_override_material(i, _mat(c.mesh.surface_get_material(i).resource_name))
		if String(c.name).begins_with("TERR"): c.layers = 1 << 18              # гора не попадает в тени комнатных ламп
		if String(c.name).begins_with("sov") and not String(c.name).begins_with("sovx") and not String(c.name).begins_with("sovd"): c.layers = 2 | _roombit(String(c.name))      # комнаты совета: не участвуют в тени солнца, снимаются зеркальными пробами
		if String(c.name).begins_with("vr") or String(c.name).begins_with("visit"): c.layers = _roombit(String(c.name)); if not (String(c.name).begins_with("vrs") or String(c.name).begins_with("visit")): c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if "glass" in c.name or "glow_" in c.name or "lampbody" in c.name or c.name.contains("crystal") or c.name.contains("opal") or c.name.contains("shade") or (String(c.name).begins_with("sov") and ["gold", "binder", "paper", "red", "black", "leaf", "pcb", "consgrey", "creamtop", "white"].any(func(k): return k in c.name)): c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var sb := StaticBody3D.new(); add_child(sb)
	var ci: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://coll.json")); var fb := FileAccess.open("res://coll.bin", FileAccess.READ)
	for k in ci:                    # столкновения из видимой геометрии (fixglb.py)
		fb.seek(int(ci[k][0])); var fl := fb.get_buffer(int(ci[k][1]) * 12).to_float32_array(); var pv := PackedVector3Array(); pv.resize(int(ci[k][1]))
		for q in int(ci[k][1]): pv[q] = Vector3(fl[q * 3], fl[q * 3 + 1], fl[q * 3 + 2])
		if k == "TUN": tunc = pv; continue
		var cb := StaticBody3D.new(); cb.name = "coll_" + k; add_child(cb); var cc := CollisionShape3D.new(); var cp := ConcavePolygonShape3D.new(); cp.set_faces(pv); cc.shape = cp; cb.add_child(cc)
	for b in O.tcol: _shape(sb, Vector3((b[0] + b[3]) / 2, (b[2] + b[5]) / 2, -(b[1] + b[4]) / 2), Vector3(b[3] - b[0], b[5] - b[2], b[4] - b[1]))
	for r in D.xramps + O.xr:  # пандусы вдоль x
		var cs := CollisionShape3D.new(); var p := ConvexPolygonShape3D.new(); var pts := PackedVector3Array()
		for y in [r[1], r[4]]: for q in [[r[0], r[2]], [r[3], r[5]]]: for dz in [0.0, -.2]: pts.append(Vector3(q[0], q[1] + dz, -y))
		p.points = pts; cs.shape = p; sb.add_child(cs)
	for w in D.xwalls:
		var c2 := CollisionShape3D.new(); var p2 := ConvexPolygonShape3D.new(); var pt2 := PackedVector3Array(); var r = D.xramps[0]
		for y in [w[1] - .03, w[1] + .03]: for q in [[w[0], 0.0], [w[2], r[5]]]: for dz in [0.0, 1.15]: pt2.append(Vector3(q[0], q[1] + dz, -y))
		p2.points = pt2; c2.shape = p2; sb.add_child(c2)
	for r in D.ramps:   # пандусы под ступенями: чуть выше кромок, верх заходит на площадку, чтобы не цепляться за её край
		var dn: float = signf(r[4] - r[1]) * (1.0 if r[5] >= r[2] else -1.0); var top := [r[4], r[5]] if r[5] >= r[2] else [r[1], r[2]]; var bot := [r[1], r[2]] if r[5] >= r[2] else [r[4], r[5]]; var up := .02
		for part in [[[bot[0], bot[1]], [top[0], top[1] + up]], [[top[0] - dn * .05, top[1] - .06], [top[0], top[1] + up], [top[0] + dn * .30, top[1] + .002]]]:
			var cs := CollisionShape3D.new(); var p := ConvexPolygonShape3D.new(); var pts := PackedVector3Array()
			for x in [r[0], r[3]]: for q in part: for dz in [0.0, -.2]: pts.append(Vector3(x, q[1] + dz, -q[0]))
			p.points = pts; cs.shape = p; sb.add_child(cs)

func _shape(body, pos, size) -> CollisionShape3D:
	var c := CollisionShape3D.new(); var s := BoxShape3D.new(); s.size = size; c.shape = s; c.position = pos; body.add_child(c); return c

var LC := {"warm": Color(1, .80, .58), "neutral": Color(1, .90, .77), "cool": Color(.84, .92, 1), "screen": Color(.55, .85, .8)}
func _roombit(n: String) -> int:                       # у каждой комнаты совета свой слой света: лампа светит только в своей комнате
	var g := n.get_slice("__", 0); if g.begins_with("v"): return 1 << 19 if g == "vrs" else 1 << (2 + (12 if g == "visit" else int(g.substr(2))))      # центр посетителей: тот же приём
	if g == "sova" or g == "sov": return 1 << 19
	var k := int(g.substr(3)); return 1 << (2 + int({16: 9, 17: 10, 18: 6, 19: 5, 20: 7, 21: 2, 22: 3}.get(k, k)))   # пары комнат с общим слоем далеко друг от друга
func _light(l, par):
	var o := OmniLight3D.new(); o.position = V(l.p); o.light_color = LC[l.c]; o.light_energy = l.e * 1.5; o.omni_range = l.r * 1.15; o.omni_attenuation = 1.1
	o.shadow_caster_mask = 0xFFFFF & ~(1 << 18); o.light_size = 0.0; o.shadow_enabled = l.sh; o.shadow_bias = .04; o.shadow_normal_bias = 1.5; o.shadow_blur = 1.6; o.light_specular = .6
	var fr: float = 60.0 if l.has("far") else 26.0; o.distance_fade_enabled = true; o.distance_fade_begin = fr; o.distance_fade_shadow = fr * .7; o.distance_fade_length = 6
	if String(l.get("g", "")).begins_with("sov") and l.g != "sovx":
		o.light_cull_mask = 1 | _roombit(l.g) | (1 << 19 if String(l.g) in ["sov0", "sov12"] else 0); o.shadow_caster_mask = 2
	if String(l.get("g", "")).begins_with("vr") or String(l.get("g", "")) == "visit": o.light_cull_mask = 1 | _roombit(l.g) | 1 << 19; o.set_meta("own", 1); o.shadow_caster_mask = 1 | 1 << 14
	if l.has("scr"): o.light_specular = 0.0
	o.set_meta("sh", l.sh); o.set_meta("scr", l.has("scr")); par.add_child(o); lights.append(o)

# свет не должен проходить сквозь стены: лампа, чьи лучи достают соседнее помещение, получает тени
func fix_leaks() -> int:
	var sp := get_world_3d().direct_space_state; var n := 0
	for l in lights:
		if l.get_meta("sh") or l.has_meta("own") or l.get_parent() != self or l.global_position.y > 96.0: continue
		var p: Vector3 = l.global_position; var w := 0.0; var rg: float = l.omni_range
		for k in 160:
			var cz := 1.0 - 2.0 * (k + .5) / 160.0; var ph := k * 2.399963; var rr := sqrt(1.0 - cz * cz); var dir := Vector3(rr * cos(ph), cz, rr * sin(ph)); var from := p; var hits := 0
			while hits < 6:
				var h := sp.intersect_ray(PhysicsRayQueryParameters3D.create(from, p + dir * rg)); if h.is_empty(): break
				var d: float = p.distance_to(h.position); hits += 1
				if hits > 1 and d - p.distance_to(from) > .35: w += l.light_energy * pow(1.0 - pow(d / rg, 4.0), 2.0) * pow(maxf(d, .5), -1.1) * maxf(0.0, -h.normal.dot(dir)); break
				from = h.position + dir * .02
		leakw.append(w / 160.0)
		if w / 160.0 > .012: l.set_meta("sh", true); l.shadow_enabled = quality > 0; l.distance_fade_shadow = minf(l.distance_fade_shadow, 15.0); n += 1
	return n

func _leak(): await get_tree().physics_frame; await get_tree().physics_frame; leaks = fix_leaks()

func _lights():
	for l in D.lights: _light(l, self)
	for b in [[38, 49, 6, 35.8, 21.6, 10.8], [38, 35, 12, 35.8, 5.6, 4.9], [17, 46, 12, 5.8, 27.8, 3.3], [63.6, 54, 12, 15, 11.7, 3.9], [67, 69, 12, 9.8, 9.8, 3.2], [59, 69, 12, 5.8, 9.8, 3.2], [48, 69, 12, 15.8, 9.8, 3.2], [59.6, 54, 6, 7, 11.7, 3.4], [43, 62, 12, 57.8, 3.9, 3.0], [38, 62, 6, 35.8, 3.9, 3.0], [84, 55, 12, 11.9, 9.9, 3.6], [86, 62, 12, 27.9, 3.9, 3.0], [78, 62, 6, 43.9, 3.9, 3.0], [44, 94, 0, 47.8, 23.8, 17.0], [44, 79, 6, 47.8, 5.9, 3.4], [86, 52.6, 6, 15.9, 9.2, 3.45], [79, 60, -.2, 41.8, 8, 5.9], [37, 60, -.2, 41.8, 8, 5.9], [97, 54, 12, 13.7, 11.7, 3.7], [99, 69, 12, 13.7, 9.7, 3.5], [67.2, 57.2, 6, 7.7, 5.4, 3.45], [67.2, 51.2, 6, 7.7, 6.2, 3.45], [102, 54, 6, 15.7, 11.7, 3.45]] + D.probes:
		var p := ReflectionProbe.new(); p.position = Vector3(b[0], b[2] + b[5] / 2, -b[1]); p.size = Vector3(b[3] + .3, b[5] + .3, b[4] + .3); p.box_projection = true; p.interior = true
		p.ambient_mode = ReflectionProbe.AMBIENT_COLOR; p.ambient_color = Color(1, .9, .78) if b[2] > 0 else Color(.95, .95, .95); p.ambient_color_energy = .34 if b[2] > 0 else .22; p.max_distance = 40; p.origin_offset = Vector3(0, -.2, 0); p.intensity = .8; add_child(p)

func _sign(s, par):
	var q := MeshInstance3D.new(); var sk := "%.3f_%.3f" % [s.w, s.h]
	if not smesh.has(sk): var m := QuadMesh.new(); m.size = Vector2(s.w, s.h); smesh[sk] = m
	q.mesh = smesh[sk]; q.position = V(s.p); q.rotation.y = deg_to_rad(s.a); q.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var mk := "%s_%.2f" % [s.key, s.emit]
	if not smat.has(mk):
		var t := StandardMaterial3D.new(); var tex = load("res://sign/%s.png" % s.key); t.albedo_texture = tex; t.roughness = .4; t.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
		if s.key.begins_with("clock") or (s.key.length() == 3 and s.key.left(2) in ["no", "he", "n2"] and s.key[2] in "123") or s.key.begins_with("st_") or s.key in ["emblem", "desk", "lockers", "hallname", "vishead", "sovhead", "carlogo"]: t.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		if s.emit > 0: t.emission_enabled = true; t.emission_texture = tex; t.emission_energy_multiplier = minf(s.emit, 1.15); if s.emit >= .9: t.albedo_color = Color(.08, .08, .08); t.metallic_specular = .12
		smat[mk] = t
	q.material_override = smat[mk]; par.add_child(q); q.set_meta("g", s.get("g", ""))
	if s.has("dyn"):
		q.visible = false; var l := Label3D.new(); l.position = V(s.p) + Vector3(sin(deg_to_rad(s.a)), 0, cos(deg_to_rad(s.a))) * .012; l.rotation.y = deg_to_rad(s.a); l.font_size = 96; l.pixel_size = .0014; l.modulate = Color(1, .5, .15); l.outline_size = 0; l.text = "−1"; l.add_to_group(s.dyn); par.add_child(l)

func _signs():
	var h := Node3D.new(); h.name = "signs"; add_child(h); set_meta("signs", h)
	for s in D.signs: _sign(s, h)

func _find(prefix: String) -> Array: return (world.get_children() + world2.get_children()).filter(func(c): return String(c.name).begins_with(prefix) and not c.is_queued_for_deletion())
func _take(prefix: String, body: Node3D):
	for c in _find(prefix + "__"): c.get_parent().remove_child(c); body.add_child(c); c.owner = null

func _doors():
	for d in D.doors:
		var b := AnimatableBody3D.new(); b.sync_to_physics = false; b.position = V(d.p); b.rotation.y = deg_to_rad(d.base); add_child(b); _take("DOOR_" + d.id, b)
		var cs := _shape(b, Vector3(d.w / 2, d.h / 2, 0), Vector3(d.w, d.h, d.t)); b.set_meta("door", d.id)
		doors[d.id] = {"d": d, "b": b, "k": 0.0, "to": 0.0, "home": b.position, "hold": 0.0, "cs": cs}

func _lifts():
	for i in D.lifts.size():
		var pv := Node3D.new(); pv.position = Vector3(D.lifts[i][0], 0, -D.lifts[i][1]); pv.rotation.y = deg_to_rad(D.lifts[i][2]); add_child(pv)
		var L := {"pv": pv, "x": D.lifts[i][0], "cy": D.lifts[i][1], "y": 12.0, "to": 12.0, "o": 0.0, "ot": 0.0, "wait": 0.0, "v": 0.0, "land": {}, "lz": {}, "i": i}
		var c := AnimatableBody3D.new(); c.sync_to_physics = false; c.position = Vector3(0, 12.0, -1.36); pv.add_child(c); _take("CAR_%d" % i, c); L.car = c
		_shape(c, Vector3(0, -.07, 0), Vector3(2.1, .14, 2.34)); _shape(c, Vector3(-1.07, 1.2, 0), Vector3(.06, 2.4, 2.3)); _shape(c, Vector3(1.07, 1.2, 0), Vector3(.06, 2.4, 2.3)); _shape(c, Vector3(0, 1.2, -1.13), Vector3(2.1, 2.4, .06)); _shape(c, Vector3(0, 2.5, 0), Vector3(2.1, .08, 2.3))
		for s in [-1, 1]: _shape(c, Vector3(s * .84, 1.2, 1.12), Vector3(.44, 2.4, .06))
		L.cd = []
		for s in ["L", "R"]:
			var n := AnimatableBody3D.new(); n.sync_to_physics = false; c.add_child(n); _take("CARDOOR_%d%s" % [i, s], n); n.position = Vector3(-.62 if s == "L" else 0.0, 0, 1.17); _shape(n, Vector3(.31, 1.07, 0), Vector3(.62, 2.14, .04)); L.cd.append(n)
		for z in D.stops:
			var pr := []
			for s in ["L", "R"]:
				var n := AnimatableBody3D.new(); n.sync_to_physics = false; pv.add_child(n); _take("LAND_%d%s_%d" % [i, s, int(z)], n); n.position = Vector3(-.62 if s == "L" else 0.0, z, -.07); _shape(n, Vector3(.31, 1.08, 0), Vector3(.62, 2.16, .04)); pr.append(n)
			L.land[int(z)] = pr; L.lz[int(z)] = float(z)
		var li := OmniLight3D.new(); li.position = Vector3(0, 2.2, 0); li.light_color = Color(1, .84, .64); li.light_energy = .9; li.omni_range = 3.2; li.shadow_enabled = false; c.add_child(li)
		var fl := [["2", 112.8], ["П", TOP], ["−1", 12], ["−2", 6], ["−3", 0]]
		for k in 5:
			var bt := StaticBody3D.new(); bt.position = Vector3(1.02, 1.51 - k * .15, .70); c.add_child(bt); _shape(bt, Vector3.ZERO, Vector3(.05, .13, .24)); bt.set_meta("lift", [i, fl[k][1]])
			var me := MeshInstance3D.new(); var cy := CylinderMesh.new(); cy.top_radius = .042; cy.bottom_radius = .042; cy.height = .02; me.mesh = cy; me.rotation.z = PI / 2; me.position.x = -.022; me.material_override = _mat("creamglow"); bt.add_child(me)
			var lb := Label3D.new(); lb.text = fl[k][0]; lb.font_size = 64; lb.pixel_size = .0008; lb.modulate = Color(.05, .04, .03); lb.outline_size = 0; lb.rotation.y = -PI / 2; lb.position.x = -.035; bt.add_child(lb)
		var ind := Label3D.new(); ind.add_to_group("lift%d" % i); ind.position = Vector3(0, 2.28, 1.09); ind.rotation.y = PI; ind.font_size = 96; ind.pixel_size = .0011; ind.modulate = Color(1, .5, .15); ind.outline_size = 0; ind.text = "−1"; c.add_child(ind)
		lifts.append(L)
	for z in D.stops:
		var bt := StaticBody3D.new(); bt.position = Vector3(D.lifts[0][0] + .212, z + 1.1, -(D.lifts[0][1] + D.lifts[1][1]) / 2); bt.rotation.y = PI / 2; add_child(bt); _shape(bt, Vector3.ZERO, Vector3(.2, .34, .08)); bt.set_meta("call", z)
		var me := MeshInstance3D.new(); var cy := CylinderMesh.new(); cy.top_radius = .035; cy.bottom_radius = .035; cy.height = .02; me.mesh = cy; me.rotation.x = PI / 2; me.position.z = .012; me.material_override = _mat("glow_warm"); bt.add_child(me)

func _player():
	player = CharacterBody3D.new(); var cs := CollisionShape3D.new(); var cp := CapsuleShape3D.new(); cp.radius = .27; cp.height = 1.78; cs.shape = cp; cs.position.y = .89; player.add_child(cs); pcs = cs; _ladders()
	player.floor_snap_length = .35; player.floor_max_angle = deg_to_rad(48); player.safe_margin = .02; player.platform_on_leave = CharacterBody3D.PLATFORM_ON_LEAVE_DO_NOTHING
	cam = Camera3D.new(); cam.position.y = EYE; cam.fov = 72; cam.near = .04; cam.far = 120; player.add_child(cam)
	ray = RayCast3D.new(); ray.target_position = Vector3(0, 0, -2.4); cam.add_child(ray); ray.add_exception(player)
	torch = SpotLight3D.new(); torch.spot_range = 16; torch.spot_angle = 26; torch.light_energy = 3; torch.visible = false; cam.add_child(torch)
	add_child(player); teleport(12)
	var h := AudioStreamPlayer.new(); var w: AudioStreamWAV = snd.hum; w.loop_mode = AudioStreamWAV.LOOP_FORWARD; w.loop_end = 4 * 22050; h.stream = w; h.volume_db = -34; add_child(h); h.play(); ui.hum = h

func teleport(z):
	if drive != null: leave_car(true)
	if xr: _xray(false)
	player.position = Vector3(76.6, z + .05, -(58.0 if z == 12 else 62.0 if z else 60.5)); player.velocity = Vector3.ZERO; yaw = 0.0 if z != 12 else -PI / 2; pitch = 0.0; _look()
var st_i := -1
func _stairs_next():                                     # по очереди наверх всех лестниц
	st_i = (st_i + 1) % O.stairs.size(); var q = O.stairs[st_i]; teleport(0)
	if String(q[5]) == "Л1": player.position = Vector3(84, TOP + .1, -67); yaw = PI / 2; _look()
	else: player.position = Vector3(q[0] + 2.0, float(q[4]) + .1, -(float(q[6]) - 4.0 * float(q[7]))); yaw = 0.0 if q[7] > 0 else PI; _look()
	say("Выход лестницы %s, подъём %d м" % [q[5], int(q[4])])
func _look(): player.rotation.y = yaw; cam.rotation.x = pitch
func play(n: String, pos = null, db := 0.0, pitch_ := 1.0):
	if pos == null: var a := AudioStreamPlayer.new(); a.stream = snd[n]; a.volume_db = db; a.pitch_scale = pitch_; add_child(a); a.play(); a.finished.connect(a.queue_free)
	else: var a := AudioStreamPlayer3D.new(); a.stream = snd[n]; a.volume_db = db; a.pitch_scale = pitch_; a.max_distance = 22; add_child(a); a.global_position = pos; a.play(); a.finished.connect(a.queue_free)

# ------------------------------------------------ двери и лифты
func use_door(id: String):
	var x = doors[id]; var d = x.d
	if d.lock != null: say(str(d.lock)); play("deny", x.b.global_position, -6); return
	if d.pair != null and x.to == 0.0 and (doors[d.pair].to > 0 or doors[d.pair].k > .01): say("Шлюз: сначала закройте другую дверь"); play("deny", x.b.global_position, -6); return
	if d.kind == "armor" and x.to == 0.0: play("beep", x.b.global_position)
	x.to = 0.0 if x.to > 0 else 1.0; play("door", x.b.global_position, -4 if d.kind != "armor" else 0, .7 if d.kind == "armor" else 1.0)

func _door_step(dt: float):
	for id in doors:
		var x = doors[id]; var d = x.d
		if d.auto:
			var g: Vector3 = x.home + Basis(Vector3.UP, deg_to_rad(d.base)).x * d.w; var p := player.position; var near := Vector2(p.x - g.x, p.z - g.z).length() < 2.5 and absf(p.y - g.y) < 1.5
			if near: x.hold = 1.2
			x.hold -= dt; var to := 1.0 if x.hold > 0 else 0.0
			if to != x.to: x.to = to; if id.ends_with("a"): play("slide", g, -10)
		if x.k == x.to: continue
		var k = move_toward(x.k, x.to, dt / (1.5 if d.kind == "armor" else .9)); x.k = k
		var e := smoothstep(0.0, 1.0, k)
		if d.slide: x.b.position = x.home - x.b.basis.x * (d.w * .97 * e) + x.b.basis.z * .035
		else: x.b.rotation.y = deg_to_rad(d.base + d.open * e)
		x.cs.disabled = k > .02 and k < .98 and x.b.global_position.distance_to(player.position) < 1.6

func lift_go(i, z):
	var L = lifts[i]
	if not L.land.has(int(z)): say("Эта остановка ещё не построена"); play("deny", null, -10); return
	z = L.lz[int(z)]; play("beep", null, -8)
	if absf(L.y - z) < .01: L.ot = 1.0; L.wait = 5.0
	else: L.to = float(z); L.ot = 0.0
func lift_call(z):
	play("beep", null, -8); var best = lifts[0]
	for L in lifts: if absf(L.y - z) < absf(best.y - z): best = L
	for L in lifts: if _in_car(L): best = L if L != best or lifts.size() < 2 else best
	if absf(best.y - z) < .01: best.ot = 1.0; best.wait = 5.0
	else: best.to = float(z); best.ot = 0.0
func _in_car(L) -> bool: var p: Vector3 = L.pv.to_local(player.position); return absf(p.x) < 1.05 and -p.z > .2 and -p.z < 2.6 and absf(player.position.y - L.y) < 1.2
func _lift_step(dt: float):
	for L in lifts:
		var lp: Vector3 = L.pv.to_local(player.position); var sill: bool = absf(lp.x) < .95 and -lp.z > -.45 and -lp.z < .62 and absf(player.position.y - L.y) < 1.0
		if L.ot > 0 or L.o > 0:
			if sill: L.ot = 1.0; L.wait = maxf(L.wait, 1.0)
		if L.ot > 0:
			L.wait -= dt
			if L.wait < 0: L.ot = 0.0; play("slide", L.car.global_position, -8)
		L.o = move_toward(L.o, L.ot, dt / 1.3)
		if L.o == 0.0 and L.y != L.to:
			var dist: float = L.to - L.y; var top_: float = 7.0 if absf(L.y) > 14 or absf(L.to) > 14 else 2.2; var vmax := minf(top_, sqrt(2 * 1.1 * absf(dist)) + .04); L.v = move_toward(L.v, vmax, dt * 1.1); var s := minf(L.v, vmax) * dt
			var y0: float = L.y; var ride := _in_car(L); L.y = move_toward(L.y, L.to, s)
			if ride: player.position.y = L.y + .012; player.velocity.y = 0.0
			if L.y == L.to: L.v = 0.0; L.ot = 1.0; L.wait = 5.0; play("ding", L.car.global_position, -6)
		L.car.position.y = L.y; var e := smoothstep(0.0, 1.0, L.o) * .6
		L.cd[0].position.x = -.62 - e; L.cd[1].position.x = e
		for z in L.land:
			var f := e if absf(L.y - L.lz[z]) < .01 else 0.0; L.land[z][0].position.x = -.62 - f; L.land[z][1].position.x = f
		var name_ := "2" if L.y > 111 else "П" if L.y > 60 else "↕" if L.y > 14 else "−1" if L.y > 9 else ("−2" if L.y > 3 else "−3")
		if L.get("nm", "") != name_: L.nm = name_; for q in get_tree().get_nodes_in_group("lift%d" % L.i): q.text = name_

# ------------------------------------------------ игрок
var LAD := {}; var low := false; var climb_t := -1.0; var climb_p := []; var pcs: CollisionShape3D
func _ladders():                                          # лестницы в служебные этажи
	LAD = JSON.parse_string(FileAccess.get_file_as_string("res://ladders.json")); for v in JSON.parse_string(FileAccess.get_file_as_string("res://vysh.json")): LAD.lad.append(v.lad)
	for i in LAD.lad.size():
		var q = LAD.lad[i]; var b := StaticBody3D.new(); var c := CollisionShape3D.new(); var s := BoxShape3D.new(); s.size = Vector3(.10, float(q.z1) - float(q.z0) + .8, .56); c.shape = s; b.add_child(c); b.set_meta("lad", i)
		b.position = Vector3(q.x, (float(q.z0) + float(q.z1)) / 2 + .4, -float(q.y)); add_child(b)
func use_ladder(i):
	var q = LAD.lad[i]; var y: float = -float(q.y); var a := Vector3(q.bx, float(q.z0) + .02, y); var b := Vector3(q.bx, float(q.z1) + .06, y); var e := Vector3(q.ex, float(q.z1) + .06, -float(q.get("ey", q.y)))
	climb_p = [player.position, a, b, e] if player.position.y < float(q.z1) - .4 else [player.position, b, a]
	climb_t = 0.0; set_low(true)
func _climb_step(dt: float):                               # E: подъём или спуск сам собой
	climb_t += dt; var t := climb_t; player.velocity = Vector3.ZERO
	for i in climb_p.size() - 1:
		var d: float = maxf(.25, climb_p[i].distance_to(climb_p[i + 1]) / 1.5)
		if t < d: player.position = climb_p[i].lerp(climb_p[i + 1], t / d); cam.position.y = lerpf(cam.position.y, .92 if low else EYE, .2); return
		t -= d
	player.position = climb_p[-1]; climb_t = -1.0
func set_low(v: bool):
	if v == low: return
	if not v and player.test_move(player.global_transform, Vector3.UP * .70): return
	low = v; var h := 1.08 if v else 1.78; pcs.shape.height = h; pcs.position.y = h / 2
func _low_check():
	var p := player.position; var z := Input.is_physical_key_pressed(KEY_C)
	for q in LAD.get("low", []): if p.x > q[0] and -p.z > q[1] and p.y > q[2] and p.x < q[3] and -p.z < q[4] and p.y < q[5]: z = true
	set_low(z)
func _physics_process(dt: float):
	_door_step(dt); _lift_step(dt); _gate_step(dt)
	if not paused: npc.step(dt)
	if drive != null and not paused: _drive_step(dt); return
	if xr: return
	if paused: return
	if climb_t >= 0.0: _climb_step(dt); return
	_low_check()
	var iv := Vector2.ZERO
	if auto_move != null: iv = auto_move
	else:
		iv = Vector2(float(Input.is_physical_key_pressed(KEY_D) or Input.is_physical_key_pressed(KEY_RIGHT)) - float(Input.is_physical_key_pressed(KEY_A) or Input.is_physical_key_pressed(KEY_LEFT)), float(Input.is_physical_key_pressed(KEY_W) or Input.is_physical_key_pressed(KEY_UP)) - float(Input.is_physical_key_pressed(KEY_S) or Input.is_physical_key_pressed(KEY_DOWN)))
	iv = iv.limit_length(1.0); var run := Input.is_physical_key_pressed(KEY_SHIFT); var sp := (5.2 if run else 2.3) * (.55 if low else 1.0)
	var dir := (player.basis.x * iv.x - player.basis.z * iv.y) * sp
	player.velocity.x = move_toward(player.velocity.x, dir.x, dt * 22); player.velocity.z = move_toward(player.velocity.z, dir.z, dt * 22)
	if player.is_on_floor():
		player.velocity.y = 4.3 if jump_q > 0 else 0.0
		if jump_q > 0: jump_q = 0.0; if steps_on: play("step", null, -26, .8)
	else: player.velocity.y -= 9.8 * dt
	jump_q = maxf(0.0, jump_q - dt)
	var hv := Vector3(player.velocity.x, 0, player.velocity.z) * dt
	if player.is_on_floor() and hv.length() > .004:       # уступ до 34 см: поднять, шагнуть, опустить
		var kc := KinematicCollision3D.new()
		if player.test_move(player.global_transform, hv, kc) and absf(kc.get_normal().y) < .3:
			var up := player.global_transform.translated(Vector3.UP * .34); var fwd := hv.normalized() * .12
			if not player.test_move(player.global_transform, Vector3.UP * .34) and not player.test_move(up, fwd):
				var dn := KinematicCollision3D.new(); var at2 := up.translated(fwd)
				if player.test_move(at2, Vector3.DOWN * .36, dn) and dn.get_normal().y > .8: player.global_position = at2.origin + dn.get_travel() + Vector3.UP * .005
	player.move_and_slide()
	if player.position.y < -170: teleport(12)
	var hs := Vector2(player.velocity.x, player.velocity.z).length()
	if hs > .4 and player.is_on_floor():
		bob += hs * dt * 3.6; step_acc += hs * dt
		if step_acc > (1.0 if run else .74): step_acc = 0.0; if steps_on: play("step", null, -24 if run else -28, randf_range(.9, 1.1))
	cam.position.y = lerpf(cam.position.y, (.92 if low else EYE) + sin(bob) * .018 * clampf(hs, 0, 1), .4)

func _process(dt: float):
	msg_t -= dt; ui.msg.visible = msg_t > 0; _sky(dt); _auto_scale(dt)
	var t: Variant = _target(); ui.hint.text = t[1] if t else ""; ui.cross.modulate = Color(1, .8, .4) if t else Color(1, 1, 1, .55)
	var p := player.position; var nm := ""
	for a in D.areas:
		if p.x > a[0] and p.x < a[3] and -p.z > a[1] and -p.z < a[4] and ((a[2] == 0 and a[5].begins_with("Л") and a[5][1].is_valid_int()) or a[5].begins_with("2 ") or absf(p.y - a[2]) < 2.6): nm = a[5]; break
	ui.speed.visible = drive != null
	ui.room.text = nm; ui.fps.text = "%d кадр/с  ·  видеокарта %.1f мс  ·  чёткость %d %%  ·  помещений %d, ламп %d" % [Engine.get_frames_per_second(), gpu, roundi(get_viewport().scaling_3d_scale * 100), vstat.g, vstat.l]

func _target() -> Variant:
	if not ray.is_colliding(): return null
	var c = ray.get_collider()
	if c == null: return null
	if c.has_meta("door"):
		var x = doors[c.get_meta("door")]
		if x.d.auto: return null
		return ["door", ("E — открыть" if x.to == 0 else "E — закрыть") + (("  ·  " + x.d.txt) if x.d.txt != "" else "")]
	if c.has_meta("npc"): return ["npc", "E — " + npc.list[c.get_meta("npc")].q.t]
	if c.has_meta("cryo"): return ["cryo", "E — " + cryo.NAMES[c.get_meta("cryo")]]
	if c.has_meta("car"): return ["car", "E — сесть в машину"]
	if c.has_meta("lift"): return ["lift", "E — " + {112: "совет, второй этаж", int(TOP): "на поверхность", 12: "ярус −1", 6: "ярус −2", 0: "ярус −3"}[int(c.get_meta("lift")[1])]]
	if c.has_meta("lad"): return ["lad", "E — " + ("спуститься" if player.position.y > LAD.lad[c.get_meta("lad")].z1 - .4 else ("подняться на вышку" if player.position.y > 90.0 else "подняться в служебный этаж"))]
	if c.has_meta("call"): return ["call", "E — вызвать лифт"]
	return null
func use():
	if drive != null: leave_car(); return
	var t: Variant = _target(); if t == null: return
	var c = ray.get_collider()
	match t[0]:
		"car": enter_car(cars[c.get_meta("car")])
		"npc": npc.talk(c.get_meta("npc"))
		"cryo": cryo.act(c.get_meta("cryo"))
		"door": use_door(c.get_meta("door"))
		"lad": use_ladder(c.get_meta("lad"))
		"lift": lift_go(c.get_meta("lift")[0], float(c.get_meta("lift")[1]))
		"call": lift_call(float(c.get_meta("call")))

func _unhandled_input(e):
	if e is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		if xr: xo.x -= e.relative.x * sens; xo.y = clampf(xo.y + e.relative.y * sens, .02, 1.5)
		elif drive != null: look.x = clampf(look.x - e.relative.x * sens, -2.4, 2.4); look.y = clampf(look.y - e.relative.y * sens, -1.2, 1.2)
		else: yaw -= e.relative.x * sens; pitch = clampf(pitch - e.relative.y * sens, -1.45, 1.45); _look()
	if xr and e is InputEventMouseButton and e.pressed: xo.z = clampf(xo.z * (.88 if e.button_index == MOUSE_BUTTON_WHEEL_UP else 1.14 if e.button_index == MOUSE_BUTTON_WHEEL_DOWN else 1.0), 60, 2400)
	if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT and not paused: use()
	if e is InputEventKey and e.pressed and not e.echo:
		match e.physical_keycode:
			KEY_E: if not paused: use()
			KEY_SPACE: jump_q = .15
			KEY_ESCAPE: pause(not paused)
			KEY_F: torch.visible = not torch.visible
			KEY_P:
				posts.visible = not posts.visible
				for q in get_tree().get_nodes_in_group("npcl"): q.visible = posts.visible
				say("Посты охраны: " + ("показаны" if posts.visible else "скрыты"))
			KEY_1: teleport(12)
			KEY_2: teleport(6)
			KEY_3: teleport(0)
			KEY_5: teleport(0); player.position = Vector3(-690, float(O.cars[1][2]) + .1, -57.0); yaw = -PI / 2; _look()
			KEY_9: teleport(0); player.position = Vector3(152.5, .05, -31.6); yaw = 0.0; _look()
			KEY_0: teleport(0); player.position = Vector3(3.5, .05, -31.6); yaw = 0.0; _look()
			KEY_MINUS: teleport(0); player.position = Vector3(223, .05, -36.5); yaw = 0.0; _look()
			KEY_T: _stairs_next()
			KEY_6: teleport(0); player.position = Vector3(80, TOP + .1, -27.0); yaw = 0.0; _look()
			KEY_7: _xray(not xr)
			KEY_V: third = not third
			KEY_4: teleport(0); player.position = Vector3(33, .05, -84.0); yaw = PI * 0.0; _look()
			KEY_8: teleport(0); player.position = Vector3(84.8, .05, -86.35); yaw = -PI * 0.5; _look()
			KEY_G: set_quality((quality + 1) % 3); say("Качество: " + ["низкое", "среднее", "высокое"][quality])
			KEY_H: ui.help.visible = not ui.help.visible
			KEY_N: steps_on = not steps_on; say("Звук шагов: " + ("включён" if steps_on else "выключен"))
			KEY_F11: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if DisplayServer.window_get_mode() >= 3 else DisplayServer.WINDOW_MODE_FULLSCREEN)
			KEY_F12: shot()

func shot():
	var dir := OS.get_system_dir(OS.SYSTEM_DIR_PICTURES) + "/CSS_HQ"; DirAccess.make_dir_recursive_absolute(dir); ui.pos.visible = true
	ui.pos.text = "x %.1f  y %.1f  z %.1f  ·  %s" % [player.position.x, -player.position.z, player.position.y, ui.room.text]
	await RenderingServer.frame_post_draw; await RenderingServer.frame_post_draw
	var f := dir + "/" + Time.get_datetime_string_from_system().replace(":", "-") + ".png"; get_viewport().get_texture().get_image().save_png(f); ui.pos.visible = false; say("Снимок: Изображения\\CSS_HQ")

func set_quality(q):
	quality = q; env.ssil_enabled = q == 2; env.ssr_enabled = q >= 1; env.ssr_max_steps = 32 if q < 2 else 80; env.volumetric_fog_enabled = false
	get_viewport().scaling_3d_mode = Viewport.SCALING_3D_MODE_FSR; get_viewport().fsr_sharpness = .4; get_viewport().scaling_3d_scale = [.75, 1.0, 1.0][q]; auto_t = 0.0; get_viewport().msaa_3d = [0, 1, 2][q] as Viewport.MSAA
	for l in lights: l.shadow_enabled = l.get_meta("sh") and q > 0; l.light_size = .1 if q == 2 and l.shadow_enabled else 0.0
func say(t): ui.msg.text = t; msg_t = 2.6
func pause(v): paused = v; ui.menu.visible = v; Input.mouse_mode = Input.MOUSE_MODE_VISIBLE if v else Input.MOUSE_MODE_CAPTURED

func _posts():
	posts = Node3D.new(); posts.visible = false; add_child(posts)
	for p in D.posts:
		if ["ПОСТ", "КПП", "Досмотр", "НАЧАЛЬНИК СМЕНЫ ОХР"].any(func(k): return String(p.n).begins_with(k)): continue
		var m := MeshInstance3D.new(); var t := TorusMesh.new(); t.inner_radius = .34; t.outer_radius = .42; m.mesh = t; m.position = V(p.p) + Vector3(0, .03, 0); m.scale.y = .3
		var s := StandardMaterial3D.new(); s.albedo_color = Color(.1, .7, 1); s.emission_enabled = true; s.emission = Color(.1, .7, 1); s.emission_energy_multiplier = 2; m.material_override = s; posts.add_child(m)
		var l := Label3D.new(); l.text = p.n; l.position = V(p.p) + Vector3(0, 2.05, 0); l.billboard = BaseMaterial3D.BILLBOARD_ENABLED; l.font_size = 44; l.pixel_size = .0028; l.modulate = Color(.6, .9, 1); l.outline_size = 14; posts.add_child(l)

func _npc_labels():                                       # P — подписи постов: красные особые, синие обычные, жёлтые дежурная группа
	for x in npc.list:
		if String(x.q.c) == "": continue
		var l := Label3D.new(); l.text = x.q.t; l.position.y = 2.05; l.billboard = BaseMaterial3D.BILLBOARD_ENABLED; l.font_size = 44; l.pixel_size = .0028; l.outline_size = 14; l.modulate = {"О": Color(1, .45, .35), "П": Color(.55, .85, 1), "В": Color(1, .45, .35), "Б": Color(.4, 1, .95), "Г": Color(1, .85, .35)}.get(String(x.q.c)[0], Color(.75, 1, .75)); l.visible = false; l.add_to_group("npcl"); x.n.add_child(l)
func _ui():
	var c := CanvasLayer.new(); add_child(c); var root := Control.new(); c.add_child(root); root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); root.mouse_filter = Control.MOUSE_FILTER_IGNORE; ui.root = root
	var mk := func(txt, sz, col, preset, off, al := 0):
		var l := Label.new(); l.text = txt; l.add_theme_font_size_override("font_size", sz); l.add_theme_color_override("font_color", col); l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, .8)); l.add_theme_constant_override("shadow_offset_x", 1); l.add_theme_constant_override("shadow_offset_y", 1)
		root.add_child(l); l.set_anchors_and_offsets_preset(preset, Control.PRESET_MODE_MINSIZE); l.horizontal_alignment = al; l.grow_horizontal = Control.GROW_DIRECTION_BOTH if al == 1 else (Control.GROW_DIRECTION_BEGIN if al == 2 else Control.GROW_DIRECTION_END); l.grow_vertical = Control.GROW_DIRECTION_BEGIN if off.y < 0 else Control.GROW_DIRECTION_END; l.offset_left += off.x; l.offset_right += off.x; l.offset_top += off.y; l.offset_bottom += off.y; l.mouse_filter = Control.MOUSE_FILTER_IGNORE; return l
	mk.call("CSS · Штаб-квартира · версия 1.2", 17, Color(.95, .80, .50), Control.PRESET_TOP_LEFT, Vector2(20, 14))
	ui.room = mk.call("", 21, Color(1, .97, .90), Control.PRESET_TOP_LEFT, Vector2(20, 38)); ui.fps = mk.call("", 14, Color(1, 1, 1, .5), Control.PRESET_TOP_RIGHT, Vector2(-20, 14), 2)
	ui.cross = mk.call("•", 18, Color.WHITE, Control.PRESET_CENTER, Vector2(0, -13), 1); ui.hint = mk.call("", 22, Color(1, .86, .55), Control.PRESET_CENTER, Vector2(0, 40), 1); ui.msg = mk.call("", 22, Color.WHITE, Control.PRESET_CENTER_BOTTOM, Vector2(0, -90), 1); ui.pos = mk.call("", 18, Color(1, .9, .6), Control.PRESET_BOTTOM_RIGHT, Vector2(-20, -20), 2); ui.pos.visible = false; ui.speed = mk.call("", 26, Color(1, .95, .8), Control.PRESET_BOTTOM_RIGHT, Vector2(-24, -24), 2)
	ui.help = mk.call("W A S D — идти    Shift — быстрее    Пробел — прыжок    C — пригнуться    E или клик — двери и кнопки лифта\nV — вид за машиной    P — посты охраны    F — фонарь    1 / 2 / 3 — ярус −1 / −2 / −3    4 — машинный зал    8 — криооператорская    5 — портал    6 — здание совета    7 — гора в разрезе    9 / 0 — энергоцентры А / Б    минус — дочерние    T — выходы лестниц\nF12 — снимок с координатами    G — качество    N — звук шагов    Esc — меню    H — скрыть это", 16, Color(1, 1, 1, .82), Control.PRESET_BOTTOM_LEFT, Vector2(20, -18))
	var m := ColorRect.new(); m.color = Color(.03, .03, .04, .72); root.add_child(m); m.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); m.visible = false; ui.menu = m
	var vb := VBoxContainer.new(); vb.set_anchors_preset(Control.PRESET_CENTER, true); vb.grow_horizontal = Control.GROW_DIRECTION_BOTH; vb.grow_vertical = Control.GROW_DIRECTION_BOTH; vb.custom_minimum_size = Vector2(380, 0); vb.add_theme_constant_override("separation", 14); m.add_child(vb)
	var tl := Label.new(); tl.text = "Пауза"; tl.add_theme_font_size_override("font_size", 34); tl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; vb.add_child(tl)
	var sl := Label.new(); sl.text = "Чувствительность мыши"; vb.add_child(sl); var hs := HSlider.new(); hs.min_value = .0006; hs.max_value = .006; hs.step = .0001; hs.value = sens; hs.value_changed.connect(func(v): sens = v); vb.add_child(hs)
	for q in [["Продолжить", func(): pause(false)], ["Выйти", func(): get_tree().quit()]]:
		var b := Button.new(); b.text = q[0]; b.add_theme_font_size_override("font_size", 22); b.custom_minimum_size.y = 48; b.pressed.connect(q[1]); vb.add_child(b)

# ------------------------------------------------ видимость: рисуется только то, что видно отсюда (pvs.py)
func _vis_build():
	for n in PV.groups: vgroups.append([])
	var ix := {}; for i in PV.groups.size(): ix[PV.groups[i]] = i; ix[String(PV.groups[i]).replace(".", "_")] = i      # Godot меняет точки в именах на _
	for w in [world, world2]:
		for c in w.get_children():
			var n: String = String(c.name).get_slice("__", 0)
			if n != "TUN" and ix.has(n) and not c.is_queued_for_deletion(): vgroups[ix[n]].append(c); vnodes.append(c)
	if ix.has("TUN"): vgroups[ix["TUN"]].append(world2.get_meta("tun"))
	for q in get_meta("signs").get_children():
		if not q.has_meta("g"): continue
		if ix.has(q.get_meta("g")): vgroups[ix[q.get_meta("g")]].append(q); vnodes.append(q)
	for id in doors: if ix.has("DOOR_" + id): vgroups[ix["DOOR_" + id]].append(doors[id].b); vnodes.append(doors[id].b)
	for k in PV.cells:
		var m := {}; for gi in PV.cells[k]: m[int(gi)] = PV.cells[k][gi]
		vcells[k] = m
	for k in PV.lamps:
		var t := {}
		for gi in PV.lamps[k]: t[int(gi)] = PV.lamps[k][gi]
		vlamps[k] = t
func _open(sets, op: Dictionary) -> bool:
	for s in sets:
		var ok := true
		for d in s: if not op.has(int(d)): ok = false; break
		if ok: return true
	return false
func _vis_all(v: bool):
	for c in vnodes: c.visible = true
	world2.get_meta("tun").visible = v or player.position.x < 140; for i in int(PV.nl): lights[i].visible = true
	vstat.g = vgroups.size(); vstat.l = -1; vstat.s = -1
func _above(p: Vector3, me: Vector3) -> bool:              # видно ли снаружи
	if p.x < -640 or p.y > 96: return true
	return Vector2(p.x - me.x, p.z - me.z).length() < 9.0 and absf(p.y - me.y) < 14.0 and p.y > 30.0
func _vis_out():
	var me := player.position; var n := 0; var st := ""
	for q in O.stairs: if me.x > q[0] - 3.0 and me.x < q[2] + 3.0 and -me.z > q[1] - 6.0 and -me.z < q[3] + 6.0 and me.y > q[4] - 12.0: st = "st" + String(q[5]) + "_"
	for c in vnodes:
		var v := false
		if c.get_parent() == world: v = st != "" and String(c.name).begins_with(st)
		elif c.get_parent() == world2: v = true
		else: v = _above(c.global_position, me)
		if c.visible != v: c.visible = v
		n += int(v)
	world2.get_meta("tun").visible = me.x < -600; vstat.g = n; vstat.l = 0; vstat.s = 0
	for i in int(PV.nl): var l = lights[i]; var v2: bool = l.global_position.distance_to(me) < 75.0 and _above(l.global_position, me); l.visible = v2; vstat.l += int(v2)
func _vis_step(under: bool):
	if xr or vall:
		if vkey != "all": vkey = "all"; _vis_all(xr)
		return
	if not under:
		var ok_ := "out_%d_%d" % [floori(player.position.x / 5.0), floori(player.position.z / 5.0)]
		if vkey != ok_: vkey = ok_; _vis_out()
		return
	var ks := {}; var pts := [player.position]
	if drive != null: pts.append(cam.global_position - Vector3(0, EYE, 0)); pts.append(drive.n.global_position)
	for p in pts:
		if p.x < -46.5: ks["tun"] = 1
		for ox in [-.5, 0, .5]: for oy in [-.5, 0, .5]: ks["%d_%d_%d" % [floori((p.x + ox) / 4.0), floori((-p.z + oy) / 4.0), floori((p.y + .5) / 3.0)]] = 1
	var op := {}; var i := 0
	for d in PV.doors:
		if d.begins_with("GATE_"): for g in gates: if g.q.id == d.substr(5) and g.k > 0: op[i] = 1
		if doors.has(d) and doors[d].k > 0: op[i] = 1
		i += 1
	var key := str(ks.keys()) + str(op.keys())
	if key == vkey: return
	vkey = key; var on := {}; var hit := false
	for k in ks:
		if not vcells.has(k): continue
		hit = true; var m: Dictionary = vcells[k]
		for gi in m: if not on.has(gi) and _open(m[gi], op): on[gi] = 1
	var q := player.position; var shaft: bool = q.x > 71.0 and q.x < 75.2 and -q.z > 49.5 and -q.z < 56.5
	if not hit and not shaft: vstat.miss += 1; _vis_all(false); return
	for c in vnodes: c.set_meta("v", false)
	var tn: Node3D = world2.get_meta("tun"); tn.set_meta("v", false)
	for gi in on: for c in vgroups[gi]: c.set_meta("v", true)
	for c in vnodes: if c.visible != c.get_meta("v"): c.visible = c.get_meta("v")
	tn.visible = tn.get_meta("v"); vstat.g = on.size(); vstat.l = 0; vstat.s = 0
	var lon := {}
	for k in ks:
		if vlamps.has(k): for n in vlamps[k]: if not lon.has(n) and _open(vlamps[k][n], op): lon[n] = 1
	for n in int(PV.nl):
		var v := lon.has(n)
		if lights[n].visible != v: lights[n].visible = v
		if v: vstat.l += 1; vstat.s += int(lights[n].shadow_enabled)
# масштаб картинки сам подстраивается, когда видеокарта не успевает
func _auto_scale(dt: float):
	gpu = lerpf(gpu, RenderingServer.viewport_get_measured_render_time_gpu(get_viewport().get_viewport_rid()), .06); auto_t += dt
	if not auto_on or auto_t < 1.5 or gpu <= 0.0: return
	var s := get_viewport().scaling_3d_scale; var top: float = [.75, 1.0, 1.0][quality]; var t := s
	if gpu > 15.0 and s > .76: t = maxf(.75, s - .08)
	elif gpu < 8.5 and s < top - .01: t = minf(top, s + .08)
	if t != s: get_viewport().scaling_3d_scale = t; auto_t = 0.0

# ------------------------------------------------ внешний мир
func _box(par, pos, size): _shape(par, pos, size)
func _outer():
	# тоннель: 20 одинаковых участков с уклоном 1 %
	var src := _find("TUN__"); var tun := Node3D.new(); add_child(tun); world2.set_meta("tun", tun)
	for i in 20:
		var seg := Node3D.new(); seg.position = Vector3(-46 - 30.0 * i, -.09 * i, 0); seg.rotation.z = atan(.003); tun.add_child(seg)
		for c in src: seg.add_child(c.duplicate())
		var tb := StaticBody3D.new(); seg.add_child(tb); var tc := CollisionShape3D.new(); var tp := ConcavePolygonShape3D.new(); tp.set_faces(tunc); tc.shape = tp; tb.add_child(tc)
		for s in O.tsigns: _sign(s, seg)
		for l in O.tunl: _light(l, seg)
	for c in src: c.queue_free()
	# ворота
	for q in O.gates:
		var b := AnimatableBody3D.new(); b.sync_to_physics = false; b.position = V(q.p); add_child(b); _take(q.grp, b); _shape(b, Vector3.ZERO, Vector3(q.s[0], q.s[2], q.s[1])); gates.append({"q": q, "b": b, "k": 0.0, "home": b.position})
	nature = Node3D.new(); add_child(nature); ngen = load("res://nature.gd").new(); ngen.build(self, nature)
	for c in _find("TERR__") + _find("SECT__") + _find("HSE") + _find("ROADS__") + _find("fence__"): c.get_parent().remove_child(c); nature.add_child(c)
	for c in nature.get_children(): if String(c.name).begins_with("SECT__"): c.visible = false; nature.set_meta("sect", c)
	# солнце и небо
	sun = DirectionalLight3D.new(); sun.rotation = Vector3(deg_to_rad(-30), deg_to_rad(-52), 0); sun.light_color = Color(1, .93, .82); sun.shadow_enabled = true; sun.shadow_caster_mask = 1 | (1 << 18); sun.directional_shadow_max_distance = 220; sun.light_angular_distance = .5; add_child(sun)
	var sky := Sky.new(); var sm := ProceduralSkyMaterial.new(); sm.sky_top_color = Color(.20, .38, .66); sm.sky_horizon_color = Color(.72, .80, .88); sm.ground_horizon_color = Color(.72, .80, .88); sm.ground_bottom_color = Color(.5, .55, .6); sm.sun_angle_max = 8; sky.sky_material = sm; env.sky = sky; env.background_mode = Environment.BG_SKY; env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; env.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
	env.fog_light_color = Color(.70, .78, .88); env.fog_density = .00016; env.fog_sky_affect = 0.0; env.fog_aerial_perspective = .3
	_cars()
func _gate_step(dt):
	for g in gates:
		var hp: Vector3 = g.home; var pos: Vector3 = drive.n.global_position if drive != null else player.position; var near: bool = Vector2(pos.x - hp.x, pos.z - hp.z).length() < float(g.q.r) and absf(pos.y - hp.y) < 9
		for c in cars: if absf(c.n.global_position.x - hp.x) < 3.2 and absf(c.n.global_position.z - hp.z) < 5: near = true
		var k0: float = g.k; g.k = move_toward(g.k, 1.0 if near else 0.0, dt / 2.2)
		if k0 == 0.0 and g.k > 0: play("slide", hp, -2, .6)
		var e := smoothstep(0.0, 1.0, g.k)
		if g.q.has("rot"): var a := deg_to_rad(float(g.q.rot)) * e; g.b.transform = Transform3D(Basis(Vector3.RIGHT, a), hp + Vector3(0, 0, float(g.q.hl))) * Transform3D(Basis(), Vector3(0, 0, -float(g.q.hl)))
		else: g.b.position = hp + V(g.q.mv) * e
func _sky(dt):
	var p := player.position; var under: bool = p.x > -663 and p.x < 345 and -p.z > 5 and -p.z < 118 and p.y < 24 and (p.x > -47 or absf(-p.z - 60) < 5); var o := clampf((-602.0 - p.x) / 60.0, 0, 1) if under else 1.0
	for q in O.stairs:
		if p.x > q[0] - .2 and p.x < q[2] + .2 and -p.z > q[1] - .2 and -p.z < q[3] + .2 and p.y < q[4] + 3.2: under = true; o = clampf((p.y - q[4] + 7.0) / 6.0, 0, 1)
	if xr: o = 1.0
	outk = move_toward(outk, o, dt * 1.6) if absf(outk - o) < .99 else o
	var sv := ((p.x > -800.2 and p.x < -775 and -p.z > 118.3 and -p.z < 133.7 or p.x > -776.2 and p.x < -747.8 and -p.z > 118.3 and -p.z < 149.2 or p.x > -749 and p.x < -743.3 and -p.z > 118.3 and -p.z < 124.2) and p.y > -4.3 and p.y < 1.0) or p.x > 70.5 and p.x < 100.5 and -p.z > 33.5 and -p.z < 78.5 and p.y > 107.5; var ins: bool = sv or String(ui.room.text).begins_with("П —"); var amb := lerpf(.16, .42 if ins else .75, outk)
	env.ambient_light_energy = lerpf(env.ambient_light_energy, amb, .15); env.ambient_light_color = Color(1, .93, .84).lerp(Color(.80, .88, 1.0), outk * (0.0 if sv else .3 if ins else 1.0)); env.tonemap_exposure = lerpf(1.15, 1.05 if ins else 1.12, outk); env.fog_enabled = outk > .6 and not xr
	sun.visible = outk > .02; sun.light_energy = 2.3 * outk; cam.far = 14000.0 if outk > .01 else 160.0; env.reflected_light_source = Environment.REFLECTION_SOURCE_SKY if outk > .3 and not sv else Environment.REFLECTION_SOURCE_DISABLED
	if outk > .01: ngen.step(drive.n.global_position if drive != null else player.position, quality)
	nature.visible = outk > .01; world.visible = true; world2.visible = true; _vis_step(under)
	if xr:
		var c0 := Vector3(20, 36, -76); xcam.position = c0 + Vector3(sin(xo.x) * cos(xo.y), sin(xo.y), cos(xo.x) * cos(xo.y)) * xo.z; xcam.look_at(c0)
func _xray(v):
	if v and drive != null: leave_car(true)
	xr = v; tmat.set_shader_parameter("clip_on", v); nature.get_meta("sect").visible = v; for q in get_tree().get_nodes_in_group("front"): q.visible = not v
	sun.shadow_enabled = not v
	if xcam == null:
		xcam = Camera3D.new(); xcam.fov = 40; xcam.far = 14000; xcam.near = 1.0; add_child(xcam); xlab = Node3D.new(); add_child(xlab)
		for a in D.areas:
			var t: String = a[5]; var nm := t.get_slice(" — ", 1); var no := t.get_slice(" — ", 0)
			var ups := {"1": 30.0, "3": 22.0, "3.1": 12.0, "12.1": -20.0, "6.1": -30.0, "0.1": -7.0, "С": 14.0, "П": 12.0}
			if not ups.has(no): continue
			var l := Label3D.new(); l.text = nm; l.position = Vector3((a[0] + a[3]) / 2, float(a[2]) + ups[no], -(a[1] + a[4]) / 2); l.billboard = BaseMaterial3D.BILLBOARD_ENABLED; l.no_depth_test = true; l.fixed_size = true; l.pixel_size = .00042; l.font_size = 40; l.outline_size = 12; l.modulate = Color(1, .95, .8); xlab.add_child(l)
		for q in [["Тоннель к порталу, 616 м", Vector3(-350, 6, -60)], ["Лифты: 108 м до поверхности", Vector3(73, 60, -53)], ["Портал", Vector3(-662, 14, -60)]]: var l := Label3D.new(); l.text = q[0]; l.position = q[1]; l.billboard = BaseMaterial3D.BILLBOARD_ENABLED; l.no_depth_test = true; l.fixed_size = true; l.pixel_size = .00042; l.font_size = 40; l.outline_size = 12; l.modulate = Color(.7, .9, 1); xlab.add_child(l)
		var sh := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(6.6, 86, 6.6); sh.mesh = bm; sh.position = Vector3(74.7, 60, -53); sh.material_override = _mat("steelpaint"); xlab.add_child(sh)
	xlab.visible = v
	if v: xcam.make_current(); say("Гора в разрезе: мышь — вращать, колесо — ближе, 7 — назад")
	else: cam.make_current(); say("")
# ------------------------------------------------ машина
func _cars():
	var body := _find("AUTO0__"); var wh := _find("AUTOW__")
	for i in O.cars.size():
		var c = O.cars[i]; var n := CharacterBody3D.new(); n.motion_mode = CharacterBody3D.MOTION_MODE_FLOATING; n.position = Vector3(c[0], c[2], -c[1]); n.rotation.y = deg_to_rad(c[3]); add_child(n); _shape(n, Vector3(0, 1.10, 0), Vector3(1.84, 1.30, 4.3)); n.set_meta("car", i)
		for m in body: n.add_child(m.duplicate())
		for s in O.csigns: _sign(s, n)
		var w := []
		for q in [[-.80, -1.42], [.80, -1.42], [-.80, 1.38], [.80, 1.38]]:
			var a := Node3D.new(); a.position = Vector3(q[0], .40, q[1]); n.add_child(a); var r := Node3D.new(); a.add_child(r); w.append([a, r])
			for m in wh: r.add_child(m.duplicate())
		var hl := []
		for x in [-.7, .7]: var s := SpotLight3D.new(); s.position = Vector3(x, .95, -2.25); s.rotation.x = -.06; s.spot_range = 45; s.spot_angle = 32; s.light_energy = 6; s.light_color = Color(1, .95, .86); s.visible = false; n.add_child(s); hl.append(s)
		cars.append({"n": n, "v": 0.0, "yaw": deg_to_rad(c[3]), "st": 0.0, "w": w, "hl": hl, "vy": 0.0})
	for m in body + wh: m.queue_free()
func enter_car(c):
	drive = c; c.v = 0.0; look = Vector2.ZERO; player.get_child(0).disabled = true; cam.reparent(c.n, false); for l in c.hl: l.visible = true
	play("door", c.n.global_position, -6); say("W/S — газ и тормоз, A/D — руль, V — вид, E — выйти")
func leave_car(force := false):
	if absf(drive.v) > 2.0 and not force: say("Сначала остановись"); return
	var c = drive; var b: Basis = c.n.global_basis; var best: Vector3 = c.n.global_position + Vector3.UP * .3; player.get_child(0).disabled = false
	for q in [Vector3(-1.55, .25, 0), Vector3(1.55, .25, 0), Vector3(0, .25, 3.0), Vector3(0, .25, -3.0)]:
		var w: Vector3 = c.n.global_position + b * q; player.position = w
		if not player.test_move(Transform3D(Basis(), w), Vector3.UP * .01): best = w; break
	player.position = best; player.velocity = Vector3.ZERO; cam.reparent(player, false); cam.position = Vector3(0, EYE, 0); cam.rotation = Vector3.ZERO; yaw = c.yaw; pitch = 0.0; drive = null; c.v = 0.0; _look(); for l in c.hl: l.visible = false
	play("door", c.n.global_position, -6)
func _drive_step(dt):
	var c = drive; var n: CharacterBody3D = c.n; var th := 0.0; var sr := 0.0
	if auto_move != null: th = auto_move.y; sr = auto_move.x
	else:
		th = float(Input.is_physical_key_pressed(KEY_W) or Input.is_physical_key_pressed(KEY_UP)) - float(Input.is_physical_key_pressed(KEY_S) or Input.is_physical_key_pressed(KEY_DOWN)); sr = float(Input.is_physical_key_pressed(KEY_D) or Input.is_physical_key_pressed(KEY_RIGHT)) - float(Input.is_physical_key_pressed(KEY_A) or Input.is_physical_key_pressed(KEY_LEFT))
	var vm := 21.0 if outk > .5 else 12.0
	if Input.is_physical_key_pressed(KEY_SPACE) and auto_move == null: c.v = move_toward(c.v, 0, 14 * dt)
	elif th > 0: c.v = move_toward(c.v, vm * th, (4.2 if c.v >= 0 else 11.0) * dt)
	elif th < 0: c.v = move_toward(c.v, 5.0 * th, (11.0 if c.v > 0 else 3.0) * dt)
	else: c.v = move_toward(c.v, 0, 1.6 * dt)
	c.st = move_toward(c.st, -sr * lerpf(.60, .13, clampf(absf(c.v) / 20, 0, 1)), dt * 1.5); c.yaw += c.v / 2.8 * tan(c.st) * dt
	var fw := Vector3(-sin(c.yaw), 0, -cos(c.yaw)); var rt := Vector3(cos(c.yaw), 0, -sin(c.yaw)); var p0: Vector3 = n.global_position
	n.velocity = fw * c.v; n.move_and_slide()
	var real: Vector3 = n.global_position - p0; real.y = 0; if absf(c.v) > .5 and real.length() < absf(c.v) * dt * .45: c.v *= .6
	var sp := get_world_3d().direct_space_state; var hits := []
	for q in [fw * 1.42, -fw * 1.38, -rt * .8, rt * .8]:
		var o: Vector3 = n.global_position + q + Vector3.UP * 1.3; var r := PhysicsRayQueryParameters3D.create(o, o + Vector3.DOWN * 3.2); r.exclude = [n.get_rid(), player.get_rid()]; var hr := sp.intersect_ray(r); hits.append(hr.position if hr else null)
	if hits[0] != null and hits[1] != null:
		var y: float = (hits[0].y * 1.38 + hits[1].y * 1.42) / 2.8; c.vy = 0.0; n.global_position.y = lerpf(n.global_position.y, y, 1 - exp(-dt * 16)); var f: Vector3 = (hits[0] - hits[1]).normalized(); var s: Vector3 = (hits[3] - hits[2]).normalized() if hits[2] != null and hits[3] != null else rt
		var up := s.cross(f).normalized(); var bs := Basis(f.cross(up).normalized(), up, -f).orthonormalized(); n.global_basis = Basis(n.global_basis.get_rotation_quaternion().slerp(bs.get_rotation_quaternion(), 1 - exp(-dt * 14)))
		if f.y > .55 and c.v > 0: c.v = move_toward(c.v, 0, 12 * dt)
	else: c.vy -= 9.8 * dt; n.global_position.y += c.vy * dt; n.global_basis = Basis(Vector3.UP, c.yaw)
	if n.global_position.x < -885 or n.global_position.x > 545 or n.global_position.z > 315 or n.global_position.z < -455: c.v = 0.0; n.global_position = p0; say("Дальше — дорога в Иннерткирхен. Здесь модель кончается")
	for i in 4: c.w[i][1].rotation.x -= c.v * dt / .40; if i < 2: c.w[i][0].rotation.y = c.st
	player.position = n.global_position; var tp := Vector3(0, 3.1, 8.2) if third else Vector3(-.40, 1.46, .16); cam.position = cam.position.lerp(tp, .25) if third else tp; cam.rotation = Vector3(look.y - (.13 if third else 0.0), look.x, 0)
	ui.pos.visible = false; ui.speed.text = "%d км/ч" % roundi(absf(c.v) * 3.6)
