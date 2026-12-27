shader_type spatial;
render_mode cull_disabled;
uniform sampler2D rock : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D grass : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D duff : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D scree : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D rock_n : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D grass_n : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform bool clip_on = false;
uniform sampler2D airn : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D airf : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D maskn : filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D maskf : filter_linear_mipmap_anisotropic, repeat_disable;
varying vec3 wp; varying vec3 wn;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); if (wn.y < 0.0) { wn = -wn; NORMAL = -NORMAL; } }
vec3 tri(sampler2D t, vec3 p, vec3 w, float s) { return texture(t, p.zy / s).rgb * w.x + texture(t, p.xz / s).rgb * w.y + texture(t, p.xy / s).rgb * w.z; }
vec2 lv(vec3 p) { float x = p.x; float y = -p.z; return vec2(1771.725 + x * 0.94551858 - y * -0.32556815, 1175.670 + x * -0.32556815 + y * 0.94551858); }
float lum(vec3 c) { return dot(c, vec3(.3, .59, .11)); }
void fragment() {
	if (clip_on && wp.z > -112.0 && wp.x > -703.0 && wp.x < 346.0) discard;
	vec2 e = lv(wp); vec2 un = vec2((e.x - 1000.0) / 2000.0, (2000.0 - e.y) / 2000.0); vec2 uf = vec2((e.x + 2000.0) / 7000.0, (6000.0 - e.y) / 7000.0);
	float inn = 0.0; if (un.x > 0.0 && un.x < 1.0 && un.y > 0.0 && un.y < 1.0) inn = smoothstep(0.0, .02, min(min(un.x, 1.0 - un.x), min(un.y, 1.0 - un.y)));
	vec3 air = mix(texture(airf, uf).rgb, texture(airn, un).rgb, inn); vec3 soft = mix(textureLod(airf, uf, 3.0).rgb, textureLod(airn, un, 5.0).rgb, inn);
	vec3 mk = mix(texture(maskf, uf).rgb, texture(maskn, un).rgb, inn);
	vec3 n = normalize(wn); float d = length(VERTEX); vec3 w = pow(abs(n), vec3(5.0)); w /= w.x + w.y + w.z;
	float nz = texture(rock, wp.xz / 47.0).r; float det = 1.0 - smoothstep(120.0, 700.0, d);
	// крутизна: скала на обрывах, осыпь под ними
	float steep = 1.0 - smoothstep(.60, .74, n.y + (nz - .3) * .25); float rk = clamp(max(steep, smoothstep(.55, .9, mk.g)), 0.0, 1.0); float sc = smoothstep(.2, .45, mk.g) * (1.0 - rk);
	// луг: оттенок берётся с размытого снимка, рисунок — из текстуры
	vec3 g1 = texture(grass, wp.xz / 2.6).rgb; vec3 g2 = texture(grass, wp.xz / 13.0 + .37).rgb; vec3 gc = mix(g1, g2, .45); vec3 tint = clamp(soft / max(lum(soft), .02) * .13, vec3(.04), vec3(.26)); gc = mix(gc, gc * tint / .12, .45) * (.8 + .7 * nz);
	vec3 fl = mix(texture(duff, wp.xz / 3.4).rgb, texture(duff, wp.xz / 17.0).rgb, .35) * 1.25;
	vec3 r1 = tri(rock, wp, w, 11.0); vec3 r2 = tri(rock, wp, w, 63.0); vec3 rc = mix(r1, r2, mix(.35, .75, smoothstep(60.0, 500.0, d))) * (.75 + .6 * r2.r);
	vec3 st = tri(scree, wp, w, 5.0);
	float fo = smoothstep(.25, .75, mk.r + (nz - .3) * .5);
	vec3 col = mix(gc, fl, fo); col = mix(col, st, sc);
	// вдали — снимок, но без растянутых полос на обрывах
	col = mix(air * 1.02, col, det * .92 + .0); col = mix(col, rc * mix(1.0, clamp(lum(soft) / .16, .6, 1.5), .5), rk);
	float pv = mk.b * (1.0 - rk); vec3 pc = mix(texture(scree, wp.xz / 2.2).rgb * vec3(.95, .88, .75), vec3(.13), smoothstep(.6, .95, mk.b)); col = mix(col, pc, smoothstep(.2, .45, pv) * (inn > .5 ? 1.0 : det * .5 + .3));
	ALBEDO = col; ROUGHNESS = .93; SPECULAR = .18;
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	float nk = 1.0 - smoothstep(15.0, 70.0, d);
	if (nk > 0.0) { vec3 a = mix(texture(grass_n, wp.xz / 2.6).xyz, texture(rock_n, (w.x > .5 ? wp.zy : wp.xz) / 11.0).xyz, rk) * 2.0 - 1.0; vec3 q = normalize(n + (vec3(a.x, 0.0, -a.y)) * .55 * nk); NORMAL = normalize((VIEW_MATRIX * vec4(q, 0.0)).xyz) * (FRONT_FACING ? 1.0 : 1.0); }
}
