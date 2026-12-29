using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;

// The situations of a touring life: when they arise, who is caught in them, what can be done, and what it costs hours or days later.
// Situations are data (Situations*.cs, Arcs.cs). This file casts them from the people really present, paces them and keeps the consequences.
namespace DS.Sim
{
    // One line in both languages.
    public struct Duo
    {
        public string en, fr;
        public Duo(string e, string f) { en = e; fr = f; }
        public static implicit operator Duo((string, string) t) => new Duo(t.Item1, t.Item2);
        public string In(bool french) => french ? fr : en;
        public bool Empty => string.IsNullOrEmpty(en);
        public override string ToString() => en;
    }

    // The manner of a choice. People without a player pick by character; nobody ever sees this word.
    public enum Way { Kind, Honest, Work, Social, Joke, Quiet, Easy, Selfish, Rash }

    // see: what is there. say: someone speaks. think: the player's own head. hear: sound. text: on a phone.
    public class Beat { public string who, kind = "see", mark; public Duo text; public string name; public Person person; }   // mark: only if the choice left this mark

    public class Choice
    {
        public Duo label; public Way way; public Action<Moment> then; public Func<Moment, bool> can;
        public List<Beat> after = new List<Beat>();                     // seen or said right away; never a number
        public int mins = 2;                                            // how long it takes
        public string job;                                              // a job in the hands that fits it, if the game has one
    }

    public enum Cast { Near, Comes, Anywhere }                          // here already / walks over / not needed in the room

    public class Part { public string key; public Func<Moment, Person, bool> who; public Func<Moment, Person, float> rank; public Cast mode; public bool optional; }

    // A situation, as written.
    public class Sit
    {
        public string id, source, gist;                                 // source: the incident in the bible; gist: a few plain words for logs and for the mind
        public float size = .3f, tone, weight = 3;                      // size .6 and up is a big one; tone -1 to 1
        public int gap = 7, max = 99, from = 300, to = 1739;            // days before it may come back; times in a tour; minutes of the day
        public string[] where;                                          // place ids, #tags or @zones; null: anywhere awake
        public Func<Moment, bool> when; public List<Part> cast = new List<Part>(); public List<Beat> beats = new List<Beat>(); public List<Choice> choices = new List<Choice>();
        public Action<Moment> prep;                                       // looks things up before the first line
        public Duo others;                                              // how it looks from outside; empty: it only happens to the player
        public Role[] of;                                                // whose trade it belongs to; null: anybody's
        public bool player = true, onstage, asleep, open, wakes; public int first, wait = 12;   // first: on the first day it comes as soon as it can, in this order. open: the game or the phone asks for it, never the director
        public Dictionary<string, Action<Moment>> later = new Dictionary<string, Action<Moment>>();

        public bool Big => size >= .6f; public bool Heavy => tone <= -.5f; public bool AtHome => where != null && Array.Exists(where, x => x.StartsWith("@home") || x.StartsWith("home_")); public bool Urgent => weight >= 30;   // urgent: as soon as it can, on any day
    }

    // A consequence on its way. Plain data, so it can be saved.
    public class Due { public int t; public string sit, key, me, place; public Dictionary<string, string> cast = new Dictionary<string, string>(); }

    // Something the player will notice when they are in the right place.
    public class Notice { public Duo text; public string who, place; public int from, until; }

    public class Past { public string sit, me; public int t; public float size, tone; public int choice; public Dictionary<string, string> cast; }

    // A situation, happening.
    public class Moment
    {
        public Sit sit; public Story story; public Person me; public string mark; public Dictionary<string, Person> cast = new Dictionary<string, Person>(); public string place; public int t;
        public List<Beat> beats = new List<Beat>(); public List<Choice> choices = new List<Choice>(); public Dictionary<string, Duo> words = new Dictionary<string, Duo>();
        public World w => story.w; public Road road => story.road;
        public Person this[string k] => cast.TryGetValue(k, out var p) ? p : null;
        public bool Has(string k) => cast.ContainsKey(k);
        public bool Mine => me.isPlayer;
        public bool Yes(bool ok) { mark = ok ? "yes" : "no"; return ok; }          // whether it worked: picks which lines follow

