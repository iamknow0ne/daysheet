using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using Unity.Mathematics;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using Object = UnityEngine.Object;

namespace DS.WebEd
{
    // From a finished prefab of the main project (copied to Assets/Source by Tools/port.py) to a light one in Assets/Made:
    // same places, doors, seats and colliders; walls and things merged by material and corner of the house, thinned out, and with their light in the corners of the mesh (Bake.cs).
    public static class Port
    {
        const string Src = "Assets/Source/", Out = "Assets/Made/"; static int rays = 96; static float dense = 1.5f;

        // ---------- the way in, from the command line
        public static void Run()
        {
            var a = Environment.GetCommandLineArgs(); int i = Array.IndexOf(a, "-ds.places"); var want = i > 0 ? a[i + 1].Split(',') : new[] { "bus", "paris" }; if (a.Contains("-ds.fast")) { rays = 48; dense = 1.6f; }
            bool ok = true; Setup.Run(); foreach (var w in want) try { One(w); } catch (Exception e) { ok = false; Debug.LogException(e); Debug.Log("WEB FAILED " + w + ": " + e.Message); } AssetDatabase.SaveAssets(); if (!ok) EditorApplication.Exit(3);
        }
        public static void One(string id)
        {
            var clock = System.Diagnostics.Stopwatch.StartNew(); EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single); Directory.CreateDirectory(Out + "Files/Set"); Directory.CreateDirectory(Out + "Files/Sites"); Directory.CreateDirectory(Out + "Files/Play"); Directory.CreateDirectory(Out + "Mesh"); Directory.CreateDirectory(Out + "Mat"); AssetDatabase.Refresh();
            if (id == "cast") { Goods.People(); return; } if (id == "show") { Goods.Band(); return; } if (id == "ui") { Goods.Paper(); return; } var h = new House { id = id }; if (id == "bus") h.Bus(); else h.Town(); Debug.Log("WEB " + id + " done in " + (int)clock.Elapsed.TotalSeconds + " s"); EditorUtility.UnloadUnusedAssetsImmediate();
        }

        // One mesh in the making: everything of one material in one part of the house.
        class Chunk { public string name; public Material mat; public readonly List<Vector3> v = new List<Vector3>(), n = new List<Vector3>(); public readonly List<Vector4> t = new List<Vector4>(); public readonly List<Color32> c = new List<Color32>(); public readonly List<Vector2> u = new List<Vector2>(), u1 = new List<Vector2>(); public readonly List<int> f = new List<int>(); public readonly List<bool> pipe = new List<bool>(); public int at; public float4[] light; public bool glow; public Renderer made; }

        class House
        {
            public string id; bool bus; readonly Dictionary<string, Chunk> chunks = new Dictionary<string, Chunk>(); readonly Dictionary<Material, List<Chunk>> of = new Dictionary<Material, List<Chunk>>(); readonly HashSet<Renderer> own = new HashSet<Renderer>(); readonly Room room = new Room(); readonly List<Bounds> indoor = new List<Bounds>(); Bounds hall = new Bounds(Vector3.one * 9999, Vector3.zero); int before, after, loose, lids; readonly Dictionary<string, int> heavy = new Dictionary<string, int>();
            readonly Dictionary<Material, Material> loosened = new Dictionary<Material, Material>(); readonly Dictionary<Mesh, Mesh> thin = new Dictionary<Mesh, Mesh>(); Object box; readonly Color[] tint = new Color[12]; readonly List<WebLight.Share> shares = new List<WebLight.Share>();

            static GameObject Bring(string path) { var p = AssetDatabase.LoadAssetAtPath<GameObject>(path); if (p == null) throw new Exception("not here: " + path); var g = (GameObject)PrefabUtility.InstantiatePrefab(p); PrefabUtility.UnpackPrefabInstance(g, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction); g.name = p.name; g.transform.position = p.transform.position; return g; }

            // ---------- a town: its street and its house together, because they light each other
            public void Town()
            {
                var roots = new List<GameObject>(); Site site; if (id == "paris") { roots.Add(Bring(Src + "Files/Set/Street.prefab")); roots.Add(Bring(Src + "Files/Set/Venue.prefab")); site = new GameObject("site").AddComponent<Site>(); typeof(Sites).GetMethod("Paris", BindingFlags.NonPublic | BindingFlags.Static).Invoke(null, new object[] { site }); hall = new Bounds(new Vector3(1, -1.9f, 28.9f), new Vector3(24.5f, 5.4f, 20.6f)); } else { var g = Bring(Src + "Files/Sites/" + id + ".prefab"); roots.Add(g); site = g.GetComponent<Site>(); if (site.show && site.hall.size.x > 1) hall = site.hall; }
                if (site.indoor != null) indoor.AddRange(site.indoor); if (indoor.Count > 4) Debug.Log("WEB " + id + " has " + indoor.Count + " indoor boxes; people look at the first four only");
                foreach (var r in roots) { Count(r, r.name + " before"); Look(r); } foreach (var r in roots) Lamps(r); Fewer(roots); foreach (var r in roots) Take(r.transform); Stand(id != "road"); int raw0 = chunks.Values.Sum(c => c.v.Count); foreach (var c in chunks.Values) { Weld(c); Fine(c); } Debug.Log("WEB " + id + " corners " + raw0 / 1000 + "k, " + chunks.Values.Sum(c => c.v.Count) / 1000 + "k with those that hold light; " + lids + " lids"); Light(); foreach (var r in roots) Save(r, id == "paris" ? "Set/" + r.name : "Sites/" + id, r == roots[roots.Count - 1]);
                string nav = Src + (id == "paris" ? "Files/Play/Nav.asset" : "Files/Sites/" + id + "_nav.asset"); if (File.Exists(nav)) { string to = Out + (id == "paris" ? "Files/Play/Nav.asset" : "Files/Sites/" + id + "_nav.asset"); AssetDatabase.DeleteAsset(to); AssetDatabase.CopyAsset(nav, to); }
            }

            // ---------- the bus: its light was traced long ago and is only moved from pictures into the corners
            public void Bus()
            {
                bus = true; var g = Bring(Src + "Files/Set/Bus.prefab"); Count(g, "before"); Look(g); Fewer(new List<GameObject> { g }); Take(g.transform); foreach (var c in chunks.Values) { bool skin = !c.mat.shader.name.StartsWith("DS/In"); if (skin) c.mat = Loose(c.mat); else { Weld(c); Fine(c); Read(c); } c.at = room.Add(c.v, c.n, c.f, Albedo(c.mat), Cut(c.mat)); } room.skyScale = 1 / 3.5f; room.Build(); int k = 0; foreach (var c in chunks.Values) for (int i = 0; i < c.v.Count; i++) { room.light[c.at + i] = c.light != null ? c.light[i] : 0; k++; } Save(g, "Set/Bus", true);
            }

