// Tutor film (thin-film / oil-slick shimmer) for SwiftUI.
// Keep in step with tutor-film.frag.glsl and tutor_film.agsl.
//
// Usage (iOS 17+/macOS 14+), fills any shape and keeps its alpha:
//   shape.fill(.white)
//     .colorEffect(ShaderLibrary.tutorFilm(.float2(size), .float(time),
//        .float(state.intensity), .float(state.speed), .float(state.warm), .float(pulse)))
// Drive `time` from TimelineView(.animation). Under Reduce Motion pass time 0.
#include <metal_stdlib>
#include <SwiftUI/SwiftUI_Metal.h>
using namespace metal;

static float th_hash(float2 p) { return fract(sin(dot(p, float2(127.1, 311.7))) * 43758.5453); }
static float th_noise(float2 p) {
    float2 i = floor(p), f = fract(p);
    float2 u = f * f * (3.0 - 2.0 * f);
    return mix(mix(th_hash(i), th_hash(i + float2(1, 0)), u.x),
               mix(th_hash(i + float2(0, 1)), th_hash(i + float2(1, 1)), u.x), u.y);
}
static float th_fbm(float2 p) {
    float v = 0.0, a = 0.5;
    for (int i = 0; i < 4; i++) { v += a * th_noise(p); p = p * 2.03 + float2(17, 9); a *= 0.5; }
    return v;
}
static float3 th_ramp(float k) {
    const float3 c0 = float3(0.322, 0.851, 0.839);
    const float3 c1 = float3(0.651, 0.969, 0.929);
    const float3 c2 = float3(0.541, 0.486, 0.965);
    const float3 c3 = float3(0.878, 0.357, 0.816);
    const float3 c4 = float3(0.949, 0.714, 0.353);
    float x = fract(k) * 5.0;
    float f = smoothstep(0.0, 1.0, fract(x));
    if (x < 1.0) return mix(c0, c1, f);
    if (x < 2.0) return mix(c1, c2, f);
    if (x < 3.0) return mix(c2, c3, f);
    if (x < 4.0) return mix(c3, c4, f);
    return mix(c4, c0, f);
}

[[ stitchable ]] half4 tutorFilm(float2 position, half4 color, float2 size, float time,
                                 float intensity, float speed, float warm, float pulse) {
    float2 p = position / size.y;
    float2 c = float2(0.5 * size.x / size.y, 0.5);
    float t = time * speed;
    float2 q = float2(th_fbm(p * 1.6 + float2(0, t * 0.30)), th_fbm(p * 1.6 + float2(5.2, 1.3) - t * 0.25));
    float r = th_fbm(p * 1.6 + 2.0 * q + float2(t * 0.15, -t * 0.10));
    float h = r + 0.35 * length(p - c);
    float3 film = th_ramp(h * 1.6 + t * 0.05);
    float lum = smoothstep(0.25, 0.85, r);
    const float3 midnight = float3(0.047, 0.063, 0.169);
    float3 col = mix(midnight, film, (0.35 + 0.65 * lum) * clamp(intensity, 0.0, 1.0));
    col += film * max(intensity - 1.0, 0.0) * 0.5;
    float g = dot(col, float3(0.299, 0.587, 0.114));
    col = mix(col, float3(g) * float3(1.15, 0.92, 0.62), warm * 0.7);
    col += film * pulse * 0.6;
    col = clamp(col, 0.0, 1.0);
    return half4(half3(col) * color.a, color.a);
}

// ---------------------------------------------------------------------------
// Tutor v2: the source of magic. A liquid glass lens over the layer: at rest it
// is the Tutor symbol (four-point spark with a compass-needle lower ray and an
// eye), while Tutor works it melts into a breathing orb that bubbles droplets.
// Refraction with chromatic aberration, a spectral rim and a caustic, like Siri.
// Same maths as Android's TUTOR_LENS_AGSL and brand/tutor/v2/index.html.
// Usage: .layerEffect(ShaderLibrary.tutorLens(...), maxSampleOffset: CGSize(width: 40, height: 40))
// ---------------------------------------------------------------------------

static float tl_sdRoundBox(float2 p, float2 b, float r) { float2 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r; }
static float tl_smin(float a, float b, float k) { float h = clamp(0.5 + 0.5 * (b - a) / k, 0.0, 1.0); return mix(b, a, h) - k * h * (1.0 - h); }
static float tl_starR(float th) { float c = cos(th), sn = sin(th); float b = sn > 0.0 ? 1.18 : 1.0;
    return pow(pow(abs(c / 0.7), 0.62) + pow(abs(sn / b), 0.62), -1.0 / 0.62); }
static float tl_sdSymbol(float2 p, float R) {
    p /= R;
    float d = 1e9, sgn = 1.0;
    float2 v0 = float2(tl_starR(0.0), 0.0);
    for (int i = 1; i <= 32; i++) {
        float th = 6.2831853 * float(i) / 32.0;
        float2 v1 = float2(cos(th), sin(th)) * tl_starR(th);
        float2 e = v1 - v0, w = p - v0;
        float2 b = w - e * clamp(dot(w, e) / dot(e, e), 0.0, 1.0);
        d = min(d, dot(b, b));
        bool c1 = p.y >= v0.y, c2 = p.y < v1.y, c3 = e.x * w.y > e.y * w.x;
        if ((c1 && c2 && c3) || (!c1 && !c2 && !c3)) sgn = -sgn;
        v0 = v1;
    }
    float star = sgn * sqrt(d) - 0.035;
    float eye = 0.2 - length(p - float2(0.0, 0.04));
    return max(star, eye) * R;
}

