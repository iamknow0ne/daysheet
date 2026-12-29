// Inside the bus: SurfIn of DSSet.hlsl without its traced maps (they sit in the corners here). Wear, dust and lamps as there.
void SurfInWeb(float3 POS, float3 NRM, float3 TAN, float3 BIT, float4 UV, float4 VC, float4 Tint, float Tile, float NStr, float4 Smo, float4 Wear, float4 Glow, float4 Lm, out float3 oAlb, out float3 oN, out float Metal, out float Smooth, out float AO, out float3 Emis, out float Alp)
{
    float2 uv = UV.xy * Tile; float3 gN = NRM; float4 a = SAMPLE_TEXTURE2D(_Alb, sampler_Alb, uv), m = SAMPLE_TEXTURE2D(_Msk, sampler_Alb, uv); float3 n = dunpack(SAMPLE_TEXTURE2D(_Nor, sampler_Alb, uv), NStr), N = normalize(n.x * TAN + n.y * BIT + n.z * gN), c = dtint(a.rgb, Tint) * VC.rgb;
    Metal = Wear.w; Smooth = lerp(Smo.x, Smo.y, m.a); AO = lerp(1, m.g, .85); Alp = Smo.w > 0 ? step(Smo.w, a.a) : 1; float3 l = POS - _DSBus.xyz;
    if (Wear.x > .01) { float2 f = abs(gN.y) > .6 ? l.xz : abs(gN.x) > abs(gN.z) ? l.zy : l.xy; float big = dfbm(f * 2.3 + l.y), fine = dfbm(f * 21), run = dnoise(f * float2(160, 9)); Smooth += ((big - .5) * .34 + (fine - .5) * .14) * Wear.x; c *= lerp(1, lerp(.78, 1.12, big), Wear.x); c = lerp(c, c * .7 + .018, smoothstep(.72, .90, run * .5 + fine * .5) * Wear.x * .7); }
    float dust = saturate(gN.y) * smoothstep(.45, .75, dfbm(l.xz * 6)) * .05; c = lerp(c, float3(.35, .33, .30), dust * (1 - Metal)); Smooth = lerp(Smooth, .2, dust * 3);
    int d = (int)(Lm.x + .5) * 4, kind = (int)(Lm.w + .5); if (kind > 0) Glow.rgb *= kind == 3 ? UV.z : saturate(_DSLm[d + kind].a); Emis = 0; if (Glow.a > 0) Emis = Glow.rgb * Glow.a; else if (Glow.a < 0) Emis = a.rgb * Glow.rgb * -Glow.a; Smooth = dcalm(N, saturate(Smooth)); oAlb = c; oN = N;
}
