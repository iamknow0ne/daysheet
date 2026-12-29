// Made by Tools/shaders.py from Assets/DS/Art/Cast/Shaders/Cast.hlsl. Do not edit.
#ifndef DS_CAST
#define DS_CAST
// Surfaces of the people. UV0: sheet uv. UV1: point on the canonical body (metres), openness to the light. UV2: garment slice, weave, weave scale, colour slot. Colour: see each part.
// The person's own numbers come in as material properties, set by Wardrobe.cs.

float dsHash(float2 p) { return frac(sin(dot(p, float2(127.1, 311.7))) * 43758.5453); }
float dsNoise(float3 p)
{
    float3 i = floor(p), f = frac(p); f = f * f * (3 - 2 * f); float2 o = float2(0, 1);
    #define DSH(x) frac(sin(dot(i + x, float3(127.1, 311.7, 74.7))) * 43758.5453)
    return lerp(lerp(lerp(DSH(o.xxx), DSH(o.yxx), f.x), lerp(DSH(o.xyx), DSH(o.yyx), f.x), f.y), lerp(lerp(DSH(o.xxy), DSH(o.yxy), f.x), lerp(DSH(o.xyy), DSH(o.yyy), f.x), f.y), f.z);
}
#ifndef SHADERGRAPH_PREVIEW
// A different grain every frame; the frame blending turns it into soft edges.
float dsGrain(float3 POS)
{
    float4 h = TransformWorldToHClip(GetCameraRelativePositionWS(POS)); float2 sp = floor((h.xy / h.w * .5 + .5) * _ScreenSize.xy);
    return frac(52.9829189 * frac(dot(sp + _TaaFrameInfo.z * 5.588238, float2(.06711056, .00583715))));
}
#endif

