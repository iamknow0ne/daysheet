// Made by Tools/shaders.py. Do not edit.
Shader "DS/GPane" {
 Properties { _Tint("", Color) = (1,1,1,1) [HDR] _Room("", Color) = (.4,3,0,0) _Tile("", Float) = 1  _CullMode("", Float) = 2 }
 HLSLINCLUDE
 #pragma target 3.5
 #define DS_FROMSET
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 CBUFFER_START(UnityPerMaterial) float4 _Tint; float4 _Room; float _Tile;  float _CullMode; CBUFFER_END
 #include "GSet.gen.hlsl"
 #include "DSWeb.hlsl"
 
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="Geometry" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull [_CullMode] 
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
       SurfGPane_float(i.P, N, i.uv, i.vc, _Tint, _Room, s.alb, s.N, s.metal, s.smooth, s.ao, s.emis, s.alpha);
       
       return DSShade(s, i, i.N.w < .5);
   }
   ENDHLSL }

 }
}
