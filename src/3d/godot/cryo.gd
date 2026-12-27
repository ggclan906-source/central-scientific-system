extends Node3D
# Криооператорская 3.3: живая модель криосистемы, пульты, табло и учения. Числа — из cryo33.py (cryo.json)
var lamps3: Array = []
var m                                    # main
var C: Dictionary
var t := 0.0                             # учебное время, мин
var spd := 1.0                           # минут модели за секунду
var oz := [1, 1, 0]; var ozp := [1.0, 1.0, 0.0]      # ожижители: включён, выход на режим 0..1
var az := [1, 1, 0]; var azp := [1.0, 1.0, 0.0]
var ozf := [false, false, false]; var valve := true; var valvep := 1.0
var lv := [86.0, 84.0, 85.0, 87.0, 85.0, 86.0, 0.0]; var tk := [4.21, 4.21, 4.22, 4.21, 4.21, 4.22, 77.0]
var iso := false; var cool7 := false; var vac4 := false
var n2 := [82.0, 79.0, 88.0]; var he := [91.0, 71.0, 98.0]
var gas3 := 0.0; var gas1 := 0.0; var fan := false; var fanp := 0.0; var siren := false; var leak := 0.0
var alarms := {}; var unack := {}; var hist := {"lv": [], "o2": [], "q": []}; var log_ := []
var drill := 0; var step := 0; var t0 := 0.0; var errs := 0; var steps := []; var done_t := []; var result := ""
var views := []; var tick := 0.0; var beepT := 0.0; var btns := {}; var lampm := {}; var beacon: OmniLight3D; var beam: MeshInstance3D
const TILES := [["oz1", "ОЖИЖ. 1\nСТОП"], ["oz2", "ОЖИЖ. 2\nСТОП"], ["ozload", "4 K: НЕТ\nРЕЗЕРВА"], ["az", "77 K: МАЛО\nМАШИН"], ["lv", "ГЕЛИЙ\n< 60 %"], ["lvs", "ГЕЛИЙ\n< 30 %"], ["vac", "КРИО 4\nВАКУУМ"], ["n2", "АЗОТ В ЁМК.\n< 40 %"], ["leak", "ДАВЛЕНИЕ\nЛИНИИ N₂"], ["o3", "O₂ КРИОСТ.\n< 19,5 %"], ["o3e", "O₂ КРИОСТ.\n< 18 %"], ["o1", "O₂ ЗАЛ 1\n< 19,5 %"], ["fan", "ВЫТЯЖКА\nРАБОТАЕТ"], ["siren", "СИРЕНА\nВЫХОДИТЕ"]]
const DR := {
	1: ["УЧЕНИЕ 1 · Остановился ожижитель 1", [["ack", "Подтвердить тревогу"], ["oz3", "Пустить резервный ожижитель 3"], ["c121", "Вызвать техотдел 12.1"], ["c72", "Доложить начальнику смены 7.2"], ["wait", "Дождаться: резерв вышел на режим"]]],
	2: ["УЧЕНИЕ 2 · Разлив азота в криостанции", [["siren", "Включить сирену: люди выходят"], ["valve", "Закрыть клапан А1 (подача азота)"], ["fan", "Включить аварийную вытяжку"], ["resc", "Вызвать спасателей"], ["c72", "Доложить начальнику смены 7.2"], ["wait", "Дождаться: O₂ у пола выше 19,5 %"]]],
	3: ["УЧЕНИЕ 3 · Криостат 4 теряет вакуум", [["ack", "Подтвердить тревогу"], ["iso", "Отсечь криостат 4 от гелия"], ["c72", "7.2: перенести задачи с криостата 4"], ["cool7", "Начать захолаживание резерва 7"], ["fan", "Включить вытяжку: гелий под потолком"], ["wait", "Дождаться: гелий ушёл в сборник"]]]}
const NAMES := {"oz1": "Ожижитель 1", "oz2": "Ожижитель 2", "oz3": "Ожижитель 3 (резерв)", "az1": "Азотная машина 1", "az2": "Азотная машина 2", "az3": "Азотная машина 3 (резерв)", "valve": "Клапан А1: подача азота", "iso": "Отсечь криостат 4", "cool7": "Захолодить резерв 7", "ack": "Подтвердить тревогу", "fan": "Аварийная вытяжка", "siren": "Сирена «Выходите»", "c72": "Вызов 7.2, начальник смены", "c121": "Вызов 12.1, техотдел", "resc": "Вызов спасателей", "d1": "Учение 1: остановился ожижитель", "d2": "Учение 2: разлив азота", "d3": "Учение 3: криостат 4 теряет вакуум", "d0": "Закончить учение, вернуть норму"}

