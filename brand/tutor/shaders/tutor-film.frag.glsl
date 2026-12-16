// Tutor film (thin-film / oil-slick shimmer). WebGL 1 or 2 fragment shader.
// Keep in step with TutorFilm.metal and tutor_film.agsl: same noise, ramp and uniforms.
precision highp float;
uniform vec2  uSize;       // pixels
uniform float uTime;       // seconds
uniform float uIntensity;  // states: rest .35, searching 1, found 1.4, uncertain .55
uniform float uSpeed;      // rest .15, searching .6, found .3, uncertain .2
uniform float uWarm;       // 0..1, uncertain .7
uniform float uPulse;      // 0..1 envelope on "found"
uniform float uAlpha;      // 1 = opaque field

float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p){
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x),
             mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x), u.y);
}
float fbm(vec2 p){
  float v = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { v += a * noise(p); p = p * 2.03 + vec2(17.0, 9.0); a *= 0.5; }
  return v;
}
vec3 ramp(float k){
  vec3 c0 = vec3(0.322, 0.851, 0.839); // aether  #52D9D6
  vec3 c1 = vec3(0.651, 0.969, 0.929); // needle  #A6F7ED
  vec3 c2 = vec3(0.541, 0.486, 0.965); // violet  #8A7CF6
  vec3 c3 = vec3(0.878, 0.357, 0.816); // magenta #E05BD0
  vec3 c4 = vec3(0.949, 0.714, 0.353); // amber   #F2B65A
  float x = fract(k) * 5.0;
  float f = smoothstep(0.0, 1.0, fract(x));
  if (x < 1.0) return mix(c0, c1, f);
  if (x < 2.0) return mix(c1, c2, f);
  if (x < 3.0) return mix(c2, c3, f);
  if (x < 4.0) return mix(c3, c4, f);
  return mix(c4, c0, f);
}
vec3 tutorFilm(vec2 pos){
  vec2 p = pos / uSize.y;
  vec2 c = vec2(0.5 * uSize.x / uSize.y, 0.5);
  float t = uTime * uSpeed;
  vec2 q = vec2(fbm(p * 1.6 + vec2(0.0, t * 0.30)), fbm(p * 1.6 + vec2(5.2, 1.3) - t * 0.25));
  float r = fbm(p * 1.6 + 2.0 * q + vec2(t * 0.15, -t * 0.10));
  float h = r + 0.35 * length(p - c);                 // radial bands, like a puddle
  vec3 film = ramp(h * 1.6 + t * 0.05);
  float lum = smoothstep(0.25, 0.85, r);
  vec3 midnight = vec3(0.047, 0.063, 0.169);          // #0C102B
  vec3 col = mix(midnight, film, (0.35 + 0.65 * lum) * clamp(uIntensity, 0.0, 1.0));
  col += film * max(uIntensity - 1.0, 0.0) * 0.5;      // found: brighter than 1
  float g = dot(col, vec3(0.299, 0.587, 0.114));
  col = mix(col, vec3(g) * vec3(1.15, 0.92, 0.62), uWarm * 0.7); // uncertain: matte amber
  col += film * uPulse * 0.6;
  return clamp(col, 0.0, 1.0);
}
void main(){
  gl_FragColor = vec4(tutorFilm(gl_FragCoord.xy), uAlpha);
}
