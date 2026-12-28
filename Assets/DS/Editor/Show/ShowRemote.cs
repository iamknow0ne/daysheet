using System;
using System.Globalization;
using System.Linq;
using UnityEditor;
using UnityEngine;

namespace DS.Ed
{
    // Short orders for looking at the show, several in one line, done at once: ShowRemote.Run("phase Set;fill 1;song cold 54;cam 1 -2.7 27 1 -2 36").
    // Keeps nothing in the editor and touches none of its settings.
    public static class ShowRemote
    {
        public static string Run(string orders) { string r = ""; foreach (var o in orders.Split(';')) { var l = o.Trim(); if (l == "") continue; try { var v = Do(l.Split(' ')); if (v != null) r += v + " | "; } catch (Exception e) { r += l + " !! " + e.Message.Split('\n')[0] + " | "; } } return r; }
        static float F(string s) => float.Parse(s, CultureInfo.InvariantCulture); static Vector3 V(string[] a, int i) => new Vector3(F(a[i]), F(a[i + 1]), F(a[i + 2]));

        static string Do(string[] a)
        {
            switch (a[0])
            {
                case "vol": AudioListener.volume = F(a[1]); return null; case "enter": Ev.Entered?.Invoke(a[1]); return null; case "fill": Crowd.Fill(F(a[1])); return null; case "mood": Crowd.mood = F(a[1]); return null; case "ev": LightRig.ev = F(a[1]); return null;
                case "phase": Gig.held = true; Gig.It.Go((Phase)Enum.Parse(typeof(Phase), a[1])); return null; case "song": Gig.held = true; Gig.It.Play(a[1], F(a[2])); return null; case "halt": Gig.It.Halt(.1f); return null; case "auto": Gig.held = false; Crowd.Fill(-1); return null;
                case "bench": return Bench.Go(a[1], a.Length > 2 ? a[2] : null); case "look": Bench.Look(F(a[1]), a.Length > 2 ? F(a[2]) : 0); return null; case "cam": var c = Camera.main.transform; c.position = V(a, 1); c.LookAt(V(a, 4)); return null;
                case "free": Pilot.It.enabled = false; Shown(false); return null; case "back": Pilot.It.enabled = true; Shown(true); Gig.held = false; Crowd.Fill(-1); return null;
                case "job": Jobs.All[a[1]]().Begin(v => Debug.Log("job " + a[1] + " done " + v)); return null; case "cancel": Jobs.Now?.Cancel(); return null;
                case "day": { var b = Backline.It.transform; string r = Tour.world?.Clock + " "; Backline.It.Show_(Gig.phase); foreach (Transform x in b) if (x.name == "Headliner" || x.name == "Support" || x.name == "Cases" || x.name == "PA") r += x.name + (x.gameObject.activeSelf ? " on " : " - "); int q = 0; var l = GameObject.Find("Queue"); if (l != null) foreach (Transform x in l.transform) if (x.gameObject.activeSelf) q++; return r + "queue " + q + " in " + Crowd.Inside.ToString("0.00") + " phase " + Gig.phase + " song " + (Gig.It.playing ? Gig.It.song.id : "-") + " vol " + LightRig.It.lamps.Count; }
                case "fps": { FrameTimingManager.CaptureFrameTimings(); var ft = new FrameTiming[10]; uint got = FrameTimingManager.GetLatestTimings(10, ft); double cm = 0, cr = 0, gp = 0; for (int i = 0; i < got; i++) { cm += ft[i].cpuMainThreadFrameTime / got; cr += ft[i].cpuRenderThreadFrameTime / got; gp += ft[i].gpuFrameTime / got; } float dt = Time.realtimeSinceStartup - at; int n = Time.frameCount - frame; at = Time.realtimeSinceStartup; frame = Time.frameCount; return n < 1 || dt > 30 ? "clock started" : (n / dt).ToString("0.0") + " fps, " + (dt / n * 1000).ToString("0.0") + " ms over " + dt.ToString("0.0") + " s, main " + cm.ToString("0.0") + " render " + cr.ToString("0.0") + " gpu " + gp.ToString("0.0"); }
                case "crowd": Crowd.hide = a[1] == "0"; return null; case "beams": LightRig.draw = a[1] != "0"; return null; case "real": LightRig.real = a[1] != "0"; return null; case "shadow": LightRig.shadow = a[1] != "0"; return null; case "air": LightRig.It.GetComponentInChildren<UnityEngine.Rendering.Volume>().enabled = a[1] != "0"; return null;
                case "score": return "last score: " + Job.last + ", running: " + (Jobs.Now?.Title ?? "nothing"); case "hurry": Time.timeScale = F(a[1]); return null; case "setlist": SetJob.songs = a.Skip(1).ToArray(); return null;
                case "lineup": { var book = Resources.Load<DS.Cast.CrowdBook>("Cast/crowd"); string r = ""; int i = 0; var seen = new System.Collections.Generic.HashSet<string>(); for (int s = 0; s < 400 && seen.Count < book.meshes.Length; s++) { var o = Make.Fan(s, null); var n = o.GetComponentInChildren<MeshFilter>().sharedMesh.name; if (!seen.Add(n)) { UnityEngine.Object.Destroy(o); continue; } o.name = "lineup"; o.transform.SetPositionAndRotation(new Vector3(-1.4f + (i % 7) * .8f, -4.4f + (i / 7) * .0f, 30 + (i / 7) * -1.6f), Quaternion.Euler(0, 180, 0)); foreach (var q in o.GetComponentsInChildren<MeshRenderer>()) { q.renderingLayerMask = 1u << 7; q.forceMeshLod = 0; } r += n + ", "; i++; } return r; }
                case "eyes": return "in " + Crowd.Inside.ToString("0.00") + " where " + Sounds.Where + " phase " + Gig.phase + " house " + House.State + " job " + (Jobs.Now?.Title ?? "-") + " clock " + Tour.world?.Clock;
                case "stats": var g = Gig.It; return "tris " + UnityStats.triangles / 1000 + "k draws " + UnityStats.drawCalls + " render thread " + (UnityStats.renderTime * 1000).ToString("0.0") + " ms, " + (g.song != null ? g.song.id : "-") + " " + g.time.ToString("0.0") + " " + (g.part != null ? g.part.name : "-") + ", lamps " + LightRig.It.lamps.Count(l => l.level > .01f) + ", in " + Crowd.Inside.ToString("0.00") + ", " + Fine();
            }
            return a[0] + "?";
        }
        static float at; static int frame;
        static string Fine() { int n = 0, k = 0; long t = 0; foreach (var f in GameObject.Find("Crowd").GetComponentsInChildren<MeshFilter>()) { n++; var m = f.sharedMesh; int l = Mathf.Clamp(f.GetComponent<MeshRenderer>().forceMeshLod, 0, m.lodCount - 1); if (m.lodCount > 1) k++; for (int q = 0; q < m.subMeshCount; q++) t += m.GetLod(q, l).indexCount / 3; } return n + " fans, " + k + " with detail levels, " + t / 1000 + "k"; }
        static void Shown(bool on) { foreach (var k in Resources.FindObjectsOfTypeAll<Canvas>()) if (k.gameObject.scene.IsValid()) k.enabled = on; }
    }
}
