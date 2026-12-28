"""Writes the shader graphs of the cast (HDRP): every surface is one HLSL function in Cast.hlsl.   Skin: Lit with subsurface. Hair: Hair, cards. Cloth: Fabric, cotton. Solid: Lit."""
import json, os, hashlib, uuid
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../../Assets/DS/Art/Cast/Shaders/'; os.makedirs(D, exist_ok=True)
HL = '5cba5ca57c4570000000000000000d51'; SG = 'UnityEditor.ShaderGraph.'; HD = 'UnityEditor.Rendering.HighDefinition.ShaderGraph.'
open(D + 'Cast.hlsl.meta', 'w').write('fileFormatVersion: 2\nguid: %s\nShaderIncludeImporter:\n  externalObjects: {}\n' % HL)
TY = {'v1': 'Vector1', 'v2': 'Vector2', 'v3': 'Vector3', 'v4': 'Vector4', 'b': 'Boolean', 'pos': 'Position', 'nor': 'Normal', 'tan': 'Tangent', 'rgb': 'ColorRGB'}

class Graph:
    def __init__(s, name): s.name = name; s.O = []; s.n = 0; s.nodes = []; s.edges = []; s.props = []
    def oid(s): s.n += 1; return hashlib.md5(f'dscast{s.name}{s.n}'.encode()).hexdigest()
    def obj(s, t, ver=0, **k): o = dict(m_SGVersion=ver, m_Type=t, m_ObjectId=s.oid(), **k); s.O.append(o); return o
    def slot(s, kind, id, name, out, **k):
        t = ('Texture2DArrayInput' if not out else 'Texture2DArray') if kind == 'ta' else ('Texture2DInput' if not out else 'Texture2D') if kind == 'tx' else TY[kind]
        o = dict(m_Id=id, m_DisplayName=name, m_SlotType=1 if out else 0, m_Hidden=False, m_ShaderOutputName=name, m_StageCapability=3)
        if kind == 'v1': o.update(m_Value=0., m_DefaultValue=0., m_Labels=[], m_LiteralMode=False)
        elif kind in ('v2', 'v3', 'v4', 'pos', 'nor', 'tan', 'rgb'):
            z = {a: 0. for a in 'xyzw'[:4 if kind == 'v4' else 2 if kind == 'v2' else 3]}; o.update(m_Value=z, m_DefaultValue=dict(z), m_Labels=[])
            if kind in ('pos', 'nor', 'tan'): o['m_Space'] = 0
            if kind == 'rgb': o.update(m_ColorMode=0, m_DefaultColor=dict(r=.5, g=.5, b=.5, a=1.))
        elif kind == 'b': o.update(m_Value=False, m_DefaultValue=False)
        elif kind == 'ta': o['m_BareResource'] = False; (not out) and o.update(m_TextureArray=dict(m_SerializedTexture='', m_Guid=''))
        elif kind == 'tx': o['m_BareResource'] = False; (not out) and o.update(m_Texture=dict(m_SerializedTexture='', m_Guid=''), m_DefaultType=0)
        o.update(k); return s.obj(SG + t + 'MaterialSlot', **o)
    def node(s, t, name, slots, x, y, ver=0, **k):
        o = s.obj(SG + t, ver, m_Group=dict(m_Id=''), m_Name=name, m_DrawState=dict(m_Expanded=True, m_Position=dict(serializedVersion='2', x=float(x), y=float(y), width=200., height=100.)), m_Slots=[dict(m_Id=q['m_ObjectId']) for q in slots], synonyms=[], m_Precision=0, m_PreviewExpanded=False, m_DismissedVersion=0, m_PreviewMode=0, m_CustomColors=dict(m_SerializableColors=[]), **k); s.nodes.append(o); return o
    def link(s, a, ai, b, bi): s.edges.append(dict(m_OutputSlot=dict(m_Node=dict(m_Id=a['m_ObjectId']), m_SlotId=ai), m_InputSlot=dict(m_Node=dict(m_Id=b['m_ObjectId']), m_SlotId=bi)))
    def prop(s, kind, ref, val=0.):
        c = dict(m_Guid=dict(m_GuidSerialized=str(uuid.UUID(s.oid()))), m_Name=ref[1:], m_DefaultRefNameVersion=1, m_RefNameGeneratedByDisplayName=ref[1:], m_DefaultReferenceName=ref, m_OverrideReferenceName=ref, m_GeneratePropertyBlock=True, m_UseCustomSlotLabel=False, m_CustomSlotLabel='', m_DismissedVersion=0, m_Precision=0, overrideHLSLDeclaration=False, hlslDeclarationOverride=0, m_Hidden=False)
        if kind == 'v1': o = s.obj(SG + 'Internal.Vector1ShaderProperty', 1, **c, m_Value=val, m_FloatType=0, m_RangeValues=dict(x=0., y=1.))
        elif kind == 'v4': o = s.obj(SG + 'Internal.Vector4ShaderProperty', 1, **c, m_Value=dict(x=0., y=0., z=0., w=0.))
        elif kind == 'ta': o = s.obj(SG + 'Internal.Texture2DArrayShaderProperty', 0, **c, m_Value=dict(m_SerializedTexture='', m_Guid=''), isMainTexture=False, useTilingAndOffset=False, m_Modifiable=True)
        else: o = s.obj(SG + 'Internal.Texture2DShaderProperty', 0, **c, m_Value=dict(m_SerializedTexture='', m_Guid=''), isMainTexture=False, useTilingAndOffset=False, m_Modifiable=True, m_DefaultType=val if isinstance(val, int) else 0)
        s.props.append(o); return s.node('PropertyNode', 'Property', [s.slot(kind, 0, ref[1:], True)], -900, len(s.props) * 100, m_Property=dict(m_Id=o['m_ObjectId']))

