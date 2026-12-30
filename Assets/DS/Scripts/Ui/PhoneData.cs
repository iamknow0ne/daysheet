using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    public class Thread
    {
        public string id, name, about; public string[] who; public readonly List<Sms> all = new List<Sms>(); public bool typing, group; public int seen = -1;       // seen: minute they last read us
        public int Unread { get { int n = 0; foreach (var m in all) if (!m.mine && !m.read) n++; return n; } }
        public Sms Last => all.Count > 0 ? all[all.Count - 1] : null;
        public bool Owes => Last != null && !Last.mine && Last.t < (Tour.world?.t ?? 0) - 60;
    }
    public class Ping { public string app, title, text; public int t; public string thread; }
    public class Net { public string name, pass; public Func<string, string, bool> reach; public bool known; }
    public class Song { public string name, note; public int seconds; public Song(string n, int s, string o = "") { name = n; seconds = s; note = o; } }
    public class Leg { public string date, frDate, city, room, note, frNote; public bool off; }
    public class Money { public string label, fr; public float amount; public int day; }

    // Everything the phone holds, apart from how it looks.
    public static class Pocket
    {
        public static readonly List<Thread> threads = new List<Thread>(); public static readonly List<Ping> notices = new List<Ping>(); public static readonly List<string> photos = new List<string>(); public static readonly List<(string name, bool ok)> guests = new List<(string, bool)>();
        public static readonly HashSet<string> found = new HashSet<string>(); public static readonly HashSet<string> told = new HashSet<string>();
        public static readonly List<(string who, int t, bool mine, bool missed, int seconds)> calls = new List<(string, int, bool, bool, int)>();
        public static List<Net> nets; public static List<Song> set; public static List<Leg> next; public static List<Money> money; public static int guestMax = 10, guestClose = M.At("16:00"); public static float balance; public static string drive, count; public static List<(string, string)> venue;
        public static readonly Dictionary<string, Person> home = new Dictionary<string, Person>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        public static void Clear() { threads.Clear(); notices.Clear(); photos.Clear(); guests.Clear(); found.Clear(); told.Clear(); calls.Clear(); home.Clear(); nets = null; set = null; next = null; money = null; drive = count = null; venue = null; }

        static string T(string e, string f) => Say.T(e, f);

        // What the phone and the feet have learnt, for the saved game. Load after Tour.Begin.
        [Serializable] class Kept { public List<string> found, told, photos, guests, nets; public string joined; public float battery; public bool data, plane, hush; public int night; }
        public static string Save() => JsonUtility.ToJson(new Kept { found = found.ToList(), told = told.ToList(), photos = photos, guests = guests.Select(g => (g.ok ? "+" : "-") + g.name).ToList(), nets = nets?.Where(n => n.known).Select(n => n.name).ToList(), joined = Phone.joined?.name, battery = Phone.battery, data = Phone.data, plane = Phone.plane, hush = Phone.hush, night = Phone.night });
        public static void Load(string json)
        {
            if (string.IsNullOrEmpty(json)) return; var k = JsonUtility.FromJson<Kept>(json); found.UnionWith(k.found); told.UnionWith(k.told); photos.Clear(); photos.AddRange(k.photos); guests.Clear(); guests.AddRange(k.guests.Select(g => (g.Substring(1), g[0] == '+'))); if (nets != null) foreach (var n in nets) if (k.nets.Contains(n.name)) n.known = true; Phone.joined = nets?.FirstOrDefault(n => n.name == k.joined); Phone.battery = k.battery; Phone.data = k.data; Phone.plane = k.plane; Phone.hush = k.hush; Phone.night = k.night; Phone.It?.Redraw();
        }

        public static Thread Get(string id)
        {
            var t = threads.FirstOrDefault(x => x.id == id); if (t != null) return t; var me = Tour.me; t = new Thread { id = id, name = id, who = new[] { id } };
            switch (id)
            {
                case "partner": t.name = me?.home.partner ?? "Alex"; break;
                case "mum": t.name = T("Mum", "Maman"); break; case "dad": t.name = T("Dad", "Papa"); break;
                case "band": t.name = T("the idiots", "les idiots"); t.group = true; t.about = T("The band", "Le groupe"); break;
                case "tm": t.name = "TOUR / " + (me?.band ?? ""); t.group = true; t.about = T("Everyone on the bus", "Tout le bus"); break;
                case "manager": t.name = "Hugo Manager"; break; case "friend": t.name = "Bastos"; break; case "bank": t.name = "Banque Cormier"; break;
                default: if (Tour.world != null && Tour.world.people.TryGetValue(id, out var p)) t.name = p.name; break;
            }
            threads.Add(t); return t;
        }
        public static string Sender(string from) { int i = from.IndexOf(':'); return i < 0 ? from : from.Substring(i + 1); }
        public static string Box(string from) { int i = from.IndexOf(':'); return i < 0 ? from : from.Substring(0, i); }
        public static string NameOf(string id) => Tour.world != null && Tour.world.people.TryGetValue(id, out var p) ? p.Short : Get(id).name;

        // Someone at the other end of a call, as a person, so that a mind can answer for them.
        static readonly HashSet<string> men = new HashSet<string>("adam adrien alain alex alexandre antoine arnaud arthur ben benjamin bruno charles chris clement damien daniel david dylan eric etienne fabien florian francois fred gabriel george guillaume hugo jack jacques james jean jerome joe john jonas jules julien karim kevin laurent leo louis luc lucas marc mark martin mathieu matt max maxime mehdi michael mike nathan nick nicolas olivier oscar paul peter pierre quentin remi richard rob romain samir sam sebastien simon stephane sylvain theo thibault thomas tim tom valentin victor vincent will xavier yann yannick".Split(' '));
        static bool Man(string n) { n = new string((n ?? "").Trim().ToLowerInvariant().Normalize(System.Text.NormalizationForm.FormD).Where(c => char.IsLetter(c) || c == ' ').ToArray()); return men.Contains(n.Split(' ')[0]); }
        public static Person Voice(string id)
        {
            if (Tour.world != null && Tour.world.people.TryGetValue(id, out var p)) return p; if (home.TryGetValue(id, out p)) return p; var me = Tour.me; var t = Get(id);
            p = new Person { id = id, name = t.name, nick = t.name, from = me?.home.city, party = Party.Home, role = id == "partner" ? Role.Partner : id == "mum" || id == "dad" ? Role.Parent : id == "manager" ? Role.Manager : Role.Friend, speaks = new[] { Say.french ? "fr" : "en" } };
            if (id == "partner" && me != null) { p.mood = .25f + me.home.partnerMood * .5f; var b = p.To(me.id); b.introduced = true; b.known = 1; b.like = .6f; b.trust = .5f; b.strain = (1 - me.home.partnerMood) * .7f; p.manner = "Has a job and a life at home. Loves them. Tired of being told about load-outs."; } else if (me != null) { var b = p.To(me.id); b.introduced = true; b.known = .9f; b.like = .6f; b.trust = .6f; }
            p.look.woman = id == "mum" || id == "partner" && (Tour.road?.phone?.love != null && Tour.road.phone.love.gender < 2 ? Tour.road.phone.love.gender == 1 : !Man(p.name)); p.age = p.look.age = id == "mum" ? 61 : id == "dad" ? 64 : id == "manager" ? 45 : me != null ? me.age : 32; p.look.seed = Math.Abs(p.name.Aggregate(id.Length * 7, (h, c) => h * 31 + c)) % 1000;      /* one hears it: whose voice is on the line */
            if (me != null) { var b = me.To(id); b.introduced = true; b.known = 1; b.like = .6f; b.trust = .6f; }
            home[id] = p; return p;
        }

        // ---- first contents. Story can replace any of it; only what is still empty is filled.
        public static void Fill(World w, Person me)
        {
            nets ??= new List<Net> { new Net { name = "NIGHTLINER 07", pass = "shoesoff", known = true, reach = (id, z) => z == "bus" }, new Net { name = "Maroquinerie_Loges", pass = "ferme-la-porte", reach = (id, z) => z == "backstage" || z == "stage" || z == "hall" }, new Net { name = "Bar public", pass = null, reach = (id, z) => id == "resto" || id == "bar" || id == "court" } };
            set ??= new List<Song> { new Song("Intro (tape)", 70), new Song("Vingt Mars", 251), new Song("Lead Horizon", 228), new Song("Chien Noir", 274), new Song("Halogen", 243, "drop A"), new Song("Le Sel", 302), new Song("Winterschlaf", 266), new Song("Every Exit", 219), new Song("Interlude", 95), new Song("Mille Tours", 287, "drop A"), new Song("Ashes, Politely", 254), new Song("Nord", 331), new Song("Cendre", 246), new Song("Last Lights", 412) };
            next ??= new List<Leg> { new Leg { date = "Sat 13 March", frDate = "Sam. 13 mars", city = "Cologne", room = "Halle Rheinwerk", note = "490 km, arrive about 08:30", frNote = "490 km, arrivée vers 8 h 30" }, new Leg { date = "Sun 14 March", frDate = "Dim. 14 mars", city = "Hamburg", room = "Lagerhaus 9", note = "430 km. Birthday, someone. You know who", frNote = "430 km. Un anniversaire. Tu sais lequel" }, new Leg { date = "Mon 15 March", frDate = "Lun. 15 mars", city = "Copenhagen", room = "Remisen B", note = "Ferry 06:15, ID in your bunk", frNote = "Ferry 6 h 15, pièce d'identité dans la couchette" }, new Leg { date = "Tue 16 March", frDate = "Mar. 16 mars", city = "Malmö", room = "", note = "Day off. Hotel, twin rooms, laundry next door", frNote = "Day off. Hôtel, chambres doubles, laverie à côté", off = true }, new Leg { date = "Wed 17 March", frDate = "Mer. 17 mars", city = "Gothenburg", room = "Verkstan", note = "270 km", frNote = "270 km" }, new Leg { date = "Thu 18 March", frDate = "Jeu. 18 mars", city = "Oslo", room = "Tørkehuset", note = "Border, merch papers", frNote = "Frontière, papiers du merch" } };
            if (money == null)
            {
                balance = Mathf.Round(Mathf.Lerp(-120, 2100, me.home.money) * 100) / 100 + .37f;
                money = new List<Money> { new Money { label = "Petrol station, A1", fr = "Station-service, A1", amount = -11.4f, day = 0 }, new Money { label = "Rent", fr = "Loyer", amount = -640, day = -7 }, new Money { label = "Strings, picks, 9 V", fr = "Cordes, médiators, piles 9 V", amount = -46.9f, day = -8 }, new Money { label = "Tour advance, " + me.band, fr = "Avance tournée, " + me.band, amount = 300, day = -9 }, new Money { label = "Phone plan", fr = "Forfait mobile", amount = -19.99f, day = -10 }, new Money { label = "Storage unit, shared 5 ways", fr = "Box de stockage, divisé par 5", amount = -31.2f, day = -11 }, new Money { label = "Performing rights, last year", fr = "Droits d'auteur, l'an dernier", amount = 84.15f, day = -14 } };
            }
            foreach (var p in w.places.all.Values) if (p.zone == "bus") found.Add(p.id); foreach (var p in new[] { "street", "door", "stage", "queue" }) told.Add(p);
        }

        static readonly HashSet<string> dark = new HashSet<string> { "wc_public", "kitchen", "stairs", "dressing", "office" };
        // How many bars there are where you stand. Down in the hall there are none, and everybody knows it.
        public static int Bars(string place, string zone) => zone switch { "street" => 4, "bus" => 3, "public" => dark.Contains(place) ? 1 : 3, "house" => 1, "backstage" => dark.Contains(place) ? 1 : 0, _ => 0 };

        // Words on the lines nobody writes twice: venue, travel, house rules.
        public static List<(string, string)> Venue(World w)
        {
            if (venue != null) return venue; var s = w.show; return new List<(string, string)>
            {
                (T("Room", "Salle"), T($"{s.capacity} standing, basement. Rings of steps round a pit, low stage", $"{s.capacity} debout, au sous-sol. Des marches en arc autour de la fosse, scène basse")), (T("Address", "Adresse"), "23 rue Boyer, Paris 20e"), (T("Load-in", "Load-in"), T("From the street, through the yard, down the stairs. All of it. Four hands from the house", "Par la rue, la cour, puis l'escalier. Tout. Quatre bras de la maison")),
                (T("Bus", "Bus"), T("On the street outside the gate. No shore power before 09:30, charge at the venue", "Dans la rue devant le portail. Pas de prise de quai avant 9 h 30, chargez dans la salle")), (T("Stage", "Scène"), T("8 x 5 m, 80 cm high. No barrier. Mind your heads at the back", "8 x 5 m, 80 cm de haut. Pas de barrières. Attention la tête au fond")), (T("Sound limit", "Limite son"), T("102 dB(A) over 15 min. Neighbours upstairs. Be nice to Momo", "102 dB(A) sur 15 min. Voisins au-dessus. Soyez gentils avec Momo")),
                (T("Rooms", "Loges"), T("Backstage behind the stage: band first door, supports second. One shower, one toilet for all of us", "Derrière la scène : groupe première porte, premières parties deuxième. Une douche, un WC pour tout le monde")), (T("Towels", "Serviettes"), T("20 black for stage, 14 for showers, in production. Count them back", "20 noires pour la scène, 14 pour la douche, au bureau de prod. On les recompte")), (T("Food", "Repas"), T("Upstairs in the restaurant. Fatou cooks. Two vegan, one nut allergy, serious", "En haut au restaurant. C'est Fatou qui cuisine. Deux vegan, une allergie aux noix, sérieuse")), (T("Smoking", "Fumer"), T("Yard only. Quiet in the yard after 22:00", "Dans la cour. Silence dans la cour après 22 h")),
            };
        }
        public static List<string> Notes() => new List<string>
        {
            T("Label people are in tonight. Be yourselves, but washed.", "Le label vient ce soir. Soyez vous-mêmes, mais lavés."), T("Per diems for the week after lunch. Find me, sign the sheet.", "Défraiements de la semaine après le déjeuner. Venez me voir, signez la feuille."), T("Hot water is a tank. It is not a big tank.", "L'eau chaude, c'est un ballon. Un petit ballon."), T("Shoes off on the bus. This has not changed since yesterday.", "Dans le bus, on enlève ses chaussures. Ça n'a pas changé depuis hier."),
        };
    }
}
