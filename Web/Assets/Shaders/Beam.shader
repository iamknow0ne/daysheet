// Light standing in the haze: the Mac's beams, walked through in fewer steps and without looking at what stands in them.
Shader "DS/Beam" {
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Transparent+50" "RenderType"="Transparent" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Blend One One, Zero One ZWrite Off ZTest LEqual Cull Back
   HLSLPROGRAM
   #pragma vertex V
   #pragma fragment F
   #pragma target 3.5
   #include "DSWeb.hlsl"
   float4 _BA[40], _BD[40], _BC[40], _BG[40]; float _Haze, _Clock;
   struct S { float4 pos : SV_POSITION; float3 p : TEXCOORD0; nointerpolation float4 a : TEXCOORD1; nointerpolation float4 d : TEXCOORD2; nointerpolation float4 c : TEXCOORD3; nointerpolation float2 g : TEXCOORD4; };
   void Axes(float3 z, out float3 x, out float3 y) { x = normalize(cross(abs(z.y) > .95 ? float3(1, 0, 0) : float3(0, 1, 0), z)); y = cross(z, x); }
   S V(float3 v : POSITION, float2 u : TEXCOORD0)
   {
       S o; int k = (int)(u.x + .5); o.a = _BA[k]; o.d = _BD[k]; o.c = _BC[k]; o.g = _BG[k].xy; float3 x, y; Axes(o.d.xyz + float3(0, 0, 1e-5), x, y); float r = (o.c.w + o.d.w * o.a.w * v.z) * 1.85; o.p = o.a.xyz + o.d.xyz * (v.z * o.a.w) + (x * v.x + y * v.y) * r; o.pos = o.a.w > 0 ? TransformWorldToHClip(o.p) : float4(2, 2, 2, 1); return o;
   }
   float Smoke(float3 p) { float t = _Clock; float a = sin(p.x * 1.1 + 1.7 * sin(p.y * .9 + t * .21) + t * .13), b = sin(p.z * 1.4 + 1.3 * sin(p.x * .7 - t * .17)), c = sin(p.y * 2.3 - t * .3 + 1.9 * sin(p.z * 1.6 + p.x)); return max(.12, .72 + .26 * a + .22 * b + .16 * c); }
   float4 F(S i) : SV_Target
   {
       float3 cam = _WorldSpaceCameraPos, V = normalize(i.p - cam), A = i.a.xyz - cam, D = i.d.xyz; float len = i.a.w, k = i.d.w, r0 = i.c.w, vd = dot(V, D), ad = dot(A, D), va = dot(V, A), s0 = .02, s1 = 60;
       if (abs(vd) > 1e-4) { float u = ad / vd, w = (ad + len) / vd; s0 = max(s0, min(u, w)); s1 = min(s1, max(u, w)); }
       float den = max(1 - vd * vd, 1e-4), sn = sqrt(den), sc = (va - vd * ad) / den, tc = clamp(sc * vd - ad, 0, len), R = r0 + k * tc, h = 1.75 * R / sn, t2 = clamp((sc + h) * vd - ad, 0, len), t3 = clamp((sc - h) * vd - ad, 0, len); h = 1.75 * (r0 + k * max(tc, max(t2, t3))) / sn; s0 = max(s0, sc - h); s1 = min(s1, sc + h); if (s1 <= s0) return 0;
       const int N = 5; float ds = (s1 - s0) / N, j = frac(52.9829189 * frac(dot(i.pos.xy, float2(.06711056, .00583715)))), sum = 0, off = r0 / max(k, 1e-3); float3 x, y; Axes(D, x, y);
       for (int n = 0; n < N; n++) { float s = s0 + (n + j) * ds; float3 p = V * s - A; float t = dot(p, D), rr = r0 + k * t, q = max(dot(p, p) - t * t, 0), e = exp(-2 * q / (rr * rr)) / ((t + off) * (t + off)); e *= saturate((len - t) / (len * .35)); if (i.g.x > 0) { float an = atan2(dot(p, y), dot(p, x)); e *= lerp(1, saturate(.45 + 1.1 * cos(an * i.g.x + i.g.y)), .85 * smoothstep(0, .25, q / (rr * rr))); } sum += e; }
       float g = .45, ph = (1 - g * g) / pow(abs(1 + g * g + 2 * g * vd), 1.5) * .0796; return float4(min(i.c.rgb * (sum * ds * ph * _Haze * Smoke(V * (s0 + s1) * .5 + cam) * _DSEv.x), 60), 0);
   }
   ENDHLSL }
 }
}