        // --- What a choice can do. Small steps: a tour is made of many. ---
        public void B(string who, float like, float respect = 0, float trust = 0, float strain = 0)        // how they see me now
        {
            var o = this[who]; if (o == null || o == me) return; Social.Leave(w, o, me, like, respect, trust, strain, like * .25f);
            var b = me.To(o.id); b.known = M.Clamp(b.known + .02f); if (like > 0) b.like = M.Clamp(b.like + like * .35f, -1, 1);
        }
        public void Mem(string who, string en, string fr, float weight, float tone) { var o = this[who]; if (o != null) story.Remember(o, me.id, Say(en, fr), weight, tone, sit.id); }
        public void I(string en, string fr, float weight, float tone, string about = null) => story.Remember(me, about != null ? this[about]?.id : null, Say(en, fr), weight, tone, sit.id);
        public void Need(Need n, float d) => me[n] += d;
        public void Mood(float d) => me.mood = M.Clamp(me.mood + d);
        public void Mood(string who, float d) { var o = this[who]; if (o != null) o.mood = M.Clamp(o.mood + d); }
        public void Load(float d) => me.strainInside = M.Clamp(me.strainInside + d);                        // what they carry and don't say
        public void Load(string who, float d) { var o = this[who]; if (o != null) o.strainInside = M.Clamp(o.strainInside + d); }
        public void Body(string part, float d) => Story.Wear(me, part, d);
        public void Body(string who, string part, float d) { if (this[who] != null) Story.Wear(this[who], part, d); }
        public void Euro(float e) => road.Pay(me, e);
        public void Kitty(float e) => road.kitty += e;
        public void Love(float d) { if (me.home.partner != null) me.home.partnerMood = M.Clamp(me.home.partnerMood + d); }
        public void Tight(float d) => road.Of(me).Tight(d);
        public void Conf(float d) => road.Of(me).Conf(d);
        public void Debt(float hours) => road.Of(me).Sleep(-hours);
        public void Fans(float d) => road.fans = M.Clamp(road.fans + d * (d > 0 ? 1.4f * (1 - road.fans) : 1));
        public void Name(float d) => road.name = M.Clamp(road.name + d, -1, 1);                             // what the trade says about you
        public void Slip(string item, int minutes) { w.sheet?.Slip(item, minutes); }
        public void Flag(string f) => story.flags[f] = w.t;
        public bool Flagged(string f, float days = 999) => story.Flagged(f, days);
        // A party feels it: whoever is in the room fully, the rest hear about it.
        public void All(Party p, float like, float respect, string en = null, string fr = null, float weight = .3f)
        {
            foreach (var o in w.people.Values.Where(o => o.here && o != me && o.party == p).ToList())
            {
                bool there = o.place == me.place && o.heading == null; float k = there ? 1 : .35f;
                Social.Leave(w, o, me, like * k, respect * k, 0, 0, like * .2f * k); if (en != null && there) story.Remember(o, me.id, Say(en, fr), weight, like + respect > 0 ? .5f : -.5f, sit.id);
            }
        }
        public void Crew(float like, float respect, string en = null, string fr = null, float weight = .3f) => All(Party.Crew, like, respect, en, fr, weight);
        public void House(float like, float respect, string en = null, string fr = null, float weight = .3f) { All(Party.House, like, respect, en, fr, weight); All(Party.Promoter, like, respect); }
        public void Band(float like, float respect, string en = null, string fr = null, float weight = .3f) => All(Party.Band, like, respect, en, fr, weight);
        public void Supp(float like, float respect, string en = null, string fr = null, float weight = .3f) => All(Party.Support, like, respect, en, fr, weight);

        // --- Later ---
        public void Then(string key, int minutes) { var d = new Due { t = w.t + minutes, sit = sit.id, key = key, me = me.id, place = place }; foreach (var c in cast) d.cast[c.Key] = c.Value.id; story.due.Add(d); }
        public void At(string key, string clock, int days = 0) { int m = M.At(clock) - w.Minute; if (m <= 0 && days == 0) m += 1440; Then(key, m + days * 1440); }
        // The player only: something they come to see or hear by themselves. who: needs that person near. place: needs to be there.
        public void Notice(string en, string fr, string who = null, string at = null, int hours = 16) { if (Mine) story.notices.Add(new Notice { text = Say(en, fr), who = who != null ? this[who]?.id : null, place = at, from = w.t, until = w.t + hours * 60 }); }
        public void Text(string from, string en, string fr) { if (Mine) road.phone.Get(from, Say(en, fr)); }
        public Duo Say(string en, string fr) => new Duo(story.Fill(this, en, false), story.Fill(this, fr, true));
    }

    public class Story
    {
        public World w; public Road road; public static readonly Dictionary<string, Sit> All = new Dictionary<string, Sit>();

