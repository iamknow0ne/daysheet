using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using DS.Sim;
using TMPro;
using UnityEngine;

namespace DS
{
    // Drives the finished app from a file, for testing: start it with  -ds.remote <folder>  and write commands to <folder>/do.txt, one per line.
    // It answers in <folder>/said.txt and puts its own pictures beside it. Without the argument none of this exists. Tests keep their own save.
    public class Remote : MonoBehaviour
    {
        public static string dir; readonly StringBuilder said = new StringBuilder(); readonly List<float> frames = new List<float>(); bool counting; readonly FrameTiming[] ft = new FrameTiming[1]; double cpu, main, draw, gpu; int fts;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Go()
        {
            var a = Environment.GetCommandLineArgs(); int i = Array.IndexOf(a, "-ds.remote"); if (i < 0 || i + 1 >= a.Length) return;
            dir = a[i + 1]; Directory.CreateDirectory(dir); SaveFile.dir = dir; Application.runInBackground = true; var g = new GameObject("Remote"); DontDestroyOnLoad(g); g.AddComponent<Remote>();
            Application.logMessageReceived += (m, s, t) => { if (t == LogType.Exception || t == LogType.Error) File.AppendAllText(dir + "/errors.txt", m + "\n" + s + "\n"); };
        }
        void Update() { if (!counting) return; frames.Add(Time.unscaledDeltaTime); FrameTimingManager.CaptureFrameTimings(); if (FrameTimingManager.GetLatestTimings(1, ft) > 0) { cpu += ft[0].cpuFrameTime; main += ft[0].cpuMainThreadFrameTime; draw += ft[0].cpuRenderThreadFrameTime; gpu += ft[0].gpuFrameTime; fts++; } }

        IEnumerator Start()
        {
            string file = dir + "/do.txt";
            while (true)
            {
                if (!File.Exists(file)) { yield return new WaitForSecondsRealtime(.2f); continue; }
                yield return new WaitForSecondsRealtime(.1f); var lines = File.ReadAllLines(file); File.Delete(file); said.Clear();
                foreach (var l in lines) { if (l.Trim() == "") continue; var p = l.Trim().Split(new[] { ' ' }, 2); IEnumerator r = null; try { r = Do(p[0], p.Length > 1 ? p[1].Trim() : ""); } catch (Exception e) { said.AppendLine(l + " -> " + e.Message); } if (r != null) yield return Guard(r, l); }
                File.WriteAllText(dir + "/said.new", said.ToString()); if (File.Exists(dir + "/said.txt")) File.Delete(dir + "/said.txt"); File.Move(dir + "/said.new", dir + "/said.txt");
            }
        }
        IEnumerator Guard(IEnumerator r, string l) { while (true) { bool more; try { more = r.MoveNext(); } catch (Exception e) { said.AppendLine(l + " -> " + e.GetType().Name + " " + e.Message + " " + e.StackTrace); yield break; } if (!more) yield break; yield return r.Current; } }

