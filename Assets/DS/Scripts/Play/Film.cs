using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using DS.Cast;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // A film camera for judging movement (testing only, see Remote.cs): every frame of the game is exactly a thirtieth of a second, however long it takes to draw, and is written to a file.
    // It also keeps the numbers: how much feet slide that should stand, how close people come to each other, how often the walk jumps to another place in the book.
    [DefaultExecutionOrder(9000)]       // after the bodies have been posed
    public class Film : MonoBehaviour
    {
        public static Film It; string dir; int left, frame, w, h; RenderTexture rt; Texture2D page; Camera own; Actor on; Vector3 seat; bool side; float yaw, far, up; readonly Dictionary<Human, Track> tracks = new Dictionary<Human, Track>(); float nearest; int touching, pairs; public static string from = "";
        class Track { public Vector3[] a = new Vector3[4]; public int n, was; public float slide, worst, walked, time, twist; public int jumps0 = -1; public List<float> all = new List<float>(), pops = new List<float>(); public int[] who = new int[Joints.Length]; public Quaternion[] q0 = new Quaternion[Joints.Length], q1 = new Quaternion[Joints.Length]; }
        static readonly int[] Joints = { Rig.Hips, Rig.Spine, Rig.Chest, Rig.Upper, Rig.Head, Rig.L + Rig.Arm, Rig.R + Rig.Arm, Rig.L + Rig.Fore, Rig.R + Rig.Fore, Rig.ThighL, Rig.ThighR, Rig.ShinL, Rig.ShinR };       // a pop: a joint that changes its speed all at once

        public static void Go(string dir, string name, float seconds, int w, int h)
        {
            if (It == null) It = new GameObject("Film").AddComponent<Film>(); It.dir = dir + "/" + name; if (Directory.Exists(It.dir)) Directory.Delete(It.dir, true); Directory.CreateDirectory(It.dir); It.left = (int)(seconds * 30); It.frame = 0; It.w = w; It.h = h; It.tracks.Clear(); It.nearest = 9; It.touching = It.pairs = 0; Time.captureDeltaTime = 1 / 30f; It.blind = Application.isBatchMode; if (!It.blind) It.StartCoroutine(It.Roll());
        }
        // side view that travels along: id, turn against the way they face, distance, height
        public static void Beside(Actor a, float yaw, float far, float up) { It = It ? It : new GameObject("Film").AddComponent<Film>(); It.on = a; It.side = true; It.yaw = yaw; It.far = far; It.up = up; It.seat = Vector3.zero; It.Own(); }
        public static void Stand(Vector3 at, Vector3 to, float fov) { It = It ? It : new GameObject("Film").AddComponent<Film>(); It.on = null; It.side = false; It.Own(); It.own.transform.position = at; It.own.transform.LookAt(to); It.own.fieldOfView = fov; }
        public static void Eyes() { if (It && It.own) Destroy(It.own.gameObject); }
        void Own() { if (!own) { var g = Instantiate(Camera.main.gameObject); g.name = "film"; g.tag = "Untagged"; foreach (var l in g.GetComponents<AudioListener>()) Destroy(l); own = g.GetComponent<Camera>(); own.enabled = false; own.fieldOfView = 40;
#if DS_HDRP
                var d = g.GetComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalCameraData>(); if (d) { d.antialiasing = UnityEngine.Rendering.HighDefinition.HDAdditionalCameraData.AntialiasingMode.SubpixelMorphologicalAntiAliasing; d.customRenderingSettings = true; foreach (var f in new[] { UnityEngine.Rendering.HighDefinition.FrameSettingsField.MotionBlur, UnityEngine.Rendering.HighDefinition.FrameSettingsField.DepthOfField }) { d.renderingPathCustomFrameSettingsOverrideMask.mask[(uint)f] = true; d.renderingPathCustomFrameSettings.SetEnabled(f, false); } }
#endif
            } }
        public static bool Rolling => It && It.left > 0;

        System.Collections.IEnumerator Roll()
        {
            var end = new WaitForEndOfFrame(); while (left > 0) { yield return end; Shoot(); }
        }
        bool blind;
        // Without a window nothing is drawn by itself, so the picture is taken where it would be: after skins and transforms have reached the renderer. A moment earlier, and the hair is a frame behind the head.
        struct Shutter { } static void Click() { if (It && It.blind && It.left > 0) It.Shoot(); }
        void Awake() { if (!Application.isBatchMode) return; var loop = UnityEngine.LowLevel.PlayerLoop.GetCurrentPlayerLoop(); var l = loop.subSystemList; for (int i = 0; i < l.Length; i++) if (l[i].type == typeof(UnityEngine.PlayerLoop.PostLateUpdate)) { var s = l[i].subSystemList.ToList(); int at = s.FindIndex(x => x.type == typeof(UnityEngine.PlayerLoop.PostLateUpdate.UpdateAllSkinnedMeshes)); s.Insert(at + 1, new UnityEngine.LowLevel.PlayerLoopSystem { type = typeof(Shutter), updateDelegate = Click }); l[i].subSystemList = s.ToArray(); } loop.subSystemList = l; UnityEngine.LowLevel.PlayerLoop.SetPlayerLoop(loop); }
        void Shoot()
        {
            {
                if (rt == null || rt.width != w) { rt = new RenderTexture(w, h, 24); page = new Texture2D(w, h, TextureFormat.RGB24, false); } left--; Measure(); var cam = own ? own : Camera.main; if (own && side && on) { var f = Quaternion.Euler(0, yaw, 0) * Vector3.forward; var p = on.transform.position; seat = seat == Vector3.zero ? p : Vector3.Lerp(seat, p, .25f); own.transform.position = seat + f * far + Vector3.up * up; own.transform.LookAt(seat + Vector3.up * .85f); }
                var was = cam.targetTexture; bool en = cam.enabled; cam.targetTexture = rt; cam.Render(); cam.targetTexture = was; cam.enabled = en; var act = RenderTexture.active; RenderTexture.active = rt; page.ReadPixels(new Rect(0, 0, w, h), 0, 0); RenderTexture.active = act; File.WriteAllBytes(dir + "/" + frame.ToString("0000") + ".jpg", page.EncodeToJPG(86)); frame++;
            }
            if (left > 0) return; Time.captureDeltaTime = 0; File.WriteAllText(dir + "/said.txt", Said());
        }
        // One picture without a window: the world, and what lies over it (canvases drawn by a camera of their own, on black, laid on top).
        public static System.Collections.IEnumerator Still(string file, int w = 1280, int h = 720)
        {
            yield return null; var a = new RenderTexture(w, h, 24); var b = new RenderTexture(w, h, 24); var cam = It && It.own ? It.own : Camera.main; var was = cam.targetTexture; bool en = cam.enabled; for (int i = 0; i < 40; i++) { cam.targetTexture = a; cam.Render(); cam.targetTexture = was; cam.enabled = en; yield return null; }      /* the eye needs a second to get used to a room */
            var g = new GameObject("over"); g.transform.position = new Vector3(0, 4000, 0); var c = g.AddComponent<Camera>(); c.targetTexture = b; c.nearClipPlane = .1f; c.farClipPlane = 50; c.clearFlags = CameraClearFlags.SolidColor; c.backgroundColor = Color.black; c.enabled = false;
#if DS_HDRP
            var d = g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalCameraData>(); d.clearColorMode = UnityEngine.Rendering.HighDefinition.HDAdditionalCameraData.ClearColorMode.Color; d.backgroundColorHDR = Color.black; d.volumeLayerMask = 0; d.customRenderingSettings = true; foreach (var f in new[] { UnityEngine.Rendering.HighDefinition.FrameSettingsField.Postprocess, UnityEngine.Rendering.HighDefinition.FrameSettingsField.AtmosphericScattering, UnityEngine.Rendering.HighDefinition.FrameSettingsField.ExposureControl }) { d.renderingPathCustomFrameSettingsOverrideMask.mask[(uint)f] = true; d.renderingPathCustomFrameSettings.SetEnabled(f, false); }
#endif
            var l = Resources.FindObjectsOfTypeAll<Canvas>().Where(x => x.isRootCanvas && x.renderMode == RenderMode.ScreenSpaceOverlay && x.isActiveAndEnabled).OrderBy(x => x.sortingOrder).ToList(); foreach (var x in l) { x.renderMode = RenderMode.ScreenSpaceCamera; x.worldCamera = c; x.planeDistance = 10; } yield return null; Canvas.ForceUpdateCanvases(); for (int i = 0; i < 2; i++) c.Render(); foreach (var x in l) if (x) x.renderMode = RenderMode.ScreenSpaceOverlay;
            var p = new Texture2D(w, h, TextureFormat.RGB24, false); var act = RenderTexture.active; RenderTexture.active = a; p.ReadPixels(new Rect(0, 0, w, h), 0, 0); var u = p.GetPixels32(); RenderTexture.active = b; p.ReadPixels(new Rect(0, 0, w, h), 0, 0); var v = p.GetPixels32(); RenderTexture.active = act; for (int i = 0; i < u.Length; i++) { int m = Mathf.Max(v[i].r, Mathf.Max(v[i].g, v[i].b)); float k = Mathf.Clamp01(m / 24f); u[i] = Color32.Lerp(u[i], v[i], k); }
            p.SetPixels32(u); p.Apply(); File.WriteAllBytes(file + ".jpg", p.EncodeToJPG(88)); Destroy(p); Destroy(g); a.Release(); b.Release();
        }
        static Human[] Humans => Human.all.Where(h => h && h.slot >= 0 && h.transform.position.y > -100).ToArray();
        void Measure()
        {
            var l = Humans; if (on is Human u) File.AppendAllText(dir + "/legs.txt", frame + " " + u.Legwork + "\n"); foreach (var h in l)
            {
                if (!tracks.TryGetValue(h, out var t)) tracks[h] = t = new Track(); var b = h.puppet.bone; var now = new[] { b[Rig.FootL].position, b[Rig.ToeL].position, b[Rig.FootR].position, b[Rig.ToeR].position }; var g = CastSystem.Gait(h.slot); if (t.jumps0 < 0) t.jumps0 = g.jumps; float v = h.Velocity.magnitude;
                if (t.n > 0 && g.live == 1 && v > .15f) { t.time += 1 / 30f; t.walked += v / 30; for (int k = 0; k < 2; k++) if ((g.down & t.was & (k + 1)) != 0) { Vector3 x = now[k * 2] - t.a[k * 2], y = now[k * 2 + 1] - t.a[k * 2 + 1]; x.y = y.y = 0; float s = Mathf.Min(x.magnitude, y.magnitude) * 30; t.all.Add(s); } }
                float pop = 0; for (int k = 0; k < Joints.Length; k++) { var q = b[Joints[k]].localRotation; if (t.n > 1) { (t.q1[k] * Quaternion.Inverse(t.q0[k])).ToAngleAxis(out float a0, out var x0); (q * Quaternion.Inverse(t.q1[k])).ToAngleAxis(out float a1, out var x1); float one = (x1 * Mathf.DeltaAngle(0, a1) - x0 * Mathf.DeltaAngle(0, a0)).magnitude; if (one > pop) pop = one; if (one > 25) t.who[k]++; } t.q0[k] = t.q1[k]; t.q1[k] = q; } if (t.n > 1) t.pops.Add(pop);
                t.was = g.down; t.a = now; t.n++;
            }
            for (int i = 0; i < l.Length; i++) for (int j = i + 1; j < l.Length; j++) { if (l[i].Seated || l[j].Seated || l[i].Velocity.sqrMagnitude + l[j].Velocity.sqrMagnitude < .05f) continue; var d = l[i].transform.position - l[j].transform.position; if (Mathf.Abs(d.y) > .9f) continue; d.y = 0; float m = d.magnitude; if (m < 1.5f) pairs++; nearest = Mathf.Min(nearest, m); if (m < .34f) touching++; }
        }
        string Said()
        {
            var s = new StringBuilder(); foreach (var kv in tracks.Where(k => k.Value.time > .6f).OrderByDescending(k => k.Value.time)) { var t = kv.Value; var a = t.all.OrderBy(x => x).ToList(); if (a.Count == 0) continue; s.AppendLine($"{kv.Key.who.Short,-10} walked {t.walked:0.0} m in {t.time:0.0} s; standing foot slides {a.Average() * 100:0.0} cm/s, worst 5% {a[(int)(a.Count * .95f)] * 100:0} cm/s; pops p95 {t.pops.OrderBy(x => x).ElementAt((int)(t.pops.Count * .95f)):0.0} max {t.pops.Max():0} deg {string.Join(",", t.who.Select((n, i) => (n, i)).Where(x => x.n > 2).Select(x => Rig.Names[Joints[x.i]] + x.n))}; jumps {(CastSystem.Gait(kv.Key.slot).jumps - t.jumps0) / Mathf.Max(.1f, t.time):0.0}/s; {kv.Key.Legwork}"); }
            s.AppendLine($"nearest two people came while moving: {nearest:0.00} m; frames closer than 34 cm: {touching} of {pairs} close ones; bodies {CastSystem.ms:0.00} ms"); return s.ToString();
        }

        // People standing about in the way, close together.
        public static string Group(int n, float ahead, float apart)
        {
            var me = Pilot.It.transform.position; var f = Pilot.It.Facing; var r = Vector3.Cross(Vector3.up, f); int k = 0; var s = ""; foreach (var h in Humans.Where(h => !h.who.isPlayer && h.who.act != "sleep").OrderBy(h => (h.transform.position - me).sqrMagnitude).Take(n)) { var p = me + f * (ahead + k * .8f) + r * ((k % 2 == 0 ? .22f : -.22f) * (k == 0 ? 0 : 1) + (k % 3 - 1) * apart * .3f); k++; if (!NavMesh.SamplePosition(p, out var e, .6f, -1)) continue; h.Pose("stand", "hang"); h.transform.SetPositionAndRotation(e.position, Quaternion.LookRotation(k % 2 == 0 ? r : -r)); s += h.who.Short + " "; } return s;
        }

        // Everybody walks straight across a circle to the place of the one opposite: the classic trial of manners.
        public static string Cross(int n, float r)
        {
            var me = Pilot.It.transform.position; var mid = me + Pilot.It.Facing * (r + .4f); if (!NavMesh.SamplePosition(mid, out var c, 1.5f, -1)) return "no floor"; var l = Humans.Where(h => !h.who.isPlayer && h.who.act != "sleep").OrderBy(h => (h.transform.position - me).sqrMagnitude).Take(n).ToArray(); int k = 0;
            foreach (var h in l) { float a = k++ * 360f / l.Length; Vector3 P(float x) => c.position + Quaternion.Euler(0, x, 0) * Vector3.forward * r; if (!NavMesh.SamplePosition(P(a), out var p, 1, -1) || !NavMesh.SamplePosition(P(a + 180), out var q, 1, -1)) continue; h.Pose("stand", "idle"); h.transform.SetPositionAndRotation(p.position, Quaternion.Euler(0, a + 180, 0)); var to = q.position; Lives.It.After(1.2f, () => h.Go(to, Quaternion.Euler(0, a, 0), null)); }
            return l.Length + " people round " + c.position.ToString("0.0");
        }
    }
}
