// The soft dark under a pair of shoes. Without it people float.
Shader "DS/Blob" {
 Properties { _Dark("", Float) = .55 }
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Transparent-20" "RenderType"="Transparent" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Blend Zero SrcColor ZWrite Off Offset -2, -2
   HLSLPROGRAM
   #pragma vertex V
   #pragma fragment F
   #pragma target 3.5
   #pragma multi_compile_instancing
   #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
   CBUFFER_START(UnityPerMaterial) float _Dark; CBUFFER_END
   struct A { float3 p : POSITION; float2 uv : TEXCOORD0; UNITY_VERTEX_INPUT_INSTANCE_ID }; struct S { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; };
   S V(A v) { S o; UNITY_SETUP_INSTANCE_ID(v); o.pos = TransformObjectToHClip(v.p); o.uv = v.uv * 2 - 1; return o; }
   float4 F(S i) : SV_Target { float d = saturate(1 - dot(i.uv, i.uv)); float k = 1 - _Dark * d * d; return float4(k, k, k, 1); }
   ENDHLSL }
 }
}
