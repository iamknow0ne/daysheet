using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using DS.Cast;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using Object = UnityEngine.Object;

namespace DS.WebEd
{
    // Everything that is not a place: the people's kit, the audience, the band's gear, music and noises, made small.
    public static class Goods
    {
        const string Src = "Assets/Source/Files/", Out = "Assets/Made/Files/"; public const string Phone = "Assets/Made/Phone/";      // Phone: the same people with their pictures packed the way phones can read them
        static void Fresh(string f) { Directory.CreateDirectory(Path.GetDirectoryName(f)); AssetDatabase.DeleteAsset(f); }
        static void Copy(string from, string to) { Fresh(to); AssetDatabase.CopyAsset(from, to); }

        // A picture, or one leaf of a stack of them, at another size. Read back through the graphics chip, whatever it was packed as.
        static Texture2D Shrink(Texture t, int leaf, int w, int h, bool srgb, TextureFormat f, bool relief = false)
        {
            var mat = new Material(Shader.Find("Hidden/DS/Leaf")); if (t is Texture2DArray) { mat.EnableKeyword("LEAF"); mat.SetTexture("_Arr", t); mat.SetFloat("_Leaf", leaf); } var r = RenderTexture.GetTemporary(w, h, 0, RenderTextureFormat.ARGB32, srgb ? RenderTextureReadWrite.sRGB : RenderTextureReadWrite.Linear); Graphics.Blit(t is Texture2DArray ? null : t, r, mat); var was = RenderTexture.active; RenderTexture.active = r; var o = new Texture2D(w, h, TextureFormat.RGBA32, true, !srgb); o.ReadPixels(new Rect(0, 0, w, h), 0, 0); o.Apply(true); RenderTexture.active = was; RenderTexture.ReleaseTemporary(r); Object.DestroyImmediate(mat); EditorUtility.CompressTexture(o, F(f), UnityEditor.TextureCompressionQuality.Normal); o.name = t.name; o.wrapMode = t.wrapMode; o.filterMode = FilterMode.Trilinear; o.anisoLevel = 4; return o;
        }
        static Texture2DArray Stack(Texture2DArray t, int w, int h, bool srgb, TextureFormat f)
        {
            var o = new Texture2DArray(w, h, t.depth, F(f), true, !srgb) { name = t.name, wrapMode = t.wrapMode, filterMode = FilterMode.Trilinear, anisoLevel = 4 }; for (int i = 0; i < t.depth; i++) { var q = Shrink(t, i, w, h, srgb, f); for (int m = 0; m < q.mipmapCount; m++) o.SetPixelData(q.GetPixelData<byte>(m), m, i); Object.DestroyImmediate(q); } o.Apply(false, true); return o;
        }
        static T Get<T>(string f) where T : Object { var o = AssetDatabase.LoadAssetAtPath<T>(f); if (o == null) throw new Exception("not here: " + f); return o; }

