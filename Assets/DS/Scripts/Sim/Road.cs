using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;

// The tour beyond one day. One World lives through all of it: the places and the day sheet change every morning at five, the people carry on.
namespace DS.Sim
{
    public enum Phase { Chaos, Honeymoon, Groove, Wall, Tunnel, Last, After }

    // What weeks on the road do to one person. Hours of sleep owed, a cold, how well they play, how sure they are of it.
    public class Toll
    {
        public float debt = 2, tight = .45f, conf = .55f, booze = .1f, wave, lift, sick, avg = .55f; public int sickDays, low, lowBest, away; public bool immune; float sum; int n;
        public void Sleep(float hours) => debt = Math.Max(0, Math.Min(25, debt - hours));
        public void Tight(float d) => tight = M.Clamp(tight + d); public void Conf(float d) => conf = M.Clamp(conf + d);
        public void Sample(float mood) { sum += mood; n++; }
        // A day is over: was it a low one? Two good days are needed to undo one bad one's count.
        public void Close() { avg = n > 0 ? sum / n : avg; sum = 0; n = 0; low = avg < .42f ? low + 1 : Math.Max(0, low - 1); lowBest = Math.Max(lowBest, low); lift *= .88f; }
    }

    public class Road
    {
        public World w; public Story story; public Phone phone; public string band, support = "Saltmarrow";
        public List<Stop> route; public int at; public Dictionary<string, Toll> toll = new Dictionary<string, Toll>(); public Dictionary<string, Arc> arcs = new Dictionary<string, Arc>();
        public Dictionary<string, Person> met = new Dictionary<string, Person>();     // everyone we ever worked with, with what they remember
        public Dictionary<string, List<string>> houses = new Dictionary<string, List<string>>(); // who works in which room
        public List<string> freelance = new List<string>(), Mates = new List<string>(); public Dictionary<string, int> birthdays = new Dictionary<string, int>();
        public float euros = 212.4f, kitty = -4000, fans = .5f, name, perHead = 9, lastHouse; public bool thrift; public string over; int endDay = -1; Stop none; public int chapter;       /* 0 on tour, 1 at home, 2 the summer, 3 all of it is over */

        public event Action<Stop> Morning;                       // a new day has begun: load its venue
        public Watch watch = new Watch();                        // what the player has done of their own trade today
        public event Action<string> Finished;                    // the player's tour is over: "end" or "home"

        // ---------------------------------------------------------------- beginning

        // Opens on Friday 12 March 2027 at half past six in the morning, rue Boyer. Call Step once a minute instead of World.Tick.
        public static Road Start(int seed, Person player, string band, Love love = null)
        {
            var r = new Road { band = band, w = Maroquinerie.Start(seed, player, band), route = Route.Spring(), at = 2 }; var w = r.w; r.none = r.route[2]; w.dayNumber = r.Day;
            foreach (var s in r.route) if (s.kind == "club" && s.sold == 0) { float full = (s.date.DayOfWeek == DayOfWeek.Friday || s.date.DayOfWeek == DayOfWeek.Saturday ? .74f : .5f) + (w.R() - .4f) * .6f; s.sold = Math.Min(s.cap, (int)(s.cap * M.Clamp(full, .22f, 1))); }
            r.route[2].sold = w.show.sold; r.route[r.route.Count - 1].sold = 471; r.Fit(w.sheet);
            foreach (var p in w.people.Values.ToList()) if (p.onTour) { r.Of(p); if (!p.isPlayer) r.Mates.Add(p.id); }
            foreach (var p in w.people.Values.Where(p => p.party == Party.House || p.party == Party.Promoter || p.party == Party.Local).ToList()) { r.met[p.id] = p; r.In("La Maroquinerie", p.id); } r.freelance.AddRange(new[] { "lucile", "diane", "yanis" });
            if (w.people.TryGetValue("gareth", out var g)) g.dry = true;      // eleven years without a drink. Nobody makes a thing of it
            var born = w.people.Values.Where(p => p.sleepsOnBus && !p.isPlayer && p.role != Role.Driver).OrderBy(p => w.R()).Take(3).ToList(); int[] days = { w.R(6, 12), w.R(14, 21), w.R(24, 32) }; for (int i = 0; i < born.Count; i++) r.birthdays[born[i].id] = days[i];
            r.story = new Story(r); r.phone = new Phone(r) { love = love ?? r.Invent() }; Arcs.Begin(r); r.phone.LastNight(); w.Began += r.Entrance; return r;
        }

        Love Invent() => new Love { temper = Love.Tempers[w.rng.Next(4)], life = Love.Lives[w.rng.Next(5)], gender = w.Player != null && w.Player.look.woman ? w.R() < .75f ? 0 : 1 : w.R() < .8f ? 1 : 0, kid = "Zoé" };
        void Fit(DaySheet d) { d.drive = Stop.city + " to " + Tonight.city + ", " + Tonight.km + " km, about " + Tonight.Hours + " h"; var i = d.Get("drive"); if (i != null) { i.dur = Tonight.Hours * 60; i.title = d.drive; } }
        void In(string venue, string id) { if (!houses.TryGetValue(venue, out var l)) houses[venue] = l = new List<string>(); if (!l.Contains(id)) l.Add(id); }

        // ---------------------------------------------------------------- where we are

