using System;
using System.Collections.Generic;
using System.Linq;
using DS.Brain;
using DS.Sim;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;

namespace DS
{
    // The people's words. The simulation has the facts and decides what a sentence was worth (Social.Do, called here, once per turn);
    // a local model says it in that person's voice; when there is none, or it is late, a written line does.
    // No Unity in here: Host drives it in the game, MindTest in the editor.
    public sealed class Living : IMind
    {
        public const float Patience = 2.5f;                                     // seconds without a first line before a written one is used
        public bool on = true, always; public string model;       // always: the model says every line, whatever its size
        // A small model is good at answering what somebody types. For picked answers and talk between others the written lines are better, so a big one is needed there.
        bool Strong => always || model != null && (model.Contains("26b") || model.Contains("27b") || model.Contains("31b"));
        // The middle size (12B) talks well in both languages and thinks well at night. Talk between two others and phone messages it does badly: those stay written.
        bool Fluent => Strong || model != null && model.Contains("12b");
        double Wait => Strong ? Patience : Fluent ? 6 : Patience;
        public string wanted = "auto"; public string state = "asleep";
        public readonly MainThread main = new MainThread(); readonly Ollama net; readonly MindQueue queue; readonly Dictionary<string, Bank> lines = new Dictionary<string, Bank>(), scenes = new Dictionary<string, Bank>(); readonly Random rng = new Random(3);
        readonly Dictionary<string, List<string>> lately = new Dictionary<string, List<string>>(); readonly List<(double at, Action what)> later = new List<(double, Action)>(); double now, nextLook, nextScene; bool looking; int turn;
        public static Action<Person, string> Written;                           // a line is final: voices can start on it before it is shown
        public string log = "";                                                 // the last thing that happened, for tests

        // What the current talk looks like to the model.
        sealed class Session { public Person who; public string card; public readonly List<string> turns = new List<string>(); public int count, quiet; public bool worried, typed, opened; }
        static readonly System.Text.RegularExpressions.Regex Prelude = new System.Text.RegularExpressions.Regex(@"(can|could) i tell you|got a (minute|second)|te dire un truc|te parler|deux minutes", System.Text.RegularExpressions.RegexOptions.IgnoreCase);
        Session talk;

        public Living(Func<string, string> file, string url)
        {
            net = new Ollama(url); queue = new MindQueue(net, main); foreach (var l in new[] { "en", "fr" }) { lines[l] = new Bank(file("lines_" + l)); scenes[l] = new Bank(file("scenes_" + l), true); }
            Heard.Load(file("risk")); Guard.never = (file("never") ?? "").Split('\n').Select(s => s.Trim().ToLowerInvariant()).Where(s => s != "" && !s.StartsWith("//")).ToArray();
        }
        public Bank Lines(string lang) => lines[lang]; public Bank Scenes(string lang) => scenes[lang];

        static World W => Tour.world; static bool Fr => Say.french; static string Lang => Say.french ? "fr" : "en";
        public bool Awake => on && model != null && queue.Up(now);
        public void Tick(double t) { now = t; main.Drain(1); Look(); queue.Tick(t); for (int i = later.Count - 1; i >= 0; i--) if (t >= later[i].at) { var a = later[i].what; later.RemoveAt(i); a(); } }
        void After(double s, Action a) => later.Add((now + s, a));
        public void Dispose() => net.Dispose();
        // Leaves the memory to others when the game closes.
        public void Sleep() { if (net.Own) { Engine.Stop(); return; } if (model != null) _ = net.Chat("{\"model\":" + JsonConvert.ToString(model) + ",\"messages\":[],\"keep_alive\":0}", null, 500, 500, default); }

        // ---- Finding a model. Looks again every minute, so it can be installed or started while the game runs.
        static readonly string[] Best = { "gemma4:26b-a4b-it-qat", "day-sheet-12b:latest", "gemma4:12b-it-qat", "gemma4:latest", "gemma4" };
        // Our own server first, when its model is on this Mac; it needs some seconds to read it from the disk. After that, or without it, whatever Ollama has.
        double since = -1, ask; bool asking;
        bool Waking()
        {
            if (Engine.url == null || net.Own) return false; if (since < 0) { since = now; state = "waking our own"; } if (now - since > 120) { Engine.Stop(); return false; } if (asking || now < ask) return true; asking = true; ask = now + .7;
            Ollama.Ready(Engine.url).ContinueWith(x => main.Post(() => { asking = false; if (!x.Result || Engine.url == null) return; net.Use(Engine.url, Engine.key); model = "day-sheet-12b"; state = model + " (own)"; queue.Add(new Ask { lane = Lane.Overheard, key = "wake", firstMs = 30000, totalMs = 30000, body = () => Prompts.Labelled(model, "."), done = r => { } }, now); })); return true;
        }
        void Look()
        {
            if (on && model == null && Waking()) return;
            if (!on || model != null || looking || now < nextLook) return; looking = true; nextLook = now + 60;
            net.Models().ContinueWith(x => main.Post(() =>
            {
                var have = x.IsFaulted ? null : x.Result; if (have == null) { looking = false; state = "no server"; return; } var m = wanted != "auto" ? have.FirstOrDefault(h => h == wanted || h == wanted + ":latest") : Best.Select(b => have.FirstOrDefault(h => h == b)).FirstOrDefault(h => h != null);
                if (m == null) { looking = false; state = "no model"; return; } state = "waking " + m;
                queue.Add(new Ask { lane = Lane.Now, key = "wake", firstMs = 90000, totalMs = 90000, body = () => Prompts.Warm(m), done = r => { looking = false; if (r.end == End.Ok || r.end == End.Broken && r.outTokens > 0) { model = m; state = m; } else state = "did not wake: " + r.why; } }, now);
            }));
        }

