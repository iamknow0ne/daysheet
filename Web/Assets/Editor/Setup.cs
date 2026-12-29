using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace DS.WebEd
{
    // The web project's own settings, written by code so that nobody has to click them together again.
    public static class Setup
    {
        const string A = "Assets/Settings/";
        public static void Run()
        {
            Directory.CreateDirectory("Assets/Settings"); Directory.CreateDirectory("Assets/Scenes"); var rend = AssetDatabase.LoadAssetAtPath<UniversalRendererData>(A + "Renderer.asset"); if (rend == null) { rend = ScriptableObject.CreateInstance<UniversalRendererData>(); AssetDatabase.CreateAsset(rend, A + "Renderer.asset"); ResourceReloader.ReloadAllNullIn(rend, UniversalRenderPipelineAsset.packagePath); }
            var o = new SerializedObject(rend); Put(o, "m_RenderingMode", 0); Put(o, "m_DepthPrimingMode", 0); Put(o, "m_AccurateGbufferNormals", 0); Put(o, "m_IntermediateTextureMode", 0); o.ApplyModifiedPropertiesWithoutUndo(); if (rend.postProcessData == null) rend.postProcessData = AssetDatabase.LoadAssetAtPath<PostProcessData>(UniversalRenderPipelineAsset.packagePath + "/Runtime/Data/PostProcessData.asset"); EditorUtility.SetDirty(rend);
            var pipe = AssetDatabase.LoadAssetAtPath<UniversalRenderPipelineAsset>(A + "Pipeline.asset"); if (pipe == null) { pipe = UniversalRenderPipelineAsset.Create(rend); AssetDatabase.CreateAsset(pipe, A + "Pipeline.asset"); }
            o = new SerializedObject(pipe); Put(o, "m_SupportsHDR", 1); Put(o, "m_HDRColorBufferPrecision", 0); Put(o, "m_MSAA", 4); Put(o, "m_RequireDepthTexture", 0); Put(o, "m_RequireOpaqueTexture", 0); Put(o, "m_MainLightRenderingMode", 1); Put(o, "m_MainLightShadowsSupported", 1); Put(o, "m_MainLightShadowmapResolution", 2048); Put(o, "m_AdditionalLightsRenderingMode", 1); Put(o, "m_AdditionalLightsPerObjectLimit", 6); Put(o, "m_AdditionalLightShadowsSupported", 0); Put(o, "m_ShadowDistance", 38f); Put(o, "m_ShadowCascadeCount", 1); Put(o, "m_SoftShadowsSupported", 1); Put(o, "m_UseSRPBatcher", 1); Put(o, "m_SupportsDynamicBatching", 0); Put(o, "m_MixedLightingSupported", 0); Put(o, "m_ColorGradingMode", 1); Put(o, "m_ColorGradingLutSize", 32); Put(o, "m_SupportsLightCookies", 0); Put(o, "m_SupportsLightLayers", 0); o.ApplyModifiedPropertiesWithoutUndo(); EditorUtility.SetDirty(pipe);
            GraphicsSettings.defaultRenderPipeline = pipe; for (int i = 0; i < QualitySettings.names.Length; i++) { QualitySettings.SetQualityLevel(i, false); QualitySettings.renderPipeline = pipe; QualitySettings.vSyncCount = 1; QualitySettings.skinWeights = SkinWeights.FourBones; QualitySettings.anisotropicFiltering = AnisotropicFiltering.Enable; QualitySettings.globalTextureMipmapLimit = 0; }
            var w = NamedBuildTarget.WebGL; PlayerSettings.companyName = "hostin"; PlayerSettings.productName = "Day Sheet"; PlayerSettings.colorSpace = ColorSpace.Linear; PlayerSettings.runInBackground = true; PlayerSettings.SplashScreen.show = false; PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.WebGL, false); PlayerSettings.SetGraphicsAPIs(BuildTarget.WebGL, new[] { GraphicsDeviceType.OpenGLES3 });
            PlayerSettings.SetManagedStrippingLevel(w, ManagedStrippingLevel.Low); PlayerSettings.SetIl2CppCodeGeneration(w, Il2CppCodeGeneration.OptimizeSize); PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled; PlayerSettings.WebGL.exceptionSupport = WebGLExceptionSupport.ExplicitlyThrownExceptionsOnly; PlayerSettings.WebGL.dataCaching = false; PlayerSettings.WebGL.nameFilesAsHashes = false; PlayerSettings.WebGL.initialMemorySize = 256; PlayerSettings.WebGL.maximumMemorySize = 2048; PlayerSettings.WebGL.memoryGrowthMode = WebGLMemoryGrowthMode.Geometric; PlayerSettings.WebGL.powerPreference = WebGLPowerPreference.HighPerformance; PlayerSettings.WebGL.template = "PROJECT:DaySheet"; PlayerSettings.gcIncremental = true; Debug.Log("WEB skinning on the graphics chip: " + PlayerSettings.gpuSkinning + " " + PlayerSettings.meshDeformation); PlayerSettings.gpuSkinning = true; PlayerSettings.stripUnusedMeshComponents = false;
            foreach (var n in new[] { "webWasm2023", "webGLWebAssemblyBigInt" }) { var ps = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/ProjectSettings.asset")[0]); var q = ps.FindProperty(n); if (q != null) { if (q.propertyType == SerializedPropertyType.Boolean) q.boolValue = true; else q.intValue = 1; } var ih = ps.FindProperty("activeInputHandler"); if (ih != null) ih.intValue = 1; ps.ApplyModifiedPropertiesWithoutUndo(); }
            // Shaders that only code asks for by name have to be named here, or they are left out of the page.
            var gs = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/GraphicsSettings.asset")[0]); var l = gs.FindProperty("m_AlwaysIncludedShaders"); foreach (var n in new[] { "DS/Lit", "DS/Sky", "DS/Beam", "DS/Rain", "DS/Glass", "DS/Blob", "DS/Meter", "TextMeshPro/Distance Field", "TextMeshPro/Mobile/Distance Field", "UI/Default", "Sprites/Default" }) { var s = Shader.Find(n); if (s == null) { Debug.Log("WEB no shader " + n); continue; } if (Enumerable.Range(0, l.arraySize).Any(i => l.GetArrayElementAtIndex(i).objectReferenceValue == s)) continue; l.InsertArrayElementAtIndex(l.arraySize); l.GetArrayElementAtIndex(l.arraySize - 1).objectReferenceValue = s; } gs.ApplyModifiedPropertiesWithoutUndo();
            AssetDatabase.SaveAssets(); Debug.Log("WEB settings written");
        }
        static void Put(SerializedObject o, string n, object v) { var p = o.FindProperty(n); if (p == null) { Debug.Log("WEB no setting " + n); return; } if (v is float f) p.floatValue = f; else if (p.propertyType == SerializedPropertyType.Boolean) p.boolValue = (int)v != 0; else if (p.propertyType == SerializedPropertyType.Enum) p.intValue = (int)v; else p.intValue = (int)v; }
    }
}