        public Stop Stop => at < route.Count ? route[at] : none; public Stop Tonight => at + 1 < route.Count ? route[at + 1] : none; public Stop Passed => at > 0 && at - 1 < route.Count ? route[at - 1] : none; public Stop Before => Stop.kind == "festival" ? away : at > 0 ? route[at - 1] : none; static readonly Stop away = new Stop { city = "home", cityFr = "la maison", venue = "Home", country = "France" };
        public int Day => at + 1; public int After => endDay < 0 ? 0 : w.Day - endDay; public DateTime Date => endDay >= 0 ? Stop.date.AddDays(Math.Max(0, After - 1)) : Stop.date; public int Weekday => ((int)Date.DayOfWeek + 6) % 7 + 1; public string City => Stop.city; public bool Last => Stop.kind == "club" && at == route.Count - 1 && endDay < 0;
        public Phase phase => endDay >= 0 ? Phase.After : Day <= 4 ? Phase.Chaos : Day <= 10 ? Phase.Honeymoon : Day <= 15 ? Phase.Groove : Day <= 23 ? Phase.Wall : Day <= 30 ? Phase.Tunnel : Phase.Last;
        public bool Rolling { get { int m = w.Minute; var d = w.sheet?.Get("drive"); return d != null && m > d.at + 5 && m < d.at + d.dur || m < Stop.arrive && Stop.arrive > 300 && endDay < 0 && !fromHotel; } }
        bool fromHotel;
        public int Sick => w.people.Values.Count(p => p.sleepsOnBus && p.body.health < .82f);
        public Toll Of(Person p) { if (!toll.TryGetValue(p.id, out var x)) toll[p.id] = x = new Toll { debt = 1 + w.R() * 3, tight = .4f + w.R() * .12f, conf = .45f + w.R() * .25f, booze = p.dry || p.role == Role.Driver ? 0 : w.R() * .22f }; return x; }
        public bool Birthday(Person p) => birthdays.TryGetValue(p.id, out int d) && d == Day;
        public Duo Pick(int n, params Duo[] of) => of[Math.Abs(n) % of.Length];

        public void Pay(Person p, float e) { if (p.isPlayer) euros += e; else p.home.money = M.Clamp(p.home.money + e / 900); }
        public void Toward(string id, Person me, float like, float respect, float trust = 0, float strain = 0) { if (w.people.TryGetValue(id, out var p) && p != me) Social.Leave(w, p, me, like, respect, trust, strain, like * .2f); }
        public void Crewed(Person me, float like, float respect) { foreach (var p in w.people.Values.Where(p => p.party == Party.Crew && p != me).ToList()) Social.Leave(w, p, me, like, respect, 0, 0, 0); }
        public float House(Person me, int back) => lastHouse;
        // How well somebody is held by the people around them: their three best bonds, and yours.
        public float Toward(Person p) { var l = w.people.Values.Where(o => o != p && o.sleepsOnBus).Select(o => p.To(o.id).Warm).OrderByDescending(x => x).Take(3).ToList(); var me = w.Player; return (l.Count > 0 ? l.Average() : 0) * .55f + (me != null ? (p.To(me.id).Warm + Math.Max(0, p.To(me.id).respect) * .4f) * .45f : 0); }
        public float Between(string id, Party party) { if (!w.people.TryGetValue(id, out var p)) return 0; var l = w.people.Values.Where(o => o != p && o.party == party && o.sleepsOnBus).ToList(); return l.Count == 0 ? 0 : l.Average(o => (p.To(o.id).Warm + o.To(p.id).Warm) * .5f); }
        public void Ease(string id, float d) { if (arcs.TryGetValue(id, out var a)) a.load = M.Clamp(a.load - d); }
        public void Friend(string id) { if (!freelance.Contains(id)) freelance.Add(id); }
        public void Tell(Duo line, string who, int wait = 0) { if (w.Player != null) story.notices.Add(new Notice { text = line, from = w.t + (wait > 0 ? wait : w.Minute == 300 ? w.R(330, 1000) : w.R(200, 500)), until = w.t + 2880 }); }

        // ---------------------------------------------------------------- one minute

        public void Step()
        {
            if (Stop.venue == "La Maroquinerie" && endDay < 0) Maroquinerie.Arrivals(w); else Arrivals();
            w.Tick(); if (w.Minute == 300) Dawn(); int m = w.Minute;
            if (w.t % 10 == 0) Ten(); if (w.t % 60 == 0) Hour();
            if (endDay < 0 && m == Stop.arrive && moving && m < 720) Arrive(); if (endDay < 0 && !moving && m > 1500 && w.sheet?.Get("drive") is Item go && m >= go.at + 5 && m < 1735 && story.now == null) Depart();
            if (Last && m == M.At("22:48")) Arcs.Finale(this);
            var s = w.sheet?.Get("set"); if (s != null && m == s.End && Stop.good == 0) Played();
            watch.Tick(this); story.Tick(); phone.Tick();
        }

        // Sleep, slowly. A parked bunk is worth most of a bed, a moving one less, and drink spoils both.
        void Ten()
        {
            foreach (var p in w.people.Values.ToList())
            {
                if (!p.sleepsOnBus && !p.isPlayer) continue; var x = Of(p); x.debt = Math.Min(25, x.debt + 7.5f * (1 - x.debt / 36) / 144); if (!p.here) { x.debt = Math.Max(0, x.debt - (w.Minute < 720 || p.role == Role.Driver ? .14f : 0)); continue; }
                if (p.act == "sleep" || p.act == "nap") { float q = w.places[p.place]?.zone == "bus" ? Rolling ? .82f : .95f : 1.12f; x.debt = Math.Max(0, x.debt - q * (p.body.drunk > .3f ? .75f : 1) / 6 * 1.06f); }
                if (p.act == "sleep" && !p.isPlayer && x.debt > 1.5f && w.Minute < 600 + (int)(x.debt * 9) && p.party != Party.Crew) p[Need.Sleep] = Math.Max(p[Need.Sleep], .12f + x.debt * .02f);   // tired people sleep in, if nobody needs them
            }
        }

        void Hour()
        {
            int away = Day; foreach (var p in w.people.Values.ToList())
            {
                if (!p.sleepsOnBus && !p.isPlayer) continue; var x = Of(p); if (p.here && p.act != "sleep") x.Sample(p.mood);
                p[Need.Sleep] = Math.Max(p[Need.Sleep], p.act == "sleep" ? 0 : Math.Min(.55f, x.debt * .026f)); if (endDay < 0) p.home.missing = Math.Max(p.home.missing, Math.Min(.7f, away * (.006f + .012f * Noise(p.id, "home")) * (p.home.partner != null || p.home.kids ? 1.15f : .8f)));
                if (p.isPlayer) p.home.money = M.Clamp(.35f + euros / 1200);
            }
        }

