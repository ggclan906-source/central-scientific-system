extends SkeletonModifier3D
# поворот головы к игроку: шея берёт треть, голова остальное
var ang := 0.0; var pit := 0.0; var hi := -1; var ni := -1
func _process_modification():
	var sk := get_skeleton()
	if sk == null or (absf(ang) < .004 and absf(pit) < .004): return
	if hi < 0: hi = sk.find_bone("Bip01 Head"); ni = sk.find_bone("Bip01 Neck")
	for q in [[ni, .35], [hi, .65]]:
		var g := sk.get_bone_global_pose(q[0]); var r := Basis(Vector3.UP, ang * q[1]); r = Basis(r.x, pit * q[1]) * r
		g.basis = r * g.basis; sk.set_bone_global_pose(q[0], g)