            // ---------- which things keep a body of their own: what moves, and what some script holds on to
            void Look(GameObject root)
            {
                foreach (var m in root.GetComponentsInChildren<MonoBehaviour>(true)) if (m == null) continue; else if (m is VenueDoor || m is BusDoor || m is Drifter || m is Passer || m is Spinner) Mark(m.gameObject); else if (m is RoadRun rr) { foreach (var l in rr.loops) if (l.what != null) Mark(l.what.gameObject); if (rr.blades != null) foreach (var b in rr.blades) Mark(b.gameObject); } else if (!(m is VenueLights) && !(m is BusLight)) Held(m);
                foreach (var v in root.GetComponentsInChildren<VenueLights>(true)) foreach (var gl in v.glows) if (gl.material != null) glows.Add(gl.material);
            }
            readonly HashSet<Material> glows = new HashSet<Material>(); void Mark(GameObject g) { foreach (var r in g.GetComponentsInChildren<Renderer>(true)) own.Add(r); }
            void Held(MonoBehaviour m) { var o = new SerializedObject(m); var p = o.GetIterator(); while (p.NextVisible(true)) if (p.propertyType == SerializedPropertyType.ObjectReference && p.objectReferenceValue != null) { var g = p.objectReferenceValue is GameObject x ? x : p.objectReferenceValue is Component c && !(c is Spot) && !(c is BusBunk) ? c.gameObject : null; if (g != null && g != m.gameObject) Mark(g); else if (p.objectReferenceValue is Renderer r) own.Add(r); else if (p.objectReferenceValue is MeshFilter f && f.TryGetComponent<Renderer>(out var q)) own.Add(q); } }

            // ---------- lamps, by what switches them
            void Lamps(GameObject root)
            {
                var circuit = new Dictionary<Light, (string, float)>(); foreach (var v in root.GetComponentsInChildren<VenueLights>(true)) { foreach (var l in v.lamps) if (l.light != null) circuit[l.light] = (l.circuit, l.full); foreach (var p in v.panes) if (p.light != null) circuit[p.light] = (null, 0); }
                foreach (var l in root.GetComponentsInChildren<Light>(true))
                {
                    if (l.type == LightType.Directional) continue; string c = "street"; float full = l.intensity; if (circuit.TryGetValue(l, out var q)) { c = q.Item1; full = q.Item2; } if (c == null || full <= 0) continue; var col = l.color.linear; if (l.useColorTemperature) col *= Mathf.CorrelatedColorTemperatureToRGB(l.colorTemperature); float lum = VenueLights.Lum(col); int source = c.EndsWith("work") ? 2 : c == "hall_house" ? 3 : 1, set = Set(l.transform.position);
                    var t = l.transform; var k = new Lamp { at = t.position, dir = t.forward, ax = t.right, ay = t.up, power = full * lum, reach = Mathf.Max(l.range, .5f), source = source, w = l.areaSize.x, h = l.areaSize.y, kind = l.type == LightType.Spot || l.type == LightType.Pyramid || l.type == LightType.Box ? 1 : l.type == LightType.Rectangle || l.type == LightType.Disc ? 2 : l.type == LightType.Tube ? 3 : 0 }; if (k.kind == 0) k.w = bus ? .42f : 0; if (k.kind == 1) { k.cosOut = Mathf.Cos(l.spotAngle * .5f * Mathf.Deg2Rad); k.cosIn = Mathf.Cos(Mathf.Min(l.innerSpotAngle, l.spotAngle * .98f) * .5f * Mathf.Deg2Rad); } room.lamps.Add(k);
                    float amount = full * (k.kind == 2 ? k.w * k.h * 3 : k.kind == 3 ? k.w * 3 : k.kind == 1 ? Mathf.Max(.1f, 1 - k.cosOut) * .5f : 1); for (int s = 0; s < 3; s++) if (s == set) tint[s * 4 + source] += new Color(col.r, col.g, col.b) * amount; var sh = shares.FirstOrDefault(x => x.set == set && x.source == source && x.circuit == c); if (sh == null) shares.Add(sh = new WebLight.Share { set = set, source = source, circuit = c }); sh.part += amount * lum;
                }
            }
            int Set(Vector3 p) { if (hall.Contains(p)) return 2; foreach (var b in indoor) if (b.Contains(p)) return 1; return 0; }

