using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace DS.WebEd
{
    // Packets and page. build.sh calls this and then packs what comes out.
    public static class BuildWeb
    {
        const string Made = "Assets/Made/Files/", Scene = "Assets/Scenes/Game.unity";
        public static void Run() { var a = Environment.GetCommandLineArgs(); Setup.Run(); bool ok = true; if (!a.Contains("-ds.pageonly")) { ok = Packets(a.Contains("-ds.phone")); if (a.Contains("-ds.phone")) { EditorUserBuildSettings.webGLBuildSubtarget = WebGLTextureSubtarget.DXT; if (!ok) EditorApplication.Exit(4); return; } } if (ok && !a.Contains("-ds.packetsonly")) ok = Page(a.Contains("-ds.dev")); if (!ok) EditorApplication.Exit(4); }

        // One scene with nothing in it but an eye.
        public static void Stage()
        {
            EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single); var c = new GameObject("Main Camera") { tag = "MainCamera" }.AddComponent<Camera>(); c.gameObject.AddComponent<AudioListener>(); c.nearClipPlane = .03f; c.farClipPlane = 420; c.fieldOfView = 68; c.clearFlags = CameraClearFlags.Skybox; c.allowMSAA = true; c.allowHDR = true; var d = c.gameObject.AddComponent<UniversalAdditionalCameraData>(); d.renderPostProcessing = true; d.renderShadows = true; d.volumeLayerMask = 1; d.requiresColorOption = CameraOverrideOption.Off; d.requiresDepthOption = CameraOverrideOption.Off;
            Directory.CreateDirectory("Assets/Settings"); string f = "Assets/Settings/Film.asset"; var p = AssetDatabase.LoadAssetAtPath<VolumeProfile>(f); if (p == null) { p = ScriptableObject.CreateInstance<VolumeProfile>(); AssetDatabase.CreateAsset(p, f); } T Add<T>() where T : VolumeComponent { if (p.TryGet<T>(out var q)) return q; q = p.Add<T>(true); q.name = typeof(T).Name; AssetDatabase.AddObjectToAsset(q, p); return q; }
            var tone = Add<Tonemapping>(); tone.mode.Override(TonemappingMode.ACES); var bloom = Add<Bloom>(); bloom.intensity.Override(.42f); bloom.scatter.Override(.62f); bloom.threshold.Override(.95f); bloom.clamp.Override(24); bloom.highQualityFiltering.Override(false); bloom.maxIterations.Override(5); var vig = Add<Vignette>(); vig.intensity.Override(.22f); vig.smoothness.Override(.5f); var col = Add<ColorAdjustments>(); col.contrast.Override(-3); col.saturation.Override(-5); col.postExposure.Override(.25f); var grain = Add<FilmGrain>(); grain.type.Override(FilmGrainLookup.Thin1); grain.intensity.Override(.16f); EditorUtility.SetDirty(p); foreach (var x in p.components) EditorUtility.SetDirty(x);
            new GameObject("Packets").AddComponent<WebBoot>(); new GameObject("ask").AddComponent<WebAsk>(); var v = new GameObject("Film").AddComponent<Volume>(); v.isGlobal = true; v.sharedProfile = p; RenderSettings.fog = false; RenderSettings.ambientMode = AmbientMode.Flat; RenderSettings.ambientLight = Color.black; EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene(), Scene); AssetDatabase.SaveAssets();
        }

        // Which files travel together. The names inside are the ones the scripts ask for ("Show/Gear/Guitar7").
        static bool Packets(bool phone)
        {
            EditorUserBuildSettings.webGLBuildSubtarget = phone ? WebGLTextureSubtarget.ASTC : WebGLTextureSubtarget.DXT; string to = phone ? "Build/phone" : "Build/packets"; Directory.CreateDirectory(to); var l = new List<AssetBundleBuild>(); void Add(string name, params string[] what) { var f = what.SelectMany(w => Directory.Exists(Made + w) ? Directory.GetFiles(Made + w, "*", SearchOption.AllDirectories) : File.Exists(Made + w) ? new[] { Made + w } : new string[0]).Where(x => !x.EndsWith(".meta") && !x.EndsWith(".DS_Store")).Select(x => x.Replace('\\', '/')).ToArray(); if (f.Length == 0) return; l.Add(new AssetBundleBuild { assetBundleName = name, assetNames = f, addressableNames = f.Select(x => Path.ChangeExtension(x.Substring(Made.Length), null)).ToArray() }); }
            Add("cast", "Cast/small.asset", "Cast/crowd.asset"); Add("wear", "Cast/parts", "Cast/kit.bytes", "Cast/motion.bytes", "Cast/walks.bytes"); if (phone) { var c = l[0]; for (int i = 0; i < c.assetNames.Length; i++) { string q = c.assetNames[i].Replace(Made, Goods.Phone); if (File.Exists(q)) c.assetNames[i] = q; } l[0] = c; } Add("bus", "Set/Bus.prefab"); Add("show", "Show/Gear", "Show/Mat"); Add("sound", "Show/Fx", "Show/Shots", "Show/Bed", "Show/Music"); Add("paris", "Set/Street.prefab", "Set/Venue.prefab", "Play/Nav.asset"); if (Directory.Exists(Made + "Sites")) foreach (var f in Directory.GetFiles(Made + "Sites", "*.prefab")) { string id = Path.GetFileNameWithoutExtension(f); Add(id, "Sites/" + id + ".prefab", "Sites/" + id + "_nav.asset"); }
            // Pictures that more than one place uses travel once, in a packet of their own.
            bool Shares(AssetBundleBuild b) => b.assetBundleName != "cast" && b.assetBundleName != "wear" && b.assetBundleName != "sound"; HashSet<string> Pictures(AssetBundleBuild b) => new HashSet<string>(AssetDatabase.GetDependencies(b.assetNames, true).Where(f => AssetDatabase.GetMainAssetTypeAtPath(f) is Type t && typeof(Texture).IsAssignableFrom(t) && !f.StartsWith("Packages/"))); var worn = new HashSet<string>(l.Where(b => !Shares(b)).SelectMany(Pictures)); var used = l.Where(Shares).SelectMany(Pictures).GroupBy(f => f).Where(g => g.Count() > 1 && !worn.Contains(g.Key)).Select(g => g.Key).ToArray(); if (used.Length > 0) l.Add(new AssetBundleBuild { assetBundleName = "stuff", assetNames = used, addressableNames = used }); Debug.Log("WEB " + used.Length + " pictures are shared");
            var m = BuildPipeline.BuildAssetBundles(to, l.ToArray(), BuildAssetBundleOptions.UncompressedAssetBundle | BuildAssetBundleOptions.StrictMode, BuildTarget.WebGL); if (m == null) { Debug.Log("WEB packets FAILED"); return false; } foreach (var b in l) Debug.Log("WEB packet " + (phone ? "for phones " : "") + b.assetBundleName + " " + (new FileInfo(to + "/" + b.assetBundleName).Length / 1048576f).ToString("0.0") + " MB"); return true;
        }

        static bool Page(bool dev)
        {
            Stage(); PlayerSettings.WebGL.exceptionSupport = dev ? WebGLExceptionSupport.FullWithStacktrace : WebGLExceptionSupport.ExplicitlyThrownExceptionsOnly; var r = BuildPipeline.BuildPlayer(new BuildPlayerOptions { scenes = new[] { Scene }, locationPathName = "Build/web", target = BuildTarget.WebGL, options = BuildOptions.None, assetBundleManifestPath = "Build/packets/packets.manifest" }); var s = r.summary; Debug.Log("WEB page " + s.result + ", " + s.totalErrors + " errors, " + (s.totalSize >> 20) + " MB, " + (int)s.totalTime.TotalSeconds + " s");
            foreach (var st in r.steps) foreach (var q in st.messages) if (q.type == LogType.Error || q.type == LogType.Exception) Debug.Log("WEB ! " + q.content.Split('\n')[0]); var big = r.packedAssets.SelectMany(p => p.contents).GroupBy(c => c.sourceAssetPath).Select(g => (g.Key, g.Sum(c => (long)c.packedSize))).OrderByDescending(q => q.Item2).Take(25); Debug.Log("WEB largest: " + string.Join(", ", big.Select(q => Path.GetFileName(q.Key) + " " + (q.Item2 / 1048576f).ToString("0.0")))); return s.result == BuildResult.Succeeded;
        }
    }
}
