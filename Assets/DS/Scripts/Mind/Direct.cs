using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using DS.Sim;

namespace DS.Brain
{
    // From the numbers of the simulation to words: a stage direction, a cast card, the facts a person can know. The engine has already decided; this only says it.
    public static class Direct
    {
        public static bool Busy(Person o) => o.act != null && Acts.All.TryGetValue(o.act, out var a) && a.work;
        public static bool Low(Person o) => o.mood < .35f;
        public static bool Close(Bond b) => b.known > .3f && b.Warm > .33f;
        public static bool Cold(Bond b) => b.Warm < -.05f || b.respect < -.18f || b.strain > .25f;

        // Will they say what they carry? Only to someone they trust, with nobody listening, when asked properly.
        public static bool Opens(World w, Person me, Person o, Intent i, Outcome x) =>
            x.landed && (i == Intent.HowAreYou || i == Intent.Confide) && !Busy(o) && !string.IsNullOrEmpty(o.home.note) && o.To(me.id).trust > (i == Intent.Confide ? .45f : .58f) && w.At(o.place).Count() <= 2 && (o.strainInside > .3f || Low(o));

        public static string Takes(World w, Person me, Person o, Intent i, Outcome x)
        {
            var b = o.To(me.id); bool busy = Busy(o), rough = Low(o), close = Close(b), cold = Cold(b); string s;
            switch (i)
            {
                case Intent.Greet: s = b.known < .08f ? "never spoke to them before, a short hello back, that's all" : cold ? "answers because they have to" : close ? "says hello with a tease, the way old friends do" : "a normal hello, no more"; break;
                case Intent.Introduce: s = x.landed ? "respects that they came over, gives their own first name and what they do here" : "they have met before; a bit hurt, lets it show with a dry remark"; break;
                case Intent.HowAreYou: s = Opens(w, me, o, i, x) ? "nobody else is listening: says what is under PRIVATE in half a sentence, then stops" : rough ? "not good, won't talk about it, was glad to be asked" : "fine, says so in a few words"; break;
                case Intent.OfferHelp: s = busy ? "glad, doesn't show it, gives one simple thing to do" : "nothing to do right now, likes that they asked"; break;
                case Intent.Thank: s = cold ? "surprised, a short answer" : "pleased, waves it away"; break;
                case Intent.Joke: s = x.landed ? "it's funny, throws one back" : busy ? "not now, doesn't laugh, keeps working" : "it falls flat, lets it hang"; break;
                case Intent.Compliment: s = cold ? "doesn't quite believe it" : "pleased, hides behind a technical detail or a joke"; break;
                case Intent.Ask: s = busy && rough ? "annoyed at being asked right now, answers in three words" : "gives a straight answer if it is under KNOWS or ANSWER, otherwise says they don't know"; break;
                case Intent.Confide: s = Opens(w, me, o, i, x) ? "listens, then gives something back: what is under PRIVATE, in half a sentence" : x.landed ? "stops what they are doing, listens, says very little, no advice" : "embarrassed, doesn't know them well enough for this, kind but short"; break;
                case Intent.Complain: s = x.landed ? "agrees, complains right along" : busy ? "thinks: try my job" : "lets them talk, isn't on their side"; break;
                case Intent.Snap: s = close ? "hurt, says so once, then goes quiet" : "offended, goes cold"; break;
                case Intent.Apologise: s = x.landed ? "the apology lands, stays cool about it, done" : b.strain > .05f ? "too early, still angry, says so" : "doesn't know what they're sorry for"; break;
                case Intent.Gossip: s = x.landed ? "enjoys it, adds nothing dangerous" : "doesn't like this, closes the subject"; break;
                case Intent.Invite: s = x.landed ? "says yes in a few words" : "says no, short, a real reason: work or tiredness"; break;
                case Intent.Bye: s = "a word or a nod"; break;
                case Intent.Ignore: s = "they were just met with silence; waits a second, then says one short thing or goes back to what they were doing"; break;
                default: s = "barely notices"; break;
            }
            if (busy && i != Intent.OfferHelp) s += "; no time, eyes on the work"; else if (o[Need.Sleep] > .7f) s += "; worn out"; if (o.body.drunk > .45f) s += "; has been drinking, looser than usual"; if (b.strain > .3f && i != Intent.Apologise && i != Intent.Snap) s += "; still sore about earlier"; return s;
        }

