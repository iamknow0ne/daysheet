#!/usr/bin/env python3
"""Writes the browser's shaders of the bus, the streets and the towns: each is one call into the same surface functions the Mac version uses (DSSet.hlsl, GSet.hlsl), lit by DSWeb.hlsl.
The functions themselves are taken over from the main project with small changes (noise from a picture instead of arithmetic), so what the builders change there arrives here with the next run."""
import os, re
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); M = os.path.realpath(W + '/../Assets/DS'); O = W + '/Assets/Shaders/'
def take():
    t = open(M + '/Art/Set/BusShader/DSSet.hlsl', encoding='utf8').read()
    def sw(p, r, n=1):
        nonlocal t; t, k = re.subn(p, lambda m: r, t); assert k >= n, 'DSSet.hlsl has changed: ' + p
    sw(r'float dnoise\(float2 p\) \{[^\n]*\n', 'TEXTURE2D(_DSNoise); SAMPLER(sampler_DSNoise);\nfloat dnoise(float2 p) { return SAMPLE_TEXTURE2D_LOD(_DSNoise, sampler_DSNoise, (p + .5) / 256, 0).r; }\n')
    sw(r'float dfbm\(float2 p\) \{[^\n]*\n', 'float dfbm(float2 p) { return SAMPLE_TEXTURE2D_LOD(_DSNoise, sampler_DSNoise, (p * 8 + .5) / 256, 0).g; }\n')
    i = t.index('// The room as seen from its middle'); a = t.rfind('#if !DS_PREVIEW', 0, i); b = t.index('// ------------------------------------------------------------------ outside'); t = t[:a] + t[b:]      # the bus has its own surface below: its light sits in the corners here
    open(O + 'DSSet.gen.hlsl', 'w', encoding='utf8').write('// Made by Tools/shaders.py from Assets/DS/Art/Set/BusShader/DSSet.hlsl. Do not edit.\n' + t)
    g = open(M + '/Art/Sites/Grounds/Shader/GSet.hlsl', encoding='utf8').read().replace('"Assets/DS/Art/Set/BusShader/DSSet.hlsl"', '"DSSet.gen.hlsl"'); open(O + 'GSet.gen.hlsl', 'w', encoding='utf8').write('// Made by Tools/shaders.py. Do not edit.\n' + g)
TEX = '_Alb("", 2D) = "white" {} _Nor("", 2D) = "bump" {} _Msk("", 2D) = "white" {} '
def P(vecs, floats): return ''.join(('' if v == '_Tint' else '[HDR] ') + v + '("", Color) = (%s) ' % d for v, d in vecs) + ''.join(f + '("", Float) = %s ' % d for f, d in floats)
HEAD = '''// Made by Tools/shaders.py. Do not edit.
Shader "DS/%(name)s" {
 Properties { %(props)s _CullMode("", Float) = %(cull)s }
 HLSLINCLUDE
 #pragma target 3.5
 %(defs)s
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 CBUFFER_START(UnityPerMaterial) %(cb)s float _CullMode; CBUFFER_END
 #include "%(inc)s"
 #include "DSWeb.hlsl"
 %(tex)s
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="%(queue)s" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull [_CullMode] %(offset)s
   HLSLPROGRAM
   #pragma vertex DSVertPlace
   #pragma fragment Frag
   #pragma multi_compile_local _ DS_LOOSE
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   %(extra)s
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; s.spec = 1; float3 N = normalize(i.N.xyz), T = normalize(i.T.xyz), B = cross(N, T) * i.T.w; if (!front) { N = -N; i.N.xyz = N; }
       %(call)s
       %(clip)s
       return DSShade(s, i, %(out)s);
   }
   ENDHLSL }
%(shadow)s
 }
}
'''
SHADOW = '''  Pass { Name "ShadowCaster" Tags { "LightMode"="ShadowCaster" } ColorMask 0 Cull Off
   HLSLPROGRAM
   #pragma vertex SV
   #pragma fragment SF
   struct S { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; };
   S SV(float3 p : POSITION, float3 n : NORMAL, float2 uv : TEXCOORD0) { S o; o.pos = DSShadowPos(TransformObjectToWorld(p), TransformObjectToWorldNormal(n)); o.uv = uv * _Tile; return o; }
   float4 SF(S i) : SV_Target { %s return 0; }
   ENDHLSL }'''