def make(name, fn, props, outs, sub, data, alpha=True, two=1, profile=None, sss=False, vertex=None):
    """props: (kind, name[, default]); outs: (hlsl name, kind, block[, slot kind]). vertex: hlsl function that moves the vertices."""
    g = Graph(name); vec = lambda t, nm, sp, y, kind='v3', **k: g.node(t, nm, [g.slot(kind, 0, 'Out', True)], -900, y, 1 if t == 'PositionNode' else 0, **({'m_Space': sp} if sp is not None else {}), **k)
    ins = [('POS', 'v3', vec('PositionNode', 'Position', 4, 1500, m_PositionSource=0)), ('NRM', 'v3', vec('NormalVectorNode', 'Normal Vector', 2, 1600)), ('TAN', 'v3', vec('TangentVectorNode', 'Tangent Vector', 2, 1700)), ('BIT', 'v3', vec('BitangentVectorNode', 'Bitangent Vector', 2, 1800))]
    for i in range(3): ins.append((f'UV{i}', 'v4', vec('UVNode', 'UV', None, 1900 + 100 * i, 'v4', m_OutputChannel=i)))
    ins += [('VC', 'v4', vec('VertexColorNode', 'Vertex Color', None, 2300, 'v4')), ('FACE', 'b', vec('IsFrontFaceNode', 'Is Front Face', None, 2400, 'b'))]
    P = {p[1]: (p[0], g.prop(p[0], '_' + p[1], *(p[2:3]))) for p in props}; ins += [(n, k, nd) for n, (k, nd) in P.items()]
    S = [g.slot(k, i, nm, False) for i, (nm, k, _) in enumerate(ins)] + [g.slot(o[1], len(ins) + i, o[0], True) for i, o in enumerate(outs)]
    f = g.node('CustomFunctionNode', fn + ' (Custom Function)', S, -400, 0, 1, m_SourceType=0, m_FunctionName=fn, m_FunctionSource=HL, m_FunctionBody='', m_FunctionSourceUsePragmas=True)
    for i, (_, _, nd) in enumerate(ins): g.link(nd, 0, f, i)
    vb, fb = [], []
    for nm, k in (('Position', 'pos'), ('Normal', 'nor'), ('Tangent', 'tan')): vb.append(g.node('BlockNode', 'VertexDescription.' + nm, [g.slot(k, 0, nm, False, m_StageCapability=1)], 200, 0, m_SerializedDescriptor='VertexDescription.' + nm))
    if vertex:
        fnm, vin = vertex; w = [('P', 'v3', vec('PositionNode', 'Position', 0, 3000, m_PositionSource=0)), ('N', 'v3', vec('NormalVectorNode', 'Normal Vector', 0, 3100)), ('T', 'v3', vec('TangentVectorNode', 'Tangent Vector', 0, 3150)), ('UV1', 'v4', vec('UVNode', 'UV', None, 3200, 'v4', m_OutputChannel=1)), ('UV2', 'v4', vec('UVNode', 'UV', None, 3300, 'v4', m_OutputChannel=2)), ('UV3', 'v4', vec('UVNode', 'UV', None, 3350, 'v4', m_OutputChannel=3))]
        w += [('Time', 'v1', g.node('TimeNode', 'Time', [g.slot('v1', 0, 'Time', True), g.slot('v1', 1, 'Sine Time', True), g.slot('v1', 2, 'Cosine Time', True), g.slot('v1', 3, 'Delta Time', True), g.slot('v1', 4, 'Smooth Delta', True)], -900, 3400))] + [(n, P[n][0], g.node('PropertyNode', 'Property', [g.slot(P[n][0], 0, n, True)], -900, 3500, m_Property=dict(m_Id=[o for o in g.props if o['m_Name'] == n][0]['m_ObjectId']))) for n in vin]
        S = [g.slot(k, i, nm, False) for i, (nm, k, _) in enumerate(w)] + [g.slot('v3', len(w) + i, nm, True) for i, nm in enumerate(('oP', 'oN', 'oT'))]; v = g.node('CustomFunctionNode', fnm + ' (Custom Function)', S, -400, 3000, 1, m_SourceType=0, m_FunctionName=fnm, m_FunctionSource=HL, m_FunctionBody='', m_FunctionSourceUsePragmas=True)
        for i, (_, _, nd) in enumerate(w): g.link(nd, 0, v, i)
        for i in range(3): g.link(v, len(w) + i, vb[i], 0)
    for i, o in enumerate(outs):
        nm, _, b = o[:3]; k = o[3] if len(o) > 3 else o[1]; ex = dict(m_Space=2) if k == 'nor' else dict(m_ColorMode=1) if b == 'Emission' else {}
        q = g.node('BlockNode', 'SurfaceDescription.' + b, [g.slot(k, 0, b, False, m_StageCapability=2, m_ShaderOutputName=b, **ex)], 200, 300 + 60 * i, m_SerializedDescriptor='SurfaceDescription.' + b); fb.append(q); g.link(f, len(ins) + i, q, 0)
    if profile:
        s = g.obj('UnityEditor.Rendering.HighDefinition.DiffusionProfileInputMaterialSlot', m_Id=0, m_DisplayName='Diffusion Profile', m_SlotType=0, m_Hidden=False, m_ShaderOutputName='DiffusionProfileHash', m_StageCapability=2, m_Value=0., m_DefaultValue=0., m_Labels=[], m_DiffusionProfile=dict(selectedEntry=0, popupEntries=[]), m_SerializedDiffusionProfile=json.dumps({'diffusionProfileAsset': {'fileID': 11400000, 'guid': profile, 'type': 2}}, indent=4), m_Version=1)
        fb.append(g.node('BlockNode', 'SurfaceDescription.DiffusionProfileHash', [s], 200, 900, m_SerializedDescriptor='SurfaceDescription.DiffusionProfileHash'))
    st = g.obj(HD + sub); dat = [g.obj(HD + data[0], **data[1]),
        g.obj(HD + 'BuiltinData', m_Distortion=False, m_DistortionMode=0, m_DistortionDepthTest=True, m_AddPrecomputedVelocity=False, m_TransparentWritesMotionVec=False, m_DepthOffset=False, m_ConservativeDepthOffset=False, m_TransparencyFog=True, m_AlphaTestShadow=False, m_BackThenFrontRendering=False, m_TransparentDepthPrepass=False, m_TransparentDepthPostpass=False, m_TransparentPerPixelSorting=False, m_SupportLodCrossFade=False),
        g.obj(HD + 'LightingData', m_NormalDropOffSpace=2, m_BlendPreserveSpecular=True, m_ReceiveDecals=False, m_ReceiveSSR=sss, m_ReceiveSSRTransparent=False, m_SpecularAA=sss, m_SpecularOcclusionMode=1, m_OverrideBakedGI=False),
        g.obj(HD + 'SystemData', m_MaterialNeedsUpdateHash=1, m_SurfaceType=0, m_RenderingPass=1, m_BlendMode=0, m_ZTest=4, m_ZWrite=False, m_TransparentCullMode=2, m_OpaqueCullMode=2, m_SortPriority=0, m_AlphaTest=alpha, m_ExcludeFromTUAndAA=False, m_TransparentDepthPrepass=False, m_TransparentDepthPostpass=False, m_SupportLodCrossFade=False, m_DoubleSidedMode=two, m_DOTSInstancing=False, m_CustomVelocity=False, m_Tessellation=False, m_DebugSymbols=False, m_Version=2)]
    tgt = g.obj(HD + 'HDTarget', m_ActiveSubTarget=dict(m_Id=st['m_ObjectId']), m_Datas=[dict(m_Id=d['m_ObjectId']) for d in dat], m_CustomEditorGUI='', m_SupportVFX=False, m_SupportLineRendering=False); cat = g.obj(SG + 'CategoryData', m_Name='', m_ChildObjectList=[dict(m_Id=p['m_ObjectId']) for p in g.props]); ref = lambda L: [dict(m_Id=o['m_ObjectId']) for o in L]
    top = dict(m_SGVersion=3, m_Type=SG + 'GraphData', m_ObjectId=g.oid(), m_Properties=ref(g.props), m_Keywords=[], m_Dropdowns=[], m_CategoryData=ref([cat]), m_Nodes=ref(g.nodes), m_GroupDatas=[], m_StickyNoteDatas=[], m_Edges=g.edges, m_VertexContext=dict(m_Position=dict(x=600., y=0.), m_Blocks=ref(vb)), m_FragmentContext=dict(m_Position=dict(x=600., y=300.), m_Blocks=ref(fb)),
        m_PreviewData=dict(serializedMesh=dict(m_SerializedMesh='{"mesh":{"instanceID":0}}', m_Guid=''), preventRotation=False), m_Path='DS', m_GraphPrecision=0, m_PreviewMode=2, m_OutputNode=dict(m_Id=''), m_ActiveTargets=ref([tgt]))
    open(D + name + '.shadergraph', 'w').write('\n\n'.join(json.dumps(o, indent=4) for o in [top] + g.O)); print(name, len(g.O), 'objects')

