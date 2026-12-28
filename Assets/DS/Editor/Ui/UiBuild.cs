using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using TMPro;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.TextCore.LowLevel;

namespace DS.Ed
{
    // Interface pictures: one sprite each, with mip maps, because a sheet of paper is shown smaller than it was painted.
    class UiImport : AssetPostprocessor
    {
        public override int GetPostprocessOrder() => 10;
        void OnPreprocessTexture()
        {
            if (!assetPath.StartsWith("Assets/DS/Resources/Ui/")) return; var t = (TextureImporter)assetImporter; t.textureType = TextureImporterType.Sprite; t.spriteImportMode = SpriteImportMode.Single; t.mipmapEnabled = true; t.streamingMipmaps = false; t.wrapMode = TextureWrapMode.Clamp; t.filterMode = FilterMode.Trilinear; t.anisoLevel = 1; t.maxTextureSize = 4096; t.npotScale = TextureImporterNPOTScale.None;
            var s = new TextureImporterSettings(); t.ReadTextureSettings(s); s.spriteMeshType = SpriteMeshType.FullRect; s.spriteExtrude = 0; t.SetTextureSettings(s);
        }
    }

    // Everything of the interface that has to exist as an asset: letters, the phone, the test room.
    public static class UiBuild
    {
        const string Out = "Assets/DS/Resources/Ui/", Fonts = "Assets/DS/Art/Ui/Fonts/";

        [MenuItem("Day Sheet/Ui/Build all")] static void Menu() => All();
        public static string All() => Letters() + ", " + PhonePrefab() + ", " + Room();

        // ---- letters
        static string Signs() { var b = new StringBuilder(); for (int c = 32; c < 127; c++) b.Append((char)c); for (int c = 160; c < 384; c++) b.Append((char)c); b.Append("‘’‚“”„…–—•€™←→−×½ƒ‹›ŒœŸ√≈≠≤≥◊°²³"); return b.ToString(); }
        public static string Letters()
        {
            Directory.CreateDirectory(Out + "Fonts"); int n = 0; foreach (var (name, size, pad, atlas) in new[] { ("Os", 84, 9, 2048), ("OsStrong", 84, 9, 2048), ("Print", 84, 9, 2048), ("PrintStrong", 84, 9, 2048), ("PrintBig", 100, 10, 2048), ("Pen", 84, 9, 2048), ("Marker", 90, 9, 2048), ("Signs", 116, 12, 1024) }) { Font_(name, size, pad, atlas); n++; }
            AssetDatabase.SaveAssets(); var set = Resources.Load<TMP_Settings>("TMP Settings"); if (set != null) { var so = new SerializedObject(set); so.FindProperty("m_defaultFontAsset").objectReferenceValue = AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(Out + "Fonts/Os.asset"); so.ApplyModifiedProperties(); EditorUtility.SetDirty(set); AssetDatabase.SaveAssets(); } return n + " fonts";
        }
        static void Font_(string name, int size, int pad, int atlas)
        {
            var src = AssetDatabase.LoadAssetAtPath<Font>(Fonts + name + ".ttf"); if (src == null) throw new Exception("no font " + name); var f = TMP_FontAsset.CreateFontAsset(src, size, pad, GlyphRenderMode.SDFAA, atlas, atlas, AtlasPopulationMode.Dynamic, false); f.name = name; string s = Signs(); if (name == "Signs") { var b = new StringBuilder(" "); for (int c = 0xE000; c < 0xE060; c++) b.Append((char)c); s = b.ToString(); } f.TryAddCharacters(s, out string missing); f.atlasPopulationMode = AtlasPopulationMode.Static;
            string path = Out + "Fonts/" + name + ".asset"; AssetDatabase.DeleteAsset(path); AssetDatabase.CreateAsset(f, path); f.atlasTexture.name = name + " atlas"; f.material.name = name + " letters"; if (name == "Pen") f.material.SetFloat("_FaceDilate", .13f); AssetDatabase.AddObjectToAsset(f.atlasTexture, f); AssetDatabase.AddObjectToAsset(f.material, f); EditorUtility.SetDirty(f); Debug.Log($"[Ui] {name}: {f.characterTable.Count} signs, without {missing?.Length ?? 0}");
        }

