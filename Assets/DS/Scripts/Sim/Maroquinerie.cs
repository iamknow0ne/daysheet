using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // La Maroquinerie, 23 rue Boyer, Paris 20e. Known: former leather workshop, about 500 people, hall in the basement in arcs of a circle on several
    // levels around a pit, low stage; restaurant, bar and open terrace above, on a courtyard. Backstage and bus parking are assumed until the owner corrects them.
    public static class Maroquinerie
    {
        public static Places Build()
        {
            var p = new Places();
            // The nightliner, parked on rue Boyer.
            p.Add("bus_bunks", "Bunks", "bus", 16, true, "bunk quiet"); p.Add("bus_rear", "Rear lounge", "bus", 7, false, "sit lounge quiet work"); p.Add("bus_front", "Downstairs lounge", "bus", 7, false, "sit lounge");
            p.Add("bus_galley", "Galley", "bus", 2, false, "drinks snacks coffee sink"); p.Add("bus_wc", "Bus toilet (number one only)", "bus", 1, true, "sink wee"); p.Add("bus_cab", "Driver's seat", "bus", 1, true, "driver");
            // Outside
            p.Add("street", "Rue Boyer", "street", 14, false, "outside smoke load"); p.Add("queue", "The queue", "street", 300, false, "queue"); p.Add("corner", "Rue de Ménilmontant", "street", 20, false, "walk outside"); p.Add("bakery", "The bakery", "street", 4, false, "food coffee snacks");
            p.Add("court", "The courtyard", "public", 40, false, "smoke outside sit"); p.Add("door", "Front door", "public", 5, false, "door"); p.Add("box", "Box office", "public", 2, false, "boxoffice staff");
            // Upstairs
            p.Add("resto", "Restaurant", "public", 40, false, "food sit"); p.Add("bar", "Upstairs bar", "public", 12, false, "coffee drinks bar"); p.Add("kitchen", "Kitchen", "house", 3, false, "kitchen staff"); p.Add("wc_public", "Public toilets", "public", 6, false, "toilet sink");
            // Down in the basement
            p.Add("stairs", "The stairs", "public", 12, false, ""); p.Add("tiers", "The steps", "hall", 220, false, "sit floor"); p.Add("pit", "The pit", "hall", 280, false, "floor"); p.Add("foh", "Front of house", "hall", 4, false, "foh staff"); p.Add("merch", "Merch table", "hall", 4, false, "merch");
            p.Add("hallbar", "Hall bar", "hall", 14, false, "drinks bar"); p.Add("stage", "Stage", "stage", 12, false, "stage"); p.Add("wings", "Side of stage", "stage", 6, false, "wings work"); p.Add("mons", "Monitor desk", "stage", 2, false, "mons");
            // Backstage
            p.Add("corridor", "Backstage corridor", "backstage", 8, false, ""); p.Add("dressing", "Dressing room", "backstage", 9, false, "dressing sit snacks drinks work"); p.Add("dressing2", "Support dressing room", "backstage", 7, false, "dressing sit drinks work"); p.Add("shower", "The shower", "backstage", 1, true, "shower"); p.Add("wc_back", "Backstage toilet", "backstage", 1, true, "toilet sink"); p.Add("office", "Production office", "backstage", 4, false, "office sit");

            void J(string a, string b, int s) => p.Join(a, b, s);
            J("bus_bunks", "bus_rear", 8); J("bus_bunks", "bus_front", 14); J("bus_front", "bus_galley", 4); J("bus_front", "bus_wc", 5); J("bus_front", "bus_cab", 6); J("bus_front", "street", 10);
            J("street", "queue", 12); J("street", "bakery", 170); J("street", "corner", 150); J("street", "door", 25); J("door", "queue", 8); J("door", "court", 10); J("door", "box", 6);
            J("court", "resto", 10); J("court", "stairs", 12); J("resto", "bar", 8); J("bar", "kitchen", 8); J("resto", "wc_public", 14); J("stairs", "wc_public", 16); J("stairs", "tiers", 14); J("stairs", "merch", 12);
            J("tiers", "pit", 10); J("tiers", "foh", 6); J("tiers", "hallbar", 12); J("merch", "hallbar", 8); J("pit", "stage", 8); J("stage", "wings", 4); J("stage", "mons", 5); J("wings", "corridor", 8);
            J("corridor", "dressing", 6); J("corridor", "dressing2", 8); J("corridor", "shower", 8); J("corridor", "wc_back", 6); J("corridor", "office", 10); J("corridor", "court", 45);
            return p;
        }

        // A club day with the headliner, a support on the same bus and a local opener.
        public static DaySheet Sheet(Show show)
        {
            var d = new DaySheet { show = show, curfew = M.At("23:00"), busCall = M.At("01:00"), drive = "Paris to Lille, 260 km, about 4 h" };
            Role[] R(params Role[] r) => r; Party[] Y(params Party[] r) => r;
            void I(string id, string title, string at, int dur, string place, string act, Role[] who, Party[] party = null, bool gig = false) => d.items.Add(new Item { id = id, title = title, at = M.At(at), dur = dur, place = place, act = act, who = who, party = party, gig = gig });
            var players = R(Role.Vocals, Role.LeadGuitar, Role.RhythmGuitar, Role.Bass, Role.Drums);

            I("arrive", "Bus arrives", "06:40", 10, "street", null, null);
            I("loadin", "Load-in", "10:00", 75, "street", "load", R(Role.Backline, Role.FrontOfHouse, Role.Monitors, Role.Lights, Role.Stagehand, Role.HouseManager, Role.Merch, Role.TourManager));
            I("build", "Build and focus", "11:15", 95, "stage", "build", R(Role.Backline, Role.Monitors, Role.Lights, Role.HouseSound, Role.HouseLight, Role.Stagehand));
            I("lunch", "Lunch", "12:30", 90, "resto", null, null);
            I("cook1", "", "11:00", 180, "kitchen", "cook", R(Role.Cook)); I("cook2", "", "16:30", 240, "kitchen", "cook", R(Role.Cook));
            I("linecheck", "Line check", "13:45", 45, "stage", "check_rig", R(Role.Backline, Role.HouseSound)); I("lc_foh", "", "13:45", 45, "foh", "mix", R(Role.FrontOfHouse)); I("lc_mon", "", "13:45", 45, "mons", "monitors", R(Role.Monitors));
            I("soundcheck", "Soundcheck", "14:30", 75, "stage", "soundcheck", players); I("sc_foh", "", "14:30", 75, "foh", "mix", R(Role.FrontOfHouse, Role.Lights)); I("sc_mon", "", "14:30", 75, "mons", "monitors", R(Role.Monitors)); I("sc_bl", "", "14:30", 75, "wings", "wings", R(Role.Backline));
            I("meeting", "Label visit", "16:00", 20, "resto", "meeting", R(Role.TourManager, Role.Vocals));
            I("sc_support", "Support soundcheck", "16:15", 40, "stage", "soundcheck", R(Role.SupportMusician)); I("scs_h", "", "16:15", 40, "foh", "mix", R(Role.HouseSound));
            I("sc_local", "Opener soundcheck", "17:15", 30, "stage", "soundcheck", R(Role.LocalMusician)); I("scl_h", "", "17:15", 30, "foh", "mix", R(Role.HouseSound));
            I("press", "Interview", "17:00", 25, "dressing", "press", R(Role.Drums, Role.LeadGuitar));
            I("dinner", "Dinner", "17:45", 105, "resto", null, null);
            I("merchset", "", "17:30", 70, "merch", "count_merch", R(Role.Merch)); I("sell", "", "18:55", 270, "merch", "sell", R(Role.Merch));
            I("box", "", "18:30", 180, "box", "tickets", R(Role.PromoterRep)); I("guard", "", "18:30", 285, "door", "guard", R(Role.Door)); I("pour", "", "18:45", 270, "hallbar", "pour", R(Role.Bar));
            I("doors", "Doors", "19:00", 5, "door", null, null);
            I("local", "Kiosque", "19:30", 30, "stage", "play", R(Role.LocalMusician), null, true); I("lo_h", "", "19:30", 30, "foh", "mix", R(Role.HouseSound)); I("lo_l", "", "19:30", 30, "foh", "lights", R(Role.HouseLight));
            I("change1", "Changeover", "20:00", 20, "stage", "build", R(Role.Backline, Role.Stagehand));
            I("support", "Saltmarrow", "20:20", 35, "stage", "play", R(Role.SupportMusician), null, true); I("su_h", "", "20:20", 35, "foh", "mix", R(Role.HouseSound)); I("su_l", "", "20:20", 35, "foh", "lights", R(Role.HouseLight));
            I("warmup", "", "20:35", 40, "dressing", "warmup", players);
            I("change2", "Changeover", "20:55", 25, "stage", "build", R(Role.Backline, Role.Monitors, Role.Stagehand));
            I("set", show != null && !string.IsNullOrEmpty(show.note) ? show.note : "Headliner", "21:20", 75, "stage", "play", players, null, true);
            I("set_foh", "", "21:10", 85, "foh", "mix", R(Role.FrontOfHouse)); I("set_ld", "", "21:10", 85, "foh", "lights", R(Role.Lights)); I("set_mon", "", "21:20", 75, "mons", "monitors", R(Role.Monitors)); I("set_bl", "", "21:20", 75, "wings", "wings", R(Role.Backline)); I("set_tm", "", "21:15", 50, "wings", "wings", R(Role.TourManager)); I("photo", "", "21:20", 14, "pit", "watch", R(Role.Photographer));
            I("curfew", "Curfew", "23:00", 5, "stage", null, null);
            I("loadout", "Load-out", "22:45", 85, "street", "load", R(Role.Backline, Role.FrontOfHouse, Role.Monitors, Role.Lights, Role.Stagehand, Role.HouseManager));
            I("settle", "Settlement", "22:50", 40, "office", "settle", R(Role.TourManager, Role.PromoterRep));
            I("sweep", "", "23:25", 40, "merch", "count_merch", R(Role.Merch));
            I("buscall", "Bus call", "01:00", 15, "bus_front", "board", null, Y(Party.Band, Party.Crew, Party.Support));
            I("drive", "Drive", "01:15", 360, "bus_cab", "drive", R(Role.Driver));
            return d;
        }

        public static World Start(int seed, Person player, string band)
        {
            var w = new World(seed) { places = Build(), t = 1440 + M.At("06:30") };
            w.show = new Show { id = "ds-001", venue = "La Maroquinerie", city = "Paris", country = "France", date = "12 March 2027", capacity = 500, sold = 412, lat = 48.8686, lon = 2.3919, note = band };
            foreach (var p in Roster.Bus(band, player != null ? player.role : Role.Fan)) w.people[p.id] = p;
            foreach (var p in Roster.House()) w.people[p.id] = p;
            if (player != null) { player.isPlayer = true; player.onTour = player.sleepsOnBus = true; player.party = Party.Band; player.band = band; w.people[player.id] = player; }
            w.sheet = Sheet(w.show); Roster.Bonds(w); int bunk = 0;
            foreach (var p in w.people.Values)
            {
                bool bus = p.sleepsOnBus; p.here = bus; p.place = bus ? "bus_bunks" : "door"; p.act = bus ? "sleep" : "idle"; p.pose = bus ? "lie" : "stand"; if (bus && p.role != Role.Driver) p.bunk = bunk++;
                p[Need.Sleep] = .38f + w.R() * .25f; p[Need.Food] = .35f; p[Need.Water] = .4f + w.R() * .2f; p[Need.Toilet] = .35f + w.R() * .25f; p[Need.Wash] = .45f + w.R() * .3f; p[Need.Quiet] = .25f; p[Need.Company] = .2f; p[Need.Fun] = .4f;
                p.home.missing = p.onTour ? .15f + w.R() * .3f : 0; p.home.lastCall = w.t - 1440 + w.R(0, 900); p.strainInside = .25f + w.R() * .3f; p.until = w.t + (bus ? Wake(w, p) : 0);
            }
            return w;
        }

        // Crew are up for load-in; musicians when they are.
        static int Wake(World w, Person p) => p.role == Role.Driver ? 20 : p.party == Party.Crew ? 170 + w.R(0, 30) : p.role == Role.SupportMusician && p.id == "priya" ? 90 : 230 + w.R(0, 130);

        // House people come to work and leave.
        public static void Arrivals(World w)
        {
            w.houseOpen = w.Minute >= M.At("09:30") && w.Minute < M.At("01:20"); int m = w.Minute; void Come(string id, string at, string place) { if (m == M.At(at) && w.people.TryGetValue(id, out var p) && !p.here) { p.here = true; p.place = place; p.until = w.t; p.act = "idle"; } }
            Come("bastien", "09:30", "door"); Come("momo", "09:45", "door"); Come("franck", "09:50", "door"); Come("yanis", "09:58", "street"); Come("lucile", "10:40", "door"); Come("fatou", "10:15", "kitchen"); Come("enzo", "11:00", "door"); Come("ines", "13:00", "door"); Come("lena", "16:30", "door"); Come("arthur", "16:35", "door"); Come("solene", "17:30", "door"); Come("moussa", "18:00", "door"); Come("diane", "19:15", "door");
            // The driver parks and goes to a hotel: the law wants nine to eleven hours of rest before tonight's drive.
            if (m == M.At("07:15") && w.people.TryGetValue("horst", out var h)) { h.here = false; h.heading = null; h.doing = null; h.act = "sleep"; h[Need.Sleep] = .1f; h[Need.Wash] = 0; }
            if (m == M.At("23:30") && w.people.TryGetValue("horst", out h)) { h.here = true; h.place = "bus_cab"; h.act = "idle"; h[Need.Sleep] = .05f; h[Need.Food] = .2f; h[Need.Toilet] = .1f; h.until = w.t; }
            if (m == M.At("00:30")) foreach (var p in w.people.Values.Where(p => p.here && !p.sleepsOnBus && p.id != "bastien").ToList()) p.here = false;
            if (m == M.At("01:10")) foreach (var p in w.people.Values.Where(p => p.here && !p.sleepsOnBus).ToList()) p.here = false;
        }
    }
}
