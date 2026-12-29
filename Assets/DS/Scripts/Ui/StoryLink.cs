// Joins the interface to Story (DS.Sim.Phone, DS.Sim.Story).
using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;

namespace DS
{
    public static class StoryLink
    {
        static Road road; static DS.Sim.Phone P => road.phone; static bool F => Say.french; static readonly Dictionary<string, string> last = new Dictionary<string, string>();

        // Runs by itself when a tour begins and Tour.road is set. From then on messages, calls, situations and small observations come from Story.
        public static void Begin(Road r)
        {
            End(); road = r; spoke = F; Phone.autoStory = false; Pocket.threads.Clear(); Pocket.notices.Clear(); Pocket.calls.Clear(); foreach (var c in P.chains.Values) Mirror(c); P.Came += Came; r.story.Opened += Opened; r.story.Closed += Closed; r.story.Seen += Seen;
            Facts(null); r.Morning += Facts; Opt.Changed += Speak; Phone.Answer = Answer; Phone.Suggest = Suggest; Phone.Reading = t => P.Read(t.id); Phone.Dial = Dial; Phone.EveryMinute = Minute; Phone.Called += Called; Phone.It?.Redraw();
        }
        public static void End() { if (road == null) return; P.Came -= Came; road.Morning -= Facts; Opt.Changed -= Speak; road.story.Opened -= Opened; road.story.Closed -= Closed; road.story.Seen -= Seen; Phone.Called -= Called; Phone.Answer = null; Phone.Suggest = null; Phone.Reading = null; Phone.Dial = null; Phone.EveryMinute = null; road = null; last.Clear(); }

        // The tour app and the bank follow the route.
        static void Facts(Stop _)
        {
            Pocket.next = road.route.Skip(road.at + 1).Take(7).Select(s => new Leg { date = Day(s.date, "en-GB"), frDate = Day(s.date, "fr-FR"), city = s.In(F), room = s.kind == "off" ? "" : s.venue, off = s.kind == "off", note = s.kind == "off" ? "Day off" + (s.hotel ? ", hotel" : "") : s.km + " km" + (s.stairs ? ", stairs" : ""), frNote = s.kind == "off" ? "Day off" + (s.hotel ? ", hôtel" : "") : s.km + " km" + (s.stairs ? ", escalier" : "") }).ToList();
            var t = road.Tonight; Pocket.drive = t == null || t.km == 0 ? "" : Say.T($"{road.Stop.city} to {t.city}, {t.km} km, about {t.Hours} h. Have ID in your bunk, not in the trailer.", $"{road.Stop.In(true)} - {t.In(true)}, {t.km} km, environ {t.Hours} h. Pièce d'identité dans la couchette, pas dans la remorque."); Pocket.count = Say.T($"day {road.Day} of {road.route.Count}", $"jour {road.Day} sur {road.route.Count}"); Pocket.guests.Clear();
            var n = road.Stop; Pocket.venue = n.venue.Contains("Maroquinerie") ? null : new List<(string, string)> { (Say.T("Room", "Salle"), Say.T($"{n.cap} standing", $"{n.cap} debout") + (Town.Of(n) != null ? ". " + Town.Of(n).room.In(F) : "")), ("Load-in", n.stairs ? Say.T("Stairs. All of it", "Par l'escalier. Tout") : n.far ? Say.T("Long push, bring gloves", "Longue poussée, prenez des gants") : Say.T("Straight in, street level", "De plain-pied, direct")), (Say.T("Showers", "Douches"), n.showers + Say.T(n.showers == 1 ? ", for all of us" : ", hurry anyway", n.showers == 1 ? ", pour tout le monde" : ", dépêchez-vous quand même")), (Say.T("Food", "Repas"), n.buyout || !n.catering ? Say.T("Buyout, cash after soundcheck", "Buyout, en liquide après la balance") : Say.T("Catering on site", "Catering sur place")), (Say.T("Laundry", "Lessive"), n.laundry ? Say.T("One machine, list on the door", "Une machine, liste sur la porte") : Say.T("No. Sorry", "Non. Désolée")) }; if (Town.Of(n) != null) Pocket.venue.Add((Say.T("Also", "Et aussi"), Town.Of(n).tip.In(F))); if (_ != null) { Pocket.found.RemoveWhere(x => !x.StartsWith("bus_")); Pocket.told.Clear(); }      /* a new town: nobody knows yet where anything is */
        }
        // Another language: everything already on the phone is told again in it.
        static bool spoke; static void Speak() { if (road == null || spoke == F) return; spoke = F; var kept = Pocket.guests.ToList(); Facts(null); Pocket.guests.AddRange(kept); Pocket.notices.RemoveAll(n => n.thread != null); foreach (var c in P.chains.Values) Mirror(c); Phone.It?.Redraw(); }
        static string Day(DateTime d, string c) => App.Cap(d.ToString("ddd d MMMM", new System.Globalization.CultureInfo(c)));
        static Thread Of(Chain c) { var t = Pocket.Get(c.id); t.name = c.name.In(F); t.group = c.group; if (c.group) t.about = c.id == "tm" ? Say.T("Everyone on the bus", "Tout le bus") : Say.T("The band", "Le groupe"); return t; }
        static void Mirror(Chain c) { var t = Of(c); t.all.Clear(); for (int i = 0; i < c.log.Count; i++) { var m = c.log[i]; t.all.Add(new Sms { from = From(c, m), text = m.text.In(F), t = m.t, mine = m.mine, read = m.mine || i < c.log.Count - c.unread }); if (!m.mine && i >= c.log.Count - c.unread) Phone.It?.Pinged(t, t.all[t.all.Count - 1]); } }
        static string From(Chain c, Msg m) => c.group && m.from != c.id ? c.id + ":" + m.from : c.id;
        static void Came(Chain c, Msg m) { Of(c); Ev.Message?.Invoke(new Sms { from = From(c, m), text = m.text.In(F), t = m.t }); }

