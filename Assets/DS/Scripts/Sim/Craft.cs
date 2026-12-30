using System;
using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // Who you can be on this tour. Five people play; ten others make it possible. Everything that depends on the player's trade and not on a situation is here:
    // whose place they take, when they get up, what is theirs on the day sheet, and what it costs the others when they are not there.
    public static class Craft
    {
        public static readonly Role[] Band = { Role.Vocals, Role.LeadGuitar, Role.RhythmGuitar, Role.Bass, Role.Drums };
        public static readonly Role[] Crew = { Role.FrontOfHouse, Role.Monitors, Role.Lights, Role.Backline, Role.StageManager, Role.TourManager, Role.PromoterRep, Role.Cook, Role.Merch, Role.Driver };
        public static bool Plays(Role r) => (int)r <= (int)Role.Drums;
        public static bool Plays(Person p) => p != null && Plays(p.role);

        // The name of the trade, the way it stands on a pass.
        public static Duo Name(Role r)
        {
            switch (r)
            {
                case Role.Vocals: return ("vocals", "chant"); case Role.LeadGuitar: return ("lead guitar", "guitare lead"); case Role.RhythmGuitar: return ("rhythm guitar", "guitare rythmique"); case Role.Bass: return ("bass", "basse"); case Role.Drums: return ("drums", "batterie");
                case Role.FrontOfHouse: return ("sound, front of house", "son, façade"); case Role.Monitors: return ("sound, monitors", "son, retours"); case Role.Lights: return ("lights", "lumières"); case Role.Backline: return ("backline, roadie", "backline, roadie"); case Role.StageManager: return ("stage manager", "régie plateau");
                case Role.TourManager: return ("tour manager", "régie de tournée"); case Role.PromoterRep: return ("promoter", "production, promo"); case Role.Cook: return ("catering", "catering"); case Role.Merch: return ("merch", "merch"); case Role.Driver: return ("driver", "chauffeur"); default: return ("tour", "tournée");
            }
        }

        // What you say when somebody asks what you do.
        public static Duo Says(Role r)
        {
            switch (r)
            {
                case Role.Vocals: return ("I sing", "je chante"); case Role.LeadGuitar: return ("lead guitar", "guitare lead"); case Role.RhythmGuitar: return ("rhythm guitar", "guitare rythmique"); case Role.Bass: return ("bass", "basse"); case Role.Drums: return ("drums", "batterie");
                case Role.FrontOfHouse: return ("front of house", "à la façade"); case Role.Monitors: return ("I do the ears", "je fais les retours"); case Role.Lights: return ("I do the lights", "je fais la lumière"); case Role.Backline: return ("backline", "backline"); case Role.StageManager: return ("I run the stage", "je tiens le plateau");
                case Role.TourManager: return ("I'm the tour manager", "je fais la régie de tournée"); case Role.PromoterRep: return ("I'm with the promoter", "je suis à la production"); case Role.Cook: return ("I feed them", "je les nourris"); case Role.Merch: return ("I sell the shirts", "je tiens le merch"); case Role.Driver: return ("I drive the bus", "je conduis le bus"); default: return ("I'm on the tour", "je suis sur la tournée");
            }
        }

        // For the mind: one plain sentence about what this person is here for.
        public static string Trade(Role r)
        {
            switch (r)
            {
                case Role.FrontOfHouse: return "mixes the sound the audience hears"; case Role.Monitors: return "mixes what each musician hears in their ears"; case Role.Lights: return "runs the lights"; case Role.Backline: return "looks after the instruments and builds the stage"; case Role.StageManager: return "runs the stage and the changeovers";
                case Role.TourManager: return "is the tour manager and is responsible for everybody"; case Role.PromoterRep: return "works for the promoter: tickets, doors, the money"; case Role.Cook: return "cooks for the whole tour"; case Role.Merch: return "sells the merch"; case Role.Driver: return "drives the bus at night and sleeps by day"; default: return Plays(r) ? "plays in the band" : "works on the tour";
            }
        }

        // The place of the player on the bus: the band's, or the crew's.
        public static void Fit(Person p, string band) { p.isPlayer = true; p.onTour = p.sleepsOnBus = true; p.party = Plays(p) ? Party.Band : p.role == Role.Driver ? Party.Driver : Party.Crew; p.band = p.role == Role.Driver ? "" : band; }

        // When the curtain opens, in minutes of the day. Below zero: whenever a musician wakes up.
        public static int Wake(Role r)
        {
            switch (r)
            {
                case Role.Cook: return M.At("07:55"); case Role.TourManager: return M.At("08:20"); case Role.PromoterRep: return M.At("08:40"); case Role.StageManager: return M.At("08:55"); case Role.Backline: return M.At("09:05"); case Role.FrontOfHouse: return M.At("09:15"); case Role.Monitors: return M.At("09:15"); case Role.Lights: return M.At("09:20"); case Role.Merch: return M.At("09:45"); case Role.Driver: return M.At("15:05"); default: return -1;
            }
        }

        // ---------------------------------------------------------------- the day sheet, from where you stand

        static void Add(DaySheet d, string id, int at, int dur, string place, string act, Role r) { if (d.Get(id) == null) d.items.Add(new Item { id = id, title = "", at = at, dur = dur, place = place, act = act, who = new[] { r } }); }
        static void Join(DaySheet d, Role r, params string[] ids) { foreach (var id in ids) { var i = d.Get(id); if (i != null && i.who != null && !i.who.Contains(r)) i.who = i.who.Append(r).ToArray(); } }

        public static void Sheet(DaySheet d, Person me, Stop s)
        {
            if (d == null || me == null || Plays(me)) return; var set = d.Get("set"); var r = me.role; bool club = d.Get("loadin") != null;
            switch (r)
            {
                case Role.StageManager: Join(d, r, "loadin", "build", "linecheck", "change1", "change2", "loadout"); if (set != null) Add(d, "set_sm", set.at - 3, set.dur + 4, "wings", "wings", r); break;
                case Role.Merch: Join(d, r, "loadin"); break;
                case Role.TourManager: if (club && d.Get("doors") is Item o) Add(d, "tm_list", o.at - 25, 20, "box", "tickets", r); if (d.busCall < 1990) Add(d, "count", d.busCall - 14, 14, "bus_front", "count", r); break;
                case Role.PromoterRep: if (club) { Join(d, r, "loadin"); if (d.Get("box") == null && d.Get("doors") is Item b) Add(d, "box", b.at - 30, 180, "box", "tickets", r); } break;
                case Role.Cook: if (club && d.Get("cook1") == null) { Add(d, "cook1", M.At("11:00"), 180, "kitchen", "cook", r); Add(d, "cook2", M.At("16:30"), 240, "kitchen", "cook", r); } break;
                case Role.Driver: if (d.Get("drive") is Item g) Add(d, "walkround", M.At("23:40"), 60, "street", "walkround", r); break;
            }
        }

        // How a line that is only yours is called when it comes up.
        public static Duo Title(Item i, Role r)
        {
            if (i == null) return default;
            switch (i.id)
            {
                case "loadin": return ("Load-in", "Load-in"); case "build": return r == Role.Lights ? new Duo("Focus the lamps", "Pointer les projecteurs") : new Duo("Build the stage", "Monter le plateau"); case "linecheck": case "lc_foh": case "lc_mon": return ("Line check", "Line check");
                case "sc_foh": case "sc_mon": case "sc_bl": return ("Soundcheck", "Les balances"); case "set_foh": return ("The show. The desk is yours", "Le concert. La console est à toi"); case "set_mon": return ("The show. Five pairs of ears", "Le concert. Cinq paires d'oreilles"); case "set_ld": return ("The show. The dark is yours", "Le concert. Le noir est à toi"); case "set_bl": return ("The show, from the side", "Le concert, depuis la coulisse"); case "set_sm": return ("The show, from the side", "Le concert, depuis la coulisse"); case "set_tm": return ("The show, from the side", "Le concert, depuis la coulisse");
                case "change1": case "change2": return ("Changeover", "Changement de plateau"); case "loadout": return ("Load-out", "Load-out"); case "settle": return ("Settlement, in the office", "Le règlement, au bureau"); case "tm_list": return ("Guest list to the box office", "La guest list à la billetterie"); case "count": return ("Count heads in the bus", "Compter les têtes dans le bus");
                case "box": return ("The box office opens", "La billetterie ouvre"); case "cook1": return ("Lunch for all of them", "Le déjeuner de tout le monde"); case "cook2": return ("Dinner for all of them", "Le dîner de tout le monde"); case "merchset": return ("Put the merch up", "Monter le merch"); case "sell": return ("Merch is open", "Le merch ouvre"); case "sweep": return ("Count the merch", "Compter le merch");
                case "walkround": return ("Walk round the bus", "Le tour du bus"); case "drive": return ("You drive", "Tu conduis"); case "meeting": return ("Label visit", "La visite du label"); default: return string.IsNullOrEmpty(i.title) ? default : new Duo(i.title, i.title);
            }
        }

        // What the hand reads when it can start it.
        public static Duo Offer(Item i, Role r)
        {
            switch (i.id)
            {
                case "loadin": return ("Take a case", "Prendre un flight"); case "loadout": return ("Load out with the others", "Charger avec les autres"); case "build": return r == Role.Lights ? new Duo("Focus the lamps", "Pointer les projecteurs") : new Duo("Build the stage", "Monter le plateau"); case "sc_bl": case "set_tm": return ("Stand by, side of stage", "Rester en coulisse, au cas où");
                case "linecheck": return ("Line check, from the stage", "Line check, côté plateau"); case "lc_foh": case "lc_mon": return ("Ring it out", "Chasser les larsens"); case "sc_foh": case "sc_mon": case "set_foh": case "set_mon": case "set_ld": return ("Take the desk", "Prendre la console"); case "change1": case "change2": return ("Start the changeover", "Lancer le changement"); case "settle": return ("Sit down with the numbers", "S'asseoir devant les chiffres"); case "tm_list": return ("Hand over the guest list", "Donner la guest list"); case "count": return ("Count heads", "Compter les têtes");
                case "box": return ("Open the window", "Ouvrir le guichet"); case "cook1": case "cook2": return ("Cook", "Cuisiner"); case "merchset": return ("Put the merch up", "Monter le merch"); case "sell": return ("Open the table", "Ouvrir le stand"); case "sweep": return ("Count what is left", "Compter ce qui reste"); case "walkround": return ("Walk round the bus", "Faire le tour du bus"); case "drive": return ("Drive", "Conduire"); case "meeting": return ("Sit in on the meeting", "Assister au rendez-vous"); default: return ("Get to work", "S'y mettre");
            }
        }

        // The line of the sheet that is yours right now, a little early included. The box and the table stay open for hours; one line at a time all the same.
        public static Item Now(World w, Person me, int early = 6) { if (w?.sheet == null || me == null || Plays(me)) return null; int m = w.Minute; return w.sheet.items.Where(i => i.act != null && i.who != null && m >= i.Start - early && m < i.End && i.Wants(me)).OrderByDescending(i => i.Start).FirstOrDefault(); }
    }

    // What the player has done of their own trade today, and what happens when they have not.
    public class Watch
    {
        public Dictionary<string, float> done = new Dictionary<string, float>(), before = new Dictionary<string, float>();      /* before: yesterday's, for the diary */ public List<string> asked = new List<string>(), missed = new List<string>(); public int day = -1; public float craft, shows, sum;      // craft: what tonight's show gets from the player's work, -1 to 1
        static readonly string[] Care = { "loadin", "lc_foh", "sc_foh", "sc_mon", "set_foh", "set_mon", "set_ld", "set_bl", "set_sm", "change1", "change2", "loadout", "settle", "box", "cook1", "cook2", "sell", "drive" };

        public void Dawn(int d) { day = d; before = new Dictionary<string, float>(done); done.Clear(); asked.Clear(); missed.Clear(); craft = 0; }
        public bool Did(string id) => done.ContainsKey(id);

        // A piece of work is finished, well or badly (0 to 1).
        public void Finish(Road r, Item i, float q)
        {
            if (i == null) return; bool first = !done.ContainsKey(i.id); done[i.id] = first ? q : Math.Max(done[i.id], q); if (!first) return; var me = r.w.Player; float v = q - .5f; var x = r.Of(me); x.Conf(v * .12f);
            switch (i.id)
            {
                case "set_foh": case "set_mon": case "set_ld": case "set_bl": case "set_sm":
                    craft += v * 1.2f; shows++; sum += q; me.body.rush = Math.Max(me.body.rush, .45f + q * .4f); foreach (var p in r.w.people.Values.Where(p => p.party == Party.Band && p != me).ToList()) { Social.Leave(r.w, p, me, v * .10f, v * .20f, v * .05f, v < 0 ? -v * .1f : 0, v * .02f); p.mood = M.Clamp(p.mood + v * .12f); }
                    if (q > .78f) Mem(r, Party.Band, me, "{0} had us tonight. I didn't have to think once.", "{0} nous a portés ce soir. J'ai pas eu à réfléchir une seule fois.", .55f, .8f); else if (q < .3f) Mem(r, Party.Band, me, "Whatever {0} was doing tonight, it wasn't the show we were playing.", "Je sais pas ce que {0} faisait ce soir, mais c'était pas notre concert.", .55f, -.7f); break;
                case "lc_foh": case "sc_foh": case "sc_mon": craft += v * .35f; Party_(r, Party.Band, me, v * .04f, v * .10f); break;
                case "change1": case "change2": craft += v * .3f; Party_(r, Party.Crew, me, v * .05f, v * .14f); Party_(r, Party.House, me, v * .04f, v * .10f); break;
                case "loadin": case "loadout": Party_(r, Party.Crew, me, .05f, .08f + v * .08f); Party_(r, Party.House, me, .06f, .10f + v * .08f); Story.Wear(me, "back", -.03f); me[Need.Water] += .15f; break;
                case "cook1": case "cook2": foreach (var p in r.w.people.Values.Where(p => p.here && p != me && p.party != Party.Crowd).ToList()) { Social.Leave(r.w, p, me, v * .10f, v * .10f, v * .03f, 0, v * .03f); p.mood = M.Clamp(p.mood + v * .10f); if (q > .4f) p[Need.Food] = Math.Min(p[Need.Food], .3f); } break;
                case "settle": Party_(r, r.w.Player.role == Role.PromoterRep ? Party.Crew : Party.Promoter, me, v * .04f, v * .20f); break;
                case "drive": foreach (var p in r.w.people.Values.Where(p => p.sleepsOnBus && p != me).ToList()) { Social.Leave(r.w, p, me, v * .06f, v * .14f, v * .08f, 0, 0); var o = r.Of(p); o.debt = Math.Max(0, o.debt - q * 1.6f + .8f); } break;
                default: Party_(r, Party.Crew, me, v * .03f, v * .08f); break;
            }
        }
        static void Party_(Road r, Party p, Person me, float like, float respect) { foreach (var o in r.w.people.Values.Where(o => o.party == p && o != me && o.here).ToList()) Social.Leave(r.w, o, me, like, respect, 0, 0, like * .2f); }
        static void Mem(Road r, Party p, Person me, string en, string fr, float weight, float tone) { var o = r.w.people.Values.Where(o => o.party == p && o != me && o.here).OrderBy(o => r.w.R()).FirstOrDefault(); if (o != null) r.story.Remember(o, me.id, new Duo(string.Format(en, me.Short), string.Format(fr, me.Short)), weight, tone, "craft"); }

        // Every minute: somebody writes when you are late, and somebody else does it when you do not come.
        public void Tick(Road r)
        {
            var w = r.w; var me = w.Player; if (day != w.Day) Dawn(w.Day); if (me == null || !me.here || Craft.Plays(me) || w.sheet == null || r.After > 0) return; int m = w.Minute;
            foreach (var i in w.sheet.items)
            {
                if (i.who == null || !i.Wants(me) || Array.IndexOf(Care, i.id) < 0 || done.ContainsKey(i.id)) continue; int slack = i.id == "loadin" ? 14 : i.id == "sell" || i.id == "box" ? 12 : i.id.StartsWith("cook") ? 45 : 7; bool there = Near(w, me, i.place); if (i.id == "drive") continue;
                if (m == i.Start + slack && !there && !asked.Contains(i.id)) { asked.Add(i.id); var who = Asks(w, me, i); if (who != null) r.phone.Get(who, Late(i, me), "They are supposed to be working already, and are not there."); }
                if (m == Math.Min(i.End - 2, i.Start + (i.id == "loadin" || i.id == "loadout" ? 60 : i.id.StartsWith("cook") ? 130 : i.id == "box" || i.id == "sell" ? 60 : 32)) && !there && !missed.Contains(i.id)) Miss(r, i);
            }
        }
        static bool Near(World w, Person me, string place) { if (me.place == place || me.heading == place) return true; var a = w.places[me.place]; return a != null && w.places.Walk(me.place, place) <= 14 && a.zone != "bus"; }

        // The one who looks at their watch.
        static string Asks(World w, Person me, Item i)
        {
            foreach (var id in i.id.StartsWith("cook") ? new[] { "nadia", "ruben", "dylan" } : i.id == "settle" ? new[] { me.role == Role.PromoterRep ? "nadia" : "ines", "bastien", "nadia" } : new[] { "nadia", "dylan", "gareth" }) if (id != me.id && w.people.TryGetValue(id, out var p) && p.here) return id;
            var l = w.people.Values.Where(p => p != me && p.here && p.party == Party.Crew).ToList(); return l.Count > 0 ? l[0].id : null;
        }
        static Duo Late(Item i, Person me)
        {
            switch (i.id)
            {
                case "loadin": return ("The trailer is open and I'm counting hands. I have one pair too few", "La remorque est ouverte et je compte les mains. Il m'en manque une paire"); case "loadout": return ("Trailer. Now would be nice", "Remorque. Maintenant, ce serait bien");
                case "lc_foh": case "sc_foh": return ("There's a drummer hitting one drum and nobody at the desk. Guess who I'm writing to", "Y a un batteur qui tape sur un fût et personne à la console. Devine à qui j'écris"); case "sc_mon": return ("Five people are pointing at their ears and there's nobody to point at", "Cinq personnes montrent leurs oreilles et y a personne à qui les montrer");
                case "set_foh": case "set_ld": return ("WHERE ARE YOU. The desk is empty", "T'ES OÙ. Y a personne à la console"); case "set_mon": case "set_bl": case "set_sm": return ("They're walking on and the side of the stage is empty", "Ils entrent en scène et la coulisse est vide"); case "change1": case "change2": return ("Changeover. It's running without you", "Le changement. Il tourne sans toi");
                case "settle": return ("I'm in the office with a calculator. Coming?", "Je suis au bureau avec une calculette. Tu viens ?"); case "box": return ("There are forty people in front of a closed window", "Y a quarante personnes devant un guichet fermé"); case "cook1": case "cook2": return ("People are walking past the kitchen very slowly. Is there food?", "Y a des gens qui passent devant la cuisine très lentement. On mange ?"); case "sell": return ("Someone's standing at the merch table with money in his hand. Just standing there", "Y a un type devant la table de merch avec des billets à la main. Il attend"); default: return ("Where are you?", "T'es où ?");
            }
        }

        // It got done. It always gets done. By somebody whose job it was not.
        void Miss(Road r, Item i)
        {
            missed.Add(i.id); var w = r.w; var me = w.Player; bool show = i.id.StartsWith("set_"); if (show) craft -= .5f; else if (i.id == "sc_foh" || i.id == "sc_mon" || i.id.StartsWith("change")) craft -= .15f; float k = show ? 1.6f : 1;
            var by = w.people.Values.Where(p => p != me && p.here && p.heading == null && p.act != "play" && (i.id.Contains("foh") ? p.role == Role.HouseSound : i.id.Contains("mon") ? p.role == Role.HouseSound || p.role == Role.Backline : i.id == "set_ld" ? p.role == Role.HouseLight : i.id.StartsWith("cook") ? p.role == Role.Cook : p.party == Party.Crew || p.party == Party.House)).OrderBy(p => w.R()).FirstOrDefault();
            foreach (var p in w.people.Values.Where(p => p != me && p.here && (p.party == Party.Crew || show && p.party == Party.Band)).ToList()) Social.Leave(w, p, me, -.04f * k, -.10f * k, -.04f * k, .04f * k, 0);
            if (by != null) { r.story.Remember(by, me.id, new Duo("I did " + me.Short + "'s job today, on top of mine.", "Aujourd'hui j'ai fait le boulot de " + me.Short + ", en plus du mien."), .6f, -.7f, "craft"); by.To(me.id).strain = M.Clamp(by.To(me.id).strain + .12f); r.story.notices.Add(new Notice { text = new Duo(by.Short + " did it. Nobody says anything about it, for a long time.", "C'est " + by.Short + " qui l'a fait. Personne n'en parle, pendant longtemps."), who = by.id, from = w.t, until = w.t + 600 }); }
        }
    }
}
