using System;
using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // The phone. Threads that live their own life: they arrive at bad times, they notice when you have read them, they remember what you promised.
    // Every line is written here and works with no language model. "brief" says in one plain sentence what the message is about, so a model may reword it.
    public class Msg { public int t; public string from, brief, node; public bool mine, seen; public Duo text; public int seenAt; }

    public class Answer { public Duo text; public Way way; public float love; public string next; public int delay = 6; public Action<Phone> then; }

    public class Node
    {
        public string id, chain, brief, from; public Func<Phone, Duo> text; public List<Answer> answers = new List<Answer>();
        public int patience; public string ignored; public float hurt;                // patience: minutes before silence becomes an answer. hurt: what that silence costs
        public Func<Phone, bool> when; public int at0, at1; public float weight = 1; public int gap = 9; public bool once, home, crew; public Role[] of;   // when != null: may start by itself
    }

    public class Chain
    {
        public string id, node; public Duo name; public bool group; public List<Msg> log = new List<Msg>(); public int asked, read = -1, unread; public bool nudged;
        public Msg Last => log.Count > 0 ? log[log.Count - 1] : null;
    }

    public class Post { public int t; public string chain, node, from, brief; public Duo text; }                          // on its way

    // The person at home. Four ways of being hurt, five ways of living apart.
    public class Love
    {
        public string temper = "warm", life = "together", kid; public int gender = 1;  // 0 he, 1 she, 2 they
        public static readonly string[] Tempers = { "warm", "dry", "worried", "proud" }, Lives = { "together", "new", "child", "far", "road" };
    }

    public class Phone
    {
        public Road road; public World w => road.w; public Story story => road.story; public Person me => w.Player;
        public Dictionary<string, Chain> chains = new Dictionary<string, Chain>(); public List<Post> post = new List<Post>(); public Dictionary<string, int> sent = new Dictionary<string, int>(); public Love love = new Love();
        public int promise = -1, lastTalk = -9999, lastWord = -9999, sour;            // promise: when you said you would call. sour: days in a row it has been bad at home
        public event Action<Chain, Msg> Came;                                          // a message arrived
        public static readonly Dictionary<string, Node> Nodes = new Dictionary<string, Node>();

        public Phone(Road r)
        {
            road = r; void C(string id, string en, string fr, bool group = false) => chains[id] = new Chain { id = id, name = new Duo(en, fr), group = group };
            var p = me; string partner = p?.home.partner; if (partner != null) C("partner", partner, partner);
            C("tm", "TOUR — read it", "TOURNÉE — lisez", true); if (p == null || Craft.Plays(p)) C("band", "the idiots", "les abrutis", true); else C("band", "crew only (no singers)", "équipe seulement (sans chanteurs)", true); C("mum", "Mum", "Maman"); C("manager", "Judith (mgmt)", "Judith (mgmt)"); C("bank", "Your bank", "Votre banque"); C("network", "Your network", "Votre opérateur"); C("friend", "Bruno", "Bruno"); C("landlord", "Landlord", "Propriétaire"); C("horst", "Horst (bus)", "Horst (bus)"); if (p != null && p.role == Role.PromoterRep) chains["manager"].name = new Duo("Marc (agency)", "Marc (agence)");
        }

        // ---------------------------------------------------------------- what the game calls

        public int Unread => chains.Values.Sum(c => c.unread);
        public List<Answer> Answers(string chain) => chains.TryGetValue(chain, out var c) && c.node != null ? Nodes[c.node].answers : new List<Answer>();
        // The player opened a thread. The other side can see that.
        public void Read(string chain) { if (!chains.TryGetValue(chain, out var c)) return; c.unread = 0; if (c.read < 0 && c.node != null) c.read = w.t; foreach (var m in c.log) if (!m.mine) m.seen = true; }

        public void Reply(string chain, int i) { if (!chains.TryGetValue(chain, out var c) || c.node == null) return; var n = Nodes[c.node]; if (i < 0 || i >= n.answers.Count) return; Send(c, n.answers[i], null); }

        // Free words. The mind (or the player's tone) says what manner they have; the nearest written answer decides what they are worth.
        public void Write(string chain, Way tone, string words)
        {
            if (!chains.TryGetValue(chain, out var c)) return; var a = c.node == null ? null : Nodes[c.node].answers.OrderBy(x => x.way == tone ? 0 : (x.way == Way.Easy || x.way == Way.Selfish) == (tone == Way.Easy || tone == Way.Selfish) ? 1 : 2).FirstOrDefault();
            if (a != null) Send(c, a, new Duo(words, words)); else { Mine(c, new Duo(words, words)); if (chain == "partner") { Feel(tone == Way.Rash ? -.05f : .02f); lastWord = w.t; } }
        }

        // A promise tracked: "I'll call you at two."
        public void Promise(string clock) { int m = M.At(clock) - w.Minute; if (m < 20) m = 90; promise = w.t + m; }
        public void Talked(float good) { Feel(good); lastTalk = lastWord = w.t; promise = -1; if (me != null) { me.home.lastCall = w.t; me.home.missing = M.Clamp(me.home.missing - (good > 0 ? .2f : .02f)); } if (chains.TryGetValue("partner", out var c)) { c.node = null; c.unread = 0; } post.RemoveAll(p => p.chain == "partner"); if (good > .1f && w.R() < .5f) Send("partner", "you_again", w.R(20, 160)); }

        public bool Waiting(string chain, string node) => chains.TryGetValue(chain, out var c) && c.node != null && (c.node == node || node == "ghost" && c.node == "ok_dot");
        public Duo Said(string chain, string node) => chains.TryGetValue(chain, out var c) ? c.log.Where(m => m.node == node && w.t - m.t < 900).Select(m => m.text).LastOrDefault() : default;
        public Duo Last(string chain) => chains.TryGetValue(chain, out var c) ? c.log.Where(m => !m.mine).Select(m => m.text).LastOrDefault() : default;
        public void Get(string from, Duo text, string brief = null) => Drop(Of(from), from, text, brief);
        public Chain Of(string id) { if (!chains.TryGetValue(id, out var c)) { string n = w.people.TryGetValue(id, out var p) ? p.Short : id; chains[id] = c = new Chain { id = id, name = new Duo(n, n) }; } return c; }

        public Duo Hello()
        {
            float g = me.home.partnerMood; int m = w.Minute; bool late = m > M.At("23:30");
            if (late) return g > .5f ? ("Mm. ...No, it's all right. I was nearly asleep. Tell me something.", "Mm. ...Non, ça va. Je dormais presque. Raconte-moi un truc.") : ("It's late.", "Il est tard.");
            if (promise > 0 && w.t > promise + 25) return ("You said two o'clock. ...Go on. I'm here.", "T'avais dit quatorze heures. ...Vas-y. Je suis là.");
            if (g > .7f) return ("Hey, you! Wait, I'm turning the radio off. Okay. You.", "Hé, toi ! Attends, j'éteins la radio. Voilà. Toi."); if (g > .4f) return ("Hello. Where are you, then?", "Allô. T'es où, là ?"); return ("Yes?", "Oui ?");
        }

        // ---------------------------------------------------------------- the clock

        public void Tick()
        {
            if (me == null) return;
            for (int i = post.Count - 1; i >= 0; i--) if (post[i].t <= w.t) { var p = post[i]; if (!Awake(p.chain)) { p.t = w.t + (w.Minute < 420 ? 420 - w.Minute : 1860 - w.Minute) + w.R(5, 80); continue; } post.RemoveAt(i); if (p.node != null) Ask(p.chain, p.node); else Drop(Of(p.chain), p.from ?? p.chain, p.text, p.brief); }
            if (w.t % 5 != 0) return;
            foreach (var c in chains.Values.ToList())
            {
                // My own messages get read at the pace of a life: work, sleep, sulking.
                foreach (var m in c.log) if (m.mine && !m.seen && w.t >= m.seenAt && Awake(c.id)) m.seen = true;
                if (c.node == null) continue; var n = Nodes[c.node]; int since = w.t - c.asked;
                if (c.id == "partner" && c.read >= 0 && !c.nudged && w.t - c.read > 95 && love.temper == "worried" && Awake("partner")) { c.nudged = true; Feel(-.02f); Drop(c, "partner", ("I can see you've read it", "Je vois que t'as lu"), "They saw that the message was read and not answered."); }
                if (n.patience > 0 && since > n.patience) { c.node = null; Feel2(c, -n.hurt); if (n.ignored != null) Ask(c.id, n.ignored); }
            }
            if (promise > 0 && w.t > promise + 60 && chains.ContainsKey("partner")) { promise = -1; Feel(-.13f); Ask("partner", "promise"); }
            if (w.t % 15 == 0) Start();
        }

        bool Awake(string chain) { int m = w.Minute; return chain != "partner" && chain != "mum" || m > 420 && m < M.At("23:59"); }

        // Something begins by itself: pick what fits the hour, the state at home and the place on the route.
        void Start()
        {
            int m = w.Minute; if (story.now != null) return; bool after = road.phase == Phase.After;
            foreach (var g in Nodes.Values.Where(n => n.when != null && n.home == after && chains.ContainsKey(n.chain) && (n.from == null || n.from != me.id && w.people.ContainsKey(n.from) || after) && Fits(n) && m >= n.at0 && m < n.at1).GroupBy(n => n.chain).ToList())
            {
                var c = chains[g.Key]; if (c.node != null || post.Any(p => p.chain == c.id)) continue; int lately = c.log.Count(x => !x.mine && w.t - x.t < 720); int cap = c.id == "partner" ? 3 : c.id == "tm" ? 4 : c.id == "band" ? 3 : 1; if (lately >= cap || c.Last != null && w.t - c.Last.t < (c.group ? 45 : 110)) continue;
                var can = g.Where(n => !(sent.TryGetValue(n.id, out int at) && (n.once || w.t - at < n.gap * 1440)) && n.when(this)).ToList(); if (can.Count == 0) continue;
                var pick = can[0]; float r = w.R() * can.Sum(x => x.weight); foreach (var x in can) { r -= x.weight; if (r <= 0) { pick = x; break; } }
                // A window is filled about once, somewhere inside it; urgent ones (weight 9 and more) go at once.
                if (pick.weight >= 9 || w.R() < 15f / Math.Max(30, pick.at1 - m)) Ask(c.id, pick.id);
            }
        }

        // The band writes to the band, the crew to the crew; and some messages are for one trade only.
        bool Fits(Node n) { bool plays = Craft.Plays(me); if (n.of != null) return Array.IndexOf(n.of, me.role) >= 0; if (!plays && (n.chain == "manager" && !n.home && me.role != Role.TourManager || n.id == "video")) return false; return n.chain != "band" || n.home || (n.crew ? !plays : plays); }

        public void Send(string chain, string node, int delay) { if (chains.ContainsKey(chain)) post.Add(new Post { t = w.t + delay, chain = chain, node = node }); }

        void Ask(string chain, string node)
        {
            if (!chains.TryGetValue(chain, out var c) || !Nodes.TryGetValue(node, out var n)) return; var d = n.text(this); if (d.Empty) return;
            sent[node] = w.t; c.node = n.answers.Count > 0 || n.patience > 0 ? node : null; c.asked = w.t; c.read = -1; c.nudged = false; Drop(c, n.from ?? chain, d, n.brief); c.Last.node = node;
        }

        void Drop(Chain c, string from, Duo d, string brief)
        {
            var x = Fill(d); var m = new Msg { t = w.t, from = from, text = x, brief = brief }; c.log.Add(m); if (c.log.Count > 120) c.log.RemoveAt(0); c.unread++; Came?.Invoke(c, m);
        }
        Duo Fill(Duo d) { var m = new Moment { story = story, me = me, sit = null }; return new Duo(story.Fill(m, d.en, false), story.Fill(m, d.fr, true)); }
        void Mine(Chain c, Duo d) { c.log.Add(new Msg { t = w.t, from = me.id, mine = true, text = Fill(d), seenAt = w.t + (c.id == "partner" ? w.R(1, me.home.partnerMood > .4f ? 18 : 70) : w.R(1, 30)) }); }

        void Send(Chain c, Answer a, Duo? words)
        {
            if (a.text.en == "(call)") { c.unread = 0; c.node = null; if (!story.Open("call")) a.then?.Invoke(this); return; }
            Mine(c, words ?? a.text); c.unread = 0; c.node = null; if (c.id == "partner") { lastWord = w.t; Feel(a.love); } a.then?.Invoke(this); if (a.next != null) post.Add(new Post { t = w.t + a.delay + w.R(0, a.delay), chain = c.id, node = a.next });
        }
        float lost, won;                                                                     // what today has cost already: nobody falls out of love in an afternoon
        public void Feel(float d) { if (d < 0) { d = Math.Max(d, -Math.Max(.005f, .08f - lost)); lost -= d; } else { d = Math.Min(d, Math.Max(.005f, .2f - won)); won += d; } if (me?.home.partner != null) me.home.partnerMood = M.Clamp(me.home.partnerMood + d * (d > 0 ? 1.5f * (1.05f - me.home.partnerMood) : 1) * (d < 0 && love.temper == "proud" ? 1.25f : d < 0 && love.temper == "warm" ? .85f : 1)); }
        void Feel2(Chain c, float d) { if (d == 0) return; if (c.id == "partner") { Feel(d); me.strainInside = M.Clamp(me.strainInside + .02f); } }

        // Every night: distance does its work. A short word a day holds it; silence does not.
        public void Night()
        {
            lost = won = 0; if (me?.home.partner == null || road.phase == Phase.After) return; bool talk = w.t - lastTalk < 1440, word = w.t - lastWord < 1440; float g = me.home.partnerMood;
            float wear = road.phase == Phase.Wall ? 1.35f : 1; Feel(-wear * (talk ? .018f : word ? .03f : .04f)); me.home.partnerMood += (.5f - me.home.partnerMood) * .045f; sour = g < .2f ? sour + 1 : 0; if (promise > 0 && w.t > promise) promise = -1;
        }

        // How many bad days in a row it takes. Some people wait longer than others, and nobody waits for ever.
        public bool Ending => me?.home.partner != null && sour >= 6 + (love.temper == "warm" ? 6 : love.temper == "worried" ? 5 : love.temper == "dry" ? 3 : 0) + (love.life == "child" ? 7 : love.life == "road" ? 4 : love.life == "new" ? -2 : 0);

        // The state of things when the game begins: they waited up, and you were online at seven past two.
        public void LastNight()
        {
            if (!chains.TryGetValue("partner", out var c)) return; int t0 = w.t - w.Minute + 1440; void Old(int back, Duo d) => c.log.Add(new Msg { t = w.t - back, from = "partner", text = Fill(d), seen = true });
            Old(640, ("How was it?? Tell me everything", "Alors c'était comment ?? Raconte")); Old(372, ("I waited up a bit. Going to sleep. Hope it was a good one x", "J'ai attendu un peu. Je vais dormir. J'espère que c'était bien bisous")); post.Add(new Post { t = w.t - w.Minute + M.At("08:12"), chain = "partner", node = "ghost" });
        }

        // ================================================================ the written messages

        internal static Node N(string chain, string id, string brief, Func<Phone, Duo> text, int patience = 0, string ignored = null, float hurt = 0) { var n = new Node { id = id, chain = chain, brief = brief, text = text, patience = patience, ignored = ignored, hurt = hurt }; Nodes[id] = n; return n; }
        internal static Node N(string chain, string id, string brief, string en, string fr, int patience = 0, string ignored = null, float hurt = 0) => N(chain, id, brief, p => new Duo(en, fr), patience, ignored, hurt);
        static Duo By(Phone p, Duo warm, Duo dry, Duo worried, Duo proud) => p.love.temper == "dry" ? dry : p.love.temper == "worried" ? worried : p.love.temper == "proud" ? proud : warm;

        static Phone() { Partner(); Family(); Tour(); World_(); PhoneCrew.Write(); }

        static void Partner()
        {
            // The one that opens the game. Four people, the same hurt.
            N("partner", "ghost", "Hurt that you were online at 2:07 and did not answer last night's message. Wants to know they still count.", p => By(p,
                    ("You were online at 2:07. I'm not angry I just want to know if I still exist", "T'étais en ligne à 2h07. Je suis pas {P?fâché|fâchée|fâché} hein, je veux juste savoir si j'existe encore"),
                    ("2:07. Good film?", "2h07. Il était bien, le film ?"),
                    ("Hey did you get my message? You were online at 2:07 so I know nothing happened to you. Nothing happened to you right", "Hé t'as eu mon message ? T'étais en ligne à 2h07 donc je sais qu'il t'est rien arrivé. Il t'est rien arrivé hein"),
                    ("I saw 2:07. I won't write a second time. This is me not writing a second time.", "J'ai vu 2h07. J'écris pas deux fois. Là c'est moi qui n'écris pas deux fois.")), 150, "ok_dot", .1f)
                .A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.17f))
                .A("You're right. I saw it. I put the phone down and thought “tomorrow, properly”, and that's rubbish. I'll call you at 2, from the street, with my shoes on. You exist more than anything here.", "T'as raison. Je l'ai vu. J'ai posé le téléphone en me disant « demain, bien », et c'est nul. Je t'appelle à 14h, dans la rue, avec mes chaussures. T'existes plus que tout ce qu'il y a ici.", Way.Kind, .1f, "ghost_kind", p => p.Promise("14:00"))
                .A("sorry crazy night", "désolé{me?|e} nuit de fou", Way.Easy, -.05f, "ghost_short");
            N("partner", "ok_dot", "Still no answer. Closing up.", "ok.", "ok.", 420, null, .1f)
                .A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.13f))
                .A("I'm here. I've been a coward since this morning. Can I call you in an hour?", "Je suis là. Je fais {me?le lâche|la lâche} depuis ce matin. Je peux t'appeler dans une heure ?", Way.Kind, .07f, "ghost_kind", p => p.promise = p.w.t + 60)
                .A("what ok", "quoi ok", Way.Rash, -.1f, "cold_shoulder");
            N("partner", "ghost_kind", "Softened, keeps you to the promised call.", p => By(p, ("Okay. 2 o'clock then. Eat something before. Something that isn't bread", "Ok. 14h alors. Mange un truc avant. Un truc qui soit pas du pain"), ("Noted. I'll be the one with the phone", "C'est noté. Je serai la personne avec le téléphone"), ("Okay!! okay. Thank you. I'm not a police officer I promise", "Ok !! ok. Merci. Je suis pas de la police je te jure"), ("Fine. I like it when you say it like that.", "Bon. J'aime bien quand tu le dis comme ça.")));
            N("partner", "ghost_short", "Every night is a crazy night to you; that is the problem.", p => By(p, ("They're all crazy my love. That's sort of the thing", "Elles sont toutes folles mon amour. C'est un peu ça le truc"), ("I'm sure", "J'en doute pas"), ("Okay. Are you okay though?", "Ok. Mais toi ça va ?"), ("👍", "👍")), 300, null, .03f)
                .A("You're right. How was your day yesterday? Really.", "T'as raison. C'était comment, toi, hier ? Vraiment.", Way.Kind, .08f, "their_day").A("I'm working", "Je bosse", Way.Rash, -.08f, "cold_shoulder");
            N("partner", "cold_shoulder", "Ends the conversation politely.", "Have a good show", "Bon concert");
            N("partner", "their_day", "Tells an ordinary day, pleased to be asked.", p => Life(p, ("Long. The boiler's dead again, I showered at the pool and a child asked me if I lived there. Ask me tomorrow too", "Longue. La chaudière est encore morte, je me suis {P?douché|douchée|douché} à la piscine et un gosse m'a demandé si j'habitais là. Demande-moi demain aussi"), ("I told my sister about you. She asked for a photo. I realised I've only got ones where you're asleep", "J'ai parlé de toi à ma sœur. Elle voulait une photo. J'en ai que où tu dors"), ("{kid} has a nose bleed, a school play and a new best friend called Jean-Michel who may be a snail", "{kid} a saigné du nez, a un spectacle à l'école et un meilleur ami qui s'appelle Jean-Michel et qui est peut-être un escargot"), ("The train was forty minutes late and I thought: like you. Then I missed you, which was annoying", "Le train avait quarante minutes de retard et j'ai pensé : comme toi. Après tu m'as manqué, c'était pénible"), ("Fine. I found my old tour pass in a coat. I sat on the floor with it for a bit", "Ça va. J'ai retrouvé mon vieux pass dans un manteau. Je suis {P?resté|restée|resté} par terre avec un moment")));
            N("partner", "promise", "You promised to call and did not.", p => By(p, ("You said you'd call. I had the phone in the bathroom with me like an idiot", "T'avais dit que t'appelais. J'avais le téléphone avec moi dans la salle de bains comme {P?un idiot|une idiote|un idiot}"), ("2 o'clock in which country", "14h dans quel pays"), ("You didn't call, is everything ok? I'm sure everything's ok", "T'as pas appelé, tout va bien ? Je suis {P?sûr|sûre|sûr} que tout va bien"), ("Don't promise next time. It's simpler.", "Promets pas, la prochaine fois. C'est plus simple.")), 400, null, .08f)
                .A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.08f)).A("I forgot. No excuse. I'm sorry.", "J'ai oublié. Pas d'excuse. Pardon.", Way.Kind, .06f, "thaw").A("It got mad here", "C'était la folie ici", Way.Easy, -.06f, "cold_shoulder");
            N("partner", "thaw", "Accepts the apology, tired.", p => By(p, ("Okay. Thank you for not saying it was mad there", "Ok. Merci de pas avoir dit que c'était la folie"), ("Apology received at 14 hundred hours", "Excuses reçues à quatorze heures zéro zéro"), ("It's ok. It's ok. Sleep a bit", "C'est pas grave. C'est pas grave. Dors un peu"), ("Good. Now we don't talk about it.", "Bien. Maintenant on n'en parle plus.")));
            N("partner", "you_again", "Warm after a good call.", "That was nice. You sounded like you", "C'était bien. J'ai retrouvé ta voix");

            // Things that begin by themselves.
            N("partner", "cat", "A small good thing from home: the neighbour's cat slept on your hoodie.", p => Life(p, ("The neighbour's cat came in again and slept on your hoodie. I let him", "Le chat du voisin est revenu, il a dormi sur ton sweat. J'ai laissé faire"), ("Is it normal that I looked up {city} on a map to see if it's further than yesterday. It's further", "C'est normal que j'aie regardé {city} sur une carte pour voir si c'est plus loin qu'hier. C'est plus loin"), ("{kid} drew the bus. You're the biggest person in it. There's also a horse driving", "{kid} a dessiné le bus. C'est toi le plus grand dedans. Y a aussi un cheval qui conduit"), ("There's a train to {hometown} every hour from here. I'm only saying", "Y a un train pour {hometown} toutes les heures depuis chez moi. Je dis ça"), ("Day {n}. If I remember right somebody's just started chewing too loudly. Breathe", "Jour {n}. Si je me souviens bien quelqu'un vient de commencer à mâcher trop fort. Respire")), 600, null, .015f)
                .A("Send a photo. Now. This is an emergency.", "Une photo. Tout de suite. C'est une urgence.", Way.Kind, .05f, "photo").A("Ha", "Ha", Way.Easy, .01f).By(M.At("10:30"), M.At("17:30"), p => p.me.home.partnerMood > .5f, 3, 8);
            N("partner", "photo", "Sends a silly photo.", "(a photo, blurred, mostly ear)", "(une photo, floue, surtout une oreille)");
            N("partner", "before_six", "Asks you to call before six. Says it is nothing serious; it is something.", "Can you call before 6? Nothing serious. Well. Call me", "Tu peux appeler avant 18h ? Rien de grave. Enfin. Appelle", 130, "was_nothing", .08f)
                .A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.14f)).A("Give me 20 minutes and I'm yours", "Laisse-moi 20 minutes et je suis à toi", Way.Kind, .03f, null, p => p.promise = p.w.t + 25).A("Can it wait till after the show?", "Ça peut attendre après le concert ?", Way.Selfish, -.04f, "was_nothing").By(M.At("15:20"), M.At("17:00"), p => p.road.Day > 4, 1.2f, 12);
            N("partner", "was_nothing", "It was about a decision; they made it alone.", "Never mind. I decided on my own. It's fine, it had to be today", "Laisse. J'ai décidé {P?tout seul|toute seule|tout seul}. C'est pas grave, fallait que ce soit aujourd'hui", 500, null, .04f)
                .A("What was it? I want to know.", "C'était quoi ? Je veux savoir.", Way.Kind, .06f, "decided").A("ok great", "ok super", Way.Easy, -.05f);
            N("partner", "decided", "Explains what it was.", "The job in Rennes. I said no. I wanted somebody to tell me I was allowed to say no. My sister did it", "Le boulot à Rennes. J'ai dit non. Je voulais que quelqu'un me dise que j'avais le droit de dire non. Ma sœur l'a fait");
            N("partner", "waited", "Waited up; going to sleep.", "I waited up a bit. Going to sleep. Hope it was a good one x", "J'ai attendu un peu. Je vais dormir. J'espère que c'était bien bisous", 700, "ghost2", .05f)
                .A("Just out. It was good. There was a kid with braces who knew every word. You'd have liked her. Sleep. I'll call at noon", "Je sors. C'était bien. Y avait une gamine avec un appareil dentaire qui connaissait tout. Elle t'aurait plu. Dors. Je t'appelle à midi", Way.Kind, .07f, "morning_x", p => p.promise = p.w.t - p.w.Minute + 1440 + 720).A("Good night x", "Bonne nuit x", Way.Easy, .03f).By(M.At("00:20"), M.At("00:58"), p => p.w.t - p.lastWord > 600 && p.me.home.partnerMood > .28f, 9, 3);
            N("partner", "ghost2", "Read last night, not answered.", p => By(p, ("Morning. You read it at least", "Salut. Tu l'as lu, au moins"), ("The two little ticks say hi", "Les deux petites coches te saluent"), ("Morning! Still nothing. I'm being normal about it", "Coucou ! Toujours rien. Je le vis très normalement"), ("...", "...")), 300, null, .06f)
                .A("I was already asleep with the phone on my face. Sorry. Tell me about today", "Je dormais déjà, le téléphone sur la figure. Pardon. Raconte-moi aujourd'hui", Way.Kind, .06f, "their_day").A("Fell asleep", "Je me suis {me?endormi|endormie}", Way.Easy, -.02f);
            N("partner", "morning_x", "Woke to your message.", "Woke up to that. Good way to wake up. You can do that again", "Je me suis {P?réveillé|réveillée|réveillé} avec ça. C'est bien, comme réveil. Tu peux recommencer");
            N("partner", "the_wall_msg", "Week three. Told a story to the wall because you were just finishing load-out.", "I told a whole story to the wall yesterday because you were “just finishing load-out”", "Hier j'ai raconté toute ma journée au mur parce que tu « finissais juste le load-out »", 300, null, .1f)
                .A("Tell it to me now. I'm sitting down. I'm not doing anything else.", "Raconte-la-moi maintenant. Je suis {me?assis|assise}. Je fais rien d'autre.", Way.Kind, .1f, "their_day").A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.15f)).A("I can't be in two places", "Je peux pas être à deux endroits", Way.Rash, -.12f, "cold_shoulder").By(M.At("11:00"), M.At("18:00"), p => p.road.Day > 14 && p.me.home.partnerMood < .7f, 4, 60, true);
            N("partner", "plans", "Three days before home: keep the first two days free.", "Don't plan anything the first two days. I mean it. Not even the studio", "Prévois rien les deux premiers jours. Je suis {P?sérieux|sérieuse|sérieux}. Même pas le studio", 900, null, .05f)
                .A("Nothing. Two days. I'll be the thing on the sofa", "Rien. Deux jours. Je serai la chose sur le canapé", Way.Kind, .08f, "photo").A("There's maybe a rehearsal on the second", "Y a peut-être une répète le deuxième", Way.Rash, -.13f, "cold_shoulder").By(M.At("12:00"), M.At("20:00"), p => p.road.phase == Phase.Last && p.me.home.partnerMood > .3f, 9, 90, true);
            N("partner", "coming", "Is thinking of coming to a show.", "What if I came. Saturday. I'd be very quiet and take up very little room", "Et si je venais. Samedi. Je ferais pas de bruit et je prendrais très peu de place", 700, "never_mind_trip", .08f)
                .A("Come. Come come come. I'll find you a hotel with a door", "Viens. Viens viens viens. Je te trouve un hôtel avec une porte", Way.Kind, .14f, "ticket", p => { p.road.Pay(p.me, -70); p.story.flags["partner_visit"] = p.w.t; }).A("It's a weird week. Maybe the next one?", "C'est une semaine bizarre. La prochaine peut-être ?", Way.Easy, -.1f, "never_mind_trip").By(M.At("12:00"), M.At("21:00"), p => p.road.Day > 11 && p.road.Day < 26 && p.me.home.partnerMood > .45f, 2, 60, true);
            N("partner", "never_mind_trip", "Drops the idea of visiting.", "No no it was just an idea", "Non non c'était juste une idée");
            N("partner", "ticket", "Has bought the ticket.", "Bought it. Non-refundable, like me", "C'est acheté. Non remboursable, comme moi");
            N("partner", "ice", "Things are bad. Wants a real conversation, not a text.", p => By(p, ("I don't recognise us at the moment. I'm not saying it to hurt you. When are you alone?", "Je nous reconnais pas en ce moment. Je dis pas ça pour te faire mal. T'es {me?seul|seule} quand ?"), ("We should talk. Not by thumb.", "Faut qu'on parle. Pas avec les pouces."), ("I'm scared of calling you now. That's new. I wanted you to know that", "J'ai peur de t'appeler, maintenant. C'est nouveau. Je voulais que tu le saches"), ("I'm tired of being the one who's fine with it.", "J'en ai marre d'être la personne que ça dérange pas.")), 500, null, .1f)
                .A("(call)", "(appeler)", Way.Honest, 0, null, p => p.Talked(.16f)).A("You're right. Tonight, after midnight, I'm alone and I'm yours. I'm scared too.", "T'as raison. Ce soir après minuit, je suis {me?seul|seule} et je suis à toi. J'ai peur aussi.", Way.Kind, .09f, "thaw", p => p.Promise("00:30")).A("Not now please", "Pas maintenant stp", Way.Rash, -.1f, "cold_shoulder").By(M.At("10:00"), M.At("22:00"), p => p.me.home.partnerMood < .27f, 9, 6);
        }

        static Duo Life(Phone p, Duo together, Duo fresh, Duo child, Duo far, Duo road) => p.love.life == "new" ? fresh : p.love.life == "child" ? child : p.love.life == "far" ? far : p.love.life == "road" ? road : together;

        static void Family()
        {
            N("mum", "eating", "Asks whether you eat and where you are.", p => p.road.Stop.country == "France" ? new Duo("Hello darling are you eating properly. Your cousin says you're in {city}. You didn't say you were in {city}", "Coucou mon cœur tu manges bien ? Ta cousine dit que tu es à {city}. Tu m'as pas dit que tu étais à {city}") : new Duo("Hello darling are you eating properly. Where are you now. On the news they say it's cold {incountry}", "Coucou mon cœur tu manges bien ? Tu es où là ? Ils disent aux infos qu'il fait froid {incountry}"), 1400, null, 0)
                .A("Yes mum, {city}. I'm eating. There was soup", "Oui maman, {city}. Je mange. Y avait de la soupe", Way.Kind, 0, "soup", p => p.me.home.missing = M.Clamp(p.me.home.missing - .04f)).A("All good mum x", "Tout va bien maman x", Way.Easy, 0, null).By(M.At("07:50"), M.At("10:30"), p => true, 2, 8);
            N("mum", "soup", "Pleased about soup.", "Soup is good. What kind", "C'est bien la soupe. Quelle soupe");
            N("mum", "video", "Watched a video of the show.", "I watched the video. It's very loud but you look happy. Stand up straight", "J'ai regardé la vidéo. C'est très fort mais tu as l'air {me?content|contente}. Tiens-toi {me?droit|droite}", 1400)
                .A("I'll stand up straight in {tomorrow}", "Je me tiendrai {me?droit|droite} à {tomorrow}", Way.Joke, 0, null, p => p.me.mood = M.Clamp(p.me.mood + .02f)).A("Thanks mum", "Merci maman", Way.Easy, 0, null).By(M.At("12:00"), M.At("19:00"), p => p.road.Day > 4, 1, 14);
            N("mum", "neighbour", "News of people you barely remember.", "Madame Picard's son has bought a caravan. You remember him. He bit you", "Le fils de madame Picard a acheté une caravane. Tu te souviens de lui. Il t'avait {me?mordu|mordue}").By(M.At("14:00"), M.At("18:00"), p => p.road.Day > 6, 1, 20);
            N("mum", "ice_dad", "Dad has seen the weather forecast.", "Your father says there's black ice {incountry}. He says tell the driver to go easy. He's standing behind me", "Ton père dit qu'il y a du verglas {incountry}. Il dit : dis au chauffeur d'y aller mollo. Il est derrière moi").By(M.At("17:00"), M.At("21:00"), p => p.road.Day > 2 && p.road.Stop.country != "France", 1, 25);
        }

        static void Tour()
        {
            // The tour manager's group. Dry, exact, and never answered enough.
            N("tm", "tm_morning", "Where things are today.", p => p.road.Stop.kind == "off" ? new Duo("Day off. Rooms when they're ready, which is not now. Bus is locked. I'm not here", "Jour off. Les chambres quand elles seront prêtes, donc pas maintenant. Le bus est fermé. Je suis pas là") : p.road.Pick(p.road.Day, new Duo("Morning. {venue}. Showers: {showers}. Hot water is limited so don't write an album in there. Wifi on the door", "Salut. {venue}. Douches : {showers}. Peu d'eau chaude donc composez pas l'album dedans. Wifi sur la porte"), new Duo("Morning. {venue}. Load-in was at 10. To those who were there: thank you. To the others: there's coffee", "Salut. {venue}. Load-in à 10h. À ceux qui y étaient : merci. Aux autres : y a du café"), new Duo("Morning. {city}. The good toilet is not the one with the queue. That's all I'll say", "Salut. {city}. Les bonnes toilettes, c'est pas celles avec la queue. J'en dis pas plus"), new Duo("Morning. Day {n}. Everything is on the day sheet. EVERYTHING is on the day sheet", "Salut. Jour {n}. Tout est sur la feuille de route. TOUT est sur la feuille de route"))).From("nadia").By(M.At("09:20"), M.At("10:40"), p => p.road.Day != 3, 9, 1);
            N("tm", "tm_paris", "Where things are today, first morning in Paris.", "Morning. Dressing room downstairs, shower on the left. One shower. Hot water is limited so don't write an album in there. Wifi on the door", "Salut. Loge en bas, douche à gauche. Une douche. Peu d'eau chaude donc composez pas l'album dedans. Wifi sur la porte").From("nadia").By(M.At("10:00"), M.At("10:20"), p => p.road.Day == 3, 9, 90);
            N("tm", "tm_paris2", "Load-in is done.", "Load-in done, 11:20. To those who were there: thank you. To the others: there's coffee upstairs", "Load-in fini, 11h20. À ceux qui y étaient : merci. Aux autres : y a du café en haut").From("nadia").By(M.At("11:15"), M.At("11:50"), p => p.road.Day == 3, 9, 90);
            N("tm", "tm_list", "The guest list is closed.", "Guest list closed. It's still closed. It will be closed all night", "Guest list fermée. Toujours fermée. Elle sera fermée toute la soirée").From("nadia").By(M.At("18:50"), M.At("19:30"), p => p.road.Stop.kind == "club", 3, 5);
            N("tm", "tm_wheels", "Bus call is the time the wheels turn.", p => p.road.Pick(p.road.Day, new Duo("Bus call 01:00. That's wheels, not shoes", "Départ 01h00. À une heure on roule, on cherche pas ses pompes"), new Duo("01:00. I count at 00:50. I count bodies, not messages", "01h00. Je compte à 00h50. Je compte les corps, pas les messages"), new Duo("{km} km tonight. Horst says shoes. I say teeth", "{km} km cette nuit. Horst dit : les chaussures. Moi je dis : les dents"))).From("nadia").By(M.At("23:50"), M.At("00:30"), p => p.road.Stop.kind == "club" && p.road.Tonight.kind != "home", 9, 3);
            N("tm", "tm_coffee", "Private: come for a coffee, no agenda.", "You good? Come get a coffee when you're up, no agenda", "Ça va toi ? Passe prendre un café quand t'es {me?levé|levée}, rien de spécial", 700)
                .A("On my way. Bringing the good biscuits", "J'arrive. J'apporte les bons biscuits", Way.Kind, 0, null, p => { p.me.strainInside = M.Clamp(p.me.strainInside - .08f); p.road.Toward("nadia", p.me, .05f, .02f, .08f); }).A("I'm fine!", "Ça va !", Way.Easy, 0, null).From("nadia").By(M.At("09:30"), M.At("11:30"), p => p.road.Of(p.me).low >= 2 && p.w.people.ContainsKey("nadia") && p.w.people["nadia"].To(p.me.id).like > 0, 9, 9);

            // The band chat: each in their own voice.
            void B(string who, string id, string brief, string en, string fr, string a, string b, Func<Phone, Person, bool> f = null, float weight = 1) => N("band", id, brief, en, fr).From(who).By(M.At(a), M.At(b), p => p.w.people.TryGetValue(who, out var x) && x.onTour && x.here && !x.isPlayer && (f == null || f(p, x)), weight, 16);
            B("kevin", "k_awake", "Awake at night in the bunk opposite.", "you awake", "tu dors", "02:40", "04:40"); B("kevin", "k_snore", "Someone is snoring.", "who is snoring. if it's the driver we have a problem", "c'est qui qui ronfle. si c'est le chauffeur on a un problème", "02:40", "04:40");
            B("kevin", "k_wc", "Has found a good toilet.", "Found a toilet. Through the kitchen, left at the freezer. Marble. MARBLE", "Trouvé des chiottes. Par la cuisine, à gauche au congélo. Du marbre. DU MARBRE", "09:30", "12:30", (p, x) => p.road.Day > 3); B("kevin", "k_fast", "Denies having played fast.", "i wasn't fast you were slow", "j'étais pas speed vous étiez à la bourre", "23:00", "00:50"); B("kevin", "k_kid", "Photo of his daughter.", "(a photo: a small girl playing saucepans, good posture)", "(une photo : une petite fille à la casserole, très bonne tenue)", "18:00", "21:00", (p, x) => x.home.partnerMood > .5f);
            B("theo", "t_vac", "Voice resting; asks you to stop someone vacuuming.", "(from one metre away) tell them to stop vacuuming", "(à un mètre de toi) dis-leur d'arrêter l'aspi", "09:30", "12:00", (p, x) => x.body.voice < .75f, 2); B("theo", "t_list", "Wants to drop a song.", "we're not doing the slow one. don't discuss it. discuss it if you must", "on fait pas la lente. discutez pas. discutez si vous voulez", "15:30", "19:00"); B("theo", "t_good", "Rare praise.", "that was good. i'll deny it", "c'était bien. je nierai", "22:50", "00:30", (p, x) => x.mood > .6f, 2);
            B("malik", "m_food", "Restaurant review of a petrol station.", "gas station sushi update: nobody dead. morale high", "sushi de station-service, le point : aucun mort. moral excellent", "14:00", "23:00", (p, x) => x.mood > .5f); B("malik", "m_sign", "A photo of a funny sign.", "(a photo of a sign: PLEASE DO NOT) that's it. that's the whole sign", "(une photo de panneau : MERCI DE NE PAS) c'est tout. c'est le panneau en entier", "11:00", "18:00"); B("malik", "m_riff", "A riff at four in the morning.", "wrote a riff. it's either genius or it's the washing machine", "j'ai un riff. soit c'est du génie soit c'est la machine à laver", "13:00", "20:00"); B("malik", "m_quiet", "Unusually serious.", "hey. love you lot. that's all. idiots", "hé. je vous aime. c'est tout. abrutis", "00:30", "03:30", (p, x) => p.road.Day > 9 && p.road.Day < 17, 2);
            B("sacha", "s_pd", "Per diems are ready.", "Per diems are in the envelopes. The envelopes have names. The names are correct. Sign the sheet.", "Les défraiements sont dans les enveloppes. Les enveloppes ont des noms. Les noms sont justes. Signez la feuille.", "12:00", "15:00", (p, x) => p.road.Day % 7 == 3, 9); B("sacha", "s_shoe", "Found a shoe.", "One shoe. Left foot. 43. Galley. I'm not asking.", "Une chaussure. Pied gauche. 43. Cuisine du bus. Je pose pas de question.", "09:00", "13:00"); B("sacha", "s_fact", "A fact.", "We have now eaten 61 kilos of cheese. I estimated low.", "On en est à 61 kilos de fromage. Estimation basse.", "14:00", "22:00", (p, x) => p.road.Day > 12);
            B("ruben", "r_food", "Hungry.", "is anyone going to finish that", "quelqu'un finit ça ?", "13:00", "15:30", null, 2); B("ruben", "r_lost", "Lost something.", "has anyone seen my phone. oh", "quelqu'un a vu mon téléphone. ah", "10:00", "20:00"); B("ruben", "r_where", "Lost in town.", "i'm by the big church. no the other big church", "je suis devant la grande église. non l'autre grande église", "12:00", "14:20", (p, x) => p.road.Stop.kind != "off"); B("ruben", "r_nobody", "Made a mistake on stage.", "nobody heard that right", "personne a entendu hein", "22:45", "23:50");
        }

        static void World_()
        {
            // After the tour: the same people, in kitchens.
            N("tm", "h_tm", "The day after the last show: is everybody home?", "Everybody home? Answer with a word. ... It's 11:00 and nobody told me where the coffee is", "Tout le monde est rentré ? Un mot suffit. ... Il est 11h et personne m'a dit où est le café").A("Home", "Maison", Way.Kind, 0).A("Wheels in 8", "On roule dans 8", Way.Joke, 0).From("nadia").By(M.At("10:55"), M.At("11:40"), p => p.road.After == 1, 9, 90).Home();
            N("band", "h_kevin", "Photo of his daughter's saucepan drum kit.", "(a photo: a drum kit made of saucepans, correctly set up) she's tighter than me", "(une photo : une batterie de casseroles, montée dans les règles) elle est plus en place que moi").From("kevin").By(M.At("10:00"), M.At("18:00"), p => p.road.After >= 2 && p.road.arcs.ContainsKey("kevin"), 2, 90).Home();
            N("band", "h_ruben", "Ate at a table with nobody else and it was strange.", "ate lunch alone. left a chair for each of you. my mum took a photo", "mangé seul ce midi. j'ai mis une chaise pour chacun de vous. ma mère a pris une photo").From("ruben").By(M.At("13:00"), M.At("16:00"), p => p.road.After >= 3 && p.road.arcs.ContainsKey("ruben"), 2, 90).Home();
            N("band", "h_malik", "Set an alarm for soundcheck by mistake.", "my alarm just went off. it said SOUNDCHECK. i stood up", "mon réveil vient de sonner. ça disait BALANCE. je me suis levé").From("malik").By(M.At("14:30"), M.At("15:00"), p => p.road.After >= 2 && p.road.arcs.ContainsKey("malik"), 9, 90).Home();
            N("friend", "h_friend", "Dinner, for real this time.", "You back? Friday, our place. Julie's cooking. No guest list", "T'es {me?rentré|rentrée} ? Vendredi, à la maison. Julie cuisine. Pas de guest list", 900).A("I'll be there. I'll bring bread. I'm good at bread now", "Je viens. J'apporte le pain. Je suis {me?devenu bon|devenue bonne} en pain", Way.Kind, 0, null, p => { p.me.mood = M.Clamp(p.me.mood + .06f); p.me[Need.Company] -= .3f; }).A("Next week maybe? I'm wrecked", "La semaine prochaine peut-être ? Je suis {me?rincé|rincée}", Way.Easy, 0).By(M.At("12:00"), M.At("19:00"), p => p.road.After >= 4, 4, 90).Home();
            N("manager", "mg_soft", "Tomorrow's ticket count is low; asks for a post.", "Tomorrow is soft. {soldnext}. Don't worry. Could you guys do a post", "Demain c'est mou. {soldnext}. Pas de panique. Vous pouvez faire un post ?", 800)
                .A("On it. Something stupid with the drummer", "Je m'en occupe. Un truc débile avec la batterie", Way.Work, 0, null, p => { p.road.Tonight.sold = Math.Min(p.road.Tonight.cap, p.road.Tonight.sold + 24); p.road.name += .01f; }).A("👍", "👍", Way.Easy, 0, null).By(M.At("11:30"), M.At("17:00"), p => p.road.Tonight.kind == "club" && p.road.Tonight.sold < p.road.Tonight.cap * .5f, 4, 6);
            N("manager", "mg_vertical", "The label wants video from the bus.", "Label wants vertical video from the bus. Something real but not too real", "Le label veut de la vidéo verticale dans le bus. Du vrai mais pas trop vrai", 1200).A("Here's Horst cleaning the stairs. In silence. Two minutes.", "Voilà Horst qui nettoie l'escalier. En silence. Deux minutes.", Way.Joke, 0, "mg_viral").A("Tomorrow", "Demain", Way.Easy, 0, null).By(M.At("09:30"), M.At("12:30"), p => p.road.Day > 5, 1, 40);
            N("manager", "mg_viral", "They loved it.", "They want more Horst", "Ils veulent plus de Horst");
            N("manager", "mg_fest", "Secret good news: a main stage festival slot, early.", "Don't tell the others yet. We got the festival. Main stage, 14:10. I know. 14:10", "Dis rien aux autres. On a le festival. Grande scène, 14h10. Je sais. 14h10", 900).A("I'm telling them in four minutes", "Je leur dis dans quatre minutes", Way.Social, 0, null, p => { foreach (var x in p.w.people.Values.Where(x => x.party == Party.Band)) x.mood = M.Clamp(x.mood + .08f); p.me.mood = M.Clamp(p.me.mood + .06f); }).A("My lips are sealed", "Je suis une tombe", Way.Quiet, 0, null).By(M.At("12:00"), M.At("16:00"), p => p.road.Day > 12 && p.road.Day < 24, 2, 90, true);
            N("manager", "mg_merch", "Merch did well last night.", "Merch did 14 a head last night, that's rent for the trailer. Good work", "Le merch a fait 14 par tête hier, ça paie la remorque. Bien joué").By(M.At("11:00"), M.At("14:00"), p => p.road.perHead > 11.5f, 3, 12);

            // The guest-list friend, in three acts.
            N("friend", "fr_ask", "An old friend wants two places tonight. Does not remember the band's name.", "Yooo you're in {city} tonight!! can you get me and Julie in? she loves you guys (what's the band name again)", "Yooo t'es à {city} ce soir !! tu peux nous mettre Julie et moi ? elle adore (c'est quoi le nom du groupe déjà)", 120, "fr_door")
                .A("List's shut. I'm sorry. It's 24 euros and I'll owe you the beer", "La liste est fermée. Désolé{me?|e}. C'est 24 euros et je te dois la bière", Way.Honest, 0, "fr_fine").A("I'll buy you two. Be on time.", "Je vous en paie deux. Soyez à l'heure.", Way.Kind, 0, "fr_love", p => p.road.Pay(p.me, -48)).A("I'll beg the tour manager", "Je vais supplier la régie", Way.Social, 0, "fr_love", p => p.road.Toward("nadia", p.me, -.02f, -.06f, 0, .05f)).A("I'll use the crew's plus-one", "Je prends l'invit de la technique", Way.Selfish, 0, "fr_love", p => p.road.Crewed(p.me, -.05f, -.1f)).By(M.At("17:40"), M.At("19:00"), p => p.road.Stop.friends && p.road.Stop.kind == "club", 9, 4);
            N("friend", "fr_door", "At the door, no name on the list, nine minutes before the show.", "Bro we're at the door they don't have my name", "Frère on est à l'entrée ils ont pas mon nom", 600).A("(send someone)", "(envoyer quelqu'un)", Way.Kind, 0, "fr_love", p => p.road.Toward("nadia", p.me, -.03f, -.07f, 0, .06f)).A("I'm on stage in nine minutes. Buy a ticket. I love you", "Je joue dans neuf minutes. Achète un billet. Je t'aime", Way.Honest, 0, "fr_fine");
            N("friend", "fr_fine", "A bit hurt, comes anyway or not.", "ha ok no worries. Another time", "ah ok pas de souci. Une autre fois"); N("friend", "fr_love", "Over the moon.", "LEGEND. Julie's crying. What's the name of the band tho", "LÉGENDE. Julie pleure. C'est quoi le nom du groupe par contre");
            N("friend", "fr_after", "The day after: loved it, found you tired, means it about dinner.", "That was insane man. You looked tired though. Come eat at home when you're back, really", "C'était dingue. T'avais l'air {me?crevé|crevée} par contre. Viens manger à la maison en rentrant, vraiment").By(M.At("10:00"), M.At("15:00"), p => p.sent.ContainsKey("fr_ask") && p.w.t - p.sent["fr_ask"] > 700 && p.w.t - p.sent["fr_ask"] < 1500, 9, 4);

            N("bank", "bk_minus", "The account is overdrawn; a payment was refused.", "Your balance is {euros} EUR. A payment has been refused", "Votre solde est de {euros} EUR. Un prélèvement a été rejeté").By(M.At("08:00"), M.At("18:00"), p => p.road.euros < 0, 9, 7);
            N("bank", "bk_odd", "Fraud check on a payment abroad.", "Unusual activity: 41.20 {incountry}. Was this you? Reply 1 for yes", "Opération inhabituelle : 41,20 {incountry}. C'était vous ? Répondez 1 pour oui", 300, "bk_block").A("1", "1", Way.Work, 0, null).By(M.At("11:00"), M.At("22:00"), p => p.road.Day > 3 && p.road.Stop.country != "France", 1, 30);
            N("bank", "bk_block", "Card blocked for safety.", "For your security your card has been blocked. Please visit your branch", "Pour votre sécurité votre carte a été bloquée. Merci de vous rendre en agence");
            N("network", "nw", "Roaming outside the plan.", "Welcome to {country}! You have used 80% of your data outside the plan", "Bienvenue : {country} ! Vous avez utilisé 80 % de vos données hors forfait").By(M.At("06:00"), M.At("12:00"), p => p.road.Stop.country == "Switzerland" || p.road.Stop.country == "United Kingdom", 9, 12);
            N("landlord", "ll", "Wants someone at home on Tuesday for the boiler.", "Hello, someone needs to be there Tuesday for the boiler. Can you confirm", "Bonjour, il faut quelqu'un mardi pour la chaudière. Vous confirmez ?", 1200).A("(ask at home first)", "(demander d'abord à la maison)", Way.Kind, 0, null, p => p.Feel(.02f)).A("Yes no problem!", "Oui pas de souci !", Way.Selfish, 0, null, p => p.Feel(-.06f)).By(M.At("07:50"), M.At("08:40"), p => p.road.Date.Day == 1, 9, 20);
            N("horst", "h_bus", "Where the bus is and when he is back.", "The bus is where the bus is. 23:30 I am back. Who has left a yoghurt in the stairs", "Le bus est où est le bus. 23h30 je suis là. Qui a laissé un yaourt dans l'escalier").By(M.At("16:00"), M.At("19:00"), p => p.road.Stop.kind == "club", 1, 11);
        }
    }

    static class NodeWords
    {
        public static Node For(this Node n, params Role[] r) { n.of = r; return n; }
        public static Node Crew(this Node n) { n.crew = true; return n; }
        public static Node A(this Node n, string en, string fr, Way way, float love, string next = null, Action<Phone> then = null) { n.answers.Add(new Answer { text = new Duo(en, fr), way = way, love = love, next = next, then = then }); return n; }
        public static Node Home(this Node n) { n.home = true; return n; }
        public static Node From(this Node n, string who) { n.from = who; return n; }
        public static Node By(this Node n, int a, int b, Func<Phone, bool> when, float weight, int gap, bool once = false) { n.at0 = a; n.at1 = b; n.when = when; n.weight = weight; n.gap = gap; n.once = once; return n; }
    }
}
