using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;

namespace DS
{
    // Messages for a day with no writer behind it: what the night left, and what the day brings. Story turns this off with Phone.autoStory = false.
    static class PhoneStory
    {
        class Plan { public int at; public string from, en, fr; public string[] re, rf; public Func<bool> when; }
        static List<Plan> plans; static World of;
        static Person Me => Tour.me; static bool Pair => Me.home.partner != null; static bool Hurt => Pair && Me.home.partnerMood < .55f;

        static Plan P(string at, string from, string en, string fr, string re = null, string rf = null, Func<bool> when = null, bool eve = false) => new Plan { at = M.At(at) - (eve ? 1440 : 0), from = from, en = en, fr = fr, re = re?.Split('|'), rf = rf?.Split('|'), when = when };

        static List<Plan> Write() => new List<Plan>
        {
            // the night before
            P("18:20", "partner", "Good luck tonight. Call me after, even late", "Bon courage pour ce soir. Appelle après, même tard", null, null, () => Pair, true), P("22:05", "mum", "Are you eating properly. It says rain in Paris tomorrow", "Tu manges bien au moins ? Ils annoncent de la pluie à Paris demain", null, null, null, true),
            P("23:40", "tm:nadia", "Tomorrow's sheet is up. Paris. The street is narrow, the stairs are what they are. Load-in at 10. Sleep.", "La feuille de demain est en ligne. Paris. La rue est étroite, l'escalier est ce qu'il est. Load-in à 10 h. Dormez.", null, null, null, true),
            P("00:38", "partner", "I waited up a bit. Going to sleep. Hope it was a good one x", "J'ai attendu un peu. Je vais dormir. J'espère que c'était bien, bisous", null, null, () => Pair, eve: true), P("02:14", "partner", "You were online at 2:07", "T'étais en ligne à 2 h 07", null, null, () => Hurt, eve: true), P("02:16", "partner", "I'm not angry, I just want to know if I still exist", "Je suis pas en colère hein, je veux juste savoir si j'existe encore", null, null, () => Hurt, eve: true),
            P("03:52", "band:kevin", "you awake", "tu dors", eve: true), P("03:53", "band:kevin", "who is snoring. if it's the driver we have a problem", "c'est qui qui ronfle. si c'est le chauffeur on a un problème", eve: true), P("03:58", "band:ruben", "it's me. sorry. it's the crisps", "c'est moi. pardon. c'est les chips", eve: true),
            // the day
            P("08:05", "mum", "Hello darling. Where are you now. Is it the place with the stairs", "Coucou mon cœur. Tu es où là ? C'est la salle avec l'escalier ?", "In Paris, yes. The stairs, yes.|I'm fine Mum. Eating vegetables and everything.|I'll call you tomorrow, promise", "À Paris, oui. L'escalier aussi.|Ça va maman. Je mange même des légumes.|Je t'appelle demain, promis"),
            P("09:12", "partner", "ok.", "ok.", "I fell asleep with the phone in my hand. I'm sorry.|You exist. I'll call you before noon.|It was a long night, I'll explain", "J'ai dormi avec le téléphone dans la main. Pardon.|Tu existes. Je t'appelle avant midi.|La nuit a été longue, je t'explique", () => Hurt), P("09:12", "partner", "The neighbour's cat came in and slept on your hoodie. I let him", "Le chat du voisin a dormi sur ton sweat. J'ai laissé faire", "He can keep it|Tell him I say hi. Did you sleep?", "Il peut le garder|Passe-lui le bonjour. T'as dormi ?", () => Pair && !Hurt),
            P("10:06", "tm:nadia", "Morning. We are in. Band room is the first door behind the stage. Hot water is limited so don't write an album in there. Wifi is on the sheet.", "Bonjour. On est dans la place. Loge du groupe : première porte derrière la scène. Peu d'eau chaude, donc composez pas l'album dedans. Wifi sur la feuille."), P("10:31", "band:kevin", "found a ping pong table. bottom of the stairs, left. one bat. tell no one", "trouvé une table de ping-pong. en bas de l'escalier à gauche. une seule raquette. le dis à personne", null, null, null),
            P("12:15", "manager", "Quick one: 15 min podcast today at 16:30? They're flexible (they're not)", "Petit truc : podcast 15 min aujourd'hui à 16 h 30 ? Ils sont flexibles (non)", "Fine, 15 minutes.|Not today. Soundcheck, then food, then nothing.|Ask someone who still has a voice", "OK, 15 minutes.|Pas aujourd'hui. Balance, manger, et rien.|Demande à quelqu'un qui a encore une voix"),
            P("13:48", "tm:nadia", "Check is 14:30. Not 15:00. 14:30. Thumbs please.", "Balance à 14 h 30. Pas 15 h. 14 h 30. Un pouce svp.", "Thumb.|On it|I'm already downstairs", "Pouce.|C'est noté|Je suis déjà en bas"), P("14:09", "tm:nadia", "I have 3 thumbs. There are 5 of you.", "J'ai 3 pouces. Vous êtes 5.", "Fourth thumb|Sorry, here", "Quatrième pouce|Pardon, présent"),
            P("16:55", "partner", "Can you call before 6? Nothing serious. Well. Call me", "Tu peux appeler avant 18 h ? Rien de grave. Enfin. Appelle", "Calling you in ten.|Is everything OK?|After dinner, I promise", "Je t'appelle dans dix minutes.|Tout va bien ?|Après manger, promis", () => Pair),
            P("18:44", "friend", "Yooo you're in town!! can you get me and Julie in? she loves you guys (what's the band name again)", "Yooo t'es en ville !! tu peux nous mettre Julie et moi ? elle adore (c'est quoi le nom du groupe déjà)", "I'll ask. No promises.|List closed at four. Tickets at the door!|Two names, now, quick", "Je demande. Je promets rien.|La liste est fermée depuis 16 h. Y a des places au guichet !|Deux noms, vite"), P("20:51", "friend", "Bro we're at the door they don't have my name", "Frère on est à l'entrée ils ont pas mon nom", "I'm on stage in 30 minutes.|Ask for Inès, say I sent you", "Je joue dans 30 minutes.|Demande Inès, dis que tu viens de ma part"),
            P("19:10", "tm:nadia", "Guest list is closed. It's still closed. It will be closed all night.", "Guest list fermée. Toujours fermée. Elle sera fermée toute la soirée."), P("23:20", "partner", "How was it?", "C'était comment ?", "Loud. Good. I wish you'd been there.|Call you from the bus?|Strange one. Tell me about your day instead", "Fort. Bien. J'aurais aimé que tu sois là.|Je t'appelle du bus ?|Bizarre. Raconte-moi plutôt ta journée", () => Pair), P("00:52", "tm:nadia", "Wheels in 8. I have 12 people and 2 pizzas on this bus. I need 13.", "On roule dans 8 min. J'ai 12 personnes et 2 pizzas. Il m'en faut 13.", "Coming!|Two minutes", "J'arrive !|Deux minutes"),
        };