        // Tonight does not happen (and perhaps tomorrow neither): doctor's orders, or worse.
        public int cancelled; static readonly string[] gig = { "set", "set_foh", "set_ld", "set_mon", "set_bl", "set_tm", "photo", "warmup", "soundcheck", "sc_foh", "sc_mon", "sc_bl", "linecheck", "lc_foh", "lc_mon", "sc_support", "scs_h", "sc_local", "scl_h", "press", "local", "lo_h", "lo_l", "change1", "support", "su_h", "su_l", "change2", "sell", "sweep", "box", "guard", "pour", "doors", "settle", "merchset" };
        public void Cancel(int shows) { cancelled += shows; if (endDay < 0 && Stop.kind == "club" && Stop.good == 0 && w.sheet?.Get("set") is Item s && w.Minute < s.Start) Drop(); }
        void Drop() { cancelled--; Stop.good = -1; w.sheet.items.RemoveAll(i => Array.IndexOf(gig, i.id) >= 0); foreach (var p in w.people.Values.ToList()) if (Array.IndexOf(gig, p.doing) >= 0) { p.doing = null; p.until = w.t; } w.Note("show", null, "No show in " + City + " tonight."); }

        // ---------------------------------------------------------------- the show

        // How it went, from what everybody brought to it: hands, voice, sleep, the room, and the part nobody controls.
        void Played()
        {
            var b = w.people.Values.Where(p => p.party == Party.Band && p.here).ToList(); if (b.Count == 0) return; float tight = b.Average(p => Of(p).tight), sleep = b.Average(p => Of(p).debt) / 25, drunk = b.Average(p => p.body.drunk); var v = b.FirstOrDefault(p => p.role == Role.Vocals); float voice = v != null ? v.body.voice : .8f, room = Stop.sold / (float)Math.Max(1, Stop.cap);
            float strain = 0; int n = 0; foreach (var x in b) foreach (var y in b) if (x != y) { strain += x.To(y.id).strain; n++; } if (n > 0) strain /= n;
            float q = M.Clamp(.14f + tight * .36f + voice * .2f + room * .14f - sleep * .16f - strain * .25f - drunk * .15f + (w.R() - .5f) * .38f + watch.craft * .22f, .05f, 1); Stop.good = q; fans = M.Clamp(fans + (q - .5f) * .05f);
            foreach (var p in b) { var x = Of(p); x.Conf((q - .52f) * .12f); x.Tight(phase == Phase.Wall ? .004f : .016f); p.mood = M.Clamp(p.mood + (q - .5f) * .22f); Story.Wear(p, "hands", -.05f); Story.Wear(p, "back", -.058f); Story.Wear(p, "ears", -.012f); if (p.role == Role.Vocals) Story.Wear(p, "voice", p.body.health < .82f ? -.21f : -.15f); }
            foreach (var p in w.people.Values.Where(p => p.party == Party.Crew && p.here).ToList()) { p.mood = M.Clamp(p.mood + (q - .5f) * .1f); Story.Wear(p, "back", -.03f); }
            w.Note("show", null, q > .74f ? "A very good show in " + City + "." : q > .5f ? "A decent show in " + City + "." : "A hard show in " + City + ".");
        }

        // ---------------------------------------------------------------- the night, and the next morning

        void Dawn()
        {
            Night(); if (endDay >= 0) { if (w.places["home_bed"] == null) Home(); else AtHome(); return; }
            if (at + 1 >= route.Count) { Over("end"); return; }
            bool hotel = Stop.kind == "off" && Stop.hotel; Leave(); at++; none = Stop; w.dayNumber = Day; fromHotel = hotel; Begin();
        }

        void Leave()
        {
            var me = w.Player; var house = w.people.Values.Where(p => !p.onTour).ToList(); lastHouse = me != null && house.Count > 0 ? house.Average(p => p.To(me.id).Warm) : 0;
            foreach (var p in house) { met[p.id] = p; p.here = false; p.heading = null; p.doing = null; w.people.Remove(p.id); }
        }

        bool moving; public bool Moving => moving;                              // five in the morning until the bus arrives: there is no town, only road
        void Begin()
        {
            var s = Stop; var rng = w.rng; bool club = s.kind != "off", opener = club && s.kind != "festival" && (s.venue == "La Maroquinerie" || rng.NextDouble() < .6);
            // Off at a quarter past one, plus the road, plus the legal break. A day off can take the long way.
            int there = 75 + s.km * 60 / 78 + (s.km > 330 ? 45 : 0); s.arrive = fromHotel ? 300 : club ? Math.Max(315, Math.Min(630, there)) : Math.Max(480, Math.Min(690, there));
            moving = !fromHotel && s.arrive > 301; w.sheet = Route.Sheet(s, Tonight == s ? null : Tonight, rng, opener); Craft.Sheet(w.sheet, w.Player, s); w.show = w.sheet.show; w.places = moving ? Route.Moving() : Venue();
            if (moving) { int left = s.arrive - 300; w.sheet.items.Add(new Item { id = "drive_in", title = "On the road", at = 300, dur = left, place = "bus_cab", act = "drive", who = new[] { Role.Driver } }); }
            if (club) Hire(opener);
            foreach (var p in w.people.Values.Where(p => p.onTour).ToList()) { var x = Of(p); if (x.away > 0 && --x.away == 0 && !p.here) Back(p); if (p.here) Settle(p, fromHotel ? "hotel_room" : "bus_bunks"); }
            if (club) foreach (var p in w.people.Values.Where(p => p.onTour && p.party == Party.Crew && p.here).ToList()) if (p.act == "sleep") p.until = w.t + Math.Max(5, M.At("09:20") + rng.Next(0, 25) - w.Minute);
            if (cancelled > 0 && s.kind == "club") Drop(); Morning?.Invoke(s);
        }

