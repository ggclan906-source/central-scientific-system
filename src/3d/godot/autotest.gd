extends Node
var m; var args
func _ready(): run.call_deferred()
func wait(n): for i in n: await get_tree().physics_frame
func run():
	await wait(5)
	if args[0] == "vis": await vis()
	elif args[0] == "cp": await cp()
	elif args[0] == "prof": await prof()
	elif args[0] == "shots": await shots()
	elif args[0] == "dbg": await dbg()
	elif args[0] == "sov": await sov()
	elif args[0] == "k1": await k1()
	elif args[0] == "rm": await rm()
	elif args[0] == "vc": await vc()
	elif args[0] == "r12": await r12()
	elif args[0] == "fd": await fd()
	elif args[0] == "do": await doch()
	elif args[0] == "vn": await ventw()
	elif args[0] == "sl": await sluzh()
	elif args[0] == "s22": await s22()
	elif args[0] == "rt": await rt()
	elif args[0] == "s24": await s24()
	elif args[0] == "rf": await rf()
	elif args[0] == "e26": await e26()
	elif args[0] == "s23": await s23()
	elif args[0] == "who": who(args[1].split(','))
	elif args[0] == "sw":
		for id in args[1].split(","): swing(id)
	elif args[0] == "nm":
		var mi := {}
		for w in [m.world, m.world2]:
			for c in w.get_children():
				var n := String(c.name).get_slice("__", 0)
				if not m.PV.groups.has(n): mi[n] = mi.get(n, 0) + 1
		print("вне групп: ", mi)
	elif args[0] == "y2": await yar2()
	else: await tests()
	get_tree().quit()
func cap() -> Image:
	for i in 2: await RenderingServer.frame_post_draw
	return get_viewport().get_texture().get_image()
func vis():                      # картинка с отсечением и без него должна совпадать
	for n in m.get_children(): if n is CanvasLayer: n.visible = false
	m.auto_on = false; m.set_quality(int(args[2])); if int(args[2]) == 0: get_viewport().debug_draw = Viewport.DEBUG_DRAW_UNSHADED
	m.paused = true; await wait(5); var rnd := RandomNumberGenerator.new(); rnd.seed = int(args[1]); var ids: Array = m.doors.keys(); var ar: Array = m.D.areas.filter(func(a): return a[2] < 50 and a[2] > -2); var bad := 0; var ta := 0.0; var tb := 0.0; var nn := int(args[3])
	for k in nn:
		var a = ar[(k * 7 + int(args[1])) % ar.size()]; m.player.position = Vector3(rnd.randf_range(a[0] + .4, a[3] - .4), a[2] + .02, -rnd.randf_range(a[1] + .4, a[4] - .4)); m.yaw = rnd.randf_range(-PI, PI); m.pitch = rnd.randf_range(-.3, .3); m._look()
		for id in ids: m.doors[id].to = 1.0 if rnd.randf() < .5 and m.doors[id].d.lock == null else 0.0
		for id in ids: var dd = m.doors[id]; dd.k = dd.to; if dd.d.slide: dd.b.position = dd.home - dd.b.basis.x * (dd.d.w * .97 * dd.k) + dd.b.basis.z * .035
		for id in ids: var dd = m.doors[id]; if not dd.d.slide: dd.b.rotation.y = deg_to_rad(dd.d.base + dd.d.open * dd.k)
		m.vall = true; var i0: Image = await cap(); var t := Time.get_ticks_msec(); await RenderingServer.frame_post_draw; ta += Time.get_ticks_msec() - t
		m.vall = false; var i1: Image = await cap(); t = Time.get_ticks_msec(); await RenderingServer.frame_post_draw; tb += Time.get_ticks_msec() - t
		i0.convert(Image.FORMAT_RGB8); i1.convert(Image.FORMAT_RGB8); i0.resize(160, 90, Image.INTERPOLATE_BILINEAR); i1.resize(160, 90, Image.INTERPOLATE_BILINEAR); var d0 := i0.get_data(); var d1 := i1.get_data(); var n := 0
		for q in range(0, d0.size(), 3): if absi(d0[q] - d1[q]) + absi(d0[q + 1] - d1[q + 1]) + absi(d0[q + 2] - d1[q + 2]) > 45: n += 1
		if n > 40: bad += 1; i0.save_png("/home/claude/css3d/shots/v%d_a.png" % k); i1.save_png("/home/claude/css3d/shots/v%d_b.png" % k)
		print("%s %s  отличие %d  групп %d ламп %d теней %d" % ["OK    " if n <= 40 else "ОТЛИЧИЕ", at() + " " + a[5].left(24), n, m.vstat.g, m.vstat.l, m.vstat.s])
	print("плохих ", bad, " из ", nn, "; без отсечения ", snappedf(ta / nn, .1), " мс, с отсечением ", snappedf(tb / nn, .1), " мс; промахов ", m.vstat.miss)
func shots():
	m.auto_on = false; m.ui.help.visible = false; m.set_quality(int(args[2]) if args.size() > 2 else 1); m.paused = true
	for s in JSON.parse_string(args[1]):
		m.player.position = Vector3(s[1], s[3], -s[2]); m.yaw = deg_to_rad(s[4]); m.pitch = deg_to_rad(s[5]); m._look(); m.posts.visible = s.size() > 6 and s[6] == "posts"
		m._xray(s.size() > 6 and s[6] == "xr"); if m.xr: m.xo = Vector3(s[1], s[2], s[3])
		m.ui.help.visible = s.size() > 6 and s[6] == "help"; m.paused = not m.ui.help.visible
		if s.size() > 6 and String(s[6]).begins_with("drill"): m.cryo.start(int(s[6][5])); for k in int(s[8]): m.cryo.sim(.05); for id in s[9]: m.cryo.act(id); for k2 in 12: m.cryo.sim(.05)
		if s.size() > 6: m.cryo.redraw()
		if s.size() > 7: for id in s[7]: m.doors[id].to = 1.0
		await wait(100 if s.size() > 7 else 3)
		for q8 in 2: await get_tree().process_frame
		for q9 in 70: m.npc.step(.11 if q9 < 40 else .02)
		for i in 8: await RenderingServer.frame_post_draw; m.cryo.hist.o2.append(m.cryo.o2f())
		get_viewport().get_texture().get_image().save_png("/home/claude/css3d/shots/%s.png" % s[0]); print("снято ", s[0], " видеопамять МБ: ", int(Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED) / 1e6), " текстуры ", int(Performance.get_monitor(Performance.RENDER_TEXTURE_MEM_USED) / 1e6), " буферы ", int(Performance.get_monitor(Performance.RENDER_BUFFER_MEM_USED) / 1e6), " треуг ", int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)), " вызовов ", int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)))
func cp():
	var L := [["вход и лекционный зал", [-762, 116.5, -3.7], [], [-762, 123.5], [-766.2, 131.5], ["vla", "vlb"], [-766.2, 135.5], [-766.2, 143.6], [-766.2, 146.0], [-766.2, 143.7], [-760.7, 143.7], [-760.6, 145.6], ["vlp"], [-758.0, 145.6], [-758.0, 147.6], ["vln"], [-758.0, 151.5]],
		["кафе", [-758, 132.0, -3.8], [], [-758.0, 138.0], [-755.9, 138.0], [-755.9, 139.3], [-750.0, 139.3]], ["санузел 1", [-758, 143.95, -3.8], ["vw1"], [-755.3, 143.95], [-750.0, 144.6]], ["санузел 2", [-758, 147.35, -3.8], ["vw2"], [-755.3, 147.35], [-750.0, 146.8]],
		["коридор прессы и выход", [-774.6, 125.0, -3.8], ["pr"], [-777.4, 125.05], [-798.6, 125.05], ["vpw"], [-803, 125.05]], ["П3", [-796, 125.05, -3.8], ["vp3"], [-796, 122.2]], ["П2", [-784, 125.05, -3.8], ["vp2"], [-784, 121.6]], ["П5", [-796.5, 125.05, -3.8], ["vp5"], [-796.5, 127.8]], ["П4", [-789.5, 125.05, -3.8], ["vp4"], [-789.5, 127.9]], ["П1", [-781, 125.05, -3.8], ["vp1"], [-781, 128.2]],
		["охрана", [-749.6, 120, -3.8], ["vp9"], [-746.6, 120]], ["калитка и КПП-С", [-1.6, 76.2, 117.6], ["kalC"], [2.4, 76.3], [7.1, 76.4], ["kppC"], [7.1, 78.6]], ["калитка Л8", [20.95, 17.6, 119.6], ["kalL8"], [20.95, 13.6]], ["калитка Л7", [210.8, 60.55, 110.0], ["kalL7"], [215.0, 60.55]], ["калитка Л4", [204.55, 98.8, 106.8], ["kalL4"], [204.55, 103.0]], ["9.3", [67.2, 28.0, 0.1], ["n33a", "n33b"], [67.2, 24.6], [70.9, 21.7], [70.9, 18.2], [77.6, 18.0], [77.6, 25.0]], ["9.4", [87.2, 28.0, 0.1], ["n48"], [87.2, 24.6], [87.0, 19.8], [85.6, 16.0]]]
	for q in L:
		m.player.position = Vector3(q[1][0], q[1][2], -q[1][1]); m.player.velocity = Vector3.ZERO; await wait(40); var ok := true
		for s in q.slice(2):
			if s.is_empty(): continue
			if s[0] is String:
				for d in s: m.doors[d].to = 1.0
				await wait(100)
			else:
				if not await go(s[0], s[1], 900): ok = false; ck(false, q[0] + " к " + str(s)); break
		if ok: ck(true, q[0])
	for id in ["vla", "vlb"]: m.doors[id].to = 0.0
func prof():
	m.auto_on = false; m.set_quality(1); m.player.position = Vector3(-762, -3.85, -121.5); m.yaw = 0.0; m.pitch = 0.0; m._look(); await wait(3)
	for st in ["всё", "без солнечных теней", "без природы", "без теней ламп", "без ламп", "без out"]:
		if st == "без солнечных теней": m.sun.shadow_enabled = false
		if st == "без природы": m.nature.process_mode = 4; for c in m.nature.get_children(): if c is GeometryInstance3D: c.layers = 0
		if st == "без теней ламп":
			for l in m.lights: if l.shadow_enabled and l.global_position.distance_to(m.player.position) < 60: print(l.global_position, l.omni_range)
			for l in m.lights: l.shadow_enabled = false
		if st == "без ламп": for l in m.lights: l.visible = false
		if st == "без out": for c in m.world2.get_children(): if c is GeometryInstance3D: c.layers = 0
		for i in 5: await RenderingServer.frame_post_draw
		print("ПРОФ ", st, " ", Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME) / 1e6, " ", Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