        // ---- the phone
        // A slab with round corners and a soft edge, seen from -Z.
        static Mesh Slab(float w, float h, float d, float corner, float soft, string name)
        {
            var v = new List<Vector3>(); var t = new List<int>(); var loops = new List<(float inset, float z)>(); const int arc = 10, side = 6; for (int i = 0; i <= side; i++) { float a = i / (float)side * Mathf.PI / 2; loops.Add((soft * (1 - Mathf.Sin(a)), -d / 2 + soft * (1 - Mathf.Cos(a)))); } for (int i = side; i >= 0; i--) { var (n, z) = loops[i]; loops.Add((n, -z)); }
            foreach (var (n, z) in loops) for (int c = 0; c < 4; c++) for (int i = 0; i <= arc; i++) { float a = (c + i / (float)arc) * Mathf.PI / 2, r = Mathf.Max(.0004f, corner - n); float cx = (c == 0 || c == 3 ? 1 : -1) * (w / 2 - corner), cy = (c < 2 ? 1 : -1) * (h / 2 - corner); v.Add(new Vector3(cx + Mathf.Cos(a) * r, cy + Mathf.Sin(a) * r, z)); }
            int m = 4 * (arc + 1); for (int l = 0; l < loops.Count - 1; l++) for (int i = 0; i < m; i++) { int j = (i + 1) % m, a = l * m + i, b = l * m + j, c2 = a + m, e = b + m; t.AddRange(new[] { a, c2, b, b, c2, e }); }
            void Cap(int l, bool front) { int s = v.Count; for (int i = 0; i < m; i++) v.Add(v[l * m + i]); for (int i = 1; i < m - 1; i++) t.AddRange(front ? new[] { s, s + i + 1, s + i } : new[] { s, s + i, s + i + 1 }); } Cap(0, true); Cap(loops.Count - 1, false); var q = new Mesh { name = name }; q.SetVertices(v); q.SetTriangles(t, 0); q.RecalculateNormals(); q.RecalculateBounds(); return q;
        }
        static Mesh Glass(float w, float h, float corner)
        {
            var v = new List<Vector3> { Vector3.zero }; var uv = new List<Vector2> { new Vector2(.5f, .5f) }; var t = new List<int>(); const int arc = 14; for (int c = 0; c < 4; c++) for (int i = 0; i <= arc; i++) { float a = (c + i / (float)arc) * Mathf.PI / 2; var p = new Vector3((c == 0 || c == 3 ? 1 : -1) * (w / 2 - corner) + Mathf.Cos(a) * corner, (c < 2 ? 1 : -1) * (h / 2 - corner) + Mathf.Sin(a) * corner); v.Add(p); uv.Add(new Vector2(p.x / w + .5f, p.y / h + .5f)); }
            int m = v.Count - 1; for (int i = 0; i < m; i++) t.AddRange(new[] { 0, 1 + (i + 1) % m, 1 + i }); var q = new Mesh { name = "glass" }; q.SetVertices(v); q.SetUVs(0, uv); q.SetTriangles(t, 0); q.RecalculateNormals(); q.RecalculateTangents(); q.RecalculateBounds(); return q;
        }
        static Material Mat(string file, string shader, Action<Material> set) { string p = "Assets/DS/Art/Ui/" + file + ".mat"; var m = AssetDatabase.LoadAssetAtPath<Material>(p); if (m == null) { m = new Material(Shader.Find(shader)); AssetDatabase.CreateAsset(m, p); } set(m); HDMaterial.ValidateMaterial(m); EditorUtility.SetDirty(m); return m; }

