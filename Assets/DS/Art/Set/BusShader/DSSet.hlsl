// Every surface of the bus and the street, for the shader graphs that Tools/Set/Bus/graphs.py writes. Each graph is one call into a Surf... function here.
// Noise, wet ground and the rooms behind windows come from the owner's Zombie Bagarre (World), cut down and changed.
#ifndef DS_SET
#define DS_SET
#ifdef SHADERGRAPH_PREVIEW
#define DS_PREVIEW 1
#else
#define DS_PREVIEW 0
#endif
float4 _DSWeather;      // x how soaked the street is, y rain falling now, z seconds, w wind
float4 _DSNight;        // x 0 day .. 1 night, y hour 0..24, z 1 switches the traced bumps off, w how much the traced light is softened (in mips)
float4 _DSBus;          // xyz where the bus stands
float4 _DSLm[16];       // colour of the baked light: deck * 4 + (0 daylight, 1 floor strips, 2 ceiling lamps, 3 reading lamps)
float4 _DSBunk[16];     // by pair * 4 + side * 2 + level: x curtain open, y reading lamp
#if !DS_PREVIEW
SAMPLER(ds_trilinear_repeat_aniso8_sampler); SAMPLER(ds_linear_clamp_sampler);
#define REP ds_trilinear_repeat_aniso8_sampler
#define CLA ds_linear_clamp_sampler
#endif