        public static void People() { People(Out, false); People(Phone, true); }
        static bool astc; static TextureFormat F(TextureFormat f) => !astc ? f : f == TextureFormat.DXT1 ? TextureFormat.ASTC_8x8 : TextureFormat.ASTC_6x6;
        static void People(string home, bool phone)
        {
            astc = phone;             var small = Get<CastSheets>(Src + "Cast/small.asset"); var heads = Get<CastSheets>(Src + "Cast/heads.asset"); var bodies = Get<CastSheets>(Src + "Cast/bodies.asset"); var wear = Get<CastSheets>(Src + "Cast/wear.asset"); string to = home + "Cast/small.asset"; Fresh(to); var s = ScriptableObject.CreateInstance<CastSheets>(); AssetDatabase.CreateAsset(s, to); void Keep(Object o) => AssetDatabase.AddObjectToAsset(o, s);
            var ha = Stack(heads.a, 512, 1024, true, TextureFormat.BC7); var hn = Stack(heads.b, 512, 1024, false, TextureFormat.BC7); var ba = Stack(bodies.a, 512, 512, true, TextureFormat.DXT1); var bn = Stack(bodies.b, 256, 256, false, TextureFormat.BC7); var wn = Stack(wear.a, 512, 512, false, TextureFormat.BC7); var we = Stack(wear.b, 256, 256, false, TextureFormat.DXT5); foreach (var o in new Object[] { ha, hn, ba, bn, wn, we }) Keep(o);
            var tex = new List<Texture2D>(); foreach (var t in small.tex) { if (t == null) continue; int w = Mathf.Min(t.width, t.name == "hair2" ? phone ? 1024 : 2048 : t.name == "hair" ? 512 : t.name.StartsWith("region") ? 1024 : t.name == "lash" ? 256 : 512), h = Mathf.Max(4, t.height * w / t.width); bool color = t.name.StartsWith("iris") || t.name.StartsWith("print") || t.name == "teeth" || t.name == "tongue" || t.name == "sclera", clear = t.name.StartsWith("hair") || t.name == "lash" || t.name == "pore" || t.name.StartsWith("print") || t.name.StartsWith("region"); var q = Shrink(t, 0, w, h, color, clear ? TextureFormat.DXT5 : TextureFormat.DXT1); tex.Add(q); Keep(q); }
            Texture2D X(string n) => tex.FirstOrDefault(t => t.name == n); Material M(string n, string sh, Action<Material> set) { var m = new Material(Shader.Find("DS/" + sh)) { name = n }; set(m); m.enableInstancing = false; Keep(m); return m; } void Weave(Material m) { m.SetTexture("_WearN", wn); m.SetTexture("_Weave", we); }
            var mats = new[] {
                M("Skin", "Skin", m => { m.SetTexture("_HeadA", ha); m.SetTexture("_HeadN", hn); m.SetTexture("_BodyA", ba); m.SetTexture("_BodyN", bn); m.SetTexture("_Region0", X("region0")); m.SetTexture("_Region1", X("region1")); m.SetTexture("_Pore", X("pore")); m.SetTexture("_Stubble", X("stubble")); m.SetTexture("_Ink", X("ink")); }), M("Hair", "Hair", m => m.SetTexture("_Cards", X("hair"))), M("Lash", "Hair", m => { m.SetTexture("_Cards", X("lash")); m.SetVector("_Style", new Vector4(.3f, 0, 0, 1)); m.SetVector("_Tip", new Vector4(0, 0, 0, .9f)); }), M("Cloth", "Cloth", Weave), M("Solid", "Solid", Weave),
                M("teeth", "Solid", m => { m.SetTexture("_Tex", X("teeth")); m.SetVector("_ColA", new Vector4(.62f, .56f, .47f, .70f)); m.SetVector("_Wear", new Vector4(1, 0, 0, 0)); Weave(m); }), M("tongue", "Solid", m => { m.SetTexture("_Tex", X("tongue")); m.SetVector("_ColA", new Vector4(.55f, .34f, .33f, .62f)); m.SetVector("_Wear", new Vector4(1, 0, 0, 0)); Weave(m); }), M("Eye", "Eye", m => { m.SetTexture("_White", X("sclera")); m.SetTexture("_Iris", X("iris_brown")); m.SetVector("_Gaze", new Vector4(.34f, 1, 0, 0)); }) };
            s.a = ha; s.b = hn; s.tex = tex.ToArray(); s.mats = mats; s.other = new Object[0]; EditorUtility.SetDirty(s); AssetDatabase.SaveAssetIfDirty(s); Debug.Log("WEB people" + (phone ? " for phones: " : ": ") + new FileInfo(to).Length / 1048576 + " MB of pictures"); Fans(ha, X("hair2"), home);
        }

