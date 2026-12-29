using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Puts the grounds of a site together from what Tools/Sites/grounds.py wrote and saves Art/Sites/Grounds/<id>.prefab. Run it again after any change.
    public static class GroundsBuild
    {
        [Serializable] class Node { public string m, kind, args, layer, group; public float[] p, r, s; public string[] swap; public bool shadow; }
        [Serializable] class Block { public string m, layer; public bool shadow; }
        [Serializable] class Wall { public float[] c, s; public float ry; public int g; }
        [Serializable] class Pos { public string place, pose, only; public float[] p, look; public float ry; }
        [Serializable] class Vol { public string place, room; public float[] lo, hi; public float quiet; }
        [Serializable] class Post { public int node; public float[] p, colour; public float ry, lumen, range; public bool shadow; public string bulb, lit; }
        [Serializable] class Glim { public string n; public float[] p, colour, aim; public float lumen, range, angle, inner, cd, from, to; public bool night, indoors; }
        [Serializable] class Row { public float[] v; } [Serializable] class Num { public string n; public float x; } [Serializable] class Move { public string n, kind; public float[] p; public float ry; public Row[] way; public Num[] k; }
        [Serializable] class File_ { public string id; public Block[] blocks; public Node[] nodes; public Wall[] solids; public Pos[] spots; public Vol[] zones; public Post[] lamps; public Glim[] lights; public Row[] queue; public Move[] movers; public float[] probe; public Hours.Rule[] hours; public Mist[] mist, calm; } [Serializable] class Mist { public float[] lo, hi; public float free; }
        const string Art = GroundsMats.Art; static readonly Dictionary<string, (Mesh mesh, string[] mats, Vector3 pivot)> lib = new Dictionary<string, (Mesh, string[], Vector3)>();
        static Vector3 V(float[] a) => new Vector3(a[0], a[1], a[2]);

        // Shapes: "tree.linden.0" ours, "v:pallet" from La Maroquinerie, "s:car_a" from rue Boyer (turned round its own middle).
        static (Mesh mesh, string[] mats, Vector3 pivot) Shape(string n)
        {
            if (lib.TryGetValue(n, out var e)) return e;
            if (n.StartsWith("v:")) { if (!lib.ContainsKey("v:")) Venue(); if (lib.TryGetValue(n, out e)) return e; Debug.LogWarning("no thing " + n); return default; }
            var all = AssetDatabase.LoadAllAssetsAtPath(Art + "Mesh/lib/" + n + ".gnd"); var head = all.OfType<TextAsset>().FirstOrDefault(); if (head == null) { Debug.LogWarning("no thing " + n); return default; }
            return lib[n] = (all.OfType<Mesh>().First(), JsonUtility.FromJson<GroundsImporter.Head>(head.text).meshes[0].subs.Select(s => s.mat).ToArray(), Vector3.zero);
        }
        static void Venue()
        {
            VenueMats.Begin(); lib["v:"] = default;
            foreach (var f in new[] { "parts", "ph", "up_parts" }) { var all = AssetDatabase.LoadAllAssetsAtPath(VenueMats.Art + "/Mesh/" + f + ".dsm"); var by = all.OfType<Mesh>().ToDictionary(x => x.name); foreach (var o in JsonUtility.FromJson<VenueMeshImporter.Head>(all.OfType<TextAsset>().First().text).meshes) lib["v:" + o.name] = (by[o.name], o.subs.Select(s => "v:" + s.mat).ToArray(), Vector3.zero); }
        }
        static Material Mat(string n) => n.StartsWith("v:") ? VenueMats.Get(n.Substring(2)) : GroundsMats.Get(n);

        [MenuItem("Day Sheet/Build grounds (all)")] static void Menu() { foreach (var f in Directory.GetFiles(Art + "Mesh", "*.json")) if (!f.EndsWith("mats.json")) Debug.Log(All(Path.GetFileNameWithoutExtension(f))); }
        public static string All(string id)
        {
            AssetDatabase.Refresh(); lib.Clear(); GroundsMats.Begin(); var d = JsonUtility.FromJson<File_>(File.ReadAllText(Art + "Mesh/" + id + ".json")); var root = new GameObject(id); var t = root.transform; int tris = 0;
            var all = AssetDatabase.LoadAllAssetsAtPath(Art + "Mesh/" + id + ".gnd"); var by = all.OfType<Mesh>().ToDictionary(x => x.name); var subs = JsonUtility.FromJson<GroundsImporter.Head>(all.OfType<TextAsset>().First().text).meshes.ToDictionary(x => x.name, x => x.subs); var blocks = Under(t, "Blocks");
            foreach (var b in d.blocks) { var r = Put(blocks, b.m, by[b.m], subs[b.m].Select(s => Mat(s.mat)).ToArray(), b.shadow); r.gameObject.layer = b.layer == "Ground" ? Layer.Ground : Layer.Prop; tris += (int)(Count(by[b.m])); }
            var things = Under(t, "Things"); var groups = Movers(Under(t, "Moving"), d.movers); var nodes = new Renderer[d.nodes.Length];
            for (int i = 0; i < d.nodes.Length; i++)
            {
                var n = d.nodes[i]; var e = Shape(n.m); if (e.mesh == null) continue; var swap = n.swap.Select(x => x.Split('=')).ToDictionary(x => x[0], x => x[1]);
                var r = nodes[i] = Put(groups.TryGetValue(n.group ?? "", out var home) ? home : things, n.m, e.mesh, e.mats.Select(x => Mat(swap.TryGetValue(x, out var y) ? y : x)).ToArray(), n.shadow && e.mesh.bounds.size.magnitude > .3f); var q = r.transform; q.localPosition = V(n.p); q.localRotation = new Quaternion(n.r[0], n.r[1], n.r[2], n.r[3]); q.localScale = V(n.s); tris += Count(e.mesh); if (n.layer == "Use") q.gameObject.layer = Layer.Use; if (home != null) r.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
            }
            var lamps = Under(t, "Lamps"); foreach (var l in d.lamps) Lamp(l, nodes[l.node], lamps); foreach (var l in d.lights) Glow(l, lamps);
            var solid = Under(t, "Solid"); foreach (var s in d.solids) { var c = SetKit.Solid(solid, -s.s[0] / 2, s.s[0] / 2, -s.s[1] / 2, s.s[1] / 2, -s.s[2] / 2, s.s[2] / 2, s.g > 0 ? Layer.Ground : Layer.Prop); c.transform.localPosition = V(s.c); c.transform.localRotation = Quaternion.Euler(0, s.ry, 0); }
            var places = Under(t, "Places"); foreach (var z in d.zones) SetKit.Room(places, z.place, z.room, z.quiet, z.lo[0], z.hi[0], z.lo[1], z.hi[1], z.lo[2], z.hi[2]);
            foreach (var s in d.spots) { var p = SetKit.Stand(places, s.place, s.pose, s.p[0], s.p[1], s.p[2], s.ry, s.only); if (s.look.Length == 3) { var o = new GameObject("look").transform; o.SetParent(places, false); o.localPosition = V(s.look); o.SetParent(p.transform, true); p.look = o; } }
            if (d.queue.Length > 0) { var line = Under(t, "Queue"); for (int i = 0; i < d.queue.Length; i++) { var o = new GameObject("queue_" + i).transform; o.SetParent(line, false); o.localPosition = new Vector3(d.queue[i].v[0], d.queue[i].v[1], d.queue[i].v[2]); o.localRotation = Quaternion.Euler(0, d.queue[i].v[3], 0); } }
            Mirror(t, d.probe);
            if (d.hours != null && d.hours.Length > 0) root.AddComponent<Hours>().rules = d.hours.ToList();
            var haze = (d.mist ?? new Mist[0]).Concat(d.calm ?? new Mist[0]).ToArray(); if (haze.Length > 0)      // dust in the air of a room: what makes a ray of sun a thing one can see
            {
                string f = Art + "Mesh/" + id + "_mist.asset"; AssetDatabase.DeleteAsset(f); var keep = ScriptableObject.CreateInstance<VolumeProfile>(); AssetDatabase.CreateAsset(keep, f);
                foreach (var m in haze)
                {
                    var p = ScriptableObject.CreateInstance<VolumeProfile>(); p.name = m.free > 0 ? "mist" : "calm"; AssetDatabase.AddObjectToAsset(p, keep); if (m.free > 0) { var fog = p.Add<Fog>(); fog.enabled.Override(true); fog.enableVolumetricFog.Override(true); fog.meanFreePath.Override(m.free); fog.baseHeight.Override(60); fog.maximumHeight.Override(120); fog.albedo.Override(new Color(1, .97f, .92f)); fog.anisotropy.Override(.45f); fog.globalLightProbeDimmer.Override(0); fog.depthExtent.Override(9); fog.hideFlags = HideFlags.HideInHierarchy; AssetDatabase.AddObjectToAsset(fog, keep); } else { var ssr = p.Add<ScreenSpaceReflection>(); ssr.enabled.Override(false); ssr.enabledTransparent.Override(false); ssr.hideFlags = HideFlags.HideInHierarchy; AssetDatabase.AddObjectToAsset(ssr, keep); }
                    var g = new GameObject(m.free > 0 ? "mist" : "calm"); g.transform.SetParent(t, false); g.transform.localPosition = (V(m.lo) + V(m.hi)) / 2; var q = g.AddComponent<BoxCollider>(); q.isTrigger = true; q.size = V(m.hi) - V(m.lo); var v = g.AddComponent<Volume>(); v.isGlobal = false; v.blendDistance = 0; v.priority = 30; v.sharedProfile = p;
                }
                EditorUtility.SetDirty(keep);
            }
            var made = PrefabUtility.SaveAsPrefabAsset(root, Art + id + ".prefab"); UnityEngine.Object.DestroyImmediate(root); AssetDatabase.SaveAssets();
            return $"{id}: {d.blocks.Length} blocks, {d.nodes.Length} things, {tris / 1000}k triangles, {made.GetComponentsInChildren<Spot>(true).Length} spots, {made.GetComponentsInChildren<Zone>(true).Length} zones, {d.lamps.Length} lamps, {d.queue.Length} in the queue; {string.Join(" ", d.spots.GroupBy(s => s.place).Select(g => g.Key + " " + g.Count()))}";
        }
        // Groups of things that move, each with one small component from Scripts/Set/Street.
        static Dictionary<string, Transform> Movers(Transform home, Move[] all)
        {
            var o = new Dictionary<string, Transform>(); foreach (var m in all ?? new Move[0])
            {
                var t = o[m.n] = Under(home, m.n); t.localPosition = V(m.p); t.localRotation = Quaternion.Euler(0, m.ry, 0); var way = m.way.Select(w => V(w.v)).ToArray(); MonoBehaviour c = null;
                if (m.kind == "turn") c = t.gameObject.AddComponent<Spinner>(); if (m.kind == "drift") { var x = t.gameObject.AddComponent<Drifter>(); x.way = way; t.localPosition = way[0]; t.localRotation = Quaternion.LookRotation(way[1] - way[0]); c = x; } if (m.kind == "pass") { var x = t.gameObject.AddComponent<Passer>(); x.from = way[0]; x.to = way[1]; t.localPosition = Vector3.Lerp(way[0], way[1], .5f); t.localRotation = Quaternion.LookRotation(way[1] - way[0]); c = x; }
                if (c != null) foreach (var k in m.k) { var f = c.GetType().GetField(k.n); if (f != null) f.SetValue(c, k.x); else Debug.LogWarning(m.kind + " has no " + k.n); }
            }
            return o;
        }
        static int Count(Mesh m) { long n = 0; for (int i = 0; i < m.subMeshCount; i++) n += m.GetIndexCount(i); return (int)(n / 3); }
        static Transform Under(Transform t, string n) => SetKit.Under(t, n);
        static Renderer Put(Transform home, string name, Mesh mesh, Material[] mats, bool shadow)
        {
            var g = new GameObject(name) { layer = Layer.Prop }; g.transform.SetParent(home, false); g.AddComponent<MeshFilter>().sharedMesh = mesh; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterials = mats; r.renderingLayerMask = Daylight.Outside; r.shadowCastingMode = shadow ? ShadowCastingMode.On : ShadowCastingMode.Off; r.lightProbeUsage = LightProbeUsage.Off; r.motionVectorGenerationMode = MotionVectorGenerationMode.Camera; return r;
        }
        // The same lamp as in rue Boyer: a wide cone on the road, switched by Daylight.
        static void Lamp(Post l, Renderer bulb, Transform home)
        {
            var g = new GameObject("lamp"); g.transform.SetParent(home, false); var c = g.AddComponent<StreetLamp>(); c.bulb = bulb; c.lit = Mat(l.lit); c.dark = Mat(l.bulb); c.slot = bulb == null ? 0 : Array.IndexOf(bulb.sharedMaterials, c.dark);
            c.lamp = SetKit.Lamp(g.transform, "light", V(l.p), LightType.Spot, l.lumen, l.range, Daylight.Outside, new Color(l.colour[0], l.colour[1], l.colour[2]), l.shadow); c.lamp.transform.localRotation = Quaternion.Euler(80, l.ry, 0); c.lamp.spotAngle = 152; c.lamp.innerSpotAngle = 90; c.lamp.shapeRadius = .12f;
            var h = c.lamp.GetComponent<HDAdditionalLightData>(); h.volumetricDimmer = .8f; h.shadowNearPlane = .4f; h.fadeDistance = 90; if (l.shadow) { h.SetShadowResolutionOverride(true); h.SetShadowResolution(1024); h.shadowUpdateMode = ShadowUpdateMode.EveryFrame; h.shadowFadeDistance = 40; } c.lamp.enabled = false;
        }
        static void Glow(Glim l, Transform home)
        {
            var u = SetKit.Lamp(home, l.n, V(l.p), l.aim.Length == 3 ? LightType.Spot : LightType.Point, l.lumen, l.range, Daylight.Outside, new Color(l.colour[0], l.colour[1], l.colour[2])); u.GetComponent<HDAdditionalLightData>().fadeDistance = 60;
            if (l.aim.Length == 3) { u.transform.localRotation = Quaternion.LookRotation(V(l.aim), Mathf.Abs(l.aim[1]) > .95f ? Vector3.forward : Vector3.up); u.spotAngle = l.angle; u.innerSpotAngle = l.inner; }
            if (l.night) { var c = u.gameObject.AddComponent<StreetLamp>(); c.lamp = u; u.enabled = false; }
            if (!l.indoors) return; /* light from the street that falls into a room, and draws the window there */ var h = u.GetComponent<HDAdditionalLightData>(); h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)(Daylight.Outside | Daylight.HallWalls | Daylight.HallBodies); u.shadows = LightShadows.Soft; h.SetShadowResolutionOverride(true); h.SetShadowResolution(2048); h.shadowNearPlane = .2f; h.shadowFadeDistance = 40; h.volumetricDimmer = 1; u.shapeRadius = .03f; if (l.aim.Length != 3) { /* what the lit floor throws back */ u.shadows = LightShadows.None; h.affectSpecular = false; h.volumetricDimmer = 0; u.shapeRadius = .5f; } u.lightUnit = LightUnit.Candela; u.intensity = l.cd;
            if (l.to > l.from) { var w = u.gameObject.AddComponent<WindowSun>(); w.lamp = u; w.from = l.from; w.to = l.to; w.full = l.cd; }
        }
        static void Mirror(Transform t, float[] b)
        {
            var g = new GameObject("street mirror"); g.transform.SetParent(t, false); g.transform.localPosition = new Vector3(b[0], b[1], b[2]); g.AddComponent<ReflectionProbe>(); var h = g.GetComponent<HDAdditionalReflectionData>(); if (h == null) h = g.AddComponent<HDAdditionalReflectionData>(); h.mode = ProbeSettings.Mode.Realtime; h.realtimeMode = ProbeSettings.RealtimeMode.OnDemand; h.influenceVolume.shape = InfluenceShape.Box; h.influenceVolume.boxSize = new Vector3(b[3], b[4], b[5]); h.settingsRaw.proxySettings.useInfluenceVolumeAsProxyVolume = true; g.AddComponent<StreetMirror>().probe = h;
        }
    }
}