float dhash(float2 p) { float3 q = frac(float3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return frac((q.x + q.y) * q.z); }
float dhash3(float3 p) { p = frac(p * .1031); p += dot(p, p.zyx + 31.32); return frac((p.x + p.y) * p.z); }
float dnoise(float2 p) { float2 i = floor(p), f = frac(p); f = f * f * (3 - 2 * f); return lerp(lerp(dhash(i), dhash(i + float2(1, 0)), f.x), lerp(dhash(i + float2(0, 1)), dhash(i + 1), f.x), f.y); }
float dfbm(float2 p) { return dnoise(p) * .5 + dnoise(p * 2.03 + 7.1) * .27 + dnoise(p * 4.1 + 3.7) * .15 + dnoise(p * 8.3 + 1.3) * .08; }
float3 dunpack(float4 n, float s) { float3 r; n.a *= n.r; r.xy = n.ag * 2 - 1; r.z = sqrt(saturate(1 - dot(r.xy, r.xy))); r.xy *= s; return normalize(r + float3(0, 0, 1e-4)); }
float dlum(float3 c) { return dot(c, float3(.2126, .7152, .0722)); }
float3 dtint(float3 c, float4 t) { return lerp(dlum(c).xxx, c, t.a) * t.rgb; }
#if !DS_PREVIEW
// fine bumps far away would sparkle: they become roughness instead
float dcalm(float3 N, float s) { float3 a = ddx(N), b = ddy(N); float v = min(.25 * (dot(a, a) + dot(b, b)), .18), r = (1 - s) * (1 - s); return 1 - sqrt(sqrt(saturate(r * r + v))); }
// rings where drops land, as a slope
float2 drings(float2 p, float amount)
{
    float2 s = 0; float t = _DSWeather.z;
    [unroll] for (int k = 0; k < 3; k++)
    {
        float2 q = p * (2.6 + k * 1.7) + k * 17.3, c = floor(q), f = frac(q) - .5; float h = dhash(c + k * 7), cyc = t * (1.1 + h * .7) + h * 9, life = frac(cyc), hit = step(dhash(c + floor(cyc) * 1.7), amount);
        float2 o = f - (float2(dhash(c + 3.1 + floor(cyc)), dhash(c + 8.4 + floor(cyc))) - .5) * .5; float d = length(o), ring = life * .42; s += hit * o / max(d, .01) * sin((d - ring) * 70) * smoothstep(.09, .0, abs(d - ring)) * (1 - life) * (1 - life);
    }
    return s;
}
#endif

#if !DS_PREVIEW
// The room as seen from its middle, mixed like the light that falls in it
float3 droom(UnityTexture2D D, UnityTexture2D A, UnityTexture2D L, float3 r, float lod, int d)
{
    float2 u = float2(.5 + atan2(-r.z, r.x) * .1591549, .5 + asin(clamp(r.y, -1, 1)) * .3183099);
    return SAMPLE_TEXTURE2D_LOD(D.tex, REP, u, lod).rgb * _DSLm[d].rgb + SAMPLE_TEXTURE2D_LOD(A.tex, REP, u, lod).rgb * _DSLm[d + 1].rgb + SAMPLE_TEXTURE2D_LOD(L.tex, REP, u, lod).rgb * _DSLm[d + 2].rgb;
}
#endif
// ------------------------------------------------------------------ inside the bus
// All the light in here was traced beforehand, per source, and is mixed by the hour and by who has pulled a curtain.
// Lm: x deck (0 bunks and nook, 1 downstairs, 2 back lounge), y 1 when there is baked light, z flat light when there is none
void SurfIn_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV, float4 UV1, float4 VC, UnityTexture2D Alb, UnityTexture2D Nor, UnityTexture2D Msk, UnityTexture2D LmD, UnityTexture2D LmE, UnityTexture2D LmA, UnityTexture2D LmB, UnityTexture2D LmL, UnityTexture2D LmR, UnityTexture2D LmG, UnityTexture2D EvD, UnityTexture2D EvA, UnityTexture2D EvL,
    float4 Tint, float Tile, float NStr, float4 Smo, float4 Wear, float4 Glow, float4 Lm, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .4; AO = 1; Emis = 0; Alp = 1;
#else
    float2 uv = UV.xy * Tile; float3 gN = normalize(NRM); float4 a = SAMPLE_TEXTURE2D(Alb.tex, REP, uv), m = SAMPLE_TEXTURE2D(Msk.tex, REP, uv); float3 n = dunpack(SAMPLE_TEXTURE2D(Nor.tex, REP, uv), NStr), N = normalize(n.x * TAN + n.y * BIT + n.z * gN), c = dtint(a.rgb, Tint) * VC.rgb;
    Metal = Wear.w; Smooth = lerp(Smo.x, Smo.y, m.a); AO = lerp(1, m.g, .85); Alp = Smo.w > 0 ? step(Smo.w, a.a) : 1; float3 l = POS - _DSBus.xyz;
    // used: hands and sleeves have polished some places and greyed others, dust sits on what faces up
    [branch] if (Wear.x > .01) { float2 f = abs(gN.y) > .6 ? l.xz : abs(gN.x) > abs(gN.z) ? l.zy : l.xy; float big = dfbm(f * 2.3 + l.y), fine = dfbm(f * 21), run = dnoise(f * float2(160, 9)); Smooth += ((big - .5) * .34 + (fine - .5) * .14) * Wear.x; c *= lerp(1, lerp(.78, 1.12, big), Wear.x); c = lerp(c, c * .7 + .018, smoothstep(.72, .90, run * .5 + fine * .5) * Wear.x * .7); }
    float dust = saturate(gN.y) * smoothstep(.45, .75, dfbm(l.xz * 6)) * .05; c = lerp(c, float3(.35, .33, .30), dust * (1 - Metal)); Smooth = lerp(Smooth, .2, dust * 3);
    float3 L; int d = (int)(Lm.x + .5) * 4, lampKind = (int)(Lm.w + .5); float read = 0;
    if (Lm.y > .5)
    {
        float open = 0; read = 1; float3 q = float3((l.x + 3.01) / 1.95, l.y - 2.22, abs(l.z)); float3 D = SAMPLE_TEXTURE2D_BIAS(LmD.tex, CLA, UV1.xy, _DSNight.w).rgb, A = SAMPLE_TEXTURE2D_BIAS(LmA.tex, CLA, UV1.xy, _DSNight.w).rgb, La = SAMPLE_TEXTURE2D_BIAS(LmL.tex, CLA, UV1.xy, _DSNight.w).rgb, Rd = 0;
        [branch] if (d == 0)
        {
            float all = 0; [unroll] for (int i = 0; i < 16; i++) all += _DSBunk[i].x; open = all / 16;
            if (q.x > 0 && q.x < 4 && q.z > .29) { float4 b = _DSBunk[(int)q.x * 4 + (l.z > 0 ? 2 : 0) + (q.y > .86 ? 1 : 0)]; open = lerp(b.x, open, .15); read = b.y; } else read = 0;
            D = lerp(D, SAMPLE_TEXTURE2D_BIAS(LmE.tex, CLA, UV1.xy, _DSNight.w).rgb, open); A = lerp(A, SAMPLE_TEXTURE2D_BIAS(LmB.tex, CLA, UV1.xy, _DSNight.w).rgb, open); [branch] if (read > 0) Rd = SAMPLE_TEXTURE2D_BIAS(LmR.tex, CLA, UV1.xy, _DSNight.w).rgb * read;
        }
        // how the light would change if the surface were tilted: brings the weave and the grain back
        float3 G = SAMPLE_TEXTURE2D_BIAS(LmG.tex, CLA, UV1.xy, 3.5).rgb; float bump = clamp(1 + dot(clamp(G, -1.6, 1.6), N - gN) * 1.1 * (1 - _DSNight.z), .6, 1.6); if (!(bump > 0)) bump = 1;
        L = (D * _DSLm[d].rgb + A * _DSLm[d + 1].rgb + La * _DSLm[d + 2].rgb + Rd * _DSLm[d + 3].rgb) * bump;
    }
    else L = _DSLm[d].rgb * Lm.z * lerp(.6, 1.2, N.y * .5 + .5) + _DSLm[d + 2].rgb * Lm.z;
    if (lampKind > 0) Glow.rgb *= lampKind == 3 ? read : saturate(_DSLm[d + lampKind].a); Emis = c * (1 - Metal) * L * AO; if (Glow.a > 0) Emis += Glow.rgb * Glow.a; else if (Glow.a < 0) Emis += a.rgb * Glow.rgb * -Glow.a;
    Smooth = dcalm(N, saturate(Smooth)); oAlb = c; oN = N;
    [branch] if (Lm.y > .5)
    {   // the sky's own reflection is switched off in here (Daylight): the shine comes from the room, scaled to the light of the corner it sits in
        float3 V = normalize(_WorldSpaceCameraPos - POS), R = reflect(-V, N), lo = d == 0 ? float3(-3, 2.22, -.33) : d == 4 ? float3(-6.6, .36, -1.2) : float3(4.83, 2.22, -1.2), hi = d == 0 ? float3(4.8, 3.9, .33) : d == 4 ? float3(1.9, 2.14, 1.2) : float3(6.88, 3.9, 1.2), eye = d == 0 ? float3(.9, 3.55, 0) : d == 4 ? float3(-1.2, 1.5, .05) : float3(5.45, 3.35, 0);
        if (all(l > lo - .1) && all(l < hi + .1)) { float3 q = clamp(l, lo + .01, hi - .01), t = (R > 0 ? hi - q : lo - q) / (abs(R) < 1e-4 ? 1e-4 : R); R = normalize(q + R * min(t.x, min(t.y, t.z)) - eye); }
        float pr = 1 - Smooth, NV = saturate(abs(dot(N, V))); float3 F0 = lerp(.04, c, Metal), E = droom(EvD, EvA, EvL, R, pr * (1.7 - .7 * pr) * 6.5, d), E0 = droom(EvD, EvA, EvL, N, 7, d); float fit = clamp(dlum(L) / max(dlum(E0), 1e-5), 0, 1.5);
        float4 k = pr * float4(-1, -.0275, -.572, .022) + float4(1, .0425, 1.04, -.04); float a4 = min(k.x * k.x, exp2(-9.28 * NV)) * k.x + k.y; float2 AB = float2(-1.04, 1.04) * a4 + k.zw; Emis += E * fit * (F0 * AB.x + AB.y) * AO;
    }
#endif
}