        // The audience: of the fourteen those whose heads hold up, in two sizes, with the bones of nobody else.
        static void Fans(Texture2DArray heads, Texture2D cards, string home)
        {
            var b = Get<CrowdBook>(Src + "Cast/crowd.asset"); string to = home + "Cast/crowd.asset"; Fresh(to); var o = ScriptableObject.CreateInstance<CrowdBook>(); AssetDatabase.CreateAsset(o, to); var keep = new List<int>(); for (int i = 0; i < b.meshes.Length; i++) if (b.meshes[i] != null && !Crowd.Skip.Contains(b.meshes[i].name)) keep.Add(i); const int Rows = 7 * 60; var from = b.bones; var all = Read(from); int w = from.width; var px = new Color[w * keep.Count * Rows]; var made = new List<Mesh>(); string log = "";
            for (int k = 0; k < keep.Count; k++)
            {
                int i = keep[k]; Array.Copy(all, i * Rows * w, px, k * Rows * w, Rows * w); var fine = AssetDatabase.LoadAssetAtPath<Mesh>(Src + "Show/Crowd/" + b.meshes[i].name + ".asset"); var m = fine != null ? fine : b.meshes[i]; var q = Lean(m, k, 1900); made.Add(q); AssetDatabase.AddObjectToAsset(q, o); log += string.Join("/", Enumerable.Range(0, q.lodCount).Select(l => q.GetLod(0, l).indexCount / 3)) + " ";
            }
            var t = new Texture2D(w, keep.Count * Rows, TextureFormat.RGBAHalf, false, true) { name = "bones", filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Clamp }; t.SetPixels(px); t.Apply(false, true); AssetDatabase.AddObjectToAsset(t, o); var mat = new Material(Shader.Find("DS/Crowd")) { name = "Crowd", enableInstancing = true }; mat.SetTexture("_HeadA", heads); mat.SetTexture("_Cards", cards); mat.SetTexture("_Bones", t); AssetDatabase.AddObjectToAsset(mat, o); o.meshes = made.ToArray(); o.bones = t; o.material = mat; EditorUtility.SetDirty(o); AssetDatabase.SaveAssetIfDirty(o); Debug.Log("WEB audience: " + keep.Count + " people of " + log + "triangles, " + new FileInfo(to).Length / 1048576 + " MB");
        }
        static Color[] Read(Texture2D t) { if (t.isReadable) return t.GetPixels(); var r = RenderTexture.GetTemporary(t.width, t.height, 0, RenderTextureFormat.ARGBFloat, RenderTextureReadWrite.Linear); r.filterMode = FilterMode.Point; Graphics.Blit(t, r); var was = RenderTexture.active; RenderTexture.active = r; var o = new Texture2D(t.width, t.height, TextureFormat.RGBAFloat, false, true); o.ReadPixels(new Rect(0, 0, t.width, t.height), 0, 0); RenderTexture.active = was; RenderTexture.ReleaseTemporary(r); var p = o.GetPixels(); Object.DestroyImmediate(o); return p; }
        // Five sizes of a person, from arm's length to the back of the hall, and only the corners they use. (Which size is drawn, Show/Crowd.cs says.)
        static readonly int[] Sizes = { 9500, 4200, 1900, 900, 420 };
        static Mesh Lean(Mesh m, int fan, int most)
        {
            var all = new List<int[]>(); foreach (int size in Sizes) { List<int> idx = null; for (int l = 0; l < Mathf.Max(1, m.lodCount); l++) { var q0 = new List<int>(); for (int s = 0; s < m.subMeshCount; s++) q0.AddRange(m.lodCount > 1 ? m.GetIndices(s, l, true) : m.GetIndices(s)); if (idx == null || q0.Count > 200 * 3) idx = q0; if (idx.Count / 3 <= size) break; } all.Add(idx.ToArray()); }
            var map = new Dictionary<int, int>(); var use = new List<int>(); foreach (var idx in all) for (int i = 0; i < idx.Length; i++) { if (!map.TryGetValue(idx[i], out int k)) { map[idx[i]] = k = use.Count; use.Add(idx[i]); } idx[i] = k; } var q = new Mesh { name = m.name }; T[] P<T>(IList<T> a) => a.Count == 0 ? null : use.Select(i => a[i]).ToArray(); q.vertices = P(m.vertices); q.normals = P(m.normals); q.tangents = P(m.tangents); q.colors32 = P(m.colors32); for (int c = 0; c < 4; c++) { var u = new List<Vector4>(); m.GetUVs(c, u); if (u.Count == 0) continue; var v = P(u); if (c == 2) for (int i = 0; i < v.Length; i++) v[i].x = fan; q.SetUVs(c, v); }
            var one = new List<int>(); var part = new MeshLodRange[all.Count]; for (int l = 0; l < all.Count; l++) { part[l] = new MeshLodRange((uint)one.Count, (uint)all[l].Length); one.AddRange(all[l]); } q.SetTriangles(one, 0, false); q.lodCount = all.Count; q.SetLods(part, 0); q.lodSelectionCurve = new Mesh.LodSelectionCurve(1.6f, 0); q.bounds = m.bounds; q.UploadMeshData(true); return q;
        }

