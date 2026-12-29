// Made by Tools/shaders.py. Do not edit.
Shader "DS/InCut" {
 Properties { _Alb("", 2D) = "white" {} _Nor("", 2D) = "bump" {} _Msk("", 2D) = "white" {} _Tint("", Color) = (1,1,1,1) [HDR] _Glow("", Color) = (0,0,0,0) [HDR] _Wear("", Color) = (0,0,0,0) [HDR] _Smo("", Color) = (.2,.6,1,0) [HDR] _Lm("", Color) = (0,0,0,0) _Tile("", Float) = 1 _NStr("", Float) = 1  _CullMode("", Float) = 0 }
 HLSLINCLUDE
 #pragma target 3.5
 #define DS_FROMSET
 #define DS_BUSLIGHT
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 CBUFFER_START(UnityPerMaterial) float4 _Tint; float4 _Glow; float4 _Wear; float4 _Smo; float4 _Lm; float _Tile; float _NStr;  float _CullMode; CBUFFER_END
 #include "DSSet.gen.hlsl"
 #include "DSWeb.hlsl"
 TEXTURE2D(_Alb); SAMPLER(sampler_Alb); TEXTURE2D(_Nor); TEXTURE2D(_Msk);
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="AlphaTest" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull [_CullMode] 
   HLSLPROGRAM
   #pragma vertex DSVertPlace
   #pragma fragment Frag
   #pragma multi_compile_local _ DS_LOOSE
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   #include "InSurf.hlsl"
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; s.spec = 1; float3 N = normalize(i.N.xyz), T = normalize(i.T.xyz), B = cross(N, T) * i.T.w; if (!front) { N = -N; i.N.xyz = N; }
       SurfInWeb(i.P, N, T, B, i.uv, i.vc, _Tint, _Tile, _NStr, _Smo, _Wear, _Glow, _Lm, s.alb, s.N, s.metal, s.smooth, s.ao, s.emis, s.alpha);
       clip(s.alpha - .5);
       return DSShade(s, i, false);
   }
   ENDHLSL }
  Pass { Name "ShadowCaster" Tags { "LightMode"="ShadowCaster" } ColorMask 0 Cull Off
   HLSLPROGRAM
   #pragma vertex SV
   #pragma fragment SF
   struct S { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; };
   S SV(float3 p : POSITION, float3 n : NORMAL, float2 uv : TEXCOORD0) { S o; o.pos = DSShadowPos(TransformObjectToWorld(p), TransformObjectToWorldNormal(n)); o.uv = uv * _Tile; return o; }
   float4 SF(S i) : SV_Target { clip(SAMPLE_TEXTURE2D(_Alb, sampler_Alb, i.uv).a - _Smo.w); return 0; }
   ENDHLSL }
 }
}