        // State. Everything below is plain data.
        public List<Past> past = new List<Past>(); public List<Due> due = new List<Due>(); public List<Notice> notices = new List<Notice>(); public Dictionary<string, int> flags = new Dictionary<string, int>();
        public int quiet, calm, npcQuiet, nextTry, dayQuota = 14, dayCount, dayOf = -1; public bool opening = true, waking;
        public float dread;                                              // how much bad has happened lately; it fades within a day or two

        public Moment now; public bool hold;                             // now: waiting for the player. hold: the game is busy with something else
        Moment coming; int comingUntil;
        public Func<Moment, int> auto;                                   // answers for the player (tests, or skipping time)

        public event Action<Moment> Opened;                              // show beats, then the choices
        public event Action<Moment, Choice> Closed;                      // show choice.after
        public event Action<Duo, Person, string> Seen;                   // one line the player notices: text, about whom, kind ("notice" or "others")
        public event Action<Moment, Choice> Between;                     // resolved among the others, in the player's sight or not

        static Story()
        {
            Acts.All["talk"] = new Act { id = "talk", tag = "none", pose = "stand", says = "is talking", who = new Role[0], min = 4, max = 9 };
            Situations.Write(); SituationsDay.Write(); SituationsShow.Write(); SituationsRoad.Write(); SituationsCrew.Write(); Arcs.Write();
        }

        public Story(Road r) { road = r; w = r.w; }
        public bool Flagged(string f, float days = 999) => flags.TryGetValue(f, out int at) && w.t - at <= days * 1440;
        public int Since(string f) => flags.TryGetValue(f, out int at) ? (w.t - at) / 1440 : 999;

        // ---------------------------------------------------------------- the clock

        public void Tick()
        {
            if (w.Day != dayOf) Dawn();
            for (int i = due.Count - 1; i >= 0; i--) if (due[i].t <= w.t) { var d = due[i]; due.RemoveAt(i); Land(d); }
            if (w.t % 60 == 0) dread *= .955f;
            var me = w.Player; if (waking && me != null && me.here && !Asleep(me) && now == null && w.Minute >= 400) { waking = false; if (w.Minute < 840) { var m = new Moment { story = this, me = me }; var d = Lines.Dawn(road); Seen?.Invoke(m.Say(d.en, d.fr), null, "dawn"); } }
            Notices();
            if (now != null) { if (now.t + now.sit.wait <= w.t || (now.sit.where != null && !Fits(now.sit.where, now.me.place) && w.t - now.t > 2)) Leave(); }
            else if (coming != null) Await();
            else Direct();
            if (w.t >= npcQuiet) Others();
        }

        void Dawn()
        {
            bool firstDay = dayOf < 0; dayOf = w.Day; dayCount = 0; double r = w.R();
            // Some days nothing happens, and that is the day.
            dayQuota = firstDay ? 19 : r < .24 ? w.R(2, 4) : r < .8 ? w.R(5, 7) : w.R(8, 10); if (road.Stop.kind == "off") dayQuota = Math.Min(dayQuota, 5);
            if (!firstDay) opening = false; waking = !firstDay && road.phase != Phase.After; npcQuiet = Math.Max(npcQuiet, w.t + 150); past.RemoveAll(p => w.t - p.t > 1440 * 60);
        }

        void Notices()
        {
            if (w.t % 4 != 0 || notices.Count == 0 || now != null) return; var me = w.Player; if (me == null || Asleep(me)) return; notices.RemoveAll(n => n.until < w.t);
            var x = notices.FirstOrDefault(n => n.from <= w.t && (n.place == null || Fits(new[] { n.place }, me.place)) && (n.who == null || w.people.TryGetValue(n.who, out var p) && p.here && p.place == me.place && p.heading == null));
            if (x != null) { notices.Remove(x); Seen?.Invoke(x.text, x.who != null ? w.people[x.who] : null, "notice"); }
        }

        void Land(Due d)
        {
            if (!All.TryGetValue(d.sit, out var s) || !s.later.TryGetValue(d.key, out var act) || !w.people.TryGetValue(d.me, out var me)) return;
            var m = new Moment { sit = s, story = this, me = me, place = d.place, t = w.t }; foreach (var c in d.cast) if (w.people.TryGetValue(c.Value, out var p)) m.cast[c.Key] = p; act(m);
        }

        // ---------------------------------------------------------------- the player's situations