            // ---------- everything that stands still goes into the heap of its material
            void Take(Transform root)
            {
                foreach (var r in root.GetComponentsInChildren<MeshRenderer>(true))
                {
                    var f = r.GetComponent<MeshFilter>(); if (f == null || f.sharedMesh == null) continue; bool on = true; for (var t = r.transform; t != null; t = t.parent) on &= t.gameObject.activeSelf; if (!r.enabled) on = false; if (r.shadowCastingMode == ShadowCastingMode.ShadowsOnly)
                    {   // lids over the rooms: nobody sees them, but they keep the sky out
                        if (on && !bus) for (int s = 0; s < f.sharedMesh.subMeshCount; s++) room.Add(f.sharedMesh.vertices.Select(r.transform.TransformPoint).ToArray(), Normals(f.sharedMesh).Select(n => r.transform.TransformDirection(n).normalized).ToArray(), f.sharedMesh.GetTriangles(s), .03f, false); lids++; Object.DestroyImmediate(r); Object.DestroyImmediate(f); continue;
                    }
                    bool mine = own.Contains(r) || !on; int raw = Tris(f.sharedMesh); before += raw; var mesh = Thin(f.sharedMesh);
                    if (mine) { f.sharedMesh = mesh; r.sharedMaterials = r.sharedMaterials.Select(Loose).ToArray(); r.lightProbeUsage = LightProbeUsage.Off; r.reflectionProbeUsage = ReflectionProbeUsage.Off; r.motionVectorGenerationMode = MotionVectorGenerationMode.ForceNoMotion; loose += Tris(mesh); heavy[r.name + (on ? "" : " (off)")] = (heavy.TryGetValue(r.name + (on ? "" : " (off)"), out int hv) ? hv : 0) + Tris(mesh); if (on && !bus) for (int s = 0; s < mesh.subMeshCount; s++) { var m = s < r.sharedMaterials.Length ? r.sharedMaterials[s] : null; if (m != null && !Clear(m)) room.Add(mesh.vertices.Select(r.transform.TransformPoint).ToArray(), Normals(mesh).Select(n => r.transform.TransformDirection(n).normalized).ToArray(), mesh.GetTriangles(s), Albedo(m), Cut(m)); } continue; }
                    var v = mesh.vertices; var nn = Normals(mesh); var tt = mesh.tangents; var uu = mesh.uv; var u1 = mesh.uv2; var cc = mesh.colors32; var M = r.transform.localToWorldMatrix; bool flip = M.determinant < 0; var e = Vector3.Scale(mesh.bounds.size, r.transform.lossyScale); e = new Vector3(Mathf.Abs(e.x), Mathf.Abs(e.y), Mathf.Abs(e.z)); bool pipe = e.x + e.y + e.z - Mathf.Max(e.x, Mathf.Max(e.y, e.z)) < .55f; var mats = r.sharedMaterials;
                    for (int s = 0; s < mesh.subMeshCount; s++)
                    {
                        var mat = s < mats.Length ? mats[s] : mats.LastOrDefault(); if (mat == null) continue; var tri = mesh.GetTriangles(s); if (tri.Length == 0) continue; var c = Heap(mat, r.bounds.center); var map = new Dictionary<int, int>();
                        for (int i = 0; i < tri.Length; i += 3) { for (int k = 0; k < 3; k++) { int q = tri[i + (flip ? 2 - k : k)]; if (!map.TryGetValue(q, out int w)) { map[q] = w = c.v.Count; c.v.Add(M.MultiplyPoint3x4(v[q])); c.n.Add(r.transform.TransformDirection(Vector3.Scale(nn[q], Inv(r.transform.lossyScale))).normalized); Vector4 t = tt.Length > q ? tt[q] : new Vector4(1, 0, 0, 1); Vector3 td = r.transform.TransformDirection(t).normalized; c.t.Add(new Vector4(td.x, td.y, td.z, flip ? -t.w : t.w)); c.u.Add(uu.Length > q ? uu[q] : Vector2.zero); if (bus) c.u1.Add(u1.Length > q ? u1[q] : Vector2.zero); c.c.Add(cc.Length > q ? cc[q] : new Color32(255, 255, 255, 255)); c.pipe.Add(pipe); } c.f.Add(w); } }
                    }
                    Object.DestroyImmediate(r); Object.DestroyImmediate(f);
                }
            }
            static Vector3 Inv(Vector3 s) => new Vector3(1 / (Mathf.Abs(s.x) < 1e-4f ? 1 : s.x), 1 / (Mathf.Abs(s.y) < 1e-4f ? 1 : s.y), 1 / (Mathf.Abs(s.z) < 1e-4f ? 1 : s.z)); static int Tris(Mesh m) { int n = 0; for (int s = 0; s < m.subMeshCount; s++) n += (int)m.GetIndexCount(s) / 3; return n; }
            static Vector3[] Normals(Mesh m) { var n = m.normals; if (n.Length == m.vertexCount) return n; m.RecalculateNormals(); return m.normals; }
            Chunk Heap(Material m, Vector3 p)
            {
                bool deep = p.y < -.6f, inside = Set(p) > 0; float cell = bus ? 999 : inside ? 11 : 24; string k = m.name + "|" + m.GetEntityId() + "|" + (deep ? "d" : Set(p) == 2 ? "h" : inside ? "i" : "o") + Mathf.FloorToInt(p.x / cell) + "," + Mathf.FloorToInt(p.z / cell); if (chunks.TryGetValue(k, out var c)) return c;
                chunks[k] = c = new Chunk { name = m.name + (bus ? "" : (deep ? " d" : Set(p) == 2 ? " h" : inside ? " i" : " o") + Mathf.FloorToInt(p.x / cell) + "," + Mathf.FloorToInt(p.z / cell)), mat = m, glow = glows.Contains(m) }; if (!of.TryGetValue(m, out var l)) of[m] = l = new List<Chunk>(); l.Add(c); return c;
            }

