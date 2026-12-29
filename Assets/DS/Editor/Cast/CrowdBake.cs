using System.Collections.Generic;
using System.IO;
using System.Linq;
using DS.Cast;
using DS.Sim;
using Unity.Mathematics;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Makes the audience: fourteen people out of the same kit as everybody else, cut down, with their movements written into a texture.
    public static class CrowdBake
    {
        const int Fans = 14, Clips = 7, Frames = 60; static readonly string[] Names = { "idle", "nod", "bop", "jump", "hands", "clap", "film" };
        static Look Who(int i)
        {
            var r = new System.Random(i * 977 + 5); string P(params string[] a) => a[r.Next(a.Length)]; bool w = i % 5 < 2;
            return new Look { seed = 5000 + i * 37, woman = w, age = 19 + r.Next(28), height = (w ? 1.66f : 1.78f) + ((float)r.NextDouble() - .5f) * .14f, weight = .3f + .45f * (float)r.NextDouble(), skin = P("light", "light", "olive", "light", "tan", "dark", "brown"), hair = w ? P("long", "bob", "long", "bun", "short", "undercut") : P("short", "messy", "grey_short", "short", "long", "fade", "curly"), hairColour = P("brown", "black", "brown", "blond", "red", "black"), beard = w ? "none" : P("none", "stubble", "short", "none", "full"), top = P("tee_black", "tee_band", "hoodie_black", "tee_black", "longsleeve_black", "shirt_black"), legs = P("jeans_black", "jeans_denim", "cargo_black"), shoes = "skate" };
        }

        public static string Go()
        {
            const string path = "Assets/DS/Resources/Cast/crowd.asset"; Maker.Ready(); Motions.Load(); var book = AssetDatabase.LoadAssetAtPath<CrowdBook>(path); if (!book) { book = ScriptableObject.CreateInstance<CrowdBook>(); AssetDatabase.CreateAsset(book, path); } foreach (var o in AssetDatabase.LoadAllAssetsAtPath(path)) if (o != book) { AssetDatabase.RemoveObjectFromAsset(o); Object.DestroyImmediate(o, true); }
            var tex = new Texture2D(Rig.Count * 3, Fans * Clips * Frames, TextureFormat.RGBAHalf, false, true) { name = "bones", filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Clamp }; var px = new Color[tex.width * tex.height]; book.meshes = new Mesh[Fans]; string log = "";
            for (int i = 0; i < Fans; i++) { Maker.Preload(Who(i)); var c = Maker.Cut(Who(i)); book.meshes[i] = Sew(c, Who(i), i); Poses(c.shape, i, px, tex.width); AssetDatabase.AddObjectToAsset(book.meshes[i], book); log += book.meshes[i].vertexCount / 1000 + "k/" + book.meshes[i].GetLod(0, 0).indexCount / 3 + "/" + book.meshes[i].GetLod(0, 2).indexCount / 3 + " "; }
            tex.SetPixels(px); tex.Apply(false, true); book.bones = tex; AssetDatabase.AddObjectToAsset(tex, book); var small = Resources.Load<CastSheets>("Cast/small"); var heads = Resources.Load<CastSheets>("Cast/heads"); var m = new Material(AssetDatabase.LoadAssetAtPath<Shader>("Assets/DS/Art/Cast/Shaders/Crowd.shadergraph")) { name = "Crowd" };
            m.SetTexture("_HeadA", heads.a); m.SetTexture("_Cards", small.tex.First(t => t.name == "hair2")); m.SetTexture("_Bones", tex); m.SetFloat("_AlphaCutoffEnable", 1); m.SetFloat("_DoubleSidedEnable", 1); m.SetFloat("_DoubleSidedNormalMode", 2); m.enableInstancing = true; HDMaterial.ValidateMaterial(m); book.material = m; AssetDatabase.AddObjectToAsset(m, book); EditorUtility.SetDirty(book); AssetDatabase.SaveAssetIfDirty(book); return log;
        }

        // one material, one submesh; what each point is made of is written in its colour
        static Mesh Sew(Maker.Cloth c, Look l, int fan)
        {
            var pos = new List<Vector3>(); var nor = new List<Vector3>(); var uv = new List<Vector4>(); var bone = new List<Vector4>(); var id = new List<Vector4>(); var col = new List<Color32>(); var lod = new[] { new List<int>(), new List<int>(), new List<int>() }; var skin = Closet.Skin(l); var hair = Closet.HairColour(l.hairColour); var sheet = Closet.Sheet(l);
            foreach (var b in new[] { c.face, c.body, c.hair })
            {
                var map = new Dictionary<int, int>();
                for (int k = 0; k < b.mats.Count; k++)
                {
                    string m = b.mats[k]; if (m == "teeth" || m == "tongue" || m == "lash") continue; float kind = m == "skin" ? b == c.face ? 0 : 1 : m == "hair" || m == "beard" || m == "brow" ? 3 : 2; Color t = m == "skin" ? skin : kind == 3 ? hair : m == "legs" ? Closet.Cloth(l.legs.Substring(l.legs.IndexOf('_') + 1), 1) : m.StartsWith("shoes") ? new Color(.02f, .02f, .02f) : Closet.Cloth("black", l.seed); map.Clear();
                    for (int L = 0; L < 3; L++) foreach (int v in b.tri[k][L + 1])
                    {
                        if (!map.TryGetValue(v, out int at))
                        {
                            map[v] = at = pos.Count; pos.Add(b.pos[v]); nor.Add(b.nor[v]); var u = b.uv0[v]; if (m == "beard" || m == "brow") { u.x = .75f + Mathf.Repeat(u.x, 1) * .25f; u.y = Mathf.Clamp(u.y, 0, .99f) * .25f; } uv.Add(new Vector4(u.x, u.y, kind, kind == 0 ? sheet.x : m == "top" ? 1 : 0)); var w = b.bone[v]; float s = Mathf.Max(w.weight0 + w.weight1, 1e-4f); bone.Add(new Vector4(w.boneIndex0, w.boneIndex1, w.weight0 / s, w.weight1 / s)); id.Add(new Vector4(fan, 0, 0, 0)); float ao = kind == 3 ? b.col[v].b / 255f : b.uv1[v].w; if (kind == 0 && Beard(l, b.uv1[v])) t = skin * .62f; else if (kind == 0) t = skin;
                            col.Add(new Color(Mathf.Sqrt(t.r), Mathf.Sqrt(t.g), Mathf.Sqrt(t.b), ao));
                        }
                        lod[L].Add(at);
                    }
                }
            }
            foreach (var e in new[] { c.shape.eyeL, c.shape.eyeR })   // two small balls with a dark middle
            { int at = pos.Count; const int A = 10, B = 6; for (int i = 0; i <= B; i++) for (int j = 0; j < A; j++) { float th = i / (float)B * 1.5f, ph = j * Mathf.PI * 2 / A; var n = new Vector3(Mathf.Sin(th) * Mathf.Cos(ph), Mathf.Sin(th) * Mathf.Sin(ph), Mathf.Cos(th)); pos.Add(e + n * c.shape.eye); nor.Add(n); uv.Add(new Vector4(0, 0, 4, 0)); bone.Add(new Vector4(Rig.Head, Rig.Head, 1, 0)); id.Add(new Vector4(fan, 0, 0, 0)); float q = i < 2 ? .12f : i == 2 ? .35f : .72f; col.Add(new Color(q, q * .95f, q * .9f, .8f)); } for (int L = 0; L < 2; L++) for (int i = 0; i < B; i++) for (int j = 0; j < A; j++) { int a = at + i * A + j, b = at + i * A + (j + 1) % A, d = a + A, f = b + A; lod[L].AddRange(new[] { a, d, b, b, d, f }); } }
            var mesh = new Mesh { name = "fan " + fan, indexFormat = IndexFormat.UInt32 }; mesh.SetVertices(pos); mesh.SetNormals(nor); mesh.SetUVs(0, uv); mesh.SetUVs(1, bone); mesh.SetUVs(2, id); mesh.SetColors(col); mesh.SetTriangles(lod.SelectMany(x => x).ToList(), 0, false); mesh.RecalculateTangents(); mesh.bounds = new Bounds(new Vector3(0, 1.05f, 0), new Vector3(1.4f, 2.5f, 1.4f)); mesh.lodCount = 3; int o = 0; var r = new MeshLodRange[3]; for (int L = 0; L < 3; L++) { r[L] = new MeshLodRange((uint)o, (uint)lod[L].Count); o += lod[L].Count; } mesh.SetLods(r, 0); mesh.lodSelectionCurve = new Mesh.LodSelectionCurve(1.6f, 0); return mesh;
        }
        static bool Beard(Look l, Vector4 r) => l.beard != "none" && r.y < .70f && r.y > .64f && r.z > .05f && !(Mathf.Abs(r.x) < .027f && Mathf.Abs(r.y - .683f) < .012f);

        static void Poses(Shape s, int fan, Color[] px, int width)
        {
            int N = Rig.Count; var q = new quaternion[N]; var g = new quaternion[N]; var p = new float3[N]; var bind = Enumerable.Range(0, N).Select(i => Matrix4x4.TRS(s.joint[i], s.bind[i], Vector3.one).inverse).ToArray();
            for (int c = 0; c < Clips; c++)
            {
                var k = Motions.clips[Motions.Id(Names[c])];
                for (int f = 0; f < Frames; f++)
                {
                    float loops = c == 0 || c == 4 || c == 6 ? 1 : 2, t = f / (float)Frames * loops * k.frames; int a = (int)t % k.frames, b = (a + 1) % k.frames; float w = t - (int)t; for (int i = 0; i < N; i++) q[i] = math.nlerp(Motions.rot[(k.start + a) * N + i], Motions.rot[(k.start + b) * N + i], w); var h = math.lerp(Motions.hips[k.start + a], Motions.hips[k.start + b], w);
                    g[0] = q[0]; p[0] = h.xyz * s.legs + new float3(0, s.sole - s.offset[Rig.ThighL].y, 0); for (int i = 1; i < N; i++) { int r = Rig.Parent[i]; g[i] = math.mul(g[r], q[i]); p[i] = p[r] + math.mul(g[r], (float3)s.offset[i]); }
                    int row = ((fan * Clips + c) * Frames + f) * width; for (int i = 0; i < N; i++) { var m = Matrix4x4.TRS(p[i], g[i], Vector3.one) * bind[i]; for (int e = 0; e < 3; e++) { var v = m.GetRow(e); px[row + i * 3 + e] = new Color(v.x, v.y, v.z, v.w); } }
                }
            }
        }
    }
}