        void Direct()
        {
            var me = w.Player; if (me == null || !me.here || hold) return;
            if (opening && w.t >= quiet)
            {
                foreach (var s in All.Values.Where(s => s.first > 0 && !s.open && !Lately(s)).OrderBy(s => s.first)) if (Try(s, me)) return;
            }
            if (w.t >= quiet && w.t >= calm - 10) foreach (var s in All.Values) if (s.Urgent && !s.open && s.player && !Lately(s) && Bearable(s) && Try(s, me)) return;
            if (w.t < quiet || w.t < calm || w.t < nextTry) return; nextTry = w.t + 4;
            bool stage = OnStage(me); if (dayCount >= dayQuota && !stage) return;
            float hush = (w.t - Math.Max(quiet, calm)) / 60f, go = stage ? .13f : .16f + hush * .13f; if (w.R() > go) return;
            var can = new List<(Sit, float)>(); foreach (var s in All.Values) { if (s.open || !s.player || Lately(s) || !Bearable(s) || !InTime(s) || !Room(s, me)) continue; float v = s.weight * Lean(s); if (v > 0) can.Add((s, v)); }
            for (int tries = 0; tries < 6 && can.Count > 0; tries++) { var s = Draw(can); if (Try(s, me)) return; can.RemoveAll(c => c.Item1 == s); }
        }

        Sit Draw(List<(Sit, float)> l) { float sum = l.Sum(x => x.Item2), r = w.R() * sum; foreach (var x in l) { r -= x.Item2; if (r <= 0) return x.Item1; } return l[l.Count - 1].Item1; }

        // What has not been seen comes first; the wall makes quarrels likelier; after a bad day the road is kinder.
        float Lean(Sit s)
        {
            float v = past.Any(p => p.sit == s.id) ? .55f : 1; if (road.phase == Phase.Wall && s.tone < -.1f) v *= 1.5f; if ((road.phase == Phase.Honeymoon || road.phase == Phase.Tunnel) && s.tone > .2f) v *= 1.4f;
            if (dread > .5f) v *= s.tone > 0 ? 1.6f : s.tone < -.2f ? .4f : 1; return v;
        }

        // Never the same twice within a week, never beyond its count for the tour.
        public bool Lately(Sit s)
        {
            int n = 0; foreach (var p in past) { if (p.sit != s.id) continue; n++; if ((w.t - 300) / 1440 - (p.t - 300) / 1440 < s.gap) return true; }
            return n >= s.max;
        }

        // Never two big ones at once, never misery on misery.
        public bool Bearable(Sit s)
        {
            foreach (var p in past)
            {
                int ago = w.t - p.t; if (s.Big && p.size >= .6f && ago < 300) return false; if (s.Heavy && p.tone <= -.5f && ago < 600) return false;
            }
            return s.Urgent || !(s.tone <= -.3f && dread > .9f);
        }

        public bool InTime(Sit s) { int m = w.Minute; return s.from <= s.to ? m >= s.from && m <= s.to : m >= s.from || m <= s.to; }

        // Is the person in a state and a place for it?
        bool Room(Sit s, Person me)
        {
            if (road.phase == Phase.After != s.AtHome) return false; if (s.of != null ? !me.isPlayer || Array.IndexOf(s.of, me.role) < 0 : me.isPlayer && !Craft.Plays(me) && SituationsCrew.Players.Contains(s.id)) return false;
            bool stage = OnStage(me); if (s.onstage != stage || me.heading != null) return false; if (!s.asleep && Asleep(me)) return false; if (me.act == "toilet" || me.act == "shower") return false;
            return s.where == null || Fits(s.where, me.place);
        }

        public bool Fits(string[] where, string place)
        {
            var p = w.places[place]; if (p == null) return false;
            foreach (var x in where) if (x[0] == '#' ? p.Has(x.Substring(1)) : x[0] == '@' ? p.zone == x.Substring(1) : p.id == x) return true; return false;
        }

        public bool OnStage(Person p) { var s = w.sheet?.Get(p.party == Party.Support ? "support" : "set"); return s != null && p.party != Party.Crew && w.Minute >= s.Start && w.Minute < s.End && s.Wants(p); }
        static bool Asleep(Person p) => p.act == "sleep" || p.act == "nap";
        bool Free(Person p) => p.here && p.heading == null && !Asleep(p) && p.act != "toilet" && p.act != "shower";
        bool Busy(Person p) { var i = w.sheet?.items.FirstOrDefault(x => x.id == p.doing); return i != null && (i.gig || i.act == "drive" || i.act == "mix" || i.act == "monitors" || i.act == "tickets" || i.act == "guard" || i.act == "sell"); }