            // ---------- fewer triangles: a chair does not need five thousand
            Mesh Thin(Mesh m) => thin.TryGetValue(m, out var d) ? d : m;
            void Fewer(List<GameObject> roots)
            {
                var list = new List<(Mesh m, int most, float fine, float rough)>(); var known = new HashSet<Mesh>(); var every = roots.SelectMany(q => q.GetComponentsInChildren<MeshRenderer>(true)).ToList(); var often = every.Select(r => r.GetComponent<MeshFilter>()).Where(f => f != null && f.sharedMesh != null).GroupBy(f => f.sharedMesh).ToDictionary(g => g.Key, g => g.Count()); foreach (var r in every)
                {
                    var f = r.GetComponent<MeshFilter>(); var m = f != null ? f.sharedMesh : null; if (m == null || !known.Add(m)) continue; int n = Tris(m); if (n < 200) continue; var e = Vector3.Scale(m.bounds.size, r.transform.lossyScale); float size = Mathf.Max(Mathf.Abs(e.x), Mathf.Max(Mathf.Abs(e.y), Mathf.Abs(e.z))), scale = size / Mathf.Max(1e-5f, Mathf.Max(m.bounds.size.x, Mathf.Max(m.bounds.size.y, m.bounds.size.z)));
                    if (r.sharedMaterials.Any(x => x != null && Cut(x))) { int most = (int)Mathf.Clamp(2200 * size, 400, 40000); if (n > most * 1.25f) thin[m] = Tight(Less(m, most)); continue; }      // leaves
                    float fine = bus ? own.Contains(r) ? .0024f : .0011f : Mathf.Clamp(.0012f * Mathf.Sqrt(size), .001f, .003f), many = Mathf.Pow(often[m], -.3f);      /* flat things lie on walls two millimetres apart: more than that and they flicker */ list.Add((m, bus ? (int)Mathf.Clamp(4500 * size * many, 500, 110000) : (int)Mathf.Clamp((size < 3 ? 1100 * size : 2400 * size) * many, 200, 42000), fine / scale, (bus ? .0045f : size < 3 ? Mathf.Clamp(size * .008f, .003f, .012f) : fine * 3) / scale));
                }
                if (list.Count == 0) return; string a = Path.GetFullPath("Temp/few.in"), b = Path.GetFullPath("Temp/few.out"); using (var w = new BinaryWriter(File.Create(a)))
                {
                    w.Write(list.Count); foreach (var (m, most, fine, rough) in list)
                    {
                        var v = m.vertices; var n = Normals(m); var u = m.uv; var c = m.colors; w.Write(v.Length); w.Write(m.subMeshCount); w.Write(most); w.Write(fine); w.Write(rough); foreach (var q in v) { w.Write(q.x); w.Write(q.y); w.Write(q.z); }
                        for (int i = 0; i < v.Length; i++) { w.Write(n[i].x); w.Write(n[i].y); w.Write(n[i].z); var k = i < u.Length ? u[i] : Vector2.zero; w.Write(k.x); w.Write(k.y); var l = i < c.Length ? c[i] : Color.white; w.Write(l.r); w.Write(l.g); w.Write(l.b); w.Write(l.a); } for (int s = 0; s < m.subMeshCount; s++) { var t = m.GetTopology(s) == MeshTopology.Triangles ? m.GetTriangles(s) : new int[0]; w.Write(t.Length); foreach (int i in t) w.Write(i); }
                    }
                }
                var tools = Path.GetFullPath("Tools/"); using (var q = System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(tools + ".venv/bin/python", "\"" + tools + "few.py\" \"" + a + "\" \"" + b + "\"") { UseShellExecute = false, RedirectStandardOutput = true, RedirectStandardError = true })) { string said = q.StandardOutput.ReadToEnd() + q.StandardError.ReadToEnd(); q.WaitForExit(); Debug.Log("WEB " + id + " few: " + said.Trim()); if (q.ExitCode != 0) throw new Exception("few.py failed"); }
                using (var z = new BinaryReader(File.OpenRead(b))) foreach (var (m, _, _, _) in list) { var idx = new List<int[]>(); for (int s = 0; s < m.subMeshCount; s++) { var t = new int[z.ReadInt32()]; for (int i = 0; i < t.Length; i++) t[i] = z.ReadInt32(); idx.Add(t); } if (idx.Sum(x => x.Length) / 3 < Tris(m) * .93f) thin[m] = Tight(m, idx); }
                Debug.Log("WEB " + id + " most triangles after thinning: " + string.Join(", ", often.Select(q => (q.Key.name, n: q.Value, z: Tris(Thin(q.Key)) * q.Value)).OrderByDescending(q => q.z).Take(24).Select(q => q.name + " " + q.n + "x" + q.z / q.n + "=" + q.z / 1000 + "k")) + " | all " + often.Sum(q => (long)Tris(Thin(q.Key)) * q.Value) / 1000 + "k");
            }
            static Mesh Tight(Mesh m) { var l = new List<int[]>(); for (int s = 0; s < m.subMeshCount; s++) l.Add(m.GetTriangles(s)); return Tight(m, l); }
            // the same mesh with other triangles, and without the corners nobody uses any more
            static Mesh Tight(Mesh m, List<int[]> idx)
            {
                var to = new int[m.vertexCount]; for (int i = 0; i < to.Length; i++) to[i] = -1; var from = new List<int>(); foreach (var t in idx) for (int i = 0; i < t.Length; i++) { if (to[t[i]] < 0) { to[t[i]] = from.Count; from.Add(t[i]); } t[i] = to[t[i]]; } T[] P<T>(T[] a) => a.Length < to.Length ? null : from.Select(i => a[i]).ToArray();
                var o = new Mesh { name = m.name, indexFormat = from.Count > 65000 ? IndexFormat.UInt32 : IndexFormat.UInt16 }; o.vertices = P(m.vertices); o.normals = P(Normals(m)); if (m.tangents.Length > 0) o.tangents = P(m.tangents); if (m.colors32.Length > 0) o.colors32 = P(m.colors32); if (m.uv.Length > 0) o.uv = P(m.uv); if (m.uv2.Length > 0) o.uv2 = P(m.uv2); o.subMeshCount = idx.Count; for (int s = 0; s < idx.Count; s++) o.SetTriangles(idx[s], s, false); o.RecalculateBounds(); return o;
            }
            // what the player's feet, hands and eyes need must come through the port whole
            void Count(GameObject g, string when) => Debug.Log("WEB " + id + " " + when + ": " + g.GetComponentsInChildren<Spot>(true).Length + " spots, " + g.GetComponentsInChildren<Zone>(true).Length + " zones, " + g.GetComponentsInChildren<Collider>(true).Length + " colliders (" + g.GetComponentsInChildren<MeshCollider>(true).Length + " of them meshes, " + g.GetComponentsInChildren<MeshCollider>(true).Where(c => c.sharedMesh != null).Sum(c => Tris(c.sharedMesh)) / 1000 + "k triangles), " + g.GetComponentsInChildren<BusDoor>(true).Length + " bus doors, " + g.GetComponentsInChildren<VenueDoor>(true).Length + " doors");

            // ---------- corners that say the same thing become one
            void Weld(Chunk c)
            {
                var known = new Dictionary<(int, int, int, int, int, int, int, int), int>(c.v.Count); var to = new int[c.v.Count]; int n = 0; int R(float x, float k) => Mathf.RoundToInt(x * k);
                for (int i = 0; i < to.Length; i++)
                {
                    var p = c.v[i]; var q = c.n[i]; var u = c.u[i]; var l = bus ? c.u1[i] : Vector2.zero; var k = (R(p.x, 5000), R(p.y, 5000), R(p.z, 5000), R(q.x, 60) * 40000 + R(q.y, 60) * 200 + R(q.z, 60), R(u.x, 2000), R(u.y, 2000), R(l.x, 4096) * 5000 + R(l.y, 4096), c.c[i].r | c.c[i].g << 8 | c.c[i].b << 16 | c.c[i].a << 24); if (known.TryGetValue(k, out int j)) { to[i] = j; continue; }
                    known[k] = to[i] = n; if (n != i) { c.v[n] = p; c.n[n] = q; c.t[n] = c.t[i]; c.u[n] = u; c.c[n] = c.c[i]; c.pipe[n] = c.pipe[i]; if (bus) c.u1[n] = l; } n++;
                }
                void Cut_<T>(List<T> a) { if (a.Count > n) a.RemoveRange(n, a.Count - n); } Cut_(c.v); Cut_(c.n); Cut_(c.t); Cut_(c.u); Cut_(c.c); Cut_(c.pipe); if (bus) Cut_(c.u1); for (int i = 0; i < c.f.Count; i++) c.f[i] = to[c.f[i]];
                // a batten, a pipe, a rail: a surface of its own that is narrower than a hand. Hardly any light changes across it, and it need not be cut fine
                var up = new int[n]; for (int i = 0; i < n; i++) up[i] = i; int Top(int i) { while (up[i] != i) i = up[i] = up[up[i]]; return i; } for (int i = 0; i < c.f.Count; i += 3) { int a = Top(c.f[i]); up[Top(c.f[i + 1])] = a; up[Top(c.f[i + 2])] = a; }
                var area = new float[n]; var lo = new Vector3[n]; var hi = new Vector3[n]; for (int i = 0; i < n; i++) { lo[i] = Vector3.one * 1e9f; hi[i] = -lo[i]; } for (int i = 0; i < c.f.Count; i += 3) area[Top(c.f[i])] += Vector3.Cross(c.v[c.f[i + 1]] - c.v[c.f[i]], c.v[c.f[i + 2]] - c.v[c.f[i]]).magnitude / 2; for (int i = 0; i < n; i++) { int t = Top(i); lo[t] = Vector3.Min(lo[t], c.v[i]); hi[t] = Vector3.Max(hi[t], c.v[i]); }
                for (int i = 0; i < n; i++) { int t = Top(i); c.pipe[i] = area[t] / Mathf.Max(1e-4f, (hi[t] - lo[t]).magnitude) < (bus ? .09f : .14f); }
            }