struct TLParams { float2 size; float time, open, drop, glow, presence, morph, sym; float2 orb; };

static float tl_blob(float2 p, TLParams u) {
    float s = u.size.x / 390.0;
    float r0 = mix(34.0, 62.0, u.open) * s * (1.0 + 0.04 * sin(u.time * 1.7)) * u.presence - (1.0 - u.presence) * 20.0 * s;
    float wob = (th_fbm((p - u.orb) / (30.0 * s) + u.time * (0.25 + 0.35 * u.glow)) - 0.5) * (6.0 + 16.0 * u.glow) * s;
    float d = length(p - u.orb) - r0 + wob;
    for (int i = 0; i < 4; i++) {
        float fi = float(i);
        float a = u.time * (0.35 + 0.12 * fi) + fi * 1.7;
        float dist = (r0 + (18.0 + 26.0 * sin(u.time * 0.9 + fi * 2.3)) * s) * u.drop * u.presence;
        float2 c = u.orb + float2(cos(a), sin(a) * 0.8) * dist;
        d = tl_smin(d, length(p - c) - (9.0 + 6.0 * fi) * s * u.drop * u.presence, 26.0 * s * u.presence + 0.001);
    }
    return d;
}

static float tl_lens(float2 p, TLParams u) {
    float s = u.size.x / 390.0;
    float far = length(p - u.orb);
    if (far > 175.0 * s) return far - 60.0 * s;
    float sym = tl_sdSymbol(p - u.orb, u.sym * s) * u.presence + (1.0 - u.presence) * 40.0 * s;
    if (u.morph <= 0.001) return sym;
    return mix(sym, tl_blob(p, u), smoothstep(0.0, 1.0, u.morph));
}

[[ stitchable ]] half4 tutorLens(float2 px, SwiftUI::Layer layer, float2 size, float time, float solid, float open,
                                 float drop, float glow, float warm, float pulse, float2 orb, float presence, float morph, float sym) {
    TLParams u = { size, time, open, drop, glow, presence, morph, sym, orb };
    float s = size.x / 390.0;
    half4 base = layer.sample(px);
    float3 col = float3(base.rgb);
    float d = tl_lens(px, u);
    float e = 0.75;
    float2 n = normalize(float2(tl_lens(px + float2(e, 0), u) - tl_lens(px - float2(e, 0), u),
                                tl_lens(px + float2(0, e), u) - tl_lens(px - float2(0, e), u)) + 0.00001);
    float inside = smoothstep(0.75, -0.75, d);
    if (inside > 0.0) {
        float depth = clamp(-d / (26.0 * s), 0.0, 1.0);
        float bend = pow(1.0 - depth, 2.2);
        float2 q = px - n * bend * 20.0 * s;
        q = mix(q, q - (q - orb) * 0.18 * depth, 0.45 * depth);
        float ab = (0.08 + 0.22 * glow) * bend * 14.0 * s;
        float3 refr = float3(layer.sample(q + n * ab).r, layer.sample(q).g, layer.sample(q - n * ab).b);
        float2 fp = px / size.y; float t = time * (0.15 + 0.45 * glow);
        float2 w = float2(th_fbm(fp * 3.0 + float2(0, t * 0.3)), th_fbm(fp * 3.0 + float2(5.2, 1.3) - t * 0.25));
        float r = th_fbm(fp * 3.0 + 2.0 * w + float2(t * 0.15, -t * 0.1));
        float3 film = mix(float3(0.047, 0.063, 0.169), th_ramp(r * 1.6 + t * 0.05), 0.35 + 0.65 * smoothstep(0.25, 0.85, r));
        float3 glass = refr * (1.0 - 0.22 * depth * (1.0 - glow)) + float3(0.02, 0.03, 0.06) * depth;
        float rim = smoothstep(0.55, 0.0, depth) * (0.35 + 0.9 * glow);
        float lip = smoothstep(-0.2, 1.0, n.y);
        float3 lit = glass + th_ramp(atan2(n.y, n.x) / 6.2831 + time * 0.12) * rim * (0.25 + 0.9 * lip);
        float rr = mix(34.0, 62.0, open) * s;
        float bx = (px.x - orb.x) / (rr * 1.1);
        float by = (px.y - (orb.y + rr * 0.42 - bx * bx * rr * 0.1)) / (rr * 0.10 + 3.0 * s);
        float band = exp(-by * by) * smoothstep(1.0, 0.2, abs(bx)) * (0.35 + 0.9 * glow) * morph;
        lit += th_ramp(bx * 0.45 + 0.5 + time * 0.08) * band * 0.9;
        lit += th_ramp(time * 0.2) * pulse * 0.35;
        float g = dot(lit, float3(0.33));
        lit = mix(lit, mix(lit, float3(1.0, 0.8, 0.5) * g, 0.5), warm * 0.5);
        col = mix(col, mix(lit, film, solid), inside);
    }
    float halo = exp(-max(d, 0.0) / (14.0 * s)) * (1.0 - inside) * presence;
    col += th_ramp(atan2(n.y, n.x) / 6.2831 + time * 0.12) * halo * (0.10 + 0.30 * glow) * (1.0 - solid * 0.5);
    float2 c = abs(px - size * 0.5) - size * 0.5 + 40.0 * s;
    float edge = length(max(c, 0.0)) + min(max(c.x, c.y), 0.0) - 40.0 * s;
    col += th_ramp(atan2(px.y - size.y * 0.5, px.x - size.x * 0.5) / 6.2831 + time * 0.15) * exp(edge / (5.0 * s)) * glow * 0.7;
    return half4(half3(col), base.a);
}
