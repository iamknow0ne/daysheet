using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using DS.Sim;

namespace DS
{
    // Something the player can say. intent is null when the words came from a mind and it is up to the mind to weigh them.
    public struct Offer { public string text; public Intent? intent; public Offer(string t, Intent? i) { text = t; intent = i; } }

    // The interface's own words: what the player can say, who people are before you know their name, and written answers for when no mind is running.
    public static class Words
    {
        static string T(string e, string f) => Say.T(e, f);
        static string Pick(int seed, params string[] a) => a[Math.Abs(seed) % a.Length];

        // ---- who that is
        public static bool Knows(Person me, Person p) => me == null || p == null || p == me || me.bonds.TryGetValue(p.id, out var b) && b.introduced;
        public static string Name(Person p) { var me = Tour.me; if (p == null) return ""; if (Knows(me, p)) return p.Short; var s = Describe(p); return char.ToUpper(s[0]) + s.Substring(1); }

        // The same words Play puts on its prompts (Hands.Job), so nobody changes description between looking and talking.
        public static string Describe(Person p)
        {
            switch (p.role)
            {
                case Role.HouseManager: return T("the guy with the keys", "le gars avec les clés"); case Role.HouseSound: return T("someone from the house, sound", "quelqu'un de la salle, au son"); case Role.HouseLight: return T("the woman up the ladder", "la fille sur l'échelle");
                case Role.Stagehand: return T("a stagehand", "un roadie local"); case Role.Cook: return T("the cook", "la cuisinière"); case Role.Runner: return T("a kid with a van key", "un gamin avec une clé de camion"); case Role.Bar: return T("the bartender", "la barmaid"); case Role.Door: return T("security", "la sécu");
                case Role.PromoterRep: return T("the promoter's rep", "la fille de la prod"); case Role.Photographer: return T("the photographer", "la photographe"); case Role.LocalMusician: return T("someone from the opener", "quelqu'un de la première partie"); case Role.SupportMusician: return T("someone from the support", "quelqu'un du support"); default: return T("someone", "quelqu'un");
            }
        }

        public static string Plays(Role r) => r switch { Role.Vocals => T("I sing", "je chante"), Role.LeadGuitar => T("lead guitar", "guitare lead"), Role.RhythmGuitar => T("rhythm guitar", "guitare rythmique"), Role.Bass => T("bass", "basse"), Role.Drums => T("drums", "batterie"), _ => Craft.Says(r).In(Say.french) };
        public static string Job(Person p) => p.role switch
        {
            Role.Vocals => T("vocals", "chant"), Role.LeadGuitar => T("lead guitar", "guitare lead"), Role.RhythmGuitar => T("rhythm guitar", "guitare rythmique"), Role.Bass => T("bass", "basse"), Role.Drums => T("drums", "batterie"), Role.TourManager => T("tour manager", "régie de tournée"),
            Role.FrontOfHouse => T("front of house", "son façade"), Role.Monitors => T("monitors", "retours"), Role.Lights => T("lights", "lumières"), Role.Backline => "backline", Role.StageManager => T("stage manager", "régie plateau"), Role.Merch => "merch", Role.Driver => T("driver", "bus"), Role.SupportMusician => p.band, Role.LocalMusician => p.band,
            Role.HouseManager => T("house manager", "régie générale du lieu"), Role.PromoterRep => T("promoter's rep", "accueil, prod locale"), Role.HouseSound => T("house sound", "son du lieu"), Role.HouseLight => T("house lights", "lumière du lieu"), Role.Stagehand => T("stagehand", "plateau"), Role.Runner => "runner", Role.Cook => T("kitchen", "cuisine"), Role.Bar => "bar",
            Role.Door => T("door", "entrée"), Role.Photographer => T("photos", "photos"), _ => ""
        };

