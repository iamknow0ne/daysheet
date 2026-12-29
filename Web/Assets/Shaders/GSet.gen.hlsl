// Made by Tools/shaders.py. Do not edit.
// Water of canals and rivers, for the graph that Tools/Sites/grounds_graph.py writes. Noise, rain rings and the weather come from the bus builder's DSSet.hlsl.
#ifndef DS_GROUNDS
#define DS_GROUNDS
#include "DSSet.gen.hlsl"
// set by Daylight.cs: the light of the sky on something level. DSSet.hlsl does not know it, so it is declared here, once
#ifndef DS_SKYLIGHT
#define DS_SKYLIGHT
float4 _DSSkyLight;
#endif
float2 gslope(float2 p) { const float e = .35; return float2(dnoise(p + float2(e, 0)) - dnoise(p - float2(e, 0)), dnoise(p + float2(0, e)) - dnoise(p - float2(0, e))) / (2 * e); }
// Smo: x how rough the water is, y how fast it drifts (metres a second along Wear.xy), z smoothness. vertex colour r: near a wall, where the scum gathers
void SurfWater_float(float3 POS, float3 NRM, float4 VC, float4 Tint, float4 Wear, float4 Smo, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .95; AO = 1; Emis = 0; Alp = 1;
#else
    float t = _DSWeather.z, d = length(POS - _WorldSpaceCameraPos), wind = .55 + _DSWeather.w * 1.4; float2 P = POS.xz - Wear.xy * Smo.y * t, s = 0; float f = .45, a = 1, lost = 0;
    [unroll] for (int k = 0; k < 5; k++) { float2 dir = float2(cos(k * 2.4), sin(k * 2.4)); float see = saturate(1.35 - d * f / 46); float ca = cos(k * 1.13 + .5), sa = sin(k * 1.13 + .5); float2 g = gslope(float2(ca * P.x - sa * P.y, sa * P.x + ca * P.y) * f + dir * t * (.35 + .22 * k) + k * 13.7); s += float2(ca * g.x + sa * g.y, ca * g.y - sa * g.x) * a * see; lost += a * a * (1 - see); f *= 2.13; a *= .74; }
    // gusts roughen some patches and leave others like oil
    float gust = smoothstep(.32, .72, dfbm(P * .07 + t * .03)); s *= Smo.x * wind * lerp(.35, 1.25, gust); lost *= Smo.x * wind * gust; [branch] if (_DSWeather.y > .02 && d < 34) s += drings(POS.xz, _DSWeather.y) * .3 * saturate(1.4 - d / 24);
    float scum = VC.r * smoothstep(.55, .8, dfbm(P * 1.6 + 4) * .8 + VC.r * .3); oN = normalize(float3(-s.x, 1, -s.y)); oAlb = lerp(Tint.rgb * lerp(.75, 1.3, dfbm(P * .05)), float3(.10, .095, .075), scum * .6); Smooth = lerp(sqrt(saturate(Smo.z * Smo.z - lost * .55)), .45, scum); Metal = 0; AO = 1; Emis = 0; Alp = 1;
#endif
}
// ------------------------------------------------------------------ windows of the neighbours, after SurfPane of the bus builder: a room behind every pane, but each evening is its own.
// Some are warm, some are dark, some watch television, some have drawn heavy curtains, and by day the cloth is only as bright as the sky makes it.
// Room: x share of windows lit in the evening, y depth, z 1 shop (always lit), w seed. vertex colour r, g: a number of its own for each window. uv: metres from the middle of its sill
void SurfGPane_float(float3 POS, float3 NRM, float4 UV, float4 VC, float4 Tint, float4 Room, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .9; AO = 1; Emis = 0; Alp = 1;
#else
    float3 gN = normalize(NRM), V = -normalize(POS - _WorldSpaceCameraPos), T = abs(gN.y) > .98 ? float3(1, 0, 0) : normalize(cross(float3(0, 1, 0), gN));      // a pane's upper or lower edge has no sideways: one such pixel in the mirror probe whitened a whole town
    float id = frac(VC.r * 7.31 + VC.g * 3.17 + Room.w), id2 = frac(id * 17.31), id3 = frac(id * 91.7), id4 = frac(id * 53.13), id5 = frac(id * 31.37); bool shop = Room.z > .5; float2 p = UV.xy; float3 d = float3(dot(-V, T), -V.y, max(dot(-V, -gN), .02));
    float3 size = shop ? float3(4.6, 3.1, Room.y) : float3(3.4, 2.75, Room.y), q = float3(p.x + (shop ? 0 : (id2 - .5) * 1.2), p.y + (shop ? .5 : .55), 0); float dx = abs(d.x) < 1e-4 ? 1e-4 : d.x, dy = abs(d.y) < 1e-4 ? 1e-4 : d.y, tx = ((dx > 0 ? size.x * .5 : -size.x * .5) - q.x) / dx, ty = ((dy > 0 ? size.y : 0) - q.y) / dy, tz = size.z / d.z, t = min(tx, min(ty, tz)); float3 r = q + d * t;
    float3 c = lerp(float3(.42, .36, .28), id2 < .4 ? float3(.26, .32, .30) : id2 < .7 ? float3(.44, .28, .20) : float3(.44, .42, .38), id3), face = float3(0, 0, -1);
    if (t == ty) { c = dy > 0 ? float3(.55, .53, .50) : float3(.16, .10, .06) * (.7 + .5 * dnoise(float2(r.x * 9, r.z * 1.2))); face = float3(0, dy > 0 ? -1 : 1, 0); }
    else if (t == tx) { c *= .85; face = float3(dx > 0 ? -1 : 1, 0, 0); float2 k = r.zy; if (abs(k.x - 1.6 - id4) < .5 && k.y < 1.9 && !shop) c = float3(.10, .07, .05) + .12 * step(.5, dnoise(k * float2(9, 5))); if (shop && k.y > .9 && k.y < 2.3) c *= .35 + .8 * dnoise(k * float2(11, 7)); }
    else { float2 k = float2(r.x - (id3 - .5) * 1.6, r.y); if (shop) { if (k.y > 1.0 && k.y < 2.35) c *= .30 + .9 * dnoise(float2(r.x * 9, floor(r.y * 3.2) * 3.1)); } else { if (abs(k.x) < .45 && k.y < 2.05) c = float3(.12, .08, .05); if (abs(k.x + 1.15) < .32 && abs(k.y - 1.65) < .25) c = float3(.08, .10, .09) + .25 * dnoise(k * 7) * float3(id2, id3, id4); if (k.y < 1.0 && abs(k.x - 1.1) < .5) c = float3(.09, .06, .04); } }
    float hour = _DSNight.y < 12 ? _DSNight.y + 24 : _DSNight.y, bed = 22.2 + id2 * 3.6, home = 17.0 + id3 * 3.4, on = step(1 - Room.x, frac(id * 7.77)) * smoothstep(home, home + .02, hour) * smoothstep(bed + .02, bed, hour) * saturate(_DSNight.x * 3 + .25); if (shop) on = Room.x * lerp(1, .20, smoothstep(22.7, 23.2, hour) * (1 - smoothstep(29.5, 30, hour)));      /* a baker goes to bed as well: what burns after eleven is the lamp over the till */
    // what burns in there: mostly warm, a few cold kitchens, some television
    bool tv = id4 > .87 && !shop; float flick = .55 + .45 * dnoise(float2(_DSWeather.z * 2.3 + id * 90, id2 * 7)) * (.7 + .5 * step(.5, dnoise(float2(_DSWeather.z * .7, id * 31)))); float3 lamp = tv ? float3(.30, .48, 1) * flick * .55 : id4 < .50 ? float3(1, .55, .24) : id4 < .74 ? float3(1, .70, .40) : float3(.92, .95, .86); float bright = shop ? 1 : lerp(.35, 1.35, id5 * id5);
    float3 Lp = float3(tv ? .9 * (id2 - .5) : 0, tv ? .9 : size.y - .45, size.z * .55), l = Lp - r; float fall = saturate(dot(normalize(l), face) * .7 + .3) / (1 + dot(l, l) * .32), bulb = tv ? 0 : smoothstep(.16, .09, length(q + d * max(0, dot(Lp - q, d) / dot(d, d)) - Lp)); float3 sky = max(_DSSkyLight.rgb, 0);
    float3 inside = c * lamp * on * bright * fall * (shop ? 170 : 125) + lamp * on * bulb * 300 * bright + c * sky * .17 / (1 + r.z * .9);
    [branch] if (!shop)
    {   // cloth: a net across the panes, or heavy curtains, half open, or drawn for the night
        float folds = .55 + .45 * sin(p.x * 46 + sin(p.x * 13 + id * 6) * 2), late = smoothstep(18.2 + id5 * 2, 18.25 + id5 * 2, hour), kind = frac(id * 5.3); float3 dye = id2 < .3 ? float3(.80, .74, .62) : id2 < .5 ? float3(.62, .20, .12) : id2 < .65 ? float3(.72, .50, .18) : id2 < .8 ? float3(.24, .34, .30) : float3(.40, .42, .50);
        float net = step(kind, .40), thick = step(.62, kind) * step(lerp(.40 - .16 * id3, late > .5 && id5 > .45 ? .012 : .30, step(.5, id3)), abs(p.x)); inside = lerp(inside, (lamp * on * bright * 30 + sky * .34) * folds * float3(.92, .92, .88), net * .74); inside = lerp(inside, dye * (lamp * on * bright * 17 + sky * .22) * folds, thick * .97);
    }
    float dirt = smoothstep(.35, .9, dfbm(POS.xy * 1.7 + POS.z * 1.7) * .8 + .35 * smoothstep(.5, 0, p.y)); oN = normalize(gN + (float3(dnoise(POS.xz * 1.3 + POS.y * 1.1), dnoise(POS.zy * 1.7), dnoise(POS.xy * 1.5)) - .5) * .035); Smooth = lerp(.965, .82, dirt * .7); oAlb = lerp(.004, .03, dirt); AO = 1; Metal = 0; Emis = inside * lerp(1, .6, dirt) * Tint.rgb; Alp = 1;
    float bead = _DSWeather.x * smoothstep(.72, .80, dnoise(float2(p.x * 42, p.y * 30 - _DSWeather.z * .3 * _DSWeather.y * dnoise(floor(p.xx * 42))))); oN = normalize(oN + bead * (float3(dhash(floor(p * 40)), .4, dhash(floor(p * 41))) - .5) * .5);
#endif
}
#endif