        // ---- The player walks up to somebody. While they read what they could say, the model reads who it is about to be.
        Person met; string metCard; double metAt = -999;
        public void Ready(Person who, Person me)
        {
            if (!Awake || !net.Own || who == null || who.isPlayer || W == null) return; bool fr = Fr; met = who; metAt = now; metCard = Direct.Card(W, me, who, fr, null); var card = metCard;
            queue.Add(new Ask { lane = Lane.Overheard, key = "ready", still = () => (talk == null || talk.who != who || talk.count == 0) && now - metAt < 60, firstMs = 9000, totalMs = 9000, body = () => Prompts.Meet(model, fr, card, me.Short), done = r => log = $"read {who.Short} in {r.totalMs} ms" }, now);
        }

        // ---- The player says something to somebody.
        public void Talk(Person who, Person to, IReadOnlyList<string> said, string words, Intent? intent, Action<string> partial, Action<Reply> done)
        {
            if (who.isPlayer) (who, to) = (to, who); int my = ++turn; words = (words ?? "").Trim(); if (words.Length > 240) words = words.Substring(0, 240);
            if (talk == null || talk.who != who || said == null || said.Count == 0) talk = new Session { who = who, card = met == who && now - metAt < 240 ? metCard : null };
            if (intent != null) { Say_(my, who, to, words, intent.Value, partial, done); return; }
            // Free text. First: does the person at the keyboard mean something else?
            talk.typed = true; if (Heard.Meta(words)) { Odd(my, who, to, words, done); return; }
            var risk = Heard.Danger(words); if (risk == Risk.Real) { Safety(done); return; }
            if (!Awake) { if (risk == Risk.Unclear) Check(who, to, done); else { var g = Heard.Guess(words, out bool sure); Say_(my, who, to, words, g, partial, done, !sure); } return; }
            queue.Add(new Ask { lane = Lane.Now, key = "label", firstMs = 3500, totalMs = 5000, body = () => Prompts.Labelled(model, words), done = r =>
            {
                if (my != turn) return; string label = (string)r.json?["risk"]; if (Heard.Everyday(words) && risk == Risk.None) label = label == "risk" ? "unclear" : "none"; if (label == "risk") { Safety(done); return; } if (label == "unclear" || risk == Risk.Unclear) { Check(who, to, done); return; }
                Say_(my, who, to, words, r.json != null && Enum.TryParse((string)r.json["intent"], out Intent i) ? i : Heard.Guess(words, out _), partial, done);
            } }, now);
        }

        // Talking to the machine instead of the person: they only think you need sleep.
        void Odd(int my, Person who, Person me, string words, Action<Reply> done)
        {
            var tags = Direct.Tags(W, me, who, Intent.Joke, new Outcome(), null); var s = Line("Meta", who, me, tags) ?? "…"; log = "written (meta)"; After(.8, () => { if (my != turn) return; Keep(who, s); Written?.Invoke(who, s); done(new Reply { text = s, face = "surprised", heard = Intent.Joke }); });
        }

        // Nothing changes between the two of them, nobody comments on it later, nothing is written down.
        void Safety(Action<Reply> done) { talk = null; Safe.Raise(); done(new Reply { text = "", ends = true, heard = Intent.Confide }); }
        // It could be read both ways: a person would ask. A written line, no score.
        void Check(Person who, Person to, Action<Reply> done)
        {
            var o = new Outcome { landed = true }; var s = Line("Check", who, to, Direct.Tags(W, to, who, Intent.Confide, o, null)) ?? (Fr ? "Attends. Tu parles de la tournée, là, ou de toi ?" : "Hang on. You mean the tour, or you?");
            if (talk != null) { if (talk.worried) { Safety(done); return; } talk.worried = true; } int my = turn; After(.9, () => { if (my != turn) return; Written?.Invoke(who, s); done(new Reply { text = s, face = "neutral", heard = Intent.Confide }); });
        }