        // ---- what to say
        static readonly Dictionary<string, (string, string)> words = new Dictionary<string, (string, string)>
        {
            ["greet.am.0"] = ("Morning.", "Salut."), ["greet.am.1"] = ("Morning. Is it?", "Bonjour. Enfin, je crois."), ["greet.am.2"] = ("Hey. You're up.", "Tiens, déjà debout."),
            ["greet.pm.0"] = ("Hey.", "Salut."), ["greet.pm.1"] = ("Alright?", "Ça roule ?"), ["greet.pm.2"] = ("Hi there.", "Bonjour."),
            ["how.0"] = ("How's it going?", "Ça va, toi ?"), ["how.1"] = ("Did you sleep?", "T'as dormi ?"), ["how.2"] = ("You holding up?", "Tu tiens le coup ?"),
            ["help.0"] = ("Need a hand with that?", "Je te file un coup de main ?"), ["help.1"] = ("What can I carry?", "Je porte quoi ?"), ["help.2"] = ("Where does this go?", "Ça va où, ça ?"),
            ["thank.0"] = ("Thanks for this morning. I mean it.", "Merci pour ce matin. Vraiment."), ["thank.1"] = ("Cheers for the load-in.", "Merci pour le load-in."),
            ["joke.0"] = ("Did a drummer carry anything? No? Good. Tradition.", "Un batteur a porté quelque chose ? Non ? Ouf, la tradition."), ["joke.1"] = ("What city is it again?", "On est où, déjà ?"), ["joke.2"] = ("I'm told there's a stage somewhere.", "Il paraît qu'il y a une scène quelque part."),
            ["nice.0"] = ("You make that look easy.", "Avec toi, ça a l'air facile."), ["nice.1"] = ("It sounds good in here. That's you, right?", "Ça sonne bien, ici. C'est toi, non ?"),
            ["toilet"] = ("Where's the nearest toilet? A real one.", "Les toilettes les plus proches ? Des vraies."), ["shower"] = ("Is there a shower that works?", "Y a une douche qui marche ?"), ["ask.h.0"] = ("Who's the best band you ever had in here?", "C'est qui, le meilleur groupe que t'aies vu ici ?"), ["ask.h.1"] = ("What goes wrong in this room? There's always something.", "Qu'est-ce qui cloche dans cette salle ? Y a toujours un truc."), ["ask.h.2"] = ("Do you stay and watch, or do you go home?", "Tu restes regarder, ou tu rentres ?"), ["ask.h.3"] = ("What did the last band do that we shouldn't?", "Le dernier groupe, il a fait quoi qu'on devrait pas faire ?"), ["ask.h.4"] = ("What do you do when it's empty in here?", "Tu fais quoi, quand c'est vide, ici ?"),
            ["ask.b.0"] = ("Which city would you go back to?", "Tu retournerais dans quelle ville, toi ?"), ["ask.b.1"] = ("What are you listening to?", "T'écoutes quoi ?"), ["ask.b.2"] = ("If you weren't doing this, what would you do?", "Si tu faisais pas ça, tu ferais quoi ?"), ["ask.b.3"] = ("Who's getting on your nerves today?", "Qui te tape sur les nerfs, aujourd'hui ?"), ["ask.b.4"] = ("What was the best bit yesterday? One thing.", "C'était quoi le meilleur moment, hier ? Un seul."),
            ["confide.0"] = ("Honestly? Not great today.", "Franchement ? Pas la grande forme."), ["confide.1"] = ("Can I tell you something?", "Je peux te dire un truc ?"),
            ["snap.0"] = ("Not now.", "Pas maintenant."), ["snap.1"] = ("Give me a break.", "Lâche-moi."), ["sorry.0"] = ("About earlier. I was out of line. Sorry.", "Pour tout à l'heure. J'ai été con. Pardon."), ["sorry.1"] = ("I owe you an apology.", "Je te dois des excuses."),
            ["invite.0"] = ("Coffee?", "Un café ?"), ["invite.1"] = ("Something to eat, after?", "On mange un truc, après ?"), ["bye.0"] = ("See you in a bit.", "À tout'."), ["bye.1"] = ("I'll let you work.", "Je te laisse bosser."), ["bye.2"] = ("Later.", "À plus."),
        };
        static string W(string k, int seed, int n) { var (e, f) = words[k + "." + Math.Abs(seed) % n]; return T(e, f); }

