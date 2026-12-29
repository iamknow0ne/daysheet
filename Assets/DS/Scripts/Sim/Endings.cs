using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // October. The last page: where they are now. One line each, from how their own story ended, not from how nice you were.
    public static class Endings
    {
        public class Later { public Person who; public Duo line; public int close; }        // close: 2 you still write, 1 fine, -1 you would cross the road

        public static List<Later> Of(Road r)
        {
            var me = r.w.Player; var l = new List<Later>();
            foreach (var id in r.Mates)
            {
                if (!r.w.people.TryGetValue(id, out var p) && !r.met.TryGetValue(id, out p) || p.isPlayer) continue; var line = Line(id, r.arcs.TryGetValue(id, out var a) ? a.end ?? "" : ""); if (line.Empty) continue; var b = me != null ? p.To(me.id) : null;
                l.Add(new Later { who = p, line = line, close = b == null ? 0 : b.known > .45f && b.Warm > .62f ? 2 : b.Warm < .3f || b.strain > .55f ? -1 : 1 });
            }
            foreach (var x in l.Where(x => x.close == 2).OrderByDescending(x => x.who.To(me.id).Warm).Skip(3).ToList()) x.close = 1; foreach (var x in l.Where(x => x.close == -1).OrderBy(x => x.who.To(me.id).Warm).Skip(2).ToList()) x.close = 1; return l;
        }

        static Duo Line(string id, string end)
        {
            switch (id + "." + end)
            {
                case "malik.stays": return ("Still in the band. Says it's because of the coffee.", "Toujours dans le groupe. À cause du café, dit-il.");
                case "malik.leaves_well": return ("Plays arenas. Sends photographs of the catering, never of the crowd.", "Joue dans des stades. Envoie des photos du catering, jamais du public.");
                case "malik.leaves_badly": return ("Plays for somebody else. There are posters. Neither of you has asked for the capo back.", "Joue pour d'autres. Il y a des affiches. Personne n'a réclamé son capodastre.");
                case "theo.looked_after": return ("Does his voice exercises every morning at eight. The neighbours know them by heart.", "Fait ses exercices de voix tous les matins à huit heures. Les voisins les connaissent par cœur.");
                case "theo.silenced": return ("Sings again since August. Talks less. Nobody minds either.", "Rechante depuis août. Parle moins. Personne ne s'en plaint.");
                case "theo.got_through": return ("Was told to rest for a month. Managed nine days, which is his record.", "Devait se reposer un mois. A tenu neuf jours, et c'est son record.");
                case "sacha.told": return ("There are two signatures on the account now. She has started sleeping.", "Il y a deux signatures sur le compte, maintenant. Elle s'est remise à dormir.");
                case "sacha.found_out": return ("Shares the spreadsheet with everybody. Nobody opens it. That was never the point.", "Partage son tableau avec tout le monde. Personne ne l'ouvre. C'était pas la question.");
                case "sacha.shouted": return ("Lets somebody else do the books. Checks them at night.", "Laisse quelqu'un d'autre faire les comptes. Les vérifie la nuit.");
                case "ruben.caught_up": return ("Paid the third month. Rang everybody to say so, one after the other.", "A payé le troisième mois. A appelé tout le monde pour le dire, un par un.");
                case "ruben.sold_the_bass": return ("Found a bass just like his in a shop in Montreuil. It was his. It costs more now.", "A trouvé dans une boutique de Montreuil une basse comme la sienne. C'était la sienne. Elle coûte plus cher.");
                case "ruben.mother": return ("Lives at his mother's. You're expected on Sundays. It isn't a question.", "Vit chez sa mère. On t'attend le dimanche. C'est pas une question.");
                case "kevin.nancy": return ("His daughter has a drum kit now. The neighbours have written a letter. He framed it.", "Sa fille a une batterie, maintenant. Les voisins ont écrit une lettre. Il l'a encadrée.");
                case "kevin.nancy_alone": return ("Home for every bedtime since April. Falls asleep before she does.", "Là tous les soirs pour le coucher depuis avril. S'endort avant elle.");
                case "nadia.office": return ("Owns a plant. It's doing well. She watches it like a load-out.", "A une plante. Elle va bien. Elle la surveille comme un load-out.");
                case "nadia.one_more": return ("Somewhere in Europe, in a car park, walking. Answers in four seconds.", "Quelque part en Europe, sur un parking, en train de marcher. Répond en quatre secondes.");
                case "gareth.tested": return ("Wears two very small hearing aids and tells everyone the price. Ilse says the mix has never been better.", "Porte deux tout petits appareils et dit le prix à tout le monde. D'après Ilse, le mix n'a jamais été aussi bon.");
                case "gareth.said_nothing": return ("Tilts his head to the right in photographs, too.", "Penche la tête à droite sur les photos aussi.");
                case "ilse.house": return ("The roof is on. There's a room for whoever is passing through Ghent. Somebody always is.", "Le toit est posé. Il y a une chambre pour qui passe par Gand. Il y a toujours quelqu'un.");
                case "ilse.no_house": return ("Still looking. Has an opinion on every road in Flanders.", "Cherche encore. A un avis sur toutes les routes de Flandre.");
                case "tomasz.rang_his_sister": return ("Lunch in Katowice lasted a week. He knows his nephew's name now, and the dog's.", "Le déjeuner à Katowice a duré une semaine. Il connaît le prénom de son neveu, maintenant, et celui du chien.");
                case "tomasz.another_tour": return ("On his third tour since yours. Sends you sunsets from loading docks.", "En est à sa troisième tournée depuis la vôtre. T'envoie des couchers de soleil depuis des quais de déchargement.");
                case "dylan.went_down": return ("Does his exercises on a mat, side of stage, and makes everybody watch. Still has the job.", "Fait ses exercices sur un tapis, côté scène, et oblige tout le monde à regarder. A toujours le poste.");
                case "dylan.lighter": return ("Still pointing. The others are still lifting. A school in Limerick has asked him to teach it.", "Montre toujours. Les autres portent toujours. Une école de Limerick lui a demandé de l'enseigner.");
                case "clea.her_people": return ("Runs merch for three bands. Still remembers the man in Göttingen with the two hats.", "Tient le merch de trois groupes. Se souvient encore du type de Göttingen avec ses deux chapeaux.");
                case "clea.hooked": return ("Got her bunk. Bottom left, by the stairs. Her name is written under the mattress.", "A eu sa bannette. En bas à gauche, près de l'escalier. Son nom est écrit sous le matelas.");
                case "clea.not_again": return ("Works in Bastia and has evenings. Took a ferry and two trains to see one show. Complained about both trains.", "Travaille à Bastia et a des soirées. A pris un ferry et deux trains pour voir un concert. S'est plainte des deux trains.");
                case "horst.farewell": return ("Grows tomatoes in Kassel. The whiteboard hangs in the greenhouse. The signatures have faded a little.", "Fait pousser des tomates à Kassel. Le tableau blanc est accroché dans la serre. Les signatures ont un peu pâli.");
                case "ffion.even": return ("The eleven euros are framed in the rehearsal room. The second record is louder.", "Les onze euros sont encadrés dans le local de répète. Le deuxième disque est plus fort.");
                case "ffion.her_mum": return ("Has paid her mother back half. Her mother bought two T-shirts with it.", "A remboursé la moitié à sa mère. Sa mère a acheté deux T-shirts avec.");
                case "ffion.still_owing": return ("Does the mornings in a café in Bristol and writes in the afternoon. The songs are better than she says.", "Fait les matins dans un café de Bristol et écrit l'après-midi. Les morceaux sont meilleurs qu'elle ne le dit.");
                case "callum.played": return ("Has a setlist on his wall with three names on the last song. One of them is yours.", "A une setlist au mur, avec trois noms sur le dernier morceau. Un des trois est le tien.");
                case "callum.never_said": return ("Wrote you a long message in May. It started with: what I meant to say.", "T'a écrit un long message en mai. Ça commençait par : ce que je voulais dire.");
                case "priya.stays": return ("Still drumming. Ran a marathon between two shows and will tell you her time.", "Joue toujours. A couru un marathon entre deux concerts et te dira son temps.");
                case "priya.goes_back": return ("Back on the ward since May. Taps on the trolleys. The patients have started asking for things.", "De retour à l'hôpital depuis mai. Tape des rythmes sur les chariots. Les patients commencent à demander des morceaux.");
                case "reece.the_film": return ("His son has watched the film nineteen times. He waves back at Horst. Both times.", "Son fils a regardé le film dix-neuf fois. Il répond au coucou de Horst. Les deux fois.");
            }
            switch (id)
            {
                case "malik": return ("Never told anybody who had rung him that spring. Plays better than ever, which is a kind of answer.", "N'a jamais dit qui l'avait appelé ce printemps-là. Joue mieux que jamais, et c'est une sorte de réponse.");
                case "theo": return ("Has written nine songs with very few high notes in them.", "A écrit neuf morceaux avec très peu de notes hautes.");
                case "sacha": return ("Still brings the laptop to breakfast.", "Vient toujours au petit-déj avec son ordinateur.");
                case "ruben": return ("Says he's fine, and asks if you're going to finish that.", "Dit que ça va, et demande si tu finis ton assiette.");
                case "kevin": return ("Rings home at seven now, wherever he is. Not at nine. At seven.", "Appelle chez lui à dix-neuf heures, maintenant, où qu'il soit. Pas à vingt et une. À dix-neuf.");
                case "nadia": return ("There's a letter on her fridge she still hasn't answered.", "Il y a sur son frigo une lettre à laquelle elle n'a toujours pas répondu.");
                case "gareth": return ("Every story still starts in Bratislava. There are more of them now, and some have you in them.", "Toutes ses histoires commencent encore à Bratislava. Il y en a de nouvelles, et tu es dans certaines.");
                case "ilse": return ("Home for eleven weeks this year. She counted them out loud.", "Onze semaines à la maison cette année. Elle les a comptées à voix haute.");
                case "tomasz": return ("Nobody quite knows where he is. The lights there are very good.", "Personne ne sait très bien où il est. Les lumières y sont magnifiques.");
                case "dylan": return ("Has bought a trolley. Talks about it as others talk about a car.", "S'est acheté un diable. En parle comme d'autres parlent de leur voiture.");
                case "clea": return ("Can still fold a T-shirt in two seconds, and does, at other people's houses.", "Plie toujours un T-shirt en deux secondes, y compris chez les autres.");
                case "horst": return ("Retired in April. Still wakes at four and checks the tyres of a car that isn't going anywhere.", "À la retraite depuis avril. Se réveille encore à quatre heures pour vérifier les pneus d'une voiture qui ne va nulle part.");
                case "ffion": return ("Has started a song called Eleven Euros. It has no end yet.", "A commencé un morceau qui s'appelle Onze euros. Il n'a pas encore de fin.");
                case "callum": return ("Bought the same amp as you. Hopes you won't notice.", "S'est acheté le même ampli que toi. Espère que ça ne se voit pas.");
                case "priya": return ("Has run in forty-one cities. Keeps a list. Yours is on it.", "A couru dans quarante et une villes. Elle a une liste. La tienne y est.");
                case "reece": return ("Drives slower since his son asked him to.", "Roule moins vite depuis que son fils le lui a demandé.");
            }
            return default;
        }

        // And you.
        public static Duo You(Road r)
        {
            var me = r.w.Player; string p = me?.home.partner; float q = me?.home.partnerMood ?? .5f;
            if (p == null) return ("There are pictures over the pale rectangles now. You took your time choosing them.", "Il y a des cadres sur les rectangles clairs, maintenant. Tu as pris ton temps pour les choisir.");
            if (q > .62f) return ("There is one calendar on the fridge, in two colours. " + p + " writes in both.", "Il y a un seul calendrier sur le frigo, en deux couleurs. " + p + " écrit dans les deux.");
            if (q > .35f) return (p + " and you are all right. You ask before you say yes now. Mostly.", "Avec " + p + ", ça va. Tu demandes avant de dire oui, maintenant. En général.");
            return (p + " has the flat. You have the records. You're both polite on the phone.", p + " a gardé l'appartement. Toi, les disques. Au téléphone, vous êtes très polis.");
        }

        public static Duo Next(Road r) => r.over == "home"
            ? ("They finished the tour. They kept your bunk empty and used it for coats. The next one starts in February, and they've asked.", "Le groupe a fini la tournée. Ta bannette est restée vide, avec les manteaux dessus. La prochaine commence en février, et on t'a posé la question.")
            : ("Four weeks, from the ninth of November. Same crew, nearly. You'll wake up in a street you have to look up.", "Quatre semaines, à partir du neuf novembre. La même équipe, presque. Tu te réveilleras dans une rue dont il faudra chercher le nom.");
    }
}