// ------------------------------------------------------------------ outside: walls, joinery, the bus body, street furniture
// Kind 0 thing, 1 wall, 2 brick, 3 roof. Wear: x stains and runs, y dirt at the foot, z how much it drinks, w metal. Smo: x..y range, z occlusion, w cut-out
void SurfOut_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV, float4 VC, UnityTexture2D Alb, UnityTexture2D Nor, UnityTexture2D Msk, float4 Tint, float Tile, float Tri, float NStr, float Kind, float4 Glow, float4 Wear, float4 Smo,
    out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .4; AO = 1; Emis = 0; Alp = 1;
#else
    float3 gN = normalize(NRM); float2 uv = UV.xy * Tile, f = abs(gN.x) > abs(gN.z) ? POS.zy : POS.xy; if (Tri > .5) { uv = (abs(gN.y) > .6 ? POS.xz : f) * Tile; TAN = abs(gN.y) > .6 ? float3(1, 0, 0) : abs(gN.x) > abs(gN.z) ? float3(0, 0, 1) : float3(1, 0, 0); BIT = abs(gN.y) > .6 ? float3(0, 0, 1) : float3(0, 1, 0); }
    float4 a = SAMPLE_TEXTURE2D(Alb.tex, REP, uv), m = SAMPLE_TEXTURE2D(Msk.tex, REP, uv); float3 n = dunpack(SAMPLE_TEXTURE2D(Nor.tex, REP, uv), NStr), N = normalize(n.x * TAN + n.y * BIT + n.z * gN), c = dtint(a.rgb, Tint) * VC.rgb;
    Metal = Wear.w; Smooth = lerp(Smo.x, Smo.y, m.a); AO = lerp(1, m.g, Smo.z) * VC.a; Alp = Smo.w > 0 ? step(Smo.w, a.a) : 1; Emis = 0; bool wall = Kind > .5 && Kind < 2.5; float up = saturate(gN.y), side = 1 - abs(gN.y), h = POS.y, big = dfbm(f * .16 + 3), mid = dfbm(f * .9 + 11), fine = dnoise(f * 17);
    if (Kind > .5) c *= lerp(.82, 1.14, big) * lerp(.92, 1.07, mid);
    [branch] if (wall)
    {   // Paris render: repairs that show, runs under every sill, black traffic dirt low down
        float mend = smoothstep(.61, .63, dfbm(f * .33 + 31)); c = lerp(c, c * float3(.88, .90, .93) + .015, mend * .45); float run = dnoise(float2(f.x * 2.1, f.y * .13 + big * 2)) * .6 + dnoise(float2(f.x * 7.3, f.y * .31)) * .4; run = smoothstep(.52, .84, run) * smoothstep(.3, .6, dnoise(f * float2(.35, .12) + 21)); c *= 1 - .45 * run * Wear.x;
    }
    float foot = smoothstep(wall ? 1.1 : .8, .0, h + (mid - .5) * .9) * Wear.y * side; c = lerp(c, c * float3(.42, .40, .37) + .004, foot * .85); Smooth = lerp(Smooth, .30, foot * .6);
    [branch] if (!wall && Wear.x > .01) { float road = smoothstep(.45, .8, dfbm(f * float2(.7, 2.6) + 4) * .7 + .55 * smoothstep(1.6, .2, h)) * Wear.x; c = lerp(c, float3(.050, .046, .040), road * .55 * (1 - Metal * .5)); Smooth = lerp(Smooth, .32, road * .8); }
    // rain: soaked on top, in runs down the sides, beads on paint
    float wet = _DSWeather.x, ws = wet * saturate(up * 1.4 + side * (.30 + .55 * smoothstep(.35, .75, dnoise(float2(f.x * 3.3, f.y * .22 + _DSWeather.z * .05 * _DSWeather.y))) + .3 * smoothstep(1.2, 0, h))); c *= 1 - .45 * ws * Wear.z * (1 - Metal); Smooth = lerp(Smooth, max(Smooth, lerp(.90, .70, Wear.z)), ws * (.85 - .35 * Wear.z * side)); N = normalize(lerp(N, gN, ws * up * .35));
    [branch] if (Kind < .5 && Wear.z < .3 && wet > .3) { float2 g = f * float2(95, 70); float bead = smoothstep(.70, .82, dnoise(g + float2(0, _DSWeather.z * .2 * _DSWeather.y * dnoise(floor(g.xx * .3))))) * wet; N = normalize(N + bead * (float3(dhash(floor(g)), .4, dhash(floor(g) + 7)) - .5) * .35); }
    if (Glow.a > 0) Emis += Glow.rgb * Glow.a; else if (Glow.a < 0) Emis += a.rgb * Glow.rgb * -Glow.a;
    Smooth = dcalm(N, saturate(Smooth)); oAlb = c; oN = N;
