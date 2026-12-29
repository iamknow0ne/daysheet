using System;
using System.Collections.Generic;

// Everything that is true about the tour, with no reference to Unity: it can run a month of touring in a second, in a plain console.
namespace DS.Sim
{
    // 0 = fine, 1 = desperate.
    public enum Need { Sleep, Food, Water, Toilet, Wash, Quiet, Company, Fun }

    public enum Party { Band, Crew, Support, Driver, House, Promoter, Local, Crowd, Home }

    public enum Role
    {
        Vocals, LeadGuitar, RhythmGuitar, Bass, Drums,
        TourManager, FrontOfHouse, Monitors, Lights, Backline, Merch, Driver,
        SupportMusician, LocalMusician,
        HouseManager, PromoterRep, HouseSound, HouseLight, Stagehand, Runner, Cook, Bar, Door, BoxOffice, Photographer,
        Fan, Partner, Parent, Friend, Manager, StageManager
    }

    // Who someone is. Fixed for years. 0 to 1.
    public class Traits
    {
        public float warmth = .5f, temper = .4f, drive = .6f, wit = .5f, nerve = .6f, pride = .4f;
    }

    // What the road does to a body. 1 = perfect.
    public class Body
    {
        public float voice = 1, hands = 1, back = 1, ears = 1, health = 1;
        public float drunk;                    // 0 sober, 1 gone
        public float rush;                     // what the show leaves in the blood; it falls fast afterwards
    }

    // How one person sees another. Never symmetrical.
    public class Bond
    {
        public float like;                     // -1 to 1: enjoys them
        public float respect;                  // -1 to 1: thinks they pull their weight
        public float trust;                    // 0 to 1: would tell them something private
        public float known;                    // 0 to 1: strangers to family
        public float strain;                   // 0 to 1: an unsettled quarrel, fades slowly
        public bool introduced;                // knows their name
        public int days, lastDay = -1;         // days shared, last one
        public string met;                     // "La Maroquinerie, Paris, March 2027"
        public float Warm => like * .6f + trust * .3f + respect * .2f - strain * .7f;
    }

    public class Memo
    {
        public int t;                          // minute of the tour
        public string who, what, fr;           // the other person's id, one plain sentence (fr: the same in French, when it was written)
        public float weight, tone;             // 0 to 1 how much it mattered; -1 to 1 how it felt
        public bool told;                      // came to them by gossip
        public string kind, place;             // "help", "row", "home"...; where it was
        public bool keep; public int n = 1;    // a story they will still tell next year; how many times it happened
    }

    // The part of a life that goes on without the tour.
    public class Home
    {
        public string city, partner, note;     // note: one or two sentences only this person knows
        public bool kids;
        public float partnerMood = .7f;        // 0 furious to 1 fine
        public int lastCall;                   // minute of the tour
        public float money = .5f, missing;     // 0 broke to 1 easy; homesickness 0 to 1
    }

    public class Look
    {
        public int seed; public bool woman; public float height = 1.76f, weight = .5f; public int age = 30;
        public string skin = "light", hair = "short", hairColour = "brown", beard = "none", top = "tee_black", legs = "jeans_black", shoes = "skate", extra = "";
    }

    public class Person
    {
        public string id, name, nick, from; public int age = 30;
        public Role role; public Party party; public string band;
        public string[] speaks = { "en" };
        public string manner;                  // how they talk, for the mind
        public Traits traits = new Traits(); public Body body = new Body(); public Home home = new Home(); public Look look = new Look();
        public float[] needs = new float[8];
        public float mood = .55f;              // 0 black to 1 bright, drifts to where life puts it
        public float strainInside;             // what they carry and don't say, 0 to 1
        public float tide;                     // what the weeks add or take, set every night by Road; the mood settles around it
        public bool dry;                       // does not drink
        public Dictionary<string, Bond> bonds = new Dictionary<string, Bond>();
        public List<Memo> memory = new List<Memo>();
        public Dictionary<string, float> worn = new Dictionary<string, float>();       // how often someone has tried the same thing on them lately
        public bool isPlayer, onTour, sleepsOnBus; public int bunk = -1;

        // Right now
        public string place, heading, act = "idle", pose = "stand", with; public int until; public int arrive; public bool here = true;
        public Dictionary<string, int> last = new Dictionary<string, int>();      // when they last finished each thing
        public string doing;                   // one phrase: "changing strings on the seven-string"

        public float this[Need n] { get => needs[(int)n]; set => needs[(int)n] = value < 0 ? 0 : value > 1 ? 1 : value; }
        public string Short => string.IsNullOrEmpty(nick) ? name.Split(' ')[0] : nick;
        public Bond To(string other)
        {
            if (!bonds.TryGetValue(other, out var b)) bonds[other] = b = new Bond();
            return b;
        }
    }

    public class Place
    {
        public string id, name, zone, fr, at, atFr; public string[] tags;      /* fr, at: other language, and with its little words ("in the yard"); null means the words of La Maroquinerie */ public int room = 4; public bool priv;
        public Dictionary<string, int> near = new Dictionary<string, int>();   // neighbour, seconds on foot
        public bool Has(string tag) => Array.IndexOf(tags, tag) >= 0;
    }

    // Something a person can do. Data, so that a hundred of them stay readable.
    public class Act
    {
        public string id, says, tag, pose = "stand";       // says: "is having a smoke"
        public int rest = 25;                               // minutes before doing it again appeals
        public int min = 10, max = 25; public float pull = .2f; // pull: how tempting with no need behind it
        public Role[] who; public int from = 0, to = 1800;  // minutes of the day (after midnight keeps counting)
        public Dictionary<Need, float> gives = new Dictionary<Need, float>();
        // busOnly: for people who live on the bus; the others shower at home
        public bool together, work, busOnly; public string body; public float bodyGives;
        public bool For(Role r) => who == null || Array.IndexOf(who, r) >= 0;
    }

    // One line of the day sheet.
    public class Item
    {
        public string id, title, place; public int at, dur; public int late;     // minutes of the day; how far it has slipped
        public Role[] who; public Party[] party; public string act; public bool gig, done;
        public int Start => at + late; public int End => at + late + dur;
        public bool Wants(Person p) => (who != null && Array.IndexOf(who, p.role) >= 0) || (party != null && Array.IndexOf(party, p.party) >= 0);
    }

    public class Show
    {
        public string id, venue, city, country, date, note, kind = "club"; public int capacity, sold; public double lat, lon;
    }

    public static class M
    {
        public static float Clamp(float v, float a = 0, float b = 1) => v < a ? a : v > b ? b : v;
        public static float To(float v, float goal, float step) => v < goal ? Math.Min(v + step, goal) : Math.Max(v - step, goal);
        public static string Clock(int minute) { int m = ((minute % 1440) + 1440) % 1440; return (m / 60).ToString("00") + ":" + (m % 60).ToString("00"); }
        public static int At(string hhmm) { var p = hhmm.Split(':'); int h = int.Parse(p[0]), m = int.Parse(p[1]); return (h < 5 ? h + 24 : h) * 60 + m; }  // before 5 in the morning still belongs to last night
    }
}