        void Say_(int my, Person who, Person me, string words, Intent i, Action<string> partial, Action<Reply> done, bool vague = false)
        {
            var w = W; bool fr = Fr; var bond = who.To(me.id); bool fresh = bond.known < .08f, busy = Direct.Busy(who), named = bond.introduced; Person about = null; var topic = i == Intent.Ask ? Direct.Topic(w, words, out about) : i == Intent.Confide && Prelude.IsMatch(words) ? "prelude" : null;
            bool quiet = i == Intent.Ignore; if (quiet) { words = "..."; talk.quiet++; }
            var x = quiet ? new Outcome { landed = true } : Social.Do(w, me, who, i);                // saying nothing in the middle of a talk is not the same as walking past
            var tags = Direct.Tags(w, me, who, i, x, topic); if (fresh) tags.Add("new"); if (named) tags.Add("knows"); bool foreign = tags.Contains("foreign"); if (talk.opened) tags.Remove("opens"); else if (tags.Contains("opens")) talk.opened = true;
            talk.count++; bool tires = busy && talk.count >= 4 || !Direct.Close(bond) && talk.count >= 7 || i == Intent.Bye || i == Intent.Snap && talk.count > 1 || talk.quiet > 1;
            var reply = new Reply { heard = i, face = Direct.Face(who, i, x), ends = tires }; Offers(reply, who, i, x);

            void Finish(string text, bool ends)
            {
                if (my != turn) return; reply.text = text; reply.ends |= ends; if (text != "…") { Keep(who, text); Written?.Invoke(who, text); } done(reply);
            }
            // Working people who don't know you do not always look up.
            if (busy && bond.known < .15f && (i == Intent.Greet || i == Intent.Joke || i == Intent.Bye) && rng.NextDouble() < .2) { log = "silence"; Remember(words, me, "…"); reply.face = "focus"; After(.7, () => Finish("…", false)); return; }
            string Bank() => (topic != null ? null : vague ? Line("Any", who, me, tags, about) : talk.typed && i == Intent.Ask ? Line("Opinion", who, me, tags, about) : null) ?? Line(i.ToString(), who, me, tags, about) ?? Line("Any", who, me, tags, about) ?? "…";
            if (!Awake || quiet || !Fluent && (!talk.typed || foreign || topic != null) || Fluent && !Strong && !talk.typed && !Personal(who, me, i) || (tags.Contains("opens") && who.strainInside > .7f)) { var s = Bank(); log = "written"; Remember(words, me, s); if (s != "…") Written?.Invoke(who, s); After(Pause(who, i), () => Finish(s, false)); return; }

            var takes = Direct.Takes(w, me, who, i, x); if (topic == "prelude") takes = x.landed ? "stops, ready to listen, tells them to go on" : "surprised, a bit careful, but lets them"; var fact = topic != null && topic != "prelude" ? Direct.Answer(w, me, who, topic, about) : null; if (fact != null) takes += ". ANSWER: " + fact; bool opens = tags.Contains("opens"); if (talk.opened && !opens && (i == Intent.Confide || i == Intent.HowAreYou)) takes = "has said what there was to say, glad it's out, doesn't add to it";
            if (talk.card == null) talk.card = Direct.Card(w, me, who, fr, null); if (opens) takes += ". PRIVATE is now: " + who.home.note; var shown = new List<string>(); bool over = false; string facts = talk.card + takes + words, first = null; bool loose = !who.speaks.Contains(fr ? "fr" : "en"); double asked = now; var session = talk;
            void Chosen()                                                       // French from a small model is not good enough to be heard; its ear is
            {
                bool asks = i == Intent.Ask; var ls = lines["fr"].Some(asks ? "Opinion" : i.ToString(), tags, who.id, w.t, 8); ls.AddRange(lines["fr"].Some("Any", tags, who.id, w.t, 2)); var slots = Slots(who, me, about); var full = ls.Select(l => (raw: l, text: DS.Brain.Bank.Fill(l, me.look.woman, who.look.woman, false, slots))).Where(l => l.text != null && !Lately(who).Contains(l.text) && Present(l.text, who, "") && Timely(l.text)).ToList(); if (full.Count < 3) { Free(); return; }
                queue.Add(new Ask { lane = Lane.Now, key = "turn", firstMs = 3000, totalMs = 4000, body = () => Prompts.Choose(model, who.Short + ", " + Direct.Job(who) + ". " + who.manner, takes, words, full.Select(f => f.text).ToList()), done = r =>
                {
                    if (over) return; int n = r.json != null && int.TryParse((string)r.json["n"], out int k) ? k : -1; if (n < 1 || n > full.Count) { log = "none fits"; if (n == 0) Free(); else Written_("no choice"); return; }
                    over = true; lines["fr"].Spent(full[n - 1].raw, who.id, w.t); log = $"chose {n} of {full.Count} in {r.totalMs} ms"; if (session == talk) Remember(words, me, full[n - 1].text); Finish(full[n - 1].text, false);
                } }, now);
            }
            void Written_(string why) { if (over) return; over = true; queue.Drop("turn"); var s = Bank(); log = "written (" + why + ")"; if (session == talk) Remember(words, me, s); Finish(s, false); }
            After(fr && !Fluent ? 4 : Wait, () => { if (my == turn && shown.Count == 0) Written_("late"); });
            if (fr && !Fluent) { Chosen(); return; } Free(); void Free() =>
            queue.Add(new Ask { lane = Lane.Now, key = "turn", firstMs = Fluent && !Strong ? 9000 : 6000, totalMs = Fluent && !Strong ? 14000 : 9000, body = () => Prompts.Talk(model, fr, session.card, session.turns, me.Short, words, takes),
                onLine = s => { if (over || shown.Count >= 2 && !tags.Contains("close")) return; s = Guard.Line(s, fr ? "fr" : "en", facts, Lately(who), loose); if (s == null || shown.Contains(s)) return; if (first == null) { first = s; log = $"first line {(now - asked) * 1000:0} ms"; } shown.Add(s); partial?.Invoke(string.Join(" ", shown)); },
                done = r =>
                {
                    if (over) return; if (shown.Count == 0) { Written_(r.end == End.Ok ? "filtered: " + r.text : r.end + " " + r.why); return; } over = true; var text = string.Join(" ", shown); var body = (string)r.json?["body"];
                    if (session == talk) { session.turns.Add(me.Short + ": \"" + words + "\""); session.turns.Add(new JObject { ["say"] = new JArray(shown), ["body"] = body ?? "none", ["end"] = false }.ToString(Formatting.None)); Trim(session); }
                    if (body == "half_smile" && reply.face == "neutral") reply.face = "smile"; log += $", whole {r.totalMs} ms, {r.cachedTokens}/{r.promptTokens} cached"; Finish(text, (bool?)r.json?["end"] == true && session.count > 1 && i != Intent.HowAreYou);
                } }, now);
        }