        IEnumerator Do(string c, string a)
        {
            switch (c)
            {
                case "wait": yield return new WaitForSecondsRealtime(float.Parse(a, System.Globalization.CultureInfo.InvariantCulture)); break;
                case "shot": yield return new WaitForEndOfFrame(); { var t = ScreenCapture.CaptureScreenshotAsTexture(); File.WriteAllBytes(dir + "/" + a + ".jpg", t.EncodeToJPG(88)); Destroy(t); } said.AppendLine("shot " + a); break;
                case "read": Read(); break;
                case "tap": { var t = Taps().Where(x => Words(x).IndexOf(a, StringComparison.OrdinalIgnoreCase) >= 0).OrderBy(x => Words(x).Length).FirstOrDefault(); if (t == null) said.AppendLine("no button: " + a); else { t.did?.Invoke(); said.AppendLine("tapped " + Words(t)); } } break;
                case "tapn": { var t = Taps().ElementAtOrDefault(int.Parse(a)); if (t == null) said.AppendLine("no button " + a); else { t.did?.Invoke(); said.AppendLine("tapped " + a); } } break;
                case "type": { var f = FindObjectsByType<TMP_InputField>(FindObjectsSortMode.None).Where(x => x.isActiveAndEnabled).OrderBy(x => -x.transform.position.y).ToList(); var q = a.Split(new[] { ' ' }, 2); int n = int.Parse(q[0]); if (n < f.Count) { f[n].text = q[1]; f[n].onEndEdit?.Invoke(q[1]); f[n].onSubmit?.Invoke(q[1]); said.AppendLine("typed in " + n + " of " + f.Count); } else said.AppendLine("fields: " + f.Count); } break;
                case "go": { var q = a.Split(' '); said.AppendLine(Bench.Go(q[0], q.Length > 1 ? q[1] : null)); } break;
                case "look": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); Bench.Look(q[0], q.Length > 1 ? q[1] : 0); } break;
                case "meet": said.AppendLine(Bench.Meet(a)); break;
                case "talk": Talk.Begin(Tour.world.people[a]); break;
                case "phone": if (Phone.Up) Phone.Lower(); else Phone.Raise(); break;
                case "eyes": Pilot.eyes = a == "first" ? Eyes.First : Eyes.Shoulder; break;
                case "rise": Pilot.It.Rise(); break;
                // like a player: push the stick (sideways, forward, seconds), turn the head (degrees), press E
                case "push": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); Keys.thumb = new Vector2(q[0], q[1]); yield return new WaitForSeconds(q[2]); Keys.thumb = Vector2.zero; } break;
                case "turn": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); Pilot.It.yaw += q[0]; if (q.Length > 1) Pilot.It.pitch = q[1]; yield return new WaitForSeconds(.15f); } break;
                case "hold": yield return new WaitForSeconds(float.Parse(a, System.Globalization.CultureInfo.InvariantCulture)); break;       // game time, so that it works while filming
                case "run": Keys.sprint = a != "off"; break;
                case "film": { var q = a.Split(' '); Film.Go(dir, q[0], float.Parse(q[1], System.Globalization.CultureInfo.InvariantCulture), q.Length > 2 ? int.Parse(q[2]) : 640, q.Length > 3 ? int.Parse(q[3]) : 360); } break;
                case "cut": while (Film.Rolling) yield return null; yield return null; said.AppendLine(File.ReadAllText(dir + "/" + a + "/said.txt")); break;
                case "beside": { var q = a.Split(' '); var who = q[0] == "me" ? Pilot.It.body : Lives.It.bodies[q[0]]; float N(int k, float d) => q.Length > k ? float.Parse(q[k], System.Globalization.CultureInfo.InvariantCulture) : d; Film.Beside(who, N(1, 90), N(2, 3.2f), N(3, 1.1f)); } break;
                case "tripod": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); var o = Pilot.It.transform.position; Film.Stand(o + Quaternion.Euler(0, Pilot.It.yaw, 0) * new Vector3(q[0], q[1], q[2]), o + Quaternion.Euler(0, Pilot.It.yaw, 0) * new Vector3(q[3], q[4], q[5]), q.Length > 6 ? q[6] : 55); } break;
                case "mine": Film.Eyes(); break;
                case "cross": { var q = a.Split(' '); said.AppendLine(Film.Cross(int.Parse(q[0]), float.Parse(q[1], System.Globalization.CultureInfo.InvariantCulture))); } break;
                case "who": foreach (var h in Cast.Human.all.OrderBy(h => (h.transform.position - Pilot.It.transform.position).sqrMagnitude).Take(14)) said.AppendLine(h.State + " at " + h.transform.position.ToString("0.0")); break;
                case "warp": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); if (Pilot.It.seat != null) Pilot.It.Rise(); var feet = Pilot.It.GetComponent<CharacterController>(); feet.enabled = false; var at = new Vector3(q[0], q[1], q[2]); if (UnityEngine.AI.NavMesh.SamplePosition(at, out var h, 1.5f, -1)) at = h.position; Pilot.It.transform.position = at + Vector3.up * .03f; Pilot.It.yaw = q[3]; Pilot.It.pitch = 5; feet.enabled = true; Tour.road.story.hold = true; said.AppendLine("at " + at.ToString("0.0")); } break;
                case "sewn": for (float t0 = Time.realtimeSinceStartup; Time.realtimeSinceStartup - t0 < 60 && Cast.Human.all.Any(h => h.State.StartsWith("NOT"));) yield return null; said.AppendLine(Cast.Human.all.Count(h => h.State.StartsWith("NOT")) + " still unsewn"); break;
                case "group": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); said.AppendLine(Film.Group((int)q[0], q[1], q[2])); } break;
                case "road": foreach (var h in Cast.Human.all.Where(h => h.Walking)) said.AppendLine(h.transform.position.ToString("0.0") + " " + h.Road); break;
                case "send": { var q = a.Split(' '); var who = Lives.It.bodies[q[0]]; var s = Spot.All.Where(x => x.place == q[1] && x.user == null && (q.Length < 3 || x.pose == q[2])).OrderBy(x => (x.transform.position - who.transform.position).sqrMagnitude).FirstOrDefault(); if (s == null) said.AppendLine("no spot"); else { who.Go(s.transform.position, s.transform.rotation, () => who.Pose(s.pose, "idle")); said.AppendLine("to " + s.transform.position.ToString("0.0") + " " + s.pose); } } break;
                case "press": said.AppendLine("E: " + (Hands.prompt ?? "nothing")); Pilot.It.GetComponent<Hands>()?.Press(); if (Pilot.It.GetComponent<Hands>() == null) FindAnyObjectByType<Hands>()?.Press(); yield return new WaitForSeconds(.2f); { float t = Time.time; while (Pilot.It.Going && Time.time - t < 30) yield return null; } break;
                case "walk": BenchWalk.Go(a); while (BenchWalk.busy) yield return null; said.AppendLine(BenchWalk.log); break;
                case "mind": said.AppendLine(Host.State + " | " + (Mind.It as Living)?.log); break;
                case "job": Jobs.All[a]().Begin(q => said.AppendLine("job " + a + " " + q)); break;
                case "speed": Tour.speed = float.Parse(a, System.Globalization.CultureInfo.InvariantCulture); break;
                case "where": { var w = Tour.world; said.AppendLine(w == null ? "no tour" : w.Clock + " day " + Tour.road.Day + ", " + Tour.me.place + " " + Tour.me.act + ", at " + Pilot.It.transform.position.ToString("0.0") + " facing " + Mathf.Repeat(Pilot.It.yaw, 360).ToString("0") + ", story " + (Tour.road.story.now?.sit.id ?? "-") + ", bodies " + Lives.It.bodies.Values.Count(b => b.isActiveAndEnabled) + ", in " + Sites.Id + " " + Tour.road.Stop.city + (Tour.road.Moving ? " (on the road)" : "") + ", mind " + (Host.Minds ? "on" : "off")); } break;
                case "count": frames.Clear(); cpu = main = draw = gpu = 0; fts = 0; counting = true; yield return new WaitForSecondsRealtime(4); counting = false; { var f = frames.OrderBy(x => x).ToList(); said.AppendLine($"{Screen.width}x{Screen.height}: {f.Count / f.Sum():0} fps, slowest 1% {f[Mathf.Min(f.Count - 1, (int)(f.Count * .99f))] * 1000:0} ms | main {main / Mathf.Max(1, fts):0.0}, render thread {draw / Mathf.Max(1, fts):0.0}, gpu {gpu / Mathf.Max(1, fts):0.0}, drawn at {Sharp.percent:0}%"); } break;
                case "site": if (Sites.Coming != null) yield return Sites.Coming(a); said.AppendLine(Sites.Load(a) + " " + Sites.Id + ", front " + (Site.Now != null ? Site.Now.front.ToString("0.0") : "-") + ", moving " + Tour.road.Moving + ", for this stop: " + Sites.For(Tour.road)); Lives.It.Rehome(); break;
                case "jump": Tour.road.at = Mathf.Clamp(int.Parse(a), 0, Tour.road.route.Count - 1); said.AppendLine("tomorrow comes after " + Tour.road.Stop.city); break;      /* the next morning is the one after this stop */
                case "later": Ui.ShowLater(); break;
                case "skip": { var q = a.Split(' '); int days = q.Length > 1 ? int.Parse(q[1]) : 0, n = 0; var w = Tour.world; int want = M.At(q[0]), left = ((want - w.Minute) % 1440 + 1440) % 1440, goal = w.t + (left == 0 ? 1440 : left) + days * 1440; Tour.road.story.hold = true; do { Lives.It.Skip(1); n++; if (Tour.road.story.now != null) Tour.road.story.Leave(); if (n % 60 == 0) yield return null; } while (n < 40 * 1440 && w.t < goal); Tour.road.story.hold = false; yield return new WaitForSecondsRealtime(4); said.AppendLine(w.Clock + " day " + Tour.road.Day + " " + Tour.road.Stop.city + ", " + Sites.Id + ", " + Tour.me.place); } break;
                case "air": said.AppendLine(Bench.Air()); break;
                case "save": SaveFile.Write(true); said.AppendLine("saved " + SaveFile.Exists); break;
                case "quit": File.WriteAllText(dir + "/said.txt", said + "bye\n"); Application.Quit();
