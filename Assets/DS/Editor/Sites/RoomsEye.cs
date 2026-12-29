using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;

namespace DS.Ed
{
    // Stills of a house without play mode, at any hour, with the house in any state. Everything else in the open scene is put to sleep for the moment and woken again.
    public static class RoomsEye
    {
        [Serializable] class Look { public string state = "work"; public float minute = 690, fov = 74; public float[] at, to; }
        [Serializable] class Looks { public Look[] looks; }

        // Three calls with a frame between them, because the renderer only notices then what has gone: Open("lille")   Run("lille")   Shut()
        // Hide() comes first, in a call of its own: a frame has to pass before anything new is put up, or the renderer keeps what was there.
        public static string Hide()
        {
            Clear(); foreach (var g in SceneManager.GetActiveScene().GetRootGameObjects()) if (g.activeSelf && (g.name == "Street" || g.name == "Venue" || g.name == "Greybox" || g.name == "site_open" || g.GetComponent<Site>() != null)) g.SetActive(false);
            Wake(); return "hidden; still awake: " + string.Join(", ", SceneManager.GetActiveScene().GetRootGameObjects().Where(g => g.activeSelf).Select(g => g.name + " " + g.GetComponentsInChildren<MeshRenderer>().Length)) + "; renderers in all: " + UnityEngine.Object.FindObjectsByType<MeshRenderer>(FindObjectsSortMode.None).Length;
        }
        public static string Open(string id, bool street = true)
        {
            new GameObject("rooms_sky").AddComponent<Daylight>(); int n = 0;
            foreach (var p in street ? new[] { RoomsMats.Art + "/" + id + ".prefab", "Assets/DS/Art/Sites/Grounds/" + id + ".prefab" } : new[] { RoomsMats.Art + "/" + id + ".prefab" }) { var a = AssetDatabase.LoadAssetAtPath<GameObject>(p); if (a == null) continue; var o = UnityEngine.Object.Instantiate(a); o.name = n++ == 0 ? "rooms_open" : "rooms_street"; }
            if (n < 2)      // no street yet: plain ground, with a hole where a house has a cellar
            {
                RoomsMats.Begin(); var m = RoomsMats.Get("asphalt_in"); var site = Root == null ? null : Root.GetComponent<Site>(); var deep = site == null ? new List<Bounds>() : site.indoor.Where(b => b.min.y < -1).ToList();
                var xs = deep.SelectMany(b => new[] { b.min.x, b.max.x }).Concat(new[] { -70f, 70f }).Distinct().OrderBy(v => v).ToArray(); var zs = deep.SelectMany(b => new[] { b.min.z, b.max.z }).Concat(new[] { -40f, 80f }).Distinct().OrderBy(v => v).ToArray();
                for (int i = 0; i + 1 < xs.Length; i++) for (int k = 0; k + 1 < zs.Length; k++)
                { var r = new Vector4(xs[i], xs[i + 1], zs[k], zs[k + 1]); if (deep.Any(b => b.Contains(new Vector3((r.x + r.y) / 2, b.center.y, (r.z + r.w) / 2)))) continue; var q = GameObject.CreatePrimitive(PrimitiveType.Cube); q.name = "rooms_ground"; q.transform.position = new Vector3((r.x + r.y) / 2, -.26f, (r.z + r.w) / 2); q.transform.localScale = new Vector3(r.y - r.x, .2f, r.w - r.z); q.GetComponent<Renderer>().sharedMaterial = m; q.GetComponent<Renderer>().renderingLayerMask = Daylight.Outside; q.layer = Layer.Ground; }
            }
            var eyes = new GameObject("rooms_eyes"); var v = eyes.AddComponent<Volume>(); v.isGlobal = true; v.priority = 99; v.sharedProfile = ScriptableObject.CreateInstance<VolumeProfile>(); v.sharedProfile.Add<Exposure>().adaptationMode.Override(AdaptationMode.Fixed); Wake(); return "open " + id;
        }
        static readonly Dictionary<Material, Color> was = new Dictionary<Material, Color>();
        public static string Shut()
        {
            Clear(); foreach (var g in SceneManager.GetActiveScene().GetRootGameObjects()) if (g.name == "Street" || g.name == "Venue") g.SetActive(true); Wake(); return "shut";
        }
        public static string Clear()
        {
            foreach (var m in was) if (m.Key != null) m.Key.SetColor("_EmissiveColor", m.Value); was.Clear();
            foreach (var g in SceneManager.GetActiveScene().GetRootGameObjects()) if (g.name.StartsWith("rooms_")) UnityEngine.Object.DestroyImmediate(g); Wake(); return "clear";
        }
        static void Wake() { EditorApplication.QueuePlayerLoopUpdate(); SceneView.RepaintAll(); }
        static GameObject Root => GameObject.Find("/rooms_open");