        static string Fill(Duo d) { var m = new Moment { story = road.story, me = road.w.Player }; return road.story.Fill(m, d.In(F), F); }
        static List<(string, bool, Action)> Suggest(Thread t) { var l = new List<(string, bool, Action)>(); var a = P.Answers(t.id); for (int i = 0; i < a.Count; i++) { int n = i; bool call = a[i].text.en == "(call)"; string s = call ? Say.T("Call ", "Appeler ") + t.name : Fill(a[i].text); last[s] = t.id + "#" + n; l.Add((s, call, call ? () => { Phone.Lower(); P.Reply(t.id, n); } : (Action)null)); } return l; }
        // A written answer goes back as itself; anything else is weighed by its tone.
        static bool Answer(Thread t, string s) { if (!P.chains.ContainsKey(t.id)) { P.Of(t.id); } if (last.TryGetValue(s, out var k) && k.StartsWith(t.id + "#")) P.Reply(t.id, int.Parse(k.Substring(t.id.Length + 1))); else P.Write(t.id, Tone(s), s); last.Clear(); return true; }
        static Way Tone(string s) { s = s.ToLowerInvariant(); bool H(params string[] a) => a.Any(s.Contains); return H("sorry", "pardon", "désol", "love", "aime", "miss you", "manques") ? Way.Kind : H("fuck", "leave me", "lâche", "whatever", "m'en fous") ? Way.Rash : H("later", "plus tard", "busy", "can't", "peux pas") ? Way.Selfish : H("haha", "lol", "mdr") ? Way.Joke : s.Length > 45 ? Way.Honest : Way.Easy; }
        static bool Dial(string id) { if (id != "partner" || !road.story.Open("call")) return false; Phone.Lower(); return true; }
        static void Called(string id, int seconds, float went) { if (id == "partner" && seconds > 8) P.Talked(Math.Max(-.1f, Math.Min(.17f, went * .17f))); }
        // Read receipts and "writing", as far as the other side has got.
        static void Minute() { Pocket.balance = road.euros; foreach (var c in P.chains.Values) { var t = Of(c); var m = c.log.LastOrDefault(x => x.mine); if (m != null && m.seen && t.seen < m.t) t.seen = Math.Max(m.t, m.seenAt); t.typing = P.post.Any(p => p.chain == c.id && p.t - road.w.t <= 1); } }

        // ---- situations
        static Seen_ Line(Beat b) => new Seen_ { kind = b.kind, text = b.text.In(F), who = b.person, name = b.person != null ? (b.person.isPlayer ? Say.T("You", "Toi") : Words.Name(b.person)) : b.name };
        static void Opened(Moment m) { if (Phone.Up) Phone.Lower(); if (Talk.Open) Talk.End(); Happening.Play(m.beats.Select(Line).ToList(), m.choices.Select(c => road.story.Label(m, c).In(F)).ToList(), i => road.story.Choose(i), () => road.story.Leave()); }
        static void Closed(Moment m, Choice c) { var l = c != null ? road.story.After(m, c).Select(Line).ToList() : new List<Seen_>(); if (l.Count > 0) Happening.After(l); else Happening.Over(); }
        static void Seen(Duo d, Person who, string kind) => Hud.Notice(d.In(F));
    }
}
