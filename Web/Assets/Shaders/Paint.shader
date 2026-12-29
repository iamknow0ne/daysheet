// Made by Tools/shaders.py. Do not edit.
Shader "DS/Paint" {
 Properties { _Alb("", 2D) = "white" {} _Nor("", 2D) = "bump" {} _Msk("", 2D) = "white" {} _Tint("", Color) = (1,1,1,1) [HDR] _Smo("", Color) = (.2,.6,1,0) _Tile("", Float) = 1 _Kind("", Float) = 0 _NStr("", Float) = 1  _CullMode("", Float) = 2 }
 HLSLINCLUDE
 #pragma target 3.5
 #define DS_FROMSET
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 CBUFFER_START(UnityPerMaterial) float4 _Tint; float4 _Smo; float _Tile; float _Kind; float _NStr;  float _CullMode; CBUFFER_END
 #include "DSSet.gen.hlsl"
 #include "DSWeb.hlsl"
 TEXTURE2D(_Alb); SAMPLER(sampler_Alb); TEXTURE2D(_Nor); TEXTURE2D(_Msk);
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="AlphaTest" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull [_CullMode] Offset -1, -1
   HLSLPROGRAM
   #pragma vertex DSVertPlace
   #pragma fragment Frag
   #pragma multi_compile_local _ DS_LOOSE
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; s.spec = 1; float3 N = normalize(i.N.xyz), T = normalize(i.T.xyz), B = cross(N, T) * i.T.w; if (!front) { N = -N; i.N.xyz = N; }
       SurfRoad_float(i.P, N, i.uv, i.vc, UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(_Alb, sampler_Alb), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0)), UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(_Nor, sampler_Alb), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0)), UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(_Msk, sampler_Alb), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0)), _Tint, _Tile, _Kind, _NStr, _Smo, s.alb, s.N, s.metal, s.smooth, s.ao, s.emis, s.alpha);
       clip(s.alpha - .5);
       return DSShade(s, i, i.N.w < .5);
   }
   ENDHLSL }

 }
}