        // Takes the pictures that Blender asked for in Captures/rooms/<id>_looks.json: u_<id>_0.jpg and so on.
        public static string Run(string id, int from = 0, int to = 99)
        {
            var l = JsonUtility.FromJson<Looks>(File.ReadAllText("Captures/rooms/" + id + "_looks.json")).looks; string s = ""; float sky = -1;
            for (int i = from; i < l.Length && i <= to; i++) { if (l[i].minute != sky) { sky = l[i].minute; Sky(sky); } s += i + ":" + Shot(Root, "u_" + id + "_" + i, l[i].state, V(l[i].at), V(l[i].to), l[i].fov) + " "; }
            return s;
        }
        static Vector3 V(float[] a) => new Vector3(a[0], a[1], a[2]);

        // The real sky at a minute of the day, with eyes that adapt at once.
        static void Sky(float minute) { if (Daylight.It == null) Daylight.Set(minute, 0); Daylight.It.Refresh(minute, 0); var late = typeof(Daylight).GetMethod("LateUpdate", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Public); late?.Invoke(Daylight.It, null); }

        static void Dress(GameObject root, string state, Vector3 at)
        {
            var v = root.GetComponent<VenueLights>(); var site = root.GetComponent<Site>(); string seen = VenueLights.Seen(site, at); float day = VenueLights.Lum(Daylight.Street);
            foreach (var l in v.lamps) { float q = House.Level(l.circuit, state); l.light.enabled = q > .004f && (seen == "all" || seen.Contains(l.room)); l.light.intensity = l.full * q; }
            foreach (var g in v.glows) { if (!was.ContainsKey(g.material)) was[g.material] = g.full; g.material.SetColor("_EmissiveColor", g.full * (g.circuit == "sky" ? day : House.Level(g.circuit, state))); }       // on the asset itself, put back by Shut: the renderer draws in batches and would not see it otherwise
            foreach (var x in v.airs) if (x.volume.sharedProfile.TryGet<IndirectLightingController>(out var ic)) { VenueLights.Fill(ic, VenueLights.Bounce(x, n => House.Level(n, state)), x.shine); if (x.volume.sharedProfile.TryGet<Exposure>(out var ex)) ex.compensation.value = VenueLights.Ev(x, state); }
            v.Windows(seen);
        }

        public static string Shot(GameObject root, string name, string state, Vector3 at, Vector3 to, float fov = 74, int w = 1200, int h = 675, int frames = 20)
        {
            Dress(root, state, at); var c = Eye(at, to, fov, w, h, out var cam, out var rt); var watch = System.Diagnostics.Stopwatch.StartNew(); for (int i = 0; i < frames; i++) cam.Render();
            var old = RenderTexture.active; RenderTexture.active = rt; var t = new Texture2D(w, h, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, w, h), 0, 0); RenderTexture.active = old; Directory.CreateDirectory("Captures/rooms"); File.WriteAllBytes("Captures/rooms/" + name + ".jpg", t.EncodeToJPG(88));
            UnityEngine.Object.DestroyImmediate(t); UnityEngine.Object.DestroyImmediate(c); rt.Release(); UnityEngine.Object.DestroyImmediate(rt); return watch.ElapsedMilliseconds + "ms";
        }
        static GameObject Eye(Vector3 at, Vector3 to, float fov, int w, int h, out Camera cam, out RenderTexture rt)
        {
            var c = new GameObject("rooms eye") { hideFlags = HideFlags.DontSave }; cam = c.AddComponent<Camera>(); var hd = c.AddComponent<HDAdditionalCameraData>(); c.transform.position = at; c.transform.LookAt(to); cam.fieldOfView = Camera.HorizontalToVerticalFieldOfView(fov, (float)w / h); cam.nearClipPlane = .04f; cam.farClipPlane = 260; hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; cam.enabled = false; rt = new RenderTexture(w, h, 24, GraphicsFormat.R8G8B8A8_SRGB); cam.targetTexture = rt; return c;
        }