            // ---------- long triangles are cut, or there would be no corner to keep a shadow in
            void Fine(Chunk c)
            {
                if (Clear(c.mat) && !bus || c.mat.name.StartsWith("void")) return; for (int go = 0; go < 7; go++)
                {
                    float ease = 1; var mid = new Dictionary<long, int>(); bool any = false; var f = new List<int>(c.f.Count); int Mid(int a, int b) { long k = a < b ? (long)a << 32 | (uint)b : (long)b << 32 | (uint)a; if (mid.TryGetValue(k, out int q)) return q; q = c.v.Count; mid[k] = q; c.v.Add((c.v[a] + c.v[b]) / 2); c.n.Add((c.n[a] + c.n[b]).normalized); var t = (Vector3)(c.t[a] + c.t[b]); c.t.Add(new Vector4(t.x, t.y, t.z, c.t[a].w)); c.u.Add((c.u[a] + c.u[b]) / 2); if (bus) c.u1.Add((c.u1[a] + c.u1[b]) / 2); c.c.Add(Color32.Lerp(c.c[a], c.c[b], .5f)); c.pipe.Add(c.pipe[a]); return q; }
                    bool Long(int a, int b) { var p = (c.v[a] + c.v[b]) / 2; float most = Most(p, c.n[a]); return (c.v[a] - c.v[b]).sqrMagnitude > most * most * ease; }
                    for (int i = 0; i < c.f.Count; i += 3) { int a = c.f[i], b = c.f[i + 1], d = c.f[i + 2]; ease = c.pipe[a] && Slender(c.v[a], c.v[b], c.v[d]) ? 16 : 1; bool x = Long(a, b), y = Long(b, d), z = Long(d, a); int n = (x ? 1 : 0) + (y ? 1 : 0) + (z ? 1 : 0); if (n == 0) { f.Add(a); f.Add(b); f.Add(d); continue; } any = true; int ab = x ? Mid(a, b) : -1, bd = y ? Mid(b, d) : -1, da = z ? Mid(d, a) : -1; void T(int p, int q, int r) { f.Add(p); f.Add(q); f.Add(r); }
                        if (n == 3) { T(a, ab, da); T(ab, b, bd); T(da, bd, d); T(ab, bd, da); } else if (n == 1) { if (x) { T(a, ab, d); T(ab, b, d); } else if (y) { T(b, bd, a); T(bd, d, a); } else { T(d, da, b); T(da, a, b); } } else if (!x) { T(a, b, bd); T(a, bd, da); T(da, bd, d); } else if (!y) { T(b, d, da); T(b, da, ab); T(ab, da, a); } else { T(d, a, ab); T(d, ab, bd); T(bd, ab, b); } }
                    c.f.Clear(); c.f.AddRange(f); if (!any) break;
                }
            }
            // a pipe or a batten: hardly any light changes across it
            static bool Slender(Vector3 a, Vector3 b, Vector3 c) { float area = Vector3.Cross(b - a, c - a).magnitude, far = Mathf.Max((a - b).magnitude, Mathf.Max((b - c).magnitude, (c - a).magnitude)); return area < far * .13f; }
            float Most(Vector3 p, Vector3 n)
            {
                if (bus) { var q = p - new Vector3(-16, -.12f, -3.4f); return q.y < 2.18f ? .28f : q.x > -3.1f && q.x < 4.9f ? .16f : .27f; } int s = Set(p + n * .12f); if (s > 0) return (s == 2 ? .42f : .40f) * dense; float far = Mathf.Max(0, Mathf.Abs(p.z + 2) - 12) + Mathf.Max(0, Mathf.Abs(p.x + 6) - 22), up = Mathf.Max(0, p.y - 3.5f); return (.62f + far * .10f + up * .18f) * dense;
            }

            // ---------- pictures of light, read at the corners. x day, y strips on the floor, z ceiling lamps, w reading lamps
            readonly Dictionary<Texture, (float3[] p, int w, int h)> read = new Dictionary<Texture, (float3[], int, int)>();
            void Read(Chunk c)
            {
                var m = c.mat; c.light = new float4[c.v.Count]; if (!m.HasProperty("_Lm")) return; var lm = m.GetVector("_Lm"); if (lm.y < .5f) { for (int i = 0; i < c.v.Count; i++) c.light[i] = new float4(lm.z * Mathf.Lerp(.6f, 1.2f, c.n[i].y * .5f + .5f), 0, lm.z, 0); return; }
                string sm = AssetDatabase.GetAssetPath(m), y = File.ReadAllText(sm); float3 G(string prop, Vector2 u) { var t = Tex(y, prop); if (t == null) return 0; if (!read.TryGetValue(t, out var q)) { var px = ((Texture2D)t).GetPixels(); read[t] = q = (px.Select(k => new float3(k.r, k.g, k.b)).ToArray(), t.width, t.height); } int X = Mathf.Clamp((int)(u.x * q.w), 1, q.w - 2), Y = Mathf.Clamp((int)(u.y * q.h), 1, q.h - 2); float3 s = 0; float w = 0; for (int r = 1; r <= 9; r += 2) { for (int a = -r; a <= r; a++) for (int b = -r; b <= r; b++) { if (r > 1 && Mathf.Abs(a) < r - 1 && Mathf.Abs(b) < r - 1) continue; int x = Mathf.Clamp(X + a, 0, q.w - 1), z = Mathf.Clamp(Y + b, 0, q.h - 1); var v = q.p[x + z * q.w]; if (math.csum(v) <= 0) continue; float k = 1f / (1 + a * a + b * b); s += v * k; w += k; } if (w > 0) break; } /* the edge of an island is empty: look a little further */ return s / math.max(w, 1e-4f); }
                float Lum(float3 q) => math.dot(q, new float3(.2126f, .7152f, .0722f)); bool deck = lm.x < .5f; for (int i = 0; i < c.v.Count; i++) { var u = c.u1[i]; float D = Lum(G("_LmD", u)), A = Lum(G("_LmA", u)), L = Lum(G("_LmL", u)), R = 0; if (deck) { D = Mathf.Lerp(D, Lum(G("_LmE", u)), .35f); A = Mathf.Lerp(A, Lum(G("_LmB", u)), .35f); R = Lum(G("_LmR", u)); } c.light[i] = new float4(D, A, L, R); }
            }
            static readonly Dictionary<string, Texture> found = new Dictionary<string, Texture>(); static Texture Tex(string yaml, string prop) { int i = yaml.IndexOf("- " + prop + ":"); if (i < 0) return null; int g = yaml.IndexOf("guid: ", i), e = yaml.IndexOf("m_Scale", i); if (g < 0 || g > e) return null; string k = yaml.Substring(g + 6, 32); if (!found.TryGetValue(k, out var t)) found[k] = t = AssetDatabase.LoadAssetAtPath<Texture>(AssetDatabase.GUIDToAssetPath(k)); return t; }

