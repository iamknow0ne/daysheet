// Light standing in the haze. One cone per lamp, walked through in a few steps: bright near the lens, thinner with distance, much brighter when it points at you.
Shader "DS/Beam"
{
    SubShader
    {
        Tags { "RenderPipeline" = "HDRenderPipeline" "RenderType" = "HDUnlitShader" "Queue" = "Transparent+50" }
        Pass
        {
            Name "ForwardOnly" Tags { "LightMode" = "ForwardOnly" }
            Blend One One, Zero One ZWrite Off ZTest Always Cull Front
            HLSLPROGRAM
            #pragma target 4.5
            #pragma only_renderers d3d11 metal vulkan
            #pragma vertex Vert
            #pragma fragment Frag
            #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Common.hlsl"
            #include "Packages/com.unity.render-pipelines.high-definition/Runtime/ShaderLibrary/ShaderVariables.hlsl"
            struct Beam { float4 a, d, c, g; };                                  // apex + length, direction + tangent, colour + lens radius, lobes + turn
            StructuredBuffer<Beam> _Beams; float _Haze, _Clock;
            struct V2F { float4 pos : SV_POSITION; float3 p : TEXCOORD0; nointerpolation uint id : TEXCOORD1; };

            void Axes(float3 z, out float3 x, out float3 y) { x = normalize(cross(abs(z.y) > .95 ? float3(1, 0, 0) : float3(0, 1, 0), z)); y = cross(z, x); }
            V2F Vert(float3 v : POSITION, uint id : SV_InstanceID)
            {
                Beam b = _Beams[id]; float3 x, y; Axes(b.d.xyz, x, y); float r = (b.c.w + b.d.w * b.a.w * v.z) * 1.85; float3 w = b.a.xyz + b.d.xyz * (v.z * b.a.w) + (x * v.x + y * v.y) * r;
                V2F o; o.p = w - _WorldSpaceCameraPos.xyz; o.pos = mul(UNITY_MATRIX_VP, float4(o.p, 1)); o.id = id; return o;
            }
            float Smoke(float3 p) { float t = _Clock; float a = sin(p.x * 1.1 + 1.7 * sin(p.y * .9 + t * .21) + t * .13), b = sin(p.z * 1.4 + 1.3 * sin(p.x * .7 - t * .17)), c = sin(p.y * 2.3 - t * .3 + 1.9 * sin(p.z * 1.6 + p.x)); return max(.12, .72 + .26 * a + .22 * b + .16 * c); }

            float4 Frag(V2F i) : SV_Target
            {
                Beam b = _Beams[i.id]; float3 V = normalize(i.p), A = b.a.xyz - _WorldSpaceCameraPos.xyz, D = b.d.xyz; float len = b.a.w, k = b.d.w, r0 = b.c.w;
                float eye = LinearEyeDepth(LoadCameraDepth(uint2(i.pos.xy)), _ZBufferParams), far = eye / max(dot(V, -UNITY_MATRIX_V[2].xyz), 1e-3), vd = dot(V, D), ad = dot(A, D), va = dot(V, A), s0 = .02, s1 = far;
                if (abs(vd) > 1e-4) { float u = ad / vd, w = (ad + len) / vd; s0 = max(s0, min(u, w)); s1 = min(s1, max(u, w)); }
                float den = max(1 - vd * vd, 1e-4), sn = sqrt(den), sc = (va - vd * ad) / den, tc = clamp(sc * vd - ad, 0, len), R = r0 + k * tc, half_ = 1.75 * R / sn, t2 = clamp((sc + half_) * vd - ad, 0, len), t3 = clamp((sc - half_) * vd - ad, 0, len); half_ = 1.75 * (r0 + k * max(tc, max(t2, t3))) / sn;
                s0 = max(s0, sc - half_); s1 = min(s1, sc + half_); if (s1 <= s0) return 0;
                const int N = 9; float ds = (s1 - s0) / N, j = frac(52.9829189 * frac(dot(i.pos.xy + 5.588238 * (_FrameCount % 8), float2(.06711056, .00583715)))), sum = 0, off = r0 / max(k, 1e-3); float3 x, y; Axes(D, x, y);
                for (int n = 0; n < N; n++)
                {
                    float s = s0 + (n + j) * ds; float3 p = V * s - A; float t = dot(p, D), rr = r0 + k * t, q = max(dot(p, p) - t * t, 0), e = exp(-2 * q / (rr * rr)) / ((t + off) * (t + off)); e *= saturate((len - t) / (len * .35));
                    if (b.g.x > 0) { float an = atan2(dot(p, y), dot(p, x)); e *= lerp(1, saturate(.45 + 1.1 * cos(an * b.g.x + b.g.y)), .85 * smoothstep(0, .25, q / (rr * rr))); }
                    sum += e * Smoke(V * s + _WorldSpaceCameraPos.xyz);
                }
                float g = .45, ph = (1 - g * g) / pow(abs(1 + g * g + 2 * g * vd), 1.5) * .0796;       // haze throws light forward
                return float4(b.c.rgb * (sum * ds * ph * _Haze * GetCurrentExposureMultiplier()), 0);
            }
            ENDHLSL
        }
    }
}
