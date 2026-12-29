// Plain things: the browser's HDRP/Lit, with the same names, so that a material only has to change its shader.
Shader "DS/Lit" {
 Properties {
  _BaseColor("", Color) = (1,1,1,1) _BaseColorMap("", 2D) = "white" {} _NormalMap("", 2D) = "bump" {} _MaskMap("", 2D) = "white" {} _NormalScale("", Float) = 1 _Metallic("", Float) = 0 _Smoothness("", Float) = .5
  _MetallicRemapMin("", Float) = 0 _MetallicRemapMax("", Float) = 1 _SmoothnessRemapMin("", Float) = 0 _SmoothnessRemapMax("", Float) = 1 _AORemapMin("", Float) = 0 _AORemapMax("", Float) = 1 [HDR] _EmissiveColor("", Color) = (0,0,0,1) _EmissiveColorMap("", 2D) = "white" {}
  _AlphaCutoff("", Float) = .5 _AlphaCutoffEnable("", Float) = 0 _CullMode("", Float) = 2 _Src("", Float) = 1 _Dst("", Float) = 0 _ZW("", Float) = 1 _Masked("", Float) = 0
 }
 HLSLINCLUDE
 #pragma target 3.5
 #include "DSWeb.hlsl"
 TEXTURE2D(_BaseColorMap); SAMPLER(sampler_BaseColorMap); TEXTURE2D(_NormalMap); TEXTURE2D(_MaskMap); TEXTURE2D(_EmissiveColorMap);
 CBUFFER_START(UnityPerMaterial) float4 _BaseColor, _BaseColorMap_ST, _EmissiveColor; float _NormalScale, _Metallic, _Smoothness, _MetallicRemapMin, _MetallicRemapMax, _SmoothnessRemapMin, _SmoothnessRemapMax, _AORemapMin, _AORemapMax, _AlphaCutoff, _AlphaCutoffEnable, _CullMode, _Src, _Dst, _ZW, _Masked; CBUFFER_END
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="Geometry" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Blend [_Src] [_Dst], Zero One ZWrite [_ZW] Cull [_CullMode]
   HLSLPROGRAM
   #pragma vertex DSVertPlace
   #pragma fragment Frag
   #pragma multi_compile_local _ DS_LOOSE
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   #pragma shader_feature_local_fragment _ DS_CUT
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; float2 uv = i.uv.xy * _BaseColorMap_ST.xy + _BaseColorMap_ST.zw; float4 a = SAMPLE_TEXTURE2D(_BaseColorMap, sampler_BaseColorMap, uv) * _BaseColor, m = SAMPLE_TEXTURE2D(_MaskMap, sampler_BaseColorMap, uv);
#ifdef DS_CUT
       clip(a.a - _AlphaCutoff);
#endif
       float3 n = UnpackNormalScale(SAMPLE_TEXTURE2D(_NormalMap, sampler_BaseColorMap, uv), _NormalScale), N = normalize(i.N.xyz) * (front ? 1 : -1), T = normalize(i.T.xyz), B = cross(N, T) * i.T.w * (front ? 1 : -1); s.N = normalize(n.x * T + n.y * B + n.z * N); i.N.xyz = N;
       s.alb = a.rgb; s.metal = _Masked > .5 ? lerp(_MetallicRemapMin, _MetallicRemapMax, m.r) : _Metallic; s.smooth = _Masked > .5 ? lerp(_SmoothnessRemapMin, _SmoothnessRemapMax, m.a) : _Smoothness; s.ao = _Masked > .5 ? lerp(_AORemapMin, _AORemapMax, m.g) : 1; s.spec = 1; s.alpha = a.a; s.emis = _EmissiveColor.rgb * SAMPLE_TEXTURE2D(_EmissiveColorMap, sampler_BaseColorMap, uv).rgb; return DSShade(s, i, i.N.w < .5);
   }
   ENDHLSL }
  Pass { Name "ShadowCaster" Tags { "LightMode"="ShadowCaster" } ColorMask 0 Cull Off
   HLSLPROGRAM
   #pragma vertex SV
   #pragma fragment SF
   #pragma shader_feature_local_fragment _ DS_CUT
   struct S { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; };
   S SV(float3 p : POSITION, float3 n : NORMAL, float2 uv : TEXCOORD0) { S o; o.pos = DSShadowPos(TransformObjectToWorld(p), TransformObjectToWorldNormal(n)); o.uv = uv * _BaseColorMap_ST.xy + _BaseColorMap_ST.zw; return o; }
   float4 SF(S i) : SV_Target {
#ifdef DS_CUT
    clip(SAMPLE_TEXTURE2D(_BaseColorMap, sampler_BaseColorMap, i.uv).a * _BaseColor.a - _AlphaCutoff);
#endif
    return 0; }
   ENDHLSL }
 }
}
