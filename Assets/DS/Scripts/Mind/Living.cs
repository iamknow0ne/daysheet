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
        bool Strong => always || model != null && (System.Text.RegularExpressions.Regex.IsMatch(model, @"2[4-9]b|3\db"));
        // The middle size (12B) talks well in both languages and thinks well at night. Talk between two others and phone messages it does badly: those stay written.
        bool Fluent => Strong || model != null && model.Contains("12b");
        double Wait => Strong ? 6 : Fluent ? 8 : Patience;
        public string wanted = "auto"; public string state = "asleep";
        public readonly MainThread main = new MainThread(); readonly Ollama net; readonly MindQueue queue; readonly Dictionary<string, Bank> lines = new Dictionary<string, Bank>(), scenes = new Dictionary<string, Bank>(); readonly Random rng = new Random(3);
        readonly Dictionary<string, List<string>> lately = new Dictionary<string, List<string>>(); readonly List<(double at, Action what)> later = new List<(double, Action)>(); double now, nextLook, nextScene; bool looking; int turn;
        public static Action<Person, string, string> Written;      // who, what, how it sounds                          // a line is final: voices can start on it before it is shown
        public string log = "";                                                 // the last thing that happened, for tests

        // What the current talk looks like to the model.
        sealed class Session { public Person who; public string card; public readonly List<string> turns = new List<string>(); public int count, quiet; public bool worried, typed, opened; public Drive drive; public int seat; public int told = -1; /* the beat of a written talk they are in */ }
        static readonly System.Text.RegularExpressions.Regex Prelude = new System.Text.RegularExpressions.Regex(@"(can|could) i tell you|got a (minute|second)|te dire un truc|te parler|deux minutes", System.Text.RegularExpressions.RegexOptions.IgnoreCase);
        Session talk; int last_ = 1;      // the seat of the last talk: the next one takes the other

        public Living(Func<string, string> file, string url)
        {
            net = new Ollama(url); queue = new MindQueue(net, main); foreach (var l in new[] { "en", "fr" }) { lines[l] = new Bank(file("lines_" + l)); scenes[l] = new Bank(file("scenes_" + l), true); }
            Souls.Read(file("souls")); Souls.Read(file("souls_more")); Talks.Read(file("talks"), file("talks_2"), file("talks_3")); Talks.world = () => W; Heard.Load(file("risk")); Guard.never = (file("never") ?? "").Split('\n').Select(s => s.Trim().ToLowerInvariant()).Where(s => s != "" && !s.StartsWith("//")).ToArray();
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
            Ollama.Ready(Engine.url).ContinueWith(x => main.Post(() => { asking = false; if (!x.Result || Engine.url == null) return; net.Use(Engine.url, Engine.key); model = Engine.name; state = model + " (own)"; queue.Add(new Ask { lane = Lane.Overheard, key = "wake", firstMs = 30000, totalMs = 30000, body = () => Prompts.Labelled(model, "."), done = r => { } }, now); for (int i = 0; i < 2; i++) { int seat = i; queue.Add(new Ask { lane = Lane.Overheard, key = "warm" + i, firstMs = 30000, totalMs = 30000, body = () => Prompts.Talk(model, Fr, "", new string[0], "", "", null, "", seat, 1), done = r => { } }, now); } /* the rules are read once, before anybody speaks */ })); return true;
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

        // ---- The player walks up to somebody. Who is looked at for a moment begins to think of what they would say first; most of the time it is ready when the key is pressed.
        sealed class Opening { public Person who; public double at; public string card; public Drive drive; public readonly List<string> lines = new List<string>(); public DS.Brain.Answer r; public Ask ask; public Action<string> partial; public Action ready; public bool said; public int seat; }
        Opening ahead; public string Ahead => ahead == null ? "" : ahead.who.id + (ahead.r != null ? " ready" : " thinking");
        public void Ready(Person who, Person me) => Prepare(who, me, false);
        Opening Prepare(Person who, Person me, bool aloud)
        {
            if (!Awake || !Fluent || who == null || who.isPlayer || who.act == "sleep" || W == null) return null; if (ahead != null && ahead.who == who && now - ahead.at < 110 && (ahead.r == null || ahead.lines.Count > 0)) return ahead; if (talk != null && talk.who == who && talk.turns.Count > 0 && !aloud) return null;
            bool fr = Fr, loose = !who.speaks.Contains(fr ? "fr" : "en"); var drive = Drives.Pick(W, me, who, rng, aloud); if (aloud && drive == null) return null; var o = ahead = new Opening { who = who, at = now, drive = drive, seat = talk != null && talk.turns.Count > 0 ? 1 - talk.seat : 1 - last_,  card = Direct.Card(W, me, who, fr, null, drive) }; string how = who.party == Party.Home ? "on the phone: they pick up" : aloud ? "the player is walking past; they call out: one short line that makes somebody stop" : "";
            o.ask = new Ask { lane = Lane.Overheard, key = "ready", still = () => ahead == o, firstMs = 12000, totalMs = 22000, body = () => Prompts.Talk(model, fr, o.card, new string[0], me.Short, who.Short, null, how, o.seat),
                onLine = s => { s = Say_Ok(s, who, fr, o.card, loose); if (s == null || o.lines.Contains(s) || o.lines.Count >= 3) return; o.lines.Add(s); Written?.Invoke(who, s, Feel(o.ask)); o.partial?.Invoke(string.Join(" ", o.lines)); },
                done = r => { o.r = r; log = $"opening of {who.Short}: {r.end}, first {r.firstMs} ms, whole {r.totalMs} ms, {r.outTokens} words"; o.ready?.Invoke(); } }; queue.Add(o.ask, now); return o;
        }
        public bool Open(Person who, Person me, Action<string> partial, Action<Reply> done)
        {
            if (!(Awake && Fluent)) return Tell(who, me, partial, done); var o = Prepare(who, me, false); if (o == null) return false; int my = ++turn; var w = W; bool gone = false; if (w == null) return false; queue.Hurry("ready"); Social.Do(w, me, who, Intent.Greet); var bond = who.To(me.id);
            void Give()
            {
                if (gone || my != turn) return; gone = true; o.partial = null; o.ready = null; if (ahead == o) ahead = null; if (o.lines.Count == 0) { done(null); return; }
                talk = new Session { who = who, card = o.card, drive = o.drive, seat = o.seat }; last_ = o.seat; talk.turns.Add(Prompts.First(me.Short, who.Short)); talk.turns.Add(o.r?.json != null ? o.r.text : new JObject { ["say"] = new JArray(o.lines) }.ToString(Formatting.None)); var text = string.Join(" ", o.lines); Keep(who, text);
                var body = (string)o.r?.json?["body"]; var y = new Reply { text = text, heard = Intent.Greet, feel = Feel(o.ask), said = o.said, you = Next(o.r, who, me, talk, "") }; y.face = Mimic(y.feel, body, Direct.Face(who, Intent.Greet, new Outcome { landed = true })); done(y);
            }
            if (o.r != null) { After(o.said ? 0 : .15, Give); if (o.lines.Count > 0 && !o.said) partial?.Invoke(string.Join(" ", o.lines)); } else { o.partial = s => { if (my == turn) partial?.Invoke(s); }; o.ready = Give; if (o.lines.Count > 0) partial?.Invoke(string.Join(" ", o.lines)); After(9, () => { if (o.lines.Count == 0) { queue.Drop("ready"); Give(); } }); } return true;
        }

        // Nobody is thinking behind the face: then they tell the talk that was written for them, one beat after the other, whatever the player says to it.
        Person calls; double calledAt; static bool Present_(Person p) => p != null && !p.isPlayer && p.act != "sleep" && Talks.Left(p);
        bool Tell(Person who, Person me, Action<string> partial, Action<Reply> done)
        {
            var w = W; if (w == null || !Present_(who)) return false; bool said = calls == who && now - calledAt < 60; calls = null; Talks.Take(who); int my = ++turn, n = Talks.At(who); var b = Talks.Of(who)[n]; Social.Do(w, me, who, Intent.Greet); talk = new Session { who = who, told = n }; Written?.Invoke(who, b.says.Text, b.says.feel);
            After(said ? 0 : .45, () => { if (my != turn) return; Keep(who, b.says.Text); talk.turns.Add(Prompts.First(me.Short, who.Short)); talk.turns.Add(b.says.Text); done(new Reply { text = b.says.Text, heard = Intent.Greet, feel = b.says.feel, said = said, face = Mimic(b.says.feel, null, "neutral"), you = Ways(b) }); }); return true;
        }
        static List<(string, Intent)> Ways(Talks.Beat b) => b.ways.Select(x => (x.me.Text, x.me.i)).ToList();
        bool Follow(int my, Person who, Person me, string words, Action<string> partial, Action<Reply> done)
        {
            var l = Talks.Of(who); if (talk == null || talk.told < 0 || l == null || talk.told >= l.Count) return false; var way = l[talk.told].ways.FirstOrDefault(x => x.me.Text == words); if (way.me == null) return false;      /* something else was said: that gets its answer, and then they are back where they were */
            Social.Do(W, me, who, way.me.i); int n = talk.told + 1; bool over = l[talk.told].last || n >= l.Count; Talks.Set(who, n); talk.told = over ? -1 : n; var a = way.them; var b = over ? null : l[n]; Written?.Invoke(who, a.Text, a.feel); if (b != null) Written?.Invoke(who, b.says.Text, b.says.feel); talk.count++;
            string both = b == null ? a.Text : a.Text + " " + b.says.Text; After(.5, () => { if (my == turn) partial?.Invoke(a.Text); }); After(.75, () => { if (my != turn) return; Keep(who, a.Text); Remember(words, me, both); done(new Reply { text = both, heard = way.me.i, feel = (b?.says ?? a).feel, face = Mimic(a.feel, null, "neutral"), you = b == null ? new List<(string, Intent)>() : Ways(b), ends = over }); }); return true;
        }

        // Somebody has something on their mind and the player is walking past. got: what they call out, null when they let it be.
        public void Call(Person who, Person me, Action<string, string> got)
        {
            if (!(Awake && Fluent)) { bool can = Present_(who); if (can) { Talks.Take(who); calls = who; calledAt = now; var b = Talks.Of(who)[Talks.At(who)].says; Written?.Invoke(who, b.Text, b.feel); got(b.Text, b.feel); } else got(null, null); return; } var o = Prepare(who, me, true); if (o == null) { got(null, null); return; } void Tell() { if (ahead != o || o.lines.Count == 0) { got(null, null); return; } o.said = true; Keep(who, string.Join(" ", o.lines)); got(string.Join(" ", o.lines), Feel(o.ask)); } if (o.r != null) Tell(); else o.ready = Tell;
        }

        // A line as it may be shown: checked, not one of the examples, not something they have just said.
        string Say_Ok(string s, Person who, bool fr, string facts, bool loose) { var soul = Souls.Of(who); if (soul != null && Lifted(s, soul, fr)) return null; s = Guard.Line(s, fr ? "fr" : "en", facts, soul == null ? Lately(who) : Lately(who).Concat(soul.Sound(fr)), loose); return s == null || Heard.Danger(s) != Risk.None ? null : s; }
        // The samples of how somebody sounds, and what they think of others, are for the ear. Five words in a row out of them is copying.
        static bool Lifted(string s, Soul soul, bool fr)
        {
            string[] W(string x) => new string(x.ToLowerInvariant().Select(c => char.IsLetterOrDigit(c) ? c : ' ').ToArray()).Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries); var a = W(s); if (a.Length < 5) return false; string l = " " + string.Join(" ", W(s)) + " ";
            foreach (var x in soul.Sound(fr).Concat(soul.on.Values)) { var b = W(x); for (int i = 0; i + 5 <= b.Length; i++) if (l.Contains(" " + string.Join(" ", b, i, 5) + " ")) return true; } return false;
        }
        static string Feel(Ask a) => Array.IndexOf(Prompts.Feels, a?.feel) >= 0 ? a.feel : "calm";
        static string Mimic(string feel, string body, string otherwise)
        {
            if (body == "laughs") return "laugh"; switch (feel) { case "amused": case "warm": case "proud": return "smile"; case "excited": return "laugh"; case "sad": case "worried": return "sad"; case "tired": return "tired"; case "annoyed": case "angry": return "annoyed"; case "surprised": return "surprised"; } return body == "half_smile" ? "smile" : otherwise;
        }
        // The three things the player could say next.
        List<(string, Intent)> Next(DS.Brain.Answer r, Person who, Person me, Session s, string just)
        {
            var l = new List<(string text, Intent i)>(); foreach (var x in r?.json?["you"] as JArray ?? new JArray())
            {
                var t = Guard.Line((string)x["t"], Fr ? "fr" : "en", s.card + just + string.Join(" ", s.turns), l.Select(y => y.text), true); if (t == null || t.Length > 95 || Heard.Danger(t) != Risk.None || Guard.Bare(t) == Guard.Bare(just ?? "") || s.turns.Any(q => q.IndexOf(t, StringComparison.OrdinalIgnoreCase) >= 0 && q[0] != '{')) continue;
                var i = Enum.TryParse((string)x["i"], out Intent k) ? k : Intent.Ask; if (i == Intent.Greet || i == Intent.Introduce && who.To(me.id).introduced || i == Intent.Thank && !t.ToLowerInvariant().Contains("than") && !t.ToLowerInvariant().Contains("merci")) i = t.EndsWith("?", StringComparison.Ordinal) ? Intent.Ask : Intent.Joke; l.Add((t, i));
            } return l;
        }

        // ---- The player says something to somebody.
        public void Talk(Person who, Person to, IReadOnlyList<string> said, string words, Intent? intent, Action<string> partial, Action<Reply> done)
        {
            if (who.isPlayer) (who, to) = (to, who); int my = ++turn; words = (words ?? "").Trim(); if (words.Length > 240) words = words.Substring(0, 240);
            if (talk == null || talk.who != who || (said == null || said.Count == 0) && talk.turns.Count == 0) talk = new Session { who = who };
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
            var tags = Direct.Tags(W, me, who, Intent.Joke, new Outcome(), null); var s = Line("Meta", who, me, tags) ?? "…"; log = "written (meta)"; After(.8, () => { if (my != turn) return; Keep(who, s); Written?.Invoke(who, s, "calm"); done(new Reply { text = s, face = "surprised", heard = Intent.Joke }); });
        }

        // Nothing changes between the two of them, nobody comments on it later, nothing is written down.
        void Safety(Action<Reply> done) { talk = null; Safe.Raise(); done(new Reply { text = "", ends = true, heard = Intent.Confide }); }
        // It could be read both ways: a person would ask. A written line, no score.
        void Check(Person who, Person to, Action<Reply> done)
        {
            var o = new Outcome { landed = true }; var s = Line("Check", who, to, Direct.Tags(W, to, who, Intent.Confide, o, null)) ?? (Fr ? "Attends. Tu parles de la tournée, là, ou de toi ?" : "Hang on. You mean the tour, or you?");
            if (talk != null) { if (talk.worried) { Safety(done); return; } talk.worried = true; } int my = turn; After(.9, () => { if (my != turn) return; Written?.Invoke(who, s, "calm"); done(new Reply { text = s, face = "neutral", heard = Intent.Confide }); });
        }

        void Say_(int my, Person who, Person me, string words, Intent i, Action<string> partial, Action<Reply> done, bool vague = false)
        {
            if (Follow(my, who, me, words, partial, done)) return; var w = W; bool fr = Fr; var bond = who.To(me.id); bool fresh = bond.known < .08f, busy = Direct.Busy(who), named = bond.introduced; Person about = null; var topic = i == Intent.Ask ? Direct.Topic(w, words, out about) : i == Intent.Confide && Prelude.IsMatch(words) ? "prelude" : null;
            bool quiet = i == Intent.Ignore; if (quiet) { words = "..."; talk.quiet++; }
            var x = quiet ? new Outcome { landed = true } : Social.Do(w, me, who, i);                // saying nothing in the middle of a talk is not the same as walking past
            var tags = Direct.Tags(w, me, who, i, x, topic); if (fresh) tags.Add("new"); if (named) tags.Add("knows"); bool foreign = tags.Contains("foreign"); if (talk.opened) tags.Remove("opens"); else if (tags.Contains("opens")) talk.opened = true;
            talk.count++; bool tires = busy && talk.count >= 4 || !Direct.Close(bond) && talk.count >= 7 || i == Intent.Bye || i == Intent.Snap && talk.count > 1 || talk.quiet > 1;
            var reply = new Reply { heard = i, face = Direct.Face(who, i, x), ends = tires }; Offers(reply, who, i, x);

            var shown = new List<string>(); void Finish(string text, bool ends)
            {
                if (my != turn) return; reply.text = text; reply.ends |= ends; if (text != "…") { Keep(who, text); if (shown.Count == 0) Written?.Invoke(who, text, reply.feel); } done(reply);
            }
            // Working people who don't know you do not always look up.
            if (busy && bond.known < .15f && (i == Intent.Greet || i == Intent.Joke || i == Intent.Bye) && rng.NextDouble() < .2) { log = "silence"; Remember(words, me, "…"); reply.face = "focus"; After(.7, () => Finish("…", false)); return; }
            string Bank() => (topic != null ? null : vague ? Line("Any", who, me, tags, about) : talk.typed && i == Intent.Ask ? Line("Opinion", who, me, tags, about) : null) ?? Line(i.ToString(), who, me, tags, about) ?? Line("Any", who, me, tags, about) ?? "…";
            if (!Awake || quiet && !Fluent || !Fluent && (!talk.typed || foreign || topic != null) || (tags.Contains("opens") && who.strainInside > .7f)) { var s = Bank(); log = "written"; Remember(words, me, s); if (talk.told >= 0 && i != Intent.Bye && i != Intent.Snap) { reply.you = Ways(Talks.Of(who)[talk.told]); reply.ends = false; } if (s != "…") Written?.Invoke(who, s, "calm"); After(Pause(who, i), () => Finish(s, false)); return; }

            talk.told = -1; var takes = Direct.Takes(w, me, who, i, x); if (topic == "prelude") takes = x.landed ? "stops, ready to listen, tells them to go on" : "surprised, a bit careful, but lets them"; var fact = topic != null && topic != "prelude" ? Direct.Answer(w, me, who, topic, about) : null; if (fact != null) takes += (takes == "" ? "" : ". ") + "WHAT THEY KNOW ABOUT IT: " + fact; bool opens = tags.Contains("opens"); if (talk.opened && !opens && (i == Intent.Confide || i == Intent.HowAreYou)) takes = "has said what there was to say, glad it's out, doesn't add to it";
            if (talk.card == null) { talk.drive = Drives.Pick(w, me, who, rng); talk.card = Direct.Card(w, me, who, fr, null, talk.drive); } if (opens) takes += ". UNDERNEATH is: " + who.home.note; bool over = false; string facts = talk.card + takes + words, first = null; bool loose = !who.speaks.Contains(fr ? "fr" : "en"); double asked = now; var session = talk;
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
            if (fr && !Fluent) { Chosen(); return; } Free(); void Free()
            { Ask ask = null; ask = new Ask { lane = Lane.Now, key = "turn", firstMs = 9000, totalMs = 20000, body = () => Prompts.Talk(model, fr, session.card, session.turns, me.Short, who.Short, words, takes, session.seat),
                onLine = s => { if (over || shown.Count >= 3) return; s = Say_Ok(s, who, fr, facts, loose); if (s == null || shown.Contains(s)) return; reply.feel = Feel(ask); if (first == null) { first = s; log = $"first line {(now - asked) * 1000:0} ms"; } shown.Add(s); Written?.Invoke(who, s, reply.feel); partial?.Invoke(string.Join(" ", shown)); },
                done = r =>
                {
                    if (over) return; if (shown.Count == 0) { Written_(r.end == End.Ok ? "filtered: " + r.text : r.end + " " + r.why); return; } over = true; var text = string.Join(" ", shown); var body = (string)r.json?["body"];
                    if (session == talk) { session.turns.Add(me.Short + ": \"" + words + "\""); session.turns.Add(r.json != null ? r.text : new JObject { ["say"] = new JArray(shown), ["body"] = body ?? "none", ["end"] = false }.ToString(Formatting.None)); Trim(session); } reply.you = Next(r, who, me, session, words); reply.face = Mimic(reply.feel, body, reply.face);
                     log += $", whole {r.totalMs} ms, {r.cachedTokens}/{r.promptTokens} cached"; Finish(text, (bool?)r.json?["end"] == true && session.count > 1 && i != Intent.HowAreYou);
                } }; queue.Add(ask, now); }
        }

        // A picked answer goes to the model when there is something between the two of them; otherwise a written line is quicker and just as good.
        internal static bool Personal(Person who, Person me, Intent i) => i == Intent.Confide || i == Intent.HowAreYou || i == Intent.Apologise || i == Intent.Ask && who.To(me.id).known > .1f || who.memory.Any(m => m.who == me.id && m.weight > .25f && W.t - m.t < 2880);

        void Remember(string words, Person me, string s) { if (talk == null) return; talk.turns.Add(me.Short + ": \"" + words + "\""); talk.turns.Add(new JObject { ["say"] = s == "…" ? new JArray() : new JArray(s), ["body"] = "none", ["end"] = false }.ToString(Formatting.None)); if (talk.card == null) { talk.drive = Drives.Pick(W, me, talk.who, rng); talk.card = Direct.Card(W, me, talk.who, Fr, null, talk.drive); } Trim(talk); }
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
            if (!Awake || !Fluent || heavy || talk != null || queue.Waiting > 0 || queue.Running != null || now < nextScene) { got(Scene(a, b, chat)); return; }
            nextScene = now + 8; bool fr = Fr, over = false; string facts = Facts(a, b, chat); After(11, () => { if (over) return; over = true; queue.Drop("scene"); got(Scene(a, b, chat)); });
            queue.Add(new Ask { lane = Lane.Overheard, key = "scene", firstMs = 8000, totalMs = 14000, body = () => Prompts.Overheard(model, fr, facts), done = r =>
            {
                if (over) return; over = true; var l = (r.json?["lines"] as JArray)?.Select((x, i) => Say_Ok((string)x, i % 2 == 0 ? a : b, fr, facts, true)).ToList();
                if (l == null) { log = "scene written: " + r.end; got(Scene(a, b, chat)); return; } int bad = l.IndexOf(null); if (bad >= 0) l = l.Take(bad).ToList(); if (l.Count < 2) { log = "scene written: " + r.text; got(Scene(a, b, chat)); return; }
                log = $"scene {r.totalMs} ms"; for (int i = 0; i < l.Count; i++) { Keep(i % 2 == 0 ? a : b, l[i]); Written?.Invoke(i % 2 == 0 ? a : b, l[i], "calm"); } got(l.ToArray());
            } }, now);
        }

        string Facts(Person a, Person b, Chat c)
        {
            var w = W; string P(string tag, Person p, Person o)
            {
                var s = Souls.Of(p); return tag + ": " + p.name + ", " + p.age + ", " + (p.look.woman ? "a woman" : "a man") + ", " + Direct.Job(p) + ". " + p.manner + (s != null ? " " + s.core : "") + "\nNow: " + (Acts.All.TryGetValue(p.act ?? "", out var x) ? x.says : "standing around") + (Direct.Low(p) ? ", low" : p.mood > .65f ? ", in a good mood" : "") + ". Calls the other " + (p.To(o.id).introduced ? o.Short : "nothing, doesn't know the name") + "." + (s != null && s.on.TryGetValue(o.id, out var v) ? " What they think of " + o.Short + " and would never say like this: " + v : "") + "\n";
            }
            string what = c.kind == "introduce" ? "they meet for the first time; names, jobs, and one thing that surprises" : c.kind == "row" ? "they snap at each other about " + c.about : c.kind == "makeup" ? "an awkward making up after a quarrel; neither says sorry" : c.kind == "gossip" ? "A can't keep this about somebody else to themselves: \"" + c.about + "\"" : (c.kind == "joke" ? (c.tone > .2f ? "A teases B, B gives it back. The subject: " : "A tries to be funny and it falls flat. The subject: ") : "") + Drives.Between(w, a, b, rng);
            return P("A", a, b) + "\n" + P("B", b, a) + "\nPLACE: " + Direct.Place(w, a.place, false) + ", " + w.show?.venue + ", " + w.show?.city + ", " + w.Clock + "\nWHAT IT IS ABOUT: " + what;
        }

        string[] Scene(Person a, Person b, Chat c)
        {
            var w = W; var about = Subject(w, a, b, c.about); var t = new HashSet<string> { "a:@" + a.id, "b:@" + b.id, "a:" + a.role.ToString().ToLowerInvariant(), "b:" + b.role.ToString().ToLowerInvariant(), "a:" + a.party.ToString().ToLowerInvariant(), "b:" + b.party.ToString().ToLowerInvariant(), Direct.Hour(w), "?" + Theme(w, a, b, c), c.tone > .2f ? "yes" : "no" };
            if (a.party == Party.Band && b.party == Party.Band) t.Add("bandmates"); if (w.places[a.place]?.zone == "bus") t.Add("bus"); if (about != null) t.Add(about.isPlayer ? "ofplayer" : "ofother"); if (about != null && !a.To(about.id).introduced) t.Add("noname"); if (Direct.Low(a)) t.Add("low"); if (w.show?.city != null) t.Add("show");
            var slots = Slots(a, w.Player ?? b, about); slots["a"] = a.Short; slots["b"] = b.Short;
            // these two in particular; the other one may have begun
            string own = w.places["home_bed"] != null ? null : c.kind == "confide" ? "deep" : c.kind == "small" || c.kind == "joke" && c.tone > .2f ? "pair" : null; if (own != null)
                for (int turned = 0; turned < 2; turned++) { var s = scenes[Lang].Pick(own, turned == 0 ? t : new HashSet<string> { "a:@" + b.id, "b:@" + a.id }, a.id, w.t, true); if (s == null) continue; var r = (turned == 1 ? "\t" + s : s).Split('\t'); if (r.Any(x => x != "" && !Timely(x))) continue; for (int i = 0; i < r.Length; i++) if (r[i] != "") Written?.Invoke(i % 2 == 0 ? a : b, r[i], "calm"); return r; }
            float Heard(string s) { var l = s.Split('\t'); for (int i = 0; i < l.Length; i++) { var x = Bank.Fill(l[i], (i % 2 == 0 ? b : a).look.woman, (i % 2 == 0 ? a : b).look.woman, about != null && about.look.woman, slots); if (x == null || !Recorded.Has(i % 2 == 0 ? a : b, x)) return 0; } return 6; } Func<string, float> like = Res.browser ? Heard : null;      /* in a browser: rather something that can be heard */
            for (int n = 0; n < 8; n++)
            {
                bool near = w.places["home_bed"] != null; var s = near ? scenes[Lang].Pick("near", t, a.id, w.t) : scenes[Lang].Pick(c.kind, t, a.id, w.t, false, like) ?? scenes[Lang].Pick("small", t, a.id, w.t, false, like); if (s == null) { if (near) return null; break; }      /* in your own street nobody talks like a crew */ if (like != null && !near && (c.kind == "small" || c.kind == "joke") && rng.NextDouble() < .6 && like(s) == 0) return null;      /* better a few words one hears than many one only reads */ var l = s.Split('\t'); var r = new string[l.Length]; bool ok = true;
                for (int i = 0; i < l.Length && ok; i++) { var me = i % 2 == 0 ? a : b; var you = i % 2 == 0 ? b : a; r[i] = Bank.Fill(l[i], you.look.woman, me.look.woman, about != null && about.look.woman, slots); ok = r[i] != null && Timely(r[i]); }
                if (ok) { for (int i = 0; i < r.Length; i++) Written?.Invoke(i % 2 == 0 ? a : b, r[i], "calm"); return r; }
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

        // The conversation is over, or the player walked off. What is left of it a week later is written down while they go back to work.
        public void Stop()
        {
            turn++; var s = talk; talk = null; queue.Drop("turn"); queue.Drop("label"); if (s == null || W == null) return; var w = W; var me = Tour.me; if (me == null || s.turns.Count < 4) return; Drives.Spent(w, s.who, s.drive); if (!Awake || !Fluent || s.worried) return;
            var who = s.who; string text = string.Join("\n", s.turns.Where(t => t != Prompts.First(me.Short, who.Short)).Select(t => { if (t[0] != '{') return t; try { return who.Short + ": \"" + string.Join(" ", ((JArray)JObject.Parse(t)["say"]).Select(x => (string)x)) + "\""; } catch (Exception) { return ""; } }).Where(t => t != ""));
            queue.Add(new Ask { lane = Lane.Phone, key = "keep:" + who.id, before = now + 240, firstMs = 15000, totalMs = 20000, body = () => Prompts.Kept(model, false, who.Short + ", " + Direct.Job(who), me.Short, text), done = r =>
            {
                if (r.json == null) return; string keeps = ((string)r.json["keeps"] ?? "").Trim(), fact = ((string)r.json["fact"] ?? "").Trim(); int warmer = (int?)r.json["warmer"] ?? 0; bool Fine(string x) => x.Length > 8 && !Guard.never.Any(x.ToLowerInvariant().Contains) && Heard.Danger(x) == Risk.None;
                if (Fine(keeps)) Social.Remember(w, who, me.id, keeps, .28f + Math.Abs(warmer) * .14f, warmer * .4f); if (Fine(fact) && !who.memory.Any(m => m.kind == "fact" && m.what == fact)) { who.memory.Add(new Memo { t = w.t, who = me.id, what = fact, weight = .5f, kind = "fact", keep = true }); var old = who.memory.Where(m => m.kind == "fact" && m.who == me.id).OrderBy(m => m.t).ToList(); if (old.Count > 6) who.memory.Remove(old[0]); }
                var b = who.To(me.id); b.like = M.Clamp(b.like + M.Clamp(warmer, -2, 2) * .025f, -1, 1); log = "keeps: " + keeps + " | " + fact + " | " + warmer;
            } }, now);
        }
        public void Reset() { model = null; nextLook = 0; looking = false; state = "asleep"; }
    }
}
