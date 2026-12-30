using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using DS.Sim;

namespace DS.Brain
{
    // Lines written by hand, for when no model answers. A block has a head of tags and lines below it:
    //     # Greet|HowAreYou low !busy @gareth
    //     Morning. Allegedly.
    // Everything in the head must be true; the more it asks for, the better it fits. Inside a line {a|b} goes by the player's sex, [a|b] by the speaker's, <a|b> by the person talked about.
    public sealed class Bank
    {
        class Block { public string[] kinds, need, not; public readonly List<string> lines = new List<string>(); public float fit; }
        readonly List<Block> blocks = new List<Block>(); readonly Dictionary<string, int> used = new Dictionary<string, int>(); readonly Random rng = new Random(11); public int Count { get; private set; } readonly int again;

        // paragraphs: a line is a whole exchange, its turns joined by a tab.
        public Bank(string text, bool paragraphs = false)
        {
            again = paragraphs ? 14400 : 120; Block b = null; var turn = new List<string>(); void Flush() { if (turn.Count > 0 && b != null) { b.lines.Add(string.Join("\t", turn)); Count += turn.Count; turn.Clear(); } }
            foreach (var raw in (text ?? "").Split('\n'))
            {
                var s = raw.Trim(); if (s.StartsWith("//")) continue; if (s == "") { Flush(); continue; }
                if (s[0] == '#')
                {
                    Flush(); var p = s.Substring(1).Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries); b = new Block { kinds = p[0].Split('|'), need = p.Skip(1).Where(x => x[0] != '!').ToArray(), not = p.Skip(1).Where(x => x[0] == '!').Select(x => x.Substring(1)).ToArray() };
                    foreach (var n in b.need) b.fit += n[0] == '@' || n.Contains(":@") ? 5 : n[0] == '?' || n == "opens" ? 9 : n == "cold" || n == "sore" || n == "new" ? 3.5f : n == "yes" || n == "no" ? 1 : n.Contains("|") ? 1.2f : 2; b.fit += b.not.Length * .3f; blocks.Add(b); continue;
                }
                if (b == null) continue; if (paragraphs) turn.Add(s); else { b.lines.Add(s); Count++; }
            }
            Flush();
        }

        static bool Has(HashSet<string> t, string n) { if (n.IndexOf('|') < 0) return t.Contains(n); foreach (var x in n.Split('|')) if (t.Contains(x)) return true; return false; }

        // The best lines are drawn more often, never the same one twice within three days by the same person, nor within two hours by anybody (a whole exchange: once in ten days).
        public string Pick(string kind, HashSet<string> tags, string who, int now, bool fresh = false, Func<string, float> like = null)
        {
            string best = null; float top = -1; Block from = null;
            bool foreign = tags.Contains("foreign"), far = tags.Contains("far");     // someone without the language, or at home on the phone, only gets lines written for them
            for (int round = 0; round < (fresh ? 1 : 3) && best == null; round++)
                foreach (var b in blocks)
                {
                    if (far && round < 2 && Array.IndexOf(b.need, "far") < 0 || foreign && round < 2 && !b.need.Any(n => n[0] == '@' || n == "foreign")) continue; if (Array.IndexOf(b.kinds, kind) < 0 || !b.need.All(n => Has(tags, n)) || b.not.Any(n => Has(tags, n))) continue;
                    foreach (var l in b.lines)
                    {
                        if (round == 0 && ((used.TryGetValue(who + l, out int t) && now - t < 4320) || (used.TryGetValue(l, out t) && now - t < again))) continue;
                        float v = (float)rng.NextDouble() * 4 + b.fit; if (like != null) v += like(l); if (round > 0) { int old = Math.Min(now - (used.TryGetValue(l, out int g) ? g : now - 99999), 99999); if (again > 1000 && old < 2880) continue; v += old / 1440f; }      /* everything said before: then what was said longest ago */
                        if (v > top) { top = v; best = l; from = b; }
                    }
                }
            if (best != null) { used[who + best] = now; used[best] = now; } return best;
        }

        // A handful that would all be right here, best first, for a model to choose from. Nothing is marked as used.
        public List<string> Some(string kind, HashSet<string> tags, string who, int now, int most)
        {
            var r = new List<(float v, string l)>(); foreach (var b in blocks) { if (Array.IndexOf(b.kinds, kind) < 0 || !b.need.All(n => Has(tags, n)) || b.not.Any(n => Has(tags, n))) continue; foreach (var l in b.lines) if (!(used.TryGetValue(who + l, out int t) && now - t < 4320)) r.Add((b.fit + (float)rng.NextDouble() * 6, l)); }
            return r.OrderByDescending(x => x.v).Take(most).Select(x => x.l).ToList();
        }
        public void Spent(string line, string who, int now) { used[who + line] = now; used[line] = now; }

        public bool Any(string kind, HashSet<string> tags) => blocks.Any(b => Array.IndexOf(b.kinds, kind) >= 0 && b.need.All(n => Has(tags, n)) && !b.not.Any(n => Has(tags, n)));

        // Puts names, times and endings in.
        public static string Fill(string s, bool playerWoman, bool speakerWoman, bool otherWoman, Dictionary<string, string> slots, bool proper = true)
        {
            var b = new StringBuilder();
            for (int i = 0; i < s.Length; i++)
            {
                char c = s[i]; char end = c == '{' ? '}' : c == '[' ? ']' : c == '<' ? '>' : '\0'; int z = end == '\0' ? -1 : s.IndexOf(end, i); if (z < 0) { b.Append(c); continue; }
                var x = s.Substring(i + 1, z - i - 1); int bar = x.IndexOf('|'); if (bar >= 0) { bool w = c == '{' ? playerWoman : c == '[' ? speakerWoman : otherWoman; b.Append(w ? x.Substring(bar + 1) : x.Substring(0, bar)); }
                else if (slots.TryGetValue(x, out var v)) b.Append(v); else return null; i = z;                                             // a slot nobody can fill: not this line
            }
            if (!proper) return b.ToString().Trim(); var r = b.ToString().Trim().ToCharArray(); for (int i = 0; i < r.Length; i++) if (i == 0 || i > 1 && r[i - 1] == ' ' && (r[i - 2] == '?' || r[i - 2] == '!' || r[i - 2] == '.' && (i < 3 || r[i - 3] != '.'))) r[i] = char.ToUpper(r[i]); return new string(r);
        }

        // For checks: every line with its head.
        public IEnumerable<(string head, string line)> All() { foreach (var b in blocks) foreach (var l in b.lines) yield return (string.Join("|", b.kinds) + " " + string.Join(" ", b.need), l); }
    }
}
