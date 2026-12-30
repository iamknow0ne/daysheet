using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using DS.Sim;

namespace DS.Brain
{
    // Who somebody is when nobody asks them for anything: Resources/Mind/souls.txt and souls_more.txt.
    public sealed class Soul
    {
        public string id, core = "", want = "", you = ""; public string[] loves = new string[0], peeves = new string[0], asks = new string[0], en = new string[0], fr = new string[0];
        public readonly Dictionary<string, string> on = new Dictionary<string, string>(), stories = new Dictionary<string, string>();
        public string[] Sound(bool french) => french && fr.Length > 0 ? fr : en;
    }

    public static class Souls
    {
        static readonly Dictionary<string, Soul> all = new Dictionary<string, Soul>(); public static int Count => all.Count;

        public static void Read(string text)
        {
            Soul s = null; foreach (var raw in (text ?? "").Split('\n'))
            {
                var l = raw.Trim(); if (l == "" || l.StartsWith("//", StringComparison.Ordinal)) continue; if (l[0] == '#') { s = new Soul { id = l.Substring(1).Trim() }; all[s.id] = s; continue; } int c = l.IndexOf(':'); if (s == null || c < 0) continue;
                string k = l.Substring(0, c).Trim(), v = l.Substring(c + 1).Trim(); string[] L() => v.Split('|').Select(x => x.Trim()).Where(x => x != "").ToArray();
                switch (k) { case "core": s.core = v; break; case "want": s.want = v; break; case "you": s.you = v; break; case "loves": s.loves = L(); break; case "peeves": s.peeves = L(); break; case "asks": s.asks = L(); break; case "en": s.en = L(); break; case "fr": s.fr = L(); break; default: if (k.StartsWith("on ", StringComparison.Ordinal)) s.on[k.Substring(3)] = v; else if (k.StartsWith("story ", StringComparison.Ordinal)) s.stories[k.Substring(6)] = v; break; }
            }
        }

        // The people we know have their own. Everybody else draws one that fits their work, and keeps it.
        public static Soul Of(Person p)
        {
            if (p == null) return null; if (all.TryGetValue(p.id, out var s)) return s; var l = all.Values.Where(x => x.id.StartsWith("*" + p.role + " ", StringComparison.Ordinal)).ToList(); return l.Count == 0 ? null : l[Math.Abs(p.id.Aggregate(17, (h, c) => h * 31 + c) + p.look.seed) % l.Count];
        }
    }

    // What somebody carries into a talk. One thing, chosen by the engine from their life; the model finds the way there.
    public sealed class Drive { public string kind, key, text; public bool calls; /* strong enough to call out to somebody who walks past */ }

    public static class Drives
    {
        static bool Used(World w, Person o, string key, int days) => o.last.TryGetValue("d:" + key, out int t) && w.t - t < days * 1440;
        public static void Spent(World w, Person o, Drive d) { if (d != null && d.key != null) o.last["d:" + d.key] = w.t; }

