// Editor only: copies one leaf of a stack of pictures.
Shader "Hidden/DS/Leaf" {
 Properties { _MainTex("", 2D) = "white" {} _Arr("", 2DArray) = "" {} _Leaf("", Float) = 0 }
 SubShader { Cull Off ZWrite Off ZTest Always Pass {
  HLSLPROGRAM
  #pragma vertex vert
  #pragma fragment frag
  #pragma target 3.5
  #pragma multi_compile_local _ LEAF
  #include "UnityCG.cginc"
  sampler2D _MainTex; UNITY_DECLARE_TEX2DARRAY(_Arr); float _Leaf;
  struct S { float4 p : SV_POSITION; float2 u : TEXCOORD0; }; S vert(float4 p : POSITION, float2 u : TEXCOORD0) { S o; o.p = UnityObjectToClipPos(p); o.u = u; return o; }
  float4 frag(S i) : SV_Target {
#ifdef LEAF
   return UNITY_SAMPLE_TEX2DARRAY(_Arr, float3(i.u, _Leaf));
#else
   return tex2D(_MainTex, i.u);
#endif
  }
  ENDHLSL } }
}
