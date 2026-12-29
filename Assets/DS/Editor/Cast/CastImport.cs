using System;
using System.IO;
using System.Linq;
using DS.Cast;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Packs what Tools/Cast painted (Tools/dl/Cast/tex/*.png) into Resources/Cast, and makes the few materials everybody is cut from.
    public static class CastImport
    {
        const string Tex = "Tools/dl/Cast/tex/", Res = "Assets/DS/Resources/Cast/", Sh = "Assets/DS/Art/Cast/Shaders/";

        public static string All() { return Heads() + "; " + Bodies() + "; " + Small(); }
        public static string Heads() { var a = Pack("skinh_a_", 1024, 2048, true); var b = Pack("skinh_n_", 1024, 2048, false); return Save("heads", a, b); }
        public static string Bodies() { var a = Pack("skinb_a_", 2048, 2048, true); var b = Pack("skinb_n_", 1024, 1024, false); return Save("bodies", a, b); }
        public static string Wear() { var a = Pack("wear_n_", 1024, 1024, false); var b = Pack("weave_", 512, 512, false); return Save("wear", a, b); }

        static CastSheets Sheet(string n, bool clear = true)
        {
            Directory.CreateDirectory(Res); string p = Res + n + ".asset"; var s = AssetDatabase.LoadAssetAtPath<CastSheets>(p); if (!s) { s = ScriptableObject.CreateInstance<CastSheets>(); AssetDatabase.CreateAsset(s, p); }
            if (clear) foreach (var o in AssetDatabase.LoadAllAssetsAtPath(p)) if (o != s) { AssetDatabase.RemoveObjectFromAsset(o); UnityEngine.Object.DestroyImmediate(o, true); } return s;
        }
        static string Save(string n, Texture2DArray a, Texture2DArray b)
        { var s = Sheet(n); s.a = a; s.b = b; AssetDatabase.AddObjectToAsset(a, s); AssetDatabase.AddObjectToAsset(b, s); EditorUtility.SetDirty(s); AssetDatabase.SaveAssetIfDirty(s); return n + " " + a.depth; }

        static Texture2D Load(string file, int w, int h, bool srgb, TextureFormat f)
        {
            var t = new Texture2D(2, 2, TextureFormat.RGBA32, true, !srgb); t.LoadImage(File.ReadAllBytes(file)); if (w == 0) { w = t.width; h = t.height; }
            if (t.width != w || t.height != h)
            {
                var rt = RenderTexture.GetTemporary(w, h, 0, RenderTextureFormat.ARGB32, srgb ? RenderTextureReadWrite.sRGB : RenderTextureReadWrite.Linear); Graphics.Blit(t, rt); UnityEngine.Object.DestroyImmediate(t);
                t = new Texture2D(w, h, TextureFormat.RGBA32, true, !srgb); RenderTexture.active = rt; t.ReadPixels(new Rect(0, 0, w, h), 0, 0); t.Apply(true); RenderTexture.active = null; RenderTexture.ReleaseTemporary(rt);
            }
            EditorUtility.CompressTexture(t, f, UnityEditor.TextureCompressionQuality.Fast); t.filterMode = FilterMode.Trilinear; t.anisoLevel = 8; return t;
        }
        static Texture2DArray Pack(string prefix, int w, int h, bool srgb)
        {
            var files = Directory.GetFiles(Tex, prefix + "*.png").OrderBy(x => x, StringComparer.Ordinal).ToArray(); if (files.Length == 0) throw new Exception("nothing painted: " + prefix);
            var arr = new Texture2DArray(w, h, files.Length, TextureFormat.BC7, true, !srgb) { name = prefix.Trim('_'), wrapMode = TextureWrapMode.Repeat, filterMode = FilterMode.Trilinear, anisoLevel = 8 };
            for (int i = 0; i < files.Length; i++) { var t = Load(files[i], w, h, srgb, TextureFormat.BC7); for (int m = 0; m < t.mipmapCount; m++) arr.SetPixelData(t.GetPixelData<byte>(m), m, i); UnityEngine.Object.DestroyImmediate(t); }
            arr.Apply(false, true); return arr;
        }

        static readonly (string n, bool srgb)[] Single = { ("region0", false), ("region1", false), ("pore", false), ("stubble", false), ("hair", false), ("hair2", false), ("lash", false), ("ink", false), ("teeth", true), ("tongue", true), ("sclera", true), ("iris_brown", true), ("iris_hazel", true), ("iris_blue", true), ("iris_green", true), ("iris_grey", true), ("iris_dark", true) };

        // the loose textures and the materials
        public static string Small()
        {
            if (!AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "heads.asset")) Heads(); if (!AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "bodies.asset")) Bodies(); if (!AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "wear.asset")) Wear(); var s = Sheet("small"); var heads = AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "heads.asset"); var bodies = AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "bodies.asset"); var wear = AssetDatabase.LoadAssetAtPath<CastSheets>(Res + "wear.asset");
            s.tex = Directory.GetFiles(Tex, "print_*.png").Select(f => Path.GetFileNameWithoutExtension(f)).Select(n => (n, true)).Concat(Single).Where(q => File.Exists(Tex + q.Item1 + ".png")).Select(q => { var t = Load(Tex + q.Item1 + ".png", 0, 0, q.Item2, TextureFormat.BC7); t.name = q.Item1; t.wrapMode = q.Item1.StartsWith("iris") || q.Item1 == "sclera" || q.Item1.StartsWith("print") ? TextureWrapMode.Clamp : TextureWrapMode.Repeat; AssetDatabase.AddObjectToAsset(t, s); return t; }).ToArray();
            Texture2D X(string n) => s.tex.FirstOrDefault(t => t.name == n); Shader G(string n) => AssetDatabase.LoadAssetAtPath<Shader>(Sh + n + ".shadergraph");
            Material M(string n, Shader sh, Action<Material> set) { if (!sh) throw new Exception("no shader for " + n); var m = new Material(sh) { name = n }; set(m); m.enableInstancing = true; HDMaterial.ValidateMaterial(m); AssetDatabase.AddObjectToAsset(m, s); return m; }
            var skin = M("Skin", G("Skin"), m => { m.SetTexture("_HeadA", heads.a); m.SetTexture("_HeadN", heads.b); m.SetTexture("_BodyA", bodies.a); m.SetTexture("_BodyN", bodies.b); m.SetTexture("_Region0", X("region0")); m.SetTexture("_Region1", X("region1")); m.SetTexture("_Pore", X("pore")); m.SetTexture("_Stubble", X("stubble")); m.SetTexture("_Ink", X("ink")); });
            void Two(Material m, int mode) { m.SetFloat("_AlphaCutoffEnable", 1); m.SetFloat("_DoubleSidedEnable", 1); m.SetFloat("_DoubleSidedNormalMode", mode); }
            var hair = M("Hair", G("Hair"), m => { m.SetTexture("_Cards", X("hair")); Two(m, 2); }); var lash = M("Lash", G("Hair"), m => { m.SetTexture("_Cards", X("lash")); m.SetVector("_Style", new Vector4(.3f, 0, 0, 1)); m.SetVector("_Tip", new Vector4(0, 0, 0, .9f)); Two(m, 2); });
            void Weave(Material m) { if (wear) { m.SetTexture("_WearN", wear.a); m.SetTexture("_Weave", wear.b); } }
            var cloth = M("Cloth", G("Cloth"), m => { Weave(m); Two(m, 2); }); var solid = M("Solid", G("Solid"), m => { Weave(m); Two(m, 2); });
            Material Print(string n, Texture2D t, Color c) => M(n, G("Solid"), m => { m.SetTexture("_Tex", t); m.SetVector("_ColA", c); m.SetVector("_Wear", new Vector4(1, 0, 0, 0)); }); var teeth = Print("teeth", X("teeth"), new Color(.62f, .56f, .47f, .70f)); var tongue = Print("tongue", X("tongue"), new Color(.55f, .34f, .33f, .62f));
            var eye = M("Eye", G("EyeBall"), m => { m.SetTexture("_White", X("sclera")); m.SetTexture("_Iris", X("iris_brown")); m.SetVector("_Gaze", new Vector4(.34f, 1, 0, 0)); });
            s.mats = new[] { skin, hair, lash, cloth, solid, teeth, tongue, eye }; var prof = UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>("Packages/com.unity.render-pipelines.high-definition/Runtime/RenderPipelineResources/SkinDiffusionProfile.asset"));
            s.other = new UnityEngine.Object[] { AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>("Packages/com.unity.render-pipelines.high-definition/Runtime/RenderPipelineResources/SkinDiffusionProfile.asset"), AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>("Packages/com.unity.render-pipelines.high-definition/Runtime/RenderPipelineResources/ScleraDiffusionProfile 25mm.asset"), AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>("Packages/com.unity.render-pipelines.high-definition/Runtime/RenderPipelineResources/IrisDiffusionProfile 25mm.asset") }; UnityEngine.Object.DestroyImmediate(prof);
            EditorUtility.SetDirty(s); AssetDatabase.SaveAssetIfDirty(s); return "small " + s.tex.Length + " textures, " + s.mats.Length + " materials";
        }
    }
}