#if UNITY_EDITOR
                    UnityEditor.EditorApplication.Exit(0);
#endif
                    break;
                default: said.AppendLine("? " + c); break;
            }
        }
        static IEnumerable<Tap> Taps() => FindObjectsByType<Tap>(FindObjectsSortMode.None).Where(t => t.isActiveAndEnabled && t.interactable && t.did != null).OrderBy(t => -Mathf.Round(t.transform.position.y / 8)).ThenBy(t => t.transform.position.x);
        static string Words(Component t) => string.Join(" ", t.GetComponentsInChildren<TMP_Text>().Select(x => x.text)).Trim() is { Length: > 0 } s ? s : t.name;
        void Read()
        {
            foreach (var t in FindObjectsByType<TMP_Text>(FindObjectsSortMode.None).Where(t => t.isActiveAndEnabled && t.text.Trim() != "" && t.canvas != null && t.canvas.isActiveAndEnabled && !t.GetComponentsInParent<CanvasGroup>().Any(g => g.alpha < .05f)).OrderBy(t => -t.transform.position.y).ThenBy(t => t.transform.position.x)) said.AppendLine("  " + t.text.Replace("\n", " / ")); int i = 0;
            said.AppendLine("buttons: " + string.Join(" | ", Taps().Select(t => i++ + " " + Words(t))));
        }
    }
}
