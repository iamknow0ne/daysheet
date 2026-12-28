using System.Collections.Generic;
using System.IO;
using System.Linq;
using DS.Cast;
using DS.Sim;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // A photo studio far below the world: soft light from the side, grey wall. Draws into Captures/ without entering play mode.
    public static class CastStudio
    {
        static readonly Vector3 At = new Vector3(0, -200, 0); static Vector3 floor = new Vector3(0, -200, 0); static GameObject room; static Camera cam; static readonly List<Puppet> people = new List<Puppet>();

        public static IEnumerable<Person> Everybody() => Roster.Bus("Test", Role.Fan).Concat(Roster.House());
        static Person Who(string id) => Everybody().First(p => p.id == id);

        // name.jpg: heads of the people named, seen from d metres. what: face, bust, body. light: soft, hard, window.
        public static string Shot(string name, string ids, string what = "face", float d = 1f, float turn = 18, string light = "soft", int w = 1600, int h = 1000, string expression = "", int sheet = 0, string clips = "")
        {
            var list = ids == "all" ? Everybody().ToArray() : ids.Split(' ').Select(Who).ToArray(); Clear(); Room(light); var t = System.Diagnostics.Stopwatch.StartNew(); float gap = what == "body" ? 1.0f : .62f; int cols = sheet > 0 ? sheet : list.Length, rows = Mathf.CeilToInt(list.Length / (float)cols); var pic = new Texture2D(w, h, TextureFormat.RGB24, false); int cw = w / cols, ch = h / rows; var log = "";
            for (int i = 0; i < list.Length; i++)
            {
                room.transform.position = floor = At + Vector3.down * 24 * i; var p = new Puppet(list[i].look, room.transform); p.Cut(); long ms = t.ElapsedMilliseconds; p.Sew(0); p.Detail(0); foreach (var r in p.root.GetComponentsInChildren<MeshRenderer>()) typeof(Renderer).GetProperty("allowGPUDrivenRendering", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic)?.SetValue(r, false); people.Add(p); p.root.transform.localPosition = Vector3.zero; if (clips == "") Stand(p); else { var cl = clips.Split(' '); Strike(p, cl[i % cl.Length], .3f); } if (expression != "") foreach (var e in expression.Split(' ')) { var q = e.Split('='); p.Set(q[0], float.Parse(q[1], System.Globalization.CultureInfo.InvariantCulture)); }
                float eye = (p.bone[Rig.EyeL].position.y + p.bone[Rig.EyeR].position.y) / 2; float target = what == "face" ? eye - .035f : what == "bust" ? eye - .16f : floor.y + list[i].look.height * .5f; var look = new Vector3(At.x, target, At.z + .05f); var dir = Quaternion.Euler(0, 180 + turn, 0) * Vector3.back; float dist = what == "body" ? 3.4f : what == "bust" ? 1.5f : d;
                cam.transform.position = look + dir * dist + Vector3.up * (what == "body" ? .25f : .0f); cam.transform.LookAt(look); cam.fieldOfView = what == "body" ? 34 : what == "bust" ? 28 : 24; var one = Take(cw, ch); pic.SetPixels(i % cols * cw, h - (i / cols + 1) * ch, cw, ch, one.GetPixels()); Object.DestroyImmediate(one); log += list[i].id + " " + p.shape.height.ToString("0.00") + "  "; if (list.Length > 3) { p.Free(); people.Remove(p); }
            }
            pic.Apply(); Directory.CreateDirectory("Captures"); File.WriteAllBytes("Captures/" + name + ".jpg", pic.EncodeToJPG(90)); Object.DestroyImmediate(pic); return log + t.ElapsedMilliseconds + " ms";
        }
        public static string Sheet() => Shot("cast_faces", "all", "face", 1, 18, "soft", 2400, 1600, "", 8) + "\n" + Shot("cast_bodies", "all", "body", 1, 18, "soft", 2400, 1800, "", 10);

        // arms down, weight on one leg: only for pictures
        static void Stand(Puppet p)
        { for (int i = 0; i < Rig.Count; i++) if (i != 0 && i != Rig.EyeL && i != Rig.EyeR) p.bone[i].localRotation = Quaternion.identity; p.bone[0].localRotation = Quaternion.identity; foreach (int o in new[] { Rig.L, Rig.R }) { float s = o == Rig.L ? -1 : 1; p.bone[o + Rig.Arm].localRotation = Quaternion.Euler(0, 0, -s * 78); p.bone[o + Rig.ArmT].localRotation = p.bone[o + Rig.Arm].localRotation; p.bone[o + Rig.Fore].localRotation = Quaternion.Euler(0, -s * 14, 0); for (int f = 1; f < 5; f++) for (int k = 0; k < 3; k++) p.bone[o + Rig.Fingers + f * 3 + k].localRotation = Quaternion.Euler(0, 0, -s * (12 + 5 * f)); } }

        // one moment of a movement, without play mode
        static void Strike(Puppet p, string clip, float at)
        {
            Motions.Load(); var c = Motions.clips[Motions.Id(clip)]; int f = c.start + (int)(at * (c.frames - 1)); var h = Motions.hips[f]; p.bone[0].localPosition = new Vector3(h.x, h.y, h.z) * p.shape.legs + new Vector3(0, p.shape.sole - p.shape.offset[Rig.ThighL].y, clip.StartsWith("lie") || clip == "sleep" ? 0 : 0); for (int i = 0; i < Rig.Count; i++) if (i != Rig.EyeL && i != Rig.EyeR) p.bone[i].localRotation = Motions.rot[f * Rig.Count + i];
        }
        public static string Poses() => Shot("cast_poses", "theo malik ruben kevin theo nadia gareth clea moussa solene tomasz dylan sacha horst ilse fatou reece callum", "body", 1, 28, "soft", 2400, 1600, "", 9, "sing guitar bass drums scream phone desk sell guard drink coil case sitphone siteat sitlap lie sleep pockets");

        // ---------- in play mode: a floor with its own nav mesh, and people doing what Play would ask of them ----------
        static readonly List<Actor> cast = new List<Actor>(); static UnityEngine.AI.NavMeshDataInstance mesh;
        public static string Stage(string ids, string doing)   // doing: pose:act for each, "go" walks up and down
        {
            Clear(); Room("soft"); cam.transform.position = At + new Vector3(0, 1.65f, 4.4f); cam.transform.LookAt(At + new Vector3(0, 1.0f, 0)); cam.fieldOfView = 46; var src = new List<UnityEngine.AI.NavMeshBuildSource> { new UnityEngine.AI.NavMeshBuildSource { shape = UnityEngine.AI.NavMeshBuildSourceShape.Box, size = new Vector3(8, .1f, 8), transform = Matrix4x4.Translate(At + Vector3.down * .05f) } }; mesh.Remove(); mesh = UnityEngine.AI.NavMesh.AddNavMeshData(UnityEngine.AI.NavMeshBuilder.BuildNavMeshData(UnityEngine.AI.NavMesh.GetSettingsByID(0), src, new Bounds(At, new Vector3(9, 5, 9)), Vector3.zero, Quaternion.identity));
            foreach (var a in cast) if (a) Object.Destroy(a.gameObject); cast.Clear(); var list = ids.Split(' '); var d = doing.Split(' '); for (int i = 0; i < list.Length; i++) { var a = Make.Body(Who(list[i]), room.transform); float x = (i - (list.Length - 1) / 2f) * Mathf.Min(1.05f, 6.4f / list.Length); a.transform.position = At + new Vector3(x, 0, 0); a.transform.rotation = Quaternion.Euler(0, -8 + 4 * i, 0); cast.Add(a); var q = d[i % d.Length].Split(':'); if (q[0] == "go") Lap(a, 1); else { a.Pose(q[0], q.Length > 1 ? q[1] : ""); a.who.act = q.Length > 1 ? q[1] : "idle"; a.who.pose = q[0]; } if (q.Length > 2) { a.Look(cam.transform); a.Speak(30, null); a.Feel(q[2]); } }
            return "stage " + cast.Count;
        }
        // the running game: who is where, and a photograph of anyone from in front of them
        public static string Roll() { var l = Object.FindObjectsByType<Human>(FindObjectsInactive.Include, FindObjectsSortMode.None); return l.Length + " people, " + l.Count(h => h.isActiveAndEnabled) + " here, pose job " + CastSystem.ms.ToString("0.00") + " ms, fps " + (1 / Time.smoothDeltaTime).ToString("0") + "\n" + string.Join("\n", l.Where(h => h.isActiveAndEnabled).Select(h => h.State)); }
        public static string Visit(string id, string name, float d = 1.3f, float side = 20, float down = .05f, float ev = 0, int w = 1400, int h = 900)
        {
            var m = Object.FindObjectsByType<Human>(FindObjectsInactive.Exclude, FindObjectsSortMode.None).FirstOrDefault(x => id.Contains(":") ? x.State.Contains(id) && !x.who.isPlayer : x.who.id == id); if (!m) return id + " is not here"; var g = new GameObject("visit"); cam = g.AddComponent<Camera>(); cam.enabled = false; cam.nearClipPlane = .05f; cam.farClipPlane = 200; var hc = g.AddComponent<HDAdditionalCameraData>(); hc.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; hc.volumeLayerMask = ~0; var at = m.head.position + Vector3.up * (.07f - down); var dir = Quaternion.Euler(0, side, 0) * Vector3.ProjectOnPlane(m.head.forward, Vector3.up).normalized; if (dir.sqrMagnitude < .1f) dir = m.transform.forward;
            if (Physics.Raycast(at, dir, out var hit, d, 1 << Layer.Prop | 1 << Layer.Ground | 1, QueryTriggerInteraction.Ignore)) d = Mathf.Max(hit.distance - .08f, .4f); g.transform.position = at + dir * d; g.transform.LookAt(at); cam.fieldOfView = d < 1.6f ? 40 : 50; if (ev > 0) { var v = g.AddComponent<Volume>(); v.isGlobal = true; v.priority = 900; v.profile = ScriptableObject.CreateInstance<VolumeProfile>(); var ex = v.profile.Add<Exposure>(true); ex.mode.Override(ExposureMode.Fixed); ex.fixedExposure.Override(ev); var f = new GameObject("flash"); f.transform.SetParent(g.transform, false); f.transform.localPosition = new Vector3(-.5f, .4f, 0); var l = f.AddComponent<Light>(); f.AddComponent<HDAdditionalLightData>(); l.type = LightType.Point; l.lightUnit = LightUnit.Candela; l.intensity = 260; l.range = 9; } var t = Take(w, h); File.WriteAllBytes("Captures/" + name + ".jpg", t.EncodeToJPG(90)); Object.DestroyImmediate(t); Object.DestroyImmediate(g); cam = null; return m.State;
        }
        static void Lap(Actor a, int s) { if (a) a.Go(At + new Vector3(a.transform.position.x - At.x, 0, s * 1.8f), Quaternion.Euler(0, s > 0 ? 0 : 180, 0), () => Lap(a, -s)); }
        public static string Fans(int n, float energy) { Clear(); Room("hard"); Crowd.energy = energy; for (int i = 0; i < n; i++) { var f = Make.Fan(i, room.transform); f.transform.localPosition = new Vector3((i % 12 - 5.5f) * .58f + (i * 37 % 10) * .02f, 0, 2.2f - i / 12 * .62f); f.transform.localRotation = Quaternion.Euler(0, (i * 53 % 40) - 20, 0); } cam.transform.position = At + new Vector3(0, 2.3f, 5.6f); cam.transform.LookAt(At + new Vector3(0, 1.1f, 0)); cam.fieldOfView = 50; return "fans " + n; }
        public static string Frame(string name, int w = 1600, int h = 900, int which = -1, float close = 1f)
        {
            if (which >= 0) { var a = cast[which]; var b = a.head.position + Vector3.up * .06f; cam.transform.position = b + Quaternion.Euler(0, 16, 0) * a.transform.forward * close; cam.transform.LookAt(b); cam.fieldOfView = 26; } var t = Take(w, h); File.WriteAllBytes("Captures/" + name + ".jpg", t.EncodeToJPG(90)); Object.DestroyImmediate(t); return name + " pose job " + CastSystem.ms.ToString("0.00") + " ms, fps " + (1 / Time.smoothDeltaTime).ToString("0");
        }

        static void Room(string light)
        {
            Wardrobe.Ready(); room = new GameObject("cast studio") { hideFlags = HideFlags.DontSave }; room.transform.position = At; GameObject Box(Vector3 p, Vector3 s, float g) { var b = GameObject.CreatePrimitive(PrimitiveType.Cube); b.transform.SetParent(room.transform, false); b.transform.localPosition = p; b.transform.localScale = s; var m = new Material(Shader.Find("HDRP/Lit")) { hideFlags = HideFlags.DontSave }; m.SetColor("_BaseColor", new Color(g, g * .98f, g * .95f)); m.SetFloat("_Smoothness", .2f); b.GetComponent<Renderer>().sharedMaterial = m; return b; }
            Box(new Vector3(0, -.05f, 0), new Vector3(8, .1f, 8), .28f); Box(new Vector3(0, 1.5f, -2.6f), new Vector3(8, 4, .1f), .34f); Box(new Vector3(-4, 1.5f, 0), new Vector3(.1f, 4, 8), .25f); Box(new Vector3(4, 1.5f, 0), new Vector3(.1f, 4, 8), .25f); Box(new Vector3(0, 3.2f, 0), new Vector3(8, .1f, 8), .4f);
            void Lamp(Vector3 p, float size, float lumen, float kelvin) { var g = new GameObject("lamp"); g.transform.SetParent(room.transform, false); g.transform.localPosition = p; g.transform.LookAt(At + Vector3.up * 1.35f); var l = g.AddComponent<Light>(); var hd = g.AddComponent<HDAdditionalLightData>(); l.type = LightType.Spot; l.spotAngle = 80; l.innerSpotAngle = 30; l.shapeRadius = size; l.lightUnit = LightUnit.Candela; l.intensity = lumen / 6.3f; l.useColorTemperature = true; l.colorTemperature = kelvin; l.range = 14; l.shadows = LightShadows.Soft; hd.SetShadowResolution(2048); }
            if (light == "hard") { Lamp(new Vector3(-.9f, 2.6f, 1.6f), .06f, 900, 3000); Lamp(new Vector3(1.6f, 1.9f, -1.4f), .1f, 420, 6500); }
            else if (light == "window") { Lamp(new Vector3(-2.3f, 1.9f, 1.3f), .40f, 1500, 6000); Lamp(new Vector3(1.8f, 2.4f, 1.6f), .25f, 260, 2900); Lamp(new Vector3(.9f, 2.4f, -1.8f), .2f, 260, 5200); }
            else { Lamp(new Vector3(-1.6f, 2.3f, 2.0f), .30f, 1100, 4000); Lamp(new Vector3(2.0f, 2.0f, 1.6f), .30f, 520, 3500); Lamp(new Vector3(.9f, 2.5f, -1.8f), .2f, 420, 5200); }
            var vg = new GameObject("vol"); vg.transform.SetParent(room.transform, false); var v = vg.AddComponent<Volume>(); v.isGlobal = true; v.priority = 40; v.sharedProfile = ScriptableObject.CreateInstance<VolumeProfile>(); var ex = v.sharedProfile.Add<Exposure>(true); ex.mode.Override(ExposureMode.Fixed); ex.fixedExposure.Override(light == "hard" ? 3.9f : light == "window" ? 3.8f : 4.1f); v.sharedProfile.Add<Tonemapping>(true).mode.Override(TonemappingMode.ACES); var sky = v.sharedProfile.Add<VisualEnvironment>(true); sky.skyType.Override((int)SkyType.Gradient); var gr = v.sharedProfile.Add<GradientSky>(true); foreach (var q in new[] { gr.top, gr.middle, gr.bottom }) q.Override(new Color(.5f, .5f, .52f)); gr.exposure.Override(5.0f); v.sharedProfile.Add<IndirectLightingController>(true).indirectDiffuseLightingMultiplier.Override(1); v.sharedProfile.Add<Fog>(true).enabled.Override(false);
            var c = new GameObject("cam"); c.transform.SetParent(room.transform, false); cam = c.AddComponent<Camera>(); cam.enabled = false; cam.nearClipPlane = .05f; cam.farClipPlane = 30; var hc = c.AddComponent<HDAdditionalCameraData>(); hc.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; hc.TAAQuality = HDAdditionalCameraData.TAAQualityLevel.High; hc.taaSharpenStrength = .4f; hc.volumeLayerMask = ~0;
        }
        static Texture2D Take(int w, int h)
        {
            var rt = new RenderTexture(w, h, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB); cam.targetTexture = rt; var o = QualitySettings.meshLodThreshold; for (int i = 0; i < 20; i++) cam.Render(); QualitySettings.meshLodThreshold = o; RenderTexture.active = rt; var t = new Texture2D(w, h, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, w, h), 0, 0); t.Apply(); RenderTexture.active = null; cam.targetTexture = null; Object.DestroyImmediate(rt); return t;
        }
        public static string Clear() { foreach (var p in people) p.Free(); people.Clear(); foreach (var a in cast) if (a) Object.DestroyImmediate(a.gameObject); cast.Clear(); if (room) Object.DestroyImmediate(room); var old = GameObject.Find("cast studio"); if (old) Object.DestroyImmediate(old); return "clear"; }
    }
}
