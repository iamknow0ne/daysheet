using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using System.Threading;
using DS.Brain;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Speech for the people, made on the processor while the picture and the minds share the graphics chip. One thread, one line at a time.
    // Say gives null when there is no voice: subtitles carry on alone.
    // A line as sound. It can be played while its end is still being made.
    public sealed class Utter
    {
        public AudioClip clip; public int filled, rate; public bool done; public float guess, used; public float Seconds => done ? filled / (float)rate : Mathf.Max(guess, filled / (float)rate + .3f);
        public void Add(float[] f) { if (clip == null || f.Length == 0) return; int n = Mathf.Min(f.Length, clip.samples - filled); if (n <= 0) return; if (n < f.Length) Array.Resize(ref f, n); clip.SetData(f, filled); filled += n; }
    }

    public static class Voices
    {
        public static Ming better; public static bool on = true, Ready; public static int steps = 5, threads = 2; public static string state = "not loaded", folder; public static float lastMs, lastSeconds;
        sealed class Order { public string key, words, lang, who, feel; public Tone tone; public float slow; public bool wanted; public readonly List<Action<Utter>> got = new List<Action<Utter>>(); public Utter u; public bool told; }
        static readonly List<Order> orders = new List<Order>(); static readonly AutoResetEvent bell = new AutoResetEvent(false); static Thread thread; static volatile bool stop; static readonly Dictionary<string, Utter> clips = new Dictionary<string, Utter>(); static Order now; static MainThread main;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { End(); clips.Clear(); on = true; Ready = false; state = "not loaded"; }

        // Starts loading in the background. Safe to call when the files are missing.
        public static void Begin(MainThread m)
        {
            main = m; if (thread != null || !on) return; folder = folder ?? Path.Combine(Application.streamingAssetsPath, "Mind/voice"); if (!File.Exists(folder + "/vector_estimator.onnx")) { state = "no voice files"; return; }
            stop = false; state = "loading"; var dir = folder; int n = threads; thread = new Thread(() => Work(dir, n)) { IsBackground = true, Name = "voices", Priority = System.Threading.ThreadPriority.Normal }; thread.Start();
        }
        public static void End() { stop = true; bell.Set(); var t = thread; thread = null; t?.Join(3000); lock (orders) orders.Clear(); Ready = false; }

        static void Work(string dir, int n)
        {
            Larynx l; try { l = new Larynx(dir, n); } catch (Exception e) { state = "failed: " + e.Message; Fail(); return; }
            state = "ready"; Ready = true;
            using (l) while (!stop)
            {
                Order o = null; lock (orders) if (orders.Count > 0) { o = orders.FirstOrDefault(x => x.wanted) ?? orders[0]; orders.Remove(o); } if (o == null) { bell.WaitOne(500); continue; }
                var w = System.Diagnostics.Stopwatch.StartNew(); var m = better; int made = 0; now = o;
                if (m != null && m.Up) { bool first = true; made = m.Speak(o.who, Plainly(o.words, o.lang), o.lang, o.feel, (f, rate) => { if (first) { first = false; lastMs = w.ElapsedMilliseconds; } main.Post(() => Piece(o, f, rate)); }); if (made > 0 && !m.cut) { lastSeconds = made / 44100f; main.Post(() => Piece(o, null, 0)); } }
                bool cut = m != null && made > 0 && m.cut; if (cut) made = 0;      // it broke off: whoever has not begun to speak says it with the small voice
                float[] samples = null; for (int go = 0; go < 2 && made == 0 && samples == null; go++)      // when the Mac is out of memory a run can fail once and work the next time
                    try { samples = l.Speak(Aloud(o.words, o.lang), o.lang, o.tone, steps, o.slow); int rate = l.Rate(o.tone); lastMs = w.ElapsedMilliseconds; lastSeconds = samples.Length / (float)rate; state = "ready"; var x = samples; main.Post(() => { if (cut) { if (o.told) { if (o.u != null) o.u.done = true; return; } o.u = null; clips.Remove(o.key); } Piece(o, x, rate); Piece(o, null, 0); }); } catch (Exception e) { state = "error: " + e.Message; }
                if (made == 0 && samples == null) main.Post(() => Piece(o, null, 0)); lock (orders) now = null;
            }
        }
        // A piece has arrived; null: that was all. Whoever waits for the line hears of it as soon as it can be played without running dry.
        static bool Enough(Utter u) { float have = u.filled / (float)u.rate, v = Mathf.Clamp(Ming.speed, .15f, 9); return have > .34f && have > (u.guess - have) * (1 / v - 1) + .1f; }
        static void Piece(Order o, float[] f, int rate)
        {
            if (f != null) { if (o.u == null) { float guess = .35f + o.words.Length * .062f; o.u = new Utter { rate = rate, guess = guess, clip = AudioClip.Create("voice", Mathf.Max(f.Length, (int)(rate * (3 + o.words.Length * .13f))), 1, rate, false), used = Now }; clips[o.key] = o.u; Tidy(); } o.u.Add(f); }
            else if (o.u != null) o.u.done = true; if (!o.told && (f == null || Enough(o.u))) { o.told = true; foreach (var g in o.got) g(o.u); }
        }
        static void Fail() { List<Order> l; lock (orders) { l = orders.ToList(); orders.Clear(); } main.Post(() => { foreach (var o in l) foreach (var g in o.got) g(null); }); }

        static float Now => Time.realtimeSinceStartup;
        static void Tidy() { while (clips.Count > 24) { var k = clips.OrderBy(x => x.Value.used).First(); if (Now - k.Value.used < 30) return; if (Application.isPlaying) UnityEngine.Object.Destroy(k.Value.clip); else UnityEngine.Object.DestroyImmediate(k.Value.clip); clips.Remove(k.Key); } }

        public static void Forget() => clips.Clear();
        public static void Say(Person p, string words, Action<Utter> got) => Order_(p, words, got, true);
        // The line will be needed in a moment: start now.
        public static void Prepare(Person p, string words, string feel) { if (Res.browser) Mind.voiced = Level.voices > .01f && Recorded.Has(p, words); if (p != null) feels[p.id + "|" + words] = feel; if (feels.Count > 400) feels.Clear(); Order_(p, words, null, false); }
        static readonly Dictionary<string, string> feels = new Dictionary<string, string>(); static string Feel(Person p, string words) => feels.TryGetValue(p.id + "|" + words, out var f) ? f : "calm";

        static void Order_(Person p, string words, Action<Utter> got, bool wanted)
        {
            if (Res.browser) { Recorded.Get(p, words, got); return; } if (!on || thread == null || p == null || string.IsNullOrEmpty(words) || !words.Any(char.IsLetter)) { got?.Invoke(null); return; } string lang = DS.Say.french ? "fr" : "en", feel = Feel(p, words); var (rush, lift) = Mouth(feel); float slow = Mathf.Round(Slow(p) * rush * 50) / 50; string key = p.id + "|" + lang + "|" + slow.ToString("0.00") + "|" + words;
            if (clips.TryGetValue(key, out var c) && c.clip != null) { c.used = Now; if (c.done || Enough(c)) { got?.Invoke(c); return; } }
            lock (orders)
            {
                var o = orders.FirstOrDefault(x => x.key == key) ?? (now != null && now.key == key && !now.told ? now : null); if (o == null) { if (!wanted && orders.Count > 6) return; o = new Order { key = key, words = words, lang = lang, tone = Lift(Of(p), lift), slow = slow, who = Sample(p), feel = feel }; orders.Add(o); } if (wanted) o.wanted = true; if (got != null) o.got.Add(got);
            }
            bell.Set();
        }
        // What a feeling does to a mouth: how long it takes over the words, and how high it goes. (throat: smaller is higher)
        static (float slow, float throat) Mouth(string feel) => feel switch { "excited" => (.88f, .955f), "amused" => (.96f, .98f), "angry" => (.92f, .985f), "annoyed" => (.97f, 1.01f), "sad" => (1.12f, 1.02f), "tired" => (1.14f, 1.03f), "worried" => (.98f, .985f), "shy" => (1.05f, .985f), "whisper" => (1.1f, 1.01f), "surprised" => (.95f, .96f), "warm" => (1.05f, 1.01f), "proud" => (1.03f, 1f), _ => (1, 1) };
        // For the recordings of the browser version: one line, taking its time.
        public static float[] Record(Larynx l, Person p, string words, string lang, string feel, int steps, out int rate) { var (rush, lift) = Mouth(feel); var t = Lift(Of(p), lift); rate = l.Rate(t); return l.Speak(Aloud(words, lang), lang, t, steps, rush); }
        static Tone Lift(Tone t, float k) => k == 1 ? t : new Tone { a = t.a, b = t.b, mix = t.mix, throat = t.throat * k, pace = t.pace };
        public static float Loud(Person p, string words) => Feel(p, words) switch { "whisper" => .5f, "shy" => .8f, "sad" => .82f, "tired" => .85f, "excited" => 1.15f, "angry" => 1.2f, _ => 1 };
        // Whose sample the better voice speaks after: their own, or one that suits their age and is always the same.
        static string Sample(Person p) { if (better == null || better.Knows(p.id)) return p.id; int n = Math.Abs(p.id.Aggregate(7, (h, c) => h * 31 + c) + p.look.seed); int[] fit = p.age < 27 ? new[] { 3, 3, 5 } : p.age > 47 ? new[] { 2, 2, 4 } : new[] { 1, 4, 5 }; return (p.look.woman ? "_f" : "_m") + fit[n % fit.Length]; }
        static string Plainly(string s, string lang) { loans = false; try { return Aloud(s.Replace("—", ", ").Replace("…", "..."), lang); } finally { loans = true; } } [ThreadStatic] static bool noLoans; static bool loans { set => noLoans = !value; }
        static float Slow(Person p) => Mathf.Round((1 + (p[Need.Sleep] > .7f ? .07f : 0) + (p.mood < .3f ? .06f : 0) + (p.body.drunk > .45f ? .08f : 0) - (p.body.rush > .4f ? .05f : 0)) * 20) / 20;

        // ---- Who sounds like what. Mixed by hand for the people we know, by seed for everybody else.
        static Tone T(string a, string b, float mix, float throat, float pace) => new Tone { a = a, b = b, mix = mix, throat = throat, pace = pace };
        static readonly Dictionary<string, Tone> cast = new Dictionary<string, Tone> {
            ["theo"] = T("M4", "M1", .25f, 1.00f, .95f), ["malik"] = T("M1", "M3", .3f, .98f, 1.12f), ["sacha"] = T("F2", "F4", .35f, 1.02f, .97f), ["ruben"] = T("M3", "M1", .4f, 1.05f, 1.06f), ["kevin"] = T("M2", "M5", .35f, 1.03f, .97f),
            ["nadia"] = T("F3", "F1", .3f, 1.03f, 1.12f), ["gareth"] = T("M5", "M2", .3f, 1.08f, .90f), ["ilse"] = T("F4", "F2", .2f, 1.00f, .95f), ["tomasz"] = T("M2", "M4", .5f, 1.06f, .93f), ["dylan"] = T("M1", "M4", .2f, .96f, 1.16f), ["clea"] = T("F1", "F5", .4f, .96f, 1.12f), ["horst"] = T("M5", "M3", .2f, 1.09f, .84f),
            ["ffion"] = T("F5", "F2", .3f, .98f, 1.05f), ["callum"] = T("M4", "M3", .35f, .97f, .96f), ["priya"] = T("F1", "F3", .35f, 1.00f, 1.08f), ["reece"] = T("M3", "M5", .45f, 1.04f, .92f),
            ["bastien"] = T("M2", "M3", .3f, 1.04f, 1.00f), ["ines"] = T("F5", "F1", .35f, 1.00f, 1.14f), ["momo"] = T("M3", "M2", .3f, 1.06f, 1.00f), ["lucile"] = T("F2", "F5", .45f, 1.00f, 1.05f), ["yanis"] = T("M1", "M2", .25f, .96f, 1.04f), ["franck"] = T("M5", "M4", .25f, 1.07f, .94f), ["fatou"] = T("F3", "F4", .4f, 1.06f, .96f), ["enzo"] = T("M4", "M1", .5f, .94f, 1.12f), ["solene"] = T("F4", "F1", .4f, 1.02f, .96f), ["moussa"] = T("M3", "M5", .7f, 1.10f, .90f), ["diane"] = T("F2", "F3", .5f, 1.01f, .94f), ["arthur"] = T("M1", "M4", .6f, .95f, 1.14f), ["lena"] = T("F1", "F2", .5f, .97f, 1.00f) };
        public static Tone Of(Person p)
        {
            if (cast.TryGetValue(p.id, out var t)) return t; var r = new System.Random(p.look.seed * 7 + p.id.Aggregate(17, (h, c) => h * 31 + c)); string s = p.look.woman ? "F" : "M"; int a = r.Next(1, 6), b = r.Next(1, 6); float R(float x, float y) => x + (float)r.NextDouble() * (y - x);
            return T(s + a, s + b, R(0, .5f), Mathf.Clamp(R(.96f, 1.05f) + (p.look.height - (p.look.woman ? 1.68f : 1.79f)) * .25f + (p.age > 50 ? .02f : 0), .92f, 1.11f), R(.92f, 1.1f));
        }

        // ---- Times and numbers as people say them.
        static readonly string[] En = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".Split(' '), En10 = "- - twenty thirty forty fifty sixty seventy eighty ninety".Split(' ');
        static readonly string[] Fr = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf".Split(' '), Fr10 = "- - vingt trente quarante cinquante soixante".Split(' ');
        public static string Number(int n, bool fr)
        {
            if (n < 0 || n > 9999) return n.ToString(); if (n >= 1000) return (n / 1000 == 1 && fr ? "mille" : Number(n / 1000, fr) + (fr ? " mille" : " thousand")) + (n % 1000 > 0 ? " " + Number(n % 1000, fr) : "");
            if (n >= 100) return (fr ? (n / 100 == 1 ? "cent" : Fr[n / 100] + " cent") : En[n / 100] + " hundred") + (n % 100 > 0 ? (fr ? " " : " and ") + Number(n % 100, fr) : ""); if (n < 20) return fr ? Fr[n] : En[n];
            if (!fr) return En10[n / 10] + (n % 10 > 0 ? "-" + En[n % 10] : ""); if (n >= 80) return n == 80 ? "quatre-vingts" : "quatre-vingt-" + Fr[n - 80]; if (n >= 70) return n == 71 ? "soixante et onze" : "soixante-" + Fr[n - 60]; return Fr10[n / 10] + (n % 10 == 0 ? "" : n % 10 == 1 ? " et un" : "-" + Fr[n % 10]);
        }
        // English words of the trade, spelt the way a French crew says them; the voice would read them as French.
        static readonly (Regex, string)[] Loan = new[] { ("load-in", "lôde-ine"), ("load-out", "lôde-aoute"), ("line check", "laïne tchèque"), ("merch", "meurtche"), ("hoodies?", "oudi"), ("backline", "bak-laïne"), ("rider", "raïdeur"), ("mate", "mèïte"), ("day off", "dé-off"), ("backstage", "bak-stèdje"), ("runner", "reuneur"), ("tote bag", "tôte bague"), ("ears", "irse"), ("patch", "patche"), ("setlist", "sète-liste"), ("speed", "spide"), ("strobe", "strobe"), ("yeah", "yé"), ("jaysus", "djaysusse"), ("catering", "kétering"), ("pedalboard", "pédale-borde") }.Select(x => (new Regex(@"\b" + x.Item1 + @"\b", RegexOptions.IgnoreCase | RegexOptions.Compiled), x.Item2)).ToArray();
        static readonly Regex Hour = new Regex(@"\b(\d{1,2})\s?[:h]\s?(\d{2})?\b(?!\d)", RegexOptions.Compiled), Digits = new Regex(@"\d+", RegexOptions.Compiled);
        public static string Aloud(string s, string lang)
        {
            bool fr = lang == "fr"; if (fr && !noLoans) foreach (var (w, how) in Loan) s = w.Replace(s, how); s = Hour.Replace(s, m => { int h = int.Parse(m.Groups[1].Value), min = m.Groups[2].Success ? int.Parse(m.Groups[2].Value) : 0; if (h > 24 || min > 59) return m.Value; if (fr) return (h == 0 ? "minuit" : h == 1 || h == 21 ? (h == 1 ? "une" : "vingt et une") + " heure" + (h == 1 ? "" : "s") : Number(h, true) + " heures") + (min > 0 ? " " + Number(min, true) : ""); if (h % 24 == 0) return "midnight" + (min > 0 ? " " + Number(min, false) : ""); return Number((h + 11) % 12 + 1, false) + (min == 0 ? "" : min < 10 ? " oh " + Number(min, false) : " " + Number(min, false)); });
            return Digits.Replace(s, m => m.Value.Length < 5 ? Number(int.Parse(m.Value), fr) : m.Value);
        }
    }

    // Everything that is said out loud in the world gets its voice here, at the speaker's head, and the mouth follows the sound.
    public class VoiceBox : MonoBehaviour
    {
        readonly Dictionary<string, (Actor body, AudioSource ear)> heads = new Dictionary<string, (Actor, AudioSource)>(); public static float volume = 1;
        void OnEnable() { Ev.Said += Said; Living.Written += Voices.Prepare; Mind.Hush += Hush; } void OnDisable() { Ev.Said -= Said; Living.Written -= Voices.Prepare; Mind.Hush -= Hush; }
        sealed class Line { public Person p; public string words; public Utter u; public bool back; public float asked, patience; }
        sealed class Mouth { public readonly List<Line> lines = new List<Line>(); public bool busy, hush; public AudioSource ear; }
        readonly Dictionary<string, Mouth> mouths = new Dictionary<string, Mouth>();
        void Said(Person p, string words, float seconds)
        {
            Mind.voiced = Res.browser ? Level.voices > .01f && Recorded.Has(p, words) : Voices.on && Voices.Ready; if (Res.browser && p != null && !p.isPlayer) { Recorded.asked++; if (Mind.voiced) Recorded.found++; else Recorded.mute = p.Short + ": " + words + " / " + (Recorded.mute.Length > 1500 ? Recorded.mute.Substring(0, 1500) : Recorded.mute); } if (p == null || p.isPlayer || !Mind.voiced) return; if (!mouths.TryGetValue(p.id, out var m)) mouths[p.id] = m = new Mouth(); if (m.lines.Count > 5) return;
            var l = new Line { p = p, words = words, asked = Time.time, patience = Mathf.Max(Voices.better != null || Res.browser ? 6 : 1.6f, seconds * .7f) }; m.lines.Add(l); Voices.Say(p, words, u => { l.u = u; l.back = true; }); if (!m.busy) StartCoroutine(Speak(m));
        }
        void Hush(Person p) { if (p != null && mouths.TryGetValue(p.id, out var m) && m.busy) { m.lines.Clear(); m.hush = true; } }
        // One line after the other, and not over the words of whoever stands next to them.
        System.Collections.IEnumerator Speak(Mouth m)
        {
            m.busy = true; while (m.lines.Count > 0)
            {
                var l = m.lines[0]; m.hush = false; while (!l.back && Time.time - l.asked < l.patience && !m.hush) yield return null; if (m.lines.Count == 0 || m.hush) continue; m.lines.RemoveAt(0); if (l.u == null || l.u.clip == null) continue; var (body, ear) = Head(l.p); if (ear == null) continue;
                for (float t = 0; t < 4 && !m.hush && mouths.Values.Any(o => o != m && o.ear != null && o.ear.isPlaying && Vector3.Distance(o.ear.transform.position, ear.transform.position) < 3); t += Time.deltaTime) yield return null; if (m.hush) continue;
                float loud = Voices.Loud(l.p, l.words) * Level.voices * volume * (l.p.role == Role.Vocals && l.p.body.voice < .6f ? .55f : 1); var u = l.u; Recorded.log += $" | {l.p.Short} {loud:0.00}, {Vector3.Distance(ear.transform.position, Camera.main != null ? Camera.main.transform.position : Vector3.zero):0.0} m"; if (Recorded.log.Length > 400) Recorded.log = ""; ear.Stop(); ear.clip = u.clip; if (ear != line) { bool with = Mind.With == l.p; ear.spatialBlend = with ? .55f : 1; ear.minDistance = with ? 2.4f : 1.1f; } ear.volume = loud; ear.time = 0; ear.Play(); m.ear = ear; body?.Speak(u.Seconds, ear); Mind.Began?.Invoke(l.p); bool told = u.done, held = false; float end = Time.time + 40, began = Time.time;
                while (ear != null && Time.time < end)
                {
                    int at = ear.timeSamples; if (u.done && !told) { told = true; body?.Speak(Mathf.Max(.05f, (u.filled - at) / (float)u.rate), ear); } if (held) { if (u.done || u.filled - at > u.rate * .4f) { held = false; ear.UnPause(); } } else if (!u.done && u.filled - at < u.rate * .05f) { held = true; ear.Pause(); }
                    if (!held && (at >= u.filled - u.rate / 90 || !ear.isPlaying && Time.time - began > (Res.browser ? u.Seconds + .3f : .3f))) break;      /* a browser says so before it has begun */ if (m.hush) { for (float t = 1; t > 0 && ear != null; t -= Time.deltaTime / .14f) { ear.volume = loud * t; yield return null; } break; } yield return null;
                }
                if (ear != null) ear.Stop(); if (m.hush) body?.Speak(0, null); m.ear = null; for (float t = 0; t < .1f; t += Time.deltaTime) yield return null;
            }
            m.busy = false;
        }
        // At the other end of a telephone: small, close and a little torn.
        AudioSource line; AudioSource Line_() { if (line != null) return line; var g = new GameObject("telephone"); g.transform.SetParent(transform, false); line = g.AddComponent<AudioSource>(); line.playOnAwake = false; line.spatialBlend = 0; line.panStereo = .25f; line.priority = 20; g.AddComponent<AudioHighPassFilter>().cutoffFrequency = 380; g.AddComponent<AudioLowPassFilter>().cutoffFrequency = 3300; var d = g.AddComponent<AudioDistortionFilter>(); d.distortionLevel = .12f; return line; }
        (Actor, AudioSource) Head(Person p)
        {
            if (Mind.OnPhone == p) return (null, Line_()); if (heads.TryGetValue(p.id, out var h) && h.body != null && h.ear != null) return h; var a = FindObjectsByType<Actor>(FindObjectsInactive.Exclude, FindObjectsSortMode.None).FirstOrDefault(x => x.who == p); if (a == null) return (null, null);
            var g = new GameObject("voice"); g.transform.SetParent(a.head != null ? a.head : a.transform, false); var s = g.AddComponent<AudioSource>(); s.playOnAwake = false; s.spatialBlend = 1; s.minDistance = 1.1f; s.maxDistance = 22; s.dopplerLevel = 0; s.priority = 40; heads[p.id] = (a, s); return (a, s);
        }
    }
}