        // ---- Tags for the written lines: everything that may make a line right or wrong here.
        public static HashSet<string> Tags(World w, Person me, Person o, Intent i, Outcome x, string topic)
        {
            var b = o.To(me.id); var t = new HashSet<string> { x.landed ? "yes" : "no", "@" + o.id, o.role.ToString().ToLowerInvariant(), o.party.ToString().ToLowerInvariant(), Hour(w), Busy(o) ? "busy" : "free", "act:" + o.act };
            void If(bool c, string s) { if (c) t.Add(s); }
            If(Low(o), "low"); If(o.mood > .62f && !Cold(b), "good"); If(b.known < .08f, "new"); If(Cold(b), "cold"); If(b.strain > .25f, "sore"); If(Close(b) && !Cold(b), "close"); If(o[Need.Sleep] > .6f, "tired"); If(o[Need.Food] > .68f, "hungry"); If(o.body.drunk > .4f, "drunk"); If(o.body.rush > .35f, "rush");
            If(Opens(w, me, o, i, x), "opens"); If(topic != null, "?" + topic); If(o.party == Party.Home, "far"); If(!Say.french && !o.speaks.Contains("en"), "foreign"); If(o.party == me.party && o.band == me.band, "mate"); If(w.places[o.place]?.zone == "bus", "bus"); If(o.place == "street" || o.place == "court" || o.place == "corner", "outside"); If(o.place == me.place && w.At(o.place).Count() <= 2, "alone"); If(!me.last.ContainsKey("load") && w.Minute > 625 && w.Minute < 830, "missed"); If(b.days > 0 && b.met != null && b.known > .1f && !o.onTour, "again"); return t;
        }
        public static string Hour(World w) { int m = w.Minute; return m < 690 ? "morning" : m < 870 ? "midday" : m < 1110 ? "afternoon" : m < 1275 ? "evening" : m < 1360 ? "show" : m < 1515 ? "after" : "night"; }

        // ---- What someone can know, when asked.
        static readonly (string topic, Regex says)[] Topics = {
            ("toilet", R(@"toilet|bathroom|\bloo\b|restroom|\bwc\b|\bpee\b|chiotte|toilette|pisser|vécés")), ("shower", R(@"shower|towel|douche|serviette")), ("coffee", R(@"coffee|café|cafe\b|espresso")), ("food", R(@"\beat|food|catering|lunch|dinner|breakfast|hungry|manger|bouffe|bouffer|déjeuner|dîner|catering|faim")),
            ("city", R(@"what (city|town)|where are we|which city|on est où|quelle ville|c'est où ici")), ("wifi", R(@"wi-?fi|internet|réseau")), ("bus", R(@"bus call|\bbus\b|leave tonight|départ|on part")), ("guest", R(@"guest ?list|invit(é|e)s?\b|laisser entrer|put .* on the list")), ("long", R(@"(worked|been|work) here (long|a while)|how long have you|longtemps que tu")), ("what", R(@"^(what is it|what'?s that|c'est quoi)\s*\?*$")), ("give", R(@"can i (have|steal|borrow|take|get|nick|grab) |(got|have) a spare|lend me|je peux (te )?(piquer|prendre|avoir|emprunter|voler)|tu (me|m'en) (prêtes|files|passes|donnes)|t'(as|aurais) pas un")), ("help", R(@"anything (i can|to) do|je peux faire|besoin de moi")),
            ("sold", R(@"sold|tickets|how many people|combien de (monde|personnes)|complet|billets|jauge")), ("time", R(@"what time|when('s| is| do| are)|schedule|the plan\b|programme|soundcheck|sound check|doors|on stage|quelle heure|à quelle heure|c'est quand|quand est|balance|planning|ouverture|on joue")) };
        static Regex R(string s) => new Regex(s, RegexOptions.IgnoreCase | RegexOptions.Compiled);
        static readonly Regex Where = R(@"\bwhere|\boù\b|\bou est\b|seen\b|\bvu\b");