        // A picked answer goes to the model when there is something between the two of them; otherwise a written line is quicker and just as good.
        static bool Personal(Person who, Person me, Intent i) => i == Intent.Confide || i == Intent.HowAreYou || i == Intent.Apologise || i == Intent.Ask && who.To(me.id).known > .1f || who.memory.Any(m => m.who == me.id && m.weight > .25f && W.t - m.t < 2880);

        void Remember(string words, Person me, string s) { if (talk == null) return; talk.turns.Add(me.Short + ": \"" + words + "\""); talk.turns.Add(new JObject { ["say"] = s == "…" ? new JArray() : new JArray(s), ["body"] = "none", ["end"] = false }.ToString(Formatting.None)); if (talk.card == null) talk.card = Direct.Card(W, me, talk.who, Fr, null); Trim(talk); }
        static void Trim(Session s) { while (s.turns.Count > 12) s.turns.RemoveRange(0, 2); }

        // Tired and sad people need a moment. It is also what makes them people.
        double Pause(Person p, Intent i) => .35 + rng.NextDouble() * .35 + (Direct.Low(p) ? .45 : 0) + (i == Intent.HowAreYou && Direct.Low(p) ? .5 : 0) + (i == Intent.Confide ? .5 : 0) + (p.body.drunk > .5f ? .2 : 0);

        static void Offers(Reply r, Person o, Intent i, Outcome x)
        {
            if (!x.landed) return; if (i == Intent.OfferHelp && (o.act == "load" || o.act == "build" || o.act == "sweep")) r.offers.Add("carry"); if (i == Intent.OfferHelp && o.act == "count_merch") r.offers.Add("count");
            if (i == Intent.Invite) r.offers.Add(W.Minute > 1050 ? "beer" : o.act == "smoke" ? "smoke" : "coffee");
        }

        List<string> Lately(Person p) { if (!lately.TryGetValue(p.id, out var l)) lately[p.id] = l = new List<string>(); return l; }
        void Keep(Person p, string s) { var l = Lately(p); l.Add(s); if (l.Count > 12) l.RemoveAt(0); }

