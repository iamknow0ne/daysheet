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
        public sealed class Beat { public Turn says; public readonly List<(Turn me, Turn them)> ways = new List<(Turn, Turn)>(); }
        static readonly Dictionary<string, List<Beat>> all = new Dictionary<string, List<Beat>>();
        public static void Read(string file)
        {
            all.Clear(); List<Beat> now = null; Turn mine = null; foreach (var raw in (file ?? "").Split('\n'))
            {
                var l = raw.Trim(); if (l == "" || l.StartsWith("//")) continue; if (l[0] == '#') { all[l.Substring(1).Trim()] = now = new List<Beat>(); continue; } if (now == null) continue;
                int a = l.IndexOf('|'), b = l.IndexOf("||", StringComparison.Ordinal); if (a < 0 || b < 0) continue; var t = new Turn { feel = l.Substring(1, a - 1).Trim(), en = l.Substring(a + 1, b - a - 1).Trim(), fr = l.Substring(b + 2).Trim() };
                if (l[0] == '=') now.Add(new Beat { says = t }); else if (now.Count == 0) continue; else if (l[0] == '>') { if (Enum.TryParse(t.feel, out Intent i)) t.i = i; mine = t; } else if (l[0] == '<' && mine != null) { now[now.Count - 1].ways.Add((mine, t)); mine = null; }
            }
        }
        const string Key = "talk"; public static List<Beat> Of(Person p) => p != null && all.TryGetValue(p.id, out var l) && l.Count > 0 ? l : null;
        // Where they are in it: the number of the next beat. It is told once; who is interrupted goes on another time.
        public static int At(Person p) => p.last.TryGetValue(Key, out int n) ? n : 0; public static void Set(Person p, int n) => p.last[Key] = n;
        public static bool Left(Person p) { var l = Of(p); return l != null && At(p) < l.Count; }
    }

    // Lines that were spoken and recorded beforehand, with the same voices the Mac makes on the spot. A browser fetches each one when it is needed.
    public static class Recorded
    {
        public static string log = "";
        static HashSet<string> have; static readonly Dictionary<string, Utter> got = new Dictionary<string, Utter>(); static readonly Dictionary<string, List<Action<Utter>>> waiting = new Dictionary<string, List<Action<Utter>>>();
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { have = null; got.Clear(); waiting.Clear(); }
        public static string Name(string who, string lang, string words) { uint h = 2166136261; foreach (byte b in System.Text.Encoding.UTF8.GetBytes(lang + "|" + who + "|" + words)) { h ^= b; h *= 16777619; } return lang + "/" + h.ToString("x8"); }
        public static bool Has(Person p, string words) { if (have == null) have = new HashSet<string>((Host.File_("spoken") ?? "").Split('\n').Select(x => x.Trim()).Where(x => x != "")); return p != null && words != null && have.Contains(Name(p.id, Say.french ? "fr" : "en", words)); }
        public static void Get(Person p, string words, Action<Utter> then)
        {
            if (!Has(p, words) || Host.It == null) { then?.Invoke(null); return; } var k = Name(p.id, Say.french ? "fr" : "en", words); if (got.TryGetValue(k, out var u)) { u.used = Time.realtimeSinceStartup; then?.Invoke(u); return; }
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
