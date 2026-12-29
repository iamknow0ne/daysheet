// The light of the browser version, for every surface in it. Nothing is lit by the renderer except by the sun, the show and a few small lamps: the rest was baked per corner (places) or into a volume (people, small things),
// four sources apart, and is mixed here with what each is worth this minute (WebLight.cs). Numbers are nits and lux as on the Mac; the last line multiplies by how far the eye is open.
#ifndef DS_WEB
#define DS_WEB
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
#include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
float4 _DSL[12];                        // set * 4 + source: rgb nits, a their brightness. sets 0 outside 1 rooms 2 hall; sources 0 sky 1 lamps 2 work light 3 house light
float4 _DSInA[4], _DSInB[4], _DSHallA, _DSHallB, _DSEv, _DSFog, _DSFlat, _DSSkyT, _DSSkyM, _DSSkyB, _DSHaze, _DSSun, _DSShow;
float4 _DSTvA, _DSTvB, _DSBvA, _DSBvB;
TEXTURE3D(_DSTv0); TEXTURE3D(_DSTv1); TEXTURE3D(_DSTv2); TEXTURE3D(_DSTv3); TEXTURE3D(_DSBv0); TEXTURE3D(_DSBv1); TEXTURE3D(_DSBv2); TEXTURE3D(_DSBv3); SAMPLER(sampler_DSTv0);
#ifndef DS_SET
float4 _DSWeather, _DSNight, _DSBus, _DSLm[16], _DSBunk[16];
#endif
float DSLum(float3 c) { return dot(c, float3(.2126, .7152, .0722)); }
float DSIn(float3 p, float4 a, float4 b) { float3 u = step(a.xyz, p) * step(p, b.xyz); return u.x * u.y * u.z; }

struct Surf { float3 alb, N, emis; float metal, smooth, ao, alpha, wrap, spec; };
struct V2F
{
    float4 pos : SV_POSITION; float3 P : TEXCOORD0; float4 N : TEXCOORD1; float4 T : TEXCOORD2; float4 uv : TEXCOORD3; float4 vc : TEXCOORD4;
    float4 amb : TEXCOORD5;             // rgb light that falls here, a share of open sky
    float4 grad : TEXCOORD6;            // where it comes from; w 1: baked into the corner, 0: from the volume
#ifdef DS_BODY
    float4 uv1 : TEXCOORD7; float4 uv2 : TEXCOORD8;
#endif
    UNITY_VERTEX_INPUT_INSTANCE_ID
};

// What hangs in the air at a point. Returns which set of rooms it belongs to: 0 outside, 1 rooms, 2 hall, 3 the bus.
// Which set it is stays a float, worked out without a branch: whole numbers set inside an if get lost on the way to GLSL, and people in a room were lit by the sun.
float DSAir(float3 P, out float3 amb, out float3 grad, out float sky)
{
    if (_DSFlat.w > .5) { amb = _DSFlat.rgb; grad = float3(0, .35, .25); sky = 0; return 1; }
    float3 b = (P - _DSBvA.xyz) * _DSBvB.xyz, t = (P - _DSTvA.xyz) * _DSTvB.xyz; float4 a, x, y, z, l0, l1, l2, l3; float3 bi = step(0, b) * step(b, 1), ti = step(0, t) * step(t, 1);
    float inBus = bi.x * bi.y * bi.z, inTown = ti.x * ti.y * ti.z, hall = DSIn(P, _DSHallA, _DSHallB), room = saturate(DSIn(P, _DSInA[0], _DSInB[0]) + DSIn(P, _DSInA[1], _DSInB[1]) + DSIn(P, _DSInA[2], _DSInB[2]) + DSIn(P, _DSInA[3], _DSInB[3])), part = max(room, hall * 2);
    if (inBus > .5)
    {
        a = SAMPLE_TEXTURE3D_LOD(_DSBv0, sampler_DSTv0, b, 0); x = SAMPLE_TEXTURE3D_LOD(_DSBv1, sampler_DSTv0, b, 0); y = SAMPLE_TEXTURE3D_LOD(_DSBv2, sampler_DSTv0, b, 0); z = SAMPLE_TEXTURE3D_LOD(_DSBv3, sampler_DSTv0, b, 0);
        float3 q = P - _DSBus.xyz; float down = step(q.y, 2.18), rear = (1 - down) * step(4.8, q.x), up = 1 - down - rear; l0 = _DSLm[0] * up + _DSLm[4] * down + _DSLm[8] * rear; l1 = _DSLm[1] * up + _DSLm[5] * down + _DSLm[9] * rear; l2 = _DSLm[2] * up + _DSLm[6] * down + _DSLm[10] * rear; l3 = 0; part = 3; sky = 0;
    }
    else if (inTown > .5)
    {
        a = SAMPLE_TEXTURE3D_LOD(_DSTv0, sampler_DSTv0, t, 0); x = SAMPLE_TEXTURE3D_LOD(_DSTv1, sampler_DSTv0, t, 0); y = SAMPLE_TEXTURE3D_LOD(_DSTv2, sampler_DSTv0, t, 0); z = SAMPLE_TEXTURE3D_LOD(_DSTv3, sampler_DSTv0, t, 0);
        float s0 = step(part, .5), s2 = step(1.5, part), s1 = 1 - s0 - s2; l0 = _DSL[0] * s0 + _DSL[4] * s1 + _DSL[8] * s2; l1 = _DSL[1] * s0 + _DSL[5] * s1 + _DSL[9] * s2; l2 = _DSL[2] * s0 + _DSL[6] * s1 + _DSL[10] * s2; l3 = _DSL[3] * s0 + _DSL[7] * s1 + _DSL[11] * s2; sky = s0 * saturate(a.x * 1.3);
    }
    else { amb = _DSL[0].rgb * .5; grad = float3(0, .6, 0); sky = .7; return 0; }
    amb = a.x * l0.rgb + a.y * l1.rgb + a.z * l2.rgb + a.w * l3.rgb; float4 w = float4(DSLum(l0.rgb), DSLum(l1.rgb), DSLum(l2.rgb), DSLum(l3.rgb)); grad = float3(dot(x, w), dot(y, w), dot(z, w)) / max(dot(a, w), 1e-5); return part;
}