        Places Venue() => Stop.kind == "off" ? Route.Off(Stop) : Stop.venue == "La Maroquinerie" ? Maroquinerie.Build() : Route.Venue(Stop, fromHotel);

        // Keeps what they were doing if the place still exists; otherwise they wake up somewhere that does.
        void Settle(Person p, string bed)
        {
            p.heading = null; p.with = null; if (p.role == Role.Driver && !p.isPlayer) { p.doing = null; p.place = w.places["bus_cab"] != null ? "bus_cab" : w.places.all.Keys.First(); p.until = w.t; return; }
            bool asleep = p.act == "sleep" || p.act == "nap"; if (w.places[p.place] == null) p.place = w.places[bed] != null ? bed : w.places.all.Keys.First(); if (asleep && w.places[bed] != null) p.place = bed; if (!asleep) p.until = w.t; else p.until = Math.Max(p.until, w.t + 1); p.doing = null;
        }

        // A quarter past one: the bus leaves, and the town with it. Somebody counts. Whoever is not in it is fetched, and everybody has waited for them.
        public event Action<bool> Leaves;                                       // true: the player had to be fetched
        void Depart()
        {
            var me = w.Player; bool fetched = me != null && me.here && w.places[me.heading ?? me.place]?.zone != "bus"; moving = true; w.places = Route.Moving();
            foreach (var p in w.people.Values.Where(p => p.here).ToList()) { if (!p.onTour) { p.here = false; p.heading = null; p.doing = null; continue; } if (p.heading != null && w.places[p.heading] == null) p.heading = null; if (w.places[p.place] == null) { p.place = "bus_front"; p.doing = null; p.with = null; p.act = "idle"; p.until = w.t; } }
            if (fetched) { Crewed(me, -.04f, -.08f); foreach (var p in w.people.Values.Where(p => p.role == Role.TourManager && p.onTour).ToList()) Social.Leave(w, p, me, -.05f, -.12f, -.04f, .08f, 0); } Leaves?.Invoke(fetched);
        }

        // The bus stops. The town appears around it.
        void Arrive()
        {
            moving = false; w.places = Venue(); bool off = Stop.kind == "off"; foreach (var p in w.people.Values.Where(p => p.here).ToList()) { if (w.places[p.place] == null) { bool asleep = p.act == "sleep" || p.act == "nap"; p.place = off ? asleep && Stop.hotel ? "hotel_lobby" : "hotel_lobby" : "bus_front"; p.heading = null; p.doing = null; p.until = w.t; if (asleep) p.act = "idle"; } }
            Morning?.Invoke(Stop);
        }

        // Tonight's local crew. A room we have played before has the same people, and they remember. Some freelancers turn up again in another town.
        void Hire(bool opener)
        {
            var s = Stop; var rng = w.rng; if (houses.TryGetValue(s.venue, out var known)) { foreach (var id in known) if (met.TryGetValue(id, out var p) && (p.party != Party.Local || opener)) Come(p); return; }
            var l = Route.House(s, rng, opener, new HashSet<string>(met.Keys.Concat(w.people.Keys)));
            foreach (var role in new[] { Role.HouseSound, Role.HouseLight, Role.Stagehand, Role.Bar }) if (freelance.Count > 0 && rng.NextDouble() < (s.kind == "festival" ? .95 : .3))
                { var back = freelance.Where(id => met.TryGetValue(id, out var o) && !w.people.ContainsKey(id) && o.role == role && (s.kind == "festival" || Speaks(o, s))).Select(id => met[id]).OrderByDescending(o => w.Player != null ? o.memory.Count(m => m.who == w.Player.id) + rng.NextDouble() : rng.NextDouble()).FirstOrDefault(); if (back != null) { l.Remove(l.First(p => p.role == role)); l.Add(back); } }
            foreach (var p in l) { Come(p); if (!met.ContainsKey(p.id)) met[p.id] = p; In(s.venue, p.id); if (p.home.city == s.city && !freelance.Contains(p.id) && (p.role == Role.HouseSound || p.role == Role.HouseLight || p.role == Role.Stagehand || p.role == Role.Bar) && rng.NextDouble() < .4) freelance.Add(p.id); }
            foreach (var a in l) foreach (var b in l) if (a != b && a.home.city == b.home.city) { var x = a.To(b.id); if (x.known < .3f) { x.introduced = true; x.known = .5f; x.like = .15f + (w.R() - .4f) * .3f; x.respect = .25f; x.trust = .25f; } }
        }
        static bool Speaks(Person p, Stop s) { string l = p.speaks[0]; return l == "de" && (s.country == "Germany" || s.country == "Austria" || s.country == "Switzerland" || s.country == "Luxembourg") || l == "fr" && (s.country == "France" || s.country == "Luxembourg" || s.country == "Belgium") || l == "en" && s.country == "United Kingdom"; }
        void Come(Person p) { w.people[p.id] = p; p.here = false; p.place = "door"; p.heading = null; p.act = "idle"; p.doing = null; p.until = w.t; p.last.Clear(); p.worn.Clear(); p[Need.Sleep] = .1f + w.R() * .2f; p[Need.Food] = .2f; p[Need.Water] = .2f; p[Need.Toilet] = .2f; p[Need.Wash] = .1f; p[Need.Quiet] = .2f; p[Need.Company] = .2f; p[Need.Fun] = .3f; p.mood = .5f + w.R() * .2f; p.body.drunk = 0; p.body.rush = 0; }

