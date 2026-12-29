using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // The app every tour lives by. It only knows what it knew the last time it had signal, and says so.
    public class AppSheet : App
    {
        public int tab, who; string guest = "";
        public override void Draw()
        {
            Ground(S.bg); var sh = Wd.show; K.Text(at, sh.city, K.Big, 46, S.ink, Edge, 50, 250, 54, TextAlignmentOptions.Left, false); K.Text(at, Cap(Date(true)) + ", " + (Pocket.count ?? T("show 9 of 21", "date 9 sur 21")), K.Os, 15, S.soft, Edge, 104, W - 40, 20, TextAlignmentOptions.Left, false);
            bool old = !Phone.Online; var warn = S.dark ? K.Orange : K.Hex("B5480A"); K.Text(at, (old ? T("Offline since ", "Hors ligne, ") : T("Updated ", "À jour ")) + M.Clock(ph.synced), K.Os, 13, old ? warn : S.soft, W - 200, 68, 180, 19, TextAlignmentOptions.Right, false);
            string[] names = { T("Today", "Jour"), T("Venue", "Lieu"), T("People", "Contacts"), T("Guests", "Invités"), T("Set", "Set"), T("Next", "Suite") }; float x = Edge; for (int i = 0; i < names.Length; i++)
            {
                int n = i; var t = K.Text(at, names[i], K.OsB, 16, i == tab ? S.ink : S.soft, 0, 0, 100, 24, TextAlignmentOptions.Left, false); float w = K.Wide(t) + 1; var b = K.Box(at, "tab", x - 7, 132, w + 14, 38); t.transform.SetParent(b, false); t.rectTransform.anchoredPosition = new Vector2(7, -5); t.rectTransform.sizeDelta = new Vector2(w, 24); if (i == tab) K.Fill(b, S.dark ? K.Yellow : S.ink, 7, 33, w, 3.5f); K.Press(b, () => { tab = n; ph.Redraw(true); }, S.lift, 8); x += w + (W - Edge * 2 - 292) / 5f;
            }
            K.Fill(at, S.line, 0, 170, W, 1); var c = Body(171); c.Gap(6); keepScroll = true; if (tab == 0) Day(c); else if (tab == 1) Venue(c); else if (tab == 2) People(c); else if (tab == 3) Guests(c); else if (tab == 4) Set(c); else Next(c); Fit(c);
        }
        public override void Minute() { if (tab == 0) ph.Redraw(); }

        static bool Crew(Item i) => i.who != null && i.who.Any(r => r == Role.Backline || r == Role.FrontOfHouse || r == Role.Monitors || r == Role.Lights || r == Role.TourManager || r == Role.Merch || r == Role.StageManager || r == Role.Cook || r == Role.PromoterRep || r == Role.Driver);
        static bool Band(Item i) => i.party != null && i.party.Contains(Party.Band) || i.who != null && i.who.Any(r => r <= Role.Drums);
        void Day(Col c)
        {
            string[] f = { T("Mine", "Pour moi"), T("Band", "Groupe"), T("Crew", "Équipe"), T("All", "Tout") }; var row = c.Row(40); float x = 0; for (int i = 0; i < 4; i++) { int n = i; var t = K.Text(row, f[i], i == who ? K.OsB : K.Os, 14.5f, i == who ? S.bg : S.soft, 0, 0, 120, 22, TextAlignmentOptions.Center, false); float w = K.Wide(t) + 22; var b = K.Box(row, "filter", x, 5, w, 28); if (i == who) K.Paint(K.Full(b, "on"), S.ink, 14); t.transform.SetParent(b, false); t.rectTransform.anchoredPosition = new Vector2(0, -3); t.rectTransform.sizeDelta = new Vector2(w, 22); K.Press(b, () => { who = n; ph.Redraw(true); }, S.lift, 14); x += w + 4; }
            int now = Wd.Minute; bool line = false; Item lastShown = null; var all = Wd.sheet.items.Where(i => i.title != "" || who == 0 && i.who != null && i.Wants(Me) && !Craft.Title(i, Me.role).Empty).Where(i => who == 0 ? i.Wants(Me) || i.who == null && i.party == null : who == 1 ? Band(i) || i.gig : who == 2 ? Crew(i) || i.who == null && i.party == null : true).OrderBy(ph.StartOf).ToList();
            foreach (var i in all)
            {
                int st = ph.StartOf(i), late = st - i.at; bool past = st + i.dur <= now, on = !past && st <= now, mine = i.Wants(Me), big = i.gig || i.id == "buscall"; if (!line && st > now) { Mark(c, now); line = true; } float h = late != 0 ? 66 : 58; var r = c.Row(h, Edge); float a = past ? .42f : 1;
                if (on) K.Fill(r, S.dark ? S.panel : Color.white, 0, 0, W, h); if (mine) K.Fill(r, K.Yellow.A(past ? .35f : 1), 8, 9, 5, h - 18); var warn = S.dark ? K.Orange : K.Hex("C24A00"); K.Text(r, M.Clock(st), K.OsB, 18, (late != 0 ? warn : S.ink).A(a), Edge + 2, 8, 60, 24, TextAlignmentOptions.Left, false); if (late != 0) K.Text(r, "<s>" + M.Clock(i.at) + "</s>", K.Os, 14, S.soft.A(a), Edge + 2, 34, 60, 20, TextAlignmentOptions.Left, false);
                K.Text(r, i.title == "" ? Craft.Title(i, Me.role).In(Say.french) : Words.Title(i), big ? K.OsB : K.OsB, big ? 20 : 17.5f, S.ink.A(a), 92, big ? 6 : 8, W - 92 - 30, 26, TextAlignmentOptions.Left, false); string sub = Words.Place(i.place) + (i.dur > 5 ? $", {i.dur} min" : "") + (late > 0 ? T($", {late} min late", $", {late} min de retard") : late < 0 ? T($", {-late} min early", $", avancé de {-late} min") : ""); K.Text(r, on ? T("Now. ", "En cours. ") + sub : sub, K.Os, 14.5f, S.soft.A(a), 92, big ? 32 : 32, W - 92 - 16, 20, TextAlignmentOptions.Left, false); lastShown = i;
            }
            c.Gap(18); c.Rule(S.line, 0, 14); c.Say(T("Tonight", "Ce soir"), 18, null, true, 4); c.Say(Pocket.drive ?? T("Paris to Cologne, 490 km, about 6 h. No border check expected. Have ID in your bunk, not in the trailer.", "Paris - Cologne, 490 km, environ 6 h. Pas de contrôle prévu à la frontière. Pièce d'identité dans la couchette, pas dans la remorque."), 16, S.ink, false, 18); c.Say("Notes", 18, null, true, 4); foreach (var n in Pocket.Notes()) c.Say(n, 16, S.ink, false, 9); c.Say(Boss, 16, S.soft, false, 4);
        }
        static string Boss => Me.role == Role.TourManager ? Me.Short : "Nadia";
        void Mark(Col c, int now) { var r = c.Row(22, Edge); K.Text(r, M.Clock(now), K.OsB, 13, K.Red, Edge + 2, 2, 50, 18, TextAlignmentOptions.Left, false); K.Fill(r, K.Red, 64, 10.5f, W - 64, 1.6f); }

        void Venue(Col c)
        {
            c.Gap(8); c.Say(Wd.show.venue, 24, null, true, 2); foreach (var (a, b) in Pocket.Venue(Wd)) { c.Gap(10); c.Say(a, 14, S.soft, false, 1); c.Say(b, 16.8f, S.ink, false, 0); }
            c.Gap(20); c.Rule(S.line, 0, 12); foreach (var n in Pocket.nets.Where(n => n.pass != null && n.name.StartsWith("Maroq"))) { c.Say("Wifi", 14, S.soft, false, 1); c.Say(n.name, 16.8f, null, true, 0); c.Say(n.pass, 16.8f, S.ink, false, 8); var r = c.Row(44); bool on = Phone.joined == n; var b = K.Box(r, "join", 0, 0, 200, 42); K.Paint(b, on ? S.lift : S.ink, 21); K.Text(b, on ? T("Joined", "Connecté") : T("Join this network", "Rejoindre ce réseau"), K.OsB, 15.5f, on ? S.ink : S.bg, 0, 0, 200, 42, TextAlignmentOptions.Center, false); K.Press(b, () => { n.known = true; Phone.joined = n; ph.Redraw(); }, Color.white.A(.15f), 21); }
        }
        void People(Col c)
        {
            void Part(string title, IEnumerable<Person> l)
            {
                c.Gap(14); c.Say(title, 14.5f, S.soft, false, 4); foreach (var p in l) { Line(c, 56, () => ph.OpenThread(p.id), out var r); Face(r, p.id, Edge, 8, 40); K.Text(r, p.name, K.OsB, 16.8f, S.ink, 74, 8, 200, 22, TextAlignmentOptions.Left, false); K.Text(r, Words.Job(p), K.Os, 14.5f, S.soft, 74, 30, 230, 20, TextAlignmentOptions.Left, false); var b = K.Box(r, "call", W - 58, 6, 44, 44); K.Icon(b, "calls", 20, S.ink, 12, 12); K.Press(b, () => ph.CallUp(p.id), S.lift, 22); }
            }
            var all = Wd.people.Values.Where(p => !p.isPlayer).ToList(); Part(T("At the venue", "Sur place"), all.Where(p => p.party == Party.House || p.party == Party.Promoter)); Part(T("Crew", "Équipe"), all.Where(p => p.party == Party.Crew || p.party == Party.Driver)); Part(T("Band", "Groupe"), all.Where(p => p.party == Party.Band)); Part("Saltmarrow", all.Where(p => p.party == Party.Support));
        }
        void Guests(Col c)
        {
            bool shut = Wd.Minute > Pocket.guestClose; c.Gap(10); c.Say(T($"{Pocket.guests.Count(g => g.ok)} of {Pocket.guestMax}", $"{Pocket.guests.Count(g => g.ok)} sur {Pocket.guestMax}"), 30, null, true, 0); c.Say(shut ? T($"Closed at {M.Clock(Pocket.guestClose)}. After that you ask Nadia, nicely, and hear no.", $"Fermée à {M.Clock(Pocket.guestClose)}. Après, on demande gentiment à Nadia, et c'est non.") : T($"For the whole band. Closes at {M.Clock(Pocket.guestClose)}.", $"Pour tout le groupe. Ferme à {M.Clock(Pocket.guestClose)}."), 15.5f, S.soft, false, 14);
            foreach (var g in Pocket.guests) { var r = c.Row(46); K.Text(r, g.name, K.Os, 17, g.ok ? S.ink : S.soft, 0, 10, 240, 24, TextAlignmentOptions.Left, false); K.Text(r, g.ok ? T("on the list", "sur la liste") : T("waiting", "en attente"), K.Os, 14, S.soft, W - 140, 12, 100, 20, TextAlignmentOptions.Right, false); K.Fill(r, S.line, 0, 45, W - 40, 1); }
            c.Gap(14); var pen = c.Row(48); K.Paint(K.Full(pen, "bg"), S.dark ? S.lift : Color.white, 12); K.Input(pen, 16, 7, W - 130, 34, K.Os, 16.5f, S.ink, S.soft, T("First and last name", "Prénom et nom"), guest, _ => Add(), v => guest = v); var a = K.Box(pen, "add", W - 40 - 46, 2, 44, 44); K.Icon(a, "plus", 20, S.ink, 12, 12); K.Press(a, Add, S.line, 12);
            void Add() { if (string.IsNullOrWhiteSpace(guest)) return; Pocket.guests.Add((guest.Trim(), !shut && Pocket.guests.Count(g => g.ok) < Pocket.guestMax)); guest = ""; ph.Redraw(); }
        }
        void Set(Col c)
        {
            int total = Pocket.set.Sum(s => s.seconds); c.Gap(10); c.Say(T($"{total / 60} min of music in 75", $"{total / 60} min de musique sur 75"), 15.5f, S.soft, false, 10); int n = 0; foreach (var s in Pocket.set) { var r = c.Row(41); bool real = s.seconds > 100; if (real) K.Text(r, (++n).ToString(), K.Os, 15, S.soft, 0, 9, 24, 22, TextAlignmentOptions.Left, false); K.Text(r, s.name, real ? K.OsB : K.Os, real ? 18 : 16, real ? S.ink : S.soft, 32, 7, 230, 26, TextAlignmentOptions.Left, false); K.Text(r, s.note, K.Os, 14, S.soft, 190, 10, 90, 20, TextAlignmentOptions.Right, false); K.Text(r, $"{s.seconds / 60}:{s.seconds % 60:00}", K.Os, 15, S.soft, W - 110, 9, 70, 22, TextAlignmentOptions.Right, false); K.Fill(r, S.line, 32, 40, W - 72, 1); }
        }
        void Next(Col c) { c.Gap(4); foreach (var s in Pocket.next) { c.Gap(14); c.Say(T(s.date, s.frDate), 14, S.soft, false, 0); c.Say(s.city, 21, s.off ? S.soft : S.ink, true, 0); if (s.room != "") c.Say(s.room, 16, S.ink, false, 0); c.Say(T(s.note, s.frNote), 15, S.soft, false, 12); c.Rule(S.line); } }
    }

    // Not a street map: a plan of how the place hangs together, drawn like a metro line. It names only what you have seen or been told about.
    public class AppMap : App
    {
        public string pick; Image here; string me;
        static readonly Dictionary<string, Vector2> at2 = new Dictionary<string, Vector2>
        {
            ["bus_rear"] = V(56, 40), ["bus_bunks"] = V(128, 40), ["bus_front"] = V(204, 40), ["bus_wc"] = V(278, 22), ["bus_galley"] = V(278, 58), ["bus_cab"] = V(340, 40), ["bakery"] = V(56, 112), ["corner"] = V(110, 140), ["street"] = V(204, 116), ["queue"] = V(306, 116),
            ["door"] = V(204, 184), ["box"] = V(306, 184), ["court"] = V(204, 244), ["resto"] = V(122, 244), ["bar"] = V(50, 244), ["kitchen"] = V(50, 298), ["wc_public"] = V(122, 304), ["stairs"] = V(204, 304),
            ["merch"] = V(122, 372), ["tiers"] = V(204, 372), ["foh"] = V(284, 372), ["hallbar"] = V(122, 428), ["pit"] = V(204, 428), ["stage"] = V(204, 486), ["mons"] = V(122, 486), ["wings"] = V(284, 486), ["corridor"] = V(284, 546), ["dressing"] = V(204, 546), ["dressing2"] = V(204, 598), ["office"] = V(284, 604), ["shower"] = V(348, 592), ["wc_back"] = V(350, 546)
        };
        static Vector2 V(float x, float y) => new Vector2(x, y);
        static bool Named(string id) => Pocket.found.Contains(id) || Pocket.told.Contains(id);
        public override bool Back() { if (pick == null) return false; pick = null; return true; }
        public override void Minute() { if (Me.place != me) ph.Redraw(); }

        public override void Draw()
        {
            Ground(S.bg); K.Text(at, Wd.show.venue, K.OsB, 24, S.ink, Edge, 54, 280, 32, TextAlignmentOptions.Left, false); K.Text(at, T("Only what you have found, or been told about", "Seulement ce que tu as trouvé, ou qu'on t'a dit"), K.Os, 14, S.soft, Edge, 86, W - 40, 20, TextAlignmentOptions.Left, false); me = Me.place; var p = K.Box(at, "plan", 0, 114, W, 640);
            // floors, as bands
            Band(p, 0, 160, T("Street", "Rue")); bool paris = Wd.places["street"]?.fr == null; Band(p, 160, 178, paris ? T("Upstairs", "En haut") : T("Yard and front", "Cour et entrée")); Band(p, 338, 116, paris ? T("Hall, downstairs", "Salle, en bas") : T("Hall", "Salle")); Band(p, 454, 186, T("Stage and rooms", "Scène et loges")); var done = new HashSet<string>(); var way = Way();
            for (int pass = 0; pass < 2; pass++) foreach (var a in Wd.places.all.Values) foreach (var n in a.near.Keys) { if (!at2.ContainsKey(a.id) || !at2.ContainsKey(n)) continue; string key = string.CompareOrdinal(a.id, n) < 0 ? a.id + n : n + a.id; bool on = way.Contains(key); if (pass == 0 && !done.Add(key) || pass == 1 && !on) continue; Tie(p, a.id, n, pass == 1); }
            foreach (var kv in at2) Dot(p, kv.Key, kv.Value); if (pick != null) Card();
        }
        void Band(Transform p, float y, float h, string name) { bool odd = y == 160 || y == 454; if (odd) K.Fill(p, S.dark ? K.Hex("0E1012") : K.Hex("E9EDEF"), 0, y, W, h); var t = K.Text(p, name, K.Os, 12.5f, S.soft.A(.8f), W - 150, y + 6, 138, 18, TextAlignmentOptions.Right, false); }

        void Tie(Transform p, string a, string b, bool way)
        {
            var c = way ? K.Yellow : Named(a) && Named(b) ? (S.dark ? K.Hex("4C5358") : K.Hex("A9B2B7")) : (S.dark ? K.Hex("22262A") : K.Hex("D3DADD")); float w = way ? 5 : 3; if (way && !S.dark) c = K.Hex("D9A400"); if (a == "court" && b == "corridor" || a == "corridor" && b == "court") { Seg(p, at2["court"], V(246, 262), c, w); Seg(p, V(246, 262), V(246, 508), c, w); Seg(p, V(246, 508), at2["corridor"], c, w); return; } Seg(p, at2[a], at2[b], c, w);
        }
        static void Seg(Transform p, Vector2 a, Vector2 b, Color c, float w) { var r = K.Box(p, "way", 0, 0, (b - a).magnitude + w, w); r.pivot = new Vector2(.5f, .5f); r.anchoredPosition = new Vector2((a.x + b.x) / 2, -(a.y + b.y) / 2); r.localRotation = Quaternion.Euler(0, 0, -Mathf.Atan2(b.y - a.y, b.x - a.x) * Mathf.Rad2Deg); K.Paint(r, c, w / 2); }

        HashSet<string> Way()
        {
            var l = new HashSet<string>(); if (pick == null || me == null || pick == me) return l; string at = me; for (int i = 0; i < 40 && at != pick; i++) { string best = null; int d = int.MaxValue; foreach (var n in Wd.places[at].near) { int v = n.Value + Wd.places.Walk(n.Key, pick); if (v < d) { d = v; best = n.Key; } } if (best == null) break; l.Add(string.CompareOrdinal(at, best) < 0 ? at + best : best + at); at = best; } return l;
        }
        static string Mark(Place p) => p.Has("toilet") || p.Has("wee") ? "toilet" : p.Has("shower") ? "shower" : p.Has("bunk") ? "bed" : p.id == "stage" ? "stage" : p.Has("food") ? "hunger" : null;

        void Dot(Transform p, string id, Vector2 v)
        {
            var pl = Wd.places[id]; if (pl == null) return; bool known = Named(id), seen = Pocket.found.Contains(id), mine = id == me; float d = mine ? 20 : known ? 13 : 9; var hit = K.Box(p, id, v.x - 26, v.y - 22, 52, 44); var r = K.Box(hit, "dot", 26 - d / 2, 22 - d / 2, d, d); K.Paint(r, mine ? K.Blue : seen ? S.ink : known ? S.bg : S.dark ? K.Hex("33393D") : K.Hex("C3CCD0"), d / 2); if (known && !seen && !mine) K.Ring(r, S.ink, 0, 0, d, d, d / 2, 2.2f); if (mine) { here = K.Ring(r, Color.white, 0, 0, d, d, d / 2, 2.6f); }
            if (!known) { K.Press(hit, () => { pick = id; ph.Redraw(); }, S.lift.A(.6f), 12); return; } K.Press(hit, () => { pick = pick == id ? null : id; ph.Redraw(); }, S.lift.A(.6f), 12); string m = Mark(pl); if (m != null && !mine) { K.Paint(K.Box(hit, "plate", 13, 9, 26, 26), S.ink, 13); K.Icon(hit, m, 17, S.bg, 17.5f, 13.5f); }
            var t = K.Text(p, Brief(id), mine || pick == id ? K.OsB : K.Os, 12.5f, S.ink, v.x - 50, v.y + (m != null && !mine ? 12 : 9), 100, 18, TextAlignmentOptions.Top, false); t.overflowMode = TextOverflowModes.Overflow;
        }
        // names short enough for a plan
        static string Brief(string id)
        {
            var own = Wd.places[id]; if (own?.fr != null) { string n = Cap(System.Text.RegularExpressions.Regex.Replace(Say.french ? own.fr : own.name, @"^(The |Le |La |L'|Les )", "")); if (n.Length <= 19) return n; if (id == "street") return T("Street", "Rue"); if (id == "corner") return T("In town", "En ville"); } return Brief0(id);
        }
        static string Brief0(string id) => id switch { "bus_rear" => T("Rear lounge", "Salon arr."), "bus_front" => T("Lounge", "Salon"), "bus_bunks" => T("Bunks", "Couchettes"), "bus_wc" => T("WC, no. 1 only", "WC, pipi"), "bus_galley" => T("Galley", "Cuisine"), "bus_cab" => "Horst", "wc_public" => T("Toilets", "Toilettes"), "wc_back" => T("Toilet", "WC"), "shower" => T("Shower", "Douche"), "dressing" => T("Our room", "Notre loge"), "dressing2" => T("Support room", "Loge support"), "office" => "Production", "corner" => "Ménilmontant", "wings" => T("Side stage", "Bord de scène"), "mons" => T("Monitors", "Retours"), "foh" => T("Desk", "Régie"), "box" => T("Box office", "Billetterie"), "bar" => T("Bar", "Bar"), "street" => "Rue Boyer", "corridor" => T("Corridor", "Couloir"), _ => Words.Place(id).Replace("The ", "").Replace("La ", "").Replace("L'", "").Replace("Les ", "") is string s ? Cap(s) : id };

        void Card()
        {
            var pl = Wd.places[pick]; if (pl == null) return; bool known = Named(pick); int sec = Wd.places.Walk(me, pick); var r = K.Box(at, "card", 10, H - 152, W - 20, 124); K.Paint(r, S.dark ? S.lift : Color.white, 18); if (!S.dark) K.Ring(r, S.line, 0, 0, W - 20, 124, 18, 1.2f); K.Text(r, known ? Cap(Words.Place(pick)) : T("You haven't been there", "Tu n'y as pas encore mis les pieds"), K.OsB, 19, S.ink, 18, 14, W - 90, 26, TextAlignmentOptions.Left, false);
            string s = pick == me ? T("You are here", "Tu es ici") : (sec < 60 ? T("Less than a minute on foot", "Moins d'une minute à pied") : T($"{Mathf.RoundToInt(sec / 60f)} min on foot", $"{Mathf.RoundToInt(sec / 60f)} min à pied")); if (known && !Pocket.found.Contains(pick)) s += T(", so they say", ", à ce qu'on dit"); K.Text(r, s, K.Os, 15.5f, S.soft, 18, 40, W - 60, 22, TextAlignmentOptions.Left, false);
            if (pick != me) { var b = K.Box(r, "go", 14, 72, 170, 40); K.Paint(b, S.ink, 20); K.Icon(b, "walk", 19, S.bg, 16, 10.5f); K.Text(b, T("Point me there", "Montre-moi"), K.OsB, 15, S.bg, 42, 0, 124, 40, TextAlignmentOptions.Left, false); string to = pick; K.Press(b, () => { Phone.Walk(to); Phone.Lower(); }, Color.white.A(.18f), 20); } var x = K.Box(r, "x", W - 20 - 46, 8, 40, 40); K.Icon(x, "close", 18, S.soft, 11, 11); K.Press(x, () => { pick = null; ph.Redraw(); }, S.line, 20);
        }
        public override void Tick() { if (here != null) here.color = Color.white.A(.55f + .45f * Mathf.Sin(Time.unscaledTime * 3)); }
    }
}