class Scr extends Control:
	var c; var kind := ""; var F: Font
	func T(x, y, s, sz, col, al := 0, w := -1.0): draw_string(F, Vector2(x, y), str(s), al, w, sz, col)
	func _draw():
		F = ThemeDB.fallback_font; draw_rect(Rect2(Vector2.ZERO, size), Color(.02, .045, .055)); call("d_" + kind)
	const OR := Color(1, .74, .34); const GN := Color(.42, .95, .62); const RD := Color(1, .32, .24); const CY := Color(.5, .82, 1); const WH := Color(.86, .92, .93); const DM := Color(.22, .36, .40)
	func head(s, r := ""): draw_rect(Rect2(0, 0, size.x, 46), Color(.05, .11, .14)); T(16, 34, s, 28, OR); T(0, 33, r, 22, CY, 2, size.x - 14)
	func bar(x, y, w, h, v, col): draw_rect(Rect2(x, y, w, h), Color(.07, .14, .17)); draw_rect(Rect2(x, y, w * clampf(v, 0, 1), h), col); draw_rect(Rect2(x, y, w, h), DM, false, 2)
	func d_he():
		head("ГЕЛИЙ 4 K", c.clock())
		for i in 3:
			var y := 66 + i * 62; var on: bool = c.oz[i] == 1; var col := RD if c.ozf[i] else (GN if c.ozp[i] > .95 else OR); T(16, y + 32, "Ожижитель %d" % (i + 1), 24, WH); bar(190, y + 8, 240, 32, c.ozload(i), col if on else DM); T(446, y + 32, ("%d %%  %.2f кВт" % [roundi(c.ozload(i) * 100), c.ozload(i)]) if on else ("АВАРИЯ" if c.ozf[i] else "резерв"), 23, col if on or c.ozf[i] else OR)
		T(16, 280, "Нужно холода: %.2f кВт   Есть: %.2f кВт" % [c.need() / 1000.0, c.have() / 1000.0], 23, WH); T(16, 318, "Запас без машин: %.1f ч до 60 %%, %.1f ч до 30 %%" % [c.C.t_warn, c.C.t_stop], 22, CY)
	func d_lv():
		head("УРОВЕНЬ ГЕЛИЯ, %")
		for i in 7:
			var x := 22 + i * 87; var v: float = c.lv[i]; var col := DM if i == 6 and v < 1 else (GN if v >= 60 else (OR if v >= 30 else RD)); draw_rect(Rect2(x, 70, 56, 200), Color(.07, .14, .17)); draw_rect(Rect2(x, 270 - v * 2, 56, v * 2), col); draw_line(Vector2(x - 6, 150), Vector2(x + 62, 150), OR, 2); draw_line(Vector2(x - 6, 210), Vector2(x + 62, 210), RD, 2); T(x - 8, 300, "К%d" % (i + 1), 24, WH, 1, 72); T(x - 14, 332, "%.0f" % v if v > 0 else "77 K", 23, col if col != DM else OR, 1, 84)
	func d_n2():
		head("АЗОТ 77 K", c.clock())
		for i in 3:
			var y := 62 + i * 46; var on: bool = c.az[i] == 1; T(16, y + 28, "Машина %d" % (i + 1), 23, WH); bar(160, y + 6, 230, 28, c.azload(i), GN if c.azp[i] > .95 else OR); T(406, y + 28, "%d %%" % roundi(c.azload(i) * 100) if on else "резерв", 23, GN if on else OR)
		for i in 3: var y := 206 + i * 34; T(16, y + 24, "Ёмкость %d" % (i + 1), 22, WH); bar(160, y + 5, 230, 22, c.n2[i] / 100.0, CY); T(406, y + 24, "%.0f %%" % c.n2[i], 22, CY)
		T(16, 338, "Клапан А1: " + ("ОТКРЫТ" if c.valve else "ЗАКРЫТ"), 26, GN if c.valve else RD); T(300, 338, "без машин хватит на %d ч" % roundi(c.t_n2()), 22, CY)
	func d_line():
		head("ЛИНИИ И КЛАПАНЫ"); var on := CY if c.valve else DM; draw_rect(Rect2(30, 90, 120, 90), CY, false, 4); T(30, 145, "3.1", 30, CY, 1, 120); draw_line(Vector2(150, 135), Vector2(270, 135), CY, 6); draw_circle(Vector2(290, 135), 20, GN if c.valve else RD); T(250, 100, "А1", 24, WH, 1, 80); draw_line(Vector2(310, 135), Vector2(470, 135), on, 6); draw_rect(Rect2(470, 80, 140, 110), on, false, 4); T(470, 145, "зал 1", 28, on, 1, 140)
		T(30, 240, "Давление в линии", 23, WH); var p: float = c.press(); bar(260, 218, 250, 30, p / 3.0, GN if p > 1.6 else RD); T(524, 242, "%.1f" % p, 24, WH); T(30, 290, "Норма 2,0–2,4 бар. Ниже 1,6 — ищи утечку.", 22, OR); T(30, 330, "Гелий в сборнике: %.0f %%" % c.he[0], 22, CY)
	func d_air():
		head("ВОЗДУХ, O₂ %", c.clock()); var R := [["Криостанция, у пола", c.o2f()], ["Криостанция, потолок", c.o2c()], ["Зал 1, потолок", c.o21()], ["Хранилище, у пола", 20.8]]
		for i in 4: var v: float = R[i][1]; var col := GN if v >= 19.5 else (OR if v >= 18 else RD); T(16, 90 + i * 48, R[i][0], 24, WH); T(300, 92 + i * 48, "%.1f" % v, 32, col, 2, 100); bar(420, 68 + i * 48, 200, 26, (v - 14) / 7.0, col)
		T(16, 292, "Вытяжка: " + ("%d %%, %d тыс. м³/ч" % [roundi(c.fanp * 100), roundi(c.C.fan / 1000.0 * c.fanp)] if c.fan else "готова"), 24, GN if c.fan else CY); T(16, 332, "19,5 — не входить без аппарата.  18 — всем выйти.", 22, OR)
	func d_o2():
		head("O₂ У ПОЛА, ПОСЛЕДНИЕ 60 МИНУТ"); var x0 := 60.0; var w := size.x - 80; var Y := func(v): return 320.0 - (v - 15.0) / 6.5 * 260.0
		for v in [21, 19.5, 18, 16]: draw_line(Vector2(x0, Y.call(v)), Vector2(x0 + w, Y.call(v)), RD if v == 18 else (OR if v == 19.5 else DM), 2); T(4, Y.call(v) + 8, str(v), 20, WH)
		var h: Array = c.hist.o2
		if h.size() > 1:
			var pts := PackedVector2Array()
			for i in h.size(): pts.append(Vector2(x0 + w * (1.0 - (h.size() - 1 - i) / 240.0), Y.call(h[i])))
			draw_polyline(pts, GN, 4)
	func d_step():
		if c.drill == 0:
			head("ЖУРНАЛ СМЕНЫ"); var L: Array = c.log_.slice(-7)
			for i in L.size(): T(14, 80 + i * 36, L[i], 21, WH, 0, size.x - 20)
			if c.result != "": T(14, 344, c.result, 22, GN, 0, size.x - 20)
			return
		head(DR_(c.drill)[0]); var S: Array = c.steps
		for i in S.size(): var d: bool = i < c.done_t.size() and c.done_t[i] >= 0; T(16, 84 + i * 38, "%s %d. %s" % ["✓" if d else ("▶" if i == c.step else "·"), i + 1, S[i][1]], 23, GN if d else (OR if i == c.step else DM.lightened(.3)), 0, size.x - 120); if d: T(0, 84 + i * 38, "%d мин" % ceili(c.done_t[i]), 21, GN, 2, size.x - 14)
		T(16, 338, "Прошло %d мин, ошибок %d. Время ускорено ×60" % [c.t - c.t0, c.errs], 21, CY)
	func DR_(i): return c.DR[i]
	func d_ann():
		var n: int = c.TILES.size(); var w := size.x / 7.0; var h := size.y / 2.0
		for i in n:
			var id: String = c.TILES[i][0]; var on: bool = c.alarms.get(id, false); var info := id in ["fan", "siren"]; var bl: bool = c.unack.has(id) and fmod(Time.get_ticks_msec() / 500.0, 2.0) < 1.0; var col := Color(.10, .11, .11)
			if on: col = Color(.15, .7, .4) if id == "fan" else (Color(.85, .16, .10) if id in ["lvs", "o3e", "siren", "vac", "leak"] else Color(.95, .62, .12))
			if on and bl: col = col.darkened(.65)
			var r := Rect2((i % 7) * w + 4, (i / 7) * h + 4, w - 8, h - 8); draw_rect(r, col); draw_rect(r, Color(.3, .32, .32), false, 3); var L: PackedStringArray = c.TILES[i][1].split("\n"); for k in 2: T(r.position.x, r.position.y + h * .40 + k * 34, L[k], 26, Color(.05, .04, .03) if on and not bl else Color(.42, .44, .43), 1, r.size.x)
	func d_mim():
		head("КРИОСИСТЕМА ВОПР", "4 K: %.2f из %.1f кВт    %s" % [c.need() / 1000.0, c.have() / 1000.0, c.clock()]); var lit: bool = c.valve
		for i in 3: var x := 40 + i * 190; draw_rect(Rect2(x, 70, 160, 86), CY, false, 4); T(x, 104, "АЗОТ %d" % (i + 1), 24, CY, 1, 160); T(x, 140, "%.0f %%" % c.n2[i], 28, WH, 1, 160); draw_line(Vector2(x + 80, 156), Vector2(x + 80, 200), CY, 5)
		draw_line(Vector2(120, 200), Vector2(640, 200), CY, 7); draw_circle(Vector2(655, 200), 16, GN if lit else RD); T(625, 176, "А1", 22, WH, 1, 60); draw_line(Vector2(671, 200), Vector2(1240, 200), CY if lit else DM, 7); draw_line(Vector2(1240, 200), Vector2(1240, 300), CY if lit else DM, 7); draw_line(Vector2(96, 300), Vector2(1240, 300), CY if lit else DM, 6)
		for i in 3:
			var x := 720 + i * 212; var col := RD if c.ozf[i] else (GN if c.oz[i] == 1 else OR); draw_rect(Rect2(x, 70, 196, 86), Color(col, .16)); draw_rect(Rect2(x, 70, 196, 86), col, false, 4); T(x, 104, "ОЖИЖИТЕЛЬ %d" % (i + 1), 23, col, 1, 196); T(x, 140, "авария" if c.ozf[i] else ("%.2f кВт" % c.ozload(i) if c.oz[i] == 1 else "резерв"), 25, WH, 1, 196); draw_line(Vector2(x + 98, 156), Vector2(x + 98, 336), OR if c.oz[i] == 1 else DM, 5)
		draw_line(Vector2(96, 336), Vector2(1262, 336), OR, 7)
		for i in 7:
			var x := 30 + i * 190; var off: bool = i == 6 and not c.cool7; var bad: bool = i == 3 and c.vac4; var col := RD if bad else (OR if i == 6 else GN); draw_line(Vector2(x + 80, 336), Vector2(x + 80, 380), DM if off or (i == 3 and c.iso) else OR, 5); draw_rect(Rect2(x, 380, 160, 150), Color(col, .10)); draw_rect(Rect2(x, 530 - c.lv[i] * 1.5, 160, c.lv[i] * 1.5), Color(col, .28)); draw_rect(Rect2(x, 380, 160, 150), col, false, 4)
			T(x, 416, "КРИО %d" % (i + 1), 25, col, 1, 160); T(x, 460, ("%.2f K" if c.tk[i] < 10 else "%.0f K") % c.tk[i], 30, WH, 1, 160); T(x, 498, ("отсечён" if c.iso else "ВАКУУМ") if bad else ("холод идёт" if c.cool7 else "резерв") if i == 6 else "гелий %.0f %%" % c.lv[i], 21, col, 1, 160)
		T(30, 576, "O₂: зал 1 — %.1f %%   ·   криостанция у пола — %.1f %%   ·   хранилище — 20,8 %%   ·   вытяжка %s" % [c.o21(), c.o2f(), "работает" if c.fan else "готова"], 25, GN if c.o2f() >= 19.5 and c.o21() >= 19.5 else RD)