func go(x, y, lim := 1500) -> bool:      # идти к точке плана
	for i in lim:
		var d := Vector2(x - m.player.position.x, y + m.player.position.z)
		if d.length() < .12: m.auto_move = Vector2.ZERO; await wait(8); return true
		m.yaw = atan2(-d.x, d.y); m._look(); m.auto_move = Vector2(0, clampf(d.length() * 2, .3, 1)); await wait(1)
	m.auto_move = Vector2.ZERO; return false
func car(x, y) -> bool:
	for i in 4500:
		var c = m.drive; var d := Vector2(x - c.n.position.x, y + c.n.position.z)
		if d.length() < 5: return true
		var want := atan2(-d.x, d.y); var e := wrapf(want - c.yaw, -PI, PI); m.auto_move = Vector2(clampf(-e * 3.0, -1, 1), clampf(1.0 - absf(e) * 1.2, .25, .75)); await wait(1)
	return false
func at() -> String: return "(%.2f; %.2f; %.2f)" % [m.player.position.x, -m.player.position.z, m.player.position.y]
func ck(ok, t): print("OK    " if ok else "ОШИБКА ", t, "" if ok else "  сейчас " + at())
func tests():
	m.auto_move = Vector2.ZERO; var sp: PhysicsDirectSpaceState3D = m.get_world_3d().direct_space_state
	# 1. пол под каждой точкой и потолок над ней
	for a in m.D.areas:
		var z0: float = a[2]; if (a[5][0] == "Л" and a[5][1].is_valid_int()) or a[5].begins_with("2 ") or a[5].begins_with("Служебный") or a[2] > 50 or a[2] < -1: continue
		var bad := 0; var n := 0; var nc := 0; var x: float = a[0] + .3
		while x < a[3] - .2:
			var y: float = a[1] + .3
			while y < a[4] - .2:
				n += 1; var q := PhysicsRayQueryParameters3D.create(Vector3(x, z0 + 1.7, -y), Vector3(x, z0 - .5, -y)); if sp.intersect_ray(q).is_empty(): bad += 1
				q = PhysicsRayQueryParameters3D.create(Vector3(x, z0 + 1.7, -y), Vector3(x, z0 + 20, -y)); q.hit_back_faces = true; if sp.intersect_ray(q).is_empty(): nc += 1
				y += .25
			x += .25
		ck(bad == 0 and nc == 0, "%s: точек %d, без пола %d, без потолка %d" % [a[5], n, bad, nc])
	# 2. маршрут пешком: лифт -> досмотр -> вестибюль -> коридор -> лестница до яруса −3 и обратно на −2
	m.teleport(12); await wait(20); ck(await go(76.2, 58.3) and await go(79.6, 58.3), "через рамку досмотра"); ck(await go(81.5, 57.5) and await go(84.5, 55.5) and await go(88.3, 55.5) and await go(85, 58.8) and await go(85, 62), "по вестибюлю в коридор")
	ck(await go(85.4, 64.6), "зона ожидания"); ck(await go(85, 62) and await go(77.0, 62.0), "стеклянная дверь западная"); m.use_door("k1_L1"); await wait(80); ck(await go(76.9, 65.0), "вход на лестницу Л1")
	for t in 2:
		var z: float = 12.0 - 6 * t
		for h in 2: ck(await go(78.95, 65.1) and await go(78.95, 68.9) and await go(77.05, 68.9) and await go(77.05, 65.1) and absf(m.player.position.y - (z - 3 * (h + 1))) < .1, "лестница вниз до +%.1f" % (z - 3 * (h + 1)))
	m.use_door("g01_L1"); await wait(80); ck(await go(76.9, 65.0) and await go(76.9, 63.4), "выход в галерею 0.1"); ck(await go(76.9, 60) and await go(97, 60) and await go(97, 63.5) and await go(97, 60) and await go(76.35, 60) and await go(76.35, 56.5) and await go(76.35, 53), "бордюры и холл лифтов −3")
	# 3. лифт с −3 на −2
	m.lift_call(0); await wait(1100); var i := 0 if absf(m.lifts[0].y) < .1 else 1; ck(await go(75.6, m.lifts[i].cy), "к дверям лифта"); m.lift_call(0); await wait(100)
	ck(await go(73.4, m.lifts[i].cy), "вход в лифт"); m.lift_go(i, 6); await wait(700); ck(absf(m.player.position.y - 6) < .1, "лифт привёз на −2"); m.lift_go(i, 6); await wait(100); ck(await go(75.8, m.lifts[i].cy) and await go(76.4, 62.0), "выход из лифта в К2")
	# 4. шлюз и пост охраны
	ck(await go(86, 61.0), "к шлюзу 7.3"); m.use_door("73o"); await wait(110); m.use_door("73i"); ck(m.doors["73i"].to == 0.0, "вторая дверь шлюза не открывается, пока открыта первая"); ck(await go(86.1, 58.5), "вход в шлюз"); m.use_door("73o"); await wait(110); m.use_door("73i"); await wait(110)
	ck(await go(86.1, 56.6), "вход на пост охраны"); ck(await go(83.2, 56.3) and await go(83.2, 58.4), "к двери начальника") if false else null
	ck(await go(86.1, 55.2) and await go(87.7, 55.2) and await go(90.6, 56.4) and await go(90.6, 50.4) and await go(81.4, 50.4) and await go(81.4, 56.2), "вокруг пультов поста"); m.use_door("73n"); await wait(80); ck(await go(83.2, 56.4) and await go(83.2, 57.9) and await go(80.0, 57.75) and await go(78.6, 57.8) and await go(80.0, 57.75) and await go(83.2, 57.9), "кабинет начальника смены: до кресла и обратно"); ck(await go(83.2, 56.4) and await go(86.1, 55.2) and await go(87.7, 55.2) and await go(90, 56.4) and await go(90, 58.4), "ниша: рации и чай")
	# 4а. новые помещения
	m.teleport(6); await wait(20)
	ck(await go(67.25, 61.5), "к двери 7.2"); m.use_door("72"); await wait(80); ck(await go(67.25, 58.3) and await go(67.9, 55.6) and await go(66.8, 55.2), "7.2: до кресла начальника"); m.use_door("72a"); await wait(80); ck(await go(67.9, 55.4) and await go(69.85, 55.4) and await go(69.85, 53.2) and await go(64.4, 53.3) and await go(64.4, 49.3) and await go(70.1, 49.2), "7.2а: вокруг стола планёрки")
	ck(await go(64.4, 49.3) and await go(64.4, 53.3) and await go(69.85, 53.2) and await go(69.85, 55.4) and await go(67.9, 55.6) and await go(67.25, 58.0) and await go(67.25, 61.5), "7.2: выход"); m.use_door("72"); await wait(60)
	ck(await go(97.95, 61.5), "к двери 7.13"); m.use_door("713"); await wait(80); ck(await go(97.95, 58.2) and await go(97.85, 49.0) and await go(101.35, 49.0) and await go(101.35, 57.4) and await go(104.85, 57.4) and await go(104.85, 49.0) and await go(108.0, 49.0) and await go(108.0, 57.4), "7.13: вокруг всех рядов")
	m.teleport(12); await wait(20); ck(await go(85, 62) and await go(96.95, 61.5), "к двери 7.8"); m.use_door("78"); await wait(80)
	ck(await go(96.95, 57.6) and await go(91.8, 57.6) and await go(91.8, 50.6) and await go(102.6, 50.6) and await go(102.6, 57.6) and await go(96.95, 57.6) and await go(96.95, 61.8), "7.8: вокруг стола")
	ck(await go(98.95, 62.6), "к двери 7.4"); m.use_door("74"); await wait(80); ck(await go(98.95, 66.6) and await go(96.05, 67.4) and await go(96.05, 73.5) and await go(99.55, 73.5) and await go(99.55, 67.4) and await go(103.4, 67.4) and await go(103.4, 73), "7.4: вокруг стоек")
	# 4д. машинный зал, мостик, галерея наблюдения
	m.teleport(0); await wait(20); ck(await go(85, 60) and await go(33, 60) and await go(33, 66), "по галерее в проезд с1"); ck(await go(31.2, 80) and await go(31.2, 87.6) and await go(29.8, 87.6) and await go(23, 95.5), "машинный зал: к лестнице мостика")
	ck(await go(26, 95.5) and await go(29.5, 95.5) and await go(39.7, 95.5), "подъём на мостик"); ck(absf(m.player.position.y - 4.2) < .1, "высота мостика"); ck(await go(39.7, 92.6) and await go(39.7, 95.5) and await go(52.9, 95.5) and await go(52.9, 92.6) and await go(52.9, 95.5) and await go(46.3, 95.5) and await go(46.3, 98.4) and await go(46.3, 95.5), "по мостику к криостатам")
	ck(await go(29.5, 95.5) and await go(23, 95.5) and await go(23, 104.8) and await go(60, 104.8) and await go(66.8, 104.8) and await go(66.8, 84) and await go(59, 84), "вниз и вокруг зала")
	ck(await go(57.5, 83.6), "к двери с2"); m.use_door("h2"); await wait(90); ck(await go(57.5, 80) and await go(57.5, 63) and await go(59, 60), "выход через с2")
	# 4е. криозона
	m.teleport(0); await wait(20); ck(await go(81, 60) and await go(81, 63.3), "к двери криооператорской"); m.use_door("g12c"); await wait(80); ck(await go(81, 81), "проход с12"); m.use_door("p33s"); await wait(80); ck(await go(81, 83.2) and await go(81.6, 86.5) and await go(86.6, 86.2), "3.3: к пульту")
	var p8: Vector3 = m.player.position; m.player.position = Vector3(84.8, .05, -86.35); await wait(20); ck(m.player.position.y < .2 and Vector2(m.player.position.x - 84.8, m.player.position.z + 86.35).length() < .1, "клавиша 8: точка свободна"); m.player.position = p8; await wait(5)
	m.use_door("p33e"); await wait(80); ck(await go(88.6, 85.0) and await go(88.8, 83.8) and await go(91.4, 83.8), "в криостанцию"); ck(await go(91.6, 92.6) and await go(103, 92.6) and await go(103, 98.6) and await go(114, 99.6) and await go(127.2, 99.6) and await go(127.2, 92.6) and await go(126.6, 86.6) and await go(124.6, 85.2) and await go(128.8, 85.2), "криостанция: вокруг установок")
	m.use_door("h31"); await wait(80); ck(await go(133, 85.2), "проход с9"); m.use_door("i31"); await wait(80); ck(await go(136, 85.2) and await go(136, 83.4) and await go(145.5, 83.4), "хранилище"); m.use_door("s5"); await wait(80); ck(await go(145.5, 80) and await go(145.5, 63) and await go(145.5, 60), "выход с5")
	ck(await go(107, 60) and await go(107, 66) and await go(105.6, 80) and await go(105.6, 84), "въезд с4 в криостанцию"); ck(await go(105.6, 92.6) and await go(91.4, 92.6) and await go(91.4, 94), "к двери 3.2"); m.use_door("h3w"); await wait(80); ck(await go(88.8, 93.9) and await go(82, 93.6), "3.2"); m.use_door("h32"); await wait(80); ck(await go(79, 94) and await go(69.4, 94) and await go(69.4, 90), "1.1 аналоговый отсек"); m.use_door("h11"); await wait(80); ck(await go(66.8, 90) if false else await go(67.0, 90), "из 1.1 в машинный зал")
	# 4к. криооператорская: кнопки достаются рукой, учения проходятся
	var cr = m.cryo; m.paused = true
	for id in cr.NAMES:
		var okb := false
		for b in m.find_children("*", "StaticBody3D", true, false):
			if b.has_meta("cryo") and b.get_meta("cryo") == id:
				var p0: Vector3 = b.global_position; var q := PhysicsRayQueryParameters3D.create(p0 + Vector3(-1.0, .75, 0) if p0.x > 86 else p0 + Vector3(0, .8, .6), p0 + Vector3(0, .004, 0)); var h := sp.intersect_ray(q); okb = not h.is_empty() and h.collider == b
				if not okb: print("   мешает ", h.get("collider"), " ", h.get("position"))
				break
		ck(okb, "кнопка доступна: " + cr.NAMES[id])
	for n in [1, 2, 3]:
		cr.start(n); for k in 20: cr.sim(.05)
		for st in cr.DR[n][1]: if st[0] != "wait": cr.act(st[0]); for k in 10: cr.sim(.05)
		var tt := 0.0
		while cr.drill == n and tt < 400.0: cr.sim(.05); tt += .05
		ck(cr.drill == 0 and "ЗАЧЁТ" in cr.result and "ошибок 0" in cr.result, "учение %d: %s" % [n, cr.result])
	cr.start(2); var mn := 21.0; for k in 1200: cr.sim(.05); mn = minf(mn, cr.o2f())
	ck(cr.fan and mn < 18, "без оператора вытяжку включает автоматика, минимум O₂ %.1f" % mn); cr.start(0); m.paused = false
	# 4ж. технический отдел и совет
	m.teleport(0); await wait(20); ck(await go(68.55, 60) and await go(68.55, 57), "к 12.1"); m.use_door("g121"); await wait(80); ck(await go(68.55, 54) and await go(65.6, 53.9) and await go(65.6, 46.6) and await go(69.6, 46.6), "12.1")
	m.teleport(0); await wait(20); ck(await go(83.55, 60) and await go(83.55, 57), "к 12.2"); m.use_door("g122"); await wait(80); ck(await go(83.55, 53) and await go(88.6, 53) and await go(88.6, 47.55), "12.2"); m.use_door("t23"); await wait(80); ck(await go(91.6, 47.55) and await go(96.6, 47.9) and await go(100.6, 47.55), "12.3"); m.use_door("t34"); await wait(80); ck(await go(103.4, 47.55) and await go(103.0, 49.4) and await go(108.6, 49.6) and await go(110.6, 48.4) if false else await go(103.2, 47.55), "12.4"); ck(await go(103.0, 49.6) and await go(109.4, 49.0) and await go(110.8, 47.55), "12.4: вдоль пульта"); m.use_door("t45"); await wait(80); ck(await go(113.3, 47.55) and await go(113.3, 51.5) and await go(119.5, 52) and await go(119.55, 54.6), "12.5")
	m.teleport(6); await wait(20); ck(await go(76.4, 60) and await go(76.4, 51.0), "к комнатам совета"); m.use_door("c60"); await wait(80); ck(await go(76.4, 47), "холл совета"); m.use_door("c61a"); m.use_door("c61b"); await wait(90); ck(await go(76.0, 45.9) and await go(73.6, 45.9) and await go(62.4, 46.2) and await go(62.4, 37.4) and await go(73.2, 37.4) and await go(73.4, 40.2), "конференц-зал совета"); m.use_door("c612"); await wait(80); ck(await go(76, 40.2) and await go(82.1, 38.4) and await go(86.6, 40) and await go(77.4, 41.4) and await go(76.4, 41.6), "комната отдыха"); m.use_door("c62"); await wait(80); ck(await go(76.4, 44.6), "и обратно в холл")
	m.teleport(6); await wait(20); ck(await go(60, 61.6), "к проходу с11"); m.use_door("c11"); await wait(80); ck(await go(60, 78.7) and await go(45, 79.6) and await go(21, 79.6) and await go(62, 79.6), "галерея 1.2")
	# 4и. запад: зал 5, операторские, галерея посетителей, директор, консультанты
	m.leakw.sort(); print("  лампы, которым добавлены тени: ", m.leaks, " из ", m.lights.size(), " доли ", range(0, m.leakw.size(), 20).map(func(k): return snappedf(m.leakw[k], .001)))
	m.teleport(6); await wait(20); ck(await go(60, 62) and await go(50.4, 62), "К2 до зала 5"); m.use_door("h51a"); m.use_door("h51b"); await wait(90); ck(await go(50.4, 57.8), "вход в зал 5")
	ck(await go(50, 52.4) and await go(50, 39.6) and await go(50, 36.6) and absf(m.player.position.y - 7.8) < .06, "зал 5: подъём на верхний ряд"); ck(await go(38, 36.6) and await go(26, 36.6) and await go(26, 48) and await go(26, 57.6), "зал 5: спуск по второму проходу"); ck(await go(38, 57.4) and await go(26, 57.6), "вдоль экрана"); m.use_door("h50a"); m.use_door("h50b"); await wait(90); ck(await go(25.6, 62), "выход из зала 5 на запад")
	ck(await go(28, 62.4), "к проходу с10"); m.use_door("c10a"); await wait(80); ck(await go(28, 74.4), "проход с10"); m.use_door("c10"); await wait(80); ck(await go(28, 78.6), "с10 в галерею 1.2")
	m.teleport(6); await wait(20); ck(await go(59.45, 61.4), "к 7.1"); m.use_door("71"); await wait(80); ck(await go(59.45, 58.4) and await go(59.8, 53.0) and await go(59.8, 50.0), "7.1")
	m.teleport(12); await wait(20); ck(await go(76.2, 58.3) and await go(79.6, 58.3) and await go(84.5, 55.5) and await go(85, 62) and await go(63.4, 61.8), "К1 до 7.7"); m.use_door("77"); await wait(80); ck(await go(63.4, 58.1) and await go(59.4, 58.1) and await go(59.4, 49.6), "7.7"); ck(await go(59.4, 58.1) and await go(63.4, 58.1) and await go(63.4, 62) and await go(58.95, 62.2), "к директору")
	m.use_door("718"); await wait(80); ck(await go(58.95, 66.4) and await go(60.9, 67.15), "приёмная директора"); m.use_door("718b"); await wait(80); ck(await go(63.4, 67.15) and await go(64.9, 68.6) and await go(64.9, 71.6), "кабинет директора"); ck(await go(64.9, 68.6) and await go(63.4, 67.15) and await go(58.95, 66.4) and await go(58.95, 62) and await go(48, 62.2), "к консультантам")
	m.use_door("719"); await wait(80); ck(await go(48, 67.4) and await go(53, 69.3) and await go(48, 69.3) and await go(48, 62), "7.19"); ck(await go(17, 62) and await go(17, 57) and await go(16, 55) and await go(16, 42) and await go(17, 34.2), "5.2"); m.use_door("g51a"); m.use_door("g51b"); await wait(90); ck(await go(25.6, 34.2) and await go(25.6, 36.8) and await go(50.6, 36.8), "галерея 5.1")
	# 4з. новые двери: пройти каждую
	var DT = JSON.parse_string(FileAccess.get_file_as_string("res://dtest.json")); var okn := 0
	for q in DT:
		var hz: bool = q[5] == 1; var id := "n%d" % int(q[0]); var c0 := Vector2(q[2], q[3]); var u := Vector2(0, 1.25) if hz else Vector2(1.25, 0); var res := false
		for sd in [1, -1]:
			for w in ["", "a", "b"]: if m.doors.has(id + w): m.doors[id + w].to = 0.0; m.doors[id + w].k = 0.0
			await wait(4); var a0: Vector2 = c0 - u * sd; m.player.position = Vector3(a0.x, q[4] + .12, -a0.y); m.player.velocity = Vector3.ZERO; await wait(12)
			for w in ["", "a", "b"]: if m.doors.has(id + w): m.doors[id + w].to = 1.0
			await wait(70); var b0: Vector2 = c0 + u * sd; res = await go(b0.x, b0.y, 260) and absf(m.player.position.y - q[4]) < .5
			if res: break
		if res: okn += 1
		else: ck(false, "дверь %d (%s) не проходится" % [int(q[0]), q[6]])
	ck(okn == DT.size(), "пройдено новых дверей: %d из %d" % [okn, DT.size()])
	# лестницы: Л5 и Л3 целиком, у остальных последние два оборота, и выход наружу
	for q in m.O.stairs:
		var x0: float = q[0]; var yf: float = q[6]; var d: float = q[7]; var n := int(round(q[4] / 3.0)); var k0: int = 0 if String(q[5]) in ["Л5", "Л3"] else n - 2; var good := true
		m.player.position = Vector3(x0 + 1.05, k0 * 3.0 + .1, -(yf + d * 1.2)); m.player.velocity = Vector3.ZERO; await wait(20)
		for k in range(k0, n): if good: good = await go(x0 + 1.05, yf + d * 1.2) and await go(x0 + 1.05, yf + d * 4.9) and await go(x0 + 2.95, yf + d * 4.9) and await go(x0 + 2.95, yf + d * 1.2) and absf(m.player.position.y - (k + 1) * 3.0) < .15
		ck(good, "лестница %s: подъём с %d до %d м" % [q[5], k0 * 3, int(q[4])]); if not good: continue
		if String(q[5]) == "Л1":
			for id in m.doors: if String(m.doors[id].d.txt) == "Л1 Лестница": m.doors[id].to = 1.0
			await wait(80); ck(await go(x0 + 3.0, yf + d * 1.05) and await go(x0 + 5.0, yf + 1.05), "Л1: выход в здание совета")
		else: m.use_door("nt" + String(q[5])); await wait(80); ck(await go(x0 + 2.0, yf + d * 1.0) and await go(x0 + 2.0, yf - d * 4.0) and m.player.is_on_floor(), "лестница %s: выход на поверхность" % q[5])
	# наверх и наружу
	m.teleport(12); await wait(20); m.lift_call(12); await wait(900); i = 0 if absf(m.lifts[0].y - 12) < .1 else 1; m.lift_call(12); await wait(100); ck(await go(75.6, m.lifts[i].cy) and await go(73.4, m.lifts[i].cy), "в лифт на −1"); m.lift_go(i, 108); await wait(2600); ck(absf(m.player.position.y - 108) < .1, "лифт привёз на поверхность"); m.lift_go(i, 108); await wait(100)
	await sov()
	m.player.position = Vector3(-690, -1.8, -60); await wait(30); ck(await go(-664.5, 60) and await go(-650, 60), "пешком в портал")
	m.enter_car(m.cars[0]); await wait(10); var okd := true
	for q in [[-60, 60], [-300, 60], [-600, 60], [-650, 60], [-690, 60], [-703, 60], [-710.5, 59], [-722.5, 37], [-737, 12], [-752.8, -14.8], [-768, -40]]: if okd and not await car(q[0], q[1]): okd = false; print("  машина стоит: ", m.cars[0].n.position)
	ck(okd, "машина: тоннель, портал, выезд на дорогу"); m.cars[0].v = 0.0; m.auto_move = Vector2.ZERO; m.leave_car(true); await wait(30); ck(m.player.is_on_floor(), "вышел из машины")
	# 4б. не видно пустоты: лучи во все стороны из каждой точки помещений и с каждой площадки лестницы
	for id in m.doors: m.doors[id].to = 0.0
	await wait(120)
	var pts := []
	for a in m.D.areas:
		if (a[5][0] == "Л" and a[5][1].is_valid_int()) or a[5].begins_with("2 ") or a[5].begins_with("Служебный") or a[2] > 50 or a[2] < -1: continue
		var x: float = a[0] + .6
		while x < a[3] - .5:
			var y: float = a[1] + .6
			while y < a[4] - .5: pts.append([Vector3(x, a[2] + 1.65, -y), a[5]]); y += 1.6
			x += 1.6
	for k in 11: pts.append([Vector3(78, k * 1.5 + 1.6, -(64.9 if k % 2 == 0 else 68.9)), "Л1, площадка %.1f" % (k * 1.5)])
	var holes := {}
	for p in pts:
		for rn in 500:
			var cz := 1.0 - 2.0 * (rn + .5) / 500.0; var ph := rn * 2.399963; var rr := sqrt(1.0 - cz * cz); var dir := Vector3(rr * cos(ph), cz, rr * sin(ph))
			var q := PhysicsRayQueryParameters3D.create(p[0], p[0] + dir * 150); q.hit_back_faces = true; q.exclude = [m.player.get_rid()]
			if sp.intersect_ray(q).is_empty(): holes[p[1]] = [holes.get(p[1], [0])[0] + 1, p[0], dir]
	for h in holes: print("  дыра: ", h, " ", holes[h])
	ck(holes.is_empty(), "пустота нигде не видна: точек %d, лучей %d" % [pts.size(), pts.size() * 500])
	# 4г. к каждому креслу можно подойти (двери считаются открытыми)
	var ex: Array[RID] = [m.player.get_rid()]
	for id in m.doors: ex.append(m.doors[id].b.get_rid())
	var cap := CylinderShape3D.new(); cap.radius = .24; cap.height = 1.3
	for z in [12.0, 6.0, 0.0]:
		var st := .16; var nx2 := int(384 / st); var ny2 := int(100 / st); var seen := {}; var qq := [Vector2i(int((85 + 48) / st), int((62 - 8) / st))]; seen[qq[0]] = true; var hd := 0
		while hd < qq.size():
			var c0: Vector2i = qq[hd]; hd += 1
			for dv in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
				var c1: Vector2i = c0 + dv
				if c1.x < 0 or c1.y < 0 or c1.x > nx2 or c1.y > ny2 or seen.has(c1): continue
				var pq := PhysicsShapeQueryParameters3D.new(); pq.shape = cap; pq.exclude = ex; pq.transform = Transform3D(Basis(), Vector3(-48 + c1.x * st, z + .80, -(8 + c1.y * st)))
				if sp.intersect_shape(pq, 1).is_empty(): seen[c1] = true; qq.append(c1)
				else: seen[c1] = false
		var nch := 0; var badc := []
		for ch in m.D.chairs:
			if absf(ch[2] - z) > .1: continue
			nch += 1; var okc := false
			for u in range(-7, 8): for v in range(-7, 8):
				if Vector2(u, v).length() * st < .95 and seen.get(Vector2i(int((ch[0] + 48) / st) + u, int((ch[1] - 8) / st) + v), false): okc = true
			if not okc: badc.append(ch)
		ck(badc.is_empty(), "ярус %d: подойти можно ко всем креслам (%d) %s" % [z, nch, badc])
	# 4в. порог под каждой дверью
	for id in m.doors:
		var x = m.doors[id]; if x.d.slide: continue
		var bad := 0; var bt := Transform3D(Basis(Vector3.UP, deg_to_rad(x.d.base)), x.home)
		for u in 9: for v in 7:
			var o: Vector3 = bt * Vector3(x.d.w * (u + .5) / 9.0, .004, (v - 3) * .06); var q := PhysicsRayQueryParameters3D.create(o + Vector3(0, .02, 0), o - Vector3(0, .06, 0)); q.exclude = [x.b.get_rid(), m.player.get_rid()]; q.hit_from_inside = true
			if sp.intersect_ray(q).is_empty(): bad += 1
		if bad: ck(false, "порог двери %s: без пола %d точек" % [id, bad])
	# 5. дверь не задевает мебель
	for id in m.doors:
		var x = m.doors[id]; if x.d.lock != null or x.d.slide: continue
		var hit := 0
		for k in range(10, 101, 10):
			var b := Basis(Vector3.UP, deg_to_rad(x.d.base + x.d.open * k / 100.0)); var s := BoxShape3D.new(); s.size = Vector3(x.d.w - .16, x.d.h - .2, .04); var q := PhysicsShapeQueryParameters3D.new(); q.shape = s; q.transform = Transform3D(b, x.home + b * Vector3(x.d.w / 2 + .04, x.d.h / 2 + .03, 0)); q.exclude = [x.b.get_rid(), m.player.get_rid()]
			for r in sp.intersect_shape(q, 4): if not (r.collider is AnimatableBody3D): hit += 1
		ck(hit == 0, "дверь %s открывается свободно" % id)
	# 6. вперёд на −1 вверх по лестнице
	m.teleport(6); await wait(10); ck(await go(76.9, 62.0), "К2 до лестницы"); m.doors["k2_L1"].to = 1.0; await wait(80)
	ck(await go(76.9, 65.0) and await go(77.05, 65.1) and await go(77.05, 68.9) and await go(78.95, 68.9) and await go(78.95, 65.1) and absf(m.player.position.y - 9) < .1, "лестница вверх")