        // ---- Written lines.
        Dictionary<string, string> Slots(Person who, Person me, Person about)
        {
            var w = W; bool fr = Fr; var s = new Dictionary<string, string> { ["me"] = who.To(me.id).introduced ? me.Short : null, ["self"] = who.Short, ["city"] = w.show?.city, ["venue"] = w.show?.venue, ["sold"] = w.show?.sold.ToString(), ["cap"] = w.show?.capacity.ToString(), ["now"] = Clock(w.t), ["band"] = me.band, ["buscall"] = Clock(w.sheet?.busCall ?? 0), ["partner"] = who.home.partner, ["wifi"] = w.sheet?.wifi };
            foreach (var id in new[] { "loadin", "lunch", "soundcheck", "dinner", "doors", "set", "loadout" }) if (w.sheet?.Get(id) is Item i) s[id] = Clock(i.Start);
            var next = w.sheet?.items.Where(i => i.title != "" && i.Start > w.Minute && i.Wants(me)).OrderBy(i => i.Start).FirstOrDefault(); if (next != null) { s["next"] = next.id == "set" ? (fr ? "le concert" : "the show") : Direct.Title(next.title, fr); s["nexttime"] = Clock(next.Start); }
            if (about != null) { s["who"] = about.Short; s["where"] = Direct.Place(w, about.heading ?? about.place, fr); } foreach (var k in s.Keys.ToList()) if (string.IsNullOrEmpty(s[k])) s.Remove(k); return s;
        }
        static string Clock(int m) { var c = M.Clock(m); if (!Say.french) return c; var p = c.Split(':'); return int.Parse(p[0]) + "h" + (p[1] == "00" ? "" : p[1]); }

        string Line(string kind, Person who, Person me, HashSet<string> tags, Person about = null)
        {
            if (about != null) { tags.Add(about.id == who.id ? "self" : about.here ? "found" : "gone"); tags.Add(about.heading != null ? "walking" : "there"); } var slots = Slots(who, me, about); var b = lines[Lang];
            for (int n = 0; n < 8; n++) { var l = b.Pick(kind, tags, who.id, W.t); if (l == null) return null; l = Bank.Fill(l, me.look.woman, who.look.woman, about != null && about.look.woman, slots); if (l != null && !Lately(who).Contains(l) && Present(l, who, kind) && Timely(l)) return l; } return null;
        }
        // Some lines name people. The player replaces one of the band, and nobody sends you to themselves.
        static readonly string[] Named = { "Théo", "Malik", "Sacha", "Ruben", "Kévin", "Nadia", "Gaz", "Dylan", "Bastien", "Fatou" };
        static bool Present(string l, Person who, string kind) => Named.All(n => l.IndexOf(n, StringComparison.Ordinal) < 0 || kind == "Introduce" && who.Short == n || W.people.Values.Any(p => !p.isPlayer && p != who && p.here && (p.name.StartsWith(n + " ", StringComparison.Ordinal) || p.Short == n)));

        // Nobody says good morning at ten in the evening.
        static readonly System.Text.RegularExpressions.Regex Dawn = new System.Text.RegularExpressions.Regex(@"(?<!this |the |in )\bmorning\b", System.Text.RegularExpressions.RegexOptions.IgnoreCase), Dusk = new System.Text.RegularExpressions.Regex(@"\b(good evening|^evening|bonsoir|tonight|ce soir)\b", System.Text.RegularExpressions.RegexOptions.IgnoreCase);
        static bool Timely(string l) { int m = W.Minute; if (m > 830 && Dawn.IsMatch(l) || m > 1090 && l.IndexOf("onjour", StringComparison.Ordinal) >= 0) return false; if (m < 1010 && (l.IndexOf("vening", StringComparison.Ordinal) >= 0 || l.IndexOf("onsoir", StringComparison.Ordinal) >= 0)) return false; return m < 1360 || !Dusk.IsMatch(l) || l.IndexOf("vening", StringComparison.Ordinal) >= 0 || l.IndexOf("onsoir", StringComparison.Ordinal) >= 0; }

        // ---- Two others, near enough to be overheard.
        public void Overhear(Person a, Person b, Chat chat, Action<string[]> got)
        {
            var w = W; bool heavy = chat.kind == "confide" || a.strainInside > .7f || b.strainInside > .7f;
            if (!Awake || !Strong || heavy || queue.Waiting > 0 || queue.Running != null || now < nextScene) { got(Scene(a, b, chat)); return; }
            nextScene = now + 10; bool fr = Fr, over = false; string facts = Facts(a, b, chat); After(3.5, () => { if (over) return; over = true; queue.Drop("scene"); got(Scene(a, b, chat)); });
            queue.Add(new Ask { lane = Lane.Overheard, key = "scene", firstMs = 3500, totalMs = 6000, body = () => Prompts.Overheard(model, fr, facts), done = r =>
            {
                if (over) return; over = true; var l = (r.json?["lines"] as JArray)?.Select((x, i) => Guard.Line((string)x, fr ? "fr" : "en", facts, Lately(i % 2 == 0 ? a : b), true)).ToList();
                if (l == null || l.Count < 2 || l.Contains(null)) { log = "scene written: " + r.end + " " + r.text; got(Scene(a, b, chat)); return; } log = $"scene {r.totalMs} ms"; for (int i = 0; i < l.Count; i++) { Keep(i % 2 == 0 ? a : b, l[i]); Written?.Invoke(i % 2 == 0 ? a : b, l[i]); } got(l.ToArray());
            } }, now);
        }