        public static string Topic(World w, string words, out Person about)
        {
            about = null; if (string.IsNullOrEmpty(words)) return null;
            if (Where.IsMatch(words)) foreach (var p in w.people.Values) if (Regex.IsMatch(words, @"\b" + Regex.Escape(p.Short) + @"\b", RegexOptions.IgnoreCase)) { about = p; return "person"; }
            foreach (var t in Topics) if (t.says.IsMatch(words)) return t.topic; return null;
        }

        // The true answer in plain English, for the model.
        public static string Answer(World w, Person me, Person o, string topic, Person about)
        {
            var d = w.sheet; bool bus = w.places[me.place]?.zone == "bus"; Item Get(string id) => d?.Get(id); string At(string id) => Get(id) is Item i ? M.Clock(i.Start) : "?"; var next = d?.items.Where(i => i.title != "" && i.Start > w.Minute && i.Wants(me)).OrderBy(i => i.Start).FirstOrDefault();
            switch (topic)
            {
                case "toilet": return bus ? "The one on the bus is for number one only. The real one is in the venue: through the gate, courtyard, by the stairs." : "Backstage, off the corridor, there is only one. The public ones are upstairs by the restaurant.";
                case "shower": return "One shower for everybody, backstage, off the corridor.";
                case "coffee": return "At the upstairs bar in the venue. There is also a bakery up the street.";
                case "food": return "Restaurant upstairs. Lunch from " + At("lunch") + ", dinner from " + At("dinner") + ".";
                case "city": return w.show.city + ". " + w.show.venue + ".";
                case "wifi": return string.IsNullOrEmpty(d?.wifi) ? "The code is on the door of the production office." : "The code is " + d.wifi + ", on the door of the office.";
                case "bus": return "Bus call is " + M.Clock(d?.busCall ?? 0) + ". " + (d?.drive ?? "");
                case "guest": return "Guest list goes through " + (w.people.TryGetValue("nadia", out var n) ? n.Short : "the tour manager") + ", before doors at " + At("doors") + ".";
                case "sold": return w.show.sold + " sold out of " + w.show.capacity + ".";
                case "person": return about == null ? null : about.id == o.id ? "That is them." : !about.here ? about.Short + " is not here." : about.heading != null ? about.Short + " just left for: " + Place(w, about.heading, false) + "." : about.Short + " is " + Place(w, about.place, false) + ".";
                case "give": return o.role == Role.Merch ? "Nothing is free. Staff price, and she must be told every time something is taken." : "Not theirs to give. Says no, or who to ask: Nadia.";
                case "long": return "Answer from PERSON only. No number of years unless it is written there.";
                case "time": return next != null ? "Next for them: " + next.title + " at " + M.Clock(next.Start) + "." : "Nothing left on the sheet except bus call at " + M.Clock(d?.busCall ?? 0) + ".";
                default: return null;
            }
        }