        // Everything that came before the player woke up. Read once, answered never: that is where the day starts.
        internal static void Past(Phone p)
        {
            of = Tour.world; plans = Write(); int today = Tour.world.Day * 1440, m = Tour.world.Minute; if (Pair) { Pocket.Get("partner").all.Add(new Sms { from = "partner", text = Say.T("On in 20. Talk after, promise", "On joue dans 20 min. Je t'appelle après, promis"), t = today - 1440 + M.At("20:41"), mine = true, read = true }); Pocket.calls.Add(("partner", today + 16, false, true, 0)); } Pocket.calls.Add(("mum", today - 1440 * 3 + 700, false, false, 340));
            foreach (var q in plans.Where(q => q.at <= m).OrderBy(q => q.at).ToList()) if (q.when == null || q.when()) p.Put(Make(q, today), false); plans.RemoveAll(q => q.at <= m);
            foreach (var t in Pocket.threads) foreach (var s in t.all) if (!s.mine && s.t < today - 60) s.read = true; Pocket.notices.RemoveAll(n => n.t < today - 60);
        }
        static Sms Make(Plan q, int today) => new Sms { from = q.from, text = Say.T(q.en, q.fr), t = today + q.at, replies = Say.french ? q.rf : q.re };

        internal static void Minute(Phone p)
        {
            if (plans == null || of != Tour.world) return; int m = Tour.world.Minute; for (int i = plans.Count - 1; i >= 0; i--) { var q = plans[i]; if (q.at > m) continue; plans.RemoveAt(i); if (q.when == null || q.when()) Ev.Message?.Invoke(new Sms { from = q.from, text = Say.T(q.en, q.fr), t = Tour.world.t, replies = Say.french ? q.rf : q.re }); }
        }