        Moment Set(Sit s, Person me, bool canCome)
        {
            var m = new Moment { sit = s, story = this, me = me, place = me.place, t = w.t };
            foreach (var part in s.cast)
            {
                bool onStage = OnStage(me);
                var l = w.people.Values.Where(p => p != me && (p.here || part.mode == Cast.Anywhere && road.phase == Phase.After) && !p.isPlayer && !m.cast.ContainsValue(p) && (part.mode == Cast.Anywhere || (p.place == me.place && Free(p)) || onStage && Around(p) || part.mode == Cast.Comes && canCome && (Free(p) || s.wakes && p.heading == null && p.role != Role.Driver) && !Busy(p) && w.places.Walk(p.place, me.place) < 260) && part.who(m, p)).ToList();
                if (l.Count == 0) { if (part.optional) continue; return null; }
                m.cast[part.key] = l.OrderByDescending(p => (p.place == me.place ? .5f : 0) + (part.rank != null ? part.rank(m, p) : 0) + w.R() * .5f).First();
            }
            return s.when == null || s.when(m) ? m : null;
        }
        bool Around(Person p) => new[] { "stage", "mons", "wings", "foh", "pit" }.Contains(p.place);

        bool Try(Sit s, Person me)
        {
            if (!InTime(s) || !Room(s, me)) return false; var m = Set(s, me, true); if (m == null) return false;
            var away = m.cast.Where(c => s.cast.First(x => x.key == c.Key).mode == Cast.Comes && c.Value.place != me.place && !OnStage(me)).Select(c => c.Value).ToList();
            if (away.Count == 0) { Open(m); return true; }
            foreach (var p in away) w.Start(p, Acts.All["talk"], me.place, null, 9);
            coming = m; comingUntil = w.t + 7; return true;
        }

        void Await()
        {
            var m = coming; bool all = m.cast.All(c => m.sit.cast.First(x => x.key == c.Key).mode == Cast.Anywhere || c.Value.place == m.me.place && c.Value.heading == null);
            if (all && Room(m.sit, m.me) && !Lately(m.sit)) { coming = null; m.place = m.me.place; m.t = w.t; if (m.sit.when == null || m.sit.when(m)) Open(m); }
            else if (w.t > comingUntil || m.me.place != m.place) { coming = null; if (!opening) quiet = Math.Max(quiet, w.t + 6); }
        }

        // The game or the phone asks for one: a call home, for instance.
        public bool Open(string id) { var me = w.Player; if (me == null || !me.here || now != null || me.act == "play" || me.act == "shower" || me.act == "toilet" || !All.TryGetValue(id, out var s)) return false; var m = Set(s, me, false); if (m == null) return false; Open(m); return true; }

        void Open(Moment m)
        {
            var s = m.sit; s.prep?.Invoke(m); m.beats = s.beats.Where(b => Speakable(m, b)).Select(b => Voice(m, b)).Where(b => !b.text.Empty).ToList(); m.choices = s.choices.Where(c => c.can == null || c.can(m)).ToList();
            foreach (var p in m.cast.Values) if (p.place == m.me.place && p.heading == null) { p.until = Math.Max(p.until, w.t + 6); p.with = m.me.id; }
            if (!s.open) dayCount++; now = m; Opened?.Invoke(m); if (auto != null && now == m) Choose(Math.Max(0, auto(m)));
        }

        static bool Speakable(Moment m, Beat b) { if (b.who != null && b.who != "me" && b.who != "P" && !m.Has(b.who)) return false; if (b.mark != null && b.mark != m.mark) return false; if (m.me.home.partner == null && (b.who == "P" || b.text.en.Contains("{P}") || b.text.en.Contains("{P?"))) return false; return !Missing(m, b.text.en); }
        static bool Missing(Moment m, string s) { foreach (var p in m.sit.cast) if (p.optional && !m.Has(p.key) && (s.Contains("{" + p.key + "}") || s.Contains("{" + p.key + "?"))) return true; return false; }
        Beat Voice(Moment m, Beat b) { var p = b.who == "me" ? m.me : b.who != null ? m[b.who] : null; return new Beat { who = b.who, kind = b.kind, text = m.Say(b.text.en, b.text.fr), person = p, name = p != null ? p.Short : b.who == "P" ? m.me.home.partner : null }; }
        public Duo Label(Moment m, Choice c) => m.Say(c.label.en, c.label.fr);
        public List<Beat> After(Moment m, Choice c) => c.after.Where(b => Speakable(m, b)).Select(b => Voice(m, b)).ToList();

        public void Choose(int i) { var m = now; if (m == null) return; if (i >= m.choices.Count) { Leave(); return; } Do(m, m.choices[i]); }