        // Places with their little words, so that they can stand in a sentence.
        static readonly Dictionary<string, (string en, string fr)> Names = new Dictionary<string, (string, string)> {
            ["bus_bunks"] = ("in the bunks", "dans les bunks"), ["bus_rear"] = ("in the back lounge", "dans le salon du fond"), ["bus_front"] = ("in the downstairs lounge", "en bas dans le bus"), ["bus_galley"] = ("in the bus kitchen", "à la kitchenette du bus"), ["bus_wc"] = ("in the bus toilet", "aux chiottes du bus"), ["bus_cab"] = ("up front in the driver's seat", "devant, au volant"),
            ["street"] = ("out by the bus", "dehors, vers le bus"), ["queue"] = ("out at the queue", "dehors, vers la file"), ["corner"] = ("up on rue de Ménilmontant", "rue de Ménilmontant"), ["bakery"] = ("at the bakery", "à la boulangerie"), ["court"] = ("in the courtyard", "dans la cour"), ["door"] = ("at the front door", "à l'entrée"), ["box"] = ("at the box office", "à la billetterie"),
            ["resto"] = ("up in the restaurant", "en haut au resto"), ["bar"] = ("at the upstairs bar", "au bar en haut"), ["kitchen"] = ("in the kitchen", "en cuisine"), ["wc_public"] = ("in the toilets upstairs", "aux toilettes en haut"), ["stairs"] = ("on the stairs", "dans l'escalier"), ["tiers"] = ("in the hall, on the steps", "dans la salle, sur les gradins"), ["pit"] = ("in the pit", "dans la fosse"), ["foh"] = ("at front of house", "à la régie"), ["merch"] = ("at the merch table", "au merch"), ["hallbar"] = ("at the hall bar", "au bar de la salle"),
            ["stage"] = ("on stage", "sur le plateau"), ["wings"] = ("side of stage", "sur le côté du plateau"), ["mons"] = ("at monitors", "aux retours"), ["corridor"] = ("in the corridor", "dans le couloir"), ["dressing"] = ("in the dressing room", "en loge"), ["dressing2"] = ("in the support dressing room", "dans la loge des supports"), ["shower"] = ("in the shower", "sous la douche"), ["wc_back"] = ("in the backstage toilet", "aux chiottes backstage"), ["office"] = ("in the production office", "au bureau de prod") };
        public static string Place(World w, string id, bool fr) => id != null && w.places?[id]?.at is string at ? (fr ? w.places[id].atFr : at) : id != null && Names.TryGetValue(id, out var n) ? (fr ? n.fr : n.en) : fr ? "quelque part" : (w.places[id]?.name ?? "somewhere");

        static readonly Dictionary<string, string> Titles = new Dictionary<string, string> { ["Load-in"] = "le load-in", ["Lunch"] = "le déjeuner", ["Line check"] = "le line check", ["Soundcheck"] = "la balance", ["Label visit"] = "le rendez-vous avec le label", ["Support soundcheck"] = "la balance des supports", ["Opener soundcheck"] = "la balance de la première partie", ["Interview"] = "l'interview", ["Dinner"] = "le dîner", ["Doors"] = "l'ouverture des portes", ["Changeover"] = "le changement de plateau", ["Curfew"] = "le couvre-feu", ["Load-out"] = "le load-out", ["Settlement"] = "le règlement", ["Bus call"] = "le départ du bus", ["Drive"] = "la route", ["Build and focus"] = "le montage" };
        public static string Title(string t, bool fr) => fr ? (Titles.TryGetValue(t, out var f) ? f : t) : t == "Soundcheck" || t == "Bus call" || t == "Load-in" || t == "Load-out" || t == "Lunch" || t == "Dinner" || t == "Doors" ? t.ToLowerInvariant() : t;

        // ---- The cast card.
        static readonly Dictionary<Role, string> Jobs = new Dictionary<Role, string> { [Role.Vocals] = "singer", [Role.LeadGuitar] = "lead guitarist", [Role.RhythmGuitar] = "rhythm guitarist", [Role.Bass] = "bass player", [Role.Drums] = "drummer", [Role.TourManager] = "tour manager", [Role.FrontOfHouse] = "front-of-house sound engineer", [Role.Monitors] = "monitor engineer", [Role.Lights] = "lighting designer", [Role.Backline] = "backline tech", [Role.StageManager] = "stage manager", [Role.Merch] = "merch seller", [Role.Driver] = "bus driver", [Role.SupportMusician] = "musician in the support band", [Role.LocalMusician] = "musician in the local opening band", [Role.HouseManager] = "manager of the venue", [Role.PromoterRep] = "promoter's rep", [Role.HouseSound] = "house sound engineer", [Role.HouseLight] = "house lighting tech", [Role.Stagehand] = "stagehand", [Role.Runner] = "runner", [Role.Cook] = "cook", [Role.Bar] = "bartender", [Role.Door] = "security at the door", [Role.BoxOffice] = "box office", [Role.Photographer] = "photographer", [Role.Partner] = "the player's partner", [Role.Parent] = "the player's parent", [Role.Friend] = "an old friend of the player", [Role.Manager] = "the band's manager" };
        public static string Job(Person p) => Jobs.TryGetValue(p.role, out var s) ? s : "guest";
        static string Sex(Person p) => p.look.woman ? "a woman" : "a man";
        static string Mood(Person p) => p.mood < .22f ? "very low, hides it" : p.mood < .35f ? "low" : p.mood < .5f ? "flat" : p.mood < .68f ? "all right" : "good";