T3 = 'TEXTURE2D(_Alb); SAMPLER(sampler_Alb); TEXTURE2D(_Nor); TEXTURE2D(_Msk);'
U = lambda n: 'UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(%s, sampler_Alb), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0))' % n
ABC = ', '.join(U(n) for n in ('_Alb', '_Nor', '_Msk'))
def write(name, vecs, floats, call, tex=True, inc='DSSet.gen.hlsl', cut=False, shadow=True, queue='Geometry', offset='', out='i.N.w < .5', extra='', defs='#define DS_FROMSET', cull='2'):
    cb = ''.join('float4 %s; ' % v for v, _ in vecs) + ''.join('float %s; ' % f for f, _ in floats); clip = 'clip(s.alpha - .5);' if cut else ''
    sc = SHADOW % ('clip(SAMPLE_TEXTURE2D(_Alb, sampler_Alb, i.uv).a - _Smo.w);' if cut and tex else '') if shadow else ''
    open(O + name + '.shader', 'w').write(HEAD % dict(name=name, props=(TEX if tex else '') + P(vecs, floats), cb=cb, inc=inc, tex=T3 if tex else '', call=call, clip=clip, shadow=sc, queue=queue, offset=offset, out=out, extra=extra, defs=defs, cull=cull))
OUTS = 's.alb, s.N, s.metal, s.smooth, s.ao, s.emis, s.alpha'
one = '1,1,1,1'; zero = '0,0,0,0'
BODY = '''// Made by Tools/shaders.py. Do not edit.
Shader "DS/%(name)s" {
 Properties { %(props)s }
 HLSLINCLUDE
 #pragma target 3.5
 #define DS_BODY
 #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
 #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
 %(tex)s
 %(cb)s
 #define _TaaFrameInfo float4(0, 0, 0, 0)
 #include "DSWeb.hlsl"
 #include "Cast.gen.hlsl"
 struct ABody { float3 p : POSITION; float3 n : NORMAL; float4 t : TANGENT; float4 c : COLOR; float4 uv : TEXCOORD0; float4 uv1 : TEXCOORD1; float4 uv2 : TEXCOORD2; UNITY_VERTEX_INPUT_INSTANCE_ID };
 #define TWO(n) UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(n, sampler##n), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0))
 #define TWOS(n, s) UnityBuildTexture2DStructInternal(TEXTURE2D_ARGS(n, s), float4(1,1,1,1), float4(1,1,0,0), float4(1,1,0,0))
 #define ARR(n, s) UnityBuildTexture2DArrayStructInternal(TEXTURE2D_ARRAY_ARGS(n, s), float4(1,1,0,0))
 void Place(inout ABody v) { %(move)s }
 ENDHLSL
 SubShader { Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "Queue"="%(queue)s" }
  Pass { Name "Forward" Tags { "LightMode"="UniversalForward" } Cull %(cull)s %(state)s
   HLSLPROGRAM
   #pragma vertex Vert
   #pragma fragment Frag
   #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
   #pragma multi_compile _ _ADDITIONAL_LIGHTS
   #pragma multi_compile_instancing
   V2F Vert(ABody v)
   {
       V2F o = (V2F)0; UNITY_SETUP_INSTANCE_ID(v); Place(v); o.P = TransformObjectToWorld(v.p); o.pos = TransformWorldToHClip(o.P); o.N.xyz = TransformObjectToWorldNormal(v.n); o.T = float4(TransformObjectToWorldDir(v.t.xyz), v.t.w * GetOddNegativeScale()); o.uv = v.uv; o.uv1 = v.uv1; o.uv2 = v.uv2; o.vc = v.c;
       float3 a, g; float s; o.N.w = DSAir(o.P + o.N.xyz * .08, a, g, s); o.amb = float4(a, s); o.grad = float4(clamp(g, -1.4, 1.4), 0); return o;
   }
   float4 Frag(V2F i, bool front : SV_IsFrontFace) : SV_Target
   {
       Surf s = (Surf)0; s.spec = 1; s.alpha = 1; s.ao = 1; float cut = .5; float3 POS = i.P, NRM = normalize(i.N.xyz), TAN = normalize(i.T.xyz), BIT = cross(NRM, TAN) * i.T.w; float4 VC = i.vc; float ids = i.N.w;
       %(call)s
       return DSShade(s, i, ids < .5 && _DSFlat.w < .5);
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
'''
def body(name, two, arr, vecs, call, floats=(), sampler=None, move='', cull='Off', state='', queue='Geometry', loose=False):
    """two, arr: pictures and stacks of pictures; loose: numbers outside the shared block, so that Unity draws many at once instead of one after another"""
    props = ''.join('%s("", 2D) = "%s" {} ' % (n, d) for n, d in two) + ''.join('%s("", 2DArray) = "" {} ' % n for n in arr) + ''.join('%s("", Vector) = (%s) ' % v for v in vecs)
    tex = ' '.join('TEXTURE2D(%s); SAMPLER(sampler%s);' % (n, n) for n, _ in two) + ' ' + ' '.join('TEXTURE2D_ARRAY(%s); SAMPLER(sampler%s);' % (n, n) for n in arr); nums = ' '.join('float4 %s;' % n for n, _ in vecs)
    open(O + name + '.shader', 'w').write(BODY % dict(name=name, props=props, tex=tex, cb='float _Batch; ' + nums if loose else 'CBUFFER_START(UnityPerMaterial) %s CBUFFER_END' % (nums or 'float4 _None;'), call=call, move=move, cull=cull, state=state, queue=queue))