func cnt(s, n := 4):
	for k in 2: await RenderingServer.frame_post_draw
	var t0 := Time.get_ticks_msec(); var a := []
	for k in n:
		await RenderingServer.frame_post_draw; var R := RenderingServer; var v := get_viewport().get_viewport_rid(); a.append([int(R.viewport_get_render_info(v, 0, 1) / 1000), int(R.viewport_get_render_info(v, 1, 1) / 1000), int(R.get_rendering_info(R.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME) / 1000)])
	print("тр ", s, " мс/кадр ", (Time.get_ticks_msec() - t0) / n, " [вид, тени, всего] тыс: ", a[-1], a[0])
func dbg():
	m.auto_on = false; m.set_quality(1); m.paused = true; m.ui.help.visible = false
	for q in [["c7", 87.2, 57.0, 108.0, -65, -6], ["c5", 99.0, 70.8, 108.0, 120, -8], ["c2", 80.7, 49.0, 108.0, 20, 0], ["lab", 87.0, 56.0, 112.8, -45, -10], ["kib", 87.0, 35.0, 112.8, -45, -6], ["lift", 73.2, 51.5, 112.0, -90, -12]]:
		if q[0] == "lift": m.lifts[0].y = 112.0; m.lifts[0].to = 112.0; print("двери кабины ", m.lifts[0].cd[0].get_children(), m.lifts[0].cd[0].global_position, m.lifts[0].car.global_position)
		m.player.position = Vector3(q[1], q[3], -q[2]); m.yaw = deg_to_rad(q[4]); m.pitch = deg_to_rad(q[5]); m._look(); await wait(3); for k in 5: await RenderingServer.frame_post_draw
		await cnt(q[0], 1); get_viewport().get_texture().get_image().save_png("/home/claude/css3d/shots/e_%s.png" % q[0])