// Tone: skin colour, redness. Sheet: photograph a, b, how much b, freckles. Hair: colour, stubble on the scalp. Beard: colour, stubble. Life: tired, flushed, hairline lifted (m), ink. Sweat: wet, lips, seed, age lines.
void DSSkin_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE,
    UnityTexture2DArray HeadA, UnityTexture2DArray HeadN, UnityTexture2DArray BodyA, UnityTexture2DArray BodyN, UnityTexture2D Region0, UnityTexture2D Region1, UnityTexture2D Pore, UnityTexture2D Stubble, UnityTexture2D Ink,
    float4 Tone, float4 Sheet, float4 Hair, float4 Beard, float4 Life, float4 Sweat, out float3 oAlb, out float3 oN, out float Smooth, out float AO, out float Metal, out float Sss)
{
    oAlb = .5; oN = NRM; Smooth = .4; AO = 1; Metal = 0; Sss = 1;
#ifndef SHADERGRAPH_PREVIEW
    float2 uv = UV0.xy, dx = ddx(uv), dy = ddy(uv); bool head = uv.x > .632 && uv.y > .135 && uv.y < .829; float3 r = UV1.xyz; float3 seed = Sweat.z * float3(3.1, 7.7, 5.3);
    float4 a, n; float3 reg = float3(0, 0, 0); float scalp = -1; float4 zone = 0;
    if (head)
    {
        float2 k = 1 / float2(.37, .70), h = (uv - float2(.63, .13)) * k, hx = dx * k, hy = dy * k;
        a = lerp(SAMPLE_TEXTURE2D_ARRAY_GRAD(HeadA.tex, HeadA.samplerstate, h, Sheet.x, hx, hy), SAMPLE_TEXTURE2D_ARRAY_GRAD(HeadA.tex, HeadA.samplerstate, h, Sheet.y, hx, hy), Sheet.z);
        n = lerp(SAMPLE_TEXTURE2D_ARRAY_GRAD(HeadN.tex, HeadN.samplerstate, h, Sheet.x, hx, hy), SAMPLE_TEXTURE2D_ARRAY_GRAD(HeadN.tex, HeadN.samplerstate, h, Sheet.y, hx, hy), saturate(Sheet.z + Sweat.w * .5));
        float4 r0 = SAMPLE_TEXTURE2D_GRAD(Region0.tex, Region0.samplerstate, h, hx, hy); zone = SAMPLE_TEXTURE2D_GRAD(Region1.tex, Region1.samplerstate, h, hx, hy); bool face = r.y > .575 && abs(r.x) < .11; if (!face) { r0 = float4(0, 0, 0, .4); zone = 0; } r0.a = (r0.a - .4) / .6; scalp = (r0.r - .5) * .08; reg = r0.gba;
    }
    else
    {
        a = lerp(SAMPLE_TEXTURE2D_ARRAY_GRAD(BodyA.tex, BodyA.samplerstate, uv, Sheet.x, dx, dy), SAMPLE_TEXTURE2D_ARRAY_GRAD(BodyA.tex, BodyA.samplerstate, uv, Sheet.y, dx, dy), Sheet.z);
        n = SAMPLE_TEXTURE2D_ARRAY_GRAD(BodyN.tex, BodyN.samplerstate, uv, Sheet.x, dx, dy);
    }
    float4 p = SAMPLE_TEXTURE2D(Pore.tex, Pore.samplerstate, uv * 47), p2 = SAMPLE_TEXTURE2D(Pore.tex, Pore.samplerstate, uv.yx * 19 + .37); float3 st = SAMPLE_TEXTURE2D(Stubble.tex, Stubble.samplerstate, uv * 45).rgb;
    float big = dsNoise(r * 34 + seed), mid = dsNoise(r * 110 + seed.zxy);

    // colour: the photograph says how this spot differs from the person's own tone
    float dark = saturate(1 - Tone.g * 3.2); float3 rel = a.rgb * 4; float beard = reg.x * Beard.a, lips = reg.y;
    float hairy = smoothstep(-.003, .007, scalp - Life.z * smoothstep(.0, .02, abs(r.x) * .4 + .008) + (mid - .5) * .004); if (Hair.a < .02) rel = lerp(rel, lerp(1, rel, .45), hairy);   // a shaved head shows skin, not the shadow of hair
    float3 alb = Tone.rgb * rel; alb *= 1 + (big - .5) * .10 + (mid - .5) * .07; alb = lerp(alb, alb * lerp(float3(1.0, .86, .84), 1, big), .35 * (1 - dark));
    float red = saturate(zone.x * (Tone.a + Life.y * 1.3) + Life.y * .25); alb *= lerp(1, lerp(float3(1.10, .74, .72), float3(1.02, .88, .88), dark), red);
    alb *= lerp(1, float3(.72, .60, .66), saturate(zone.y * (Life.x * .75 + .12)));                               // under the eyes
    alb = lerp(alb, alb * lerp(float3(1.02, .74, .74), float3(.96, .80, .82), dark), lips * Sweat.y);
    float fr = smoothstep(.62, .80, dsNoise(r * 420 + seed)) * smoothstep(.35, .75, dsNoise(r * 60)) * Sheet.w; alb = lerp(alb, alb * float3(.70, .50, .36), fr * .75 * (head ? saturate(zone.z * 2.2 - .7) : .6));
    alb *= lerp(1, p.b * 2 * lerp(1, .5 + p2.b, .5) * .80, .30);

    // hairs just under or just out of the skin
    float bs = saturate(beard * (.30 + .75 * st.r) * (.72 + .5 * mid)), hs = hairy * Hair.a * saturate(.52 + .6 * st.g) * (.82 + .3 * mid); alb = lerp(alb, Beard.rgb * .8 + alb * .14, bs); alb = lerp(alb, Hair.rgb * .7 + alb * .10, hs);
    // drawn on for good: arms and throat
    if (Life.w > .01)
    {
        float2 q = head ? float2(atan2(r.x, r.z - .02) * .28 + .5, (r.y - .52) * 5) : float2(uv.x * 5.0, uv.y * 5.0); float ink = 1 - SAMPLE_TEXTURE2D(Ink.tex, Ink.samplerstate, q).r;
        float where = head ? smoothstep(.665, .640, r.y) * smoothstep(-.04, .0, r.z + abs(r.x) * .5) : 1; alb = lerp(alb, alb * float3(.16, .18, .21) + float3(.004, .007, .010), saturate(ink * where * Life.w) * .86);
    }

    // relief and shine
    float deepIn = saturate((n.b - .16) * 3.4); float2 nx = clamp(n.xy * 2 - 1, -.42, .42) * deepIn * (.75 + .55 * Sweat.w) + (p.xy * 2 - 1) * lerp(.55, .30, lips) + (p2.xy * 2 - 1) * .22; nx.x *= 1; float gloss = .40 + (n.b - .5) * .30 + (p.a - .5) * .45 + reg.z * .13 + lips * .10 + (big - .5) * .10 + (n.a - .5) * .25 - bs * .10 - .03 * zone.y;
    gloss = lerp(gloss, .80, Sweat.x * saturate(.35 + reg.z + big * .6)); Smooth = clamp(gloss * lerp(.45, 1, deepIn), .10, .88);
    float3 N = normalize(NRM), T = normalize(TAN), B = normalize(BIT); oN = normalize(N + T * nx.x + B * nx.y);
    AO = saturate(UV1.w * lerp(1, saturate(n.b * 1.6 + .12), .7)); oAlb = saturate(alb); Sss = 1 - .5 * max(bs, hs);
#endif
}