            // ---------- the light of a town. The bus stands in it and takes some of it away.
            void Stand(bool there)
            {
                if (!there) return; var p = AssetDatabase.LoadAssetAtPath<GameObject>(Src + "Files/Set/Bus.prefab"); if (p == null) return; var c = GameObject.CreatePrimitive(PrimitiveType.Cube); var m = c.GetComponent<MeshFilter>().sharedMesh; Object.DestroyImmediate(c); var at = new Vector3(-16, 2.15f, -3.4f); var s = new Vector3(13.9f, 3.6f, 2.45f); room.Add(m.vertices.Select(v => at + Vector3.Scale(v, s)).ToArray(), m.normals, m.triangles, .15f, false);
            }
            void Light()
            {
                foreach (var c in chunks.Values) if (!Clear(c.mat)) c.at = room.Add(c.v, c.n, c.f, Albedo(c.mat), Cut(c.mat)); else c.at = -1; var t = System.Diagnostics.Stopwatch.StartNew(); room.Build(); if (chunks.Count > 0) room.Trace(rays, 3); else room.Trace(12, 1);      /* the road has nothing that stands still */ foreach (var c in chunks.Values) { c.light = new float4[c.v.Count]; if (c.at >= 0) for (int i = 0; i < c.v.Count; i++) c.light[i] = room.light[c.at + i]; } Debug.Log("WEB " + id + " light: " + room.pos.Count + " corners, " + room.alb.Count + " triangles, " + room.lamps.Count + " lamps, " + t.Elapsed.TotalSeconds.ToString("0") + " s");
                var sum = new float4[3]; var num = new int[3]; foreach (var c in chunks.Values) for (int i = 0; i < c.v.Count; i += 5) { int s = Set(c.v[i] + c.n[i] * .12f); sum[s] += c.light[i]; num[s]++; } for (int s = 0; s < 3; s++) Debug.Log("WEB " + id + " mean light of " + new[] { "outside", "rooms", "hall" }[s] + " (sky share, then nits: lamps, work, house) " + (sum[s] / math.max(1, num[s])).ToString("0.000", System.Globalization.CultureInfo.InvariantCulture) + " | " + string.Join(" ", shares.Where(q => q.set == s).Select(q => q.circuit + ":" + q.part.ToString("0"))));
                foreach (var g in room.lamps.GroupBy(q => q.kind)) Debug.Log("WEB " + id + " lamps of kind " + g.Key + ": " + g.Count() + ", power " + g.Min(q => q.power) + " to " + g.Max(q => q.power) + ", reach " + g.Min(q => q.reach) + " to " + g.Max(q => q.reach) + ", size " + g.Max(q => q.w) + " x " + g.Max(q => q.h));
                for (int i = 0; i < 12; i++) { float l = VenueLights.Lum(tint[i]); tint[i] = l > 1e-4f ? tint[i] / l : new Color(1, .85f, .7f); tint[i].a = 1; }
            }
            WebVolume Air(GameObject root)
            {
                var all = new Bounds(); if (bus) all.SetMinMax(new Vector3(-7.15f, .1f, -1.35f) + root.transform.position, new Vector3(7.15f, 4.1f, 1.35f) + root.transform.position); else { float lo = -.6f; foreach (var b in indoor) lo = Mathf.Min(lo, b.min.y); lo = Mathf.Max(lo, -6); float hi = Mathf.Max(6, hall.size.y > 0 ? hall.max.y : 6); all.SetMinMax(id == "road" ? new Vector3(-40, -1, -16) : new Vector3(-46, lo, -11), id == "road" ? new Vector3(24, 7, 16) : new Vector3(42, hi, id == "paris" ? 45 : 62)); }
                float step = bus ? .24f : .8f * Mathf.Sqrt(dense); int X = Mathf.CeilToInt(all.size.x / step), Y = Mathf.CeilToInt(all.size.y / (bus ? .24f : .7f)), Z = Mathf.CeilToInt(all.size.z / step); Bounds? hollow = bus || id == "road" ? (Bounds?)null : new Bounds(new Vector3(-16, 1.9f, -3.4f), new Vector3(13.9f, 4.4f, 2.5f)); var a = room.Air(all.min, all.size, X, Y, Z, bus ? 256 : Mathf.Max(48, rays), hollow);
                var v = ScriptableObject.CreateInstance<WebVolume>(); v.name = id + " air"; v.min = all.min - root.transform.position; v.size = all.size; v.nx = X; v.ny = Y; v.nz = Z; v.data = new byte[a.Length * 8]; for (int i = 0; i < a.Length; i++) for (int k = 0; k < 4; k++) { ushort q = Mathf.FloatToHalf(Mathf.Clamp(a[i][k], -60000, 60000)); v.data[i * 8 + k * 2] = (byte)q; v.data[i * 8 + k * 2 + 1] = (byte)(q >> 8); } Debug.Log("WEB " + id + " air: " + X + " x " + Y + " x " + Z); return v;
            }

