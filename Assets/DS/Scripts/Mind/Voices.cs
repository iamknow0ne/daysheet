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
    public static class Voices
    {
        public static bool on = true, Ready; public static int steps = 5, threads = 2; public static string state = "not loaded", folder; public static float lastMs, lastSeconds;
        sealed class Order { public string key, words, lang; public Tone tone; public float slow; public bool wanted; public readonly List<Action<AudioClip>> got = new List<Action<AudioClip>>(); public float[] samples; public int rate; }
        static readonly List<Order> orders = new List<Order>(); static readonly AutoResetEvent bell = new AutoResetEvent(false); static Thread thread; static volatile bool stop; static readonly Dictionary<string, (AudioClip clip, float used)> clips = new Dictionary<string, (AudioClip, float)>(); static MainThread main;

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
                var w = System.Diagnostics.Stopwatch.StartNew(); for (int go = 0; go < 2 && o.samples == null; go++)      // when the Mac is out of memory a run can fail once and work the next time
                    try { o.samples = l.Speak(Aloud(o.words, o.lang), o.lang, o.tone, steps, o.slow); o.rate = l.Rate(o.tone); lastMs = w.ElapsedMilliseconds; lastSeconds = o.samples.Length / (float)o.rate; state = "ready"; } catch (Exception e) { state = "error: " + e.Message; }
                main.Post(() => Deliver(o));
            }
        }
        static void Fail() { List<Order> l; lock (orders) { l = orders.ToList(); orders.Clear(); } main.Post(() => { foreach (var o in l) foreach (var g in o.got) g(null); }); }

        static void Deliver(Order o)
        {
            AudioClip c = null; if (o.samples != null && o.samples.Length > 0) { c = AudioClip.Create("voice", o.samples.Length, 1, o.rate, false); c.SetData(o.samples, 0); clips[o.key] = (c, Now); Tidy(); } foreach (var g in o.got) g(c);
        }
        static float Now => Time.realtimeSinceStartup;
        static void Tidy() { while (clips.Count > 40) { var k = clips.OrderBy(x => x.Value.used).First(); if (Now - k.Value.used < 30) return; if (Application.isPlaying) UnityEngine.Object.Destroy(k.Value.clip); else UnityEngine.Object.DestroyImmediate(k.Value.clip); clips.Remove(k.Key); } }

        public static void Say(Person p, string words, Action<AudioClip> got) => Order_(p, words, got, true);
        // The line will be needed in a moment: start now.
        public static void Prepare(Person p, string words) => Order_(p, words, null, false);

        static void Order_(Person p, string words, Action<AudioClip> got, bool wanted)
        {
            if (!on || thread == null || p == null || string.IsNullOrEmpty(words) || !words.Any(char.IsLetter)) { got?.Invoke(null); return; } string lang = DS.Say.french ? "fr" : "en"; float slow = Slow(p); string key = p.id + "|" + lang + "|" + slow.ToString("0.00") + "|" + words;
            if (clips.TryGetValue(key, out var c) && c.clip != null) { clips[key] = (c.clip, Now); got?.Invoke(c.clip); return; }
            lock (orders)
            {
                var o = orders.FirstOrDefault(x => x.key == key); if (o == null) { if (!wanted && orders.Count > 6) return; o = new Order { key = key, words = words, lang = lang, tone = Of(p), slow = slow }; orders.Add(o); } if (wanted) o.wanted = true; if (got != null) o.got.Add(got);
            }
            bell.Set();
        }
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
            bool fr = lang == "fr"; if (fr) foreach (var (w, how) in Loan) s = w.Replace(s, how); s = Hour.Replace(s, m => { int h = int.Parse(m.Groups[1].Value), min = m.Groups[2].Success ? int.Parse(m.Groups[2].Value) : 0; if (h > 24 || min > 59) return m.Value; if (fr) return (h == 0 ? "minuit" : h == 1 || h == 21 ? (h == 1 ? "une" : "vingt et une") + " heure" + (h == 1 ? "" : "s") : Number(h, true) + " heures") + (min > 0 ? " " + Number(min, true) : ""); if (h % 24 == 0) return "midnight" + (min > 0 ? " " + Number(min, false) : ""); return Number((h + 11) % 12 + 1, false) + (min == 0 ? "" : min < 10 ? " oh " + Number(min, false) : " " + Number(min, false)); });
            return Digits.Replace(s, m => m.Value.Length < 5 ? Number(int.Parse(m.Value), fr) : m.Value);
        }
    }

    // Everything that is said out loud in the world gets its voice here, at the speaker's head, and the mouth follows the sound.
    public class VoiceBox : MonoBehaviour
    {
        readonly Dictionary<string, (Actor body, AudioSource ear)> heads = new Dictionary<string, (Actor, AudioSource)>(); public static float volume = 1;
        void OnEnable() { Ev.Said += Said; Living.Written += Voices.Prepare; } void OnDisable() { Ev.Said -= Said; Living.Written -= Voices.Prepare; }
        void Said(Person p, string words, float seconds)
        {
            if (p == null || p.isPlayer || !Voices.on || !Voices.Ready) return; float asked = Time.time;
            Voices.Say(p, words, c => { if (c == null || this == null || Time.time - asked > Mathf.Max(1.6f, seconds * .7f)) return; var (body, ear) = Head(p); if (ear == null) return; ear.Stop(); ear.clip = c; ear.volume = Level.voices * volume * (p.role == Role.Vocals && p.body.voice < .6f ? .55f : 1); ear.Play(); body.Speak(c.length, ear); });
        }
        (Actor, AudioSource) Head(Person p)
        {
            if (heads.TryGetValue(p.id, out var h) && h.body != null && h.ear != null) return h; var a = FindObjectsByType<Actor>(FindObjectsInactive.Exclude, FindObjectsSortMode.None).FirstOrDefault(x => x.who == p); if (a == null) return (null, null);
            var g = new GameObject("voice"); g.transform.SetParent(a.head != null ? a.head : a.transform, false); var s = g.AddComponent<AudioSource>(); s.playOnAwake = false; s.spatialBlend = 1; s.minDistance = 1.1f; s.maxDistance = 22; s.dopplerLevel = 0; s.priority = 40; heads[p.id] = (a, s); return (a, s);
        }
    }
}
