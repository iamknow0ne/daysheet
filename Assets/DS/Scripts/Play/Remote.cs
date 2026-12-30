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
        static int wrote; static float F(string x) => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture);
        public static string dir; readonly StringBuilder said = new StringBuilder(); readonly List<float> frames = new List<float>(); bool counting; readonly FrameTiming[] ft = new FrameTiming[1]; double cpu, main, draw, gpu; int fts;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Go()
        {
            var a = Environment.GetCommandLineArgs(); int i = Array.IndexOf(a, "-ds.remote"); if (i < 0 || i + 1 >= a.Length) return;
            dir = a[i + 1]; Directory.CreateDirectory(dir); SaveFile.dir = dir; Application.runInBackground = true; var g = new GameObject("Remote"); DontDestroyOnLoad(g); g.AddComponent<Remote>();
            Application.logMessageReceived += (m, s, t) => { if ((t == LogType.Exception || t == LogType.Error) && wrote++ < 300) File.AppendAllText(dir + "/errors.txt", m + "\n" + s + "\n"); };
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
                case "shot": if (Application.isBatchMode) { yield return Film.Still(dir + "/" + a); said.AppendLine("shot " + a); break; } yield return new WaitForEndOfFrame(); { var t = ScreenCapture.CaptureScreenshotAsTexture(); File.WriteAllBytes(dir + "/" + a + ".jpg", t.EncodeToJPG(88)); Destroy(t); } said.AppendLine("shot " + a); break;
                case "read": Read(); break;
                case "tap": { var t = Taps().Where(x => Words(x).IndexOf(a, StringComparison.OrdinalIgnoreCase) >= 0).OrderBy(x => Words(x).Length).FirstOrDefault(); if (t == null) said.AppendLine("no button: " + a); else { t.did?.Invoke(); said.AppendLine("tapped " + Words(t)); } } break;
                case "tapn": { var t = Taps().ElementAtOrDefault(int.Parse(a)); if (t == null) said.AppendLine("no button " + a); else { t.did?.Invoke(); said.AppendLine("tapped " + a); } } break;
                case "type": { var f = FindObjectsByType<TMP_InputField>(FindObjectsSortMode.None).Where(x => x.isActiveAndEnabled).OrderBy(x => -x.transform.position.y).ToList(); var q = a.Split(new[] { ' ' }, 2); int n = int.Parse(q[0]); if (n < f.Count) { f[n].text = q[1]; f[n].onEndEdit?.Invoke(q[1]); f[n].onSubmit?.Invoke(q[1]); said.AppendLine("typed in " + n + " of " + f.Count); } else said.AppendLine("fields: " + f.Count); } break;
                case "go": { Talk.End(); var q = a.Split(' '); said.AppendLine(Bench.Go(q[0], q.Length > 1 ? q[1] : null)); } break;
                case "look": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); Bench.Look(q[0], q.Length > 1 ? q[1] : 0); } break;
                case "meet": said.AppendLine(Bench.Meet(a)); break;
                case "talk": Talk.Begin(Tour.world.people[a]); break; case "call": Talk.Begin(Pocket.Voice(a), true); break;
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
                // keys for the jobs: "key e", "key w .8" holds it that long, several with commas; "glance yaw pitch" turns the eyes of a job
                case "key": { var q = a.Split(' '); float s = q.Length > 1 ? float.Parse(q[1], System.Globalization.CultureInfo.InvariantCulture) : .06f; yield return Strike(q[0], s); } break;
                case "job?": said.AppendLine(Jobs.Now == null ? "no job, last: " + Job.last : Jobs.Now.GetType().Name + " " + (Tour.world != null ? Tour.world.Clock : "") + " worth " + ((Jobs.Now as Job)?.Now ?? 0).ToString("0.00") + " " + (Gig.It != null && Gig.It.playing ? Gig.It.song.id + " " + Gig.It.time.ToString("0") + " " + Gig.It.part?.kind : "-")); break;
                case "leave": Jobs.Now?.Cancel(); break;
                // bot 0.9 6: somebody with that much practice, six times as fast (0: hands in the pockets). bot off. play mix 3: the job three times over.
                case "bot": { var q = a.Split(' '); if (q[0] == "off") { Paw.bot = null; Time.timeScale = Deck.rate = 1; } else { Paw.bot = new Auto { skill = F(q[0]) }; Time.timeScale = Deck.rate = q.Length > 1 ? F(q[1]) : 1; Time.maximumDeltaTime = .1f; QualitySettings.vSyncCount = 0; Application.targetFrameRate = 400; } } break;
                case "play": { var q = a.Split(' '); int n = q.Length > 1 ? int.Parse(q[1]) : 1; var was = Tour.world.t; Tour.road.story.hold = true; float sum = 0, lo = 9, hi = 0, secs = 0; for (int i = 0; i < n; i++) { Tour.world.t = was; if (Tour.paused) { said.AppendLine("  was paused"); Tour.paused = false; } float got = -1, t0 = Time.time, real = Time.realtimeSinceStartup; Tour.road?.story.Pass(); Jobs.Now?.Cancel(); Jobs.All[q[0]]().Begin(v => got = v); while (got < 0 && Time.realtimeSinceStartup - real < 400 && (Jobs.Now != null || got >= 0)) yield return null; if (got < 0) { got = Jobs.Now is Job j ? j.Now : 0; said.AppendLine("  not finished"); Jobs.Now?.Cancel(); } Tour.world.t = was; sum += got; lo = Mathf.Min(lo, got); hi = Mathf.Max(hi, got); secs += Time.time - t0; yield return null; } said.AppendLine("PLAY " + q[0] + " skill " + (Paw.bot != null ? Paw.bot.skill.ToString("0.00") : "-") + ": " + (sum / n).ToString("0.00") + "  (" + lo.ToString("0.00") + " to " + hi.ToString("0.00") + ", " + n + " times, " + (secs / n).ToString("0") + " s each)"); } break;
                case "until": { float real = Time.realtimeSinceStartup; while (Jobs.Now == null && Time.realtimeSinceStartup - real < 60) yield return null; while (Jobs.Now != null && Time.realtimeSinceStartup - real < 400) yield return null; said.AppendLine("ended: " + Job.last); } break;
                case "testlamp": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); var old = GameObject.Find("testlamp"); if (old != null) Destroy(old); var eye_ = Camera.main.transform; var g = new GameObject("testlamp"); g.transform.SetPositionAndRotation(eye_.position + Vector3.up * q[3], eye_.rotation); var l = g.AddComponent<Light>(); l.type = LightType.Spot; l.spotAngle = 60; l.innerSpotAngle = 40; l.range = q[2];