            // ---------- writing it down
            void Save(GameObject root, string name, bool last)
            {
                string file = Out + "Mesh/" + id + ".asset"; if (box == null) { AssetDatabase.DeleteAsset(file); box = new Mesh { name = id }; AssetDatabase.CreateAsset(box, file); }
                if (last)
                {
                    var under = new GameObject("walls").transform; under.SetParent(root.transform, false); under.position = Vector3.zero; foreach (var c in chunks.Values) { var m = Write(c); if (m == null) continue; AssetDatabase.AddObjectToAsset(m, box); var g = new GameObject(c.name); g.transform.SetParent(under, false); g.AddComponent<MeshFilter>().sharedMesh = m; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterial = c.mat; r.lightProbeUsage = LightProbeUsage.Off; r.reflectionProbeUsage = ReflectionProbeUsage.Off; r.motionVectorGenerationMode = MotionVectorGenerationMode.ForceNoMotion; r.shadowCastingMode = bus || Clear(c.mat) || !c.n.Where((n, i) => i % 7 == 0).Select((n, i) => c.v[Mathf.Min(i * 7, c.v.Count - 1)] + n * .12f).Any(p => Set(p) == 0) ? ShadowCastingMode.Off : ShadowCastingMode.On; c.made = r; }
                    foreach (var v in Object.FindObjectsByType<VenueLights>(FindObjectsInactive.Include, FindObjectsSortMode.None)) { foreach (var g in v.glows) { var on = new List<Renderer>(); if (g.on != null) on.AddRange(g.on.Where(r => r != null)); if (g.material != null && of.TryGetValue(g.material, out var l)) on.AddRange(l.Where(c => c.made != null).Select(c => c.made)); g.on = on.Distinct().ToArray(); } v.panes.Clear(); foreach (var a in v.airs) if (a.volume != null) a.volume.sharedProfile = null; }
                    var w = root.AddComponent<WebLight>(); w.bus = bus; w.hall = hall; w.tint = tint; w.shares = shares.ToArray(); w.volume = Air(root); AssetDatabase.AddObjectToAsset(w.volume, box);
                }
                foreach (var m in thin.Values) if (m != null && !AssetDatabase.Contains(m) && root.GetComponentsInChildren<MeshFilter>(true).Any(f => f.sharedMesh == m)) AssetDatabase.AddObjectToAsset(Closed(m), box);
                foreach (var l in root.GetComponentsInChildren<Light>(true)) { bool lamp = root.GetComponentsInChildren<StreetLamp>(true).Any(s => s.lamp == l); if (lamp) { l.intensity = 0; l.range = .01f; l.shadows = LightShadows.None; l.cullingMask = 0; } else Object.DestroyImmediate(l); } foreach (var p in root.GetComponentsInChildren<ReflectionProbe>(true)) Object.DestroyImmediate(p); foreach (var p in root.GetComponentsInChildren<StreetMirror>(true)) Object.DestroyImmediate(p);
                int lost = 0; foreach (var t in root.GetComponentsInChildren<Transform>(true)) lost += GameObjectUtility.RemoveMonoBehavioursWithMissingScript(t.gameObject); for (int go = 0; go < 6; go++) foreach (var t in root.GetComponentsInChildren<Transform>(true)) if (t != null && t != root.transform && t.childCount == 0 && t.GetComponents<Component>().Length == 1 && !Needed(t)) Object.DestroyImmediate(t.gameObject);
                string to = Out + "Files/" + name + ".prefab"; PrefabUtility.SaveAsPrefabAsset(root, to); Count(root, root.name + " after"); if (!last) return; AssetDatabase.SaveAssets(); after = chunks.Values.Sum(c => c.f.Count / 3);
                Debug.Log("WEB " + id + " heaviest: " + string.Join(", ", chunks.Values.OrderByDescending(c => c.f.Count).Take(14).Select(c => c.name + " " + c.f.Count / 3000 + "k")) + " | moving: " + string.Join(", ", heavy.OrderByDescending(q => q.Value).Take(14).Select(q => q.Key + " " + q.Value / 1000 + "k")) + " | thinned: " + string.Join(", ", thin.Where(q => q.Key != q.Value).OrderByDescending(q => Tris(q.Key)).Take(14).Select(q => q.Key.name + " " + Tris(q.Key) / 1000 + ">" + (Tris(q.Value) / 1000f).ToString("0.0"))));
                Debug.Log("WEB " + id + ": " + before / 1000 + "k triangles became " + after / 1000 + "k in " + chunks.Count + " pieces and " + loose / 1000 + "k that move; " + chunks.Values.Sum(c => c.v.Count) / 1000 + "k corners; " + chunks.Values.Select(c => c.mat).Distinct().Count() + " materials; " + new FileInfo(file).Length / 1048576 + " MB"); room.Dispose();
            }
            // Empty things others look for by name or hold on to.
            bool Needed(Transform t) { if (keep == null) { keep = new HashSet<Transform>(); foreach (var m in Object.FindObjectsByType<MonoBehaviour>(FindObjectsInactive.Include, FindObjectsSortMode.None)) { if (m == null) continue; var p = new SerializedObject(m).GetIterator(); while (p.NextVisible(true)) if (p.propertyType == SerializedPropertyType.ObjectReference) { if (p.objectReferenceValue is Transform q) keep.Add(q); else if (p.objectReferenceValue is GameObject g) keep.Add(g.transform); } } } return keep.Contains(t) || t.name == "Rig" || t.name.StartsWith("PA_") || t.name == "Backdrop" || t.name == "DrumRiser" || t.name.StartsWith("queue_") || t.name == "Queue" || t.name.StartsWith("Hit_"); } HashSet<Transform> keep;

