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
    // Puts a house of the tour together from what Tools/Sites/rooms.py wrote and saves Art/Sites/Rooms/<id>.prefab, with VenueLights and the building's half of Site on its root.
    // It works beside the open scene, never in it. Run it again after any change.
    public static class RoomsBuild
    {
        [Serializable] class Node { public string n, m, room, col, layer, kind, args; public float[] p, r, s; public bool shadow; }
        [Serializable] class Lit { public string n, kind, group, room; public float[] p, d, size, colour; public float lumen, kelvin, range, angle, inner; public bool shadow, soft; }
        [Serializable] class Pos { public string place, pose, only; public float[] p, look; public float ry; }
        [Serializable] class Vol { public string place, echo; public float[] lo, hi; public float quiet; }
        [Serializable] class Mark { public string n, parent; public float[] p; public float ry; }
        [Serializable] class Breath { public string n, rooms; public float ev, nits, day; public float[] lo, hi; public bool shut, hall; }
        [Serializable] class See { public string rooms; public float[] lo, hi; }
        [Serializable] class Glass { public string room; public float[] p, d, size; public float share; }
        [Serializable] class Box { public float[] lo, hi; }
        [Serializable] class Stand_ { public float[] min, max; public bool pit; public float want; }
        [Serializable] class Numbers { public string id, venue, city, echo = "hall"; public float[] front, crowdDoor; public float width, depth, head, turn; public Box[] indoor; public Stand_[] crowd; }
        [Serializable] class House_ { public Node[] nodes; public Lit[] lights; public Pos[] spots; public Vol[] zones; public Mark[] empties; public Breath[] airs; public See[] sights; public Glass[] panes; public Numbers site; }
        [Serializable] class Args { public float open = 95, start, seconds = 7, rest = 4; public string en = "", fr = "", @lock = "", circuit = "", what = "", sound = ""; public bool auto = true; }

        public const string Art = RoomsMats.Art; const uint In = Daylight.HallWalls | Daylight.HallBodies;
        static readonly Dictionary<string, (Mesh mesh, string[] mats)> lib = new Dictionary<string, (Mesh, string[])>(); static VenueLights lights; static readonly Dictionary<string, List<(Renderer, Material)>> glow = new Dictionary<string, List<(Renderer, Material)>>();
        static Vector3 V(float[] a) => new Vector3(a[0], a[1], a[2]);

        public static string All(params string[] ids) => string.Join("\n", ids.Select(One));
        public static string One(string id)
        {
            var h = JsonUtility.FromJson<House_>(File.ReadAllText(Art + "/Mesh/" + id + ".json")); RoomsMats.Begin(); Library(id); var side = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(id); UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(root, side); lights = root.AddComponent<VenueLights>(); glow.Clear();
                foreach (var n in h.nodes) Put(n, root.transform);
                foreach (var l in h.lights) Lamp(l, Under(root.transform, "Lamps"));
                foreach (var s in h.spots) Stand(s, Under(root.transform, "Spots"));
                foreach (var z in h.zones) Volume_(z, Under(root.transform, "Zones"));
                foreach (var x in h.empties) { var t = new GameObject(x.n).transform; var home = Under(root.transform, "Marks"); t.SetParent(x.parent == "" ? home : Under(home, x.parent), false); t.localPosition = V(x.p); t.localRotation = Quaternion.Euler(0, x.ry, 0); }
                foreach (var g in glow) { var mat = g.Value[0].Item2; lights.glows.Add(new VenueLights.Glow { material = mat, circuit = mat.name.Split('_', 2)[1].Substring(0, mat.name.LastIndexOf('_') - 2), full = mat.GetColor("_EmissiveColor"), on = g.Value.Select(x => x.Item1).Distinct().ToArray() }); }
                Airs(h, id, root.transform); foreach (var p in h.panes) Pane(p, Under(root.transform, "Air")); Numbers_(h, root.AddComponent<Site>());
                Directory.CreateDirectory(Art); PrefabUtility.SaveAsPrefabAsset(root, Art + "/" + id + ".prefab"); AssetDatabase.SaveAssets();
                return $"{id}: {h.nodes.Length} things, {lights.lamps.Count} lamps ({lights.lamps.Count(l => l.light.shadows != LightShadows.None)} with shadow), {h.spots.Length} spots, {h.zones.Length} zones, {root.GetComponentsInChildren<VenueDoor>().Length} doors, {h.airs.Length} airs";
            }
            finally { EditorSceneManager.ClosePreviewScene(side); }
        }

        static void Library(string id)
        {
            lib.Clear(); foreach (var f in new[] { VenueMats.Art + "/Mesh/parts.dsm", VenueMats.Art + "/Mesh/ph.dsm", VenueMats.Art + "/Mesh/up_parts.dsm", Art + "/Mesh/" + id + ".dsm" })
            {
                var all = AssetDatabase.LoadAllAssetsAtPath(f); var head = JsonUtility.FromJson<VenueMeshImporter.Head>(all.OfType<TextAsset>().First().text); var by = all.OfType<Mesh>().ToDictionary(x => x.name);
                foreach (var o in head.meshes) lib[o.name] = (by[o.name], o.subs.Select(s => s.mat).ToArray());
            }
        }

        static bool Open(Node n) => n.room == "outside" || n.room == "court";
        // Seats get a slimmer collider: a wide flat top would count as a floor of its own for the nav mesh, and nobody can climb up there.
        static Vector3 Seat(string mesh, Vector3 s) { string k = mesh.ToLowerInvariant(); if (k.Contains("sofa")) return new Vector3(s.x, s.y, Mathf.Min(s.z, .58f)); return k.Contains("chair") || k.Contains("stool") || k.Contains("bench") ? new Vector3(s.x * .7f, s.y, s.z * .7f) : s; }
        static Transform Under(Transform t, string n) { var c = t.Find(n); if (c != null) return c; c = new GameObject(n).transform; c.SetParent(t, false); return c; }

        static void Put(Node n, Transform root)
        {
            if (!lib.TryGetValue(n.m, out var e)) { Debug.LogWarning("no mesh " + n.m); return; }
            var mats = e.mats.Select(RoomsMats.Get).ToArray(); var g = new GameObject(n.n); var t = g.transform; t.SetParent(Under(root, n.room == "" ? "house" : n.room), false); t.localPosition = V(n.p); t.localRotation = new Quaternion(n.r[0], n.r[1], n.r[2], n.r[3]); t.localScale = V(n.s);
            g.layer = n.layer == "Ground" ? Layer.Ground : n.layer == "Use" ? Layer.Use : Layer.Prop; g.AddComponent<MeshFilter>().sharedMesh = e.mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = mats; float big = Vector3.Scale(e.mesh.bounds.size, t.localScale).magnitude; bool door = n.kind == "door", see = mats.All(x => x.name.StartsWith("L_") || x.name.StartsWith("glass"));
            r.shadowCastingMode = n.layer == "Ground" && n.shadow ? ShadowCastingMode.TwoSided : n.shadow && big > .22f && !see ? ShadowCastingMode.On : ShadowCastingMode.Off; r.staticShadowCaster = !door; r.receiveGI = ReceiveGI.LightProbes; r.renderingLayerMask = Open(n) && !door ? Daylight.Outside : Daylight.HallWalls; r.motionVectorGenerationMode = door ? MotionVectorGenerationMode.Object : MotionVectorGenerationMode.Camera;
            if (!door) GameObjectUtility.SetStaticEditorFlags(g, big > .5f ? StaticEditorFlags.ContributeGI | StaticEditorFlags.ReflectionProbeStatic : 0);
            foreach (var x in mats) if (x.name.StartsWith("L_")) { if (!glow.TryGetValue(x.name, out var l)) glow[x.name] = l = new List<(Renderer, Material)>(); l.Add((r, x)); }
            if (n.col == "mesh" && !door) g.AddComponent<MeshCollider>().sharedMesh = e.mesh; else if (n.col == "box" || door) { var b = g.AddComponent<BoxCollider>(); b.center = e.mesh.bounds.center; b.size = Vector3.Max(e.mesh.bounds.size, Vector3.one * .02f); if (n.kind == "") b.size = Seat(n.m, b.size); }
            if (n.kind != "") Works(g, n, e.mesh);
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
        static GameObject Water(Transform at, bool shower) { if (!lib.TryGetValue(shower ? "water_shower" : "water_tap", out var e)) return null; var g = new GameObject("water"); g.transform.SetParent(at, false); g.AddComponent<MeshFilter>().sharedMesh = e.mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = e.mats.Select(RoomsMats.Get).ToArray(); r.shadowCastingMode = ShadowCastingMode.Off; return g; }

        static void Lamp(Lit l, Transform home)
        {
            var g = new GameObject(l.n); g.transform.SetParent(home, false); g.transform.localPosition = V(l.p); g.transform.localRotation = Quaternion.LookRotation(V(l.d), Mathf.Abs(l.d[1]) > .95f ? Vector3.forward : Vector3.up);
            var u = g.AddComponent<Light>(); u.type = l.kind == "spot" ? LightType.Spot : LightType.Point; var h = g.AddComponent<HDAdditionalLightData>(); u.range = l.range; if (l.kind == "spot") { u.spotAngle = Mathf.Min(l.angle, 175); u.innerSpotAngle = u.spotAngle * l.inner / 100; }
            if (l.colour.Length == 3) { u.useColorTemperature = false; u.color = new Color(l.colour[0], l.colour[1], l.colour[2]); } else { u.useColorTemperature = true; u.color = Color.white; u.colorTemperature = l.kelvin; }
            u.lightUnit = LightUnit.Candela; u.intensity = l.kind == "spot" ? l.lumen / (2 * Mathf.PI * (1 - Mathf.Cos(Mathf.Min(l.angle, 150) * .5f * Mathf.Deg2Rad))) : l.lumen / (4 * Mathf.PI); h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)(Daylight.Outside | In); u.shapeRadius = .06f; h.fadeDistance = 45; h.volumetricDimmer = l.shadow ? 1 : .35f;
            u.shadows = l.shadow ? LightShadows.Soft : LightShadows.None;
            if (l.shadow) { h.SetShadowResolutionOverride(true); h.SetShadowResolution(l.kind == "spot" ? 1024 : 512); h.shadowFadeDistance = 30; h.normalBias = .6f; }
            if (l.soft) { h.affectSpecular = false; u.shapeRadius = .6f; h.volumetricDimmer = 0; }      // what the walls throw back, in the colour of the lamps
            if (l.group is "hallbar" or "bar" or "merch" or "kitchen" or "box") h.maxSmoothness = .55f;      // close over chrome and glass: a wide, dim highlight instead of a burnt one
            lights.lamps.Add(new VenueLights.Lamp { light = u, circuit = l.group, room = l.room, full = u.intensity });
        }
        static void Stand(Pos s, Transform home)
        {
            var g = new GameObject(s.place + "_" + s.pose); g.transform.SetParent(home, false); g.transform.localPosition = V(s.p); g.transform.localRotation = Quaternion.Euler(0, s.ry, 0); var c = g.AddComponent<Spot>(); c.place = s.place; c.pose = s.pose; c.only = s.only;
            if (s.look.Length == 3) { var t = new GameObject("look").transform; t.SetParent(home, false); t.localPosition = V(s.look); t.SetParent(g.transform, true); c.look = t; }
        }
        static void Volume_(Vol z, Transform home) { var g = new GameObject("zone_" + z.place) { layer = Layer.Zone }; g.transform.SetParent(home, false); g.transform.localPosition = (V(z.lo) + V(z.hi)) / 2; var b = g.AddComponent<BoxCollider>(); b.isTrigger = true; b.size = V(z.hi) - V(z.lo); var c = g.AddComponent<Zone>(); c.place = z.place; c.room = z.echo; c.quiet = z.quiet; }

        // Every room gets a volume of its own that lets in its share of bounced light (see VenueLights.Air); the ground around the house has some too, for looking in from outside. All profiles of a house live in one file.
        static void Airs(House_ h, string id, Transform root)
        {
            var home = Under(root, "Air"); Directory.CreateDirectory(Art + "/Air"); string f = Art + "/Air/" + id + ".asset"; AssetDatabase.DeleteAsset(f); var keep = ScriptableObject.CreateInstance<VolumeProfile>(); keep.name = id; AssetDatabase.CreateAsset(keep, f);
            foreach (var a in h.airs)
            {
                var p = ScriptableObject.CreateInstance<VolumeProfile>(); p.name = a.n; AssetDatabase.AddObjectToAsset(p, keep); var c = p.Add<IndirectLightingController>(); c.indirectDiffuseLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In); c.indirectDiffuseLightingMultiplier.Override(.01f); c.reflectionLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In); c.reflectionLightingMultiplier.Override(.01f);
                var e = p.Add<Exposure>(); e.compensation.Override(a.ev); e.histogramUseCurveRemapping.Override(false); e.limitMin.Override(a.hall ? .2f : 1.6f); e.limitMax.Override(14); if (a.shut) Neutral(p); if (a.day < .9f) p.Add<Fog>().enabled.Override(false);
                foreach (var x in p.components) { x.hideFlags = HideFlags.HideInHierarchy; AssetDatabase.AddObjectToAsset(x, keep); }
                var g = new GameObject(a.n); g.transform.SetParent(home, false); g.transform.localPosition = (V(a.lo) + V(a.hi)) / 2; var q = g.AddComponent<BoxCollider>(); q.isTrigger = true; q.size = V(a.hi) - V(a.lo); var v = g.AddComponent<Volume>(); v.isGlobal = false; v.blendDistance = 0; v.priority = a.day > .9f ? 10 : 20; v.sharedProfile = p; lights.airs.Add(new VenueLights.Air { volume = v, nits = a.nits, day = a.day, rooms = a.rooms, ev = a.ev, shine = a.day > .9f ? 0 : a.hall ? .55f : .95f, shut = a.shut });
            }
            EditorUtility.SetDirty(keep);
        }
        // Rooms without a window take their bounce from a plain warm white of one nit, not from whatever colour the evening is outside.
        static void Neutral(VolumeProfile p)
        {
            var v = p.Add<VisualEnvironment>(); v.skyType.Override((int)SkyType.Gradient); v.cloudType.Override(0); v.skyAmbientMode.Override(SkyAmbientMode.Dynamic);
            var s = p.Add<GradientSky>(); s.top.Override(new Color(.80f, .77f, .73f)); s.middle.Override(new Color(1, .96f, .90f)); s.bottom.Override(new Color(.60f, .56f, .51f)); s.gradientDiffusion.Override(1); s.skyIntensityMode.Override(SkyIntensityMode.Exposure); s.exposure.Override(0); s.multiplier.Override(1); s.updateMode.Override(EnvironmentUpdateMode.OnChanged);
        }
        // Soft daylight standing in a window.
        static void Pane(Glass w, Transform home)
        {
            var g = new GameObject("pane"); g.transform.SetParent(home, false); g.transform.localPosition = V(w.p); var d = V(w.d).normalized; g.transform.localRotation = Quaternion.LookRotation(d, Mathf.Abs(d.y) > .95f ? Vector3.forward : Vector3.up); var u = g.AddComponent<Light>(); u.type = LightType.Rectangle; u.areaSize = new Vector2(w.size[0], w.size[1]); var h = g.AddComponent<HDAdditionalLightData>(); u.lightUnit = LightUnit.Nits; u.range = 11; u.shadows = LightShadows.None; u.useColorTemperature = false; u.intensity = 400; h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)In; h.volumetricDimmer = 0;
            lights.panes.Add(new VenueLights.Pane { light = u, share = w.share * .8f, room = w.room });
        }
        static void Numbers_(House_ h, Site s)
        {
            var n = h.site; s.id = n.id; s.venue = n.venue; s.city = n.city; s.front = V(n.front); s.width = n.width; s.depth = n.depth; s.head = n.head; s.turn = n.turn; s.echo = n.echo; s.crowdDoor = V(n.crowdDoor);
            Bounds B(float[] lo, float[] hi) { var b = new Bounds(); b.SetMinMax(V(lo), V(hi)); return b; }
            s.indoor = n.indoor.Select(b => B(b.lo, b.hi)).ToArray(); s.crowd = n.crowd.Select(c => new Site.Area { min = V(c.min), max = V(c.max), pit = c.pit, want = c.want }).ToArray(); s.sights = h.sights.Select(q => new Site.Sight { box = B(q.lo, q.hi), rooms = q.rooms }).ToArray();
        }
    }
}
