// What the eye of the browser version measures: the picture before the film look, in 32 x 18 fields, each the mean of sixteen places, in stops. WebMeter.cs reads it back.
Shader "DS/Meter" {
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" } ZTest Always ZWrite Off Cull Off
  Pass { Name "Meter"
   HLSLPROGRAM
   #pragma target 3.5
   #pragma vertex Vert
   #pragma fragment Frag
   #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
   #include "Packages/com.unity.render-pipelines.core/Runtime/Utilities/Blit.hlsl"
   float4 Frag(Varyings i) : SV_Target
   {
       float2 uv = i.texcoord.xy; float s = 0; for (int y = 0; y < 4; y++) for (int x = 0; x < 4; x++) { float2 p = uv + (float2(x, y) - 1.5) * float2(.25 / 32, .25 / 18); float3 c = SAMPLE_TEXTURE2D_X_LOD(_BlitTexture, sampler_LinearClamp, p, 0).rgb; s += log2(max(dot(min(c, 1000), float3(.2126, .7152, .0722)), 1e-5)); }
       return float4(saturate((s / 16 + 18) / 32), 0, 0, 1);
   }
   ENDHLSL }
 }
}