        void Arrivals()
        {
            int m = w.Minute; w.houseOpen = Stop.kind != "club" || fromHotel || endDay >= 0 || m >= Math.Max(M.At("09:30"), Stop.arrive) && m < M.At("01:20"); if (endDay >= 0) { HomeHours(m); return; } if (Stop.kind == "off") { Driver(m); return; }
            string At(Role r) { switch (r) { case Role.HouseManager: return "09:30"; case Role.HouseSound: return "09:45"; case Role.Stagehand: return "09:52"; case Role.HouseLight: return "10:30"; case Role.Cook: return "10:15"; case Role.Runner: return "11:00"; case Role.PromoterRep: return "12:30"; case Role.LocalMusician: return "16:30"; case Role.Bar: return "17:30"; case Role.Door: return "18:00"; default: return "19:15"; } }
            if (m >= 560 && m <= M.At("19:20") && !moving) foreach (var p in w.people.Values.ToList()) if (!p.onTour && !p.here && m == Math.Max(M.At(At(p.role)), Stop.arrive + 5)) { p.here = true; p.place = p.role == Role.Cook ? "kitchen" : "door"; p.until = w.t; p.act = "idle"; }
            if (m == M.At("00:30")) foreach (var p in w.people.Values.Where(p => p.here && !p.onTour && p.role != Role.HouseManager).ToList()) p.here = false; if (m == M.At("01:10")) foreach (var p in w.people.Values.Where(p => p.here && !p.onTour).ToList()) p.here = false; Driver(m);
        }

        // Legal rest: the driver goes to a hotel once the bus is parked, and comes back at half past eleven at night.
        public void Driver(int m)
        {
            foreach (var p in w.people.Values.ToList()) if (p.role == Role.Driver && p.onTour && !p.isPlayer)
                {
                    if (p.here && m == Math.Max(M.At("07:15"), Stop.arrive + 15) && !moving) { p.here = false; p.heading = null; p.doing = null; }
                    if (!p.here && m == M.At("23:30") && !(Stop.kind == "off" && Stop.hotel) && w.places["bus_cab"] != null && Of(p).away == 0) Rested(p);
                }
        }
        public static void Rested(Person p) { p.here = true; p.place = "bus_cab"; p.act = "idle"; p.until = 0; p.heading = null; p[Need.Sleep] = .05f; p[Need.Food] = .1f; p[Need.Wash] = .05f; p[Need.Toilet] = .1f; p[Need.Water] = .1f; p[Need.Quiet] = .1f; p[Need.Company] = .3f; }

        // Everything that happens while they sleep.
        void Night()
        {
            bool on = endDay < 0, off = Stop.kind == "off"; phone.Night(); if (on) Arcs.Night(this); float k = 0; switch (phase) { case Phase.Chaos: k = -.02f; break; case Phase.Honeymoon: k = .06f; break; case Phase.Groove: k = .05f; break; case Phase.Wall: k = -.085f; break; case Phase.Tunnel: k = -.03f; break; case Phase.Last: k = (w.R() - .45f) * .16f; break; default: k = After < 2 ? .02f : After < 8 ? -.1f : -.03f; break; }
            var bus = w.people.Values.Where(p => p.sleepsOnBus).ToList(); int coughs = bus.Count(p => Of(p).sick > .1f); bool careful = story.Flagged("careful", 20);
            if (on && coughs == 0 && Day >= 5 && Day < 32 && w.R() < (Day < 13 ? .3f : .06f)) { var z = bus.Where(p => !Of(p).immune && p.role != Role.Driver).OrderByDescending(p => Of(p).debt + w.R() * 8).FirstOrDefault(); if (z != null) Catch(z); }
            foreach (var p in bus)
            {
                var x = Of(p); x.Close(); if (coughs > 0 && !x.immune && x.sick <= 0 && on && w.R() < .042f * Math.Min(4, coughs) * (1 + x.debt / 9) * (careful ? .5f : 1)) Catch(p);
                if (x.sick > 0) { x.sickDays++; if (x.sickDays > 3) x.sick -= .11f; if (x.sick < .05f) { x.sick = 0; x.immune = true; } }
                p.body.health = M.Clamp(M.To(p.body.health, 1 - x.sick, .3f)); bool sings = p.role == Role.Vocals && p.party == Party.Band; float rest = off ? 2.2f : x.debt > 9 ? .7f : 1;
                p.body.voice = M.Clamp(p.body.voice + (sings ? arcs.TryGetValue(p.id, out var va) && va.end == null ? va.stage == 0 ? .03f : .07f : .115f : .1f) * rest - x.sick * .07f); p.body.hands = M.Clamp(p.body.hands + .045f * rest); p.body.back = M.Clamp(p.body.back + .034f * rest); p.body.ears = M.Clamp(p.body.ears + .008f * rest);
                x.booze = M.Clamp(x.booze * .93f); x.Tight(off ? -.004f : 0); x.wave = M.Clamp(x.wave * .8f + (w.R() - .5f) * .13f, -.16f, .16f); float soft = 1.35f - p.traits.nerve * .6f;
                p.tide = M.Clamp(k * soft + x.wave + x.lift + Math.Min(.1f, x.low * .01f) - x.debt * .005f - x.sick * .12f - x.booze * .08f, -.32f, .25f); p.strainInside += (.2f - p.strainInside) * (p.isPlayer ? .16f : .08f); p.home.missing += (.3f - p.home.missing) * (p.isPlayer ? .2f : .07f);
                if (p.isPlayer || p.home.partner == null || !on) { } else p.home.partnerMood = M.Clamp(p.home.partnerMood - (.06f * (.6f + Noise(p.id, "love") * .8f) + (phase == Phase.Wall ? .022f : 0) + w.R() * .02f));
                if (on && !p.isPlayer) p.home.money = M.Clamp(p.home.money - .004f);
                foreach (var o in bus) if (o != p) Settle(p, o);
            }
            if (on) Accounts(); fans += (.5f - fans) * .05f;
        }
        void Catch(Person p) { var x = Of(p); x.sick = .26f + w.R() * .24f; x.sickDays = 0; }

