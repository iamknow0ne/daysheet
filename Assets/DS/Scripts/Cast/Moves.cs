using DS.Sim;

namespace DS.Cast
{
    // Which movement goes with what someone is doing.
    public static class Moves
    {
        public static string last; static string Pick(int n, params string[] s) => s[n % s.Length];
        public static string For(string pose, string act, Person p, int n) => last = Which(pose, act ?? "", p, n);
        static bool Meal(string a) => a == "breakfast" || a == "lunch" || a == "dinner" || a == "snack";
        static string Which(string pose, string a, Person p, int n)
        {
            if (a == "play" && pose != "play") return Which("play", a, p, n);
            switch (pose)
            {
                case "lie": return a == "sleep" || a == "nap" ? "sleep" : a == "scroll" || a == "film" || a == "game" || a == "call_home" ? "lieph" : "lie";
                case "sit": return Meal(a) ? "siteat" : a == "laptop" || a == "count_merch" || a == "strings" || a == "practise" || a == "pad" || a == "work" ? "sitlap" : a == "scroll" || a == "film" || a == "game" ? "sitphone" : Pick(n, "sit", "sitback", "sit", "sitphone");
                case "stool": return "stool"; case "drive": return "drive"; case "floor": return "fix"; case "lean": return a == "smoke" ? "smoke" : "lean";
                case "play": switch (p.role) { case Role.Drums: return "drums"; case Role.Bass: return "bass"; case Role.Vocals: return "sing"; case Role.LeadGuitar: case Role.RhythmGuitar: return "guitar"; } return p.id == "priya" ? "drums" : p.id == "reece" ? "bass" : p.id == "ffion" || p.id == "arthur" ? "sing" : "guitar";
            }
            switch (a)
            {
                case "smoke": return "smoke"; case "beer": case "water": case "coffee": return Pick(n, "hold", "drink", "hold"); case "scroll": case "film": case "game": return "phone"; case "call_home": return "call"; case "wash_face": case "shower": case "steam": return "wash"; case "sweep": return "push"; case "toilet": return "guard"; case "strings": return "coil"; case "load": case "loadin": case "loadout": case "carry": return "case"; case "photo": return "film";
            }
            if (Meal(a)) return "hold"; if (pose == "work" || a == "work" || a == "sell" || a == "pour" || a == "lights" || a == "mix" || a == "monitors" || a == "guard" || a == "tickets" || a == "cook" || a == "check_rig" || a == "soundcheck" || a == "show" || a == "setup" || a == "linecheck" || a == "doors")
                switch (p.role)
                {
                    case Role.FrontOfHouse: case Role.Monitors: case Role.Lights: case Role.HouseSound: case Role.HouseLight: case Role.Cook: case Role.BoxOffice: return "desk"; case Role.Merch: case Role.Bar: return "sell"; case Role.Door: return "guard"; case Role.Backline: case Role.Stagehand: return Pick(n, "coil", "fix", "coil", "desk"); case Role.Photographer: return "film"; case Role.TourManager: case Role.PromoterRep: case Role.HouseManager: case Role.Runner: return Pick(n, "phone", "fold", "talk"); default: return Pick(n, "desk", "idle");
                }
            if (p.role == Role.Door) return "guard"; return Pick(n + p.look.seed, "idle", "pockets", "idle", "fold", p.look.woman ? "idle" : "pockets", "phone");
        }
    }
}