func clock() -> String: var k := int(t) + 13 * 60 + 10; return "%02d:%02d" % [k / 60 % 24, k % 60]
func need() -> float: return C.Q_cryo * (5 if iso else 6) + (900.0 if vac4 and not iso else 0.0) + (260.0 if cool7 and tk[6] > 4.3 else 0.0)
func have() -> float: return C.ozh * (ozp[0] + ozp[1] + ozp[2])
func ozload(i) -> float: return minf(1.0, need() / maxf(1.0, have())) * ozp[i]
func azload(i) -> float: return minf(1.0, C.Q77 / maxf(1.0, (azp[0] + azp[1] + azp[2]) * C.az)) * azp[i]
func t_n2() -> float: return (n2[0] + n2[1] + n2[2]) / 100.0 * C.n2_tank / C.use_n2
func mix(g, v) -> float: return 20.9 * v / (v + g)
func o2f() -> float: return maxf(8.0, 20.9 - 1.6 * (20.9 - mix(gas3, C.V3)))
func o2c() -> float: return mix(gas3 * .7, C.V3)
func o21() -> float: return maxf(8.0, 20.9 - 2.6 * (20.9 - mix(gas1, C.V1)))
func press() -> float: return (2.2 if leak <= 0 else .9) * (1.0 if valve else (.15 if leak > 0 else .9))