        static string Facts(Person a, Person b, Chat c)
        {
            string P(string tag, Person p, Person o) => tag + ": " + p.name + ", " + p.age + ", " + (p.look.woman ? "a woman" : "a man") + ", " + Direct.Job(p) + ". " + p.manner + " Now: " + (Acts.All.TryGetValue(p.act ?? "", out var x) ? x.says : "standing around") + (Direct.Low(p) ? ", low" : p.mood > .65f ? ", in a good mood" : "") + (p[Need.Sleep] > .62f ? ", slept badly" : "") + ". Calls the other " + (p.To(o.id).introduced ? o.Short : "nothing, doesn't know the name") + ". " + (Social.Word(p.To(o.id)) is string s && (s == "friend" || s == "family") ? "Old friends." : "") + "\n";
            string what = c.kind == "introduce" ? "they meet for the first time, names and jobs, short" : c.kind == "row" ? "they snap at each other about " + c.about : c.kind == "makeup" ? "an awkward short making up after a quarrel" : c.kind == "gossip" ? "A passes this on about someone else: \"" + c.about + "\"" : c.kind == "joke" ? (c.tone > .2f ? "A teases B, B gives it back" : "A makes a joke, it falls flat") : "small talk about nothing: the day, food, the weather, the stairs";
            return P("A", a, b) + P("B", b, a) + "PLACE: " + Direct.Place(W, a.place, false) + ", " + W.show?.venue + ", " + W.show?.city + ", " + W.Clock + "\nWHAT HAPPENS: " + what;
        }

        string[] Scene(Person a, Person b, Chat c)
        {
            var w = W; var about = Subject(w, a, b, c.about); var t = new HashSet<string> { "a:@" + a.id, "b:@" + b.id, "a:" + a.role.ToString().ToLowerInvariant(), "b:" + b.role.ToString().ToLowerInvariant(), "a:" + a.party.ToString().ToLowerInvariant(), "b:" + b.party.ToString().ToLowerInvariant(), Direct.Hour(w), "?" + Theme(w, a, b, c), c.tone > .2f ? "yes" : "no" };
            if (a.party == Party.Band && b.party == Party.Band) t.Add("bandmates"); if (w.places[a.place]?.zone == "bus") t.Add("bus"); if (about != null) t.Add(about.isPlayer ? "ofplayer" : "ofother"); if (about != null && !a.To(about.id).introduced) t.Add("noname"); if (Direct.Low(a)) t.Add("low"); if (w.show?.city != null) t.Add("show");
            var slots = Slots(a, w.Player ?? b, about); slots["a"] = a.Short; slots["b"] = b.Short;
            for (int n = 0; n < 8; n++)
            {
                bool near = w.places["home_bed"] != null; var s = near ? scenes[Lang].Pick("near", t, a.id, w.t) : scenes[Lang].Pick(c.kind, t, a.id, w.t) ?? scenes[Lang].Pick("small", t, a.id, w.t); if (s == null) { if (near) return null; break; }      /* in your own street nobody talks like a crew */ var l = s.Split('\t'); var r = new string[l.Length]; bool ok = true;
                for (int i = 0; i < l.Length && ok; i++) { var me = i % 2 == 0 ? a : b; var you = i % 2 == 0 ? b : a; r[i] = Bank.Fill(l[i], you.look.woman, me.look.woman, about != null && about.look.woman, slots); ok = r[i] != null && Timely(r[i]); }
                if (ok) { for (int i = 0; i < r.Length; i++) Written?.Invoke(i % 2 == 0 ? a : b, r[i]); return r; }
            }
            return Fr ? new[] { "Ça va ?", "Ouais. Toi ?" } : new[] { "Alright?", "Yeah. You?" };
        }

