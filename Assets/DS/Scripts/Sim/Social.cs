using System;
using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // One exchange between two people: what it was about and what it left behind.
    public class Chat { public string kind, about, line; public float tone; }

    // What the player (or anyone) can set out to do with words. The model writes the words; these rules decide what they are worth.
    public enum Intent { Greet, Introduce, HowAreYou, OfferHelp, Thank, Joke, Compliment, Ask, Confide, Complain, Snap, Apologise, Ignore, Gossip, Invite, Bye }

    public class Outcome { public float like, respect, trust, strain, mood; public bool landed; public string why; }

    public static class Social
    {
        // The player speaks to someone. Same words, different day, different answer: it depends on who they are and how they feel right now.
        public static Outcome Do(World w, Person me, Person o, Intent i)
        {
            var b = o.To(me.id); var o2 = new Outcome { landed = true }; var tr = o.traits;
            bool busy = o.act != null && Acts.All.TryGetValue(o.act, out var a) && a.work, rough = o.mood < .35f, fresh = b.known < .08f;
            float open = o.mood * .5f + tr.warmth * .35f + b.Warm * .4f - b.strain * .4f - (busy ? .18f : 0);         // how much room they have for you now
            switch (i)
            {
                case Intent.Greet:
                    bool already = b.lastDay == w.Day; if (!already) { o2.like = .03f; o2.respect = fresh ? .04f : .015f; o2.why = "said hello"; } else o2.why = "said hello again";
                    break;
                case Intent.Introduce:
                    if (!b.introduced) { o2.like = .06f; o2.respect = o.party == Party.House || o.party == Party.Crew ? .12f : .06f; b.introduced = true; o2.why = "came over and introduced themselves"; }
                    else { o2.like = -.03f; o2.landed = false; o2.why = "introduced themselves twice, didn't remember we'd met"; }
                    break;
                case Intent.HowAreYou:
                    o2.like = .03f; o2.trust = open > .45f ? .04f : .01f; if (rough && open > .3f) { o2.trust += .04f; o2.mood = .04f; o2.why = "noticed I wasn't great and asked"; } else o2.why = "asked how I was";
                    break;
                case Intent.OfferHelp:
                    if (busy) { o2.respect = .12f; o2.like = .05f; o2.mood = .03f; o2.why = "offered a hand while I was working"; } else { o2.respect = .04f; o2.why = "offered to help"; }
                    break;
                case Intent.Thank: o2.like = .04f; o2.respect = .05f; o2.mood = .04f; o2.why = "said thank you for the work"; break;
                case Intent.Joke:
                    o2.landed = open + (tr.wit - .5f) * .6f + (w.R() - .5f) * .5f > .32f && !(rough && fresh);
                    if (o2.landed) { o2.like = .06f; o2.mood = .05f; o2.why = "made me laugh"; } else { o2.like = -.03f; o2.why = busy ? "made jokes while I was trying to work" : "made a joke that fell flat"; }
                    break;
                case Intent.Compliment: o2.like = .04f; o2.respect = .02f; o2.mood = .04f; o2.why = "said something kind about my work"; break;
                case Intent.Confide:
                    o2.landed = b.known > .2f || tr.warmth > .65f; if (o2.landed) { o2.trust = .1f; o2.like = .04f; o2.why = "opened up to me"; } else { o2.trust = -.01f; o2.why = "told me a lot for someone I barely know"; }
                    break;
                case Intent.Complain: o2.landed = b.known > .35f; o2.like = o2.landed ? .02f : -.05f; o2.respect = busy ? -.09f : -.03f; o2.why = busy ? "complained to me while I was working" : "complained"; break;
                case Intent.Snap: o2.like = -.14f; o2.respect = -.1f; o2.strain = .22f + tr.pride * .12f; o2.mood = -.08f; o2.trust = -.05f; o2.landed = false; o2.why = "snapped at me"; break;
                case Intent.Apologise:
                    o2.landed = b.strain > .05f && open > -.05f; if (o2.landed) { o2.strain = -b.strain * (.55f + tr.warmth * .4f); o2.respect = .06f; o2.trust = .04f; o2.why = "apologised, and meant it"; } else o2.why = b.strain > .05f ? "apologised too early" : "said sorry for nothing";
                    break;
                case Intent.Ignore:                                            // walked straight past
                    if (o.party == Party.House || o.party == Party.Crew || fresh) { o2.respect = -.05f; o2.like = -.04f; o2.why = "walked past without a word"; }
                    break;
                case Intent.Invite: o2.landed = open > .3f && !busy; o2.like = .03f; o2.why = o2.landed ? "asked me along" : "asked me along when I couldn't"; break;
                case Intent.Ask: o2.trust = .01f; o2.why = "asked me something"; if (busy && rough) { o2.like = -.02f; o2.why = "kept asking me things while I was busy"; } break;
                case Intent.Gossip: o2.landed = b.trust > .15f || tr.wit > .6f; o2.like = o2.landed ? .03f : -.03f; o2.trust = o2.landed ? .02f : -.04f; o2.why = "talked about someone behind their back"; break;
                case Intent.Bye: o2.like = .01f; o2.why = "said goodbye"; break;
            }
            // The same kindness ten times in an hour is not ten kindnesses: each repeat is worth half, and it wears off over the day.
            string key = me.id + ":" + i; o.worn.TryGetValue(key, out float used); o.worn[key] = used + 1; float fresh2 = (float)Math.Pow(.5, used);
            if (o2.like > 0) o2.like *= fresh2; if (o2.respect > 0) o2.respect *= fresh2; if (o2.trust > 0) o2.trust *= fresh2; if (o2.mood > 0) o2.mood *= fresh2;
            // Being tired makes kindness count for more and rudeness too.
            float gain = 1 + o[Need.Sleep] * .3f; Leave(w, o, me, o2.like * gain, o2.respect * gain, o2.trust, o2.strain, o2.mood);
            var m = me.To(o.id); m.known = M.Clamp(m.known + .02f); if (i == Intent.Introduce) m.introduced = true;
            float weight = Math.Min(1, (Math.Abs(o2.like) + Math.Abs(o2.respect) + Math.Abs(o2.trust) + Math.Abs(o2.strain)) * 2.6f);
            if (o2.why != null && weight > .12f) { Remember(w, o, me.id, me.Short + " " + o2.why + ".", weight, o2.like + o2.respect + o2.trust - o2.strain > 0 ? .5f : -.6f); string fr = Lines.French(o2.why, me); var kept = o.memory.LastOrDefault(x => x.who == me.id && x.what == me.Short + " " + o2.why + "."); if (fr != null && kept != null) kept.fr = me.Short + " " + fr + "."; }
            return o2;
        }

        public static void Leave(World w, Person who, Person of, float like, float respect, float trust, float strain, float mood)
        {
            var b = who.To(of.id);
            float easy(float v, float d) => M.Clamp(v + d * (d > 0 ? 1 - Math.Max(0, v) : 1 - Math.Max(0, -v) * .7f), -1, 1);    // the nearer the end, the harder to move
            b.like = easy(b.like, like); b.respect = easy(b.respect, respect); b.trust = M.Clamp(b.trust + trust); b.strain = M.Clamp(b.strain + strain);
            who.mood = M.Clamp(who.mood + mood); b.known = M.Clamp(b.known + .015f);
            if (b.lastDay != w.Day) { b.lastDay = w.Day; b.days++; if (b.met == null) b.met = w.show != null ? w.places[who.place]?.name + ", " + w.show.city + ", " + w.show.date : "on tour"; }
        }

        public static void Remember(World w, Person p, string who, string what, float weight, float tone, bool told = false)
        {
            var twin = p.memory.LastOrDefault(m => m.who == who && m.what == what && w.t - m.t < 720);
            if (twin != null) { twin.weight = Math.Min(1, twin.weight + weight * .25f); twin.n++; return; }      // said twice, remembered once
            p.memory.Add(new Memo { t = w.t, who = who, what = what, weight = weight, tone = tone, told = told, place = p.place });
            if (p.memory.Count > 160) p.memory.Remove(p.memory.OrderBy(m => Keep(w, m)).First());
        }

        // How present a memory still is: heavy ones last months, light ones go by tomorrow.
        public static float Keep(World w, Memo m) { float v = m.weight * (float)Math.Pow(.5, (w.t - m.t) / (1440.0 * (1 + m.weight * m.weight * 45))); return m.keep ? Math.Max(v, .35f) : v; }

        public static IEnumerable<Memo> Recall(World w, Person p, string about, int n) =>
            p.memory.OrderByDescending(m => Keep(w, m) + (m.who == about ? .5f : 0)).Take(n).OrderBy(m => m.t);

        // Two people talk without the player. Kinds in rough order of how often they really happen.
        public static Chat Talk(World w, Person a, Person b)
        {
            var ab = a.To(b.id); var ba = b.To(a.id); var c = new Chat(); float warm = (ab.Warm + ba.Warm) / 2, r = w.R();
            bool strangers = !ab.introduced; bool sore = Math.Min(a.mood, b.mood) < .3f;
            float clash = (a.traits.temper * (1 - a.mood) + b.traits.temper * (1 - b.mood)) * .5f + ab.strain * .4f + a.body.drunk * .15f;
            if (strangers) { c.kind = "introduce"; ab.introduced = ba.introduced = true; c.tone = .3f; }
            else if (r < clash * .05f) { c.kind = "row"; c.tone = -.7f; c.about = Sore(w, a); if (c.about == "something with " + b.Short) c.about = "the same thing as last time"; }
            else if (ab.strain > .25f && r < .4f && a.traits.warmth + a.mood > .95f) { c.kind = "makeup"; c.tone = .6f; }
            else if (sore && r < .35f + warm * .4f && ab.trust > .15f) { c.kind = "confide"; c.tone = .4f; c.about = Sore(w, a.mood < b.mood ? a : b); }
            else if (r < .62f && Juicy(w, a, b) is Memo g) { c.kind = "gossip"; c.tone = g.tone * .4f; c.about = g.what; Pass(w, a, b, g); }
            else if (r < .8f) { c.kind = "joke"; c.tone = a.traits.wit * .8f + (w.R() - .5f) * .5f; }
            else { c.kind = "small"; c.tone = .12f; }
            float k = c.tone;
            switch (c.kind)
            {
                case "row": Both(w, a, b, -.07f, -.03f, -.03f, .24f, -.09f); Remember(w, a, b.id, "Had words with " + b.Short + " about " + c.about + ".", .5f, -.7f); Remember(w, b, a.id, a.Short + " went off at me about " + c.about + ".", .55f, -.7f); w.Note("row", a, a.Short + " and " + b.Short + " had words about " + c.about + "."); break;
                case "makeup": Both(w, a, b, .05f, .03f, .06f, -.5f, .05f); Remember(w, a, b.id, "Made peace with " + b.Short + ".", .45f, .6f); Remember(w, b, a.id, a.Short + " came to sort things out.", .45f, .6f); w.Note("makeup", a, a.Short + " and " + b.Short + " made up."); break;
                case "confide": Both(w, a, b, .04f, .01f, .07f, -.05f, .05f); var low = a.mood < b.mood ? a : b; low.strainInside = M.Clamp(low.strainInside - .12f); Remember(w, low == a ? b : a, low.id, low.Short + " told me about " + c.about + ".", .55f, .1f); break;
                case "joke": if (k > .2f) Both(w, a, b, .02f, 0, .005f, -.03f, .03f); else Leave(w, b, a, -.015f, 0, 0, .02f, -.01f); break;
                case "gossip": Both(w, a, b, .012f, 0, .015f, 0, 0); break;
                default: Both(w, a, b, .008f, .003f, .004f, -.01f, .008f); break;
            }
            a.with = b.id; b.with = a.id; return c;
        }

        static void Both(World w, Person a, Person b, float l, float r, float t, float s, float m) { Leave(w, a, b, l, r, t, s, m); Leave(w, b, a, l, r, t, s, m); }

        // The thing on someone's mind, in a few words.
        public static string Sore(World w, Person p)
        {
            var bad = p.memory.Where(m => m.tone < -.3f && w.t - m.t < 4320).OrderByDescending(m => Keep(w, m)).FirstOrDefault();
            if (p.home.partner != null && p.home.partnerMood < .4f) return "things with " + p.home.partner;
            if (p[Need.Sleep] > .7f) return "not having slept"; if (p.home.missing > .55f) return "being away from home"; if (p.home.money < .2f) return "money";
            if (bad != null && bad.who != null && w.people.TryGetValue(bad.who, out var o)) return "something with " + o.Short;
            return p.sleepsOnBus ? new[] { "the load-in", "the schedule", "the mess in the lounge", "the noise on the bus last night", "whose turn it is" }[w.rng.Next(5)] : new[] { "the schedule", "the stairs", "hours", "who left the door open" }[w.rng.Next(4)];
        }

        static Memo Juicy(World w, Person a, Person b) => a.memory.Where(m => m.who != null && m.who != b.id && !m.told && !m.what.StartsWith("Know ") && Math.Abs(m.tone) > .35f && m.weight > .2f && w.t - m.t < 1440 && !b.memory.Any(x => x.what == Third(w, a, m))).OrderByDescending(m => m.weight).FirstOrDefault();
        // A memory in someone's own words is passed on as a quotation; the short ones are turned round.
        static string Third(World w, Person a, Memo m) => m.fr != null ? a.Short + " told me: “" + m.what + "”" : m.what.Replace(" at me", " at " + a.Short).Replace(" me ", " " + a.Short + " ").Replace(" me.", " " + a.Short + ".").Replace(" I ", " " + a.Short + " ").Replace(" my ", " " + a.Short + "'s ");

        // A story told is believed as far as the teller is trusted. This is how a rude morning is known by the whole crew at lunch.
        static void Pass(World w, Person a, Person b, Memo m)
        {
            if (!w.people.TryGetValue(m.who, out var of)) return; float belief = .25f + b.To(a.id).trust * .5f + Math.Max(0, b.To(a.id).like) * .2f;
            var x = b.To(of.id); float own = 1 - x.known * .7f;                                          // knowing someone yourself protects them
            x.like = M.Clamp(x.like + m.tone * .09f * belief * own, -1, 1); x.respect = M.Clamp(x.respect + m.tone * .1f * belief * own, -1, 1);
            Remember(w, b, m.who, Third(w, a, m), m.weight * .5f, m.tone * .6f, true); if (m.fr != null && b.memory.LastOrDefault(x => x.who == m.who && x.what == Third(w, a, m)) is Memo heard) heard.fr = a.Short + " m'a dit : « " + m.fr + " »";
        }

        public static void Fade(World w)
        {
            foreach (var p in w.people.Values) { foreach (var b in p.bonds.Values) b.strain = Math.Max(0, b.strain - .004f - p.traits.warmth * .006f); foreach (var k in p.worn.Keys.ToList()) p.worn[k] = Math.Max(0, p.worn[k] - .12f); }
        }

        // One word for how they see you, for the interface and the mind.
        public static string Word(Bond b)
        {
            if (b.strain > .4f) return "annoyed"; if (b.known < .05f) return "stranger"; float w = b.Warm;
            if (w < -.25f) return "can't stand you"; if (b.respect < -.2f) return "unimpressed"; if (w < -.05f) return "wary";
            if (w > .6f) return "family"; if (w > .35f) return "friend"; if (w > .15f) return "friendly"; return b.known > .3f ? "colleague" : "polite";
        }
    }
}
