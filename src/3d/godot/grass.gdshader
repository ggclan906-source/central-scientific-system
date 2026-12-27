shader_type spatial;
render_mode cull_disabled, shadows_disabled, world_vertex_coords;
// трава всегда вокруг игрока, но каждый пучок стоит на своём месте мира
uniform sampler2D tuft : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D hm : filter_linear, repeat_disable;
uniform sampler2D gm : filter_linear, repeat_disable;
uniform vec3 eye; uniform float S = 64.0;
varying float kk; varying vec3 tn;
const vec2 O = vec2(-900.0, -330.0); const vec2 N = vec2(1460.0, 800.0);
float H(vec2 p) { return texture(hm, (p - O + .5) / (N + 1.0)).r; }
void vertex() {
	vec2 b = INSTANCE_CUSTOM.xy * S; vec2 c = vec2(eye.x, -eye.z); vec2 p = b + floor((c - b) / S + .5) * S;
	vec2 uv = (p - O) / N; float g = texture(gm, vec2(uv.x, 1.0 - uv.y)).r; if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) g = 0.0;
	float d = distance(p, c); float r = fract(INSTANCE_CUSTOM.w * 7.31); float f = 1.0 - smoothstep(S * .36, S * .5, d);
	float s = (g < .22 ? 0.0 : mix(.42, 1.0, smoothstep(.45, .95, g))) * f * (.7 + .6 * r);
	float a = INSTANCE_CUSTOM.z * 6.2832; float w = mix(1.45, 1.0, smoothstep(.45, .95, g)); vec3 v = VERTEX; v.xz = mat2(vec2(cos(a), sin(a)), vec2(-sin(a), cos(a))) * v.xz * w;
	float h = H(p); vec3 n = normalize(vec3(H(p - vec2(1.0, 0.0)) - H(p + vec2(1.0, 0.0)), 2.0, H(p + vec2(0.0, 1.0)) - H(p - vec2(0.0, 1.0))));
	float y = VERTEX.y; float sw = sin(TIME * 1.3 + p.x * .35 + p.y * .27) * .05 * y / .42; v.x += sw;
	vec3 q = v * s; q.y -= (n.x * q.x + n.z * q.z) / max(n.y, .3); VERTEX = vec3(p.x, h - .02, -p.y) + q; if (s < .05) VERTEX = vec3(p.x, h - 50.0, -p.y);
	NORMAL = n; tn = n; kk = r; COLOR = vec4(clamp(y / .42, 0.0, 1.0), INSTANCE_CUSTOM.w, 0.0, 1.0);
}
void fragment() {
	vec4 t = texture(tuft, UV); if (t.a < .38) discard;
	vec3 c = t.rgb * mix(vec3(.62, .78, .52), vec3(1.25, 1.22, .80), kk) * mix(.55, 1.25, COLOR.r);
	if (COLOR.g > .985 && COLOR.r > .8) c = mix(c, kk > .5 ? vec3(.75, .70, .60) : vec3(.70, .52, .08), .8);
	ALBEDO = c; ROUGHNESS = .95; SPECULAR = .08; BACKLIGHT = vec3(.05, .09, .02); NORMAL = normalize((VIEW_MATRIX * vec4(tn, 0.0)).xyz);
}