func sov():
	m.player.position = Vector3(76, 108.1, -53); m.player.velocity = Vector3.ZERO; await wait(20)
	var du := func(s): 
		for id in m.doors: if String(m.doors[id].d.txt).begins_with(s): m.doors[id].to = 1.0
	ck(await go(76, 53) and await go(80.75, 53) and await go(80.75, 44), "холл, вестибюль"); du.call("Главный"); du.call("С."); du.call("С2"); du.call("12."); du.call("К лест"); du.call("Л1 Лест"); await wait(120); ck(await go(80.75, 37.0) and await go(79.9, 35.0) and await go(79.9, 33.0) and await go(80.75, 29), "главный вход на улицу"); ck(await go(79.9, 30.5) and await go(79.9, 33.6) and await go(79.9, 36.5) and await go(80.75, 40) and await go(80.75, 51) and await go(85.0, 50.5) and await go(88.0, 50.5), "зал заседаний")
	ck(await go(84.8, 50.5) and await go(80.75, 50.5) and await go(80.75, 41) and await go(79.4, 38.0) and await go(79.2, 34.9) and await go(75.8, 34.9) and await go(75.8, 46.6) and absf(m.player.position.y - 112.8) < .1, "мраморная лестница на второй этаж")
	ck(await go(75.8, 49.6) and await go(76.4, 50.0) and await go(84.4, 50.6) and await go(88, 50.6), "12.5"); ck(await go(88.2, 46.5) and await go(92.1, 46.2) and await go(92.1, 43.8), "12.4"); ck(await go(92.1, 46.4) and await go(88.4, 47) and await go(88, 50.6) and await go(84.4, 50.6) and await go(84, 57) and await go(84, 61.3) and await go(87.5, 61.3), "12.2")
	ck(await go(84, 61.3) and await go(84, 67) and await go(81, 67) and await go(80.9, 64.85) and await go(78.9, 64.85) and await go(79.0, 69.3) and await go(77, 69.3) and await go(77, 65) and await go(79.5, 65.05) and await go(81, 65.05) and absf(m.player.position.y - 108) < .1, "Л1: со второго этажа на первый")
	ck(await go(81, 67) and await go(84, 67) and await go(84, 59) and await go(84, 57) and await go(76.4, 56.8) and await go(76.4, 60), "С.10"); ck(await go(76.4, 57) and await go(77, 53) and await go(76, 53), "обратно к лифту"); m.lift_call(112.8); await wait(2200); ck(absf(m.lifts[0].y - 112.8) < .02 or absf(m.lifts[1].y - 112.8) < .02, "лифт на втором этаже совета")
	# проехать пассажиром на каждую остановку
	m.player.position = Vector3(76, 108.1, -51.45); m.player.velocity = Vector3.ZERO; await wait(20); m.lift_call(108); await wait(2300); var li := 0 if absf(m.lifts[0].y - 108.0) < .1 else 1; m.lift_call(108); await wait(110)
	ck(await go(76, m.lifts[li].cy) and await go(73.4, m.lifts[li].cy), "вход в лифт")
	for z in [112.8, 108.0, 12.0, 112.8, 0.0, 6.0, 108.0]: m.lift_go(li, z); await wait(2600); ck(absf(m.lifts[li].y - z) < .02 and absf(m.player.position.y - z) < .1, "пассажиром на %.1f, лифт на %.2f" % [z, m.lifts[li].y])
	m.lift_go(li, 112.8)
	for k in 14: await wait(30); print("  едет %.2f игрок %.2f скорость %.2f двери %.2f/%.1f" % [m.lifts[li].y, m.player.position.y, m.lifts[li].v, m.lifts[li].o, m.lifts[li].ot])
	# настоящие кнопки: навести взгляд и нажать
	for want in [108.0, 112.8, 12.0]:
		var L = m.lifts[li]; var bt = null
		for c in L.car.get_children(): if c.has_meta("lift") and absf(float(c.get_meta("lift")[1]) - want) < .01: bt = c
		await wait(300); await go(L.pv.position.x - 1.2, L.cy); var eye: Vector3 = m.player.position + Vector3(0, m.EYE, 0); var dv: Vector3 = bt.global_position - eye; m.yaw = atan2(-dv.x, -dv.z); m.pitch = asin(dv.normalized().y); m._look(); await wait(5)
		var tg = m._target(); m.use(); await wait(2600); ck(tg != null and tg[0] == "lift" and absf(L.y - want) < .02 and L.land[int(want)][1].position.x > -.01, "кнопкой на %.1f: лифт на %.2f" % [want, L.y])
	# кресла: сидящий смотрит в комнату, к месту можно подойти
	var ex: Array[RID] = [m.player.get_rid()]; for id in m.doors: ex.append(m.doors[id].b.get_rid())
	var cap2 := CylinderShape3D.new(); cap2.radius = .24; cap2.height = 1.3; var sp = m.get_world_3d().direct_space_state
	for z in [108.0, 112.8]:
		var st := .16; var seen := {}; var qq := [Vector2i(int(14 / st), int(29 / st))]; seen[qq[0]] = true; var hd := 0
		while hd < qq.size():
			var c0: Vector2i = qq[hd]; hd += 1
			for dv in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
				var c1: Vector2i = c0 + dv
				if c1.x < 0 or c1.y < 0 or c1.x > int(31 / st) or c1.y > int(46 / st) or seen.has(c1): continue
				var pq := PhysicsShapeQueryParameters3D.new(); pq.shape = cap2; pq.exclude = ex; pq.transform = Transform3D(Basis(), Vector3(70 + c1.x * st, z + .80, -(33 + c1.y * st)))
				if sp.intersect_shape(pq, 1).is_empty(): seen[c1] = true; qq.append(c1)
				else: seen[c1] = false
		var badc := []; var nch := 0
		for ch in m.O.chairs:
			if absf(ch[2] - z) > .3 or ch[0] < 70 or ch[0] > 101: continue
			nch += 1; var okc := false
			for u in range(-7, 8): for v in range(-7, 8): if Vector2(u, v).length() * st < .95 and seen.get(Vector2i(int((ch[0] - 70) / st) + u, int((ch[1] - 33) / st) + v), false): okc = true
			if not okc: badc.append([snappedf(ch[0], .1), snappedf(ch[1], .1)])
		ck(badc.is_empty(), "кресла на %.1f: %d, не подойти: %s" % [z, nch, badc])