        public static string PhonePrefab()
        {
            Directory.CreateDirectory("Assets/DS/Art/Ui"); string mp = "Assets/DS/Art/Ui/Phone meshes.asset"; AssetDatabase.DeleteAsset(mp); const float w = .0669f, h = .1448f; var shell = Slab(.0752f, .1555f, .0098f, .0125f, .0030f, "case"); var front = Slab(.0708f, .1500f, .0022f, .0098f, .0008f, "front"); var glass = Glass(w, h, .0078f); var lensM = Slab(.0190f, .0330f, .0022f, .0060f, .0009f, "lens plate"); AssetDatabase.CreateAsset(shell, mp); foreach (var m in new[] { front, glass, lensM }) AssetDatabase.AddObjectToAsset(m, mp);
            var rubber = Mat("Phone case", "HDRP/Lit", m => { m.SetColor("_BaseColor", K.Hex("23282A")); m.SetFloat("_Smoothness", .32f); m.SetFloat("_Metallic", 0); }); var black = Mat("Phone front", "HDRP/Lit", m => { m.SetColor("_BaseColor", K.Hex("060607")); m.SetFloat("_Smoothness", .9f); }); var screen = Mat("Phone screen", "HDRP/Unlit", m => { m.SetColor("_UnlitColor", Color.white); HDMaterial.SetRenderingPass(m, HDMaterial.RenderingPass.AfterPostProcess); });
            var root = new GameObject("Phone"); GameObject Part(string n, Mesh mesh, Material mat, Vector3 at) { var g = new GameObject(n); g.transform.SetParent(root.transform, false); g.transform.localPosition = at; g.AddComponent<MeshFilter>().sharedMesh = mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterial = mat; r.shadowCastingMode = ShadowCastingMode.On; return g; }
            Part("case", shell, rubber, Vector3.zero); Part("front", front, black, new Vector3(0, 0, -.0046f)); Part("lens plate", lensM, black, new Vector3(-.0220f, .0540f, .0052f)); var gl = Part("glass", glass, screen, new Vector3(0, 0, -.00575f)); gl.GetComponent<MeshRenderer>().shadowCastingMode = ShadowCastingMode.Off; var lamp = new GameObject("glow"); lamp.transform.SetParent(root.transform, false); lamp.transform.localPosition = new Vector3(0, 0, -.06f); var li = lamp.AddComponent<Light>(); li.type = LightType.Point; li.range = 1.2f; li.shadows = LightShadows.None; lamp.AddComponent<HDAdditionalLightData>(); li.lightUnit = LightUnit.Lumen; li.intensity = 9; li.color = new Color(.82f, .9f, 1);
            var b = root.AddComponent<PhoneBody>(); b.glass = gl.transform; b.size = new Vector2(w, h); b.face = gl.GetComponent<Renderer>(); b.glow = li; Directory.CreateDirectory(Out); PrefabUtility.SaveAsPrefabAsset(root, Out + "Phone.prefab"); UnityEngine.Object.DestroyImmediate(root); AssetDatabase.SaveAssets(); return "phone";
        }