        internal static string Someone(string box, Random r) { if (box == "tm") return "nadia"; var l = Tour.world.people.Values.Where(p => p.party == Party.Band && !p.isPlayer).ToList(); return l.Count == 0 ? "ruben" : l[r.Next(l.Count)].id; }
        internal static List<string> Suggest(string box) => box switch
        {
            "partner" => new List<string> { Say.T("I'm here. Sorry.", "Je suis là. Pardon."), Say.T("Later, I promise", "Plus tard, promis") }, "mum" => new List<string> { Say.T("All good Mum", "Tout va bien maman") }, "band" => new List<string> { Say.T("no", "non"), Say.T("where are you all", "vous êtes où") }, "tm" => new List<string> { "OK" }, "bank" => new List<string>(), "friend" => new List<string> { Say.T("I'll ask", "Je demande") }, _ => new List<string> { Say.T("OK, thanks", "OK, merci"), Say.T("Give me ten minutes", "Donne-moi dix minutes") }
        };
        internal static string Reply(string box, string mine, Random r)
        {
            string P(params string[] a) => a[r.Next(a.Length)]; bool sorry = mine.IndexOf("sorry", StringComparison.OrdinalIgnoreCase) >= 0 || mine.IndexOf("pardon", StringComparison.OrdinalIgnoreCase) >= 0 || mine.IndexOf("désol", StringComparison.OrdinalIgnoreCase) >= 0;
            switch (box)
            {
                case "partner": return sorry ? P(Say.T("I know. You always are. Call me, don't write", "Je sais. Comme toujours. Appelle, écris pas"), Say.T("ok. Eat something. Call me", "ok. Mange un truc. Appelle-moi")) : mine.Length > 24 ? P(Say.T("That's the longest thing you've sent me in a week", "C'est le plus long message que tu m'aies envoyé de la semaine"), Say.T("Thank you for telling me", "Merci de me le dire")) : P(Say.T("k", "k"), Say.T("You're typing like you're being chased", "Tu écris comme si on te courait après"));
                case "mum": return P(Say.T("Good. Wear the scarf", "Bien. Mets l'écharpe"), Say.T("Your father says hello. He doesn't, but he would", "Papa t'embrasse. Il l'a pas dit mais il le pense")); case "manager": return P(Say.T("You're a star", "T'es un amour"), Say.T("Noted. I'll tell them something", "Noté. Je leur dirai un truc")); case "friend": return P(Say.T("LEGEND", "LÉGENDE"), Say.T("ok ok. +1?", "ok ok. +1 ?"));
                case "band": return P(Say.T("shut up and sleep", "tais-toi et dors"), Say.T("there's cheese left", "il reste du fromage"), "?"); case "tm": return P(Say.T("Thank you.", "Merci."), null); default: return Say.T("OK, thanks", "OK, merci");
            }
        }
    }
}
