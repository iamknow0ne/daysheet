using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Turns what Tools/Set/Bus writes (shapes, a list of materials, traced light) into Unity meshes and materials. Used by the bus and by the street.
    public static class SetKit
    {
        public const string Art = "Assets/DS/Art/Set/"; [Serializable] class Mat { public string name, tex, group; public float[] smo, glow, tint, room; public float tile, n, metal, wear, drink, tri; public bool cut, glass, ex, road, paint, pane; public int kind; public float dirt; }
        [Serializable] class Mats { public Mat[] mats; } [Serializable] public class Tag { public int deck = -1, bunk = -1; public string state, door; public float dx, dz; public string kind; public float[] at; }
        public class Shape { public string name; public Tag tag; public Mesh mesh; public string[] mats; }
        static Dictionary<string, Mat> list; static readonly Dictionary<string, Material> made = new Dictionary<string, Material>();

        public static void Fresh() { made.Clear(); list = JsonUtility.FromJson<Mats>(File.ReadAllText(Art + "BusMesh/mats.json")).mats.ToDictionary(m => m.name); Directory.CreateDirectory(Art + "BusMat"); }

        // The driver's sun blind was drawn pulled down, right across the road. Rolled up it is a strip under the ceiling.
        public static int RollUp(Mesh m)
        {
            var v = m.vertices; int k = 0; for (int i = 0; i < v.Length; i++) if (v[i].x > -6.612f && v[i].x < -6.588f && v[i].y > 1.600f && v[i].y < 1.632f && v[i].z > -1.16f && v[i].z < -.08f) { v[i].y += .27f; k++; }
            if (k > 0) m.SetVertices(v); return k;
        }
        public static string RollUpAll()
        {
            int k = 0; string names = ""; foreach (var m in AssetDatabase.LoadAllAssetsAtPath(Art + "BusMesh/inside.asset").OfType<Mesh>()) { int n = RollUp(m); if (n > 0) { k += n; names += m.name + " " + n + ", "; EditorUtility.SetDirty(m); } } AssetDatabase.SaveAssets(); return "blind: " + names + k;
        }

        public static List<Shape> Read(string file)
        {
            var l = new List<Shape>(); var box = Art + "BusMesh/" + Path.GetFileNameWithoutExtension(file) + ".asset"; AssetDatabase.DeleteAsset(box); bool first = true;
            using (var f = new BinaryReader(File.OpenRead(Art + "BusMesh/" + file)))
            {
                f.ReadBytes(4); int n = f.ReadInt32(); string S() => Encoding.UTF8.GetString(f.ReadBytes(f.ReadInt32())); T[] A<T>(int c, int size) where T : struct { var b = f.ReadBytes(c * size); var a = new T[c]; var h = System.Runtime.InteropServices.GCHandle.Alloc(a, System.Runtime.InteropServices.GCHandleType.Pinned); System.Runtime.InteropServices.Marshal.Copy(b, 0, h.AddrOfPinnedObject(), b.Length); h.Free(); return a; }
                for (int i = 0; i < n; i++)
                {
                    var s = new Shape { name = S(), tag = JsonUtility.FromJson<Tag>(S()) }; int c = f.ReadInt32(); bool two = f.ReadInt32() == 1; var m = new Mesh { name = s.name, indexFormat = c > 65000 ? IndexFormat.UInt32 : IndexFormat.UInt16 };
                    m.SetVertices(A<Vector3>(c, 12)); m.SetNormals(A<Vector3>(c, 12)); m.SetUVs(0, A<Vector2>(c, 8)); m.SetUVs(1, A<Vector2>(c, 8)); m.SetColors(A<Color32>(c, 4)); if (two) { m.SetUVs(2, A<Vector3>(c, 12)); m.SetUVs(3, A<Vector3>(c, 12)); }
                    int k = f.ReadInt32(); m.subMeshCount = k; s.mats = new string[k]; for (int j = 0; j < k; j++) { s.mats[j] = S(); m.SetIndices(A<int>(f.ReadInt32(), 4), MeshTopology.Triangles, j, false); }
                    RollUp(m); m.RecalculateBounds(); m.RecalculateTangents(); m.UploadMeshData(false); s.mesh = m; if (first) AssetDatabase.CreateAsset(m, box); else AssetDatabase.AddObjectToAsset(m, box); first = false; l.Add(s);
                }
            }
            AssetDatabase.SaveAssets(); return l;
        }

        static Texture2D Tex(string n, string end) { foreach (var d in new[] { "BusTex/", "BusTex/4k/", "StreetTex/", "StreetTex/4k/" }) foreach (var e in new[] { ".jpg", ".png" }) { var t = AssetDatabase.LoadAssetAtPath<Texture2D>(Art + d + n + end + e); if (t != null) return t; } return null; }
        static readonly string[] Groups = { "", "alley", "lamp", "bunk" };

        // deck: 0 bunks, 1 downstairs, 2 back lounge, -1 outside
        public static Material Get(string name, int deck)
        {
            if (list == null) Fresh(); string key = name + (deck < 0 ? "_out" : "_" + deck); if (made.TryGetValue(key, out var m)) return m; if (!list.TryGetValue(name, out var d)) { Debug.LogError("no material " + name); return null; }
            string sh = d.glass ? "HDRP/Lit" : d.pane ? "DS/DSPane" : d.road ? d.paint ? "DS/DSPaint" : "DS/DSRoad" : deck < 0 ? d.cut ? "DS/DSOutCut" : "DS/DSOut" : d.cut ? "DS/DSInCut" : "DS/DSIn"; var shader = Shader.Find(sh); if (shader == null) { Debug.LogError("no shader " + sh); return null; }
            string path = Art + "BusMat/" + key + ".mat"; m = AssetDatabase.LoadAssetAtPath<Material>(path); if (m == null) { m = new Material(shader); AssetDatabase.CreateAsset(m, path); } else if (m.shader != shader) m.shader = shader; made[key] = m;
            if (d.glass) Glass(m, name);
            else if (d.pane) { m.SetColor("_Tint", Color.white); m.SetVector("_Room", new Vector4(d.room[0], d.room[1], d.room[2], d.room[3])); }
            else
            {
                bool has = !string.IsNullOrEmpty(d.tex); m.SetTexture("_Alb", has ? Tex(d.tex, "_d") : null); m.SetTexture("_Nor", has ? Tex(d.tex, "_n") : null); m.SetTexture("_Msk", has ? Tex(d.tex, "_m") : null); m.SetVector("_Tint", new Vector4(d.tint[0], d.tint[1], d.tint[2], d.tint[3])); m.SetFloat("_Tile", Mathf.Max(d.tile, .01f)); m.SetFloat("_NStr", d.n);
                float cut = d.cut ? .4f : 0; m.SetVector("_Smo", new Vector4(d.smo[0], d.smo[1], 1, cut)); if (d.road) { m.SetFloat("_Kind", d.kind); return Done(m); }
                var g = d.glow != null && d.glow.Length == 4 ? new Vector4(d.glow[0], d.glow[1], d.glow[2], d.glow[3]) : Vector4.zero; if (d.group == "head") g.w = 0; m.SetVector("_Glow", g);
                if (deck < 0) { m.SetVector("_Wear", new Vector4(d.wear, d.dirt, d.drink, d.metal)); m.SetFloat("_Kind", d.kind); m.SetFloat("_Tri", d.tri); }
                else
                {
                    if (d.group == "lamp") g.w *= 6; if (d.group == "bunk") g.w = 9000; m.SetVector("_Glow", g); m.SetVector("_Wear", new Vector4(d.wear, 0, 0, d.metal)); m.SetVector("_Lm", new Vector4(deck, 1, .02f, Mathf.Max(0, Array.IndexOf(Groups, d.group ?? "")))); foreach (var c in "DAL") m.SetTexture("_Ev" + c, AssetDatabase.LoadAssetAtPath<Texture2D>(Art + "BusLight/4k/env" + deck + "_" + c + ".exr")); foreach (var c in "DEABLRG") m.SetTexture("_Lm" + c, AssetDatabase.LoadAssetAtPath<Texture2D>(Art + "BusLight/4k/lm" + deck + "_" + c + ".exr")); if (AssetDatabase.LoadAssetAtPath<Texture2D>(Art + "BusLight/4k/lm" + deck + "_D.exr") == null) m.SetVector("_Lm", new Vector4(deck, 0, .02f, 0));
                }
            }
            return Done(m);
        }
        static Material Done(Material m) { m.enableInstancing = true; HDMaterial.ValidateMaterial(m); EditorUtility.SetDirty(m); return m; }
        static void Glass(Material m, string name)
        {
            bool clear = name == "glass_clear"; m.SetFloat("_SurfaceType", 1); m.SetFloat("_BlendMode", 0); m.SetFloat("_EnableBlendModePreserveSpecularLighting", 1); m.SetFloat("_DoubleSidedEnable", 1); m.SetFloat("_DoubleSidedNormalMode", 1); m.SetFloat("_ZWrite", 0); m.SetFloat("_EnableFogOnTransparent", 1); m.SetColor("_BaseColor", clear ? new Color(.02f, .022f, .022f, .12f) : new Color(.006f, .008f, .009f, .62f)); m.SetFloat("_Smoothness", .965f); m.SetFloat("_Metallic", 0);
        }

        public static GameObject Put(Shape s, Transform home, int deck, uint layer, ShadowCastingMode shade = ShadowCastingMode.Off, bool still = true)
        {
            var g = new GameObject(s.name); g.transform.SetParent(home, false); g.layer = Layer.Prop; g.AddComponent<MeshFilter>().sharedMesh = s.mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = s.mats.Select(x => Get(x, deck)).ToArray(); r.renderingLayerMask = layer; r.shadowCastingMode = shade; r.lightProbeUsage = LightProbeUsage.Off; r.motionVectorGenerationMode = still ? MotionVectorGenerationMode.Camera : MotionVectorGenerationMode.Object; return g;
        }
        public static Transform Under(Transform home, string name) { var t = home.Find(name); if (t == null) { t = new GameObject(name).transform; t.SetParent(home, false); } return t; }
        public static BoxCollider Solid(Transform home, float x0, float x1, float y0, float y1, float z0, float z1, int layer = Layer.Prop)
        {
            var g = new GameObject(layer == Layer.Ground ? "floor" : "solid") { layer = layer }; g.transform.SetParent(home, false); g.transform.localPosition = new Vector3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); var c = g.AddComponent<BoxCollider>(); c.size = new Vector3(Mathf.Abs(x1 - x0), Mathf.Abs(y1 - y0), Mathf.Abs(z1 - z0)); return c;
        }
        public static Zone Room(Transform home, string place, string room, float quiet, float x0, float x1, float y0, float y1, float z0, float z1)
        {
            var c = Solid(home, x0, x1, y0, y1, z0, z1, Layer.Zone); c.isTrigger = true; c.name = "zone_" + place; var z = c.gameObject.AddComponent<Zone>(); z.place = place; z.room = room; z.quiet = quiet; return z;
        }
        public static Spot Stand(Transform home, string place, string pose, float x, float y, float z, float yaw, string only = "", Transform look = null)
        {
            var g = new GameObject(place + "_" + pose); g.transform.SetParent(home, false); g.transform.localPosition = new Vector3(x, y, z); g.transform.localRotation = Quaternion.Euler(0, yaw, 0); var s = g.AddComponent<Spot>(); s.place = place; s.pose = pose; s.only = only; s.look = look; return s;
        }
        public static UnityEngine.Light Lamp(Transform home, string name, Vector3 at, LightType type, float lumen, float range, uint layer, Color c, bool shadows = false)
        {
            var g = new GameObject(name); g.transform.SetParent(home, false); g.transform.localPosition = at; var l = g.AddComponent<UnityEngine.Light>(); l.type = type; l.lightUnit = LightUnit.Lumen; l.intensity = lumen; l.range = range; l.color = c; l.shadows = shadows ? LightShadows.Soft : LightShadows.None; var h = g.AddComponent<HDAdditionalLightData>(); h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)layer; l.shapeRadius = .08f; h.affectsVolumetric = layer == Daylight.Outside; return l;
        }
        // Saves the prefab and leaves one in the open scene, under its root, so it can be seen in the window.
        public static string Save(GameObject g, string name)
        {
            Directory.CreateDirectory("Assets/DS/Resources/Set"); var p = PrefabUtility.SaveAsPrefabAsset(g, "Assets/DS/Resources/Set/" + name + ".prefab"); UnityEngine.Object.DestroyImmediate(g); var sc = UnityEngine.SceneManagement.SceneManager.GetActiveScene(); if (sc.path != Setup.Scene) { AssetDatabase.SaveAssets(); return name + " saved, not placed: somebody else's scene is open"; } if (!sc.GetRootGameObjects().Any(r => r.name == name)) new GameObject(name); foreach (var r in sc.GetRootGameObjects().Where(r => r.name == name).ToArray()) { for (int i = r.transform.childCount - 1; i >= 0; i--) UnityEngine.Object.DestroyImmediate(r.transform.GetChild(i).gameObject); var o = (GameObject)PrefabUtility.InstantiatePrefab(p, r.transform); r.transform.SetPositionAndRotation(Vector3.zero, Quaternion.identity); }
            AssetDatabase.SaveAssets(); return name + " " + p.GetComponentsInChildren<Renderer>(true).Length + " renderers, " + p.GetComponentsInChildren<Spot>(true).Length + " spots, " + p.GetComponentsInChildren<Zone>(true).Length + " zones, in scene " + UnityEngine.SceneManagement.SceneManager.GetActiveScene().name;
        }
    }
}