        // Living together pulls people towards what they are to each other, away from yesterday's joke or yesterday's row.
        void Settle(Person a, Person b)
        {
            var x = a.To(b.id); float n = Noise(a.id, b.id), n2 = Noise(b.id, a.id + "r"); if (b.isPlayer)
            {   // Nobody stays at boiling point: what you do every day is what holds it up or down, and some people simply take to you.
                float ease = .06f + a.traits.warmth * .05f; x.like += (.06f + (n - .5f) * .4f - x.like) * ease; x.respect += (.08f + (n2 - .5f) * .25f - x.respect) * ease * .9f; x.trust += (.12f + Math.Max(0, x.like) * .4f + x.known * .1f - x.trust) * .05f; return;
            }
            bool same = a.party == b.party; float like = (same ? .3f : .16f) + (b.traits.warmth - .6f) * .5f + (n - .5f) * .85f, respect = (same ? .3f : .2f) + (b.traits.drive - .7f) * .7f + (n2 - .5f) * .5f;
            x.like += (M.Clamp(like, -.35f, .8f) - x.like) * .13f; x.respect += (M.Clamp(respect, -.3f, .8f) - x.respect) * .1f; x.trust += (M.Clamp(.16f + Math.Max(0, x.like) * .45f + x.known * .1f) - x.trust) * .07f;
        }
        static float Noise(string a, string b) { int h = 17; foreach (char c in a) h = h * 31 + c; foreach (char c in b) h = h * 37 + c * 7; h ^= h >> 13; h *= 1274126177; h ^= h >> 16; return (h & 1023) / 1023f; }

        // Money, thin as it is.
        void Accounts()
        {
            var s = Stop; if (s.kind == "off") { kitty -= s.hotel ? 3350 : 2900; return; } bool dropped = s.good < 0; perHead = dropped ? 0 : 6.5f + fans * 5 + s.good * 3 + w.R() * 2.5f; float merch = s.sold * perHead * .46f, fee = dropped ? 0 : 2100 + s.sold * 4.3f; kitty += fee + merch - (thrift ? 4180 : 4430); if (Day % 7 == 3) euros += w.Player != null && !Craft.Plays(w.Player) ? 390 : 210;
            if (Day == 8) euros -= 640; euros -= w.R(0, 7);               // the rent leaves on day five of the month, whatever you are doing
        }

        // ---------------------------------------------------------------- leaving and coming back

        // Laid up for some days. Somebody stands in: a freelancer who will turn up again one day.
        public void Off(Person p, int days)
        {
            p.here = false; p.heading = null; p.doing = null; Of(p).away = days + 1; var f = Route.House(new Stop { city = "Mannheim", country = "Germany", venue = "" }, w.rng, false, new HashSet<string>(met.Keys.Concat(w.people.Keys))).First(x => x.role == Role.HouseSound);
            f.role = p.role; f.party = p.party; f.band = p.band; f.onTour = f.sleepsOnBus = true; f.bunk = p.bunk; f.place = "bus_front"; f.here = true; w.people[f.id] = f; Friend(f.id); standIn = f.id; standFor = p.id; foreach (var o in w.people.Values.Where(o => o.onTour && o != f).ToList()) { f.To(o.id).introduced = o.To(f.id).introduced = true; f.To(o.id).known = o.To(f.id).known = .12f; }
        }
        string standIn, standFor;
        void Back(Person p)
        {
            p.here = true; p.place = "bus_bunks"; p.act = "sleep"; p.until = w.t + 200; p.body.back = Math.Max(p.body.back, .6f); Of(p).debt = 0; p[Need.Sleep] = .1f; if (standFor == p.id && standIn != null && w.people.TryGetValue(standIn, out var f)) { f.onTour = f.sleepsOnBus = false; f.role = Role.Stagehand; f.party = Party.House; met[f.id] = f; w.people.Remove(f.id); standIn = null; }
        }
        // The player is away for a few days: a father in hospital. The tour goes on without them; the game may skip the time.
        public void Away(Person p, int days) { Of(p).away = days; p.here = false; p.heading = null; p.doing = null; story.quiet = w.t + 120; }

        // Going home before the end is a way for a tour to end, not a failure of one.
        public void GoHome(Person p) { if (p.isPlayer) Over("home"); else { p.here = false; p.onTour = p.sleepsOnBus = false; met[p.id] = p; } }

        void Over(string how)
        {
            chapter = Stop.kind == "festival" ? 3 : 1; over = how; foreach (var a in arcs.Values.Where(a => a.end == null).ToList()) a.end = "unknown"; endDay = w.Minute == 300 ? w.Day - 1 : w.Day; Leave(); none = new Stop { id = "home", venue = "Home", city = w.Player?.home.city ?? "Home", country = "France", kind = "home", date = Stop.date.AddDays(1) }; at = route.Count; Finished?.Invoke(how); if (w.Minute == 300) Home(); else if (w.Player != null) w.Player.here = false;
        }

        // Your own flat, and one person in it who has got used to it without you.
        void Home()
        {
            w.places = Route.Flat(); Today(); foreach (var p in w.people.Values.Where(p => p.onTour && !p.isPlayer).ToList()) { p.here = false; p.heading = null; p.doing = null; met[p.id] = p; }
            var me = w.Player; if (me != null) { me.here = true; me.place = "home_street"; me.act = "idle"; me.heading = null; me.doing = null; if (me.home.partner != null && !w.people.ContainsKey("partner")) w.people["partner"] = new Person { id = "partner", name = me.home.partner, role = Role.Partner, party = Party.Home, sleepsOnBus = true, look = new Look { woman = phone.love.gender == 1 }, place = "home_kitchen", mood = me.home.partnerMood, traits = new Traits { warmth = .65f } }; }
            void Near(string id, string name, string nick, int age, bool woman, Role role, string place, string manner, float warmth) { if (!w.people.ContainsKey(id)) w.people[id] = new Person { id = id, name = name, nick = nick, age = age, from = "Paris", role = role, party = Party.Local, speaks = new[] { "fr", "en" }, manner = manner, traits = new Traits { warmth = warmth, drive = .6f, wit = .5f, nerve = .7f }, home = new Home { city = "Paris", partnerMood = .7f }, look = new Look { seed = id[0] * 977 + age, woman = woman, age = age }, place = place }; }
            Near("near_shop", "Farida Meziane", "", 46, true, Role.Merch, "home_shop", "Has run the till for nineteen years. Knows what everybody eats and says nothing.", .6f); Near("near_cafe", "Joël Quentin", "", 57, false, Role.Bar, "home_cafe", "Café owner. Reads the paper aloud. Remembers what you drink.", .7f); Near("near_stairs", "Odette Vasseur", "", 78, true, Role.Friend, "home_street", "Neighbour from the second floor. Waters your plant when nobody is in.", .8f);
            HomeHours(w.Minute); Morning?.Invoke(Stop);
        }