def people():
    t = open(M + '/Art/Cast/Shaders/Cast.hlsl', encoding='utf8').read(); open(O + 'Cast.gen.hlsl', 'w', encoding='utf8').write('// Made by Tools/shaders.py from Assets/DS/Art/Cast/Shaders/Cast.hlsl. Do not edit.\n' + t); Q = 'i.uv, i.uv1, i.uv2, VC'; v = lambda *n: [(x, '0,0,0,0') for x in n]
    body('Skin', [('_Region0', 'black'), ('_Region1', 'black'), ('_Pore', 'gray'), ('_Stubble', 'black'), ('_Ink', 'white')], ['_HeadA', '_HeadN', '_BodyA', '_BodyN'], v('_Tone', '_Sheet', '_Hair', '_Beard', '_Life', '_Sweat'),
        'float sss; DSSkin_float(POS, NRM, TAN, BIT, %s, true, ARR(_HeadA, sampler_HeadA), ARR(_HeadN, sampler_HeadA), ARR(_BodyA, sampler_HeadA), ARR(_BodyN, sampler_HeadA), TWOS(_Region0, sampler_Region0), TWOS(_Region1, sampler_Region0), TWOS(_Pore, sampler_Pore), TWOS(_Stubble, sampler_Pore), TWOS(_Ink, sampler_Pore), _Tone, _Sheet, _Hair, _Beard, _Life, _Sweat, s.alb, s.N, s.smooth, s.ao, s.metal, sss); s.wrap = .55 * sss; s.spec = .7; s.alb = pow(max(s.alb, 1e-4), .96); s.smooth *= .82;' % Q, cull='Back')
    body('Hair', [('_Cards', 'white')], [], v('_Hue', '_Tip', '_Style'), 'float3 dir, trans, t1, t2; float rim, sh1, sm2, sh2; DSHair_float(POS, NRM, TAN, BIT, %s, front, TWO(_Cards), _Hue, _Tip, _Style, s.alb, s.N, s.ao, dir, trans, rim, s.smooth, t1, sh1, sm2, t2, sh2, s.alpha, cut); clip(s.alpha - .24); s.alpha = saturate((s.alpha - .42) / max(fwidth(s.alpha), .02) + .5); s.smooth *= .62; s.wrap = .6; s.spec = .55; s.ao = lerp(s.ao, 1, .15);' % Q, state='AlphaToMask On', queue='AlphaTest')
    body('Cloth', [('_Print', 'black')], ['_WearN', '_Weave'], v('_ColA', '_ColB', '_ColC', '_ColD', '_Wear'), 'float3 sp; DSCloth_float(POS, NRM, TAN, BIT, %s, front, ARR(_WearN, sampler_WearN), ARR(_Weave, sampler_Weave), TWO(_Print), _ColA, _ColB, _ColC, _ColD, _Wear, s.alb, s.N, sp, s.smooth, s.ao, s.alpha, cut); s.wrap = .25;' % Q)
    body('Solid', [('_Tex', 'white')], ['_WearN', '_Weave'], v('_ColA', '_ColB', '_ColC', '_ColD', '_Wear'), 'DSSolid_float(POS, NRM, TAN, BIT, %s, front, TWO(_Tex), ARR(_WearN, sampler_WearN), ARR(_Weave, sampler_Weave), _ColA, _ColB, _ColC, _ColD, _Wear, s.alb, s.N, s.smooth, s.ao, s.metal, s.emis, s.alpha, cut); clip(s.alpha - .4);' % Q, queue='AlphaTest')
    body('Eye', [('_Iris', 'gray'), ('_White', 'white')], [], [('_Gaze', '.34,1,0,0')], 'DSEye_float(POS, NRM, TAN, BIT, %s, true, TWO(_Iris), TWO(_White), _Gaze, s.alb, s.N, s.smooth, s.ao, s.metal); s.ao *= .8;' % Q, cull='Back')
    body('Crowd', [('_Cards', 'white'), ('_Bones', 'black')], ['_HeadA'], [], 'DSCrowd_float(POS, NRM, TAN, BIT, %s, front, ARR(_HeadA, sampler_HeadA), TWO(_Cards), TWO(_Bones), s.alb, s.N, s.smooth, s.ao, s.metal, s.alpha, cut); clip(s.alpha - .4); s.wrap = .3; s.spec = .6;' % Q, move='float3 p, n, t; DSCrowdV_float(v.p, v.n, v.t.xyz, v.uv1, v.uv2, 0, 0, TWO(_Bones), p, n, t); v.p = p; v.n = n; v.t.xyz = t;', queue='AlphaTest', loose=True)