// Style.w: 1 lashes, .25 modelled hair (a closed shape with a picture of strands on it), 0 loose cards.
// Colour of a card: r along the hair, g a number of its own, b how deep it lies in the rest. Hue: root colour, grey. Tip: colour, where it starts. Style: gloss, spread of tone, softness of the root, 1 = lashes.
void DSHair_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE, UnityTexture2D Cards, float4 Hue, float4 Tip, float4 Style,
    out float3 oAlb, out float3 oN, out float AO, out float3 Dir, out float3 Trans, out float Rim, out float Smooth, out float3 Tint, out float Shift, out float Smooth2, out float3 Tint2, out float Shift2, out float Alp, out float Cut)
{
    oAlb = .1; oN = NRM; AO = 1; Dir = TAN; Trans = .1; Rim = .1; Smooth = .5; Tint = .5; Shift = .1; Smooth2 = .3; Tint2 = .5; Shift2 = -.1; Alp = 1; Cut = .5;
#ifndef SHADERGRAPH_PREVIEW
    float4 c = SAMPLE_TEXTURE2D(Cards.tex, Cards.samplerstate, UV0.xy); float along = VC.r, id = VC.g, deep = VC.b; bool lash = Style.w > .5, full = Style.w > .1 && !lash;
    float al = c.a; if (!lash) al *= smoothstep(-.01, .05 + Style.z, along); float w = max(fwidth(UV0.x) * 2048 / 8, 1); al = saturate(al * lerp(1, 1.5, saturate(w * .25)));   // far away the gaps close instead of thinning out
#if defined(SHADERPASS) && defined(SHADERPASS_SHADOWS) && (SHADERPASS == SHADERPASS_SHADOWS)
    Cut = .42;
#else
    Cut = full ? lerp(.34, .58, dsGrain(POS)) : lerp(.10, .72, dsGrain(POS));
#endif
    Alp = al; float one = full ? saturate(id * .8 + c.r * .2) : saturate(frac(id * 17.31 + c.r * .35)); float3 col = lerp(Hue.rgb, Tip.rgb, smoothstep(Tip.a, 1, along + (id - .5) * .3)); float grey = full ? saturate(Hue.a * 1.5 * smoothstep(.55 - Hue.a * .5, .80 - Hue.a * .3, c.r)) : step(1 - Hue.a, frac(id * 7.77 + floor(UV0.x * 90) * .37)); col = lerp(col, dot(col, .33) * .25 + float3(.40, .39, .37), grey);
    float tone = lerp(1, lerp(.62, 1.42, c.r) * lerp(.78, 1.24, one), Style.y); col *= tone * lerp(.45, 1.05, c.g); if (lash) col = Hue.rgb * .5;
    float open = saturate(deep); AO = lerp(.22, 1, open * open) * lerp(.7, 1, saturate(along * 3)); oAlb = saturate(col * lerp(.55, 1, open));
    oN = normalize(FACE ? NRM : lerp(-NRM, NRM, .75)); Dir = normalize(TAN + BIT * (c.r - .5) * .35); Smooth = clamp(Style.x + (c.r - .5) * .14 + (one - .5) * .10, .1, .85); Smooth2 = Smooth * .72; float3 sheen = saturate(col * 3.2 / max(max(col.r, col.g), .02) * .33); Tint = lerp(.55, sheen, .35) * open; Tint2 = sheen * .75 * open; Shift = .09 + (one - .5) * .09; Shift2 = -.13 + (c.r - .5) * .10;
    Trans = saturate(col * 1.4) * .45 * open; Rim = .12 * open; if (lash) { Alp *= UV1.y < .7425 ? .22 : .80; Smooth = .25; Smooth2 = .2; Tint = .1; Tint2 = .05; AO = 1; }
#endif
}

