n=open('new8.py').read()
def N(a,c,k=1):
    global n; assert n.count(a)==k,(n.count(a),a[:80]); n=n.replace(a,c)
N("SKP={'с18','с20','В1','В2','В3'}","SKP={'с18','с20','В1','В2','В3','Д1','Д2','Д3','вД1','вД2','вД3','Л4','Л5','с21','с22'}   # дочерние теперь на ярусе −1 (doch14.py)\nTP.STAIR['Л4']['rise']=105.0\nfor r in TP.R:\n    if r['no']=='0.7': r['w']=8.0")
N("for no in ('Д1','Д2','Д3'):\n    r=RO","for no in ():\n    r=RO")
i=n.index("+[[RO[(n,0)]['x']"); e="for n in ('Д1','Д2','Д3')]"; j=n.index(e,i)+len(e); n=n[:i]+n[j:]
N("**{f'dd{k}'","**{'qФ.%d'%i:('Ф.%d'%i,t_) for i,t_ in ((1,'Зал совета директоров'),(2,'Председатель совета директоров'),(3,'Приёмная фонда'),(4,'Председатель Научного совета'),(5,'Бухгалтерия и кадры'))},**{f'dd{k}'")
N("    if r['kind']=='stair' and r['no']!='Л1': d=1","    if r['kind']=='stair' and r['no'] not in('Л1','Л4','Л5'): d=1")
N("shaft('Л1',76.0,64.0,1,5,18.2)","shaft('Л1',76.0,64.0,1,5,18.2)\nshaft('Л4',188.0,90.0,-1,4,15.5)")
f=open('fond14.py').read()
def F(a,c,k=1):
    global f; assert f.count(a)==k,(f.count(a),a[:80]); f=f.replace(a,c)
F("pshell(156,60,198,64,3.2,'terrazzo')","pshell(156,60,210,64,3.2,'terrazzo')"); F("wl('x',60,156,198.15,KO); wl('x',64,155.85,198.15,mn='plaster',mp='concrete'); wl('y',198,60,64,","NO=[(171.9,174.1,2.15),(205.9,208.1,2.15)]; wl('x',60,156,210.15,KO); wl('x',64,155.85,210.15,NO); wl('y',210,60,64,")
F("finish(156.15,60.15,197.85,63.85,3.2,[('S',*o) for o in KO]+","finish(156.15,60.15,209.85,63.85,3.2,[('S',*o) for o in KO]+[('N',*o) for o in NO]+"); F("for i in range(9): lampop(158.6","for i in range(11): lampop(158.6"); F("(194.0,'alps3')):","(194.0,'alps3'),(201.5,'alps2')):"); F("pic('y',197.85,-1,62,","pic('y',209.85,-1,62,"); F("AREAS.append([156,60,Z1,198,64,","AREAS.append([156,60,Z1,210,64,")
b=open('build.py').read(); a="exec(open('fond14.py').read())"; assert b.count(a)==1; b=b.replace(a,a+"\nexec(open('doch14.py').read())")
t=open('godot/autotest.gd').read(); a='	elif args[0] == "fd": await fd()\n'; assert t.count(a)==1; t=t.replace(a,a+'	elif args[0] == "do": await doch()\n')
t+='''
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
'''
for p,s in (('new8.py',n),('fond14.py',f),('build.py',b),('godot/autotest.gd',t)): open(p,'w').write(s)
print('ок')
