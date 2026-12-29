using System.Collections.Generic;

namespace DS.Sim
{
    // What people do between the lines of the day sheet.
    public static class Acts
    {
        public static readonly Dictionary<string, Act> All = new Dictionary<string, Act>();

        static Act A(string id, string tag, string pose, int min, int max, float pull, string says, params (Need, float)[] gives)
        {
            var a = new Act { id = id, tag = tag, pose = pose, min = min, max = max, pull = pull, says = says }; foreach (var g in gives) a.gives[g.Item1] = g.Item2; All[id] = a; return a;
        }
        static Act Only(this Act a, params Role[] r) { a.who = r; return a; }
        static Act Between(this Act a, string f, string t) { a.from = M.At(f); a.to = M.At(t); return a; }
        static Act Together(this Act a) { a.together = true; return a; }
        static Act Rest(this Act a, int minutes) { a.rest = minutes; return a; }
        static Act Bus(this Act a) { a.busOnly = true; return a; }
        static Act Heals(this Act a, string part, float v) { a.body = part; a.bodyGives = v; return a; }

        static readonly Role[] Players = { Role.Vocals, Role.LeadGuitar, Role.RhythmGuitar, Role.Bass, Role.Drums, Role.SupportMusician, Role.LocalMusician };

        static Acts()
        {
            // Needs
            A("sleep", "bunk", "lie", 60, 180, .02f, "is asleep", (Need.Sleep, .22f), (Need.Quiet, .5f));
            A("nap", "bunk", "lie", 25, 70, .05f, "is lying down for a bit", (Need.Sleep, .16f), (Need.Quiet, .5f)).Between("13:00", "19:30").Rest(300);
            A("toilet", "toilet", "stand", 3, 7, 0, "is in the toilet", (Need.Toilet, 1));
            A("shower", "shower", "stand", 10, 18, .05f, "is in the shower", (Need.Wash, 1), (Need.Quiet, .2f)).Rest(300).Bus();
            A("wash_face", "sink", "stand", 3, 6, .02f, "is brushing their teeth", (Need.Wash, .3f)).Rest(200);
            A("breakfast", "food", "sit", 15, 30, .1f, "is having breakfast", (Need.Food, .6f), (Need.Water, .4f)).Between("07:30", "11:45").Together().Rest(600);
            A("coffee", "coffee", "stand", 6, 14, .16f, "is getting a coffee", (Need.Sleep, .05f), (Need.Water, .15f), (Need.Company, .1f)).Between("07:00", "19:00").Together().Rest(110);
            A("lunch", "food", "sit", 20, 40, .12f, "is having lunch", (Need.Food, .9f), (Need.Water, .5f), (Need.Company, .2f)).Between("12:00", "14:30").Together().Rest(300);
            A("dinner", "food", "sit", 20, 40, .12f, "is eating", (Need.Food, 1), (Need.Water, .5f), (Need.Company, .2f)).Between("17:30", "20:30").Together().Rest(300);
            A("snack", "snacks", "stand", 4, 9, .06f, "is going through the rider", (Need.Food, .3f), (Need.Water, .3f)).Rest(70);
            A("water", "drinks", "stand", 2, 4, .02f, "is getting some water", (Need.Water, .8f));
            A("beer", "drinks", "stand", 12, 30, .1f, "is having a beer", (Need.Company, .2f), (Need.Fun, .25f), (Need.Water, .1f)).Between("17:00", "04:00").Together().Heals("drunk", .12f).Rest(25);

            // Company and quiet
            A("hang", "sit", "sit", 12, 35, .18f, "is hanging out", (Need.Company, .35f), (Need.Fun, .2f)).Together().Rest(20);
            A("smoke", "smoke", "stand", 6, 12, .14f, "is out for a smoke", (Need.Company, .15f), (Need.Quiet, .15f)).Together().Rest(55);
            A("air", "outside", "stand", 6, 15, .08f, "is getting some air", (Need.Quiet, .3f)).Rest(60);
            A("walk", "walk", "stand", 25, 60, .09f, "has gone for a walk", (Need.Quiet, .5f), (Need.Fun, .3f)).Between("10:00", "18:30").Rest(300);
            A("scroll", "sit", "sit", 8, 25, .12f, "is on their phone", (Need.Fun, .1f), (Need.Quiet, .15f)).Rest(40);
            A("alone", "quiet", "sit", 15, 35, .05f, "is sitting on their own", (Need.Quiet, .5f)).Rest(60);
            A("call_home", "quiet", "stand", 8, 25, .05f, "is on the phone to home", (Need.Company, .3f), (Need.Quiet, .1f)).Between("09:00", "23:30").Rest(240);
            A("game", "lounge", "sit", 20, 50, .1f, "is gaming in the lounge", (Need.Fun, .5f), (Need.Company, .2f)).Together().Rest(90);
            A("film", "lounge", "sit", 40, 90, .05f, "is watching something in the lounge", (Need.Fun, .4f), (Need.Company, .2f)).Between("23:30", "04:30").Together().Rest(200);

            // Craft
            A("strings", "work", "sit", 18, 30, .12f, "is changing strings", (Need.Quiet, .1f)).Only(Role.LeadGuitar, Role.RhythmGuitar, Role.Bass, Role.Backline).Between("11:00", "19:30").Rest(400);
            A("practise", "work", "sit", 15, 35, .1f, "is running through parts unplugged", (Need.Quiet, .1f), (Need.Fun, .1f)).Only(Role.LeadGuitar, Role.RhythmGuitar, Role.Bass, Role.SupportMusician).Between("11:00", "21:00").Heals("hands", .04f).Rest(120);
            A("pad", "work", "sit", 15, 30, .12f, "is on the practice pad", (Need.Fun, .1f)).Only(Role.Drums).Between("11:00", "21:00").Heals("hands", .04f).Rest(120);
            A("steam", "quiet", "sit", 10, 18, .12f, "is steaming their voice", (Need.Quiet, .3f)).Only(Role.Vocals).Between("12:00", "21:00").Heals("voice", .06f).Rest(150);
            A("stretch", "quiet", "stand", 8, 15, .07f, "is stretching", (Need.Quiet, .15f)).Heals("back", .06f).Rest(180);
            A("laptop", "sit", "sit", 20, 45, .3f, "is working through e-mails", (Need.Quiet, .05f)).Only(Role.TourManager, Role.PromoterRep, Role.HouseManager, Role.Manager, Role.StageManager).Rest(15);
            A("check_rig", "stage", "work", 10, 25, .2f, "is checking the rig", (Need.Fun, .03f)).Only(Role.Backline, Role.HouseSound, Role.HouseLight, Role.Lights, Role.Monitors, Role.FrontOfHouse, Role.StageManager).Between("10:00", "19:00").Rest(45);
            A("count_merch", "merch", "work", 20, 40, .25f, "is counting shirts").Only(Role.Merch).Between("12:00", "19:00").Rest(60);
            A("sweep", "floor", "work", 8, 20, .15f, "is coiling cable").Only(Role.Stagehand, Role.HouseManager, Role.StageManager, Role.Backline).Between("10:00", "19:00").Rest(45);

            // The jobs on the sheet
            foreach (var j in new[] { ("drive", "driver", "sit", "is driving"), ("load", "load", "work", "is loading gear"), ("build", "stage", "work", "is building the stage"), ("soundcheck", "stage", "play", "is soundchecking"), ("play", "stage", "play", "is on stage"),
                ("mix", "foh", "work", "is behind the desk"), ("monitors", "mons", "work", "is on monitors"), ("lights", "foh", "work", "is running lights"), ("sell", "merch", "stand", "is selling merch"), ("guard", "door", "stand", "is on the door"),
                ("tickets", "boxoffice", "sit", "is on the box office"), ("pour", "bar", "work", "is behind the bar"), ("cook", "kitchen", "work", "is cooking"), ("settle", "office", "sit", "is settling the show"), ("warmup", "dressing", "stand", "is warming up"),
                ("wings", "wings", "stand", "is standing side of stage"), ("watch", "floor", "stand", "is watching the band"), ("queue", "queue", "stand", "is in the queue"), ("press", "quiet", "sit", "is doing an interview"), ("meeting", "sit", "sit", "is in a meeting"), ("count", "lounge", "stand", "is counting heads"), ("walkround", "load", "work", "is walking round the bus"), ("board", "lounge", "sit", "is on the bus") })
                All[j.Item1] = new Act { id = j.Item1, tag = j.Item2, pose = j.Item3, says = j.Item4, work = true, pull = 0 };
        }
    }
}