// ColA-D: colour of the four slots, roughness of the cloth. Wear: washed out, dust, wet, print on the chest. Colour: r seams and rims, g folds, b worn edges, a cover.
void DSCloth_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE, UnityTexture2DArray WearN, UnityTexture2DArray Weave, UnityTexture2D Print,
    float4 ColA, float4 ColB, float4 ColC, float4 ColD, float4 Wear, out float3 oAlb, out float3 oN, out float3 Spec, out float Smooth, out float AO, out float Alp, out float Cut)
{
    oAlb = .05; oN = NRM; Spec = .04; Smooth = .2; AO = 1; Alp = 1; Cut = .4;
#ifndef SHADERGRAPH_PREVIEW
    int slot = (int)(UV2.w + .5); float4 col = slot == 0 ? ColA : slot == 1 ? ColB : slot == 2 ? ColC : ColD; float3 r = UV1.xyz; float4 w = SAMPLE_TEXTURE2D_ARRAY(Weave.tex, Weave.samplerstate, UV0.xy * UV2.z, UV2.y);
    float4 g = float4(.5, .5, .5, 1); if (UV2.x > -.5) g = SAMPLE_TEXTURE2D_ARRAY(WearN.tex, WearN.samplerstate, UV0.xy, UV2.x);   // the garment's own folds and seams
    float big = dsNoise(r * 9 + slot * 3.1), mid = dsNoise(r * 38 + slot); float3 alb = col.rgb * lerp(1, g.b * 2, .8); float fold = VC.g, seam = VC.r;
    alb *= 1 + (big - .5) * .22; alb *= lerp(1, w.b * 2, .75); float worn = saturate(Wear.x * (VC.b * .8 + smoothstep(.55, .8, mid * .6 + big * .4) * .35)); alb = lerp(alb, alb * 1.9 + .012, worn); alb *= 1 - .28 * seam;
    if (Wear.w > .01 && slot == 0 && dot(NRM, NRM) > 0 && r.z > .02)   // the band's shirt, or somebody else's
    { float2 q = float2(.5 - r.x / .27, (r.y - .335) / .27 + .5); if (all(q > 0) && all(q < 1)) { float4 t = SAMPLE_TEXTURE2D(Print.tex, Print.samplerstate, q); float crack = smoothstep(.20, .42, w.b + (mid - .5) * .4); alb = lerp(alb, t.rgb * .62, t.a * Wear.w * lerp(.65, 1, crack)); } }
    float dust = saturate(Wear.y * (smoothstep(.62, .85, big * .5 + mid * .55) + .6 * smoothstep(.45, .0, r.y + .82))); alb = lerp(alb, float3(.20, .185, .165), dust * .35);
    float lint = smoothstep(.985, 1, dsHash(floor(UV0.xy * UV2.z * 90))); alb += lint * .05 * Wear.y; alb *= 1 - .45 * Wear.z;
    float2 nx = (w.xy * 2 - 1) * .9 + (g.xy * 2 - 1) * .9; float3 N = normalize(NRM), T = normalize(TAN), B = normalize(BIT); if (!FACE) N = -N; float nb = (mid - .5) * .10; oN = normalize(N + T * (nx.x + nb) + B * (nx.y - nb));
    Smooth = clamp(1 - col.a + (w.a - .5) * .35 + Wear.z * .35 - dust * .1, .04, .75); Spec = lerp(.035, .075, saturate(dot(alb, 1))) ; AO = saturate(UV1.w * (1 - .35 * fold) * (FACE ? 1 : .55)); oAlb = saturate(alb); Alp = 1;
#endif
}