func note(s): log_.append(clock() + "  " + s); if log_.size() > 40: log_.pop_front()
func act(id: String):
	btn_flash(id); m.play("beep", global_position + Vector3(87.8, 1, -88.4), -12)
	match id:
		"ack": unack.clear()
		"oz1", "oz2", "oz3":
			var i := int(id[2]) - 1
			if ozf[i]: m.say("Ожижитель %d в аварии: нужен техотдел 12.1" % (i + 1))
			elif oz[i] == 1 and have() - C.ozh * ozp[i] < need(): m.say("Блокировка: без этого ожижителя холода не хватит")
			else: oz[i] = 1 - oz[i]; note("%s: %s" % [NAMES[id], "пуск" if oz[i] == 1 else "стоп"])
		"az1", "az2", "az3":
			var i := int(id[2]) - 1; var n := 0
			for k in 3: n += az[k]
			if az[i] == 1 and n <= 2: m.say("Блокировка: на 77 K всегда нужны две машины")
			else: az[i] = 1 - az[i]; note("%s: %s" % [NAMES[id], "пуск" if az[i] == 1 else "стоп"])
		"valve": valve = not valve; note("Клапан А1 " + ("открыт" if valve else "закрыт"))
		"iso": iso = not iso; note("Криостат 4 " + ("отсечён" if iso else "подключён"))
		"cool7": cool7 = not cool7; note("Резерв 7: " + ("захолаживание" if cool7 else "держим 77 K"))
		"fan": fan = not fan; note("Вытяжка " + ("включена" if fan else "выключена")); m.play("slide", Vector3(127, 2, -91), 0, .5)
		"siren": siren = not siren; note("Сирена " + ("включена" if siren else "выключена"))
		"c72": note("Доклад в 7.2"); m.say("7.2: «Начальник смены. Принял, действуйте по карте»")
		"c121": note("Вызван техотдел 12.1"); m.say("12.1: «Инженер вышел, будет через 6 минут»")
		"resc": note("Вызваны спасатели"); m.say("Спасатели: «Группа из четырёх человек, идём с аппаратами»")
		"d0", "d1", "d2", "d3": start(int(id[1])); return
	if drill > 0 and step < steps.size() and id in NAMES:
		var need_: String = steps[step][0]; var k := -1
		for i in steps.size(): if steps[i][0] == id and done_t[i] < 0: k = i
		if k >= 0:
			done_t[k] = t - t0
			if k != step and need_ != "wait": errs += 1; m.say("Сделано, но не по порядку: сначала «%s»" % steps[step][1])
		elif id != "ack": errs += 1
		_adv()