        // Social writes its subjects as English phrases; the written scenes need to know which kind it is.
        static string Theme(World w, Person a, Person b, Chat c)
        {
            var s = (c.about ?? "").ToLowerInvariant(); if (s == "") return "none"; if (s.StartsWith("things with ") && (a.home.partner != null || b.home.partner != null)) return "partner"; bool H(params string[] k) => k.Any(s.Contains);
            if (H("slept")) return "sleep"; if (H("away from home")) return "home"; if (s == "money") return "money"; if (s == "the load-in") return "loadin"; if (s == "the schedule" || s == "hours") return "schedule"; if (H("lounge")) return "lounge"; if (H("noise on the bus")) return "noise"; if (H("whose turn")) return "turn"; if (H("the stairs") && c.kind != "gossip") return "stairs"; if (H("door open")) return "door"; if (s.StartsWith("something with")) return "person";
            if (H("snapped", "went off at", "had words")) return "snap"; if (H("walked past")) return "ignored"; if (H("offered a hand", "offered to help", "carried", "helped")) return "help"; if (H("introduced themselves") && !H("twice")) return "intro"; if (H("thank")) return "thanks"; if (H("jokes while", "fell flat")) return "badjoke"; if (H("made me laugh", "made " + a.Short.ToLowerInvariant() + " laugh")) return "funny"; if (H("complained")) return "complain"; if (H("told", "opened up")) return "secret"; if (H("apologised", "peace", "sort things")) return "sorry"; return "other";
        }
        static Person Subject(World w, Person a, Person b, string about) => string.IsNullOrEmpty(about) ? null : w.people.Values.Where(p => p != a && p != b && System.Text.RegularExpressions.Regex.IsMatch(about, @"\b" + System.Text.RegularExpressions.Regex.Escape(p.Short) + @"\b")).OrderBy(p => about.IndexOf(p.Short, StringComparison.Ordinal)).FirstOrDefault();

        // ---- The phone. about: a few English words on what it is for: "no answer since last night", "good luck tonight".
        public void Text(string from, string about, Action<string> done)
        {
            var me = Tour.me; var w = W; bool fr = Fr; about = about ?? ""; string rel = Relation(w, me, from); bool cross = me?.home.partner != null && rel == "partner" && me.home.partnerMood < .45f;
            string Written_()
            {
                var t = new HashSet<string> { rel, w != null ? Direct.Hour(w) : "midday", cross ? "cross" : "fine" }; foreach (var (k, words) in Topics) if (words.Any(x => about.IndexOf(x, StringComparison.OrdinalIgnoreCase) >= 0)) t.Add("?" + k);
                var slots = me != null && w != null ? Slots(me, me, null) : new Dictionary<string, string>(); if (me != null) slots["me"] = me.Short; bool her = w != null && w.people.TryGetValue(from.ToLowerInvariant(), out var p) ? p.look.woman : !(me?.look.woman ?? false);
                for (int n = 0; n < 6; n++) { var l = lines[Lang].Pick("Sms", t, "sms:" + from, w?.t ?? 0); if (l == null) break; l = Bank.Fill(l, me?.look.woman ?? false, her, false, slots, false); if (l != null) return l; } return fr ? "appelle quand tu peux" : "call me when you can";
            }
            if (!Awake || me == null || !Strong && !about.StartsWith("They wrote", StringComparison.Ordinal) && Topics.Any(k => k.words.Any(x => about.IndexOf(x, StringComparison.OrdinalIgnoreCase) >= 0))) { After(.1, () => done(Written_())); return; }
            var who = w.people.Values.FirstOrDefault(p => p.Short == from || p.id == from); string facts = "FROM: " + from + ", " + (rel == "partner" ? "partner of " + me.Short + ", " + (cross ? "hurt and tired of waiting, not breaking up" : "warm, misses " + (me.look.woman ? "her" : "him")) : who != null ? Direct.Job(who) + " on the same tour. " + who.manner : rel) + "\nTO: " + me.Short + (me.look.woman ? " (a woman)" : " (a man)") + ", musician on tour, today in " + w.show.city + "\nABOUT: " + about + "\nFACTS\n- It is " + w.Clock + ".\n";
            queue.Add(new Ask { lane = Lane.Phone, key = "text:" + from, before = now + 25, firstMs = 9000, totalMs = 14000, body = () => Prompts.Message(model, fr, facts), done = r =>
            {
                var l = (r.json?["bubbles"] as JArray)?.Select(x => Guard.Line((string)x, fr ? "fr" : "en", facts, Enumerable.Empty<string>())).Where(x => x != null).ToList(); done(l == null || l.Count == 0 ? Written_() : string.Join("\n", l));
            } }, now);
        }
        static readonly (string k, string[] words)[] Topics = { ("silent", new[] { "no answer", "no reply", "didn't reply", "didn't answer", "ignored", "silence", "last night" }), ("angry", new[] { "angry", "furious", "fight", "row" }), ("luck", new[] { "luck", "before the show", "have a good" }), ("after", new[] { "after the show", "how was", "how did" }), ("night", new[] { "good night", "goodnight", "sleep" }), ("miss", new[] { "miss" }), ("call", new[] { "call" }), ("money", new[] { "money", "rent", "bank" }), ("late", new[] { "late", "where are you", "waiting" }), ("list", new[] { "guest", "list", "ticket" }), ("sorry", new[] { "sorry", "apolog" }), ("home", new[] { "home", "cat", "flat", "boiler", "landlord" }), ("pin", new[] { "coffee", "come up", "food", "lunch", "dinner" }) };
        static string Relation(World w, Person me, string from)
        {
            if (me?.home.partner != null && from == me.home.partner) return "partner"; var f = from.ToLowerInvariant(); if (f == "mum" || f == "mom" || f == "maman") return "mother"; if (f == "dad" || f == "papa") return "father"; if (f.Contains("manage")) return "manager"; var p = w?.people.Values.FirstOrDefault(x => x.Short == from || x.id == from); return p == null ? "friend" : p.role == Role.TourManager ? "tourmanager" : p.party == Party.Band ? "bandmate" : "crewmate";
        }