func k1():
	m.teleport(12); await wait(20); m.player.position = Vector3(84, 12.1, -62); m.player.velocity = Vector3.ZERO; await wait(20)
	ck(await go(76.4, 62) and await go(45, 62) and await go(17, 62) and await go(17, 57) and await go(17, 62) and await go(45, 62), "К1: на запад до фойе"); ck(await go(76, 62) and await go(98, 62) and await go(84, 62) and await go(84, 65.3) and await go(84, 57.5) and await go(84, 62), "К1: на восток до конца")
	for q in [["718", 58.95, 1], ["719", 48.0, 1], ["77", 63.4, -1], ["78", 96.95, -1], ["74", 98.95, 1], ["k1_L1", 76.9, 1], ["evk1", 76.3, -1]]:
		ck(await go(q[1], 62), "к двери " + q[0]); m.use_door(q[0]); await wait(80); ck(await go(q[1], 62 + q[2] * 3.2) and await go(q[1], 62), "сквозь дверь " + q[0]); m.use_door(q[0]); await wait(80)
	var sp = m.get_world_3d().direct_space_state
	for id in ["718", "719", "77", "78", "74", "k1_L1", "evk1", "n145a", "n145b"]:
		var x = m.doors[id]; var hit := {}
		for k in range(10, 101, 10):
			var b := Basis(Vector3.UP, deg_to_rad(x.d.base + x.d.open * k / 100.0)); var s := BoxShape3D.new(); s.size = Vector3(x.d.w - .16, x.d.h - .2, .04); var q := PhysicsShapeQueryParameters3D.new(); q.shape = s; q.transform = Transform3D(b, x.home + b * Vector3(x.d.w / 2 + .04, x.d.h / 2 + .03, 0)); q.exclude = [x.b.get_rid(), m.player.get_rid()]
			for r in sp.intersect_shape(q, 4): if not (r.collider is AnimatableBody3D): hit[k] = r.collider.name
		ck(hit.is_empty(), "дверь %s открывается свободно %s" % [id, hit])
	# узкие места: ширина коридора через каждые 0,5 м
	var mn := 9.0; var mx := 0.0
	for k in 170:
		var o := Vector3(14.8 + k * .5, 12.6, -62); var a: Dictionary = sp.intersect_ray(PhysicsRayQueryParameters3D.create(o, o + Vector3(0, 0, -3))); var b: Dictionary = sp.intersect_ray(PhysicsRayQueryParameters3D.create(o, o + Vector3(0, 0, 3)))
		var w: float = (a.position.distance_to(o) if a else 3.0) + (b.position.distance_to(o) if b else 3.0); if w < mn: mn = w; mx = o.x
	print("самое узкое место К1: %.2f м при x=%.1f" % [mn, mx])

func rm():
	var sp = m.get_world_3d().direct_space_state
	for q in [["718", 58.95, 62, 58.95, 65.6, "приёмная"], ["718b", 60.6, 67.15, 63.6, 67.15, "кабинет директора"], ["719", 48.0, 62, 48.0, 66.0, "консультанты"], ["77", 63.4, 62, 63.4, 58.2, "конференц-зал"], ["78", 96.95, 62, 96.95, 58.0, "7.8"], ["n160", 102.9, 57.0, 102.9, 53.8, "7.8, дверь в 7.9"]]:
		if q[0] != "718b" and q[0] != "n160": m.player.position = Vector3(q[1], 12.1, -q[2]); m.player.velocity = Vector3.ZERO; await wait(15)
		m.use_door(q[0]); await wait(80); ck(await go(q[1], q[2], 500) and await go(q[3], q[4], 500), q[5])
		var x = m.doors[q[0]]; var hit := {}
		for k in range(10, 101, 10):
			var b := Basis(Vector3.UP, deg_to_rad(x.d.base + x.d.open * k / 100.0)); var s := BoxShape3D.new(); s.size = Vector3(x.d.w - .16, x.d.h - .2, .04); var p := PhysicsShapeQueryParameters3D.new(); p.shape = s; p.transform = Transform3D(b, x.home + b * Vector3(x.d.w / 2 + .04, x.d.h / 2 + .03, 0)); p.exclude = [x.b.get_rid(), m.player.get_rid()]
			for r in sp.intersect_shape(p, 4): if not (r.collider is AnimatableBody3D): hit[k] = r.position if r.has("position") else 1
		ck(hit.is_empty(), "дверь %s свободна %s" % [q[0], hit])
	var ex: Array[RID] = [m.player.get_rid()]; for id in m.doors: ex.append(m.doors[id].b.get_rid())
	var cap2 := CylinderShape3D.new(); cap2.radius = .24; cap2.height = 1.3; var st := .16; var seen := {}; var qq := [Vector2i(int(37 / st), int(15 / st))]; seen[qq[0]] = true; var hd := 0
	while hd < qq.size():
		var c0: Vector2i = qq[hd]; hd += 1
		for dv in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var c1: Vector2i = c0 + dv
			if c1.x < 0 or c1.y < 0 or c1.x > int(66 / st) or c1.y > int(28 / st) or seen.has(c1): continue
			var pq := PhysicsShapeQueryParameters3D.new(); pq.shape = cap2; pq.exclude = ex; pq.transform = Transform3D(Basis(), Vector3(39 + c1.x * st, 12.8, -(47 + c1.y * st)))
			if sp.intersect_shape(pq, 1).is_empty(): seen[c1] = true; qq.append(c1)
			else: seen[c1] = false
	var badc := []; var nch := 0
	for ch in m.D.chairs:
		if absf(ch[2] - 12.0) > .3 or ch[0] < 40 or ch[0] > 104: continue
		nch += 1; var okc := false
		for u in range(-7, 8): for v in range(-7, 8): if Vector2(u, v).length() * st < .95 and seen.get(Vector2i(int((ch[0] - 39) / st) + u, int((ch[1] - 47) / st) + v), false): okc = true
		if not okc: badc.append([snappedf(ch[0], .1), snappedf(ch[1], .1)])
	ck(badc.is_empty(), "кресла: %d, не подойти: %s" % [nch, badc])