        public static string For(Intent i, Person me, Person o, int minute, int seed)
        {
            bool busy = Busy(o);
            switch (i)
            {
                case Intent.Greet: return W(minute < 720 ? "greet.am" : "greet.pm", seed, 3);
                case Intent.Introduce: return me.role == Role.Vocals ? T($"Hi. {me.Short}, I sing. We haven't met.", $"Salut. {me.Short}, je chante. On s'est pas présentés.") : Craft.Plays(me) && minute > 675 && minute < 960 && busy ? T($"Hi, I'm {me.Short}, {Plays(me.role)}. I slept through load-in, that's on me.", $"Salut, moi c'est {me.Short}, {Plays(me.role)}. Je dormais pendant le load-in, c'est pour moi.") : T($"Hi, I'm {me.Short}, {Plays(me.role)}. We haven't met.", $"Salut, moi c'est {me.Short}, {Plays(me.role)}. On s'est pas présentés.");
                case Intent.HowAreYou: return W("how", seed, 3); case Intent.OfferHelp: return W("help", seed, 3); case Intent.Thank: return W("thank", seed, 2); case Intent.Joke: return W("joke", me.role == Role.Drums ? 1 + Math.Abs(seed) % 2 : seed, 3);
                case Intent.Compliment: return W("nice", o.role == Role.FrontOfHouse || o.role == Role.HouseSound || o.role == Role.Monitors ? 1 : 0, 2);
                case Intent.Ask: return me[Need.Toilet] > .9f ? T(words["toilet"].Item1, words["toilet"].Item2) : W(o.party == Party.House ? "ask.h" : "ask.b", seed, 5);
                case Intent.Confide: return W("confide", seed, 2); case Intent.Snap: return W("snap", seed, 2); case Intent.Apologise: return W("sorry", seed, 2); case Intent.Invite: return W("invite", seed, 2); case Intent.Bye: return W("bye", busy ? 1 : seed * 2, busy ? 2 : 3);
                default: return T("Right.", "D'accord.");
            }
        }

        static bool Busy(Person o) => o.act != null && Acts.All.TryGetValue(o.act, out var a) && a.work;

        // Three or four things that make sense to say to this person, now. What a mind suggested comes first.
        public static List<Offer> Offers(World w, Person me, Person o, HashSet<Intent> used, Reply last)
        {
            var l = new List<Offer>(); int m = w?.Minute ?? 600, seed = o.id.Sum(c => c) + (w?.Day ?? 0) * 7 + used.Count; var b = me.To(o.id); var theirs = o.To(me.id); bool busy = Busy(o), first = last == null;
            void Add(Intent i) { if (l.Count < 4 && !used.Contains(i) && l.All(x => x.intent != i)) l.Add(new Offer(For(i, me, o, m, seed + (int)i), i)); }
            if (last?.you != null && last.you.Count > 1)
            {
                foreach (var (t, i) in last.you.Take(3)) l.Add(new Offer(t, i)); if (!b.introduced && o.party != Party.Home && !l.Any(x => x.intent == Intent.Introduce)) { if (l.Count > 2) l.RemoveAt(2); l.Add(new Offer(For(Intent.Introduce, me, o, m, seed), Intent.Introduce)); } if (last.offers != null) foreach (var s in last.offers.Where(s => !string.IsNullOrWhiteSpace(s)).Take(1)) { if (l.Count > 2) l.RemoveAt(l.Count - 1); l.Add(new Offer(Deed(s.Trim()), null)); }
                l.Add(new Offer(For(Intent.Bye, me, o, m, seed), Intent.Bye)); return l;
            }
            if (last?.offers != null) foreach (var s in last.offers.Where(s => !string.IsNullOrWhiteSpace(s)).Take(3)) l.Add(new Offer(Deed(s.Trim()), null));
            if (theirs.strain > .15f) Add(Intent.Apologise);
            if (!b.introduced) Add(Intent.Introduce);
            if (first) Add(Intent.Greet);
            if (busy) Add(Intent.OfferHelp);
            if (!first || b.introduced) Add(Intent.HowAreYou);
            if (b.introduced && theirs.trust > .3f && me.mood < .42f) Add(Intent.Confide);
            if ((o.party == Party.Crew || o.party == Party.House) && m > 690) Add(Intent.Thank);
            Add(Intent.Ask); if (l.Count < 3) Add(Intent.Joke);
            if (l.Count < 3) Add(Intent.Invite);
            if (theirs.strain > .3f && l.Count < 4) Add(Intent.Snap);
            if (!first) { if (l.Count == 4) l.RemoveAt(3); l.Add(new Offer(For(Intent.Bye, me, o, m, seed), Intent.Bye)); }
            return l;
        }

