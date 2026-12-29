using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // The people. All invented. "note" is what they would only tell someone they trust.
    public static class Roster
    {
        static Person P(string id, string name, string nick, int age, bool woman, string from, Role role, Party party, string band, string speaks, string manner,
            float warmth, float temper, float drive, float wit, float nerve, float pride, string partner, bool kids, float partnerMood, float money, string note, string skin, string hair, string colour, string beard, string top, string legs, float tall, float heavy, string extra = "")
        {
            return new Person
            {
                id = id, name = name, nick = nick, age = age, from = from, role = role, party = party, band = band, speaks = speaks.Split(' '), manner = manner,
                traits = new Traits { warmth = warmth, temper = temper, drive = drive, wit = wit, nerve = nerve, pride = pride },
                home = new Home { city = from, partner = partner == "" ? null : partner, kids = kids, partnerMood = partnerMood, money = money, note = note },
                look = new Look { seed = id.Sum(c => c * 31), woman = woman, age = age, skin = skin, hair = hair, hairColour = colour, beard = beard, top = top, legs = legs, height = tall, weight = heavy, extra = extra },
                onTour = party == Party.Band || party == Party.Crew || party == Party.Support || party == Party.Driver, sleepsOnBus = party == Party.Band || party == Party.Crew || party == Party.Support || party == Party.Driver
            };
        }

        // Everyone on the bus. Leaves out whoever the player replaces.
        public static List<Person> Bus(string band, Role player)
        {
            var l = new List<Person>
            {
                P("theo", "Théo Marsan", "", 31, false, "Nantes", Role.Vocals, Party.Band, band, "fr en", "Few words before noon. Dry, precise, hates small talk, very kind one to one.", .55f, .5f, .7f, .6f, .5f, .6f, "Camille", false, .55f, .4f, "His voice has been going since Hamburg. He has told nobody because the label is coming tonight.", "light", "buzz", "brown", "stubble", "longsleeve_black", "jeans_black", 1.81f, .4f, "tattoo_neck"),
                P("malik", "Malik Benali", "", 29, false, "Lyon", Role.LeadGuitar, Party.Band, band, "fr en", "Fast, funny, teases everyone, turns serious in one second when it is about playing.", .75f, .45f, .75f, .9f, .75f, .5f, "", false, .7f, .35f, "He got an offer from a bigger band last week. He doesn't know how to say it.", "olive", "curly", "black", "short", "hoodie_grey", "cargo_black", 1.76f, .45f),
                P("sacha", "Sacha Lorrain", "", 33, true, "Strasbourg", Role.RhythmGuitar, Party.Band, band, "fr de en", "Calm, organised, says exactly what she thinks, laughs late but really.", .6f, .3f, .85f, .5f, .7f, .35f, "Jule", false, .8f, .5f, "She does the band's accounts. The tour is four thousand euros down and she has not told the others.", "light", "long", "red", "none", "tee_band", "jeans_black", 1.70f, .4f, "beanie"),
                P("ruben", "Ruben Da Costa", "Rub", 27, false, "Créteil", Role.Bass, Party.Band, band, "fr pt en", "Sunny, loud, always hungry, forgets things, never holds a grudge.", .9f, .3f, .45f, .75f, .8f, .2f, "Inês", false, .6f, .2f, "He is three months behind on rent and has been skipping day-off dinners, saying he isn't hungry.", "tan", "fade", "black", "short", "tee_white", "shorts_black", 1.84f, .65f, "cap"),
                P("kevin", "Kévin Thiébaut", "Kéké", 35, false, "Metz", Role.Drums, Party.Band, band, "fr en", "Grumbles before coffee. Practical jokes. Says 'it's fine' when it isn't.", .6f, .6f, .65f, .7f, .7f, .5f, "Laure", true, .45f, .4f, "His daughter turned four yesterday. He called too late and she was asleep.", "light", "long", "blond", "full", "tank_black", "shorts_black", 1.78f, .55f, "tattoo_arms"),

                P("nadia", "Nadia Ferrat", "", 38, true, "Marseille", Role.TourManager, Party.Crew, band, "fr en es", "Short sentences, always walking, always knows the time. Warm once the doors are open.", .55f, .55f, .95f, .5f, .9f, .5f, "", false, .7f, .5f, "This is her eleventh month on the road this year. She has a job offer in an office and has not answered it.", "olive", "bun", "black", "none", "jacket_black", "jeans_black", 1.68f, .4f, "laminate radio"),
                P("gareth", "Gareth Moyle", "Gaz", 47, false, "Swansea", Role.FrontOfHouse, Party.Crew, band, "en", "Deadpan Welshman, thirty years of tours, every story starts with 'So we're in Bratislava'.", .65f, .35f, .8f, .9f, .9f, .45f, "Sian", true, .75f, .6f, "The ringing in his left ear is louder this year. He mixes from memory above eight kilohertz.", "light", "bald", "grey", "full", "tee_black", "cargo_black", 1.80f, .75f, "glasses laminate"),
                P("ilse", "Ilse Verhaegen", "", 34, true, "Ghent", Role.Monitors, Party.Crew, band, "nl fr en", "Quiet, exact, sees everything from side of stage. Dislikes being shouted at by singers.", .5f, .4f, .9f, .45f, .75f, .55f, "Bram", false, .65f, .55f, "She is expecting an answer tomorrow about a house she and Bram want to buy.", "light", "short", "blond", "none", "tee_black", "cargo_black", 1.74f, .4f, "laminate torch"),
                P("tomasz", "Tomasz Wrona", "Tom", 31, false, "Katowice", Role.Lights, Party.Crew, band, "pl en de", "Night person. Talks about lights like other people talk about food. Sleeps through anything.", .6f, .3f, .7f, .65f, .7f, .4f, "", false, .7f, .4f, "He hasn't been home in five months, and noticed yesterday he doesn't miss it. That scared him.", "light", "ponytail", "brown", "goatee", "hoodie_black", "cargo_black", 1.86f, .4f, "laminate"),
                P("dylan", "Dylan Roche", "Dyl", 26, false, "Limerick", Role.Backline, Party.Crew, band, "en", "Eager, fast talker, swears by everything, first up and last down.", .8f, .35f, .9f, .7f, .6f, .3f, "Aoife", false, .5f, .25f, "His back has hurt since the stairs in Cologne. He is scared that saying so costs him the job.", "light", "messy", "brown", "stubble", "tee_black", "shorts_black", 1.77f, .5f, "laminate gloves"),
                P("clea", "Cléa Santoni", "", 24, true, "Bastia", Role.Merch, Party.Crew, band, "fr it en", "Bright, sharp, remembers every fan's name, no patience for people who touch her table.", .8f, .5f, .75f, .8f, .85f, .4f, "", false, .7f, .3f, "First tour. She is loving it and crying in her bunk about once a week, and isn't sure that's normal.", "olive", "bob", "black", "none", "tee_band", "cargo_black", 1.63f, .35f, "laminate"),
                P("horst", "Horst Kellner", "", 58, false, "Kassel", Role.Driver, Party.Driver, "", "de en", "Slow, polite, absolute about bus rules. Shows photos of his garden to people he likes.", .6f, .35f, .95f, .4f, .9f, .5f, "Renate", true, .85f, .6f, "This is his last season. He hasn't told the company yet; he told Nadia.", "light", "grey_short", "grey", "moustache", "polo_navy", "jeans_blue", 1.79f, .7f),

                P("ffion", "Ffion Pryce", "", 25, true, "Bristol", Role.SupportMusician, Party.Support, "Saltmarrow", "en", "Singer of the support band. Ironic, curious, asks real questions.", .7f, .35f, .7f, .8f, .7f, .35f, "", false, .7f, .25f, "They are losing money every day of this run and she put it on her own card.", "light", "undercut", "pink", "none", "tee_band", "jeans_black", 1.66f, .35f, "tattoo_arms"),
                P("callum", "Callum Reid", "", 26, false, "Bristol", Role.SupportMusician, Party.Support, "Saltmarrow", "en", "Guitar in the support band. Shy, gear obsessed, blushes when praised.", .6f, .2f, .7f, .4f, .35f, .2f, "Beth", false, .7f, .3f, "He learned guitar from this band's first record and can't bring himself to say it.", "light", "curly", "ginger", "none", "hoodie_black", "jeans_black", 1.82f, .3f),
                P("priya", "Priya Nair", "", 28, true, "Leicester", Role.SupportMusician, Party.Support, "Saltmarrow", "en", "Drummer of the support band. Direct, sporty, up before everyone, runs in every city.", .65f, .4f, .9f, .6f, .85f, .4f, "", false, .7f, .45f, "She is a nurse on unpaid leave and has to decide by Friday if she goes back.", "brown", "braid", "black", "none", "tank_black", "leggings", 1.69f, .4f),
                P("reece", "Reece Adomako", "", 27, false, "London", Role.SupportMusician, Party.Support, "Saltmarrow", "en", "Bass in the support band and drives their merch. Mellow, sees the funny side, good listener.", .85f, .15f, .55f, .7f, .7f, .2f, "Tasha", true, .8f, .3f, "He became a father in the spring and films everything to show his son one day.", "dark", "locs", "black", "short", "tee_white", "cargo_olive", 1.85f, .5f)
            };
            foreach (var p in l.Where(p => p.role == player && p.party != Party.Support).ToList()) l.Remove(p);
            return l;
        }

        // The house at La Maroquinerie: invented people in a real room.
        public static List<Person> House()
        {
            return new List<Person>
            {
                P("bastien", "Bastien Roux", "", 42, false, "Paris", Role.HouseManager, Party.House, "", "fr en", "Runs the room. Has seen every band behave badly once. Fair, tired, funny late at night.", .55f, .45f, .9f, .65f, .9f, .5f, "", true, .7f, .5f, "The neighbours filed another noise complaint and he has a meeting at the town hall tomorrow.", "light", "short", "grey", "stubble", "tee_black", "jeans_black", 1.78f, .6f, "keys radio"),
                P("ines", "Inès Carvalho", "", 30, true, "Montreuil", Role.PromoterRep, Party.Promoter, "", "fr pt en", "Promoter's rep. Quick, friendly, counts tickets in her head.", .7f, .35f, .85f, .6f, .75f, .4f, "Paul", false, .7f, .45f, "The show is forty tickets short of break-even and her boss keeps texting.", "tan", "long", "brown", "none", "jacket_denim", "jeans_black", 1.67f, .4f, "folder"),
                P("momo", "Mohamed Zerrouki", "Momo", 39, false, "Pantin", Role.HouseSound, Party.House, "", "fr en", "House sound. Loves the room like a pet. Generous with people who ask before touching.", .75f, .35f, .85f, .7f, .85f, .45f, "Sonia", true, .75f, .5f, "He used to play in a band that nearly made it, and still knows every part.", "olive", "short", "black", "full", "tee_black", "cargo_black", 1.75f, .65f, "torch"),
                P("lucile", "Lucile Garnier", "", 28, true, "Paris", Role.HouseLight, Party.House, "", "fr en", "House lights. Up a ladder most of the day. Sarcastic, precise.", .55f, .4f, .8f, .75f, .8f, .4f, "", false, .7f, .3f, "She needs five more days of work before New Year to keep her status as an intermittent.", "light", "bun", "brown", "none", "hoodie_black", "cargo_black", 1.71f, .35f, "gloves torch"),
                P("yanis", "Yanis Haddou", "", 23, false, "Bagnolet", Role.Stagehand, Party.House, "", "fr", "Stagehand. Strong, curious, plays bass at home, doesn't dare say it.", .7f, .3f, .7f, .55f, .5f, .3f, "", false, .7f, .25f, "He has a demo on his phone he has never played to anyone.", "olive", "fade", "black", "none", "tee_black", "cargo_black", 1.80f, .5f, "gloves"),
                P("franck", "Franck Delmas", "", 51, false, "Les Lilas", Role.Stagehand, Party.House, "", "fr", "Stagehand for thirty years. Knows every step of the stairs. Judges people by how they lift.", .45f, .5f, .8f, .5f, .9f, .6f, "", true, .6f, .3f, "His knees are done, he has two years until his pension.", "light", "bald", "grey", "moustache", "tee_grey", "jeans_blue", 1.73f, .7f, "gloves"),
                P("fatou", "Fatou Sarr", "", 45, true, "Bagnolet", Role.Cook, Party.House, "", "fr", "The kitchen. Feeds everyone, asks who has not eaten. Do not walk into her kitchen with shoes on the wrong side of the line.", .9f, .4f, .9f, .7f, .85f, .5f, "Ousmane", true, .85f, .5f, "Her eldest got into engineering school this week and she tells it to everyone who says thank you.", "dark", "scarf", "black", "none", "apron", "jeans_blue", 1.66f, .7f, "apron"),
                P("enzo", "Enzo Ricard", "", 22, false, "Vincennes", Role.Runner, Party.Promoter, "", "fr en", "Runner, first week. Says yes to everything, gets lost once a day.", .75f, .15f, .7f, .4f, .3f, .15f, "", false, .7f, .25f, "He lied about having a driving licence for the van.", "light", "messy", "blond", "none", "hoodie_navy", "jeans_blue", 1.83f, .3f),
                P("solene", "Solène Perrot", "", 27, true, "Paris", Role.Bar, Party.House, "", "fr en", "Behind the bar. Calm under pressure, remembers what you drank last time.", .7f, .35f, .75f, .75f, .8f, .4f, "", false, .7f, .35f, "She is writing a novel about people who only meet once.", "light", "bob", "red", "none", "shirt_black", "jeans_black", 1.72f, .4f),
                P("moussa", "Moussa Konaté", "", 40, false, "Saint-Denis", Role.Door, Party.House, "", "fr en", "Security. Polite giant. Reads a crowd in ten seconds.", .7f, .25f, .85f, .6f, .95f, .35f, "Awa", true, .85f, .45f, "Before this he taught history in Bamako.", "dark", "buzz", "black", "short", "jacket_security", "trousers_black", 1.93f, .75f, "earpiece"),
                P("diane", "Diane Leroux", "", 33, true, "Paris", Role.Photographer, Party.Promoter, "", "fr en", "Photographer. Three songs, no flash. Moves like a cat, says little until she likes you.", .55f, .3f, .85f, .55f, .7f, .5f, "", false, .7f, .3f, "Tonight she is testing whether she still enjoys this.", "light", "short", "black", "none", "tee_black", "jeans_black", 1.69f, .35f, "camera"),
                P("arthur", "Arthur Vidal", "", 21, false, "Paris", Role.LocalMusician, Party.Local, "Kiosque", "fr en", "Singer of the opening band. First time in a room this size. Talks too much when nervous.", .8f, .25f, .7f, .55f, .25f, .3f, "", false, .7f, .3f, "His father is coming to see him play for the first time.", "light", "messy", "black", "none", "tee_band", "jeans_black", 1.79f, .3f),
                P("lena", "Léna Bouvier", "", 22, true, "Paris", Role.LocalMusician, Party.Local, "Kiosque", "fr en", "Guitar in the opening band. Better than she thinks. Watches everyone's hands.", .6f, .3f, .85f, .6f, .5f, .3f, "", false, .7f, .3f, "She has an exam at eight tomorrow morning.", "light", "long", "black", "none", "hoodie_black", "skirt_black", 1.64f, .3f)
            };
        }

        // First meeting history: some already know each other from other years.
        public static void Bonds(World w)
        {
            var ps = w.people.Values.ToList();
            foreach (var a in ps) foreach (var b in ps)
            {
                if (a == b) continue; var x = a.To(b.id); bool sameBand = a.band == b.band && !string.IsNullOrEmpty(a.band) && a.party == b.party, busMates = a.sleepsOnBus && b.sleepsOnBus, sameHouse = a.party == Party.House && b.party == Party.House;
                if (sameBand) { x.introduced = true; x.known = .8f; x.like = .35f + (w.R() - .4f) * .4f; x.respect = .35f + (w.R() - .4f) * .3f; x.trust = .45f + w.R() * .25f; }
                else if (a.party == Party.Crew && (b.party == Party.Band || b.party == Party.Crew) || b.party == Party.Crew && a.party == Party.Band) { x.introduced = true; x.known = .5f; x.like = .2f + (w.R() - .4f) * .4f; x.respect = .25f + (w.R() - .4f) * .4f; x.trust = .25f + w.R() * .2f; }
                else if (busMates) { x.introduced = true; x.known = .25f; x.like = .12f + (w.R() - .4f) * .3f; x.respect = .1f; x.trust = .1f; }
                else if (sameHouse) { x.introduced = true; x.known = .55f; x.like = .25f + (w.R() - .4f) * .3f; x.respect = .3f; x.trust = .3f; }
            }
            Known(w, "gareth", "momo", "Hellfest, 2019: Momo lent him a console at two in the morning"); Known(w, "nadia", "bastien", "four shows in this room over six years"); Known(w, "tomasz", "lucile", "a festival in the rain in 2024"); Known(w, "clea", "ines", "school in Bastia");
        }

        static void Known(World w, string a, string b, string how)
        {
            if (!w.people.ContainsKey(a) || !w.people.ContainsKey(b)) return;
            foreach (var (x, y) in new[] { (a, b), (b, a) }) { var o = w.people[x].To(y); o.introduced = true; o.known = .4f; o.like = .35f; o.respect = .4f; o.trust = .3f; o.met = how; Social.Remember(w, w.people[x], y, "Know " + w.people[y].Short + " from before: " + how + ".", .7f, .6f); }
        }
    }
}
