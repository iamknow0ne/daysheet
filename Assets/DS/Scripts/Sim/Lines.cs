namespace DS.Sim
{
    // What people say and look like before anybody has done anything. By person, then by how they are.
    public static class Lines
    {
        public static Duo Morning(Person p, int minute)
        {
            bool noon = minute > 690;
            switch (p.id)
            {
                case "dylan": return noon ? ("Morning! Is it? Is it still? Don't sit on that one.", "Salut ! C'est encore le matin, là ? T'assieds pas sur celui-là.") : ("Morning! Mind your toes. Mind the ramp. Mind everything, actually.", "Salut ! Attention tes pieds. Attention la rampe. Attention à tout, en fait.");
                case "gareth": return noon ? ("Afternoon.", "Bon après-midi.") : ("Look at that. It walks.", "Tiens. Ça marche debout.");
                case "ilse": return ("Good morning. You slept?", "Bonjour. Tu as dormi ?");
                case "tomasz": return ("Don't talk to me. Nice hair.", "Me parle pas. Jolis cheveux.");
                case "clea": return ("Oh, it's alive! Did you take a hoodie last night? Tell me when you take a hoodie.", "Oh, ça vit ! T'as pris un hoodie hier ? Tu me dis quand tu prends un hoodie.");
                case "nadia": return ("Good, that's one. It's on the day sheet.", "Bien, ça fait un. C'est marqué sur la feuille de route.");
                default: return noon ? ("Afternoon.", "Bon après-midi.") : ("Morning.", "Salut.");
            }
        }

        public static Duo Chat(Person p, Road r)
        {
            // Nobody tells the same thing twice in a tour, if they can help it.
            string k = "chat_" + p.id; bool told = r.story.Flagged(k); r.story.flags[k] = r.w.t; if (told || p.id == "reece" && r.Day > 11) return Again(p, r);
            switch (p.id)
            {
                case "ffion": return ("What do you actually do all day? Not a trap. I've been watching and I can't tell.", "Tu fais quoi de tes journées, en vrai ? C'est pas un piège. J'observe et je vois pas.");
                case "callum": return ("Is it true you tune by ear on the... sorry. You don't have to answer that. Is it, though?", "C'est vrai que tu t'accordes à l'oreille sur... pardon. Réponds pas. Mais c'est vrai ?");
                case "priya": return ("I've already run eight K. I'm not showing off, I just need someone to know.", "J'ai déjà couru huit bornes. C'est pas pour frimer, j'ai juste besoin que quelqu'un le sache.");
                case "reece": return ("My boy stood up yesterday. On video. I've watched it forty times. He falls over at the end, it's class.", "Mon fils s'est mis debout hier. En vidéo. Je l'ai regardée quarante fois. Il se casse la gueule à la fin, c'est génial.");
                case "gareth": return ("So we're in Bratislava. No shower. The promoter says: river. I thought it was a brand.", "Donc on est à Bratislava. Pas de douche. L'orga dit : la rivière. J'ai cru que c'était une marque.");
                case "tomasz": return ("Morning is a very ugly light. Very honest. I don't like it.", "Le matin, c'est une lumière très moche. Très honnête. J'aime pas.");
                case "dylan": return ("I've a system. Shampoo in the hair before you go in. Saves forty seconds. I've thought about this a lot.", "J'ai un système. Le shampoing avant d'entrer. Tu gagnes quarante secondes. J'y ai beaucoup réfléchi.");
                case "clea": return ("A guy yesterday bought five of the same shirt. I asked. Quintuplets? No. He just likes it.", "Un mec hier a pris cinq fois le même T-shirt. J'ai demandé. Des quintuplés ? Non. Il l'aime bien, c'est tout.");
                case "ilse": return ("On every tour there is a green bag. It is never anyone's.", "Sur chaque tournée il y a une trousse verte. Elle est jamais à personne.");
                case "ruben": return ("If you could only eat one thing for the whole tour. Think. This is important.", "Si tu pouvais manger qu'un seul truc de toute la tournée. Réfléchis. C'est important.");
                case "kevin": return ("Listen to that shower. That's a six-eight.", "Écoute la douche. C'est du six-huit.");
                case "sacha": return ("Eleven minutes on average. I timed it. Not to judge. To know.", "Onze minutes en moyenne. J'ai chronométré. Pas pour juger. Pour savoir.");
                case "malik": return ("Ten euros says whoever's in there is doing their hair. There's no hair on this tour worth that.", "Dix euros que là-dedans ça se coiffe. Y a pas un seul cheveu sur cette tournée qui mérite ça.");
                case "theo": return ("Shh. No. Sorry. Good morning.", "Chut. Non. Pardon. Bonjour.");
                case "nadia": return ("If I'm not out in five minutes the tour is cancelled.", "Si je suis pas sortie dans cinq minutes, la tournée est annulée.");
                default: return ("You sleep?", "T'as dormi ?");
            }
        }

        static Duo Again(Person p, Road r)
        {
            if (p.id == "reece") return ("He walks now. He walks into things. Tasha says he gets that from me.", "Il marche, maintenant. Il marche dans les choses. Tasha dit qu'il tient ça de moi.");
            switch ((r.Day + p.id.Length) % 6)
            {
                case 0: return ("Name three cities we've played. In order. ...No, me neither.", "Cite trois villes où on a joué. Dans l'ordre. ...Non, moi non plus.");
                case 1: return ("I dreamt I was in a queue for a shower. I woke up and I was.", "J'ai rêvé que je faisais la queue pour une douche. Je me suis levé et c'était vrai.".Replace("levé", p.look.woman ? "levée" : "levé"));
                case 2: return ("Last night somebody laughed in their sleep. For ages. I was so jealous.", "Cette nuit quelqu'un a ri en dormant. Longtemps. J'étais trop jaloux.".Replace("jaloux", p.look.woman ? "jalouse" : "jaloux"));
                case 3: return ("You know what I miss? A drawer. Just a drawer with things in it.", "Tu sais ce qui me manque ? Un tiroir. Juste un tiroir avec des trucs dedans.");
                case 4: return ("I've started saying “hello {city}” to supermarkets.".Replace("{city}", r.City), "Je commence à dire « bonsoir {city} » dans les supermarchés.".Replace("{city}", r.Stop.In(true)));
                default: return ("If the water's hot, scream once. If it's cold, scream twice.", "Si l'eau est chaude, crie une fois. Si elle est froide, deux fois.");
            }
        }

        // ---------------------------------------------------------------- calls home: where you stand, what you hear about, what silence sounds like

        static Duo Turn(Road r, string key, params Duo[] of) { int n = r.story.flags.TryGetValue(key, out int i) ? i : r.w.rng.Next(of.Length); r.story.flags[key] = (n + 1) % of.Length; return of[n % of.Length]; }

        public static Duo Spot(Road r) => Turn(r, "#spot",
            ("The quiet spot is between a fire door and a bin.", "Le coin tranquille est entre une porte coupe-feu et une poubelle."), ("You walk in circles round a parked van that isn't yours.", "Tu tournes en rond autour d'une camionnette qui n'est pas à vous."),
            ("One bar of signal, if you stand on the third step and lean.", "Une barre de réseau, sur la troisième marche, en se penchant."), ("You've found a stairwell with a good echo and a bad smell.", "Tu as trouvé une cage d'escalier avec un bel écho et une mauvaise odeur."),
            ("Behind you, somebody starts a forklift. You move. They start another one.", "Derrière toi, quelqu'un démarre un chariot élévateur. Tu te déplaces. On en démarre un autre."), ("You're facing a wall, one finger in the other ear, like everybody on every tour.", "Tu es face à un mur, un doigt dans l'autre oreille, comme tout le monde sur toutes les tournées."),
            ("A bench. An actual bench. You look round for the catch.", "Un banc. Un vrai banc. Tu cherches le piège."), ("From here you can hear the kick drum, and hope that the phone can't.", "D'ici tu entends la grosse caisse, et tu espères que le téléphone non."));

        public static Duo Theirs(Road r) => Turn(r, "#theirs",
            ("It's about the neighbour, a boiler, a colleague called Denis. You say “no!” at the right moments, and mean it.", "Ça parle du voisin, de la chaudière, d'un collègue qui s'appelle Denis. Tu dis « non ! » aux bons moments, et tu le penses."), ("Denis has resigned. By e-mail. With a poem. You ask for the poem. You get the poem.", "Denis a démissionné. Par mail. Avec un poème. Tu demandes le poème. Tu as droit au poème."),
            ("There's a new café where the bank was, and it's bad, and everyone goes. You can picture the corner exactly.", "Il y a un nouveau café à la place de la banque, il est mauvais, et tout le monde y va. Tu revois le coin de la rue parfaitement."), ("A long story about a parking space. By the end you're ready to fight for that parking space.", "Une longue histoire de place de parking. À la fin, tu es {me?prêt|prête} à te battre pour cette place de parking."),
            ("The plant on the landing has died, been buried and grown back. You had missed the whole thing.", "La plante du palier est morte, a été enterrée et a repoussé. Tu avais tout raté."), ("A bad night, a stupid meeting, rain. Nothing to fix. You don't try to fix it.", "Une mauvaise nuit, une réunion idiote, la pluie. Rien à réparer. Tu n'essaies pas de réparer."),
            ("You're told the plot of a series, episode by episode, with voices. You'll never watch it. It's the best thing on.", "On te raconte une série, épisode par épisode, avec les voix. Tu ne la regarderas jamais. C'est ce qu'il y a de mieux en ce moment."), ("Somebody cut in front of {P} at the post office. {P} said something. You make {P} tell it three times.", "Quelqu'un a grillé {P} à la poste. {P} a dit un truc. Tu te le fais raconter trois fois."));

        public static Duo Stay(Road r) => Turn(r, "#stay",
            ("{P} does the washing-up. You listen to it. Plates, water, a radio. It is the best sound on this tour.", "{P} fait la vaisselle. Tu écoutes. Les assiettes, l'eau, une radio. C'est le meilleur son de cette tournée."), ("Neither of you says anything for four minutes. Then: “Still there?” “Still here.” That's the whole call.", "Personne ne dit rien pendant quatre minutes. Puis : « T'es là ? » « Je suis là. » C'est tout l'appel."),
            ("{P} reads you the back of a cereal box. Slowly. All of it. Then the ingredients.", "{P} te lit le dos d'un paquet de céréales. Lentement. En entier. Puis les ingrédients."), ("You hear keys, a door, the stairs, the street. {P} has taken you out for a walk, in a pocket.", "Tu entends des clés, une porte, l'escalier, la rue. {P} t'a {me?emmené|emmenée} en promenade, dans une poche."),
            ("Breathing, and a page turning now and then. {P} is reading. You could sleep standing up.", "Une respiration, et une page qui tourne de temps en temps. {P} lit. Tu pourrais dormir debout."));

        // The core remembers some things in plain English. The same, in French.
        public static string French(string why, Person me)
        {
            bool f = me.look.woman; string E(string s) => s.Replace("(e)", f ? "e" : "");
            switch (why)
            {
                case "came over and introduced themselves": return E("est venu(e) se présenter"); case "said hello": return "m'a dit bonjour"; case "said thank you for the work": return "m'a remercié pour le boulot"; case "asked how I was": return "m'a demandé comment j'allais"; case "noticed I wasn't great and asked": return "a vu que ça n'allait pas et m'a posé la question"; case "offered a hand while I was working": return "m'a proposé un coup de main pendant que je bossais"; case "offered to help": return E("s'est proposé(e) pour aider");
                case "made me laugh": return "m'a fait rire"; case "made jokes while I was trying to work": return "a fait des blagues pendant que j'essayais de bosser"; case "made a joke that fell flat": return "a fait une blague qui est tombée à plat"; case "said something kind about my work": return "a dit un truc gentil sur mon travail"; case "opened up to me": return E("s'est confié(e) à moi"); case "told me a lot for someone I barely know": return "m'a raconté beaucoup de choses pour quelqu'un que je connais à peine"; case "complained to me while I was working": return E("s'est plaint(e) à moi pendant que je bossais"); case "complained": return E("s'est plaint(e)");
                case "snapped at me": return "m'a mal parlé"; case "apologised, and meant it": return E("s'est excusé(e), pour de vrai"); case "walked past without a word": return E("est passé(e) sans un mot"); case "asked me along": return "m'a proposé de venir"; case "talked about someone behind their back": return "a parlé de quelqu'un dans son dos"; case "introduced themselves twice, didn't remember we'd met": return E("s'est présenté(e) deux fois, sans se rappeler qu'on s'était déjà vus"); case "kept asking me things while I was busy": return E("n'a pas arrêté de me poser des questions pendant que j'étais occupé"); default: return null;
            }
        }

        // How somebody is, in one word, from the outside.
        public static string State(Person p)
        {
            bool tired = p[Need.Sleep] > .5f, low = p.mood < .42f, home = p.home.partner != null && p.home.partnerMood < .4f;
            return low && home ? "home" : low ? "low" : tired ? "tired" : p.mood > .64f ? "bright" : "plain";
        }

        // How each of them comes through the door in the morning: the band, one by one, each in their own weather.
        public static Duo Entrance(Person p, World w)
        {
            string s = State(p);
            switch (p.id + "." + s)
            {
                case "theo.bright": return ("Théo comes in with wet hair and says “Morning” out loud, a whole word. Two people look up to check.", "Théo entre, les cheveux mouillés, et dit « Salut » à voix haute, un mot entier. Deux personnes lèvent la tête pour vérifier.");
                case "theo.plain": return ("Théo. Scarf, hood, one hand up: don't make me speak. He takes hot water with nothing in it.", "Théo. Écharpe, capuche, une main levée : me faites pas parler. Il prend de l'eau chaude avec rien dedans.");
                case "theo.tired": return ("Théo sits down before he has finished arriving. He swallows, waits, and touches his throat as if it belonged to someone else.", "Théo s'assied avant d'avoir fini d'arriver. Il avale, attend, et se touche la gorge comme si elle était à quelqu'un d'autre.");
                case "theo.low": return ("Théo takes the table by the pillar. He turns the cup a quarter turn, then another quarter. He isn't drinking it.", "Théo prend la table derrière le poteau. Il tourne sa tasse d'un quart, puis d'un autre quart. Il ne la boit pas.");
                case "theo.home": return ("Théo comes in off the phone. He puts it on the table, screen up, and watches it not ring.", "Théo raccroche en entrant. Il pose le téléphone sur la table, écran vers le haut, et le regarde ne pas sonner.");
                case "malik.bright": return ("You hear Malik before you see him: he's doing the voice of the satnav, for the cook.", "Tu entends Malik avant de le voir : il fait la voix du GPS, pour la cuisine.");
                case "malik.plain": return ("Malik steals a piece of bread from your plate and only then says hello.", "Malik te vole un bout de pain, et seulement après dit bonjour.");
                case "malik.tired": return ("Malik in sunglasses. Indoors. In March. “It's for you,” he says. “I'm protecting you.”", "Malik en lunettes de soleil. À l'intérieur. En mars. « C'est pour vous, dit-il. Je vous protège. »");
                case "malik.low": case "malik.home": return ("Malik says nothing funny for four whole minutes. He's reading something on his phone, and he tips the screen away when you sit.", "Malik ne dit rien de drôle pendant quatre minutes entières. Il lit un truc sur son téléphone, et incline l'écran quand tu t'assieds.");
                case "sacha.bright": return ("Sacha arrives with everybody's per diems in envelopes and is almost humming.", "Sacha arrive avec les défraiements de tout le monde dans des enveloppes, et elle chantonne presque.");
                case "sacha.plain": return ("Sacha: beanie, black coffee, notebook. She has already been outside. She has always already been outside.", "Sacha : bonnet, café noir, carnet. Elle est déjà sortie. Elle est toujours déjà sortie.");
                case "sacha.tired": return ("Sacha puts salt in her coffee, tastes it, thinks about it, and keeps drinking.", "Sacha met du sel dans son café, goûte, réfléchit, et continue de le boire.");
                case "sacha.low": case "sacha.home": return ("Sacha has a spreadsheet open. When you come close, she closes it. When you go away, you hear it open.", "Sacha a un tableau ouvert. Quand tu approches, elle le ferme. Quand tu t'éloignes, tu l'entends le rouvrir.");
                case "ruben.bright": return ("Ruben comes in with his arms open, as if the buffet had won something.", "Ruben entre les bras ouverts, comme si le buffet avait gagné quelque chose.");
                case "ruben.plain": return ("Ruben: cap, shorts, three eggs. “Good morning to me.”", "Ruben : casquette, short, trois œufs. « Bonjour moi. »");
                case "ruben.tired": return ("Ruben has his T-shirt on backwards. Everyone sees it. Nobody will tell him before tonight.", "Ruben a mis son T-shirt à l'envers. Tout le monde le voit. Personne ne lui dira avant ce soir.");
                case "ruben.low": case "ruben.home": return ("Ruben wraps two rolls in a napkin, for later. He does it well. He has done it before.", "Ruben emballe deux petits pains dans une serviette, pour plus tard. Il fait ça bien. Ce n'est pas la première fois.");
                case "kevin.bright": return ("Kéké is in a good mood. It is more worrying than the other one. He has flour on his sleeve and won't say why.", "Kéké est de bonne humeur. C'est plus inquiétant que l'inverse. Il a de la farine sur la manche et refuse d'expliquer.");
                case "kevin.plain": return ("Kéké. No eye contact. A hand goes up: before coffee, there is nobody here.", "Kéké. Pas un regard. Une main se lève : avant le café, il n'y a personne.");
                case "kevin.tired": return ("Kéké lowers himself onto a chair in three movements, like furniture being delivered. “It's fine,” he says. Nobody asked.", "Kéké descend sur une chaise en trois mouvements, comme un meuble qu'on livre. « Ça va », dit-il. Personne n'avait demandé.");
                case "kevin.low": return ("Kéké eats standing, looking at a picture on his phone. A small girl, a cake, four candles. He puts it away when he sees you see it.", "Kéké mange debout, en regardant une photo sur son téléphone. Une petite fille, un gâteau, quatre bougies. Il le range quand il voit que tu as vu.");
                case "kevin.home": return ("Kéké comes in from the street, phone in his fist. “She says she's not angry.” He looks at the eggs. “She says it very calmly.”", "Kéké rentre de la rue, le téléphone dans le poing. « Elle dit qu'elle est pas fâchée. » Il regarde les œufs. « Elle le dit très calmement. »");
            }
            string n = p.Short;
            switch (s)
            {
                case "bright": return (n + " has slept. Really slept. It lights up two tables.", n + " a dormi. Vraiment dormi. Ça éclaire deux tables.");
                case "tired": return (n + " stands in front of the coffee and waits for instructions.", n + " se plante devant le café et attend les instructions.");
                case "low": case "home": return (n + " takes the chair in the corner, back to the room.", n + " prend la chaise du coin, dos à la salle.");
                default: return (n + " comes in, nods at the bread, sits.", n + " entre, salue le pain, s'assied.");
            }
        }

        // What a day looks like from the bunk, before anything has happened. One of these opens each morning after the first.
        public static Duo Dawn(Road r)
        {
            var w = r.w; int n = w.rng.Next(6); if (r.Stop.kind == "festival") return ("A ceiling, very close. You had forgotten how close. {clue}", "Un plafond, très près. Tu avais oublié à quel point. {clue}");
            if (r.Stop.kind == "off") return n < 2 ? ("No engine, no trolley, no voices. A real wall next to you. It takes a minute to remember that this is what a day off sounds like.", "Pas de moteur, pas de chariot, pas de voix. Un vrai mur à côté de toi. Il faut une minute pour se rappeler que c'est le bruit d'un off.") : n < 4 ? ("A bed that doesn't move. You wake up holding on to it.", "Un lit qui ne bouge pas. Tu te réveilles en t'y accrochant.") : ("Day off. You sleep until your body has no more ideas.", "Un off. Tu dors jusqu'à ce que ton corps n'ait plus d'idées.");
            switch (r.phase)
            {
                case Phase.Chaos: return n < 3 ? ("A ceiling, very close. {clue}", "Un plafond, très près. {clue}") : ("Somebody's alarm. Not yours. Not theirs either, apparently.", "Le réveil de quelqu'un. Pas le tien. Pas le leur non plus, visiblement.");
                case Phase.Honeymoon: return n < 3 ? ("You wake up before the phone, and know where the kettle is in the dark. That's new.", "Tu te réveilles avant le téléphone, et tu trouves la bouilloire dans le noir. C'est nouveau.") : ("{clue} You laughed yesterday until your ribs hurt, and they still do.", "{clue} Hier tu as ri à en avoir mal aux côtes, et tu as encore mal.");
                case Phase.Groove: return n < 3 ? ("What city was yesterday? It doesn't come. It doesn't matter. {clue}", "C'était quoi, la ville d'hier ? Ça ne vient pas. Ça ne fait rien. {clue}") : ("Your feet find your shoes. Your hand finds the rail. The bus has learned you.", "Tes pieds trouvent tes chaussures. Ta main trouve la rampe. Le bus t'a {me?appris|apprise}.");
                case Phase.Wall: return n < 2 ? ("Someone is chewing. Two curtains away someone is chewing, and you lie there and hate them.", "Quelqu'un mâche. À deux rideaux de toi quelqu'un mâche, et tu restes là à le haïr.") : n < 4 ? ("The same bunk. The same hoodie smell. For a second you can't picture your own kitchen.", "La même bannette. La même odeur de sweat. Pendant une seconde, tu n'arrives plus à voir ta propre cuisine.") : ("{clue} You look at it for a while. It looks back.", "{clue} Tu regardes ça un moment. Ça te regarde aussi.");
                case Phase.Tunnel: return n < 3 ? ("Everything hurts in the usual places. Good morning, usual places.", "Tout fait mal aux endroits habituels. Bonjour, endroits habituels.") : ("“What city is it?” says a curtain. “Tuesday,” says another curtain.", "« On est où, là ? » dit un rideau. « Mardi », dit un autre rideau.");
                default: return n < 3 ? ("You count. You didn't mean to count. {left} left.", "Tu comptes. Tu ne voulais pas compter. Encore {left}.") : ("For the first time in weeks you are awake early and in no hurry for it to be over.", "Pour la première fois depuis des semaines tu te réveilles tôt, sans être {me?pressé|pressée} que ça finisse.");
            }
        }
    }
}