func _adv():
	while step < steps.size() and done_t[step] >= 0: step += 1
	if step >= steps.size(): finish()
func finish():
	result = "Учение %d: %d мин, ошибок %d — %s" % [drill, ceili(t - t0), errs, "ЗАЧЁТ" if errs <= 1 else "ПОВТОРИТЬ"]; note(result); m.say(result); m.play("ding", null, -4); var r := result; start(0); result = r
func start(n: int):
	oz = [1, 1, 0]; az = [1, 1, 0]; ozp = [1.0, 1.0, 0.0]; azp = [1.0, 1.0, 0.0]; ozf = [false, false, false]; valve = true; iso = false; cool7 = false; vac4 = false; lv = [86.0, 84.0, 85.0, 87.0, 85.0, 86.0, 0.0]; tk = [4.21, 4.21, 4.22, 4.21, 4.21, 4.22, 77.0]
	gas3 = 0.0; gas1 = 0.0; leak = 0.0; fan = false; fanp = 0.0; siren = false; unack.clear(); alarms.clear(); drill = n; step = 0; errs = 0; t0 = t; done_t = []; steps = []; spd = 1.0 / 60.0; result = ""
	if n == 0: note("Норма. Учебный режим выключен"); return
	steps = DR[n][1]; for i in steps.size(): done_t.append(-1.0)
	spd = 1.0; note(DR[n][0]); m.say(DR[n][0] + ". Действуй по карте на правом экране")
	if n == 1: ozf[0] = true; oz[0] = 0; ozp[0] = 0.0
	if n == 2: leak = C.spill
	if n == 3: vac4 = true