float3 DSSkyAt(float3 d) { float up = saturate(d.y); float3 c = lerp(_DSSkyM.rgb, _DSSkyT.rgb, pow(up, .55)); return lerp(_DSSkyB.rgb, c, smoothstep(-.12, .02, d.y)); }

float3 DSEnvBRDF(float3 F0, float rough, float NV) { float4 r = rough * float4(-1, -.0275, -.572, .022) + float4(1, .0425, 1.04, -.04); float a = min(r.x * r.x, exp2(-9.28 * NV)) * r.x + r.y; float2 AB = float2(-1.04, 1.04) * a + r.zw; return F0 * AB.x + AB.y; }
float3 DSShine(float3 F0, float rough, float3 N, float3 V, float3 L, float NL) { float3 H = normalize(V + L); float a = max(rough * rough, .004), NH = saturate(dot(N, H)), LH = saturate(dot(L, H)), d = NH * NH * (a * a - 1) + 1.0001; return F0 * min(a * a / (d * d * max(.1, LH * LH) * (a * 4 + 2)), 60) * NL; }

float4 DSShade(Surf s, V2F i, bool outside)
{
    float3 P = i.P, V = normalize(_WorldSpaceCameraPos - P), N = s.N, gN = normalize(i.N.xyz), g = i.grad.xyz; float rough = 1 - s.smooth, NV = saturate(dot(N, V)) + 1e-3; float3 F0 = lerp((.04 * s.spec).xxx, s.alb, s.metal), diff = s.alb * (1 - s.metal);
    float flat_ = max(.35, 1 + dot(g, gN)); float3 round = i.grad.w > .5 ? i.amb.rgb / flat_ : i.amb.rgb; float k = i.grad.w > .5 ? clamp((1 + dot(g, N)) / flat_, .45, 1.7) : max(.10, (1 + dot(g, N) * (1 - s.wrap * .5))); float3 E = (i.grad.w > .5 ? i.amb.rgb : round) * k, c = diff * E * s.ao;
    float3 R = reflect(-V, N), env = round * max(.12, 1 + 1.4 * dot(g, R)) * .8; if (outside) env = lerp(env, DSSkyAt(R), saturate(i.amb.a * 1.5) * smoothstep(-.15, .35, R.y + rough * .3)); c += env * DSEnvBRDF(F0, rough, NV) * s.ao;
#ifndef DS_NOLIGHTS
    if (outside && _DSHaze.z > .5)
    {
#if defined(_MAIN_LIGHT_SHADOWS) || defined(_MAIN_LIGHT_SHADOWS_CASCADE)
        Light m = GetMainLight(TransformWorldToShadowCoord(P));
#else
        Light m = GetMainLight();
#endif
        float NL = saturate(lerp(dot(N, m.direction), dot(N, m.direction) * .6 + .4, s.wrap)); if (NL > 0) { float3 l = _DSSun.rgb * m.shadowAttenuation; c += l * (diff * NL * .3183 + DSShine(F0, rough, N, V, m.direction, NL)); }
    }
#if defined(_ADDITIONAL_LIGHTS)
    uint n = min(GetAdditionalLightsCount(), 8u); for (uint q = 0; q < n; q++) { Light m = GetAdditionalLight(q, P); float NL = saturate(lerp(dot(N, m.direction), dot(N, m.direction) * .6 + .4, s.wrap)); float3 l = m.color * m.distanceAttenuation; c += l * (diff * NL * .3183 + DSShine(F0, rough, N, V, m.direction, NL)); }
#endif
#endif
    c += s.emis; float d = distance(P, _WorldSpaceCameraPos);
    if (_DSFlat.w < .5) { if (outside) c = lerp(DSSkyAt(float3(-V.x, max(-V.y, .02), -V.z)) * lerp(.42, .85, saturate(d / 260)), c, exp(-max(d - 6, 0) * _DSHaze.x)); c = lerp(c, _DSFog.rgb, (1 - exp(-d / 34 * _DSShow.y)) * _DSFog.w); }
    c *= _DSEv.x; if (i.grad.w < .5) { float l = DSLum(c); c *= l > .42 ? (.42 + (l - .42) / (1 + (l - .42) * 1.6)) / l : 1; }      // skin and white shirts in a patch of sun: film holds them back, and so do we
    return float4(min(c, 200), s.alpha);
}