        // ---- a small room to look at it all in: grey morning from one side, a warm lamp from the other
        public static string Room()
        {
            const string path = "Assets/DS/Scenes/UiTest.unity"; string was = EditorSceneManager.GetActiveScene().path; if (EditorSceneManager.GetActiveScene().isDirty) return "room skipped: the open scene has unsaved changes"; var sc = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene); var c = new GameObject("Main Camera") { tag = "MainCamera" }; var cam = c.AddComponent<Camera>(); cam.fieldOfView = 68; cam.nearClipPlane = .04f; cam.farClipPlane = 60; var hd = c.AddComponent<HDAdditionalCameraData>(); hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; hd.TAAQuality = HDAdditionalCameraData.TAAQualityLevel.High; c.AddComponent<AudioListener>(); c.transform.position = new Vector3(0, 1.64f, 0); c.transform.rotation = Quaternion.Euler(3, 0, 0);
            Material M_(string n, Color col, float s) => Mat("Test " + n, "HDRP/Lit", m => { m.SetColor("_BaseColor", col); m.SetFloat("_Smoothness", s); }); var wall = M_("wall", K.Hex("3B3A39"), .25f); var floor = M_("floor", K.Hex("2A2624"), .45f); var pale = M_("pale", K.Hex("8B867E"), .3f); void B(Vector3 at, Vector3 size, Material m) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.transform.position = at; g.transform.localScale = size; g.GetComponent<Renderer>().sharedMaterial = m; }
            B(new Vector3(0, -.05f, 3), new Vector3(9, .1f, 10), floor); B(new Vector3(0, 1.6f, 7), new Vector3(9, 3.4f, .1f), wall); B(new Vector3(-4, 1.6f, 3), new Vector3(.1f, 3.4f, 10), pale); B(new Vector3(4, 1.6f, 3), new Vector3(.1f, 3.4f, 10), wall); B(new Vector3(0, 3.3f, 3), new Vector3(9, .1f, 10), wall); B(new Vector3(-2.4f, .4f, 4.6f), new Vector3(1.6f, .8f, .7f), pale); B(new Vector3(2.9f, .55f, 5.2f), new Vector3(.9f, 1.1f, .8f), floor);
            void L(Vector3 at, float lm, Color col, float range) { var g = new GameObject("lamp"); g.transform.position = at; var l = g.AddComponent<Light>(); l.type = LightType.Point; l.range = range; g.AddComponent<HDAdditionalLightData>(); l.lightUnit = LightUnit.Lumen; l.intensity = lm; l.color = col; l.shadows = LightShadows.Soft; } L(new Vector3(2.6f, 2.6f, 3.4f), 900, new Color(1, .74f, .48f), 9); L(new Vector3(-3, 2.2f, 1.6f), 700, new Color(.75f, .86f, 1), 9);
            var v = new GameObject("volume").AddComponent<Volume>(); v.isGlobal = true; var pr = ScriptableObject.CreateInstance<VolumeProfile>(); AssetDatabase.CreateAsset(pr, "Assets/DS/Art/Ui/Test volume.asset"); T Add<T>() where T : VolumeComponent { var x = pr.Add<T>(true); x.SetAllOverridesTo(false); AssetDatabase.AddObjectToAsset(x, pr); return x; } var ex = Add<Exposure>(); ex.mode.Override(ExposureMode.Fixed); ex.fixedExposure.Override(6.2f); var tm = Add<Tonemapping>(); tm.mode.Override(TonemappingMode.ACES); v.sharedProfile = pr; EditorUtility.SetDirty(pr);
            var test = new GameObject("Test").AddComponent<UiTest>(); test.marks = new Transform[3]; Vector3[] at3 = { new Vector3(-.25f, 0, 1.7f), new Vector3(-1.5f, 0, 3.6f), new Vector3(1.5f, 0, 4.8f) }; for (int i = 0; i < 3; i++) { var g = new GameObject("mark " + i); g.transform.position = at3[i]; test.marks[i] = g.transform; } EditorSceneManager.SaveScene(sc, path); if (was != "" && was != path) EditorSceneManager.OpenScene(was); return "room";
        }

        // ---- the size of the game view, for stills. 0 puts back what was there.
        static int before = -1;
        public static string Size(int w, int h)
        {
            var ed = typeof(Editor).Assembly; var sizes = typeof(ScriptableSingleton<>).MakeGenericType(ed.GetType("UnityEditor.GameViewSizes")).GetProperty("instance").GetValue(null); var group = ed.GetType("UnityEditor.GameViewSizes").GetProperty("currentGroup").GetValue(sizes); var gt = group.GetType(); var gv = ed.GetType("UnityEditor.GameView"); var win = EditorWindow.GetWindow(gv, false, null, false); var sel = gv.GetProperty("selectedSizeIndex", BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic); if (before < 0) before = (int)sel.GetValue(win); if (w == 0) { sel.SetValue(win, before); before = -1; return "back"; }
            string name = $"{w}x{h} Ui"; var texts = (string[])gt.GetMethod("GetDisplayTexts").Invoke(group, null); int i = Array.FindIndex(texts, t => t.StartsWith(name)); if (i < 0) { var st = ed.GetType("UnityEditor.GameViewSize"); var kt = ed.GetType("UnityEditor.GameViewSizeType"); var s = Activator.CreateInstance(st, Enum.ToObject(kt, 1), w, h, name); gt.GetMethod("AddCustomSize").Invoke(group, new[] { s }); i = ((string[])gt.GetMethod("GetDisplayTexts").Invoke(group, null)).Length - 1; } sel.SetValue(win, i); win.Repaint(); return name;
        }
    }
}