        static readonly Dictionary<string, string> Sees = new Dictionary<string, string> { ["annoyed"] = "is annoyed with them right now", ["stranger"] = "doesn't know them, never talked", ["can't stand you"] = "can't stand them", ["unimpressed"] = "thinks they don't pull their weight", ["wary"] = "is wary of them", ["family"] = "they are family by now", ["friend"] = "a friend", ["friendly"] = "likes them", ["colleague"] = "a colleague, fine", ["polite"] = "barely knows them, polite" };

        public static string Card(World w, Person me, Person o, bool fr, string privateLine)
        {
            var s = new StringBuilder(); var b = o.To(me.id); 
            s.Append("PERSON\n").Append(o.name).Append(string.IsNullOrEmpty(o.nick) ? "" : " (called " + o.nick + ")").Append(", ").Append(o.age).Append(", ").Append(Sex(o)).Append(", ").Append(Job(o)).Append(o.band != null && o.band != "" ? " of " + o.band : "").Append(", from ").Append(o.from).Append(". ").Append(o.manner).Append('\n');
            if (!o.speaks.Contains(fr ? "fr" : "en")) s.Append(fr ? "Their French is rough and quick, with English words thrown in (mate, cheers, fuck's sake).\n" : "Speaks almost no English: very few simple words, some French in between.\n");
            if (o.party == Party.Home || o.place == null) s.Append("\nRIGHT NOW\n").Append(w.Clock).Append(". At home in ").Append(o.home.city ?? o.from).Append(", on the phone with ").Append(me.Short).Append(", who is on tour in ").Append(w.show.city).Append(". Mood: ").Append(Mood(o)).Append('.');
            else {
            s.Append("\nRIGHT NOW\n").Append(w.Clock).Append(". ").Append(Cap(Place(w, o.place, false))).Append(", ").Append(w.show.venue).Append(", ").Append(w.show.city).Append(". ").Append(o.Short).Append(' ').Append(Acts.All.TryGetValue(o.act ?? "", out var a) ? a.says : "is standing around").Append(". Mood: ").Append(Mood(o)).Append('.');
            if (o[Need.Sleep] > .85f) s.Append(" Can hardly stand."); else if (o[Need.Sleep] > .62f) s.Append(" Slept badly."); if (o[Need.Food] > .7f) s.Append(" Hungry."); if (o.body.drunk > .7f) s.Append(" Drunk."); else if (o.body.drunk > .35f) s.Append(" Has been drinking."); if (o.body.rush > .4f) s.Append(" Still high from the show."); if (o.body.health < .6f) s.Append(" Ill."); if (o.role == Role.Vocals && o.body.voice < .6f) s.Append(" Voice nearly gone, saves words."); if (Busy(o)) s.Append(" Busy.");
            var others = w.At(o.place).Where(p => p != o && p != me).Take(5).Select(p => p.Short).ToList(); s.Append(others.Count > 0 ? " Also here: " + string.Join(", ", others) + "." : " Nobody else here."); }
            s.Append("\nPRIVATE: ").Append(privateLine ?? Hint(o)).Append('\n');
            s.Append("\nTHE PLAYER\n").Append(me.Short).Append(", ").Append(Sex(me)).Append(", ").Append(Job(me)).Append(Craft.Plays(me) ? " of " + me.band + (o.band == me.band && o.party == Party.Band ? ", same band" : ", tonight's headliner") : " on this tour: " + Craft.Trade(me.role) + ". NOT a musician, works in the crew").Append(". ").Append(o.Short).Append(": ").Append(Sees.TryGetValue(Social.Word(b), out var see) ? see : "a colleague").Append('.');
            if (!b.introduced && o.party != Party.Home) s.Append(" Doesn't know their name, must not use it."); if (b.known > .1f && !o.onTour && b.met != null) s.Append(" They met before: ").Append(b.met).Append('.'); if (Craft.Plays(me) && Busy(me) == false && !me.last.ContainsKey("load") && w.Minute > 625 && w.Minute < 830 && (o.party == Party.Crew || o.party == Party.House)) s.Append(" The band slept through load-in this morning.");
            s.Append("\n\nKNOWS\n").Append(Known(w, me, o)).Append("\nREMEMBERS\n"); var mem = Recall(w, o, me).ToList(); if (mem.Count == 0) s.Append("- nothing about them\n"); foreach (var m in mem) s.Append("- ").Append(When(w, m)).Append(m.what).Append(m.n > 2 ? " (again and again)" : "").Append('\n'); return s.ToString();
        }
        static string Cap(string s) => char.ToUpperInvariant(s[0]) + s.Substring(1);
        // What they carry shows, but the model is never told what it is until they trust the player: it cannot leak what it was not given.
        static string Hint(Person o) => o.strainInside > .6f ? "carries something heavy, talks to nobody about it, shorter than usual" : o.home.partner != null && o.home.partnerMood < .4f ? "things are tense at home, won't say so" : o.strainInside > .4f ? "has something on their mind, won't say what" : "nothing special";