        // Walking away, or never answering, is an answer: the one that costs nothing now.
        public void Leave() { var m = now; if (m == null) return; var c = m.choices.LastOrDefault(x => x.way == Way.Easy); Do(m, c); }

        // You just walked off. Nobody chose anything: the moment goes by.
        public void Pass() { var m = now; if (m != null) Do(m, null); }

        void Do(Moment m, Choice c)
        {
            now = null; Log(m, c); c?.then?.Invoke(m); var s = m.sit; int took = c != null ? c.mins : 0;
            quiet = w.t + took + (opening && s.first > 0 && s.first < 20 ? w.R(2, 4) : s.Big ? w.R(85, 160) : s.size > .4f ? w.R(35, 70) : w.R(14, 40)); calm = Math.Max(quiet, w.t + took + w.R(14, 40)); if (s.onstage) quiet = calm = w.t + w.R(13, 24); if (s.open) quiet = Math.Max(quiet, w.t + 8);
            Closed?.Invoke(m, c);                                               /* c is null when nobody chose: the moment has gone by */
        }

        void Log(Moment m, Choice c)
        {
            var s = m.sit; var h = new Past { sit = s.id, me = m.me.id, t = w.t, size = s.size, tone = m.Mine ? s.tone : s.tone * .6f, choice = c == null ? -1 : m.choices.IndexOf(c), cast = m.cast.ToDictionary(k => k.Key, k => k.Value.id) }; past.Add(h);
            if (m.Mine && s.tone < 0) dread += -s.tone * (.35f + s.size);
        }

        // ---------------------------------------------------------------- among themselves

        void Others()
        {
            npcQuiet = w.t + w.R(70, 170); int m = w.Minute; if (m < M.At("08:30")) return;
            var busy = w.people.Values.Where(p => p.here && !p.isPlayer && p.onTour && p.role != Role.Driver && Free(p) && p.place != null).OrderBy(p => w.R()).Take(5).ToList(); var me = w.Player;
            foreach (var p in busy)
            {
                var can = new List<(Sit, float)>();
                foreach (var s in All.Values) { if (s.others.Empty || s.open || coming != null && coming.sit == s || now != null && now.sit == s || Lately(s) || !InTime(s) || !Room(s, p) || opening && s.first > 0 || s.Big && !Bearable(s)) continue; can.Add((s, s.weight * Lean(s) * (s.player ? .6f : 1.3f))); }
                for (int tries = 0; tries < 3 && can.Count > 0; tries++)
                {
                    var s = Draw(can); can.RemoveAll(c => c.Item1 == s); var x = Set(s, p, false); if (x == null || x.cast.Values.Any(c => c.isPlayer)) continue; s.prep?.Invoke(x);
                    x.choices = s.choices.Where(c => c.can == null || c.can(x)).ToList(); var pick = x.choices.OrderByDescending(c => Likely(p, c.way) + w.R() * .5f).FirstOrDefault(); if (pick == null) continue;
                    Log(x, pick); pick.then?.Invoke(x); var line = x.Say(s.others.en, s.others.fr); w.Note("story", p, line.en); Between?.Invoke(x, pick);
                    if (me != null && me.here && me.place == x.place && !Asleep(me) && me.heading == null && now == null) Seen?.Invoke(line, p, "others");
                    return;
                }
            }
        }

        // What someone is likely to do, by character and by how the day has treated them.
        public static float Likely(Person p, Way way)
        {
            var t = p.traits; float tired = p[Need.Sleep], low = 1 - p.mood;
            switch (way)
            {
                case Way.Kind: return .2f + t.warmth * .9f - tired * .25f - low * .2f;
                case Way.Honest: return .2f + t.nerve * .45f + (1 - t.pride) * .35f;
                case Way.Work: return .1f + t.drive * .8f - tired * .25f;
                case Way.Social: return .15f + t.warmth * .4f + p.mood * .35f - p[Need.Quiet] * .4f;
                case Way.Joke: return t.wit * .75f + p.mood * .25f - .15f;
                case Way.Quiet: return .3f + (1 - t.warmth) * .3f + p[Need.Quiet] * .3f;
                case Way.Easy: return .3f + (1 - t.drive) * .5f + tired * .25f;
                case Way.Selfish: return .05f + (1 - t.warmth) * .5f + t.pride * .25f + tired * .2f;
                default: return t.temper * (.35f + low * .8f) + p.body.drunk * .3f;
            }
        }

        // ---------------------------------------------------------------- shared tools