        // A day without a day sheet. The shop and the café have hours; you do not.
        void Today()
        {
            w.sheet = new DaySheet { show = new Show { city = Stop.city, venue = "Home", kind = "home", date = Date.ToString("d MMMM yyyy", System.Globalization.CultureInfo.InvariantCulture) }, busCall = 2000, curfew = 2000 }; w.show = w.sheet.show;
            w.sheet.items.Add(new Item { id = "till", title = "", at = 510, dur = 720, place = "home_shop", act = "sell", who = new[] { Role.Merch } }); w.sheet.items.Add(new Item { id = "zinc", title = "", at = 450, dur = 720, place = "home_cafe", act = "pour", who = new[] { Role.Bar } });
        }

        // Three days with nothing in them go by at once. After a week the phone rings; in June there is a field.
        void AtHome()
        {
            if (chapter == 1 && After == 4) { w.t += 3 * 1440; foreach (var x in toll.Values) x.debt = Math.Max(0, x.debt - 5); foreach (var p in w.people.Values.ToList()) if (p.here) { p[Need.Food] = Math.Min(p[Need.Food], .4f); p[Need.Wash] = Math.Min(p[Need.Wash], .3f); p[Need.Toilet] = Math.Min(p[Need.Toilet], .4f); p.until = Math.Max(p.until, w.t); } }
            if (chapter == 1 && After >= 8) { if (over == "end") { Festival(new DateTime(Date.Year, 6, 12), w.R() < .4f); chapter = 2; return; } chapter = 3; Finished?.Invoke("later"); }
            Today(); Morning?.Invoke(Stop);
        }
        void HomeHours(int m)
        {
            void Open(string id, int from, int to) { if (w.people.TryGetValue(id, out var o) && o.here != (m >= from && m < to)) { o.here = !o.here; o.heading = null; o.doing = null; o.act = "idle"; o.until = w.t; o.place = id == "near_shop" ? "home_shop" : id == "near_cafe" ? "home_cafe" : "home_street"; } }
            Open("near_shop", 510, 1230); Open("near_cafe", 450, 1170); Open("near_stairs", 600, 760); if (!w.people.TryGetValue("partner", out var p)) return; bool work = Weekday < 6 && m >= M.At("08:40") && m < M.At("18:10"); if (p.here == work) { p.here = !work; p.place = "home_hall"; p.act = "idle"; p.until = w.t; p.heading = null; }
        }

        // ---------------------------------------------------------------- months later

        // Skips ahead. Warmth settles, strain goes, names stay, and the three heaviest memories of each other stay longest.
        public void Skip(DateTime to)
        {
            float years = (float)Math.Max(0, (to - Stop.date).TotalDays / 365); int days = (int)Math.Max(1, (to - Stop.date).TotalDays); var all = w.people.Values.Concat(met.Values).Distinct().ToList();
            foreach (var p in all)
            {
                foreach (var b in p.bonds.Values) { b.like *= (float)Math.Pow(.84, years); b.trust *= (float)Math.Pow(.9, years); b.respect *= (float)Math.Pow(.92, years); b.strain *= .1f; }
                foreach (var g in p.memory.GroupBy(m => m.who).ToList()) { var keep = g.OrderByDescending(m => m.weight).Take(3).ToList(); foreach (var m in g.Except(keep).ToList()) if (!m.keep) p.memory.Remove(m); foreach (var m in keep) m.weight = Math.Max(m.weight, .5f); }
                p.strainInside = .2f + w.R() * .15f; p.home.missing = .05f; p.tide = 0; p.body = new Body { ears = p.body.ears }; for (int i = 0; i < 8; i++) p.needs[i] = .2f; p.home.partnerMood = Math.Max(p.home.partnerMood, .6f);
            }
            toll.Clear(); story.due.Clear(); story.notices.Clear(); phone.post.Clear(); foreach (var c in phone.chains.Values) { c.node = null; c.unread = 0; } w.t += (days - 1) * 1440 - w.Minute + 300 + 1440;
        }

        // One festival day, with whoever is still around: the band, a skeleton crew, and people you have met before working the stages.
        public void Festival(DateTime date, bool storm)
        {
            Skip(date); endDay = -1; over = null; route.Add(Route.Field(date, storm)); at = route.Count - 1; none = Stop; fromHotel = false; foreach (var id in new[] { "partner", "near_shop", "near_cafe", "near_stairs" }) w.people.Remove(id); foreach (var id in Mates) if (met.TryGetValue(id, out var p) || w.people.TryGetValue(id, out p)) { bool gone = arcs.TryGetValue(id, out var a) && (a.end != null && (a.end.StartsWith("leaves") || a.end == "office" || a.end == "farewell" || a.end == "a_few_knew" || a.end == "nobody_knew" || a.end == "not_again" || a.end == "goes_back")); if (gone && w.R() < .6f && p.role != Role.Driver) { w.people.Remove(id); met[id] = p; p.onTour = false; p.sleepsOnBus = false; if (p.party == Party.Crew || p.party == Party.Band) { p.party = Party.House; p.role = Role.HouseSound; Friend(id); } continue; } if (p.party == Party.Support) { w.people.Remove(id); p.onTour = p.sleepsOnBus = false; continue; } p.onTour = p.sleepsOnBus = true; p.here = true; p.place = "bus_bunks"; p.act = "sleep"; p.until = w.t + w.R(120, 300); w.people[id] = p; }
            var me = w.Player; if (me != null) { me.here = true; me.onTour = me.sleepsOnBus = true; me.place = "bus_bunks"; me.act = "sleep"; me.until = w.t + 240; } Begin(); story.opening = false;
        }