        static string Known(World w, Person me, Person o)
        {
            var s = new StringBuilder(); var d = w.sheet; if (d == null) return "- nothing much\n"; int m = w.Minute;
            var now = d.items.LastOrDefault(i => m >= i.Start && m < i.End && i.title != ""); if (now != null) s.Append("- Going on now: ").Append(now.title).Append(", until ").Append(M.Clock(now.End)).Append('\n');
            foreach (var i in d.items.Where(i => i.title != "" && i.Start > m).OrderBy(i => i.Start).Take(4)) s.Append("- ").Append(i.title).Append(": ").Append(M.Clock(i.Start)).Append(i.late > 4 ? " (running late)" : "").Append('\n');
            s.Append("- Bus leaves at ").Append(M.Clock(d.busCall)).Append(".\n"); return s.ToString();
        }

        // Tagged by the engine, so no clever search is needed: strong, about this person, from this place.
        public static IEnumerable<Memo> Recall(World w, Person o, Person me)
        {
            var got = new List<Memo>(); foreach (var m in o.memory.Where(m => m.kind != "thought" && m.kind != "plan" && (m.who == me.id || m.weight > .3f)).OrderByDescending(m => Social.Keep(w, m) + (m.who == me.id ? .5f : 0) + (m.place != null && m.place == o.place ? .15f : 0) + (m.keep ? .15f : 0)))
            { if (got.Count == 4) break; if (got.Any(g => g.what == m.what || (m.kind != null && g.kind == m.kind && g.who == m.who))) continue; got.Add(m); }
            return got.OrderBy(m => m.t);
        }
        static string When(World w, Memo m) { int d = w.Day - (m.t - 300) / 1440; string s = d <= 0 ? "Today: " : d == 1 ? "Yesterday: " : d < 8 ? "Some days ago: " : d < 60 ? "Weeks ago: " : "A long time ago: "; return m.told ? s + "heard that " : s; }

        // How it looks from outside.
        public static string Face(Person o, Intent i, Outcome x)
        {
            if (i == Intent.Snap || (i == Intent.Apologise && !x.landed && o.mood < .5f)) return "annoyed"; if (i == Intent.Joke && x.landed) return "laugh"; if (Low(o)) return o[Need.Sleep] > .6f ? "tired" : "sad"; if (i == Intent.Confide || i == Intent.Invite) return "neutral"; if (i == Intent.Apologise && !x.landed && o.To(Tour.me?.id ?? "").strain < .05f) return "surprised"; if (!x.landed) return "annoyed";
            if (i == Intent.Thank || i == Intent.Compliment || i == Intent.OfferHelp || i == Intent.Introduce) return "smile"; if (Busy(o)) return "focus"; return o[Need.Sleep] > .7f ? "tired" : o.mood > .65f ? "smile" : "neutral";
        }
    }
}