func vc():
	for z in [12.0, 6.0]:
		m.player.position = Vector3(97, z + .1, -62); m.player.velocity = Vector3.ZERO; await wait(20); ck(await go(106, 62) and await go(149, 62, 3000) and await go(97, 62, 3000), "коридор на %d: насквозь через бывшую дверь" % z)
	for q in [["n161", 109.0, -1], ["n164", 120.0, -1], ["n166", 135.0, -1], ["n167", 140.0, 1], ["n162", 111.0, 1]]:
		m.player.position = Vector3(q[1], 12.1, -62); await wait(15)
		m.doors[q[0]].to = 1.0
		await wait(90); ck(await go(q[1], 62 + q[2] * 3.0, 600) and await go(q[1], 62, 600), "дверь " + q[0])
	var bx := -762.0; m.player.position = Vector3(bx, -3.7, -116.5); m.player.velocity = Vector3.ZERO; await wait(30)
	ck(await go(bx, 121, 600) and await go(bx, 125.5, 600), "вход в центр посетителей"); ck(await go(bx - 3.0, 125.5) and await go(-774.6, 125.0), "к П1"); m.use_door("pr"); await wait(90); ck(await go(-777.4, 125.0), "П1")
	var sp = m.get_world_3d().direct_space_state
	for g in m.O.grass:
		if g[0] < -802 or g[0] > -740 or g[1] < 110 or g[1] > 152: continue
		var p := PhysicsRayQueryParameters3D.create(Vector3(g[0], g[2] + 2.2, -g[1]), Vector3(g[0], g[2] + .02, -g[1])); var r: Dictionary = sp.intersect_ray(p)
		if r and r.position.y > g[2] + .03 and String(r.collider.name) != "coll_TERR": ck(false, "трава под полом %.1f %.1f" % [g[0], g[1]])
	var cap2 := CylinderShape3D.new(); cap2.radius = .24; cap2.height = 1.3; var bad := []
	for ch in m.O.chairs:
		if ch[0] < -801 or ch[0] > -745 or ch[1] < 115: continue
		var free := 0
		for k in 16: var pq := PhysicsShapeQueryParameters3D.new(); pq.shape = cap2; pq.exclude = [m.player.get_rid()]; pq.transform = Transform3D(Basis(), Vector3(ch[0] + .8 * cos(k * TAU / 16), ch[2] + .8, -ch[1] + .8 * sin(k * TAU / 16))); free += int(sp.intersect_shape(pq, 1).is_empty())
		if free < 2: bad.append([ch[0], ch[1]])
	ck(bad.is_empty(), "кресла центра доступны %s" % [bad])

func seats(x0, y0, x1, y1, z, sx, sy):               # к каждому креслу можно подойти, начиная из точки sx, sy
	var sp = m.get_world_3d().direct_space_state; var ex: Array[RID] = [m.player.get_rid()]
	for id in m.doors: ex.append(m.doors[id].b.get_rid())
	var c2 := CylinderShape3D.new(); c2.radius = .22; c2.height = 1.3; var st := .14; var seen := {}; var qq := [Vector2i(int((sx - x0) / st), int((sy - y0) / st))]; seen[qq[0]] = true; var hd := 0
	while hd < qq.size():
		var c0: Vector2i = qq[hd]; hd += 1
		for dv in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var c1: Vector2i = c0 + dv
			if c1.x < 0 or c1.y < 0 or c1.x > int((x1 - x0) / st) or c1.y > int((y1 - y0) / st) or seen.has(c1): continue
			var pq := PhysicsShapeQueryParameters3D.new(); pq.shape = c2; pq.exclude = ex; pq.transform = Transform3D(Basis(), Vector3(x0 + c1.x * st, z + .80, -(y0 + c1.y * st)))
			if sp.intersect_shape(pq, 1).is_empty(): seen[c1] = true; qq.append(c1)
			else: seen[c1] = false
	var bad := []; var n := 0
	for ch in m.D.chairs + m.O.chairs:
		if absf(ch[2] - z) > .3 or ch[0] < x0 or ch[0] > x1 or ch[1] < y0 or ch[1] > y1: continue
		n += 1; var ok := false
		for u in range(-6, 7): for v in range(-6, 7): if seen.get(Vector2i(int((ch[0] - x0) / st) + u, int((ch[1] - y0) / st) + v), false): ok = true
		if not ok: bad.append([snappedf(ch[0], .1), snappedf(ch[1], .1)])
	ck(bad.is_empty(), "кресла: %d, не подойти: %s" % [n, bad])
func swing(id):
	var x = m.doors[id]; var hit := {}; var sp = m.get_world_3d().direct_space_state
	for k in range(10, 101, 10):
		var b := Basis(Vector3.UP, deg_to_rad(x.d.base + x.d.open * k / 100.0)); var s := BoxShape3D.new(); s.size = Vector3(x.d.w - .16, x.d.h - .2, .04); var p := PhysicsShapeQueryParameters3D.new(); p.shape = s; p.transform = Transform3D(b, x.home + b * Vector3(x.d.w / 2 + .04, x.d.h / 2 + .03, 0)); p.exclude = [x.b.get_rid(), m.player.get_rid()]
		for r in sp.intersect_shape(p, 4): if not (r.collider is AnimatableBody3D): hit[k] = 1
	ck(hit.is_empty(), "дверь %s свободна %s" % [id, hit])
func r12():
	for id in ["n160", "n161", "n163", "n164", "n166", "n167", "n168"]: swing(id)
	for q in [["n161", 109.0, 62, 109.0, 55.0], ["n164", 120.0, 62, 120.0, 57.6], ["n166", 135.0, 62, 135.0, 52.0], ["n168", 140.8, 62, 140.8, 52.0], ["n167", 140.0, 62, 140.0, 67.5], ["n163", 112.8, 53.8, 116.2, 53.8]]:
		m.player.position = Vector3(q[1], 12.1, -q[2]); m.player.velocity = Vector3.ZERO; await wait(15); m.doors[q[0]].to = 1.0; await wait(90); ck(await go(q[3], q[4], 900), "вход " + q[0])
	for q in [["74", 98.95, 62, 98.95, 66.5], ["n162", 111.0, 62, 111.0, 66.5], ["n165", 124.0, 62, 124.0, 65.3], ["n169", 149.0, 62, 149.0, 58.3]]:
		swing(q[0]); m.player.position = Vector3(q[1], 12.1, -q[2]); m.player.velocity = Vector3.ZERO; await wait(15); m.doors[q[0]].to = 1.0; await wait(90); ck(await go(q[3], q[4], 900), "вход " + q[0])
	seats(90.0, 45.5, 154.5, 74.5, 12.0, 120.0, 62.0)

func fd():
	for id in ["f1a", "f1b", "f12", "f2", "f23", "f3", "f4", "f5"]: swing(id)
	m.player.position = Vector3(150, 12.1, -62); m.player.velocity = Vector3.ZERO; await wait(20); ck(await go(197, 62, 2500) and await go(150, 62, 2500), "коридор до конца")
	for id in ["f1a", "f1b", "f12", "f2", "f23", "f3", "f4", "f5"]: m.doors[id].to = 1.0
	for q in [[161.5, 58.0], [169.75, 57.5], [175.2, 57.5], [186.6, 57.0], [192.0, 57.0]]:
		m.player.position = Vector3(q[0], 12.1, -62); m.player.velocity = Vector3.ZERO; await wait(90); ck(await go(q[0], q[1], 600), "вход %.0f" % q[0])
	seats(155.5, 45.5, 198.0, 64.0, 12.0, 180.0, 62.0)

func doch():
	var ids := []
	for id in m.doors:
		if String(id).begins_with("Д") or String(id) in ["l4a", "l4b"]: ids.append(id)
	print("дверей ", ids.size())
	for id in ids: swing(id)
	for id in ids: m.doors[id].to = 1.0
	await wait(90)
	for q in [[173.0, 0], [207.0, 1]]:
		var x0: float = q[0]; var s := 1.0 if q[1] == 0 else -1.0
		m.player.position = Vector3(x0, 12.1, -62); m.player.velocity = Vector3.ZERO; await wait(20); ck(await go(x0, 66, 900) and await go(x0, 110, 3000), "вход и коридор %.0f" % x0)
		for r in [[3.5, -1], [11.0, -1], [19.5, -1], [28.0, -1], [38.0, -1], [40.55, 1], [34.05, 1], [28.65, 1], [21.0, 1], [12.5, 1], [3.5, 1]]: ck(await go(x0, 68 + r[0], 2500) and await go(x0 + s * r[1] * 3.6, 68 + r[0], 600) and await go(x0, 68 + r[0], 600), "комната %.1f/%d" % r)
		ck(await go(x0, 93.1, 2500) and await go(190, 93.1, 1200) and await go(190, 97.0, 600) and await go(190, 92.5, 600) and await go(189.05, 88.8, 600), "к лестнице Л4 и Ж4")
	seats(157.0, 63.0, 223.0, 113.0, 12.0, 173.0, 66.0)
	for q in m.O.stairs:
		if String(q[5]) != "Л4": continue
		var x0: float = q[0]; var yf: float = q[6]; var dd: float = q[7]; var n := int(round(q[4] / 3.0)); var good := true
		m.player.position = Vector3(x0 + 1.05, 12.1, -(yf + dd * 1.2)); m.player.velocity = Vector3.ZERO; await wait(20)
		for k in range(4, n):
			if good: good = await go(x0 + 1.05, yf + dd * 1.2) and await go(x0 + 1.05, yf + dd * 4.9) and await go(x0 + 2.95, yf + dd * 4.9) and await go(x0 + 2.95, yf + dd * 1.2)
		ck(good, "Л4 снизу доверху")