        // Milliseconds of one frame at 2560 x 1440 from a point, with the house and without it.
        public static string Cost(string state, float minute, Vector3 at, Vector3 to)
        {
            var root = Root; Sky(minute); Dress(root, state, at); var c = Eye(at, to, 78, 2560, 1440, out var cam, out var rt); var t = new Texture2D(1, 1, TextureFormat.RGB24, false); string s = "";
            for (int pass = 0; pass < 2; pass++) { if (pass == 1) root.SetActive(false); var w = new System.Diagnostics.Stopwatch(); for (int i = 0; i < 70; i++) { if (i == 20) w.Start(); cam.Render(); RenderTexture.active = rt; t.ReadPixels(new Rect(0, 0, 1, 1), 0, 0); RenderTexture.active = null; } s += (pass == 0 ? "with " : ", without ") + (w.Elapsed.TotalMilliseconds / 50).ToString("F1") + " ms"; }
            UnityEngine.Object.DestroyImmediate(c); rt.Release(); UnityEngine.Object.DestroyImmediate(rt); UnityEngine.Object.DestroyImmediate(t); root.SetActive(true); return s;
        }

        // Can everybody walk everywhere from the public door? Bakes the same mesh as the game does, looks, and throws it away. Doors do not count as walls.
        public static string Walk()
        {
            var root = Root; Physics.SyncTransforms();
            var src = new List<UnityEngine.AI.NavMeshBuildSource>(); var box = new Bounds(new Vector3(0, 0, 25), new Vector3(130, 40, 100)); UnityEngine.AI.NavMeshBuilder.CollectSources(box, 1 << Layer.Ground | 1 << Layer.Prop, UnityEngine.AI.NavMeshCollectGeometry.PhysicsColliders, 0, new List<UnityEngine.AI.NavMeshBuildMarkup>(), src);
            var s = UnityEngine.AI.NavMesh.GetSettingsByIndex(0); s.agentRadius = .22f; s.agentHeight = 1.55f; s.agentClimb = .33f; s.agentSlope = 48; s.overrideVoxelSize = true; s.voxelSize = .055f; s.minRegionArea = .4f; s.overrideTileSize = true; s.tileSize = 256; var d = UnityEngine.AI.NavMeshBuilder.BuildNavMeshData(s, src, box, Vector3.zero, Quaternion.identity); UnityEngine.AI.NavMesh.RemoveAllNavMeshData(); var h = UnityEngine.AI.NavMesh.AddNavMeshData(d);
            var spots = root.GetComponentsInChildren<Spot>(); var bad = new List<string>(); var path = new UnityEngine.AI.NavMeshPath(); UnityEngine.AI.NavMesh.SamplePosition(new Vector3(0, 0, -1), out var a, 3, -1);
            foreach (var p in spots) if (!UnityEngine.AI.NavMesh.SamplePosition(p.transform.position, out var b, 1.2f, -1) || !UnityEngine.AI.NavMesh.CalculatePath(a.position, b.position, -1, path) || path.status != UnityEngine.AI.NavMeshPathStatus.PathComplete) bad.Add(p.place + p.transform.position.ToString("F1") + (b.hit ? " got to " + (path.corners.Length > 0 ? path.corners[path.corners.Length - 1].ToString("F1") : "nowhere") : " off the mesh"));
            UnityEngine.AI.NavMesh.RemoveNavMeshData(h); UnityEngine.Object.DestroyImmediate(d); return (spots.Length - bad.Count) + " of " + spots.Length + " spots reachable. " + string.Join("; ", bad.Take(30));
        }
    }
}
