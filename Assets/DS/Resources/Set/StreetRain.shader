// Rain: one fixed mesh of streaks wrapped round the camera, lit by the sky and by the lamps nearest to it. From the owner's TownRain. It never falls inside: _DSRoof is a box it stays out of.
Shader "DS/Rain" {
 HLSLINCLUDE
 #pragma target 4.5
 #pragma only_renderers d3d11 metal vulkan
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Common.hlsl"
 #include "Packages/com.unity.render-pipelines.high-definition/Runtime/ShaderLibrary/ShaderVariables.hlsl"
 float4 _DSWeather, _DSSkyLight, _DSLampP[8], _DSLampC[8], _DSRoofA[4], _DSRoofB[4];
 struct A { float3 p : POSITION; float4 c : COLOR; float2 uv : TEXCOORD0; };
 struct V { float4 p : SV_POSITION; float4 c : COLOR; float2 uv : TEXCOORD0; };
 V vert(A i)
 {
     V o; const float box = 22; float3 v = float3(.82 * _DSWeather.w * 3.5, -11.5, .57 * _DSWeather.w * 3.5); float speed = .8 + i.c.g * .45; float3 P = i.p * box + v * speed * _DSWeather.z, cam = _WorldSpaceCameraPos, r = (frac((P - cam) / box + .5) - .5) * box; float d = length(r);
     float3 up = normalize(v), side = normalize(cross(up, normalize(r))); float wide = (.0015 + .0015 * i.c.b) * (1 + d * .05), tall = .11 + .12 * i.c.g; float3 w = r + side * i.uv.x * wide + up * i.uv.y * tall; float on = step(i.c.a, _DSWeather.y); float3 W = r + cam, L = _DSSkyLight.rgb;
     [loop] for (int q = 0; q < 4; q++) if (all(W > _DSRoofA[q].xyz) && all(W < _DSRoofB[q].xyz)) on = 0;
     [loop] for (int k = 0; k < 8; k++) { float3 z = _DSLampP[k].xyz - W; float dd = dot(z, z); L += _DSLampC[k].rgb / (dd + 1.5) * saturate(1 - dd / (_DSLampP[k].w * _DSLampP[k].w)) * saturate(z.y * .5 + .2) * .055; }
     o.p = on > .5 ? TransformWorldToHClip(w) : 0; o.uv = i.uv; o.c = float4(L, on * saturate((d - .8) * .8) * saturate((box * .5 - d) * .35)); return o;
 }
 float4 frag(V i) : SV_Target { float a = saturate(1 - i.uv.x * i.uv.x) * saturate(1 - i.uv.y * i.uv.y) * i.c.a; float scene = LinearEyeDepth(LoadCameraDepth(i.p.xy), _ZBufferParams); a *= step(LinearEyeDepth(i.p.z, _ZBufferParams), scene); return float4(i.c.rgb * GetCurrentExposureMultiplier() * a, a * .10); }
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="HDRenderPipeline" "Queue"="Transparent+20" "RenderType"="HDUnlitShader" }
  Pass { Name "ForwardOnly" Tags { "LightMode"="ForwardOnly" } Blend One OneMinusSrcAlpha, Zero One ZWrite Off ZTest LEqual Cull Off
   HLSLPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   ENDHLSL } }
}