// Hard things: rubber, leather, metal, plastic, glass, teeth, paper. Slot colours: rgb, a = smoothness; above 1: metal. Wear.x > .5: the texture gives the colour.
void DSSolid_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE, UnityTexture2D Tex, UnityTexture2DArray WearN, UnityTexture2DArray Weave, float4 ColA, float4 ColB, float4 ColC, float4 ColD, float4 Wear,
    out float3 oAlb, out float3 oN, out float Smooth, out float AO, out float Metal, out float3 Emis, out float Alp, out float Cut)
{
    oAlb = .2; oN = NRM; Smooth = .4; AO = 1; Metal = 0; Emis = 0; Alp = 1; Cut = .4;
#ifndef SHADERGRAPH_PREVIEW
    int slot = (int)(UV2.w + .5); float4 col = slot == 0 ? ColA : slot == 1 ? ColB : slot == 2 ? ColC : ColD; float3 r = UV1.xyz; float3 alb = col.rgb; float big = dsNoise(r * 30), mid = dsNoise(r * 160); float2 nx = 0; Metal = col.a > 1 ? 1 : 0; Smooth = frac(col.a * .9999);
    if (Wear.x > .5) { float4 t = SAMPLE_TEXTURE2D(Tex.tex, Tex.samplerstate, UV0.xy); alb = t.rgb * col.rgb; Alp = t.a; }
    else if (UV2.z > 1.5) { float4 w = SAMPLE_TEXTURE2D_ARRAY(Weave.tex, Weave.samplerstate, UV0.xy * UV2.z, UV2.y); nx = (w.xy * 2 - 1) * .6; alb *= lerp(1, w.b * 2, .5); Smooth += (w.a - .5) * .3; if (UV2.x > -.5) { float4 g = SAMPLE_TEXTURE2D_ARRAY(WearN.tex, WearN.samplerstate, UV0.xy, UV2.x); nx += (g.xy * 2 - 1) * .9; alb *= g.b * 2; } }
    if (UV2.x > -.5) Alp = SAMPLE_TEXTURE2D_ARRAY(WearN.tex, WearN.samplerstate, UV0.xy, UV2.x).a;   // the glass of spectacles is left out
    alb *= 1 + (big - .5) * .15; Smooth = clamp(Smooth + (mid - .5) * .10 - VC.b * .15, .03, .97); alb = lerp(alb, alb * 1.5 + .02, VC.b * Wear.y); float3 N = normalize(NRM); if (!FACE) N = -N; oN = normalize(N + normalize(TAN) * nx.x + normalize(BIT) * nx.y); AO = UV1.w; oAlb = saturate(alb);
#endif
}

