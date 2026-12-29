// Rain: one fixed mesh of streaks wrapped round the camera, as on the Mac, a little thicker because the picture is smaller.
Shader "DS/Rain" {
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Transparent+20" "RenderType"="Transparent" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Blend One OneMinusSrcAlpha, Zero One ZWrite Off ZTest LEqual Cull Off
   HLSLPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #pragma target 3.5
   #include "DSWeb.hlsl"
   float4 _DSSkyLight, _DSLampP[8], _DSLampC[8], _DSRoofA[4], _DSRoofB[4];
   struct A { float3 p : POSITION; float4 c : COLOR; float2 uv : TEXCOORD0; }; struct S { float4 p : SV_POSITION; float4 c : COLOR; float2 uv : TEXCOORD0; };
   S vert(A i)
   {
       S o; const float box = 22; float3 v = float3(.82 * _DSWeather.w * 3.5, -11.5, .57 * _DSWeather.w * 3.5); float speed = .8 + i.c.g * .45; float3 P = i.p * box + v * speed * _DSWeather.z, cam = _WorldSpaceCameraPos, r = (frac((P - cam) / box + .5) - .5) * box; float d = length(r);
       float3 up = normalize(v), side = normalize(cross(up, normalize(r))); float wide = (.002 + .002 * i.c.b) * (1 + d * .09), tall = .11 + .12 * i.c.g; float3 W = r + cam + side * i.uv.x * wide + up * i.uv.y * tall; float on = step(i.c.a, _DSWeather.y); float3 L = _DSSkyLight.rgb;
       for (int q = 0; q < 4; q++) if (DSIn(W, _DSRoofA[q], _DSRoofB[q])) on = 0; for (int k = 0; k < 8; k++) { float3 z = _DSLampP[k].xyz - W; float dd = dot(z, z); L += _DSLampC[k].rgb / (dd + 1.5) * saturate(1 - dd / max(_DSLampP[k].w * _DSLampP[k].w, 1)) * saturate(z.y * .5 + .2) * .055; }
       o.p = on > .5 ? TransformWorldToHClip(W) : float4(2, 2, 2, 1); o.uv = i.uv; o.c = float4(L, on * saturate((d - .8) * .8) * saturate((box * .5 - d) * .35)); return o;
   }
   float4 frag(S i) : SV_Target { float a = saturate(1 - i.uv.x * i.uv.x) * saturate(1 - i.uv.y * i.uv.y) * i.c.a; return float4(i.c.rgb * _DSEv.x * a, a * .10); }
   ENDHLSL }
 }
}