// ---------- corners of places: normal.w says which set (-1 outside, 0 rooms, 1 hall), uv1 the four baked sources
struct APlace { float3 p : POSITION; float4 n : NORMAL; float4 t : TANGENT; float4 c : COLOR; float2 uv : TEXCOORD0; float4 l : TEXCOORD1; UNITY_VERTEX_INPUT_INSTANCE_ID };
V2F DSVertPlace(APlace v)
{
    V2F o = (V2F)0; UNITY_SETUP_INSTANCE_ID(v); UNITY_TRANSFER_INSTANCE_ID(v, o); o.P = TransformObjectToWorld(v.p); o.pos = TransformWorldToHClip(o.P); o.N = float4(TransformObjectToWorldNormal(v.n.xyz), round(v.n.w + 1)); o.T = float4(TransformObjectToWorldDir(v.t.xyz), v.t.w * GetOddNegativeScale()); o.uv = float4(v.uv, 0, 0); o.vc = v.c;
    float3 a, g; float s; DSAir(o.P + o.N.xyz * .3, a, g, s);
#ifdef DS_BUSLIGHT
    int d = (int)(_Lm.x + .5) * 4; float read = 1;
    if (d == 0) { float3 l = o.P - _DSBus.xyz, q = float3((l.x + 3.01) / 1.95, l.y - 2.22, abs(l.z)); read = 0; if (q.x > 0 && q.x < 4 && q.z > .29) read = _DSBunk[(int)q.x * 4 + (l.z > 0 ? 2 : 0) + (q.y > .86 ? 1 : 0)].y; }
    o.amb = float4(v.l.x * _DSLm[d].rgb + v.l.y * _DSLm[d + 1].rgb + v.l.z * _DSLm[d + 2].rgb + v.l.w * _DSLm[d + 3].rgb * read, 0); o.uv.z = read; o.N.w = 3; if (all(v.l == 0)) o.amb.rgb = a;
#else
    int k = (int)(o.N.w + .5) * 4; o.amb = float4(v.l.x * _DSL[k].rgb + v.l.y * _DSL[k + 1].rgb + v.l.z * _DSL[k + 2].rgb + v.l.w * _DSL[k + 3].rgb, k == 0 ? v.l.x : 0);
#endif
    o.grad = float4(clamp(g, -1.4, 1.4), 1);
#ifdef DS_LOOSE
    o.amb = float4(a * max(.1, 1 + dot(g, o.N.xyz)), s); o.grad.w = 1; o.N.w = DSAir(o.P, a, g, s);       // things that move: doors, curtains, gear
#endif
    return o;
}
// ---------- depth and shadow
float3 _LightDirection, _LightPosition;
float4 DSShadowPos(float3 P, float3 N)
{
    float4 h = TransformWorldToHClip(ApplyShadowBias(P, N, _LightDirection));
#if UNITY_REVERSED_Z
    h.z = min(h.z, UNITY_NEAR_CLIP_VALUE);
#else
    h.z = max(h.z, UNITY_NEAR_CLIP_VALUE);
#endif
    return h;
}
#endif