// The eyeball: iris on a flat disc behind a clear bulge, seen bent through it. UV1: point on the ball (one unit wide, iris at z = 0). UV2: normal of the ball. Gaze: pupil 0..1, wetness.
void DSEye_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE, UnityTexture2D Iris, UnityTexture2D White, float4 Gaze, out float3 oAlb, out float3 oN, out float Smooth, out float AO, out float Metal)
{
    oAlb = .5; oN = NRM; Smooth = .8; AO = 1; Metal = 0;
#ifndef SHADERGRAPH_PREVIEW
    float3 p = UV1.xyz, n = normalize(UV2.xyz); float3 V = normalize(TransformWorldToObjectDir(GetWorldSpaceNormalizeViewDir(GetCameraRelativePositionWS(POS)))); float r = length(p.xy); const float R = .22;
    float3 d = refract(-V, n, 1 / 1.336); float t = -(p.z + .03) / min(d.z, -.12); float2 q = p.xy + d.xy * t; float a = length(q) / R, pupil = Gaze.x; float2 dir = q / max(length(q), 1e-4); float k = .31 + saturate((a - pupil) / (1 - pupil)) * .69;
    float3 ir = SAMPLE_TEXTURE2D(Iris.tex, Iris.samplerstate, dir * k * .5 + .5).rgb * 1.25; ir *= smoothstep(pupil - .03, pupil + .06, a) * (1 - .88 * smoothstep(.78, 1.0, a)); ir = max(ir, .002);
    float3 wh = SAMPLE_TEXTURE2D(White.tex, White.samplerstate, UV0.xy).rgb * 1.15; oAlb = lerp(ir, wh, smoothstep(.200, .240, r));
    AO = saturate(1 - .62 * smoothstep(.08, .34, p.y) - .30 * smoothstep(.16, .38, -p.y) - .35 * smoothstep(.24, .44, abs(p.x))); oAlb *= lerp(.35, 1, AO); Smooth = lerp(.93, .80, smoothstep(.20, .25, r)); oN = NRM;
#endif
}