#endif
}

// ------------------------------------------------------------------ windows with a real room behind every pane
// Room: x share of windows lit at night, y depth, z 1 shop, w seed
void SurfPane_float(float3 POS, float3 NRM, float4 UV, float4 VC, float4 Tint, float4 Room, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .9; AO = 1; Emis = 0; Alp = 1;
#else
    // vertex colour: r, g a number of its own for each window; uv: metres from the middle of its sill
    float3 gN = normalize(NRM), V = -normalize(POS - _WorldSpaceCameraPos), T = normalize(cross(float3(0, 1, 0), gN)); float id = frac(VC.r * 7.31 + VC.g * 3.17 + Room.w), id2 = frac(id * 17.31), id3 = frac(id * 91.7); bool shop = Room.z > .5; float2 p = UV.xy; float3 d = float3(dot(-V, T), -V.y, max(dot(-V, -gN), .02));
    float3 size = shop ? float3(4.6, 3.1, Room.y) : float3(3.4, 2.75, Room.y), q = float3(p.x + (shop ? 0 : (id2 - .5) * 1.2), p.y + (shop ? .5 : .55), 0); float dx = abs(d.x) < 1e-4 ? 1e-4 : d.x, dy = abs(d.y) < 1e-4 ? 1e-4 : d.y, tx = ((dx > 0 ? size.x * .5 : -size.x * .5) - q.x) / dx, ty = ((dy > 0 ? size.y : 0) - q.y) / dy, tz = size.z / d.z, t = min(tx, min(ty, tz)); float3 r = q + d * t;
    float3 c = lerp(float3(.40, .36, .29), id2 < .5 ? float3(.30, .33, .30) : float3(.40, .30, .24), id3), face = float3(0, 0, -1);
    if (t == ty) { c = dy > 0 ? float3(.55, .53, .50) : float3(.16, .10, .06) * (.7 + .5 * dnoise(float2(r.x * 9, r.z * 1.2))); face = float3(0, dy > 0 ? -1 : 1, 0); }
    else if (t == tx) { c *= .85; face = float3(dx > 0 ? -1 : 1, 0, 0); }
    else { float2 k = float2(r.x - (id3 - .5) * 1.6, r.y); if (abs(k.x) < .45 && k.y < 2.05) c = float3(.12, .08, .05); if (abs(k.x + 1.15) < .32 && abs(k.y - 1.65) < .25) c = float3(.08, .10, .09) + .15 * dnoise(k * 7); if (k.y < 1.0 && abs(k.x - 1.1) < .5) c = float3(.09, .06, .04); }
    // people come home, eat, go to bed: each window has its own evening
    float hour = _DSNight.y < 12 ? _DSNight.y + 24 : _DSNight.y, bed = 22.2 + id2 * 3.6, home = 17.2 + id3 * 3.0, on = step(1 - Room.x, frac(id * 7.77)) * smoothstep(home, home + .02, hour) * smoothstep(bed + .02, bed, hour) * saturate(_DSNight.x * 1.6); if (shop) on = Room.x; float3 lamp = id2 > .86 && !shop ? float3(.42, .60, 1) : lerp(float3(1, .62, .32), float3(1, .80, .56), id3);
    float3 Lp = float3(0, size.y - .45, size.z * .55), l = Lp - r; float fall = saturate(dot(normalize(l), face) * .7 + .3) / (1 + dot(l, l) * .32), bulb = smoothstep(.16, .09, length(q + d * max(0, dot(Lp - q, d) / dot(d, d)) - Lp)); float day = 1 - _DSNight.x;
    float3 inside = c * lamp * on * fall * (shop ? 170 : 120) + lamp * on * bulb * 420 + c * float3(.85, .95, 1) * day * 150 / (1 + r.z * .9);
    // net curtains, drawn by some
    [branch] if (!shop) { float folds = .55 + .45 * sin(p.x * 46 + sin(p.x * 13) * 2), net = step(.35, id3) * (step(abs(abs(p.x) - .42), lerp(.20, .45, frac(id * 5.3)))), thick = step(.72, frac(id * 3.7)); inside = lerp(inside, (lerp(.55, .22, thick) * lamp * on * 34 + float3(.75, .8, .85) * day * 420) * folds, net * lerp(.72, .96, thick)); }
    float dirt = smoothstep(.35, .9, dfbm(POS.xy * 1.7 + POS.z * 1.7) * .8 + .35 * smoothstep(.5, 0, p.y)); oN = normalize(gN + (float3(dnoise(POS.xz * 1.3 + POS.y * 1.1), dnoise(POS.zy * 1.7), dnoise(POS.xy * 1.5)) - .5) * .035); Smooth = lerp(.965, .82, dirt * .7); oAlb = lerp(.004, .03, dirt); AO = 1; Metal = 0; Emis = inside * lerp(1, .6, dirt) * Tint.rgb; Alp = 1;
    float bead = _DSWeather.x * smoothstep(.72, .80, dnoise(float2(p.x * 42, p.y * 30 - _DSWeather.z * .3 * _DSWeather.y * dnoise(floor(p.xx * 42))))); oN = normalize(oN + bead * (float3(dhash(floor(p * 40)), .4, dhash(floor(p * 41))) - .5) * .5);
#endif
}

