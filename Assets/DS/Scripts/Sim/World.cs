using System;
using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // The tour itself: everybody's needs, plans and feelings, one minute at a time.
    // The game shows it; it never depends on the game being there, or on a language model being there.
    public class World
    {
        public Random rng; public int t;                                     // minutes since midnight of day 0
        public Dictionary<string, Person> people = new Dictionary<string, Person>();
        public Places places; public DaySheet sheet; public Show show; public int dayNumber = 1;
        public List<string> chronicle = new List<string>();
        public float footMinute = 60;                                       // seconds of walking that fit in one minute of the day; smaller when the game runs the day faster than life
        public bool embodied;                                                // true when bodies in the game do the walking and call Arrived

        public event Action<Person, string> Moved;                           // person, from where
        public event Action<Person> Began;                                   // started doing something
        public event Action<Person, Person, Chat> Chatted;                   // two people talked
        public event Action<string, Person, string> Happened;                // kind, who, one sentence

        public bool houseOpen = true;                                        // before the house crew arrives, the building is locked
        int nextChats;
        public World(int seed) { rng = new Random(seed); }

        public int Day => (t - 300) / 1440;                                  // a day runs from 5 in the morning to 5 in the morning
        public int Minute => t - Day * 1440;                                 // 300 to 1739
        public string Clock => M.Clock(t);
        public Person Player => people.Values.FirstOrDefault(p => p.isPlayer);
        public float R() => (float)rng.NextDouble();
        public int R(int a, int b) => rng.Next(a, b + 1);
        public IEnumerable<Person> Here => people.Values.Where(p => p.here);
        public IEnumerable<Person> At(string place) => people.Values.Where(p => p.here && p.place == place && p.heading == null);

        public void Note(string kind, Person who, string what) { chronicle.Add(M.Clock(t) + "  " + what); Happened?.Invoke(kind, who, what); }

        public void Tick(int minutes = 1) { for (int i = 0; i < minutes; i++) One(); }

        void One()
        {
            t++;
            foreach (var p in people.Values.ToList())
            {
                if (!p.here) continue;
                Wear(p);
                if (p.isPlayer) continue;
                if (p.heading != null) { if (!embodied && t >= p.arrive) Arrived(p); continue; }
                if (t >= p.until || Called(p)) Choose(p);
            }
            if (t >= nextChats) { nextChats = t + 2; foreach (var g in Here.Where(p => p.heading == null && p.act != "sleep").GroupBy(p => p.place).ToList()) Mingle(g.ToList()); }
            if (t % 60 == 0) Social.Fade(this);
        }

        // Needs climb by themselves. Rates are per minute; a night's sleep, a meal or a shower brings them back down.
        void Wear(Person p)
        {
            bool asleep = p.act == "sleep" || p.act == "nap", gig = p.act == "play";
            if (asleep) p[Need.Sleep] -= .0014f; else p[Need.Sleep] += .00085f + (p.body.drunk > .4f ? .0006f : 0);
            p[Need.Food] += asleep ? .0006f : gig ? .003f : .0017f;
            p[Need.Water] += asleep ? .0008f : gig ? .009f : .0026f;
            p[Need.Toilet] += asleep ? .0011f : .0034f + p.body.drunk * .004f;
            p[Need.Wash] += gig ? .012f : .0006f;
            int near = p.heading == null && p.place != null ? At(p.place).Count() - 1 : 0;
            bool crowded = near > 3;
            p[Need.Quiet] += asleep ? -.004f : crowded ? .0022f * (1.4f - p.traits.warmth) : -.0008f;
            p[Need.Company] += asleep ? 0 : near > 0 ? -.0012f : .0014f * (.5f + p.traits.warmth);
            p[Need.Fun] += gig ? -.01f : .0009f;
            p.body.drunk = Math.Max(0, p.body.drunk - .0028f);
            // The rush: up on stage, then a drop that takes about an hour and a half.
            p.body.rush = gig ? Math.Min(1, p.body.rush + .03f) : Math.Max(0, p.body.rush - .011f);
            if (p.onTour) p.home.missing = M.Clamp(p.home.missing + .00004f * (1.2f - p.home.partnerMood));

            if (p.act != null && Acts.All.TryGetValue(p.act, out var a) && a.max > 0)
            {
                foreach (var g in a.gives) p[g.Key] -= g.Value / a.max;
                if (a.body != null)
                {
                    float v = a.bodyGives / a.max;
                    if (a.body == "voice") p.body.voice = M.Clamp(p.body.voice + v); else if (a.body == "hands") p.body.hands = M.Clamp(p.body.hands + v);
                    else if (a.body == "back") p.body.back = M.Clamp(p.body.back + v); else if (a.body == "drunk") p.body.drunk = M.Clamp(p.body.drunk + v);
                }
            }
            p.mood = M.To(p.mood, Feels(p), .0022f);
        }

        // Where this person's mood is heading, given how they live right now.
        public float Feels(Person p)
        {
            float worst = 0; foreach (var n in p.needs) worst = Math.Max(worst, n);
            float v = .8f - p[Need.Sleep] * .28f - p[Need.Food] * .1f - p[Need.Wash] * .06f - p[Need.Quiet] * .12f - p[Need.Company] * .1f - p[Need.Fun] * .06f - Math.Max(0, worst - .8f) * .4f;
            v -= p.home.missing * .16f + (1 - p.home.partnerMood) * (p.home.partner != null ? .14f : 0) + p.strainInside * .16f + (1 - p.body.health) * .2f;
            v += p.tide + p.body.rush * .42f; if (p.body.rush > .05f && p.body.rush < .35f && p.act != "play") v -= .12f;     // the hole after the show
            int n2 = 0; float w = 0; foreach (var o in Here) if (o != p && o.place == p.place && p.bonds.TryGetValue(o.id, out var b)) { w += b.Warm; n2++; }
            if (n2 > 0) v += w / n2 * .12f;
            return M.Clamp(v, .03f, .98f);
        }

        // Is there somewhere they have to be?
        Item Duty(Person p) => sheet?.items.Where(i => i.act != null && places[i.place] != null && Minute >= i.Start - Lead(p, i) && Minute < i.End && i.Wants(p)).OrderByDescending(i => i.gig).ThenByDescending(i => i.at).FirstOrDefault();
        int Lead(Person p, Item i) => (int)((p.traits.drive - .45f) * 14) + (int)(places.Walk(p.place, i.place) / footMinute);          // some come early, some do not
        bool Called(Person p) { var d = Duty(p); return d != null && p.doing != d.id; }

        void Choose(Person p)
        {
            var d = Duty(p);
            if (d != null)
            {
                if (p[Need.Toilet] > .85f && !d.gig && p.act != "toilet") { Start(p, Acts.All["toilet"], Best(p, "toilet"), "toilet"); return; }
                Start(p, Acts.All[d.act], d.place, d.id, Math.Max(1, d.End - Minute)); return;
            }
            Act best = null; string where = null; float top = float.MinValue; int m = Minute;
            var next = sheet?.items.Where(i => i.act != null && i.Start > m && i.Wants(p)).OrderBy(i => i.Start).FirstOrDefault();
            foreach (var a in Acts.All.Values)
            {
                if (a.work || !a.For(p.role) || (a.busOnly && !p.sleepsOnBus) || m < a.from || m > a.to || (a.tag == "bunk" && !p.sleepsOnBus)) continue;
                if (next != null && a.min > next.Start - m) continue;
                var s = Best(p, a.tag); if (s == null) continue;
                float v = Worth(p, a, s) + R() * .16f; if (v > top) { top = v; best = a; where = s; }
            }
            if (best == null) { p.act = "idle"; p.until = t + 5; return; }
            Start(p, best, where, null, R(best.min, best.max));
        }

        float Worth(Person p, Act a, string where)
        {
            float v = a.pull;
            foreach (var g in a.gives) { float n = p[g.Key]; v += g.Value * n * n * 1.9f; }                                   // a need bites harder as it grows
            if (a.id == "toilet") { float lim = R() < .5f ? .5f : .62f; v = p[Need.Toilet] < lim ? -1 : p[Need.Toilet] * 1.7f; }
            if (a.id == "sleep") { bool night = Minute > M.At("01:30") || Minute < M.At("09:30"); v = p[Need.Sleep] * (night ? 2.4f : .5f) - p.body.rush * 1.2f + (night ? .25f : -.35f); }
            if (a.id == "shower" && p[Need.Wash] < .35f) v -= .5f;
            if (a.id == "beer") v += (sheet?.Get("set") is Item s && Minute > s.End ? .22f : 0) + (p.traits.nerve < .4f ? .06f : 0) - (p.body.drunk > .5f ? .2f : 0) - (p.role == Role.Driver || p.dry ? 2 : 0);
            if (a.id == "call_home") v += p.home.partner == null ? -.1f : p.home.missing * .35f + Math.Min(.3f, (t - p.home.lastCall) / 4320f);
            if (a.together) foreach (var o in At(where)) if (o != p) v += p.To(o.id).Warm * .14f + .02f * p.traits.warmth;       // people go where their people are
            if (a.id == "alone" || a.id == "air") v += (1 - p.mood) * .16f;
            if (p.last.TryGetValue(a.id, out int when) && t - when < a.rest) v -= .75f * (1 - (t - when) / (float)a.rest);
            if ((a.id == "lunch" || a.id == "dinner" || a.id == "breakfast") && p[Need.Food] < .3f) v -= .35f;
            v -= places.Walk(p.place, where) / 60f * .02f;
            int crowd = people.Values.Count(o => o.here && o != p && (o.heading ?? o.place) == where); if (crowd >= places[where].room) v -= a.id == "shower" ? 4 : .5f;       // those on their way count too, and nobody shares a shower
            return v;
        }

        // Nearest place that serves, with room left.
        public string Best(Person p, string tag)
        {
            string b = null; float top = float.MaxValue; bool rolling = sheet != null && Minute >= sheet.busCall + 10;
            foreach (var x in places.With(rolling && tag == "toilet" && p.sleepsOnBus ? "wee" : tag))
            {
                if (x.Has("staff") && p.party != Party.House && p.party != Party.Promoter) continue;
                if (x.zone == "bus" ? !p.sleepsOnBus : rolling && p.sleepsOnBus) continue;            // the bus has left: nobody gets off
                if (!houseOpen && x.zone != "bus" && x.zone != "street") continue;
                if (x.zone == "backstage" && (p.party == Party.Crowd)) continue; if (x.zone == "home" && p.party == Party.Local) continue;      /* neighbours do not walk into your kitchen */
                float c = places.Walk(p.place, x.id) + At(x.id).Count(o => o != p) * 200f / Math.Max(1, x.room) + (At(x.id).Count(o => o != p) >= x.room ? 900 : 0) + R() * 40;
                if (c < top) { top = c; b = x.id; }
            }
            return b;
        }

        public void Start(Person p, Act a, string where, string duty, int length = 0)
        {
            if (where != null && places[where] == null) where = null;                              // nobody gets off a moving bus
            var was = p.place; if (p.act != null) p.last[p.act] = t; p.act = a.id; p.pose = a.pose; p.doing = duty; p.with = null; int walk = places.Walk(p.place, where);
            if (length <= 0) length = R(a.min, a.max);
            if (where != null && where != p.place) { p.heading = where; p.arrive = t + Math.Max(1, (int)((walk + 30) / footMinute)); p.until = duty != null ? Math.Max(p.arrive + 3, t + length) : p.arrive + length; Moved?.Invoke(p, was); }      // a set ends when it ends, however long the walk to the stage was
            else { p.until = t + length; Began?.Invoke(p); }
            if (a.id == "call_home") Call(p);
        }

        public void Arrived(Person p) { if (p.heading == null) return; p.place = p.heading; p.heading = null; if (p.until < t + 2) p.until = t + 2; Began?.Invoke(p); }

        void Call(Person p)
        {
            p.home.lastCall = t; float good = .35f + p.home.partnerMood * .5f + (R() - .5f) * .5f;
            if (good > .5f) { p.home.missing = M.Clamp(p.home.missing - .25f); p.home.partnerMood = M.Clamp(p.home.partnerMood + .12f); p.mood = M.Clamp(p.mood + .06f); }
            else { p.home.partnerMood = M.Clamp(p.home.partnerMood - .06f); p.strainInside = M.Clamp(p.strainInside + .1f); p.mood = M.Clamp(p.mood - .1f); Social.Remember(this, p, null, "The call home went badly.", .6f, -.7f); }
        }

        // People who share a room talk, tease, argue and pass things on.
        void Mingle(List<Person> g)
        {
            if (g.Count < 2) return;
            var a = g[rng.Next(g.Count)]; if (a.isPlayer || a.act == "play" || a.act == "toilet" || a.act == "shower") return;
            var b = g.Where(o => o != a && !o.isPlayer && o.act != "play" && o.act != "toilet" && o.act != "shower").OrderByDescending(o => a.To(o.id).Warm + R() * .7f).FirstOrDefault(); if (b == null) return;
            if (R() > .16f + a.traits.warmth * .3f) return;
            var c = Social.Talk(this, a, b); if (c != null) Chatted?.Invoke(a, b, c);
        }
    }
}
