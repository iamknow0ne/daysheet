using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Naming rules, so textures, models and sounds arrive set up the same way.
    //   _d colour, _n normal, _m HDRP mask (metal, occlusion, detail, smoothness), _h height, _e light. Folder "Cards": cut-out. Folder "Rigged": keeps its skeleton.
    class ImportRules : AssetPostprocessor
    {
        bool Ours => assetPath.StartsWith("Assets/DS/");
        void OnPreprocessTexture()
        {
            if (!Ours) return; var t = (TextureImporter)assetImporter; string p = assetPath.ToLowerInvariant(), n = Path.GetFileNameWithoutExtension(p);
            if (n.EndsWith("_n") || n.Contains("normal")) t.textureType = TextureImporterType.NormalMap; else if (n.EndsWith("_m") || n.EndsWith("_h") || n.EndsWith("_ao") || n.EndsWith("_r")) t.sRGBTexture = false;
            t.maxTextureSize = p.Contains("/4k/") ? 4096 : 2048; t.anisoLevel = 8; t.mipmapEnabled = !p.Contains("/ui/"); t.streamingMipmaps = t.mipmapEnabled; t.textureCompression = TextureImporterCompression.CompressedHQ;
            if (p.Contains("/cards/")) { t.alphaIsTransparency = true; t.mipMapsPreserveCoverage = true; t.alphaTestReferenceValue = .4f; }
            if (p.Contains("/ui/")) { t.alphaIsTransparency = true; t.textureType = TextureImporterType.Sprite; }
        }
        void OnPreprocessModel()
        {
            if (!Ours) return; var m = (ModelImporter)assetImporter; m.importCameras = m.importLights = false; m.isReadable = true; m.materialImportMode = ModelImporterMaterialImportMode.ImportViaMaterialDescription;
            if (!assetPath.Contains("/Rigged/")) { m.animationType = ModelImporterAnimationType.None; m.importAnimation = false; m.generateSecondaryUV = false; }
        }
        void OnPreprocessAudio()
        {
            if (!Ours) return; var a = (AudioImporter)assetImporter; var s = a.defaultSampleSettings; bool bed = assetPath.Contains("/Bed/") || assetPath.Contains("/Music/");
            s.compressionFormat = bed ? AudioCompressionFormat.Vorbis : AudioCompressionFormat.ADPCM; s.loadType = bed ? AudioClipLoadType.Streaming : AudioClipLoadType.DecompressOnLoad; a.defaultSampleSettings = s;
        }
    }

    public static class Setup
    {
        public const string Scene = "Assets/DS/Scenes/Game.unity";

        // Layers, names and the one scene. Safe to run again: it keeps a scene that exists.
        public static string All()
        {
            var tm = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/TagManager.asset")[0]); var ly = tm.FindProperty("layers");
            string[] names = { "Ground", "Prop", "Actor", "Use", "Zone" }; for (int i = 0; i < names.Length; i++) ly.GetArrayElementAtIndex(6 + i).stringValue = names[i];
            tm.ApplyModifiedProperties(); Physics.IgnoreLayerCollision(Layer.Actor, Layer.Actor, true); Physics.IgnoreLayerCollision(Layer.Zone, Layer.Ground, true); Physics.IgnoreLayerCollision(Layer.Zone, Layer.Prop, true);
            PlayerSettings.productName = "Day Sheet"; PlayerSettings.companyName = "iamknow0ne"; PlayerSettings.bundleVersion = "0.1.0"; PlayerSettings.runInBackground = true; PlayerSettings.colorSpace = ColorSpace.Linear;
            PlayerSettings.SetApplicationIdentifier(UnityEditor.Build.NamedBuildTarget.Standalone, "games.iamknow0ne.daysheet"); PlayerSettings.insecureHttpOption = InsecureHttpOption.AlwaysAllowed;    // the local model answers on plain http on this Mac
            if (!File.Exists(Scene)) NewScene(); else EditorSceneManager.OpenScene(Scene);
            EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(Scene, true) }; AssetDatabase.SaveAssets(); return "set up";
        }

        static void NewScene()
        {
            var sc = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene); var c = new GameObject("Main Camera") { tag = "MainCamera" }; var cam = c.AddComponent<Camera>(); cam.fieldOfView = 62; cam.nearClipPlane = .04f; cam.farClipPlane = 400;
            var h = c.AddComponent<HDAdditionalCameraData>(); h.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; h.TAAQuality = HDAdditionalCameraData.TAAQualityLevel.High; h.allowDynamicResolution = true;
            c.AddComponent<AudioListener>(); c.transform.position = new Vector3(0, 1.65f, 0); foreach (var n in new[] { "Bus", "Street", "Venue", "Light", "People" }) new GameObject(n);
            Directory.CreateDirectory("Assets/DS/Scenes"); EditorSceneManager.SaveScene(sc, Scene);
        }
    }
}
