using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Brain;
using DS.Sim;
using UnityEngine;
using UnityEngine.Networking;

namespace DS
{
    // The long talks written by hand (Resources/Mind/talks.txt): what somebody has to tell when no model is thinking for them.
    public static class Talks
    {
        public sealed class Turn { public string feel, en, fr; public Intent i; public string Text => Say.french ? fr : en; }
        public sealed class Beat { public bool last; public Turn says; public readonly List<(Turn me, Turn them)> ways = new List<(Turn, Turn)>(); }
        static readonly Dictionary<string, List<Beat>> all = new Dictionary<string, List<Beat>>(); static readonly List<(string key, string role, char sex)> town = new List<(string, string, char)>(); public static Func<World> world = () => null;      // town: talks anybody of that trade can have, in any place, and the people one rings
        // Several files in a row. Somebody who has several talks tells them in that order.
        public static void Read(params string[] files)
        {
            all.Clear(); town.Clear(); List<Beat> now = null; Turn mine = null; foreach (var raw in string.Join("\n", files.Select(f => f ?? "")).Split('\n'))
            {
                var l = raw.Trim(); if (l == "" || l.StartsWith("//")) continue; if (l[0] == '#')
                {
                    if (now != null && now.Count > 0) now[now.Count - 1].last = true; var k = l.Substring(1).Trim(); char sex = ' '; if (k[0] == '*') { var q = k.Split(' '); k = q[0] + " " + q[1]; sex = q.Length > 2 ? q[2][0] : ' '; if (!all.ContainsKey(k)) town.Add((k, q[0].Substring(1), sex)); }
                    if (!all.TryGetValue(k, out now)) all[k] = now = new List<Beat>(); continue;
                }
                if (now == null) continue;
                int a = l.IndexOf('|'), b = l.IndexOf("||", StringComparison.Ordinal); if (a < 0 || b < 0) continue; var t = new Turn { feel = l.Substring(1, a - 1).Trim(), en = l.Substring(a + 1, b - a - 1).Trim(), fr = l.Substring(b + 2).Trim() };
                if (l[0] == '=') now.Add(new Beat { says = t }); else if (now.Count == 0) continue; else if (l[0] == '>') { if (Enum.TryParse(t.feel, out Intent i)) t.i = i; mine = t; } else if (l[0] == '<' && mine != null) { now[now.Count - 1].ways.Add((mine, t)); mine = null; }
            }
            foreach (var l in all.Values) if (l.Count > 0) l[l.Count - 1].last = true;
        }
        // Which talks are theirs. The people of the tour and of the first house have their own; somebody in another town gets one that fits their trade and that nobody else has told on this tour.
        static int Mark(string s) { uint h = 2166136261; foreach (char c in s) { h ^= c; h *= 16777619; } return (int)(h & 0x3fffffff) + 1; }
        static Person Me => world()?.Player; static int Now => world()?.t ?? 0;
        public static string As(Person p)
        {
            if (p == null || p.isPlayer) return null; if (all.ContainsKey(p.id)) return p.id; var me = Me; if (me == null) return null; string free = null; int mark = Mark(p.id), role = 0; string r = p.role.ToString(); char x = p.look.woman ? 'f' : 'm';
            foreach (var t in town) if (t.role == r && (t.sex == ' ' || t.sex == x)) { if (!me.last.TryGetValue("=who " + t.key, out int who)) { if (free == null || (mark >> role & 1) == 1) free = t.key; role++; } else if (who == mark) return t.key; } return free;
        }
        public static void Take(Person p) { var k = As(p); if (k != null && k[0] == '*' && Me != null) Me.last["=who " + k] = Mark(p.id); }
        public static List<Beat> Of(Person p) { var k = As(p); return k != null && all.TryGetValue(k, out var l) && l.Count > 0 ? l : null; }
        // Where they are: the number of the next beat. Who is interrupted goes on another time. After a talk there is a pause, after the last one it takes many days before they begin again.
        static Dictionary<string, int> Book(Person p, out string k) { k = As(p); if (k == null) return null; if (k[0] != '*') { k = ""; return p.last; } k = " " + k; return Me?.last; }
        static bool Again(int n, List<Beat> l, int since) => n >= l.Count && since > 10 * 1440;
        public static int At(Person p) { var b = Book(p, out var k); var l = Of(p); if (b == null || l == null || !b.TryGetValue("=told" + k, out int n)) return 0; return Again(n, l, Now - (b.TryGetValue("=when" + k, out int t) ? t : Now)) ? 0 : n; }
        public static void Set(Person p, int n) { Take(p); var b = Book(p, out var k); var l = Of(p); if (b == null || l == null) return; b["=told" + k] = n; if (n > 0 && l[n - 1].last) b["=when" + k] = Now; }
        public static bool Left(Person p)
        {
            var l = Of(p); if (l == null) return false; int n = At(p); if (n >= l.Count) return false; if (n == 0 || !l[n - 1].last) return true; var b = Book(p, out var k); return !b.TryGetValue("=when" + k, out int t) || Now - t >= (p.party == Party.Home ? 180 : 12) || Now < t;
        }
        // For the recordings: everybody who speaks, and everything they say.
        public static IEnumerable<(string who, char sex, Turn says)> Every() { foreach (var a in all) { char x = town.Where(t => t.key == a.Key).Select(t => t.sex).DefaultIfEmpty(' ').First(); foreach (var b in a.Value) { yield return (a.Key, x, b.says); foreach (var w in b.ways) yield return (a.Key, x, w.them); } } }
        // Under whose name a line was recorded.
        public static string Voice(Person p) { var k = As(p) ?? p?.id; return k != null && k[0] == '*' ? k + (p.look.woman ? "/f" : "/m") : k; }
    }