#if DS_HDRP
                    var h = g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>(); if (q.Length > 4) h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)(uint)q[0];
#endif
                    l.lightUnit = UnityEngine.Rendering.LightUnit.Candela; l.intensity = q[1]; if (q.Length <= 4) l.renderingLayerMask = (int)q[0]; said.AppendLine("lamp " + l.renderingLayerMask + " " + l.intensity); } break;
                case "lamps": { foreach (var l in FindObjectsByType<Light>(FindObjectsSortMode.None).Where(l => l.enabled && l.isActiveAndEnabled).OrderBy(l => (l.transform.position - Camera.main.transform.position).sqrMagnitude).Take(30)) said.AppendLine(l.name + " " + l.type + " " + l.transform.position.ToString("0.0") + " to " + l.transform.forward.ToString("0.0") + " cd " + l.intensity.ToString("0") + " " + l.lightUnit + " range " + l.range + " angle " + l.spotAngle + " L" + l.renderingLayerMask + " " + l.color); } break;
                case "mats": { var q = a.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); var at = new Vector3(q[0], q[1], q[2]); foreach (var r in FindObjectsByType<Renderer>(FindObjectsSortMode.None).Where(r => r.bounds.SqrDistance(at) < q[3] * q[3] && r.bounds.size.magnitude < 12).OrderBy(r => r.bounds.size.magnitude)) said.AppendLine(r.name + " L" + r.renderingLayerMask + " " + r.bounds.center.ToString("0.0") + " " + r.bounds.size.ToString("0.0") + " | " + string.Join(", ", r.sharedMaterials.Where(m => m != null).Select(m => m.name))); } break;
                case "weeks": { var q = a.Split(' '); said.AppendLine(Weeks((Role)System.Enum.Parse(typeof(Role), q[0]), q.Length > 1 ? int.Parse(q[1]) : 5)); } break;
                case "spots": foreach (var x in Spot.All.Where(x => a.Split(' ').Contains(x.place))) said.AppendLine(x.place + " " + x.pose + " [" + x.only + "] " + x.transform.position.ToString("0.00") + " " + x.transform.eulerAngles.y.ToString("0") + " " + x.name); break;
                // a talk with somebody, the answers picked by chance: converse gareth 4      and two of them on their own: between gareth ilse joke
                case "converse":
                {
                    var q = a.Split(' '); if (q[0][0] == '*') q[0] = Tour.world.people.Values.FirstOrDefault(x => x.role.ToString() == q[0].Substring(1) && (x.party == Party.House || x.party == Party.Local || x.party == Party.Promoter))?.id ?? "nobody"; var p = Tour.world.people.TryGetValue(q[0], out var p0) ? p0 : Pocket.Voice(q[0]); int n = q.Length > 1 ? int.Parse(q[1]) : 4; var before = new List<string>(); Reply r = null; bool back = false; float t0 = Time.realtimeSinceStartup, first = 0; void Part(string s) { if (first == 0 && !string.IsNullOrEmpty(s)) first = Time.realtimeSinceStartup - t0; }
                    void Tell() { said.AppendLine($"  {p.Short} ({r.feel}, {r.face}{(r.ends ? ", ends" : "")}) [{first:0.0}s/{Time.realtimeSinceStartup - t0:0.0}s] {r.text}"); foreach (var (t, i) in r.you) said.AppendLine($"        {i}: {t}"); }
                    if (!Mind.It.Open(p, Tour.me, Part, x => { r = x; back = true; })) { said.AppendLine("no opening: " + p.act + ", " + Talks.At(p) + " of " + (Talks.Of(p)?.Count ?? 0) + ", as " + Talks.Voice(p)); r = new Reply(); back = true; } while (!back) yield return null; if (r != null) { if (!string.IsNullOrEmpty(r.text)) { Tell(); before.Add("them: " + r.text); } } else r = new Reply();
                    for (int k = 1; k < n && !r.ends; k++) { var give = DS.Words.Offers(Tour.world, Tour.me, p, new HashSet<Intent>(), r.you.Count > 0 ? r : null); if (r.you.Count > 0) give.RemoveAt(give.Count - 1); var mine = give[UnityEngine.Random.Range(0, give.Count)]; said.AppendLine("  > " + mine.text); before.Add("me: " + mine.text); back = false; first = 0; t0 = Time.realtimeSinceStartup; Mind.It.Talk(p, Tour.me, before, mine.text, mine.intent, Part, x => { r = x; back = true; }); while (!back) yield return null; Tell(); before.Add("them: " + r.text); }
                    Mind.It.Stop(); for (float t = 0; t < 12; t += Time.unscaledDeltaTime) yield return null; said.AppendLine("  " + (Mind.It as Living)?.log);
                }
                break;
                case "between": { var q = a.Split(' '); bool back = false; float t0 = Time.realtimeSinceStartup; Mind.It.Overhear(Tour.world.people[q[0]], Tour.world.people[q[1]], new Chat { kind = q.Length > 2 ? q[2] : "small", tone = .5f, about = "" }, l => { back = true; if (l != null) for (int i = 0; i < l.Length; i++) if (l[i] != "") said.AppendLine("  " + Tour.world.people[q[i % 2]].Short + ": " + l[i]); }); while (!back && Time.realtimeSinceStartup - t0 < 20) yield return null; said.AppendLine("  " + (Time.realtimeSinceStartup - t0).ToString("0.0") + " s, " + (Mind.It as Living)?.log); for (float t = 0; t < 9; t += Time.unscaledDeltaTime) yield return null; } break;
                case "wav":      // wav new|old|id|feel|fr or en|file|words: one line as a sound file, with the new voice or the old one
                {
                    var q = a.Split('|'); var keep = Voices.better; Voices.Forget(); if (q[0] == "old") Voices.better = null; bool fr0 = Say.french; Say.french = q[3] == "fr"; var p = Tour.world.people[q[1]]; Voices.Prepare(p, q[5], q[2]); Utter u = null; bool back = false; float t0 = Time.realtimeSinceStartup, t1 = 0; Voices.Say(p, q[5], x => { u = x; back = true; t1 = Time.realtimeSinceStartup - t0; }); while (!back) yield return null; while (u != null && !u.done) yield return null; Say.french = fr0; Voices.better = keep;
                    if (u == null) { said.AppendLine("nothing: " + Voices.state); break; } var d = new float[u.filled]; u.clip.GetData(d, 0); using (var o = new System.IO.BinaryWriter(System.IO.File.Create(q[4]))) { o.Write("RIFF".ToCharArray()); o.Write(36 + d.Length * 2); o.Write("WAVEfmt ".ToCharArray()); o.Write(16); o.Write((short)1); o.Write((short)1); o.Write(u.rate); o.Write(u.rate * 2); o.Write((short)2); o.Write((short)16); o.Write("data".ToCharArray()); o.Write(d.Length * 2); foreach (var x in d) o.Write((short)(Mathf.Clamp(x, -1, 1) * 32000)); }
                    said.AppendLine($"{q[0]} {q[1]} {q[2]}: first sound after {t1:0.00} s, all after {Time.realtimeSinceStartup - t0:0.00} s, {u.filled / (float)u.rate:0.00} s of speech"); break;
                }
                case "french": Say.french = a != "off"; said.AppendLine("french " + Say.french); break;
                case "tell":      // tell <id> <words>: something typed, and what comes back
                {
                    var q = a.Split(new[] { ' ' }, 2); var p = Tour.world.people.TryGetValue(q[0], out var p0) ? p0 : Pocket.Voice(q[0]); Reply r = null; float t0 = Time.realtimeSinceStartup, first = 0; Mind.It.Talk(p, Tour.me, new List<string>(), q[1], null, x => { if (first == 0) first = Time.realtimeSinceStartup - t0; }, x => r = x); while (r == null && Time.realtimeSinceStartup - t0 < 40) yield return null;
                    said.AppendLine($"  > {q[1]}\n  {p.Short}: " + (r == null ? "nothing" : $"({r.feel}, {r.face}{(r.ends ? ", ends" : "")}, heard {r.heard}) [{first:0.0}s/{Time.realtimeSinceStartup - t0:0.0}s] {r.text}") + "   | " + (Mind.It as Living)?.log); break;
                }
                case "manners": DS.Cast.Human.polite = a != "old"; DS.Cast.Human.Count(); said.AppendLine(a); break;      // manners old|new: how they make way, counted from now on
                case "bumps": said.AppendLine(DS.Cast.Human.Counted); break;
                case "mind": said.AppendLine(Host.State + " | " + Recorded.log + " | " + (Mind.It as Living)?.log); break;
                case "mute": said.AppendLine(Recorded.found + " of " + Recorded.asked + " lines were heard; not: " + Recorded.mute); break;
                case "job": Jobs.All[a]().Begin(q => said.AppendLine("job " + a + " " + q)); break;
                case "speed": Tour.speed = float.Parse(a, System.Globalization.CultureInfo.InvariantCulture); break;
                case "where": { var w = Tour.world; said.AppendLine(w == null ? "no tour" : w.Clock + " day " + Tour.road.Day + ", " + Tour.me.place + " " + Tour.me.act + ", at " + Pilot.It.transform.position.ToString("0.0") + " facing " + Mathf.Repeat(Pilot.It.yaw, 360).ToString("0") + ", story " + (Tour.road.story.now?.sit.id ?? "-") + ", bodies " + Lives.It.bodies.Values.Count(b => b.isActiveAndEnabled) + ", in " + Sites.Id + " " + Tour.road.Stop.city + (Tour.road.Moving ? " (on the road)" : "") + ", prompt " + (Hands.prompt ?? "-") + ", duty " + (Hands.duty ?? "-") + ", mind " + (Host.Minds ? "on" : "off")); } break;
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
        // Five weeks without the game: somebody of this trade who goes where the sheet says most of the time, works more or less well, and answers anything.
        static string Weeks(Role role, int seed)
        {
            var me = new Person { id = "me", name = "Alex Moreau", from = "Paris", age = 32, role = role, speaks = new[] { "fr", "en" }, manner = "", home = new Home { city = "Paris", partner = "Lou", partnerMood = .5f, money = .4f } }; var r = Road.Start(seed, me, "Cendre Froide", new Love()); var w = r.w; var g = new System.Random(seed); var had = new Dictionary<string, int>(); int misses = 0, finished = 0; string end = "-"; float q0 = 0; int shows = 0;
            r.story.auto = m => { had[m.sit.id] = had.TryGetValue(m.sit.id, out int k) ? k + 1 : 1; return g.Next(m.choices.Count); }; r.Finished += h => end = h + " day " + r.Day; int until = 0, wake = Craft.Wake(role) < 0 ? 640 : Craft.Wake(role); me.act = "sleep"; me.place = "bus_bunks"; string bad = null;
            for (int i = 0; i < 40 * 1440 && end == "-"; i++)
            {
                try { r.Step(); } catch (System.Exception e) { bad = e.ToString(); break; } int mm = w.Minute; if (!me.here) continue; bool sleep = role == Role.Driver ? mm > 440 && mm < wake : mm > 1530 || mm < wake; foreach (var n in new[] { Need.Food, Need.Water, Need.Toilet, Need.Wash }) me[n] = Mathf.Min(me[n], .7f); foreach (var c in r.phone.chains.Values) if (c.node != null && g.Next(60) == 0) { var an = r.phone.Answers(c.id); if (an.Count > 0) r.phone.Reply(c.id, g.Next(an.Count)); }
                if (w.places[me.place] == null) me.place = w.places["bus_bunks"] != null ? "bus_bunks" : w.places.all.Keys.First(); if (sleep) { if (w.places["bus_bunks"] != null) me.place = "bus_bunks"; me.act = "sleep"; me.until = w.t + 1; continue; } if (me.act == "sleep") me.act = "idle"; var d = Craft.Now(w, me, 0); if (d != null && !r.watch.Did(d.id) && mm == d.Start + 3 && w.places[d.place] != null && g.Next(10) > 0) { me.place = d.place; until = i + Mathf.Min(50, d.dur); } if (d != null && me.place == d.place && !r.watch.Did(d.id) && mm >= Mathf.Min(d.Start + 25, d.End - 1)) { r.watch.Finish(r, d, .3f + (float)g.NextDouble() * .7f); finished++; }
                if (i >= until) { until = i + g.Next(6, 40); var open = w.places.all.Values.Where(p => p.zone == "bus" || p.zone == "street" || w.houseOpen || p.zone == "home" || p.zone == "hotel").Select(p => p.id).ToList(); me.place = open[g.Next(open.Count)]; } if (mm == 1500) { misses += r.watch.missed.Count; if (r.Stop.good > 0) { q0 += r.Stop.good; shows++; } }
            }
            return role + ": " + end + ", " + r.Day + " days, shows " + shows + " mean " + (q0 / Mathf.Max(1, shows)).ToString("0.00") + ", work done " + finished + " missed " + misses + ", kitty " + Mathf.Round(r.kitty) + ", " + had.Values.Sum() + " scenes of " + had.Count + ", own: " + string.Join(" ", had.Keys.Where(k => Story.All[k].of != null)) + ", messages " + string.Join(" ", r.phone.sent.Keys.Where(k => DS.Sim.Phone.Nodes.TryGetValue(k, out var n) && (n.of != null || n.crew))) + ", crew likes " + w.people.Values.Where(p => p.party == Party.Crew && p != me).Select(p => p.To("me").like).DefaultIfEmpty(0).Average().ToString("0.00") + " respects " + w.people.Values.Where(p => p.party == Party.Crew && p != me).Select(p => p.To("me").respect).DefaultIfEmpty(0).Average().ToString("0.00") + " band " + w.people.Values.Where(p => p.party == Party.Band && p != me).Select(p => p.To("me").respect).DefaultIfEmpty(0).Average().ToString("0.00") + (bad != null ? "\nBROKE " + bad.Substring(0, Mathf.Min(900, bad.Length)) : "");
        }
        static UnityEngine.InputSystem.Keyboard board;
        System.Collections.IEnumerator Strike(string names, float s)
        {
            var set = UnityEngine.InputSystem.InputSystem.settings; set.backgroundBehavior = UnityEngine.InputSystem.InputSettings.BackgroundBehavior.IgnoreFocus;
#if UNITY_EDITOR
            set.editorInputBehaviorInPlayMode = UnityEngine.InputSystem.InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
#endif
            if (board == null) { board = UnityEngine.InputSystem.InputSystem.AddDevice<UnityEngine.InputSystem.Keyboard>("bench"); board.MakeCurrent(); } var k = names.Split(',').Select(n => (UnityEngine.InputSystem.Key)System.Enum.Parse(typeof(UnityEngine.InputSystem.Key), n.Length == 1 && char.IsDigit(n[0]) ? "Digit" + n : n, true)).ToArray();
            UnityEngine.InputSystem.InputSystem.QueueStateEvent(board, new UnityEngine.InputSystem.LowLevel.KeyboardState(k)); yield return new WaitForSeconds(s); yield return null; UnityEngine.InputSystem.InputSystem.QueueStateEvent(board, new UnityEngine.InputSystem.LowLevel.KeyboardState()); yield return null; yield return null;
        }
        void Read()
        {
            foreach (var t in FindObjectsByType<TMP_Text>(FindObjectsSortMode.None).Where(t => t.isActiveAndEnabled && t.text.Trim() != "" && t.canvas != null && t.canvas.isActiveAndEnabled && !t.GetComponentsInParent<CanvasGroup>().Any(g => g.alpha < .05f)).OrderBy(t => -t.transform.position.y).ThenBy(t => t.transform.position.x)) said.AppendLine("  " + t.text.Replace("\n", " / ")); int i = 0;
            said.AppendLine("buttons: " + string.Join(" | ", Taps().Select(t => i++ + " " + Words(t))));
        }
    }
}
