using System;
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
    // Puts the venue together from what Blender wrote (Assets/DS/Art/Venue/Mesh) and saves Resources/Set/Venue.prefab. Run it again after any change.
    public static class VenueBuild
    {
        [Serializable] class Node { public string n, m, room, col, layer, kind, args; public float[] p, r, s; public bool shadow; }
        [Serializable] class Lit { public string n, kind, group, room; public float[] p, d, size, colour; public float lumen, kelvin, range, angle, inner; public bool shadow; }
        [Serializable] class Pos { public string place, pose, only; public float[] p, look; public float ry; }
        [Serializable] class Vol { public string place, echo; public float[] lo, hi; public float quiet; }
        [Serializable] class Mark { public string n, parent; public float[] p; public float ry; }
        [Serializable] class Module { public Node[] nodes; public Lit[] lights; public Pos[] spots; public Vol[] zones; public Mark[] empties; }
        [Serializable] class Args { public float open = 95, start, seconds = 7, rest = 4; public string en = "", fr = "", @lock = "", circuit = "", what = "", sound = ""; public bool auto = true; }

        public const string Prefab = "Assets/DS/Resources/Set/Venue.prefab"; static readonly string[] Order = { "hall", "stage", "back", "down", "up", "resto" };
        static Dictionary<string, (Mesh mesh, Material[] mats)> lib; static VenueLights lights; static readonly Dictionary<string, List<(Renderer, Material)>> glow = new Dictionary<string, List<(Renderer, Material)>>();
        static Vector3 V(float[] a) => new Vector3(a[0], a[1], a[2]);

        [MenuItem("Day Sheet/Build venue")] static void Menu() => Debug.Log(All());
        public static string All()
        {
            Library(); var host = GameObject.Find("/Venue") ?? new GameObject("Venue"); for (int i = host.transform.childCount - 1; i >= 0; i--) if (host.transform.GetChild(i).name == "Set") UnityEngine.Object.DestroyImmediate(host.transform.GetChild(i).gameObject);
            var root = new GameObject("Set"); root.transform.SetParent(host.transform, false); lights = root.AddComponent<VenueLights>(); glow.Clear(); int nodes = 0;
            foreach (var m in Order) { var f = VenueMats.Art + "/Mesh/" + m + ".json"; if (File.Exists(f)) nodes += Place(m, JsonUtility.FromJson<Module>(File.ReadAllText(f)), root.transform); }
            foreach (var g in glow) { var mat = g.Value[0].Item2; lights.glows.Add(new VenueLights.Glow { material = mat, circuit = mat.name.Split('_', 2)[1].Substring(0, mat.name.LastIndexOf('_') - 2), full = mat.GetColor("_EmissiveColor"), on = g.Value.Select(x => x.Item1).Distinct().ToArray() }); }
            Airs(root.transform); Panes(root.transform); Lids(root.transform);
            Directory.CreateDirectory("Assets/DS/Resources/Set"); PrefabUtility.SaveAsPrefabAssetAndConnect(root, Prefab, InteractionMode.AutomatedAction); EditorSceneManager.MarkSceneDirty(root.scene); AssetDatabase.SaveAssets();
            return $"venue: {nodes} things, {lights.lamps.Count} lamps, {root.GetComponentsInChildren<Spot>().Length} spots, {root.GetComponentsInChildren<Zone>().Length} zones, {root.GetComponentsInChildren<VenueDoor>().Length} doors";
        }

        static void Library()
        {
            VenueMats.Begin(); lib = new Dictionary<string, (Mesh, Material[])>();
            foreach (var f in Directory.GetFiles(VenueMats.Art + "/Mesh", "*.dsm"))
            {
                var all = AssetDatabase.LoadAllAssetsAtPath(f); var head = JsonUtility.FromJson<VenueMeshImporter.Head>(all.OfType<TextAsset>().First().text); var by = all.OfType<Mesh>().ToDictionary(x => x.name);
                foreach (var o in head.meshes) lib[o.name] = (by[o.name], o.subs.Select(s => VenueMats.Get(s.mat)).ToArray());
            }
        }

        // Under the open sky, or not?
        static bool Open(string module, Node n) => module == "up" && (n.room == "court" || n.room == "houses") || n.n.Contains("door_salle") || n.n.Contains("door_backdoor") || n.n.Contains("door_box") || n.n.EndsWith("_glazing") || n.n.EndsWith("_letters") || n.n.Contains("door_resto");

        // Seats get a slimmer collider: a wide flat top would count as a floor of its own for the nav mesh, and nobody can climb up there.
        static Vector3 Seat(string mesh, Vector3 s) { string k = mesh.ToLowerInvariant(); if (k.Contains("sofa")) return new Vector3(s.x, s.y, Mathf.Min(s.z, .58f)); return k.Contains("chair") || k.Contains("stool") ? new Vector3(s.x * .7f, s.y, s.z * .7f) : s; }

        static Transform Under(Transform t, string n) { var c = t.Find(n); if (c != null) return c; c = new GameObject(n).transform; c.SetParent(t, false); return c; }

        static int Place(string name, Module m, Transform root)
        {
            var home = Under(root, name); int done = 0;
            foreach (var n in m.nodes)
            {
                if (!lib.TryGetValue(n.m, out var e)) { Debug.LogWarning("no mesh " + n.m); continue; }
                var g = new GameObject(n.n); var t = g.transform; t.SetParent(Under(home, n.room == "" ? name : n.room), false); t.localPosition = V(n.p); t.localRotation = new Quaternion(n.r[0], n.r[1], n.r[2], n.r[3]); t.localScale = V(n.s); done++;
                g.layer = n.layer == "Ground" ? Layer.Ground : n.layer == "Use" ? Layer.Use : Layer.Prop; g.AddComponent<MeshFilter>().sharedMesh = e.mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = e.mats; float big = Vector3.Scale(e.mesh.bounds.size, t.localScale).magnitude;
                r.shadowCastingMode = n.layer == "Ground" && n.shadow ? ShadowCastingMode.TwoSided : n.shadow && big > .22f && !e.mats.All(x => x.name.StartsWith("L_") || x.name.StartsWith("glass")) ? ShadowCastingMode.On : ShadowCastingMode.Off; r.receiveGI = ReceiveGI.LightProbes; r.renderingLayerMask = Open(name, n) ? Daylight.Outside : Daylight.HallWalls; r.motionVectorGenerationMode = n.kind == "door" ? MotionVectorGenerationMode.Object : MotionVectorGenerationMode.Camera;
                if (n.kind != "door") GameObjectUtility.SetStaticEditorFlags(g, big > .5f ? StaticEditorFlags.ContributeGI | StaticEditorFlags.ReflectionProbeStatic : 0);
                foreach (var x in e.mats) if (x.name.StartsWith("L_")) { if (!glow.TryGetValue(x.name, out var l)) glow[x.name] = l = new List<(Renderer, Material)>(); l.Add((r, x)); }
                if (n.col == "mesh" && n.kind != "door") g.AddComponent<MeshCollider>().sharedMesh = e.mesh; else if (n.col == "box" || n.kind == "door") { var b = g.AddComponent<BoxCollider>(); b.center = e.mesh.bounds.center; b.size = Vector3.Max(e.mesh.bounds.size, Vector3.one * .02f); if (n.kind == "") b.size = Seat(n.m, b.size); }
                if (n.kind != "") Works(g, n, e.mesh);
            }
            foreach (var l in m.lights) Lamp(l, Under(home, "Lamps"));
            foreach (var s in m.spots) Stand(s, Under(home, "Spots"));
            foreach (var z in m.zones) { var g = new GameObject("zone_" + z.place) { layer = Layer.Zone }; g.transform.SetParent(Under(home, "Zones"), false); g.transform.localPosition = (V(z.lo) + V(z.hi)) / 2; var b = g.AddComponent<BoxCollider>(); b.isTrigger = true; b.size = V(z.hi) - V(z.lo); var c = g.AddComponent<Zone>(); c.place = z.place; c.room = z.echo; c.quiet = z.quiet; }
            foreach (var x in m.empties) { var t = new GameObject(x.n).transform; t.SetParent(x.parent == "" ? Under(home, "Marks") : Under(Under(home, "Marks"), x.parent), false); t.localPosition = V(x.p); t.localRotation = Quaternion.Euler(0, x.ry, 0); }
            return done;
        }

        // Every room gets a volume of its own that lets in a small share of sky as bounce: see VenueLights.Air. The last one is for looking in from the street and the courtyard.
        const uint In = Daylight.HallWalls | Daylight.HallBodies;
        static void Airs(Transform root)
        {
            var home = Under(root, "Air"); Directory.CreateDirectory(VenueMats.Art + "/Air");
            Air(home, "hall", -0.35f, 5, 0, "hall_work:1 stage_work:.25 hall_house:.12 hallbar:.06 merch:.04 aisle:.01 running:.01", (-11, 11.1f, -4.7f, .6f, 18.4f, 39.3f)); Air(home, "back", 0.2f, 26, 0, "corridor:1", (11.12f, 23.9f, -3.8f, -.9f, 24.6f, 40.1f)); Air(home, "wc", -0.05f, 30, 0, "wc:1", (3.1f, 9.7f, -3.1f, -.4f, 10.9f, 16.04f));
            Air(home, "foyer", -0.1f, 14, 0, "foyer:1", (4.8f, 9.7f, -3.1f, -.3f, 16.04f, 21.3f)); Air(home, "stairs", 0f, 16, .012f, "stairs:1", (-2.9f, 6.1f, -3.1f, 2.85f, 16.05f, 18.25f)); Air(home, "passage", -0.25f, 26, 0, "passage:1", (6.2f, 23.9f, -.1f, 2.65f, 16.15f, 17.85f)); Air(home, "stairs_back", -0.25f, 24, 0, "stairs_back:1", (22.1f, 23.9f, -3.7f, 2.65f, 17.8f, 24.7f));
            Air(home, "resto", 0.85f, 13, .016f, "resto:.7 bar:.3", (8.3f, 21.05f, -.1f, 3.45f, 2.1f, 16f)); Air(home, "kitchen", 0.1f, 34, 0, "kitchen:1", (21.1f, 26f, -.1f, 3.05f, 3.9f, 12.1f)); Air(home, "box", 0.1f, 14, .004f, "box:1", (-3f, -.17f, -.1f, 2.65f, .2f, 3.95f)); Air(home, "gate", 0.5f, 5, .05f, "court:1", (-.1f, 3.1f, -.1f, 3.1f, .1f, 3.95f)); Air(home, "outside", 0.85f, 6, 1, "court:1", (-3.2f, 8.3f, -.3f, 12f, 3.96f, 16.06f));
            foreach (var a in lights.airs) if (a.day > .9f) { a.volume.priority = 10; }
        }
        static void Air(Transform home, string n, float ev, float nits, float day, string rooms, (float x0, float x1, float y0, float y1, float z0, float z1) b)
        {
            string f = VenueMats.Art + "/Air/" + n + ".asset"; AssetDatabase.DeleteAsset(f); var p = ScriptableObject.CreateInstance<VolumeProfile>(); AssetDatabase.CreateAsset(p, f); var c = p.Add<IndirectLightingController>(); c.indirectDiffuseLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In); c.indirectDiffuseLightingMultiplier.Override(.01f); c.reflectionLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In); c.reflectionLightingMultiplier.Override(.01f); var e = p.Add<Exposure>(); e.compensation.Override(ev); e.histogramUseCurveRemapping.Override(false); e.limitMin.Override(n == "hall" ? .2f : 1.6f); e.limitMax.Override(14);
            bool shut = "hall back wc foyer passage stairs_back kitchen".Split(' ').Contains(n); if (shut) Neutral(p); if (day < .9f) p.Add<Fog>().enabled.Override(false);
            foreach (var x in p.components) AssetDatabase.AddObjectToAsset(x, p); EditorUtility.SetDirty(p);
            var g = new GameObject(n); g.transform.SetParent(home, false); g.transform.localPosition = new Vector3(b.x0 + b.x1, b.y0 + b.y1, b.z0 + b.z1) / 2; var q = g.AddComponent<BoxCollider>(); q.isTrigger = true; q.size = new Vector3(b.x1 - b.x0, b.y1 - b.y0, b.z1 - b.z0); var v = g.AddComponent<Volume>(); v.isGlobal = false; v.blendDistance = 0; v.priority = 20; v.sharedProfile = p; lights.airs.Add(new VenueLights.Air { volume = v, nits = nits, day = day, rooms = rooms, ev = ev, shut = shut });
        }
        // Rooms without a window take their bounce from a plain warm white of one nit, not from whatever colour the evening is outside.
        static void Neutral(VolumeProfile p)
        {
            var v = p.Add<VisualEnvironment>(); v.skyType.Override((int)SkyType.Gradient); v.cloudType.Override(0); v.skyAmbientMode.Override(SkyAmbientMode.Dynamic);
            var s = p.Add<GradientSky>(); s.top.Override(new Color(.80f, .77f, .73f)); s.middle.Override(new Color(1, .96f, .90f)); s.bottom.Override(new Color(.60f, .56f, .51f)); s.gradientDiffusion.Override(1); s.skyIntensityMode.Override(SkyIntensityMode.Exposure); s.exposure.Override(0); s.multiplier.Override(1); s.updateMode.Override(EnvironmentUpdateMode.OnChanged);
        }
        // Soft daylight standing in the restaurant's glass wall.
        static void Panes(Transform root)
        {
            var g = new GameObject("pane"); g.transform.SetParent(Under(root, "Air"), false); g.transform.localPosition = new Vector3(8.42f, 1.8f, 10); g.transform.localRotation = Quaternion.Euler(0, 90, 0); var u = g.AddComponent<Light>(); u.type = LightType.Rectangle; u.areaSize = new Vector2(9.8f, 2.5f); var h = g.AddComponent<HDAdditionalLightData>(); u.lightUnit = LightUnit.Nits; u.range = 13; u.shadows = LightShadows.None; u.useColorTemperature = false; u.intensity = 400; h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In; h.volumetricDimmer = 0;
            lights.panes.Add(new VenueLights.Pane { light = u, share = .8f });
        }

        // Roofs, earth and outer walls that nobody sees, only there to stop the sun.
        static void Lids(Transform root)
        {
            var home = Under(root, "Lids"); var cube = Resources.GetBuiltinResource<Mesh>("Cube.fbx"); var mat = VenueMats.Get("blk_paint");
            foreach (var b in new[] { (-20f, 36f, .64f, 1.1f, 18.3f, 56f), (-3.3f, 26.4f, 2.95f, 7.4f, 16.1f, 19.6f), (8.4f, 21.3f, 3.6f, 6.8f, 1.6f, 16.2f), (21f, 26.4f, 3.05f, 3.6f, 3.6f, 12.4f), (8.3f, 21.2f, -.2f, 3.6f, 1.7f, 2.1f), (25.95f, 26.4f, -.2f, 3.2f, 3.6f, 16f), (21.1f, 26.2f, -.2f, 3.2f, 3.5f, 3.9f), (21.1f, 26.2f, -.2f, 3.2f, 12.1f, 16f), (-3.3f, 8.3f, 3.15f, 9.5f, .35f, 3.8f), (-3.9f, -3.15f, -.2f, 9.5f, .3f, 16.2f), (3.2f, 8.3f, -.2f, 3.2f, .3f, 3.8f), (-3.2f, 26f, -.40f, -.12f, 4f, 18f) })
            { var g = new GameObject("lid"); g.transform.SetParent(home, false); g.transform.localPosition = new Vector3(b.Item1 + b.Item2, b.Item3 + b.Item4, b.Item5 + b.Item6) / 2; g.transform.localScale = new Vector3(b.Item2 - b.Item1, b.Item4 - b.Item3, b.Item6 - b.Item5); g.AddComponent<MeshFilter>().sharedMesh = cube; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterial = mat; r.shadowCastingMode = ShadowCastingMode.ShadowsOnly; }
        }

        // The things that do something when you press the key.
        static void Works(GameObject g, Node n, Mesh mesh)
        {
            var a = new Args(); if (n.args != "") JsonUtility.FromJsonOverwrite(n.args, a);
            switch (n.kind)
            {
                case "door": var d = g.AddComponent<VenueDoor>(); d.open = a.open; d.en = a.en; d.fr = a.fr; d.auto = a.auto; d.startsOpen = a.start > 0; d.dead = a.@lock == "x"; d.place = a.@lock == "x" ? "" : a.@lock; float x = mesh.bounds.center.x; d.handle = new Vector3(x + Mathf.Sign(x) * mesh.bounds.extents.x * .85f, 1.05f, 0); break;
                case "switch": Usable(g, .16f); g.AddComponent<VenueSwitch>().circuit = a.circuit; break;
                case "tap": Usable(g, .22f); var t = g.AddComponent<VenueTap>(); t.seconds = a.seconds; t.sound = a.sound; t.water = Water(g.transform, a.what == "shower"); break;
                case "thing": Usable(g, .24f); var h = g.AddComponent<VenueThing>(); h.what = a.what; h.en = a.en; h.fr = a.fr; h.sound = a.sound; h.rest = a.rest; break;
            }
        }
        static void Usable(GameObject g, float r) { g.layer = Layer.Use; foreach (var c in g.GetComponents<Collider>()) UnityEngine.Object.DestroyImmediate(c); var s = g.AddComponent<SphereCollider>(); s.isTrigger = true; s.radius = r; }
        static GameObject Water(Transform at, bool shower) { string n = shower ? "water_shower" : "water_tap"; if (!lib.TryGetValue(n, out var e)) return null; var g = new GameObject("water"); g.transform.SetParent(at, false); g.AddComponent<MeshFilter>().sharedMesh = e.mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = e.mats; r.shadowCastingMode = ShadowCastingMode.Off; return g; }

        static void Lamp(Lit l, Transform home)
        {
            var g = new GameObject(l.n); g.transform.SetParent(home, false); g.transform.localPosition = V(l.p); g.transform.localRotation = Quaternion.LookRotation(V(l.d), Mathf.Abs(l.d[1]) > .95f ? Vector3.forward : Vector3.up);
            var u = g.AddComponent<Light>(); u.type = l.kind == "spot" ? LightType.Spot : LightType.Point; var h = g.AddComponent<HDAdditionalLightData>(); u.range = l.range; if (l.kind == "spot") { u.spotAngle = Mathf.Min(l.angle, 175); u.innerSpotAngle = u.spotAngle * l.inner / 100; }
            if (l.colour.Length == 3) { u.useColorTemperature = false; u.color = new Color(l.colour[0], l.colour[1], l.colour[2]); } else { u.useColorTemperature = true; u.color = Color.white; u.colorTemperature = l.kelvin; }
            u.lightUnit = LightUnit.Candela; u.intensity = l.kind == "spot" ? l.lumen / (2 * Mathf.PI * (1 - Mathf.Cos(Mathf.Min(l.angle, 150) * .5f * Mathf.Deg2Rad))) : l.lumen / (4 * Mathf.PI); h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)(Daylight.Outside | In); u.shapeRadius = .06f; h.fadeDistance = 45; h.volumetricDimmer = l.shadow ? 1 : .35f;
            u.shadows = l.shadow ? LightShadows.Soft : LightShadows.None; if (l.shadow) { h.SetShadowResolutionOverride(true); h.SetShadowResolution(1024); h.shadowFadeDistance = 30; h.normalBias = .6f; }
            lights.lamps.Add(new VenueLights.Lamp { light = u, circuit = l.group, room = l.room, full = u.intensity });
        }

        static void Stand(Pos s, Transform home)
        {
            var g = new GameObject(s.place + "_" + s.pose); g.transform.SetParent(home, false); g.transform.localPosition = V(s.p); g.transform.localRotation = Quaternion.Euler(0, s.ry, 0); var c = g.AddComponent<Spot>(); c.place = s.place; c.pose = s.pose; c.only = s.only;
            if (s.look.Length == 3) { var t = new GameObject("look").transform; t.SetParent(home, false); t.localPosition = V(s.look); t.SetParent(g.transform, true); c.look = t; }
        }
    }
}