func sim(dt):                             # dt в минутах модели
	t += dt
	for i in 3: ozp[i] = move_toward(ozp[i], float(oz[i]), dt / 12.0); azp[i] = move_toward(azp[i], float(az[i]), dt / 6.0)
	var df := need() - have()              # холода не хватает — уровень падает
	for i in 6:
		if i == 3 and vac4: var q := 55.0 if not iso else 40.0; var d := minf(lv[3], dt * q / 6.0); lv[3] -= d; gas1 += d / 100.0 * C.V_cryo * .75 * .35; tk[3] = 4.22 if lv[3] > 1 else minf(77.0, tk[3] + dt * 1.2); continue
		if df > 0: lv[i] = maxf(0.0, lv[i] - df / 6.0 * C.boil_he / 60.0 * dt / C.V_cryo * 100.0)
		elif lv[i] < 86: lv[i] = minf(86.0, lv[i] + dt * .02)
		tk[i] = 4.215 + sin(t * .7 + i) * .006 if lv[i] > 5 else minf(30.0, tk[i] + dt * .3)
	if cool7: tk[6] = maxf(4.22, tk[6] - dt * .20)
	if leak > 0 and valve: var g := minf(leak, dt * 700.0); leak -= g; gas3 += g * .7; if leak <= 0: leak = .001
	elif leak > 0 and not valve: pass
	if fan: fanp = move_toward(fanp, 1.0, dt / .5)
	else: fanp = move_toward(fanp, 0.0, dt / .5)
	var k := exp(-C.ach / 60.0 * fanp * dt); gas3 *= k; gas1 *= k
	if o2f() < 18 and not fan and drill == 2 and t - t0 > 6: fan = true; note("АВТОМАТИКА включила вытяжку сама"); errs += 1; for i in steps.size(): if steps[i][0] == "fan" and done_t[i] < 0: done_t[i] = t - t0
	if drill > 0 and step < steps.size() and steps[step][0] == "wait":
		var ok: bool = (drill == 1 and ozp[2] > .99) or (drill == 2 and o2f() > 19.5 and gas3 > 0) or (drill == 3 and lv[3] < 1 and o21() > 19.5)
		if ok: done_t[step] = t - t0; _adv()
	var A := {"oz1": ozf[0], "oz2": ozf[1], "ozload": have() - C.ozh < need(), "az": az[0] + az[1] + az[2] < 2, "lv": lv.slice(0, 6).min() < 60, "lvs": lv.slice(0, 6).min() < 30, "vac": vac4, "n2": n2.min() < 40, "leak": leak > 0, "o3": o2f() < 19.5, "o3e": o2f() < 18, "o1": o21() < 19.5, "fan": fan, "siren": siren}
	for a in A: if A[a] and not alarms.get(a, false) and not a in ["fan", "siren"]: unack[a] = 1; note("ТРЕВОГА: " + tile(a))
	for a in A: if not A[a]: unack.erase(a)
	alarms = A
func tile(a) -> String:
	for x in TILES: if x[0] == a: return x[1].replace("\n", " ")
	return a

# ---------------------------------------------------------------- вещи в комнате
func screen(kind, px: Vector2i, w, h, par, pos, rot):
	var v := SubViewport.new(); v.size = px; v.disable_3d = true; v.render_target_update_mode = SubViewport.UPDATE_DISABLED; add_child(v); var s := Scr.new(); s.c = self; s.kind = kind; s.size = px; v.add_child(s)
	var q := MeshInstance3D.new(); var me := QuadMesh.new(); me.size = Vector2(w, h); q.mesh = me; q.position = pos; q.rotation.y = rot; q.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var mt := StandardMaterial3D.new(); mt.albedo_color = Color(.05, .05, .05); mt.roughness = .4; mt.metallic_specular = .12; mt.emission_enabled = true; mt.emission_texture = v.get_texture(); mt.emission_energy_multiplier = 1.1; q.material_override = mt; par.add_child(q); views.append([v, s, q])