SKINP = '404820c4cf36ad944862fa59c56064f0'   # HDRP's own skin profile
LIT = lambda m: ('HDLitData', dict(m_RayTracing=False, m_MaterialType=m, m_MaterialTypeMask=1 << m, m_RefractionModel=0, m_SSSTransmission=False, m_EnergyConservingSpecular=True, m_ClearCoat=False))
SURF = [('oAlb', 'v3', 'BaseColor', 'rgb'), ('oN', 'v3', 'NormalWS', 'nor'), ('Smooth', 'v1', 'Smoothness'), ('AO', 'v1', 'Occlusion')]
if __name__ == '__main__':
    make('Skin', 'DSSkin', [('ta', 'HeadA'), ('ta', 'HeadN'), ('ta', 'BodyA'), ('ta', 'BodyN'), ('tx', 'Region0'), ('tx', 'Region1'), ('tx', 'Pore', 3), ('tx', 'Stubble'), ('tx', 'Ink'), ('v4', 'Tone'), ('v4', 'Sheet'), ('v4', 'Hair'), ('v4', 'Beard'), ('v4', 'Life'), ('v4', 'Sweat')], SURF + [('Metal', 'v1', 'Metallic'), ('Sss', 'v1', 'SubsurfaceMask')], 'HDLitSubTarget', LIT(0), alpha=False, two=0, profile=SKINP, sss=True)
    make('Hair', 'DSHair', [('tx', 'Cards'), ('v4', 'Hue'), ('v4', 'Tip'), ('v4', 'Style')], [('oAlb', 'v3', 'BaseColor', 'rgb'), ('oN', 'v3', 'NormalWS', 'nor'), ('AO', 'v1', 'Occlusion'), ('Dir', 'v3', 'HairStrandDirection'), ('Trans', 'v3', 'Transmittance', 'rgb'), ('Rim', 'v1', 'RimTransmissionIntensity'), ('Smooth', 'v1', 'Smoothness'), ('Tint', 'v3', 'SpecularTint', 'rgb'), ('Shift', 'v1', 'SpecularShift'), ('Smooth2', 'v1', 'SecondarySmoothness'), ('Tint2', 'v3', 'SecondarySpecularTint', 'rgb'), ('Shift2', 'v1', 'SecondarySpecularShift'), ('Alp', 'v1', 'Alpha'), ('Cut', 'v1', 'AlphaClipThreshold')], 'HairSubTarget', ('HairData', dict(m_MaterialType=0, m_DirectionalFractionMode=0, m_ColorParameterization=0, m_GeometryType=0, m_EnvironmentSamples=1, m_AreaLightSamples=1)))
    make('Cloth', 'DSCloth', [('ta', 'WearN'), ('ta', 'Weave'), ('tx', 'Print'), ('v4', 'ColA'), ('v4', 'ColB'), ('v4', 'ColC'), ('v4', 'ColD'), ('v4', 'Wear')], [SURF[0], SURF[1], ('Spec', 'v3', 'Specular', 'rgb'), SURF[2], SURF[3], ('Alp', 'v1', 'Alpha'), ('Cut', 'v1', 'AlphaClipThreshold')], 'FabricSubTarget', ('FabricData', dict(m_MaterialType=0, m_EnergyConservingSpecular=True, m_Transmission=False, m_SubsurfaceScattering=False)), two=2)
    make('Solid', 'DSSolid', [('tx', 'Tex'), ('ta', 'WearN'), ('ta', 'Weave'), ('v4', 'ColA'), ('v4', 'ColB'), ('v4', 'ColC'), ('v4', 'ColD'), ('v4', 'Wear')], SURF + [('Metal', 'v1', 'Metallic'), ('Emis', 'v3', 'Emission', 'rgb'), ('Alp', 'v1', 'Alpha'), ('Cut', 'v1', 'AlphaClipThreshold')], 'HDLitSubTarget', LIT(1), two=2)
    make('Crowd', 'DSCrowd', [('ta', 'HeadA'), ('tx', 'Cards'), ('tx', 'Bones')], SURF + [('Metal', 'v1', 'Metallic'), ('Alp', 'v1', 'Alpha'), ('Cut', 'v1', 'AlphaClipThreshold')], 'HDLitSubTarget', LIT(1), two=2, vertex=('DSCrowdV', ['Bones']))
    make('EyeBall', 'DSEye', [('tx', 'Iris'), ('tx', 'White'), ('v4', 'Gaze')], SURF + [('Metal', 'v1', 'Metallic')], 'HDLitSubTarget', LIT(1), alpha=False, two=0, sss=True)