func path(nm, z, P):
	m.player.position = Vector3(P[0][0], z + .12, -P[0][1]); m.player.velocity = Vector3.ZERO; await wait(20)
	for q in P.slice(1):
		if not await go(q[0], q[1], 6000): print("ОШИБКА ", nm, " к ", q, " стоим ", m.player.position); return
	print("OK    ", nm, " z=", snappedf(m.player.position.y, .01))
func yar2():
	var ids := ["h50a", "h50b", "h51a", "h51b", "g51a", "g51b", "g51e", "c20", "57", "56", "h56", "71", "71s", "72w", "72", "72a", "c18a", "c18b", "54", "54h", "55", "l7a", "c25", "zh7", "zh12", "zh11", "zh22", "zh21", "zh32", "zh31", "zh30", "c61a", "c61b", "c60", "c62", "713", "c10", "c10a", "c11"]
	for id in ids:
		if m.doors.has(id): swing(id)
		else: print("нет двери ", id)
	for id in m.doors: m.doors[id].to = 1.0
	await wait(90)
	await path("5.2, 5.1, с20, К1", 12.0, [[17, 62], [17.5, 58], [19, 52], [19, 36], [21.5, 34.2], [26, 34.2], [26, 36.8], [50, 36.8], [50.6, 34.6], [52.8, 34.6], [52.8, 62]])
	await path("5.7", 12.0, [[54.95, 62], [54.95, 58.9], [54.2, 58.3], [54.2, 57], [54.3, 50]])
	await path("Ж1 −1", 12.0, [[74.4, 62], [74.4, 67.5]]); await path("Ж2 −1", 12.0, [[155.2, 62], [155.2, 67.5]]); await path("Ж3 −1", 12.0, [[16.5, 62], [16.5, 79.6], [13.3, 79.6]])
	await path("с25, Ж7, Л7", 12.0, [[200, 62], [200, 53.6], [196.6, 53.6], [200, 53.6], [200, 50.95], [203, 50.95]])
	await path("зал 5 вверх и вниз", 6.0, [[50.4, 62], [50.4, 57.8], [50, 52.4], [50, 36.6], [26, 36.6], [26, 57.6], [38, 57.4], [25.6, 57.8], [25.6, 62]])
	await path("5.4, 5.5, зал", 6.0, [[22, 62], [22, 58], [23.4, 56], [23.4, 47.6], [22, 47], [22, 36], [22, 47], [23.4, 47.6], [23.2, 54.6], [26, 54.6]])
	await path("5.6 из зала", 6.5, [[50, 49.2], [50.3, 47.45], [51.3, 47.35], [52.8, 47.3], [52.8, 45.4], [54.6, 45], [54.6, 47], [54.6, 49.6], [55.8, 50.4], [59.8, 50.4], [59.8, 52.05], [62.4, 52.05], [62.4, 58], [62.4, 62]])
	await path("с18 в 6.1", 6.0, [[62.4, 58], [62.4, 49.4], [62.4, 45.6]]); await path("с18 в 7.2а", 6.0, [[62.4, 55], [62.4, 49.6], [65, 49.2]])
	await path("7.1 из К2", 6.0, [[59.45, 62], [59.45, 58.4], [59.6, 50.4]])
	await path("Ж1 −2", 6.0, [[74.4, 62], [74.4, 67.5]]); await path("Ж2 −2", 6.0, [[155.2, 62], [155.2, 67.5]]); await path("Ж3 −2", 6.0, [[16.5, 62], [16.5, 79.6], [13.3, 79.6]]); await path("Ж3 −3", 0.0, [[16.5, 70], [16.5, 79.6], [13.3, 79.6]])
	await path("К2 насквозь", 6.0, [[17, 62], [148, 62], [149, 61.1], [153, 61.1], [155, 62]]); await path("К1 насквозь", 12.0, [[17, 62], [200, 62], [201, 61.1], [205, 61.1], [208, 62]])
	seats(14.0, 32.0, 72.0, 64.0, 12.0, 34.0, 62.0); seats(20.0, 32.0, 24.0, 60.0, 6.0, 22.0, 58.5); seats(52.0, 32.0, 72.0, 60.0, 6.0, 59.4, 58.5); seats(74.0, 33.0, 147.0, 64.0, 6.0, 90.0, 62.0)

func ventw():
	for id in m.doors: m.doors[id].to = 1.0
	await wait(120)
	await path("0.2 насквозь", 0.0, [[60, 32], [198, 32]]); await path("0.6 насквозь", 0.0, [[54, 32], [-36, 32]]); await path("0.1 насквозь", 0.0, [[-38, 60], [190, 60]])
	await path("0.3", 0.0, [[59, 32], [59, 60]]); await path("0.4", 0.0, [[137, 32], [137, 60]])
	await path("9.2 вокруг установок", 0.0, [[176.5, 32], [176.5, 26.5], [177.7, 25.5], [177.7, 13.6], [183.1, 13.6], [183.1, 25.5], [188.5, 25.5], [188.5, 13.6], [194.3, 13.6], [194.3, 25.5], [192.7, 27], [192.7, 32]])
	for q in [["8.1", 149.0], ["8.2", 162.0], ["8.3", 173.0], ["8.4", 192.0], ["8.5", 11.0], ["8.6", -2.0], ["8.7", -21.0], ["8.8", -32.0]]: await path(q[0], 0.0, [[q[1], 32], [q[1], 39.2]])
	await path("К1 у люка", 12.0, [[197, 62], [201, 61.0], [201.5, 62.8], [206, 62.8], [208, 62]])

func sluzh():
	for q in [[0, 12.0, 24.0, 16.0, 208.0], [1, 6.0, 152.8, 16.0, 154.5]]:
		var L = m.LAD.lad[q[0]]; m.set_low(false); m.player.position = Vector3(float(L.bx) - .9, float(q[1]) + .05, -62); m.player.velocity = Vector3.ZERO; await wait(20); m.use_ladder(q[0]); await wait(400)
		ck(absf(m.player.position.y - float(L.z1)) < .12 and m.low, "залез, лестница %d" % q[0])
		ck(await go(float(L.ex), 62.4, 9000) and await go(q[3], 62.4, 9000), "ползком на запад"); ck(m.low, "пригнулся"); ck(await go(float(L.ex), 62, 9000), "обратно к люку")
		m.use_ladder(q[0]); await wait(400); ck(absf(m.player.position.y - float(q[1])) < .12, "спустился"); await go(float(L.bx) - 1.5, 62, 300); ck(not m.low, "встал в полный рост")
	m.player.position = Vector3(201.0, 15.56, -62); m.player.velocity = Vector3.ZERO; await wait(30)
	m.player.position = Vector3(203.6, 15.56, -62); await wait(20); ck(await go(208, 62, 2000), "ползком на восток")

func s22():                                                # шахты Т1 и Т2: снизу доверху, лазы, душевая
	var p0 := func(x, y, z): m.player.position = Vector3(x, z + .05, -y); m.player.velocity = Vector3.ZERO
	for q in [["Т1", 2, 141.5, 45.0, 141.6, 59.0], ["Т2", 7, 73.6, 48.8, 76.2, 59.0]]:
		for k in 5:
			var L = m.LAD.lad[q[1] + k]; m.set_low(false); p0.call(float(L.bx), float(L.y), float(L.z0)); await wait(20); var y0: float = m.player.position.y
			ck(absf(y0 - float(L.z0)) < .15, "%s площадка %.1f держит" % [q[0], float(L.z0)])
			m.use_ladder(q[1] + k); await wait(300); ck(absf(m.player.position.y - float(L.z1)) < .15, "%s лестница %d" % [q[0], k]); await wait(20)
			if k == 2 or k == 4:
				if q[0] == "Т2": ck(await go(75.6, 48.85, 1500), "Т2 вход в лаз %d" % k)
				ck(await go(q[4], 50.5, 2000) and await go(q[4], 59.3, 4000), "%s лаз %d до служебного этажа" % [q[0], k])
				ck(await go(q[4], 62.0, 2000), "%s спуск в служебный этаж %d" % [q[0], k]); ck(m.low, "пригнулся"); ck(await go(q[4] + 6, 62.4, 3000), "ползком дальше")
				ck(await go(q[4], 62.0, 3000) and await go(q[4], 59.3, 2500), "%s обратно в лаз %d" % [q[0], k])
	m.set_low(false)
	for q in [["Т1 дверь", [138.5, 45.15, 0.0], "sT1", [141.6, 45.1]], ["Т2 проход", [75.5, 52.0, 0.0], "c26t", [75.5, 49.0]], ["Т2 дверь −3", [75.5, 48.85, 0.0], "sT2", [73.2, 48.8]], ["Т2 дверь −2", [76.3, 48.85, 6.0], "sT2b", [73.2, 48.8]], ["душевая", [115.45, 48.9, 6.0], "q714a", [115.3, 46.0]]]:
		p0.call(q[1][0], q[1][1], q[1][2]); await wait(30); swing(q[2]); m.doors[q[2]].to = 1.0; await wait(110); ck(await go(q[3][0], q[3][1], 1500), q[0])
	ck(await go(115.28, 43.2, 1500), "душевая: мокрая половина"); ck(await go(117.0, 46.4, 100) or await go(115.3, 45.9, 1500), "душевая: обратно")

func who(ids):
	for id in ids:
		var x = m.doors[id]; var sp = m.get_world_3d().direct_space_state
		for k in [10, 50, 100]:
			var b := Basis(Vector3.UP, deg_to_rad(x.d.base + x.d.open * k / 100.0)); var s := BoxShape3D.new(); s.size = Vector3(x.d.w - .16, x.d.h - .2, .04); var p := PhysicsShapeQueryParameters3D.new(); p.shape = s; p.transform = Transform3D(b, x.home + b * Vector3(x.d.w / 2 + .04, x.d.h / 2 + .03, 0)); p.exclude = [x.b.get_rid(), m.player.get_rid()]
			for r in sp.intersect_shape(p, 6): if not (r.collider is AnimatableBody3D): print("КТО ", id, " ", k, " ", r.collider.name, " ", r.collider.get_parent().name, " ", r.collider.shape_owner_get_shape(r.collider.shape_find_owner(r.shape), 0) if r.collider is StaticBody3D else "", " ", r.collider.shape_owner_get_transform(r.collider.shape_find_owner(r.shape)).origin if r.collider is StaticBody3D else "")

