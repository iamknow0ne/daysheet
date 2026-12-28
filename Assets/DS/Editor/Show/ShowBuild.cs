using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Turns the models from Blender into prefabs with our own materials, and makes the small scene the show is tested in.
    public static class ShowBuild
    {
        const string Gear = "Assets/DS/Art/Show/Gear/", Tex = "Assets/DS/Art/Show/Tex/", Mats = "Assets/DS/Resources/Show/Mat/", Out = "Assets/DS/Resources/Show/Gear/", Scene = "Assets/DS/Scenes/ShowTest.unity";
        // name: colour, metal, smoothness, metres per picture (0: the model has its own coordinates), cut-out
        static readonly Dictionary<string, (Color c, float m, float s, float tile, bool cut)> Look = new Dictionary<string, (Color, float, float, float, bool)>
        {
            ["lam"] = (Color.white, 0, 1, 1.1f, false), ["paint"] = (Color.white, 0, 1, .45f, false), ["burl"] = (Color.white, 0, 1, .5f, false), ["maple"] = (Color.white, 0, 1, .7f, false), ["wood"] = (Color.white, 0, 1, .7f, false), ["ebony"] = (Color.white, 0, 1, .4f, false), ["ply"] = (Color.white, 0, 1, 1.2f, false), ["brass"] = (new Color(.74f, .60f, .36f), 1, 1, 0, false), ["bronze"] = (new Color(.66f, .54f, .38f), 1, 1, 0, false), ["head"] = (Color.white, 0, 1, 0, false), ["snarehead"] = (Color.white, 0, 1, 0, false), ["kickhead"] = (Color.white, 0, 1, 0, false), ["rug"] = (Color.white, 0, 1, 1.7f, false), ["grillecloth"] = (Color.white, 1, 1, 0, false), ["grille"] = (Color.white, 1, 1, .06f, false),
            ["stencil"] = (Color.white, 0, .3f, 0, true), ["sticker"] = (Color.white, 0, .55f, 0, true), ["print"] = (Color.white, 0, .1f, 0, true), ["rackface"] = (Color.white, .3f, .5f, 0, false), ["screen_daw"] = (Color.black, 0, .8f, 0, false), ["screen_desk"] = (Color.black, 0, .8f, 0, false), ["keys"] = (Color.white, .5f, .4f, 0, false), ["paper"] = (Color.white, 0, .15f, 0, false), ["setlist"] = (Color.white, 0, .15f, 0, false), ["banner"] = (Color.white, 0, .08f, 0, false),
            ["alu"] = (G(.62f), 1, .58f, 0, false), ["chrome"] = (G(.80f), 1, .86f, 0, false), ["steel"] = (G(.48f), 1, .62f, 0, false), ["blackmetal"] = (G(.028f), .85f, .52f, 0, false), ["black"] = (G(.012f), 0, .48f, 0, false), ["satin"] = (G(.016f), 0, .55f, 0, false), ["rubber"] = (G(.018f), 0, .22f, 0, false), ["cloth"] = (G(.018f), 0, .06f, 0, false), ["felt"] = (G(.04f), 0, .04f, 0, false), ["shell"] = (new Color(.012f, .016f, .032f), .1f, .86f, 0, false), ["clear"] = (new Color(.16f, .19f, .21f), 0, .9f, 0, false), ["white"] = (G(.62f), 0, .5f, 0, false), ["red"] = (new Color(.35f, .02f, .015f), 0, .45f, 0, false), ["blue"] = (new Color(.02f, .05f, .22f), 0, .4f, 0, false), ["green"] = (new Color(.02f, .15f, .05f), 0, .4f, 0, false), ["lens"] = (G(.10f), 0, .95f, 0, false), ["glow"] = (new Color(1, .75f, .4f), 0, .4f, 0, false), ["screen"] = (G(.01f), 0, .9f, 0, false), ["tape"] = (new Color(.62f, .58f, .48f), 0, .25f, 0, false), ["gaff"] = (G(.02f), 0, .3f, 0, false), ["card"] = (new Color(.36f, .25f, .15f), 0, .12f, 0, false), ["leather"] = (new Color(.02f, .017f, .015f), 0, .45f, 0, false), ["laptop"] = (G(.35f), 1, .55f, 0, false), ["panel"] = (G(.02f), 0, .5f, 0, false)
        };
        static Color G(float v) => new Color(v, v, v);

        [MenuItem("Day Sheet/Show/Build gear")] public static string All()
        {
            foreach (var d in new[] { Mats, Out }) Directory.CreateDirectory(d); AssetDatabase.Refresh(); foreach (var k in Look) Mat(k.Key); AssetDatabase.SaveAssets(); int n = 0; foreach (var f in Directory.GetFiles(Gear, "*.fbx")) { Prefab(f.Replace('\\', '/')); n++; } SetList(); Banner(); CrowdLods(); AssetDatabase.SaveAssets(); return n + " models, " + Look.Count + " materials";
        }
        static Texture2D T(string n) => AssetDatabase.LoadAssetAtPath<Texture2D>(Tex + n + ".png");
        static Material Mat(string n)
        {
            var p = Mats + n + ".mat"; var m = AssetDatabase.LoadAssetAtPath<Material>(p); if (m == null) { m = new Material(Shader.Find("HDRP/Lit")); AssetDatabase.CreateAsset(m, p); } var l = Look[n]; m.enableInstancing = true; m.SetColor("_BaseColor", l.c); m.SetFloat("_Metallic", l.m); m.SetFloat("_Smoothness", l.s); Texture2D d = T(n + "_d"), nm = T(n + "_n"), k = T(n + "_m"), e = T(n + "_e");
            if (d != null) m.SetTexture("_BaseColorMap", d); if (nm != null) { m.SetTexture("_NormalMap", nm); m.SetFloat("_NormalScale", 1); } if (k != null) { m.SetTexture("_MaskMap", k); m.SetFloat("_SmoothnessRemapMax", l.s); m.SetFloat("_MetallicRemapMax", l.m); } float t = l.tile > 0 ? 1 / l.tile : 1; m.SetTextureScale("_BaseColorMap", new Vector2(t, t));
            m.SetFloat("_AlphaCutoffEnable", l.cut ? 1 : 0); m.SetFloat("_AlphaCutoff", .45f); if (l.cut) m.SetFloat("_DoubleSidedEnable", 0); Color em = n == "glow" ? new Color(1, .62f, .28f) * 700 : n == "screen" ? new Color(.05f, .22f, .16f) * 60 : e != null ? Color.white * (n == "rackface" ? 90 : 160) : Color.black; m.SetFloat("_UseEmissiveIntensity", 0); m.SetColor("_EmissiveColor", em); if (e != null) m.SetTexture("_EmissiveColorMap", e); if (n == "brass" || n == "bronze") m.SetFloat("_DoubleSidedEnable", 1); if (n == "cloth" || n == "rug") m.SetFloat("_DoubleSidedEnable", 1); HDMaterial.ValidateMaterial(m); EditorUtility.SetDirty(m); return m;
        }
        static void Prefab(string f)
        {
            var src = AssetDatabase.LoadAssetAtPath<GameObject>(f); if (src == null) return; string n = Path.GetFileNameWithoutExtension(f); var o = (GameObject)PrefabUtility.InstantiatePrefab(src); PrefabUtility.UnpackPrefabInstance(o, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction); o.name = n;
            foreach (var r in o.GetComponentsInChildren<MeshRenderer>()) { r.sharedMaterials = r.sharedMaterials.Select(q => { var k = q != null ? q.name.Split('.')[0].Split(' ')[0] : "black"; return AssetDatabase.LoadAssetAtPath<Material>(Mats + (Look.ContainsKey(k) ? k : "black") + ".mat"); }).ToArray(); r.gameObject.layer = Layer.Prop; if (n == "CableRun" || n == "CableCoil" || n == "Loom" || r.bounds.size.magnitude < .12f) r.shadowCastingMode = ShadowCastingMode.Off; }
            var all = o.GetComponentsInChildren<Renderer>(); if (all.Length > 0 && (n.StartsWith("Case") || n == "Rack" || n == "Sub" || n == "Top" || n == "Wedge" || n == "Desk" || n == "MerchTable" || n == "DrumKit")) { var b = all[0].bounds; foreach (var r in all) if (n != "DrumKit" || r.name == "DrumKit") b.Encapsulate(r.bounds); if (n == "DrumKit") b = new Bounds(new Vector3(0, .5f, -.18f), new Vector3(2.1f, 1.0f, 2.1f)); var c = o.AddComponent<BoxCollider>(); c.center = o.transform.InverseTransformPoint(b.center); c.size = b.size; o.layer = Layer.Prop; }
            var big = o.GetComponentsInChildren<Transform>(); foreach (var t in big) { var q = System.Text.RegularExpressions.Regex.Replace(t.name, @"\.\d+$", ""); int d = q.LastIndexOf('.'); t.name = d >= 0 ? q.Substring(d + 1) : q; } if (n == "MovingHead") { Set_(o.transform, "Pan", .085f); Set_(o.transform, "Tilt", .165f); Set_(o.transform, "Lens", .101f); }       // parts inside parts lose their place on the way from Blender
            PrefabUtility.SaveAsPrefabAsset(o, Out + n + ".prefab"); Object.DestroyImmediate(o);
        }
        static void Set_(Transform root, string part, float up) { foreach (var t in root.GetComponentsInChildren<Transform>()) if (t.name == part) { t.localPosition = new Vector3(0, up, 0); t.localRotation = Quaternion.identity; t.localScale = Vector3.one; } }
        // A sheet of paper with tonight's songs, taped to the floor.
        static void SetList() { var g = GameObject.CreatePrimitive(PrimitiveType.Quad); g.name = "SetList"; Object.DestroyImmediate(g.GetComponent<Collider>()); g.transform.localScale = new Vector3(.21f, .297f, 1); var r = new GameObject("SetList"); g.transform.SetParent(r.transform); g.transform.localPosition = new Vector3(0, .004f, 0); g.transform.localRotation = Quaternion.Euler(90, 180, 0); g.GetComponent<MeshRenderer>().sharedMaterial = AssetDatabase.LoadAssetAtPath<Material>(Mats + "setlist.mat"); g.layer = Layer.Prop; PrefabUtility.SaveAsPrefabAsset(r, Out + "SetList.prefab"); Object.DestroyImmediate(r); }

        // The cloth behind the drums, hung from eyelets, so it falls in shallow folds.
        static void Banner()
        {
            const int X = 60, Y = 14; const float W = 5.4f, H = 2.7f; var v = new Vector3[(X + 1) * (Y + 1)]; var uv = new Vector2[v.Length]; var f = new List<int>(); for (int j = 0; j <= Y; j++) for (int i = 0; i <= X; i++) { float x = i / (float)X, y = j / (float)Y; int k = j * (X + 1) + i; float sag = Mathf.Abs(Mathf.Sin(x * Mathf.PI * 9)); v[k] = new Vector3((x - .5f) * W, (y - .5f) * H - (1 - sag) * -.012f * y, Mathf.Sin(x * 41 + Mathf.Sin(y * 3)) * .022f * (1.2f - y * .7f) + Mathf.Sin(x * 13) * .018f); uv[k] = new Vector2(1 - x, y); if (i < X && j < Y) { int a = k, b = k + 1, c = k + X + 1, d = k + X + 2; f.AddRange(new[] { a, b, c, b, d, c }); } }
            string p = "Assets/DS/Art/Show/Gear/Banner.asset"; var m = AssetDatabase.LoadAssetAtPath<Mesh>(p); if (m == null) { m = new Mesh(); AssetDatabase.CreateAsset(m, p); } m.Clear(); m.vertices = v; m.uv = uv; m.triangles = f.ToArray(); m.RecalculateNormals(); m.RecalculateTangents(); m.RecalculateBounds(); EditorUtility.SetDirty(m);
            var mt = AssetDatabase.LoadAssetAtPath<Material>(Mats + "banner.mat"); mt.SetFloat("_DoubleSidedEnable", 1); HDMaterial.ValidateMaterial(mt); var g = new GameObject("Banner", typeof(MeshFilter), typeof(MeshRenderer)) { layer = Layer.Prop }; g.GetComponent<MeshFilter>().sharedMesh = m; g.GetComponent<MeshRenderer>().sharedMaterial = mt; PrefabUtility.SaveAsPrefabAsset(g, Out + "Banner.prefab"); Object.DestroyImmediate(g);
        }

        // Four hundred people at sixty thousand triangles each is the whole cost of the show. The same bodies again, with coarser versions inside, for the ones further than an arm's length.
        [MenuItem("Day Sheet/Show/Crowd detail")] public static string CrowdLods()
        {
            const string dir = "Assets/DS/Resources/Show/Crowd/"; var book = Resources.Load<DS.Cast.CrowdBook>("Cast/crowd"); if (book == null) return "no crowd yet"; if (Directory.Exists(dir)) AssetDatabase.DeleteAsset(dir.TrimEnd('/')); Directory.CreateDirectory(dir); AssetDatabase.Refresh(); string r = ""; int i = 0;
            foreach (var m in book.meshes) { if (m == null) continue; var c = Object.Instantiate(m); c.name = m.name; MeshLodUtility.GenerateMeshLods(c, 6); AssetDatabase.CreateAsset(c, dir + m.name + ".asset"); if (i++ < 2) { r += m.name + ": "; for (int k = 0; k < c.lodCount; k++) { long n = 0; for (int q = 0; q < c.subMeshCount; q++) n += c.GetLod(q, k).indexCount / 3; r += n + " "; } } }
            AssetDatabase.SaveAssets(); return i + " bodies  " + r;
        }

        // Our own small world: the venue if it is there, a grey box of the same size if not.
        [MenuItem("Day Sheet/Show/Test scene")] public static string Test()
        {
            var sc = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene); var c = new GameObject("Main Camera") { tag = "MainCamera" }; var cam = c.AddComponent<Camera>(); cam.fieldOfView = 68; cam.nearClipPlane = .04f; cam.farClipPlane = 200; var h = c.AddComponent<HDAdditionalCameraData>(); h.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; h.TAAQuality = HDAdditionalCameraData.TAAQualityLevel.High; h.clearColorMode = HDAdditionalCameraData.ClearColorMode.Color; h.backgroundColorHDR = Color.black; c.AddComponent<AudioListener>(); c.transform.position = new Vector3(1, -2.75f, 27); 
            var v = AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DS/Resources/Set/Venue.prefab"); if (v != null) { var o = (GameObject)PrefabUtility.InstantiatePrefab(v); o.name = "Venue"; } else Box_();
            EditorSceneManager.SaveScene(sc, Scene); return v != null ? "with the venue" : "grey box";
        }
        static void Box_()
        {
            var root = new GameObject("Venue").transform; void B(string n, Vector3 p, Vector3 s, float g, float sm = .2f) { var o = GameObject.CreatePrimitive(PrimitiveType.Cube); o.name = n; o.transform.SetParent(root); o.transform.position = p; o.transform.localScale = s; o.layer = Layer.Ground; var m = new Material(Shader.Find("HDRP/Lit")); m.SetColor("_BaseColor", G(g)); m.SetFloat("_Smoothness", sm); o.GetComponent<MeshRenderer>().sharedMaterial = m; }
            B("pit", new Vector3(1, -4.45f, 27), new Vector3(24, .1f, 22), .06f, .45f); B("stage", new Vector3(1, -4.0f, 36.2f), new Vector3(8.4f, .8f, 5.4f), .035f, .4f); B("wingL", new Vector3(8.1f, -4.0f, 36.2f), new Vector3(5.8f, .8f, 5.4f), .03f); B("wingR", new Vector3(-5, -4.0f, 36.2f), new Vector3(3.6f, .8f, 5.4f), .03f); B("back", new Vector3(1, -2, 39), new Vector3(20, 6, .2f), .05f); B("ceil", new Vector3(1, .6f, 28), new Vector3(24, .2f, 24), .04f); B("left", new Vector3(-9.2f, -2, 28), new Vector3(.2f, 6, 24), .07f); B("right", new Vector3(11.2f, -2, 28), new Vector3(.2f, 6, 24), .07f); B("rear", new Vector3(1, -2, 18), new Vector3(24, 6, .2f), .07f);
            float[] rr = { 5.4f, 6.4f, 7.4f, 8.6f, 11 }, yy = { -4.05f, -3.7f, -3.35f, -3 }; for (int k = 0; k < 4; k++) for (int i = 0; i < 24; i++) { float a = Mathf.Lerp(-200, 20, (i + .5f) / 24) * Mathf.Deg2Rad, r = (rr[k] + rr[k + 1]) / 2; var p = new Vector3(1 + Mathf.Cos(a) * r, 0, 29 + Mathf.Sin(a) * r); if (p.z > 33) continue; var o = GameObject.CreatePrimitive(PrimitiveType.Cube); o.transform.SetParent(root); o.transform.position = new Vector3(p.x, (yy[k] - 4.4f) / 2, p.z); o.transform.localScale = new Vector3(rr[k + 1] - rr[k], yy[k] + 4.4f, r * .19f); o.transform.rotation = Quaternion.Euler(0, -a * Mathf.Rad2Deg, 0); o.layer = Layer.Ground; var m = new Material(Shader.Find("HDRP/Lit")); m.SetColor("_BaseColor", G(.05f)); o.GetComponent<MeshRenderer>().sharedMaterial = m; }
        }
    }

    // When Cast bakes a new audience, its coarser versions follow by themselves.
    class ShowCrowdWatch : AssetPostprocessor { static void OnPostprocessAllAssets(string[] made, string[] a, string[] b, string[] c) { if (System.Array.Exists(made, p => p.EndsWith("Resources/Cast/crowd.asset"))) EditorApplication.delayCall += () => { if (!EditorApplication.isPlayingOrWillChangePlaymode) ShowBuild.CrowdLods(); }; } }
}