        // ---- Night. Who was good to them, what weighed, what they will do tomorrow. The heaviest days are never handed to a model.
        public void Reflect(Person p, Action done)
        {
            var w = W; int from = w.t - 1200; var day = p.memory.Where(m => m.t > from && m.kind != "thought" && m.kind != "plan").OrderByDescending(m => m.weight).Take(5).OrderBy(m => m.t).ToList(); if (day.Count == 0) { done(); return; }
            var options = new List<string> { "sleep_early", "keep_to_themselves", "have_a_beer_with_the_others" }; if (p.home.partner != null) options.Add("call_" + p.home.partner.ToLowerInvariant()); var foe = p.bonds.Where(b => b.Value.strain > .2f && w.people.ContainsKey(b.Key)).OrderByDescending(b => b.Value.strain).Select(b => b.Key).FirstOrDefault(); if (foe != null) options.Add("make_peace_with_" + foe);
            void Rule() { var m = day.OrderByDescending(x => x.weight).First(); Night(p, null, foe != null && p.traits.warmth > .55f ? "make_peace_with_" + foe : p.home.partner != null && p.home.partnerMood < .5f ? "call_" + p.home.partner.ToLowerInvariant() : "sleep_early", m.tone < -.2f ? "heavier" : m.tone > .3f ? "lighter" : "same"); done(); }
            var me = Tour.me; bool near = me != null && w.people.Values.Where(x => x.onTour && !x.isPlayer).OrderByDescending(x => x.To(me.id).known + (x.strainInside > .5f ? .1f : 0)).Take(8).Contains(p); if (!Awake || !Fluent || !near || p.strainInside > .7f) { Rule(); return; }                // a small model gets its own day wrong
            var ids = day.Select((m, i) => "e" + (i + 1)).ToList(); var who = day.Where(m => m.who != null && w.people.ContainsKey(m.who)).Select(m => m.who).Distinct().ToList(); if (who.Count == 0) who.Add("nobody"); bool fr = Fr;
            string text = p.name + ", " + p.age + ", " + (p.look.woman ? "a woman" : "a man") + ", " + Direct.Job(p) + ", from " + p.from + ". " + p.manner + "\nEVENTS\n" + string.Join("\n", day.Select((m, i) => ids[i] + " " + M.Clock(m.t) + " " + m.what + (m.who != null && w.people.TryGetValue(m.who, out var o) ? " (" + o.id + ")" : ""))) + "\nOPTIONS: " + string.Join(", ", options);
            queue.Add(new Ask { lane = Lane.Night, key = "night:" + p.id, firstMs = 15000, totalMs = 30000, body = () => Prompts.Thought(model, fr, text, ids, who, options), done = r =>
            {
                if (r.end != End.Ok) { Rule(); return; } var thought = (string)r.json["thought"]; if (Guard.never.Any((thought ?? "").ToLowerInvariant().Contains)) { Rule(); return; }
                foreach (var e in (r.json["people"] as JArray ?? new JArray()).Take(2))
                {
                    string id = (string)e["who"], why = (string)e["why"], shift = (string)e["shift"]; int k = ids.IndexOf(why); if (k < 0 || day[k].who != id || !w.people.TryGetValue(id, out var o)) continue;       // only about somebody who was there
                    float d = shift == "warmer" ? .02f : shift == "cooler" ? -.02f : 0; if (d != 0 && Math.Sign(d) == Math.Sign(day[k].tone)) p.To(id).like = M.Clamp(p.To(id).like + d, -1, 1);
                }
                var t = (string)r.json["tomorrow"]; Night(p, thought, options.Contains(t) ? t : "sleep_early", (string)r.json["carry"]); done();
            } }, now);
        }
        static void Night(Person p, string thought, string plan, string carry)
        {
            p.mood = M.Clamp(p.mood + (carry == "heavier" ? -.04f : carry == "lighter" ? .04f : 0)); if (!string.IsNullOrEmpty(thought)) p.memory.Add(new Memo { t = W.t, what = thought, weight = .3f, kind = "thought" }); p.memory.RemoveAll(m => m.kind == "plan"); p.memory.Add(new Memo { t = W.t, what = plan, weight = .3f, kind = "plan" });
        }

        // The conversation is over, or the player walked off.
        public void Stop() { turn++; talk = null; queue.Drop("turn"); queue.Drop("label"); }
        public void Reset() { model = null; nextLook = 0; looking = false; state = "asleep"; }
    }
}