    // Lines that were spoken and recorded beforehand, with the same voices the Mac makes on the spot. A browser fetches each one when it is needed.
    public static class Recorded
    {
        public static string log = "", mute = ""; public static int asked, found;
        static HashSet<string> have; static readonly Dictionary<string, Utter> got = new Dictionary<string, Utter>(); static readonly Dictionary<string, List<Action<Utter>>> waiting = new Dictionary<string, List<Action<Utter>>>();
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { have = null; got.Clear(); waiting.Clear(); }
        public static string Name(string who, string lang, string words) { uint h = 2166136261; foreach (byte b in System.Text.Encoding.UTF8.GetBytes(lang + "|" + who + "|" + words)) { h ^= b; h *= 16777619; } return lang + "/" + h.ToString("x8"); }
        public static bool Has(Person p, string words) { if (have == null) have = new HashSet<string>((Host.File_("spoken") ?? "").Split('\n').Select(x => x.Trim()).Where(x => x != "")); return p != null && words != null && have.Contains(Name(Talks.Voice(p), Say.french ? "fr" : "en", words)); }
        public static void Get(Person p, string words, Action<Utter> then)
        {
            if (!Has(p, words) || Host.It == null) { then?.Invoke(null); return; } var k = Name(Talks.Voice(p), Say.french ? "fr" : "en", words); if (got.TryGetValue(k, out var u)) { u.used = Time.realtimeSinceStartup; then?.Invoke(u); return; }
            if (waiting.TryGetValue(k, out var l)) { if (then != null) l.Add(then); return; } waiting[k] = l = new List<Action<Utter>>(); if (then != null) l.Add(then); Host.It.StartCoroutine(Fetch(k));
        }
        static IEnumerator Fetch(string k)
        {
            var url = new Uri(new Uri(Application.absoluteURL), "voice/" + k + ".mp3").AbsoluteUri; using var r = UnityWebRequestMultimedia.GetAudioClip(url, AudioType.MPEG); r.timeout = 12; yield return r.SendWebRequest(); Utter u = null;
            if (r.result == UnityWebRequest.Result.Success) { var c = DownloadHandlerAudioClip.GetContent(r); for (float t = 0; c != null && (c.loadState != AudioDataLoadState.Loaded || c.samples == 0) && c.loadState != AudioDataLoadState.Failed && t < 4; t += Time.unscaledDeltaTime) yield return null; log = k + " " + (c == null ? "no clip" : c.loadState + " " + c.samples + " at " + c.frequency); if (c != null && c.samples > 0) u = new Utter { clip = c, filled = c.samples, rate = c.frequency, done = true, used = Time.realtimeSinceStartup }; }
            if (r.result != UnityWebRequest.Result.Success) log = k + " " + r.error; if (u != null) { got[k] = u; if (got.Count > 30) { var old = got.OrderBy(x => x.Value.used).First(); if (Time.realtimeSinceStartup - old.Value.used > 40) { UnityEngine.Object.Destroy(old.Value.clip); got.Remove(old.Key); } } } var l = waiting[k]; waiting.Remove(k); foreach (var a in l) a(u);
        }
    }
}
