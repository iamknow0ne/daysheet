// The painted sky: three colours by the hour from Daylight, and slow cloud.
Shader "DS/Sky" {
 SubShader { Tags { "Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox" } Cull Off ZWrite Off
  Pass {
   HLSLPROGRAM
   #pragma vertex V
   #pragma fragment F
   #pragma target 3.5
   #include "DSWeb.hlsl"
   TEXTURE2D(_DSNoise); SAMPLER(sampler_DSNoise);
   struct S { float4 pos : SV_POSITION; float3 d : TEXCOORD0; };
   S V(float3 p : POSITION) { S o; o.d = p; o.pos = TransformObjectToHClip(p); return o; }
   float Cloud(float2 p) { return SAMPLE_TEXTURE2D_LOD(_DSNoise, sampler_DSNoise, p, 0).g; }
   float4 F(S i) : SV_Target
   {
       float3 d = normalize(i.d), c = DSSkyAt(d); if (d.y > .02) { float2 p = d.xz / (d.y + .18) * .06 + _DSWeather.z * .00035; float n = Cloud(p) * .65 + Cloud(p * 2.7 + .3) * .35, k = smoothstep(.36, .66, n) * _DSHaze.y * 1.5 * smoothstep(.02, .22, d.y); float3 lit = lerp(_DSSkyM.rgb * .82, _DSSkyT.rgb * 1.25 + _DSSkyM.rgb * .25, smoothstep(.45, .8, n)); c = lerp(c, lit, saturate(k)); }
       return float4(min(c * _DSEv.x, 200), 1);
   }
   ENDHLSL }
 }
}
