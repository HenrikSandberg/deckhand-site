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