func button(id, par, pos, col: Color, txt, big := false):
	var b := StaticBody3D.new(); b.position = pos; par.add_child(b); var r := .034 if not big else .05; m._shape(b, Vector3(0, .012, 0), Vector3(.095, .045, .078) if not big else Vector3(.16, .06, .13)); b.set_meta("cryo", id)
	var q := MeshInstance3D.new(); var bx := BoxMesh.new(); bx.size = Vector3(r * 2.1, .022, r * 1.25); q.mesh = bx; q.position.y = .014; var mt := StandardMaterial3D.new(); mt.albedo_color = col.darkened(.25); mt.emission_enabled = true; mt.emission = col; mt.emission_energy_multiplier = .15; mt.roughness = .35; q.material_override = mt; b.add_child(q); btns[id] = btns.get(id, []) + [mt]
	var l := Label3D.new(); l.text = txt; l.font_size = 40; l.pixel_size = .00046 if not big else .0005; l.position = Vector3(0, .0035, r * 1.05 + .003); l.rotation.x = -PI / 2; l.modulate = Color(.06, .05, .04); l.outline_size = 0; b.add_child(l)
func btn_flash(id): for mt in btns.get(id, []): var tw := create_tween(); tw.tween_property(mt, "emission_energy_multiplier", 2.6, .05); tw.tween_property(mt, "emission_energy_multiplier", .15, .5)
func build(main):
	m = main; C = JSON.parse_string(FileAccess.get_file_as_string("res://cryo.json")); spd = 1.0 / 60.0; note("Смена принята: 3 оператора"); note("Обход криостанции: замечаний нет"); note("Проверка датчиков O₂: 33 из 33")
	var con := Node3D.new(); con.position = Vector3(88.55, 0, -88.4); con.rotation.y = PI / 2; add_child(con)
	var K := [["lv", "he", "step"], ["line", "n2", "step"], ["o2", "air", "step"]]
	for i in 3:
		var cx := (i - 1) * 1.6667
		for k in 3: var a := deg_to_rad((k - 1) * -14.0); screen(K[i][k], Vector2i(640, 358), .50, .28, con, Vector3(cx + (k - 1) * .553, 1.03, .33 - absf(k - 1) * .07) + Vector3(-sin(a) * .006, 0, -cos(a) * .006), PI + a)
	var W := Color(.95, .92, .82); var G := Color(.35, .9, .5); var R := Color(1, .22, .14); var Y := Color(1, .72, .2); var B := Color(.45, .75, 1)
	var S := [[["oz1", G, "ОЖ 1"], ["oz2", G, "ОЖ 2"], ["oz3", G, "ОЖ 3"], ["iso", R, "ОТСЕЧЬ К4"], ["cool7", B, "ХОЛОД К7"], ["ack", Y, "ПРИНЯТО"]], [["az1", G, "АЗ 1"], ["az2", G, "АЗ 2"], ["az3", G, "АЗ 3"], ["valve", R, "КЛАПАН А1"], ["c121", W, "ТЕХОТДЕЛ"], ["ack", Y, "ПРИНЯТО"]], [["fan", G, "ВЫТЯЖКА"], ["siren", R, "СИРЕНА"], ["resc", R, "СПАСАТЕЛИ"], ["c72", W, "СМЕНА 7.2"], ["c121", W, "ТЕХОТДЕЛ"], ["ack", Y, "ПРИНЯТО"]]]
	for i in 3:                              # наклонная панель кнопок справа от клавиатуры
		var p := Node3D.new(); p.position = Vector3((i - 1) * 1.6667 + .56, .805, -.12); p.rotation = Vector3(deg_to_rad(14), PI, 0); con.add_child(p); var q := MeshInstance3D.new(); var bx := BoxMesh.new(); bx.size = Vector3(.36, .03, .27); q.mesh = bx; q.position.y = -.014; q.material_override = m._mat("creamtop"); p.add_child(q)
		for k in 6: button(S[i][k][0], p, Vector3((k % 3 - 1) * .112, .002, -.055 + (k / 3) * .115), S[i][k][1], S[i][k][2])
	screen("mim", Vector2i(1380, 600), 4.6, 2.0, self, Vector3(80.185, 2.0, -87.0), PI / 2)
	screen("ann", Vector2i(1680, 220), 5.2, .68, self, Vector3(89.772, 3.13, -88.4), -PI / 2)
	var dp := Node3D.new(); dp.position = Vector3(83.05, .765, -84.05); add_child(dp)   # учебный блок на столе старшего
	var q2 := MeshInstance3D.new(); var b2 := BoxMesh.new(); b2.size = Vector3(.46, .03, .16); q2.mesh = b2; q2.position.y = .012; q2.material_override = m._mat("consgrey"); dp.add_child(q2)
	for k in 4: button("d%d" % ((k + 1) % 4), dp, Vector3(-.165 + k * .11, .028, -.015), [Y, Y, Y, W][k], ["УЧЕНИЕ 1", "УЧЕНИЕ 2", "УЧЕНИЕ 3", "НОРМА"][k])
	beacon = OmniLight3D.new(); beacon.position = Vector3(89.5, 3.3, -85.2); beacon.light_color = Color(1, .15, .08); beacon.omni_range = 6; beacon.light_energy = 0; beacon.visible = false; add_child(beacon)
	column_(); start(0); redraw(true)