// ---------- the crowd ----------
// Bones: every fan's skinning matrices, 7 movements of 60 frames each: 0 standing 1 nodding 2 bouncing 3 jumping 4 hands up 5 clapping 6 filming. UV1: two bones, their weights. UV2.x: which fan.
float4 _DSCrowd;   // energy, beat, time, applause
#define DS_BONES 59
#define DS_FRAMES 60
float3x4 dsBone(UnityTexture2D B, int b, int row) { return float3x4(LOAD_TEXTURE2D_LOD(B.tex, int2(b * 3, row), 0), LOAD_TEXTURE2D_LOD(B.tex, int2(b * 3 + 1, row), 0), LOAD_TEXTURE2D_LOD(B.tex, int2(b * 3 + 2, row), 0)); }
float3x4 dsPose(UnityTexture2D B, float4 u, int fan, int clip, float t)
{
    float f = frac(t) * DS_FRAMES; int a = (int)f, b = (a + 1) % DS_FRAMES, r = (fan * 7 + clip) * DS_FRAMES; float k = f - a; int x = (int)(u.x + .5), y = (int)(u.y + .5);
    return (dsBone(B, x, r + a) * u.z + dsBone(B, y, r + a) * u.w) * (1 - k) + (dsBone(B, x, r + b) * u.z + dsBone(B, y, r + b) * u.w) * k;
}
void DSCrowdV_float(float3 P, float3 N, float3 T, float4 UV1, float4 UV2, float4 UV3, float Time, UnityTexture2D Bones, out float3 oP, out float3 oN, out float3 oT)
{
    oP = P; oN = N; oT = T;
#ifndef SHADERGRAPH_PREVIEW
    float3 at = GetAbsolutePositionWS(TransformObjectToWorld(float3(0, 0, 0))); float h = frac(at.x * 1.37 + at.z * 2.11 + 40), g = frac(at.x * 3.7 - at.z * 2.9 + 40); int fan = (int)(UV2.x + .5);
    float e = saturate(_DSCrowd.x * 1.15 + (h - .5) * .45 * saturate(_DSCrowd.x * 3)); float u = e < .12 ? 0 : e < .42 ? smoothstep(.12, .24, e) : e < .68 ? 1 + smoothstep(.42, .52, e) : 2 + smoothstep(.68, .78, e); int a = (int)min(u, 2), b = a + 1; float k = u - a; int top = g < .62 ? 3 : g < .90 ? 4 : 2; if (b == 3) b = top; if (g > .93 && a >= 1) { a = b = 6; }
    float beat = _DSCrowd.y / 8 + (h - .5) * .018, slow = _DSCrowd.z / 5.2 + h; float ta = a == 0 ? slow : beat, tb = beat; float3x4 M = dsPose(Bones, UV1, fan, a, ta); if (k > .01) M = M * (1 - k) + dsPose(Bones, UV1, fan, b, tb) * k; float cl = saturate(_DSCrowd.w * 1.6 - h * .6); if (cl > .01) M = M * (1 - cl) + dsPose(Bones, UV1, fan, 5, _DSCrowd.z * (.23 + .05 * g) + h) * cl;
    oP = mul(M, float4(P, 1)); oN = normalize(mul((float3x3)M, N)); oT = normalize(mul((float3x3)M, T));
    // The stage is above them and the moves were recorded looking ahead: heads go back a little, everybody by a different amount.
    int bx = (int)(UV1.x + .5), by = (int)(UV1.y + .5); float hw = (bx >= 5 && bx <= 8 ? UV1.z : bx == 4 ? UV1.z * .45 : 0) + (by >= 5 && by <= 8 ? UV1.w : by == 4 ? UV1.w * .45 : 0);
    if (hw > .01) { float3 pv = mul(M, float4(0, 1.5, -.01, 1)); float sn, cs; sincos(-(.24 + .20 * g) * hw, sn, cs); float3 q = oP - pv; oP = pv + float3(q.x, q.y * cs - q.z * sn, q.y * sn + q.z * cs); oN = float3(oN.x, oN.y * cs - oN.z * sn, oN.y * sn + oN.z * cs); oT = float3(oT.x, oT.y * cs - oT.z * sn, oT.y * sn + oT.z * cs); }
#endif
}
// UV0: uv, kind (0 skin of the head, 1 other skin, 2 cloth, 3 hair, 4 eye), photograph. Colour: tone, openness.
void DSCrowd_float(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV0, float4 UV1, float4 UV2, float4 VC, bool FACE, UnityTexture2DArray HeadA, UnityTexture2D Cards, UnityTexture2D Bones, out float3 oAlb, out float3 oN, out float Smooth, out float AO, out float Metal, out float Alp, out float Cut)
{
    oAlb = VC.rgb; oN = NRM;      /* thinned meshes have a few leaves the wrong way round: turned normals made black patches on faces */ Smooth = .3; AO = VC.a; Metal = 0; Alp = 1; Cut = .35;
#ifndef SHADERGRAPH_PREVIEW
    int kind = (int)(UV0.z + .5); float3 c = VC.rgb * VC.rgb; if (kind == 0) { float3 r = SAMPLE_TEXTURE2D_ARRAY(HeadA.tex, HeadA.samplerstate, (UV0.xy - float2(.63, .13)) / float2(.37, .70), UV0.w).rgb; c *= r * 4; Smooth = .42; float3 at = GetAbsolutePositionWS(TransformObjectToWorld(float3(0, 0, 0))); c *= .72 + .5 * frac(at.x * 4.3 + at.z * 6.1 + 40); } else if (kind == 1) Smooth = .4;
    else if (kind == 2) { float3 at = GetAbsolutePositionWS(TransformObjectToWorld(float3(0, 0, 0))); float g = frac(at.x * 5.3 + at.z * 1.9 + 40); c *= lerp(float3(1, 1, 1), g < .06 ? float3(8, 7.6, 7) : g < .10 ? float3(3.4, 1.1, .9) : g < .18 ? float3(1.3, 1.5, 2.1) : .7 + g * .6, UV0.w); Smooth = .15; } else if (kind == 3) { float4 h = SAMPLE_TEXTURE2D(Cards.tex, Cards.samplerstate, UV0.xy); Alp = h.a * 1.5; c *= .5 + h.r; float3 at = GetAbsolutePositionWS(TransformObjectToWorld(float3(0, 0, 0))); float g = frac(at.x * 7.7 + at.z * 3.1 + 40); c *= g < .3 ? .30 : g < .55 ? .62 : g < .9 ? 1.0 : float3(1.7, 1.1, .8); Smooth = .45; oN = NRM; }      /* no two heads of hair alike */ else Smooth = .9;
    oAlb = saturate(c);
#endif
}
#endif