if __name__ == '__main__':
    take(); people(); V = [('_Tint', one), ('_Glow', zero), ('_Wear', zero), ('_Smo', '.2,.6,1,0')]; F = [('_Tile', 1), ('_Tri', 0), ('_NStr', 1), ('_Kind', 0)]
    out = 'SurfOut_float(i.P, N, T, B, i.uv, i.vc, %s, _Tint, _Tile, _Tri, _NStr, _Kind, _Glow, _Wear, _Smo, %s);' % (ABC, OUTS)
    write('Out', V, F, out); write('OutCut', V, F, out, cut=True, queue='AlphaTest', cull='0')
    R = [('_Tint', one), ('_Smo', '.2,.6,1,0')]; FR = [('_Tile', 1), ('_Kind', 0), ('_NStr', 1)]; road = 'SurfRoad_float(i.P, N, i.uv, i.vc, %s, _Tint, _Tile, _Kind, _NStr, _Smo, %s);' % (ABC, OUTS)
    write('Road', R, FR, road, shadow=False); write('Paint', R, FR, road, cut=True, shadow=False, queue='AlphaTest', offset='Offset -1, -1')
    write('Pane', [('_Tint', one), ('_Room', '.4,3,0,0')], [('_Tile', 1)], 'SurfPane_float(i.P, N, i.uv, i.vc, _Tint, _Room, %s);' % OUTS, tex=False, shadow=False)
    write('GPane', [('_Tint', one), ('_Room', '.4,3,0,0')], [('_Tile', 1)], 'SurfGPane_float(i.P, N, i.uv, i.vc, _Tint, _Room, %s);' % OUTS, tex=False, shadow=False, inc='GSet.gen.hlsl')
    write('Water', [('_Tint', one), ('_Wear', zero), ('_Smo', '.2,.6,.95,0')], [('_Tile', 1)], 'SurfWater_float(i.P, N, i.vc, _Tint, _Wear, _Smo, %s);' % OUTS, tex=False, shadow=False, inc='GSet.gen.hlsl')
    IN = [('_Tint', one), ('_Glow', zero), ('_Wear', zero), ('_Smo', '.2,.6,1,0'), ('_Lm', '0,0,0,0')]; FI = [('_Tile', 1), ('_NStr', 1)]; inn = 'SurfInWeb(i.P, N, T, B, i.uv, i.vc, _Tint, _Tile, _NStr, _Smo, _Wear, _Glow, _Lm, %s);' % OUTS
    for n, c in (('In', False), ('InCut', True)): write(n, IN, FI, inn, cut=c, queue='AlphaTest' if c else 'Geometry', out='false', extra='#include "InSurf.hlsl"', defs='#define DS_FROMSET\n #define DS_BUSLIGHT', cull='0' if c else '2')
    print('shaders written')
