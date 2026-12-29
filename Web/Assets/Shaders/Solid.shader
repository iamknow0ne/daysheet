// Made by Tools/shaders.py. Do not edit.
Shader "DS/Solid" {
 Properties { _Tex("", 2D) = "white" {} _WearN("", 2DArray) = "" {} _Weave("", 2DArray) = "" {} _ColA("", Vector) = (0,0,0,0) _ColB("", Vector) = (0,0,0,0) _ColC("", Vector) = (0,0,0,0) _ColD("", Vector) = (0,0,0,0) _Wear("", Vector) = (0,0,0,0)  }
 HLSLINCLUDE
 #pragma target 3.5
 #define DS_BODY
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 TEXTURE2D(_Tex); SAMPLER(sampler_Tex); TEXTURE2D_ARRAY(_WearN); SAMPLER(sampler_WearN); TEXTURE2D_ARRAY(_Weave); SAMPLER(sampler_Weave);
 CBUFFER_START(UnityPerMaterial) float4 _ColA; float4 _ColB; float4 _ColC; float4 _ColD; float4 _Wear; CBUFFER_END
 #define _TaaFrameInfo float4(0, 0, 0, 0)
 #include "DSWeb.hlsl"
 #include "Cast.gen.hlsl"
 struct ABody { float3 p : POSITION; float3 n : NORMAL; float4 t : TANGENT; float4 c : COLOR; float4 uv : TEXCOORD0; float4 uv1 : TEXCOORD1; float4 uv2 : TEXCOORD2; UNITY_VERTEX_INPUT_INSTANCE_ID };
 #define TWO(n) UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(n, sampler##n), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0))
 #define TWOS(n, s) UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(n, s), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0))
 #define ARR(n, s) UnityBuildTexture2DArrayStructInternal(TEXTURE2D_ARRAY_ARGS(n, s), float4(1,1,0,0))
 void Place(inout ABody v) {  }
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="AlphaTest" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull Off 
   HLSLPROGRAM
   #pragma vertex Vert
   #pragma fragment Frag
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   V2F Vert(ABody v)
   {
       V2F o = (V2F)0; UNITY_SETUP_INSTANCE_ID(v); Place(v); o.P = TransformObjectToWorld(v.p); o.pos = TransformWorldToHClip(o.P); o.N.xyz = TransformObjectToWorldNormal(v.n); o.T = float4(TransformObjectToWorldDir(v.t.xyz), v.t.w * GetOddNegativeScale()); o.uv = v.uv; o.uv1 = v.uv1; o.uv2 = v.uv2; o.vc = v.c;
       float3 a, g; float s; int set = DSAir(o.P + o.N.xyz * .08, a, g, s); o.amb = float4(a, s); o.grad = float4(clamp(g, -1.4, 1.4), 0); o.N.w = set; return o;
   }
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; s.spec = 1; s.alpha = 1; s.ao = 1; float cut = .5; float3 POS = i.P, NRM = normalize(i.N.xyz), TAN = normalize(i.T.xyz), BIT = cross(NRM, TAN) * i.T.w; float4 VC = i.vc; int ids = (int)(i.N.w + .5);
       DSSolid_float(POS, NRM, TAN, BIT, i.uv, i.uv1, i.uv2, VC, front, TWO(_Tex), ARR(_WearN, sampler_WearN), ARR(_Weave, sampler_Weave), _ColA, _ColB, _ColC, _ColD, _Wear, s.alb, s.N, s.smooth, s.ao, s.metal, s.emis, s.alpha, cut); clip(s.alpha - .4);
       return DSShade(s, i, ids == 0 && _DSFlat.w < .5);
   }
   ENDHLSL }
  Pass { Name "ShadowCaster" Tags { "LightMode"="ShadowCaster" } ColorMask 0 Cull Off
   HLSLPROGRAM
   #pragma vertex SV
   #pragma fragment SF
   #pragma multi_compile_instancing
   float4 SV(ABody v) : SV_POSITION { UNITY_SETUP_INSTANCE_ID(v); Place(v); return DSShadowPos(TransformObjectToWorld(v.p), TransformObjectToWorldNormal(v.n)); }
   float4 SF() : SV_Target { return 0; }
   ENDHLSL }
 }
}
