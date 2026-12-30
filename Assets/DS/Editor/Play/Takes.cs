using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Threading;
using DS.Brain;
using DS.Sim;
using UnityEngine;

namespace DS.Ed
{
    // Speaks every written line for the browser, which has no voice of its own: tmp/takes/<language>_<name>.wav and the list tmp/takes/list.tsv. Tools/Voice/bake.py calls this, listens to what comes out and makes the small files.
    //     Tools/quiet.sh record [list of names to take again]
    public static class Takes
    {
        sealed class Line { public string name, who, lang, feel, words; public Person p; public bool small; }
        public static string Go(string again)
        {
            const string Out = "tmp/takes"; Directory.CreateDirectory(Out); Talks.Read(Host.File_("talks"), Host.File_("talks_2"), Host.File_("talks_3")); var world = Maroquinerie.Start(7, null, "Cendre Froide"); var l = new Dictionary<string, Line>(); bool small = false;
            Person Someone(string key, char sex) { string k = key.Trim('*'); var p = new Person { id = key + "/" + sex, age = k.StartsWith("Parent") ? 61 : k.StartsWith("Stagehand 1") || k.StartsWith("LocalMusician") || k.StartsWith("Runner") ? 23 : 38, look = new Look { woman = sex == 'f', seed = k.Aggregate(sex * 31, (h, c) => (h * 33 + c) & 0xffff) } }; p.look.age = p.age; p.look.height = sex == 'f' ? 1.68f : 1.79f; return p; }
            void Add(string who, Person p, string feel, string en, string fr) { foreach (var (lang, words) in new[] { ("en", en), ("fr", fr) }) { if (string.IsNullOrEmpty(words) || !words.Any(char.IsLetter)) continue; var n = Recorded.Name(who, lang, words); if (!l.ContainsKey(n)) l[n] = new Line { name = n, who = who, lang = lang, feel = feel, words = words, p = p, small = small }; } }
            foreach (var (who, sex, says) in Talks.Every()) if (who[0] == '*') { foreach (char x in sex == ' ' ? "fm" : sex.ToString()) { var p = Someone(who, x); Add(p.id, p, says.feel, says.en, says.fr); } } else if (world.people.TryGetValue(who, out var q)) Add(who, q, says.feel, says.en, says.fr); else return "who is " + who + "?";
            // what only one person can say, and what two of them say to each other
            var none = new Dictionary<string, string>(); foreach (var lang in new[] { "en", "fr" })
            {
                void Put(Person p, string s) { if (s != null) Add(p.id, p, "calm", lang == "en" ? s : null, lang == "fr" ? s : null); }
                foreach (var (head, line) in new Bank(Host.File_("lines_" + lang)).All()) { var at = head.Split(' ').Where(x => x.StartsWith("@")).Select(x => x.Substring(1)).ToArray(); if (at.Length != 1) continue; foreach (var id in at[0].Split('|')) if (world.people.TryGetValue(id.TrimStart('@'), out var p)) for (int k = 0; k < 4; k++) Put(p, Bank.Fill(line, (k & 1) == 1, p.look.woman, k > 1, none)); }
                // small talk anybody could have: six of the tour for each side, every exchange other ones, so that any two of them have a few
                int e = 0; foreach (var (head, line) in new Bank(Host.File_("scenes_" + lang), true).All())
                {
                    var w = head.Split(' '); if (w.Any(x => x.Contains(":@")) || w.Contains("near")) continue; e++; var t = line.Split('\t'); Dictionary<string, string> Own(int i, Person p) => new Dictionary<string, string> { [i % 2 == 0 ? "a" : "b"] = p.Short }; if (t.Where((x, i) => Bank.Fill(x, false, false, false, Own(i, world.people["gareth"])) == null).Any()) continue; var tour = world.people.Values.Where(p => p.onTour && !p.isPlayer).OrderBy(p => p.id, StringComparer.Ordinal).ToArray(); var dice = new System.Random(e * 101);
                    bool Fits(Person p, string side) => w.Where(x => x.StartsWith(side)).All(x => x.Substring(2) == p.role.ToString().ToLowerInvariant() || x.Substring(2) == p.party.ToString().ToLowerInvariant()) && (!w.Contains("bandmates") || p.party == Party.Band); var mixed = tour.OrderBy(p => dice.Next()).ToArray();
                    var house = w[0] == "small" || w[0] == "joke" || w[0] == "introduce" ? world.people.Values.Where(p => p.party == Party.House).OrderBy(p => p.id, StringComparer.Ordinal).OrderBy(p => dice.Next()).ToArray() : new Person[0];      // and five of the first house
                    var one = mixed.Where(p => Fits(p, "a:")).Take(6).Concat(house.Where(p => Fits(p, "a:")).Take(5)).ToArray(); var two = mixed.Reverse().Where(p => Fits(p, "b:")).Take(6).Concat(house.Reverse().Where(p => Fits(p, "b:")).Take(5)).ToArray(); if (one.Length == 0 || two.Length == 0) continue; small = true;
                    for (int i = 0; i < t.Length; i++) foreach (var p in i % 2 == 0 ? one : two) foreach (var you in i % 2 == 0 ? two : one) if (you != p) { Put(p, Bank.Fill(t[i], you.look.woman, p.look.woman, false, Own(i, p))); Put(p, Bank.Fill(t[i], you.look.woman, p.look.woman, true, Own(i, p))); } small = false;
                }
                foreach (var (head, line) in new Bank(Host.File_("scenes_" + lang), true).All()) { var w = head.Split(' '); var a = w.FirstOrDefault(x => x.StartsWith("a:@")); var b = w.FirstOrDefault(x => x.StartsWith("b:@")); if (a == null || b == null) continue; var two = new[] { world.people[a.Substring(3)], world.people[b.Substring(3)] }; var t = line.Split('\t'); for (int i = 0; i < t.Length; i++) Put(two[i % 2], Bank.Fill(t[i], two[1 - i % 2].look.woman, two[i % 2].look.woman, false, none)); }
            }
            // asking somebody to let them past: the French say it in French whatever the rest of the game speaks
            small = true; foreach (var p in world.people.Values.Where(p => !p.isPlayer)) { Add(p.id, p, "calm", "Sorry, can I…", "Pardon."); Add(p.id, p, "calm", "Mind your back.", "Je peux passer ?"); if (p.speaks[0] == "fr") foreach (var w in new[] { "Pardon.", "Je peux passer ?" }) { var n = Recorded.Name(p.id, "en", w); l[n] = new Line { name = n, who = p.id, lang = "fr", feel = "calm", words = w, p = p, small = true }; } }
            File.WriteAllLines(Out + "/list.tsv", l.Values.Select(x => string.Join("\t", x.name, x.who, x.lang, x.feel, x.words, x.small ? "small" : "")));
            HashSet<string> only = again != null && File.Exists(again) ? new HashSet<string>(File.ReadAllLines(again).Select(x => x.Trim())) : null; var todo = new Queue<Line>(l.Values.Where(x => only != null ? only.Contains(x.name) : !File.Exists(Out + "/" + x.name.Replace('/', '_') + ".wav"))); int all = todo.Count, made = 0; string bad = ""; var dir = Path.Combine(Application.streamingAssetsPath, "Mind/voice"); var clock = System.Diagnostics.Stopwatch.StartNew();
            var hands = Enumerable.Range(0, 3).Select(i => new System.Threading.Thread(() =>
            {
                try
                {
                    using var y = new Larynx(dir, 3, 5 + i * 17 + (only == null ? 0 : (int)(DateTime.Now.Ticks % 9999))); while (true)
                    {
                        Line x; lock (todo) { if (todo.Count == 0) return; x = todo.Dequeue(); } var d = Voices.Record(y, x.p, x.words, x.lang, x.feel, 12, out int rate);
                        using (var o = new BinaryWriter(File.Create(Out + "/" + x.name.Replace('/', '_') + ".wav"))) { o.Write("RIFF".ToCharArray()); o.Write(36 + d.Length * 2); o.Write("WAVEfmt ".ToCharArray()); o.Write(16); o.Write((short)1); o.Write((short)1); o.Write(rate); o.Write(rate * 2); o.Write((short)2); o.Write((short)16); o.Write("data".ToCharArray()); o.Write(d.Length * 2); foreach (var v in d) o.Write((short)(Math.Max(-1, Math.Min(1, v)) * 32000)); }
                        lock (todo) { made++; if (made % 100 == 0) File.AppendAllText("Logs/quiet.txt", made + " of " + all + ", " + (int)clock.Elapsed.TotalSeconds + " s\n"); }
                    }
                }
                catch (Exception e) { lock (todo) bad += e + "\n"; }
            })).ToList(); foreach (var h in hands) h.Start(); foreach (var h in hands) h.Join(); return l.Count + " lines, " + made + " spoken in " + (int)clock.Elapsed.TotalSeconds + " s " + bad;
        }
    }
}