            struct Point { public Vector3 p; public sbyte nx, ny, nz, nw, tx, ty, tz, tw; public Color32 c; public Vector2 u; public ushort a, b, d, e; }
            static readonly VertexAttributeDescriptor[] Form = { new VertexAttributeDescriptor(VertexAttribute.Position), new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.SNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.Tangent, VertexAttributeFormat.SNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.Color, VertexAttributeFormat.UNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.TexCoord0, VertexAttributeFormat.Float32, 2), new VertexAttributeDescriptor(VertexAttribute.TexCoord1, VertexAttributeFormat.Float16, 4) };
            Mesh Write(Chunk c)
            {
                if (c.f.Count == 0) return null; var p = new Point[c.v.Count]; sbyte S(float x) => (sbyte)Mathf.RoundToInt(Mathf.Clamp(x, -1, 1) * 127); ushort H(float x) => Mathf.FloatToHalf(Mathf.Clamp(x, 0, 60000)); for (int i = 0; i < p.Length; i++) { var n = c.n[i]; var t = c.t[i]; var l = c.light != null ? c.light[i] : 0; p[i] = new Point { p = c.v[i], nx = S(n.x), ny = S(n.y), nz = S(n.z), nw = S(Set(c.v[i] + n * .12f) - 1), tx = S(t.x), ty = S(t.y), tz = S(t.z), tw = S(t.w), c = c.c[i], u = c.u[i], a = H(l.x), b = H(l.y), d = H(l.z), e = H(l.w) }; }
                var m = new Mesh { name = c.name, indexFormat = p.Length > 65000 ? IndexFormat.UInt32 : IndexFormat.UInt16 }; m.SetVertexBufferParams(p.Length, Form); m.SetVertexBufferData(p, 0, 0, p.Length); m.SetTriangles(c.f, 0, false); m.RecalculateBounds(); m.Optimize(); return Closed(m);
            }

            // Nobody reads it while the game runs: the browser gives it to the graphics chip and forgets it.
            static Mesh Closed(Mesh m) { var o = new SerializedObject(m); var p = o.FindProperty("m_IsReadable"); if (p != null) { p.boolValue = false; o.ApplyModifiedPropertiesWithoutUndo(); } return m; }

            // ---------- materials
            Material Loose(Material m) { if (m == null) return null; if (loosened.TryGetValue(m, out var l)) return l; string f = Out + "Mat/" + (bus ? "bus_" : "") + m.name + "." + AssetDatabase.AssetPathToGUID(AssetDatabase.GetAssetPath(m)).Substring(0, 6) + ".loose.mat"; Prepare(m); l = AssetDatabase.LoadAssetAtPath<Material>(f); if (l == null) { l = new Material(m); AssetDatabase.CreateAsset(l, f); } else l.CopyPropertiesFromMaterial(m); l.shader = m.shader; if (bus && m.shader.name.StartsWith("DS/In")) l.DisableKeyword("DS_LOOSE"); l.EnableKeyword("DS_LOOSE"); EditorUtility.SetDirty(l); return loosened[m] = l; }
            static readonly Dictionary<Material, float> albedo = new Dictionary<Material, float>();
            static float Albedo(Material m)
            {
                if (albedo.TryGetValue(m, out float a)) return a; Prepare(m); string t = m.HasProperty("_Alb") ? "_Alb" : m.HasProperty("_BaseColorMap") ? "_BaseColorMap" : null; var k = m.HasProperty("_Tint") ? m.GetColor("_Tint").linear : m.HasProperty("_BaseColor") ? m.GetColor("_BaseColor").linear : Color.gray; float l = VenueLights.Lum(k); var tex = t != null ? m.GetTexture(t) : null; if (tex != null) l *= VenueLights.Lum(Mean(tex)); return albedo[m] = Mathf.Clamp(l, .01f, .85f);
            }
            static readonly Dictionary<Texture, Color> mean = new Dictionary<Texture, Color>();
            static Color Mean(Texture t) { if (mean.TryGetValue(t, out var c)) return c; var r = RenderTexture.GetTemporary(16, 16, 0, RenderTextureFormat.ARGBFloat, RenderTextureReadWrite.Linear); Graphics.Blit(t, r); var was = RenderTexture.active; RenderTexture.active = r; var q = new Texture2D(16, 16, TextureFormat.RGBAFloat, false, true); q.ReadPixels(new Rect(0, 0, 16, 16), 0, 0); RenderTexture.active = was; RenderTexture.ReleaseTemporary(r); c = Color.black; foreach (var p in q.GetPixels()) c += p / 256; Object.DestroyImmediate(q); return mean[t] = c; }
            static bool Cut(Material m) => m.shader.name == "DS/OutCut" || m.shader.name == "DS/InCut" || m.shader.name == "DS/Paint" || m.shader.name == "DS/Lit" && m.GetFloat("_AlphaCutoffEnable") > .5f;
            static bool Clear(Material m) { Prepare(m); return m.renderQueue >= 3000; }      // glass
        }

        // The Mac's settings, said in our shader's words.
        static readonly HashSet<Material> ready = new HashSet<Material>();
        public static void Prepare(Material m)
        {
            if (m == null || !ready.Add(m)) return; if (m.shader.name != "DS/Lit") { if (m.HasProperty("_CullMode")) m.SetFloat("_CullMode", m.shader.name.EndsWith("Cut") ? 0 : 2); m.renderQueue = -1; EditorUtility.SetDirty(m); return; }
            string y = File.ReadAllText(AssetDatabase.GetAssetPath(m)); float F(string n, float d) { int i = y.IndexOf("- " + n + ": "); if (i < 0) return d; i += n.Length + 4; int e = y.IndexOf('\n', i); return float.TryParse(y.Substring(i, e - i), System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out var v) ? v : d; }
            bool cut = F("_AlphaCutoffEnable", 0) > .5f, glass = F("_SurfaceType", 0) > .5f, both = F("_DoubleSidedEnable", 0) > .5f; if (cut) m.EnableKeyword("DS_CUT"); else m.DisableKeyword("DS_CUT"); m.SetFloat("_Masked", m.GetTexture("_MaskMap") != null ? 1 : 0); m.SetFloat("_CullMode", both || glass ? 0 : 2); m.SetFloat("_Src", glass ? 5 : 1); m.SetFloat("_Dst", glass ? 10 : 0); m.SetFloat("_ZW", glass ? 0 : 1); m.renderQueue = glass ? 3000 : cut ? 2450 : 2000; m.SetOverrideTag("RenderType", glass ? "Transparent" : cut ? "TransparentCutout" : "Opaque"); EditorUtility.SetDirty(m);
        }

        static MethodInfo make; static object[] args;
        // Unity's own thinning (meant for its levels of detail): halves until it is few enough.
        public static Mesh Less(Mesh m, int most)
        {
            if (make == null) { var t = typeof(Editor).Assembly.GetType("UnityEditor.MeshLodUtility"); if (t == null) throw new Exception("no MeshLodUtility"); make = t.GetMethods(BindingFlags.Static | BindingFlags.Public).Where(x => x.Name == "GenerateMeshLods" && x.GetParameters()[0].ParameterType == typeof(Mesh)).OrderByDescending(x => x.GetParameters().Length).First(); Debug.Log("WEB thinning with " + make); }
            var q = Object.Instantiate(m); q.name = m.name; var p = make.GetParameters(); args = new object[p.Length]; args[0] = q; for (int i = 1; i < p.Length; i++) args[i] = p[i].ParameterType == typeof(int) ? 12 : p[i].HasDefaultValue ? p[i].DefaultValue : Activator.CreateInstance(p[i].ParameterType); make.Invoke(null, args); int n = q.lodCount; if (n < 2) return m;
            int at = 0; for (int l = 0; l < n; l++) { at = l; int c = 0; for (int s = 0; s < q.subMeshCount; s++) c += (int)q.GetLod(s, l).indexCount / 3; if (c <= most) break; }
            var idx = new List<int[]>(); for (int s = 0; s < q.subMeshCount; s++) idx.Add(q.GetIndices(s, at, true));
            var o = Object.Instantiate(m); o.name = m.name; o.subMeshCount = idx.Count; for (int s = 0; s < idx.Count; s++) o.SetTriangles(idx[s], s, false); Object.DestroyImmediate(q); o.OptimizeIndexBuffers(); return o;
        }
    }
}