        // ---------------------------------------------------------------- meeting again

        public bool Remembers(Person p, Person me)
        {
            if (p.onTour || p.role == Role.Partner || !p.bonds.TryGetValue(me.id, out var b) || b.known < .04f || story.Flagged("again_" + p.id, 2)) return false; return b.lastDay >= 0 && w.Day - b.lastDay >= 3 || p.sleepsOnBus == false && Mates.Contains(p.id) && !p.onTour;
        }

        // Fills in what they say and what stayed with them: their strongest memory of you, in the words they kept it in.
        public void Reunion(Moment m, Person p)
        {
            story.flags["again_" + p.id] = w.t; var me = m.me; var b = p.To(me.id); var mem = p.memory.Where(x => x.who == me.id && !x.told).OrderByDescending(x => x.weight + Social.Keep(w, x)).FirstOrDefault(); string town = b.met != null && b.met.Split(',').Length > 1 ? b.met.Split(',')[1].Trim() : "that tour"; bool warm = b.Warm > .05f, cold = b.Warm < -.08f; if (mem != null) mem.weight = Math.Min(1, mem.weight + .1f);
            var there = route.FirstOrDefault(s => s.city == town); string ville = there?.cityFr ?? (town == "that tour" ? "la tournée" : town); m.words["town"] = new Duo(town, ville);
            m.words["again"] = cold ? new Duo("Oh. It's you.", "Ah. C'est toi.") : warm ? new Duo("No. NO. " + me.Short + "! " + town + "!", "Non. NON. " + me.Short + " ! " + ville + " !") : new Duo("Wait. I know you. " + town + "?", "Attends. Je te connais. " + ville + " ?");
            m.words["what"] = mem == null ? new Duo("You have met. You're both looking for the name.", "Vous vous êtes déjà vus. Vous cherchez tous les deux le prénom.") : new Duo((cold ? p.Short + " hasn't forgotten, either: “" : "What stayed with " + p.Short + ": “") + mem.what + "”", (cold ? p.Short + " n'a pas oublié non plus : « " : "Ce qui est resté à " + p.Short + " : « ") + (mem.fr ?? mem.what) + " »");
        }

        // ---------------------------------------------------------------- words for the texts

        void Entrance(Person p)
        {
            if (p.act == "beer" && p.sleepsOnBus && !p.dry) { var x = Of(p); x.booze = M.Clamp(x.booze + .013f * Noise(p.id, "glass") * (1.45f - p.mood)); }
            var me = w.Player; if (me == null || p == me || p.party != Party.Band || w.Minute < M.At("08:00") || w.Minute > M.At("14:00") || p.place != me.place || w.places[p.place]?.Has("food") != true || me.heading != null) return; string how = "in_" + p.id + Lines.State(p); if (story.Flagged("in_" + p.id, .6f) || story.Flagged(how, 6.5f)) return; story.flags["in_" + p.id] = story.flags[how] = w.t; Entered?.Invoke(p, Lines.Entrance(p, w));
        }
        public event Action<Person, Duo> Entered;               // a bandmate comes in for breakfast: one line about the state they are in

        public string Word(string k, bool fr)
        {
            var c = CultureInfo.InvariantCulture; switch (k)
            {
                case "city": return Stop.In(fr); case "venue": return Stop.venue; case "yesterday": return Before.In(fr); case "tomorrow": return Tonight.In(fr); case "firstcity": return route[2].In(fr); case "country": return fr ? Fr(Stop.country) : Stop.country == "Netherlands" || Stop.country == "United Kingdom" ? "the " + Stop.country : Stop.country; case "incountry": return fr ? (Stop.country == "Netherlands" ? "aux Pays-Bas" : Stop.country == "United Kingdom" ? "au Royaume-Uni" : Stop.country == "Luxembourg" ? "au Luxembourg" : "en " + Fr(Stop.country)) : "in " + Word("country", false);
                case "date": return fr ? Jours[(int)Date.DayOfWeek] + " " + Date.Day + " " + Mois[Date.Month - 1] + " " + Date.Year : Date.ToString("dddd d MMMM yyyy", c); case "time": return w.Clock; case "band": return band; case "support": return support; case "n": return Day.ToString(); case "km": return Tonight.km.ToString(); case "sold": return Stop.sold.ToString(); case "cap": return Stop.cap.ToString(); case "soldnext": return Tonight.sold.ToString();
                case "left": return (route.Count - at).ToString(); case "euros": return euros.ToString("0.00", c); case "kitty": return ((int)(kitty / 50) * 50).ToString(c); case "manager": return "Judith"; case "friend": return "Bruno"; case "kid": return phone.love.kid ?? "Zoé"; case "hometown": return Stop.In(fr); case "homekm": return Math.Max(60, Route.Km(Stop, new Stop { lat = 48.86, lon = 2.35 })).ToString();
                case "clue": return Stop.clue.In(fr); case "sight": return Stop.sight.In(fr); case "showers": return Stop.showers == 1 ? fr ? "Une seule douche" : "One shower" : Stop.showers == 2 ? fr ? "Deux douches" : "Two showers" : fr ? "Trois douches" : "Three showers";
                case "tm": return First(Role.TourManager, fr ? "la régie" : "the tour manager"); case "foh": return First(Role.FrontOfHouse, fr ? "la façade" : "front of house");
            }
            return "";
        }
        string First(Role r, string or) => w.people.Values.FirstOrDefault(p => p.role == r && p.onTour)?.Short ?? or;
        static string Fr(string c) { switch (c) { case "Germany": return "Allemagne"; case "Belgium": return "Belgique"; case "Netherlands": return "Pays-Bas"; case "Czechia": return "Tchéquie"; case "Austria": return "Autriche"; case "Hungary": return "Hongrie"; case "Switzerland": return "Suisse"; case "Italy": return "Italie"; case "United Kingdom": return "Royaume-Uni"; default: return c; } }
        static readonly string[] Jours = { "dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi" }, Mois = { "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre" };
    }
}
