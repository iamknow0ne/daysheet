// Water of canals and rivers, for the graph that Tools/Sites/grounds_graph.py writes. Noise, rain rings and the weather come from the bus builder's DSSet.hlsl.
#ifndef DS_GROUNDS
#define DS_GROUNDS
#include "Assets/DS/Art/Set/BusShader/DSSet.hlsl"
float2 gslope(float2 p) { const float e = .35; return float2(dnoise(p + float2(e, 0)) - dnoise(p - float2(e, 0)), dnoise(p + float2(0, e)) - dnoise(p - float2(0, e))) / (2 * e); }
// Smo: x how rough the water is, y how fast it drifts (metres a second along Wear.xy), z smoothness. vertex colour r: near a wall, where the scum gathers
void SurfWater_float(float3 POS, float3 NRM, float4 VC, float4 Tint, float4 Wear, float4 Smo, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .95; AO = 1; Emis = 0; Alp = 1;
#else
    float t = _DSWeather.z, d = length(POS - _WorldSpaceCameraPos), wind = .55 + _DSWeather.w * 1.4; float2 P = POS.xz - Wear.xy * Smo.y * t, s = 0; float f = .45, a = 1, lost = 0;
    [unroll] for (int k = 0; k < 5; k++) { float2 dir = float2(cos(k * 2.4), sin(k * 2.4)); float see = saturate(1.35 - d * f / 46); s += gslope(P * f + dir * t * (.35 + .22 * k) + k * 13.7) * a * see; lost += a * a * (1 - see); f *= 2.13; a *= .74; }
    // gusts roughen some patches and leave others like oil
    float gust = smoothstep(.32, .72, dfbm(P * .07 + t * .03)); s *= Smo.x * wind * lerp(.35, 1.25, gust); lost *= Smo.x * wind * gust; [branch] if (_DSWeather.y > .02 && d < 34) s += drings(POS.xz, _DSWeather.y) * .3 * saturate(1.4 - d / 24);
    float scum = VC.r * smoothstep(.55, .8, dfbm(P * 1.6 + 4) * .8 + VC.r * .3); oN = normalize(float3(-s.x, 1, -s.y)); oAlb = lerp(Tint.rgb * lerp(.75, 1.3, dfbm(P * .05)), float3(.10, .095, .075), scum * .6); Smooth = lerp(sqrt(saturate(Smo.z * Smo.z - lost * .55)), .45, scum); Metal = 0; AO = 1; Emis = 0; Alp = 1;
#endif
}
#endif