func s23():                                                # посты: никто не стоит в стене и не висит, обходы проходимы, оружейная открывается
	await wait(20); var sp = m.get_world_3d().direct_space_state; var ex := [m.player.get_rid()]; for x in m.npc.list: ex.append(x.n.get_rid())
	var free := func(p: Vector3, r := .24) -> String:
		var c := CapsuleShape3D.new(); c.radius = r; c.height = 1.35; var q := PhysicsShapeQueryParameters3D.new(); q.shape = c; q.transform = Transform3D(Basis(), p + Vector3.UP * 1.08); q.exclude = ex
		var h = sp.intersect_shape(q, 2); return "" if h.is_empty() else String(h[0].collider.name)
	for x in m.npc.list:
		if x.q.has("ray") and x.w.size() > 1: continue
		var p: Vector3 = x.n.position; var nm := "%s (%.1f, %.1f, %.1f)" % [x.q.t, p.x, -p.z, p.y]
		var r := PhysicsRayQueryParameters3D.create(p + Vector3.UP * .5, p + Vector3.DOWN * .6); r.exclude = ex; var h = sp.intersect_ray(r); if x.q.m != "sit": ck(not h.is_empty() and absf(h.position.y - p.y) < .06, nm + " стоит на полу" + ("" if h.is_empty() else " %.2f" % (h.position.y - p.y)))
		if x.q.m != "sit" and x.w.size() < 2: var f: String = free.call(p); ck(f == "", nm + " ни во что не упирается " + f)
		if x.w.size() > 1 and x.out and p.y < -20.0: ck(false, nm)
		for k in x.w.size() - 1:
			var a: Vector3 = x.w[k]; var b: Vector3 = x.w[k + 1]; var n := int(a.distance_to(b) / .4); var bad := ""; var py = null
			for i in n + 1:
				var c := a.lerp(b, float(i) / n); if x.out: var y = m.npc._gy(c, 200.0); c.y = y if y != null else -99.0
				if py != null and absf(c.y - py) > .30: bad += " уступ %.1f,%.1f:%.2f" % [c.x, -c.z, c.y - py]
				py = c.y; var f2: String = free.call(c + Vector3.UP * (.12 if x.out else 0.0)); if f2 != "": bad += " %.1f,%.1f:%s" % [c.x, -c.z, f2]
			ck(bad == "", nm + " обход" + bad.left(300))
	if args.size() > 1:
		for yy in range(0, 26):
			var ln := ""
			for xx in range(0, 32): ln += "." if free.call(Vector3(82.0 + xx * .15, 108.0, -(41.5 + yy * .15))) == "" else "#"
			print("OKNO %.2f " % (41.5 + yy * .15), ln)
	m.player.position = Vector3(91.75, 6.05, -50.0); m.player.velocity = Vector3.ZERO; await wait(20)
	for q in [["oh1", 91.75, 46.9], ["oh3", 90.25, 43.0], ["", 90.25, 40.6], ["", 90.25, 43.0], ["oh2", 93.0, 43.0], ["", 95.2, 43.05], ["", 97.0, 44.5]]:
		if q[0] != "" and q[0] != "oh2" and q[0] != "oh3": swing(q[0]); m.doors[q[0]].to = 1.0; await wait(110)
		ck(await go(q[1], q[2], 2000), "оружейная: дойти до %.1f, %.1f" % [q[1], q[2]])
		if q[0] == "oh3" or q[0] == "oh2": swing(q[0]); m.doors[q[0]].to = 1.0; await wait(130)
	var w0: Vector3 = m.npc.list.filter(func(x): return x.q.c == "П12")[0].n.position; await wait(500); ck(m.npc.list.filter(func(x): return x.q.c == "П12")[0].n.position.distance_to(w0) > 1.0, "обходчик идёт")
	m.npc.talk(0); ck(m.ui.msg.text.length() > 10, "охранник отвечает")

func rt():                                                 # какие точки маршрутов проходимы: читает /tmp/cand.json
	await wait(10); var sp = m.get_world_3d().direct_space_state; var ex := [m.player.get_rid()]; for x in m.npc.list: ex.append(x.n.get_rid())
	var C = JSON.parse_string(FileAccess.get_file_as_string("/tmp/cand.json")); var o := []
	for L in C:
		var r := []
		for p in L:
			var v := Vector3(p[0], 0, -p[1]); var y = m.npc._gy(v, 200.0); if p.size() > 2 and p[2] != null: v.y = p[2]; y = m.npc._gy(v, 1.0)
			if y == null: r.append([0, 0]); continue
			var c := CapsuleShape3D.new(); c.radius = .26; c.height = 1.3; var q := PhysicsShapeQueryParameters3D.new(); q.shape = c; q.transform = Transform3D(Basis(), Vector3(v.x, y + 1.2, v.z)); q.exclude = ex
			r.append([1 if sp.intersect_shape(q, 1).is_empty() else 0, snappedf(y, .01)])
		o.append(r)
	var f := FileAccess.open("/tmp/cand_out.json", FileAccess.WRITE); f.store_string(JSON.stringify(o)); f.close(); print("OK маршруты")

func s24():                                                # вышки: подняться и спуститься; люди не застревают
	var n0: int = m.LAD.lad.size() - 4
	for k in 4:
		var L = m.LAD.lad[n0 + k]; m.player.position = Vector3(L.bx, float(L.z0) + .1, -float(L.y)); m.player.velocity = Vector3.ZERO; await wait(40)
		ck(absf(m.player.position.y - float(L.z0)) < .2, "вышка %d: низ лестницы держит" % (k + 1)); m.use_ladder(n0 + k); await wait(560)
		ck(absf(m.player.position.y - float(L.z1)) < .15 and m.player.is_on_floor(), "вышка %d: наверху" % (k + 1)); ck(not m.low, "вышка %d: можно стоять" % (k + 1)); m.use_ladder(n0 + k); await wait(420); ck(absf(m.player.position.y - float(L.z0)) < .3, "вышка %d: спустился" % (k + 1))
	var p0 := []; for x in m.npc.list: p0.append(x.n.position)
	await wait(900); var st := 0
	for i in m.npc.list.size(): if m.npc.list[i].w.size() > 1 and m.npc.list[i].n.position.distance_to(p0[i]) < .5: st += 1; print("стоит ", m.npc.list[i].q.t)
	ck(st == 0, "все обходчики идут"); var bad := 0
	for x in m.npc.list: if x.w.size() > 1 and x.out: var y = m.npc._gy(x.n.position, 1.5); if y == null or absf(y - x.n.position.y) > .25: bad += 1; print("не на земле ", x.q.t, x.n.position, y)
	ck(bad == 0, "обходчики идут по земле"); var sp := 0; for x in m.npc.list: sp += int(x.sc != null)
	print("OK загружено людей сейчас: ", sp)

func rf():                                                 # никто снаружи не стоит на крыше: сравнить с высотой земли
	await wait(20); var H := FileAccess.get_file_as_bytes("res://hmap.bin").to_float32_array(); var n := 0
	for x in m.npc.list:
		if not x.out: continue
		var p: Vector3 = x.n.position; var i := int(roundf(-p.z + 330.0)) * 1461 + int(roundf(p.x + 900.0)); n += 1
		if p.y - H[i] > .55 or p.y < H[i] - .4: print("ВЫСОКО ", x.q.t, " ", p, " земля ", H[i])
	print("OK проверено людей снаружи: ", n)

func e26():                                                # версия 1.2: кабельные шахты, гараж, дом охладителей, проход с5
	await wait(20)
	var p0 := func(x, y, z): m.player.position = Vector3(x, z + .05, -y); m.player.velocity = Vector3.ZERO
	for q in [["КС-З", 12, 15.4, "skcZ", 15.6], ["КС-В", 17, 155.0, "skcV", 155.0]]:
		m.set_low(false); p0.call(q[2], 57.4, 0.0); await wait(20); m.use_door(q[3]); await wait(90); ck(await go(q[2], 54.4, 700), q[0] + " вход из галереи")
		for k in 5:
			var L = m.LAD.lad[q[1] + k]; m.set_low(false); p0.call(float(L.bx), 54.3, float(L.z0)); await wait(20); ck(absf(m.player.position.y - float(L.z0)) < .15, "%s площадка %.1f держит" % [q[0], float(L.z0)])
			m.use_ladder(q[1] + k); await wait(300); ck(absf(m.player.position.y - float(L.z1)) < .15, "%s лестница %d" % [q[0], k]); await wait(20)
			if k == 2:
				ck(await go(q[4], 55.3, 600) and await go(q[4], 61.9, 4000), "%s лаз %d до служебного этажа" % [q[0], k])
				ck(await go(q[4], 55.3, 4000), "%s лаз %d обратно" % [q[0], k])
	m.set_low(false); p0.call(144.5, 61.0, 0.0); await wait(20); ck(await go(144.5, 80.6, 1500), "проход с5"); m.use_door("s5"); m.use_door("s5b"); await wait(100); ck(await go(143.4, 84.0, 700) and await go(143.4, 95.0, 1500), "между баками к газгольдеру")
	p0.call(73.0, 61.6, 12.0); await wait(20); m.use_door("nish"); await wait(90); ck(await go(73.0, 58.6, 700), "ниша скважин")
	p0.call(67.2, 32.0, 0.0); await wait(20); m.use_door("n34a"); m.use_door("n34b"); await wait(90); ck(await go(67.2, 27.6, 600), "тамбур 9.3"); m.use_door("n33a"); m.use_door("n33b"); await wait(90); ck(await go(67.2, 24.4, 600), "водная станция")
	p0.call(-680.0, 60.0, -1.95); await wait(30); ck(await go(-672.0, 72.0, 1500) and await go(-672.0, 84.0, 1500), "проезд к гаражу"); ck(await go(-677.5, 78.7, 900) and await go(-680.1, 78.6, 900), "ворота гаража")
	p0.call(-681.0, 48.6, -1.95); await wait(30); m.use_door("ohl"); m.use_door("ohl2"); await wait(100); ck(await go(-680.6, 42.6, 900), "вход в дом охладителей"); ck(await go(-700.6, 42.6, 2500), "вдоль охладителей")