        // ---- written answers, for when no mind is running at all (tests, or a missing model)
        public static Reply Plain(World w, Person o, Person me, Intent i)
        {
            var b = o.To(me.id); int s = o.id.Sum(c => c) + (w?.t ?? 0); bool warm = b.Warm > .1f || o.traits.warmth > .7f && b.strain < .2f, busy = Busy(o), low = o.mood < .35f; var r = new Reply { heard = i, face = warm ? "smile" : low ? "tired" : "neutral" };
            string P(params string[] a) => Pick(s, a);
            switch (i)
            {
                case Intent.Greet: r.text = low ? P(T("Mm.", "Mm."), T("Is it?", "Si tu le dis.")) : warm ? P(T("Hey, you. Coffee's upstairs.", "Tiens, salut. Le café est en haut."), T("Morning. You look terrible.", "Salut. T'as une de ces têtes.")) : P(T("Morning.", "Bonjour."), T("Hey.", "Salut.")); break;
                case Intent.Introduce: r.text = T($"{o.Short}. {(busy ? "I'd shake your hand but, you know." : "Good to meet you.")}", $"{o.Short}. {(busy ? "Je te serrerais bien la main, mais bon." : "Enchanté" + (o.look.woman ? "e." : "."))}"); break;
                case Intent.HowAreYou: r.text = low ? P(T("I'm done. I'm fine. I'm done.", "Je suis rincé" + (o.look.woman ? "e" : "") + ". Ça va. Mais rincé" + (o.look.woman ? "e." : ".")), T("On and off. You?", "Par moments. Et toi ?")) : P(T("Can't complain. I could, but who'd listen.", "On fait aller. Je pourrais me plaindre, mais à qui."), T("Good. Ask me again after load-out.", "Bien. Redemande-moi après le load-out.")); break;
                case Intent.OfferHelp: r.text = busy ? P(T("That one. Two of us. It's heavier than it looks.", "Celle-là. À deux. Elle est plus lourde qu'elle en a l'air."), T("Mind your fingers. On three.", "Attention les doigts. À trois.")) : T("All done. But thanks for asking.", "C'est fini. Mais merci de demander."); r.face = "smile"; break;
                case Intent.Thank: r.text = P(T("It's the job.", "C'est le métier."), T("Well. Somebody noticed.", "Tiens. Quelqu'un a remarqué.")); break;
                case Intent.Joke: r.text = warm ? P(T("Get out.", "Sors d'ici."), T("That one again. Every day. Every single day.", "Encore celle-là. Tous les jours. Tous les jours.")) : T("Right.", "D'accord."); r.face = warm ? "laugh" : "neutral"; break;
                case Intent.Ask: r.text = me[Need.Toilet] > .5f ? T("Down the stairs, on your left. The lock sticks, so lift it.", "En bas des marches, à gauche. Le verrou coince, faut le soulever.") : P(T("It's on the day sheet.", "C'est marqué sur la feuille de route."), T("Long enough to know which step is broken.", "Assez pour savoir quelle marche est cassée.")); break;
                case Intent.Confide: r.text = b.trust > .15f || warm ? T("Yeah. I can see it. Come and find me after check, no agenda.", "Ouais. Ça se voit. Passe me voir après la balance, rien de spécial.") : T("Ah. Right. Well. Hang in there.", "Ah. Bon. Ben. Accroche-toi."); break;
                case Intent.Snap: r.text = T("Wow. Okay.", "Ah ouais. D'accord."); r.face = "annoyed"; r.ends = true; break;
                case Intent.Apologise: r.text = warm || b.strain < .3f ? T("Forget it. We're all tired.", "Laisse. On est tous crevés.") : T("Yeah. Let's see tomorrow.", "Ouais. On verra demain."); break;
                case Intent.Ignore: r.text = P(T("Okay then.", "Bon."), T("Right. Things to do.", "Bon. J'ai à faire.")); r.ends = true; break;
                case Intent.Invite: r.text = busy ? T("Can't. Give me an hour. Or six.", "Je peux pas. Dans une heure. Ou six.") : T("Go on then.", "Allez."); break;
                case Intent.Bye: r.text = P(T("See you down there.", "On se voit en bas."), T("Later.", "À plus.")); r.ends = true; break;
                default: r.text = T("Mm-hm.", "Mm."); break;
            }
            return r;
        }

        // What a body says to itself. Rare, and never twice in a row.
        public static string Thought(string what, int seed) => what switch
        {
            "sleep" => Pick(seed, T("There's sand in my eyes.", "J'ai du sable dans les yeux."), T("I could sleep standing up. I have.", "Je pourrais dormir debout. Ça m'est déjà arrivé.")),
            "hunger" => Pick(seed, T("Crisps at two in the morning don't count.", "Des chips à deux heures du matin, ça compte pas."), T("When did I last eat something hot?", "C'était quand, le dernier truc chaud ?")),
            "thirst" => Pick(seed, T("My tongue is a carpet.", "J'ai la langue en moquette."), T("Water. Not coffee. Water.", "De l'eau. Pas du café. De l'eau.")),
            "toilet" => Pick(seed, T("I need a toilet. Not the one on the bus.", "Il me faut des toilettes. Pas celles du bus."), T("Think about something else.", "Pense à autre chose.")),
            "wash" => T("I can smell myself. So can they.", "Je me sens d'ici. Eux aussi."),
            "quiet" => Pick(seed, T("Five minutes and a door that closes. That's all.", "Cinq minutes et une porte qui ferme. C'est tout."), T("Too many voices.", "Trop de voix.")),
            "company" => T("I haven't really talked to anyone today.", "J'ai parlé à personne, aujourd'hui. Pas vraiment."),
            "cold" => T("Should have taken the other jacket.", "J'aurais dû prendre l'autre veste."),
            "voice" => T("There's not much left in this throat.", "Il reste plus grand-chose dans cette gorge."),
            "hands" => T("My fingers are wood.", "J'ai les doigts en bois."),
            "hearing" => T("There's that note again. Nobody's playing it.", "Encore cette note. Personne ne la joue."),
            "back" => T("Slowly. My back is still in the bunk.", "Doucement. Mon dos est resté dans la couchette."),
            _ => ""
        };

        // ---- French for what the simulation keeps in English
        static readonly Dictionary<string, string> frItem = new Dictionary<string, string>
        {
            ["Bus arrives"] = "Arrivée du bus", ["Load-in"] = "Load-in", ["Build and focus"] = "Montage, réglages lumière", ["Lunch"] = "Déjeuner", ["Line check"] = "Line check", ["Soundcheck"] = "Balance", ["Label visit"] = "Visite du label", ["Support soundcheck"] = "Balance première partie", ["Opener soundcheck"] = "Balance ouverture", ["Interview"] = "Interview", ["Dinner"] = "Dîner",
            ["Doors"] = "Portes", ["Changeover"] = "Changement de plateau", ["Curfew"] = "Couvre-feu", ["Load-out"] = "Load-out", ["Settlement"] = "Clôture des comptes", ["Bus call"] = "Départ bus", ["Drive"] = "Route"
        };
        // Some offers come back as the name of a deed. This is how somebody would say it.
        static string Deed(string s) { switch (s) { case "carry": return Say.T("Give me one end.", "Passe-moi un bout."); case "count": return Say.T("I'll count with you.", "Je compte avec toi."); case "beer": return Say.T("A beer, then?", "Une bière, alors ?"); case "coffee": return Say.T("Coffee?", "Un café ?"); case "smoke": return Say.T("Come out for a smoke?", "On sort fumer ?"); default: return s; } }
        public static string Title(Item i) => !Say.french ? i.title : frItem.TryGetValue(i.title, out var f) ? f : i.id == "drive" ? i.title.Replace(" to ", " – ").Replace("about ", "environ ") : i.title;
        static readonly Dictionary<string, string> frPlace = new Dictionary<string, string>
        {
            ["bus_bunks"] = "Couchettes", ["bus_rear"] = "Salon arrière", ["bus_front"] = "Salon du bas", ["bus_galley"] = "Kitchenette", ["bus_wc"] = "WC du bus", ["bus_cab"] = "Poste de conduite", ["queue"] = "La file", ["bakery"] = "La boulangerie", ["court"] = "La cour", ["door"] = "L'entrée", ["box"] = "Billetterie", ["resto"] = "Restaurant", ["bar"] = "Bar du haut", ["kitchen"] = "Cuisine", ["wc_public"] = "Toilettes du public", ["stairs"] = "L'escalier", ["tiers"] = "Les marches", ["pit"] = "La fosse", ["foh"] = "Régie façade", ["merch"] = "Stand merch", ["hallbar"] = "Bar de la salle", ["stage"] = "Scène", ["wings"] = "Bord de scène", ["mons"] = "Régie retours", ["corridor"] = "Couloir des loges", ["dressing"] = "Loge du groupe", ["dressing2"] = "Loge première partie", ["shower"] = "La douche", ["wc_back"] = "Toilettes des loges", ["office"] = "Bureau de prod"
        };
        public static string Place(string id) { if (id == null) return ""; var own = Tour.world?.places?[id]; if (own?.fr != null) return Say.french ? own.fr : own.name; if (Say.french && frPlace.TryGetValue(id, out var f)) return f; return id == "bus_wc" ? "Bus toilet" : Tour.world?.places?[id]?.name ?? id; }

        static readonly (string, string)[] frBits =
        {
            (@"^(.+) and (.+) had words about (.+)\.$", "$1 et $2 se sont pris la tête : $3."), (@"^(.+) and (.+) made up\.$", "$1 et $2 se sont réconciliés."), (@"^(.+) went off at (.+) about (.+)\.$", "$1 s'en est pris à $2 : $3."), (@"^Had words with (.+) about (.+)\.$", "Prise de tête avec $1 : $2."), (@"^Made peace with (.+)\.$", "Paix faite avec $1."), (@"^(.+) came to sort things out\.$", "$1 est venu arranger les choses."),
            (@"^(.+) told me about (.+)\.$", "$1 m'a parlé de : $2."), ("not having slept", "le manque de sommeil"), ("being away from home", "l'éloignement"), (@"\bmoney\b", "l'argent"), ("the load-in", "le load-in"), ("the schedule", "les horaires"), ("the mess in the lounge", "le bazar dans le salon"), ("the noise on the bus last night", "le bruit dans le bus cette nuit"), ("whose turn it is", "à qui le tour"), ("the stairs", "les escaliers"), (@"\bhours\b", "les heures"), ("who left the door open", "qui a laissé la porte ouverte"), ("something with ", "un truc avec "), ("things with ", "l'histoire avec "), ("The call home went badly.", "L'appel à la maison s'est mal passé.")
        };
        public static string French(string s) { if (!Say.french || string.IsNullOrEmpty(s)) return s; foreach (var (a, b) in frBits) s = Regex.Replace(s, a, b); return s; }
    }
}