        public void Remember(Person p, string who, Duo what, float weight, float tone, string kind = null)
        {
            Social.Remember(w, p, who, what.en, weight, tone); var m = p.memory.LastOrDefault(x => x.who == who && x.what == what.en); if (m == null) return; m.fr = what.fr; m.kind = kind ?? m.kind; m.keep |= weight >= .85f;      // the heavy ones are still told next year
        }

        public static void Wear(Person p, string part, float d)
        {
            var b = p.body;
            switch (part) { case "voice": b.voice = M.Clamp(b.voice + d); break; case "hands": b.hands = M.Clamp(b.hands + d); break; case "back": b.back = M.Clamp(b.back + d); break; case "ears": b.ears = M.Clamp(b.ears + d); break; case "health": b.health = M.Clamp(b.health + d); break; case "drunk": b.drunk = M.Clamp(b.drunk + d); break; }
        }

        // {A} a name. {A?he|she} by that person's gender; third form for a partner who is neither. {P} the partner. {city} and the rest: the road.
        public string Fill(Moment m, string s, bool fr)
        {
            if (s == null) return null; if (s.IndexOf('{') < 0) return fr ? Tie(s) : s; var b = new StringBuilder(); int i = 0;
            while (i < s.Length)
            {
                if (s[i] != '{') { b.Append(s[i++]); continue; }
                int j = s.IndexOf('}', i); string k = s.Substring(i + 1, j - i - 1); i = j + 1; int q = k.IndexOf('?');
                if (q >= 0) { var forms = k.Substring(q + 1).Split('|'); int g = Gender(m, k.Substring(0, q)); b.Append(forms[g < forms.Length ? g : 0]); continue; }
                string v = Word(m, k, fr) ?? ""; if (v.IndexOf('{') >= 0) v = Fill(m, v, fr); if (fr && v.Length > 0 && "AEIOUYÉÈÊÎaeiouéèêî".IndexOf(v[0]) >= 0) Elide(b); b.Append(v);
            }
            return fr ? Tie(b.ToString()) : b.ToString();
        }
        static string Tie(string s) => s.Replace(" ?", "\u00a0?").Replace(" !", "\u00a0!").Replace(" :", "\u00a0:").Replace(" ;", "\u00a0;");
        static void Elide(StringBuilder b) { int n = b.Length; if (n < 3 || b[n - 1] != ' ' || b[n - 2] != 'e') return; bool de = b[n - 3] == 'd', que = n > 3 && b[n - 3] == 'u' && b[n - 4] == 'q'; bool start = de && (n == 3 || !char.IsLetter(b[n - 4])) || que; if (start) { b.Length = n - 2; b.Append('\''); } }

        int Gender(Moment m, string k) { if (k == "me") return m.me.look.woman ? 1 : 0; if (k == "P") return road.phone.love.gender; var p = m[k]; return p != null && p.look.woman ? 1 : 0; }
        string Word(Moment m, string k, bool fr)
        {
            if (k == "me") return m.me.Short; if (k == "P") return m.me.home.partner; if (m.cast.TryGetValue(k, out var p)) return p.Short; if (m.words.TryGetValue(k, out var d)) return d.In(fr); return road.Word(k, fr);
        }
    }

    // The words a situation is written with. Kept apart so that the situations read like a page and not like code.
    public static class Write
    {
        public static Sit S(string id, string source, string gist, float weight, float size, float tone)
        {
            var s = new Sit { id = id, source = source, gist = gist, weight = weight, size = size, tone = tone }; Story.All[id] = s; return s;
        }
        public static Sit At(this Sit s, string where) { s.where = where.Split(' '); return s; }
        public static Sit Between(this Sit s, string a, string b) { s.from = M.At(a); s.to = M.At(b); return s; }
        public static Sit If(this Sit s, Func<Moment, bool> f) { var was = s.when; s.when = was == null ? f : m => was(m) && f(m); return s; }
        public static Sit Gap(this Sit s, int days) { s.gap = days; return s; }
        public static Sit Max(this Sit s, int times) { s.max = times; return s; }
        public static Sit First(this Sit s, int order) { s.first = order; return s; }
        public static Sit Wait(this Sit s, int minutes) { s.wait = minutes; return s; }
        public static Sit Asleep(this Sit s) { s.asleep = true; return s; }
        public static Sit Onstage(this Sit s) { s.onstage = true; return s; }
        public static Sit Wakes(this Sit s) { s.wakes = true; return s; }                          // somebody who cannot sleep may come down for it
        public static Sit OnAsk(this Sit s) { s.open = true; s.gap = 0; return s; }
        public static Sit NpcOnly(this Sit s) { s.player = false; return s; }
        public static Sit Others(this Sit s, string en, string fr) { s.others = new Duo(en, fr); return s; }