        public static Drive Pick(World w, Person me, Person o, Random rng, bool aloud = false)
        {
            var s = Souls.Of(o); var b = o.To(me.id); var l = new List<(float v, Drive d)>(); string you = me.Short; void Add(float v, string kind, string key, int days, string text, bool calls = false) { if (string.IsNullOrEmpty(text) || Used(w, o, key, days) || aloud && !calls) return; l.Add((v * (.35f + (float)rng.NextDouble()), new Drive { kind = kind, key = key, text = text, calls = calls })); }
            // what happened comes before what one is like
            var sting = o.memory.Where(m => m.who == me.id && m.tone < -.3f && m.kind == null && w.t - m.t < 4320).OrderByDescending(m => Social.Keep(w, m)).FirstOrDefault(); if (sting != null) Add(b.strain > .15f ? 5 : 2.4f, "sting", "m" + sting.t, 3, "still thinks about this: " + sting.what + " Hasn't said so yet.", b.strain > .2f);
            var good = o.memory.Where(m => m.who == me.id && m.tone > .4f && m.weight > .3f && m.kind == null && w.t - m.t < 2880).OrderByDescending(m => m.weight).FirstOrDefault(); if (good != null) Add(1.6f, "good", "m" + good.t, 5, "hasn't forgotten this: " + good.what + " Would never say thank you straight out.", true);
            foreach (var m in o.memory.Where(m => m.who != null && m.who != me.id && m.kind == null && Math.Abs(m.tone) > .35f && m.weight > .25f && w.t - m.t < 1200).OrderByDescending(m => m.weight).Take(2)) Add(b.known > .15f ? 2.2f : .8f, "today", "m" + m.t, 2, (m.told ? "has heard about it and can't leave it alone: " : "it happened today and it's still in their head: ") + m.what);
            if (s == null) { if (l.Count == 0) return null; return l.OrderByDescending(x => x.v).First().d; }
            Add(2.2f, "want", "want", 1, "is after this: " + s.want + (b.known > .06f && s.you != "" ? " What they would like " + you + " to do, as they say it in their own head: \"" + s.you + "\"" : "")); if (b.known > .06f || o.party == Party.House) Add(b.known > .3f ? 2.6f : 1.7f, "you", "you", 2, "wants something from " + you + " and doesn't find it easy to ask. In their own head it goes: \"" + s.you + "\"", true);
            foreach (var k in s.stories) Add(b.known > .1f ? 1.7f : 1f, "story", "story " + k.Key, 999, "would love to tell this, if somebody gives them the opening. Tell it in their words, short, stopping before the end if nobody asks. THE STORY: " + k.Value);
            foreach (var k in s.on) if (k.Key != me.id && w.people.TryGetValue(k.Key, out var p) && p.here && !(p.place == o.place && k.Value.Length > 0 && b.trust < .5f)) Add(b.known > .15f ? 1.3f : .5f, "on", "on " + k.Key, 4, "something about " + p.Short + ". What they think, not to be quoted: " + k.Value);
            foreach (var x in s.loves) Add(1.05f, "loves", "loves " + x, 4, "their head is full of this: " + x + ". Something particular about it, not that they like it."); foreach (var x in s.asks) Add(b.known > .08f ? 1.7f : .7f, "asks", "asks " + x, 6, "really wants to know this from " + you + ", and comes to it sideways: " + x, b.known > .2f); foreach (var x in s.peeves) Add(.8f, "peeve", "peeve " + x, 5, "has just had to put up with this again: " + x);
            if (o.strainInside > .45f && b.trust > .3f && !aloud) Add(1.6f, "heavy", "heavy", 1, "something weighs on them. They nearly say it. They talk about something else, a little too fast."); if (l.Count == 0) return null; return l.OrderByDescending(x => x.v).First().d;
        }

        // What two of them would talk about by themselves.
        public static string Between(World w, Person a, Person b, Random rng)
        {
            var s = Souls.Of(a); var l = new List<(float, string)>(); void Add(float v, string t) => l.Add((v * (.3f + (float)rng.NextDouble()), t)); if (s == null) return "something small that went wrong today, and whose fault it wasn't";
            foreach (var k in s.on) if (k.Key != b.id && w.people.TryGetValue(k.Key, out var p) && p.here && p.place != a.place) Add(1.4f, "A talks about " + p.Short + (p.isPlayer ? "" : ", who isn't here") + ". What A thinks: " + k.Value);
            Add(1.8f, "A wants something and tries it on B: " + s.want); foreach (var x in s.loves) Add(1, "A can't stop thinking about " + x + ". B doesn't see the point, or sees another one"); foreach (var x in s.peeves) Add(1, "A has had enough of this: " + x + ". B did exactly that, or defends it"); if (s.on.TryGetValue(b.id, out var v) && !string.IsNullOrEmpty(v)) Add(1.6f, "what is always between these two. A thinks of B: " + v);
            return l.OrderByDescending(x => x.Item1).First().Item2;
        }
    }
}