// ------------------------------------------------------------------ the ground. vertex colour: r where water stands, g dirt, b wear, a occlusion. uv in metres
// Kind 0 asphalt, 1 setts, 2 slabs and granite, 5 road paint
void SurfRoad_float(float3 POS, float3 NRM, float4 UV, float4 VC, UnityTexture2D Alb, UnityTexture2D Nor, UnityTexture2D Msk, float4 Tint, float Tile, float Kind, float NStr, float4 Smo,
    out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
#if DS_PREVIEW
    oAlb = Tint.rgb; oN = NRM; Metal = 0; Smooth = .4; AO = 1; Emis = 0; Alp = 1;
#else
    float3 gN = normalize(NRM); bool upright = gN.y < .5; float2 P = POS.xz, uv = (upright ? UV.xy : P) * Tile; float4 a = SAMPLE_TEXTURE2D(Alb.tex, REP, uv), m = SAMPLE_TEXTURE2D(Msk.tex, REP, uv); float3 n = dunpack(SAMPLE_TEXTURE2D(Nor.tex, REP, uv), NStr); float dist = length(POS - _WorldSpaceCameraPos), big = dfbm(P * .11 + 3), mid = dfbm(P * .8 + 5), fine = dnoise(P * 23);
    [branch] if (Kind < .5) { float k = smoothstep(.36, .64, dfbm(P * .23 + 9)); float2 v = float2(uv.x * .8 - uv.y * .6, uv.x * .6 + uv.y * .8) * .73 + .37; float4 a2 = SAMPLE_TEXTURE2D(Alb.tex, REP, v), m2 = SAMPLE_TEXTURE2D(Msk.tex, REP, v); float3 n2 = dunpack(SAMPLE_TEXTURE2D(Nor.tex, REP, v), NStr); n2.xy = float2(n2.x * .8 + n2.y * .6, -n2.x * .6 + n2.y * .8); a = lerp(a, a2, k); m = lerp(m, m2, k); n = normalize(lerp(n, n2, k)); }
    float hgt = m.b; float3 c = dtint(a.rgb, Tint); Smooth = lerp(Smo.x, Smo.y, m.a); AO = lerp(1, m.g, Smo.z) * VC.a; Metal = 0; Emis = 0; Alp = 1; c *= lerp(.82, 1.16, big) * lerp(.90, 1.08, mid);
    [branch] if (Kind < .5 && !upright)
    {   // cracks, tar poured into some, a trench that was filled with a different asphalt
        float cr = abs(dfbm(P * .37 + dfbm(P * 1.3) * .5) - .5), crack = smoothstep(.007, .002, cr) * smoothstep(.45, .62, dnoise(P * .09 + 2)); c *= 1 - .7 * crack; AO *= 1 - .5 * crack; hgt -= crack * .5; float tar = smoothstep(.016, .012, abs(dfbm(P * .19 + 40) - .5)) * smoothstep(.55, .6, dnoise(P * .05 + 11)); c = lerp(c, .014, tar * .8); Smooth = lerp(Smooth, .55, tar);
        float2 b1 = float2(frac(P.x / 23 + .3) * 23, P.y + 6.6), b2 = float2(frac(P.x / 31 + .62) * 31 - 6, P.y + 3.4); float patch1 = step(abs(b1.x - 9), 5.6) * step(abs(b1.y), .42), patch2 = step(abs(b2.x - 5), 1.1) * step(abs(b2.y), .75); c = lerp(c, c * .62, max(patch1, patch2) * .8); hgt = lerp(hgt, hgt * .7 + .25, max(patch1, patch2));
    }
    float d = saturate(VC.g * 1.15 + (mid - .5) * .5), sil = saturate(d * 1.3 - hgt * .75); c = lerp(c, lerp(float3(.050, .043, .035), float3(.085, .075, .060), fine), sil * .68); Smooth = lerp(Smooth, .25, sil * .6); // chewing gum on the pavement
    [branch] if (Kind > 1.5 && Kind < 2.5 && !upright) { float2 g = P * 2.1, gi = floor(g), gf = frac(g) - .5 - (float2(dhash(gi), dhash(gi + 9)) - .5) * .7; float gum = smoothstep(.034, .026, length(gf) * (.8 + .5 * dhash(gi + 4))) * step(.72, dhash(gi + 2)); c = lerp(c, .055, gum * .75); }
    if (Kind > 4.5) { Alp = step(.5, a.a * .55 + (dfbm(P * 1.9) - .5) * .9 + .22); c = float3(.50, .49, .45) * lerp(.5, 1, mid) * (1 - .6 * d); }
    float wet = _DSWeather.x, soak = saturate(wet * 1.25 - .10 * hgt), level = VC.r * 1.30 * smoothstep(.25, 1, wet) + (big - .5) * .12 * wet, pool = smoothstep(.0, .13, level - hgt * .42 - .22) * (upright ? 0 : 1);
    c *= lerp(1, .50, soak); Smooth = lerp(Smooth, lerp(.58, .78, saturate(1 - hgt * .7 + VC.r * .5)), soak); c = lerp(c, c * .42 + float3(.0035, .0032, .0028), pool); Smooth = lerp(Smooth, .975, pool); AO = lerp(AO, 1, pool); float3 s = normalize(lerp(n, float3(0, 0, 1), saturate(pool * 1.05))); s.xy *= lerp(1, .8, soak);
    [branch] if (_DSWeather.y > .02 && dist < 30 && !upright) s.xy += drings(P, _DSWeather.y) * saturate(1.4 - dist / 22) * lerp(.10, .34, pool); s.xy += (float2(dnoise(P * 2.7 + _DSWeather.z * .5), dnoise(P * 2.7 + 9 - _DSWeather.z * .5)) - .5) * .014 * pool;
    float3 T = upright ? normalize(cross(float3(0, 1, 0), gN)) : float3(1, 0, 0), Bt = upright ? float3(0, 1, 0) : float3(0, 0, 1), N = normalize(s.x * T + s.y * Bt + max(s.z, .05) * gN); Smooth = dcalm(N, saturate(Smooth)); oAlb = c; oN = N;
#endif
}
#endif