        public static Sit Near(this Sit s, string key, Func<Moment, Person, bool> who, Func<Moment, Person, float> rank = null) { s.cast.Add(new Part { key = key, who = who, rank = rank }); return s; }
        public static Sit Comes(this Sit s, string key, Func<Moment, Person, bool> who, Func<Moment, Person, float> rank = null) { s.cast.Add(new Part { key = key, who = who, rank = rank, mode = Cast.Comes }); return s; }
        public static Sit Someone(this Sit s, string key, Func<Moment, Person, bool> who, Func<Moment, Person, float> rank = null) { s.cast.Add(new Part { key = key, who = who, rank = rank, mode = Cast.Anywhere }); return s; }
        public static Sit Maybe(this Sit s, string key, Func<Moment, Person, bool> who, Func<Moment, Person, float> rank = null) { s.cast.Add(new Part { key = key, who = who, rank = rank, optional = true }); return s; }

        public static Sit Also(this Sit s, string key, Func<Moment, Person, bool> who) { s.cast.Add(new Part { key = key, who = who, mode = Cast.Anywhere, optional = true }); return s; }

        static Sit Add(Sit s, string who, string kind, string en, string fr) { var b = new Beat { who = who, kind = kind, text = new Duo(en, fr) }; if (s.choices.Count > 0) s.choices[s.choices.Count - 1].after.Add(b); else s.beats.Add(b); return s; }
        // Before the first choice these set the scene; after a choice they are what comes of it right away.
        public static Sit See(this Sit s, string en, string fr) => Add(s, null, "see", en, fr);
        public static Sit Hear(this Sit s, string en, string fr) => Add(s, null, "hear", en, fr);
        public static Sit Think(this Sit s, string en, string fr) => Add(s, "me", "think", en, fr);
        public static Sit Says(this Sit s, string who, string en, string fr) => Add(s, who, "say", en, fr);
        public static Sit Text(this Sit s, string who, string en, string fr) => Add(s, who, "text", en, fr);

        // The line before this one is only for when it worked, or when it did not.
        public static Sit Yes(this Sit s) { var a = s.choices[s.choices.Count - 1].after; a[a.Count - 1].mark = "yes"; return s; }
        public static Sit No(this Sit s) { var a = s.choices[s.choices.Count - 1].after; a[a.Count - 1].mark = "no"; return s; }
        public static Sit Prep(this Sit s, Action<Moment> f) { s.prep = f; return s; }

        public static Sit Do(this Sit s, Way way, string en, string fr, Action<Moment> then = null, int mins = 2, string job = null) { s.choices.Add(new Choice { label = new Duo(en, fr), way = way, then = then, mins = mins, job = job }); return s; }
        public static Sit Can(this Sit s, Func<Moment, bool> f) { s.choices[s.choices.Count - 1].can = f; return s; }
        public static Sit Later(this Sit s, string key, Action<Moment> then) { s.later[key] = then; return s; }

        // Who may be cast.
        public static bool Crew(Moment m, Person p) => p.party == Party.Crew;
        public static bool Band(Moment m, Person p) => p.party == Party.Band;
        public static bool Supp(Moment m, Person p) => p.party == Party.Support;
        public static bool House(Moment m, Person p) => p.party == Party.House;
        public static bool OnBus(Moment m, Person p) => p.sleepsOnBus && p.role != Role.Driver;
        public static bool Mates(Moment m, Person p) => p.party == Party.Band || p.party == Party.Crew;
        public static Func<Moment, Person, bool> Is(params string[] ids) => (m, p) => Array.IndexOf(ids, p.id) >= 0;
        public static Func<Moment, Person, bool> Who(params Role[] r) => (m, p) => Array.IndexOf(r, p.role) >= 0;
        public static float Close(Moment m, Person p) => p.To(m.me.id).Warm + p.To(m.me.id).trust;
        public static float Low(Moment m, Person p) => 1 - p.mood;
        // Does a joke land on this person, today?
        public static bool Lands(Moment m, string who, float hard = .34f) { var o = m[who]; if (o == null) return true; return o.mood * .5f + o.traits.warmth * .2f + o.To(m.me.id).Warm * .5f + (m.me.traits.wit - .5f) * .2f + (m.w.R() - .5f) * .35f > hard; }
    }
}
