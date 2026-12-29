// Things that only shine: the glass of the phone (HDRP/Unlit on the Mac, same names).
Shader "DS/Glass" {
 Properties { _UnlitColorMap("", 2D) = "white" {} _UnlitColor("", Color) = (1,1,1,1) [HDR] _EmissiveColor("", Color) = (0,0,0,1) _EmissiveColorMap("", 2D) = "white" {} _Gain("", Float) = .82 }
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Geometry+10" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" }
   HLSLPROGRAM
   #pragma vertex V
   #pragma fragment F
   #pragma target 3.5
   #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
   TEXTURE2D(_UnlitColorMap); SAMPLER(sampler_UnlitColorMap); CBUFFER_START(UnityPerMaterial) float4 _UnlitColorMap_ST, _UnlitColor, _EmissiveColor; float _Gain; CBUFFER_END
   struct S { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; }; S V(float3 p : POSITION, float2 uv : TEXCOORD0) { S o; o.pos = TransformObjectToHClip(p); o.uv = uv * _UnlitColorMap_ST.xy + _UnlitColorMap_ST.zw; return o; }
   float4 F(S i) : SV_Target { return float4(SAMPLE_TEXTURE2D(_UnlitColorMap, sampler_UnlitColorMap, i.uv).rgb * _UnlitColor.rgb * _Gain, 1); }      // straight to the eye, whatever the room does
   ENDHLSL }
 }
}