        public static void Band()
        {
            foreach (var d in new[] { "Mat", "Gear" }) Directory.CreateDirectory(Out + "Show/" + d); AssetDatabase.Refresh(); var thin = new Dictionary<Mesh, Mesh>(); string file = "Assets/Made/Mesh/gear.asset"; Directory.CreateDirectory("Assets/Made/Mesh"); AssetDatabase.Refresh(); AssetDatabase.DeleteAsset(file); var box = new Mesh { name = "gear" }; AssetDatabase.CreateAsset(box, file); int a = 0, b = 0;
            foreach (var f in Directory.GetFiles(Src + "Show/Mat", "*.mat")) { var m = Get<Material>(f); Port.Prepare(m); m.EnableKeyword("DS_LOOSE"); m.enableInstancing = true; EditorUtility.SetDirty(m); Copy(f, Out + "Show/Mat/" + Path.GetFileName(f)); } AssetDatabase.SaveAssets();
            foreach (var f in Directory.GetFiles(Src + "Show/Gear", "*.prefab"))
            {
                var g = PrefabUtility.LoadPrefabContents(f); foreach (var r in g.GetComponentsInChildren<Renderer>(true)) { var mf = r.GetComponent<MeshFilter>(); r.sharedMaterials = r.sharedMaterials.Select(m => m == null ? null : AssetDatabase.LoadAssetAtPath<Material>(Out + "Show/Mat/" + Path.GetFileName(AssetDatabase.GetAssetPath(m))) ?? Lone(m)).ToArray(); r.lightProbeUsage = LightProbeUsage.Off; r.reflectionProbeUsage = ReflectionProbeUsage.Off; r.motionVectorGenerationMode = MotionVectorGenerationMode.ForceNoMotion; if (mf == null || mf.sharedMesh == null) continue; int n = Count(mf.sharedMesh); a += n; var size = Vector3.Scale(mf.sharedMesh.bounds.size, r.transform.lossyScale); int most = (int)Mathf.Clamp(2200 * Mathf.Max(size.x, Mathf.Max(size.y, size.z)), 260, 4200); if (n > most * 1.3f) { if (!thin.TryGetValue(mf.sharedMesh, out var q)) { thin[mf.sharedMesh] = q = Port.Less(mf.sharedMesh, most); if (q != mf.sharedMesh) AssetDatabase.AddObjectToAsset(q, box); } mf.sharedMesh = q; } b += Count(mf.sharedMesh); }
                foreach (var l in g.GetComponentsInChildren<Light>(true)) Object.DestroyImmediate(l); foreach (var t in g.GetComponentsInChildren<Transform>(true)) GameObjectUtility.RemoveMonoBehavioursWithMissingScript(t.gameObject); PrefabUtility.SaveAsPrefabAsset(g, Out + "Show/Gear/" + Path.GetFileName(f)); PrefabUtility.UnloadPrefabContents(g);
            }
            foreach (var d in new[] { "Music", "Fx", "Shots", "Bed" }) foreach (var f in Directory.GetFiles(Src + "Show/" + d, "*", SearchOption.AllDirectories)) if (!f.EndsWith(".meta") && !f.EndsWith(".DS_Store")) { if (d == "Music" && !f.EndsWith("mix.ogg") && !f.EndsWith("map.json")) continue; string to = Out + f.Substring(Src.Length); Directory.CreateDirectory(Path.GetDirectoryName(to)); if (!File.Exists(to) || File.GetLastWriteTimeUtc(f) > File.GetLastWriteTimeUtc(to)) File.Copy(f, to, true); }      // the songs as one mix: ten sources that must start on the same sample are too much to ask of a page
            AssetDatabase.Refresh(); AssetDatabase.SaveAssets(); Debug.Log("WEB gear: " + a / 1000 + "k triangles became " + b / 1000 + "k, " + new FileInfo(file).Length / 1048576 + " MB");
        }
        static int Count(Mesh m) { int n = 0; for (int s = 0; s < m.subMeshCount; s++) n += (int)m.GetIndexCount(s) / 3; return n; }
        static readonly Dictionary<Material, Material> lone = new Dictionary<Material, Material>(); static Material Lone(Material m) { if (lone.TryGetValue(m, out var q)) return q; Port.Prepare(m); string f = Out + "Show/Mat/" + m.name + ".own.mat"; AssetDatabase.DeleteAsset(f); q = new Material(m); q.EnableKeyword("DS_LOOSE"); AssetDatabase.CreateAsset(q, f); return lone[m] = q; }

        // The phone's glass and case, and letters that know where they are.
        public static void Paper() { foreach (var f in Directory.GetFiles("Assets/Source/Art/Ui", "*.mat")) { var m = Get<Material>(f); if (m.shader.name == "DS/Lit") { Port.Prepare(m); m.EnableKeyword("DS_LOOSE"); EditorUtility.SetDirty(m); } } var g = PrefabUtility.LoadPrefabContents("Assets/Source/Resources/Ui/Phone.prefab"); foreach (var x in g.GetComponentsInChildren<Transform>(true)) GameObjectUtility.RemoveMonoBehavioursWithMissingScript(x.gameObject); PrefabUtility.SaveAsPrefabAsset(g, "Assets/Source/Resources/Ui/Phone.prefab"); PrefabUtility.UnloadPrefabContents(g); AssetDatabase.SaveAssets(); Debug.Log("WEB paper and phone ready"); }
    }
}