func column_():
	for k in 3:
		var cm := CylinderMesh.new(); cm.top_radius = .048; cm.bottom_radius = .048; cm.height = .102
		var mt := StandardMaterial3D.new(); mt.albedo_color = [Color(.2, .75, .35), Color(.95, .62, .12), Color(.85, .16, .1)][k]; mt.emission_enabled = true; mt.emission = mt.albedo_color; mt.emission_energy_multiplier = .04
		var mi := MeshInstance3D.new(); mi.mesh = cm; mi.material_override = mt; mi.position = Vector3(89.62, 1.85 + k * .11, -85.30); mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.visibility_range_end = 40.0
		add_child(mi); lamps3.append(mt)
func column_state() -> int:
	var lv := 0
	for id in alarms:
		if alarms[id] and id != "fan": lv = maxi(lv, 2 if id in ["lvs", "o3e", "siren", "vac", "leak"] else 1)
	return lv
func redraw(all := false):
	for v in views: v[1].queue_redraw(); v[0].render_target_update_mode = SubViewport.UPDATE_ONCE
func near() -> bool: var p: Vector3 = m.player.position; return p.x > 76 and p.x < 131 and -p.z > 62 and -p.z < 107 and p.y < 4
func _process(dt):
	if m == null or m.paused: return
	sim(minf(dt, .1) * spd); tick += dt; beepT += dt
	if hist.o2.is_empty() or t - hist.get("t", -9.0) > .25: hist["t"] = t; hist.o2.append(o2f()); if hist.o2.size() > 240: hist.o2.pop_front()
	var vis := near()
	for v in views: v[2].visible = vis
	if vis:
		var cs := column_state()
		for k in 3:
			lamps3[k].emission_energy_multiplier = 1.6 if k == cs else .0
			lamps3[k].albedo_color = lamps3[k].emission.darkened(.0 if k == cs else .82)
	if tick > .5: tick = 0.0; if vis: redraw()
	if beepT > 1.0:
		beepT = 0.0
		if vis and not unack.is_empty(): m.play("beep", Vector3(89, 2.5, -88.4), -14, 1.3)
		if vis and siren: m.play("deny", Vector3(100, 6, -94), 0, 1.7)
	beacon.visible = vis and (siren or alarms.get("o3e", false)); beacon.light_energy = 2.4 * maxf(0.0, sin(Time.get_ticks_msec() / 180.0))
	for id in ["oz1", "oz2", "oz3", "az1", "az2", "az3"]: for mt in btns[id]: if mt.emission_energy_multiplier <= 1.2: mt.emission_energy_multiplier = 1.1 if (oz if id[0] == "o" else az)[int(id[2]) - 1] == 1 else .05
	for x in [["valve", not valve], ["fan", fan], ["siren", siren], ["iso", iso], ["cool7", cool7], ["ack", not unack.is_empty()]]: for mt in btns[x[0]]: if mt.emission_energy_multiplier <= 1.2: mt.emission_energy_multiplier = 1.1 if x[1] else .12
