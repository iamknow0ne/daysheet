using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Where the parts meet: menus start tours, the interface borrows the controls, the sky and the house lights follow the hour, the stage starts the show.
    public class Join : MonoBehaviour
    {
        public static Join It; public static int seed; bool jobWas, setPlayed, checkPlayed; float next; string asked; int askedAt = -999; static readonly Dictionary<string, string> Fits = new Dictionary<string, string> { { "ears", "soundcheck" }, { "changeover", "changeover" }, { "pack", "loadout" }, { "push", "loadout" }, { "restring", "strings" }, { "warmup", "warmup" }, { "sign", "merch" } };

        void Awake()
        {
            It = this; Ui.Join(Camera.main); Ui.Prompt = () => Pilot.locked ? null : Hands.prompt; Ui.PromptAt = () => Hands.point; Ui.Duty = () => Pilot.locked || Hands.duty == null || Hands.duty == Hands.prompt ? null : Hands.duty; Options(); Opt.Changed += Options; Hooks.Sky = m => Daylight.Set(Season(m), Rain(m)); Roofs(); Site.Changed += s => { if (It == this) Roofs(); };
            Ui.DiaryClosed += () => Flow.It.Night(); Ui.NewTour += New; Ui.Continue += Carry; Ui.SaveAndLeave += () => { SaveFile.Write(true); Quit(); }; Ui.Quit += Quit; Ui.Saved = Line; Doings.Started += Started; Safe.StopForToday = () => { SaveFile.Write(true); Quit(); };
        }
        // Where it does not rain: the bus, the passage, the rooms along the courtyard, and everything below ground.
        static void Roofs()
        {
            void R(int i, float x0, float x1, float y0, float y1, float z0, float z1) { var b = new Bounds(); b.SetMinMax(new Vector3(x0, y0, z0), new Vector3(x1, y1, z1)); Daylight.Roof(i, b); }
            R(0, -23.1f, -8.9f, .1f, 4.05f, -4.75f, -2.05f); var l = Site.Now?.indoor; for (int i = 0; i < 3; i++) if (l != null && i < l.Length) Daylight.Roof(i + 1, l[l.Length > 3 && i == 2 ? 3 : i]); else Daylight.Roof(i + 1, new Bounds(Vector3.down * 900, Vector3.one));
        }
        void OnDestroy() { Opt.Changed -= Options; Doings.Started -= Started; if (It == this) It = null; }
        void OnApplicationQuit() => SaveFile.Write(true);
        static void Quit()
        {
#if !DS_HDRP
            if (Res.browser) { WebBoot.Leave(); return; }
#endif
            if (Application.isEditor) { Debug.Log("quit"); return; } Application.Quit(); }

        static void Options() { Pilot.eyes = Opt.first ? Eyes.First : Eyes.Shoulder; Pilot.fov = Opt.fov; Pilot.headMove = Opt.headMove ? 1 : 0; if (Host.Minds != Opt.model) Host.Minds = Opt.model; if (Tour.world != null) Tour.world.footMinute = Tour.secondsPerMinute; }

        // ---- beginning and coming back
        public void New(Person me, string band, Love love) { seed = Environment.TickCount & 0xffff; Flow.It.NewTour(me, band, seed, love); After(); }
        public void Carry() { var r = SaveFile.Read(); if (r == null) { Ev.Hint?.Invoke(Say.T("That tour could not be read. Start a new one.", "Cette tournée est illisible. Commences-en une nouvelle."), 6); Ui.ShowTitle(); return; } Flow.It.Resume(r); SaveFile.ReadPhone(); After(); }
        public void After() { Tour.road.Morning -= Page; Tour.road.Morning += Page; setPlayed = checkPlayed = false; Cam(); }
        static string Line() { if (!SaveFile.Exists) return null; return Say.T("Where you left it", "Là où tu l'as laissée"); }
        static void Cam() { foreach (var c in FindObjectsByType<Camera>(FindObjectsSortMode.None)) if (c != Camera.main && c.targetTexture == null) c.enabled = false; }

        // Five in the morning: the page of the day that ends, then the next city.
        int paged = -1; bool owed; void Page(Stop s) { if (Jobs.Now != null && asked == "drive") { owed = true; return; } if (paged == Tour.world.Day) return;      /* whoever is driving writes nothing down until the bus stands */ paged = Tour.world.Day; setPlayed = checkPlayed = false; SaveFile.Write(true); if (Flow.It.Gone || s.kind == "festival" || Tour.road.After > 1) return; Ui.ShowDiary(); }      /* at home nobody writes a diary */

        float pushing; Vector3 from;
        void Update()
        {
            bool job = Jobs.Now != null; if (!job && asked != null) { asked = null; if (Tour.me != null && Doings.Now == null) Tour.me.act = "idle"; } if (Happening.Choosing && !Ui.pad && Keys.Move.sqrMagnitude > .3f) { pushing += Time.unscaledDeltaTime; if (pushing > .28f) { Happening.WalkOn(); from = Pilot.It.transform.position; } } else pushing = 0; if (Happening.Walked > .5f && (Happening.Walked > 40 || (Pilot.It.transform.position - from).sqrMagnitude > 36)) { if (Tour.road?.story.now != null) Tour.road.story.Pass(); else Happening.Leave(); } Pilot.locked = Ui.Hold || job || Tour.world == null; Ui.cursor = !job; if (Tour.world == null) return;
            if (!Pilot.locked && Keys.use.WasPressedThisFrame() && Hands.prompt != null) Hud.Pressed();
            if (job) Tour.me.act = Jobs.Now.Title != null && asked == "set" ? "play" : Tour.me.act;
            if (Time.time < next) return; next = Time.time + .5f; Lights(); if (!job && !Ui.Busy) { if (owed && !Tour.road.Moving && !Flow.It.Gone) { owed = false; Page(Tour.road.Stop); return; } if (Craft.Plays(Tour.me)) Stage(); else Post(); }
        }

        // The house lights are worked by people who read the day sheet.
        static void Lights()
        {
            var w = Tour.world; int m = w.Minute; bool In(string id) { var i = w.sheet.Get(id); return i != null && m >= i.Start && m < i.End; }
            string s = m < M.At("09:20") || m >= M.At("01:15") ? "off" : In("set") || In("support") || In("local") ? "show" : In("soundcheck") || In("sc_support") || In("sc_local") || In("linecheck") ? "soundcheck" : m >= M.At("18:45") && m < M.At("22:40") ? "doors" : m >= M.At("22:40") ? "curfew" : "work"; House.Set(s);
        }

        // Standing on the stage when it is time to play is all it takes.
        void Stage()
        {
            var w = Tour.world; var me = Tour.me; bool Here() => me.place == "stage" || me.place == "wings" || me.place == "mons"; Item set = w.sheet.Get("set"), check = w.sheet.Get("soundcheck"); int m = w.Minute; 
            foreach (var i in new[] { set, check }) if (i != null && m >= i.Start - 6 && m < i.Start + 2 && Here()) Tour.road.story.quiet = Mathf.Max(Tour.road.story.quiet, w.t + 9);      // nobody starts a talk with you when the tape is about to roll
            if (Tour.road.story.now != null) return;
            if (!setPlayed && set != null && m >= set.Start && m < set.End - 15 && Here()) { setPlayed = true; Run("set", q => { me.act = "idle"; Tour.road.Of(me).Conf((q - .5f) * .16f); Tour.road.Of(me).Tight((q - .4f) * .05f); foreach (var p in w.people.Values.Where(p => p.party == Party.Band && !p.isPlayer)) p.mood = M.Clamp(p.mood + (q - .5f) * .2f); SaveFile.Write(true); }); }
            else if (!checkPlayed && check != null && m >= check.Start && m < check.End - 20 && Here()) { checkPlayed = true; Run("soundcheck", q => { me.act = "idle"; Tour.road.Of(me).Tight(q * .02f); }); }
            else if (set != null && m == set.Start - 4 && !Here() && askedAt != w.t) { askedAt = w.t; Ev.Hint?.Invoke(Say.T("Four minutes. The stage is that way.", "Quatre minutes. La scène, c'est par là."), 5); }
        }

        // ---- the crew: every trade has its own lines on the sheet, and its own work for the hands
        static string Work(Role r, string id)
        {
            switch (id)
            {
                case "loadin": return "carry"; case "loadout": return "loadout"; case "change1": case "change2": return r == Role.StageManager ? "call" : r == Role.Backline ? "changeover" : null; case "settle": return "settle"; case "drive": return "drive"; case "count": return "count";
                case "build": return r == Role.Lights ? "focus" : null; case "sc_foh": return r == Role.Lights ? "lightcheck" : "mixcheck"; case "set_foh": return "mix"; case "sc_mon": return "earcheck"; case "set_mon": return "ears"; case "set_ld": return "lights"; case "set_bl": case "set_sm": return "side";
                case "lc_foh": return "ring"; case "lc_mon": return "wedges"; case "linecheck": return r == Role.Backline || r == Role.StageManager ? "fault" : null; case "walkround": return "walk"; case "tm_list": return "list"; case "merchset": return "stock"; case "sweep": return "till";
                case "box": return "doors"; case "cook1": return "lunch"; case "cook2": return "dinner"; case "sell": return "sell"; default: return null;
            }
        }
        static bool Itself(string id) => id.StartsWith("set_") && id != "set_tm" || id == "sc_foh" || id == "sc_mon" || id == "change1" || id == "change2" || id == "count";      // these begin when you are there; the others wait for your hand
        string stood; float stoodAt;

        void Post()
        {
            var w = Tour.world; var me = Tour.me; var road = Tour.road; if (road.After > 0) return; if (me.role == Role.Driver && Wheel()) return; var i = Craft.Now(w, me, 0); if (i == null || road.watch.Did(i.id) || !Itself(i.id)) { var n = Craft.Now(w, me, 6); if (n != null && Itself(n.id) && Near(n)) road.story.quiet = Mathf.Max(road.story.quiet, w.t + 9); return; }
            string j = Work(me.role, i.id); if (j == null || !Jobs.All.ContainsKey(j) || road.story.now != null) return; int m = w.Minute; bool late = m >= i.End - (i.dur > 60 ? 15 : 5); if (late) return;
            if (!Near(i)) { if (m == i.Start && askedAt != w.t) { askedAt = w.t; Ev.Hint?.Invoke(Craft.Title(i, me.role).In(Say.french), 5); } stood = null; return; }
            string key = i.id + w.Day; if (stood != key) { stood = key; stoodAt = Time.time; return; } if (Time.time - stoodAt > 1.2f && Time.time > rest && Doings.Now == null) Work(i, j);
        }
        static bool Near(Item i) { var w = Tour.world; string p = Tour.me.place; if (p == i.place) return true; if (i.act == "wings" || i.act == "monitors" || i.act == "build") return p == "stage" || p == "wings" || p == "mons"; return i.act == "count" && w.places[p]?.zone == "bus"; }
        public void Work(Item i, string j) { var road = Tour.road; if (Doings.Now != null) Doings.Stop(); CountJob.again = false; Run(j, q => { Tour.me.act = "idle"; if (j == "count" && CountJob.again) { CountJob.again = false; stood = null; rest = Time.time + 9; return; } road.watch.Finish(road, i, q); SaveFile.Write(true); }); }
        float rest;

        // The driver: once the wheels turn there is only one place to be.
        bool Wheel()
        {
            var w = Tour.world; var road = Tour.road; int m = w.Minute; var d = w.sheet.Get("drive"); bool time = d != null && m >= d.at && m < 1735 || road.Moving; if (!time || road.watch.Did("drive") || !Jobs.All.ContainsKey("drive")) return false; if (!road.Moving && w.places[Tour.me.place]?.zone != "bus") return false; if (!road.Moving && Tour.me.place != "bus_cab" && m < d.at + 4) return false;
            if (Pilot.It.seat != null) Pilot.It.Rise(); if (w.places["bus_cab"] != null) { Flow.It.Put("bus_cab"); Tour.me.place = "bus_cab"; } var i = d ?? new Item { id = "drive", act = "drive", place = "bus_cab" }; Run("drive", q => { Tour.me.act = "idle"; road.watch.Finish(road, i, q); Tour.me.place = "bus_bunks"; Flow.It.Bunk(); SaveFile.Write(true); }); return true;
        }

        // What the player starts by hand has a game in the hands when there is one.
        void Started(Act a) { if (Doings.duty != null) { var i = Doings.duty; string k = Work(Tour.me.role, i.id); if (k == "drive") { Doings.Drop(); Wheel(); return; } if (k == null || !Jobs.All.ContainsKey(k)) return; Doings.Drop(); if (Pilot.It.seat != null) Pilot.It.Rise(); Work(i, k); return; } string j = a.id == "strings" ? "strings" : a.id == "shower" ? "shower" : null; if (j == null || !Jobs.All.ContainsKey(j)) return; var keep = a; Run(j, q => { if (keep.id == "shower") { Tour.me[Need.Wash] = Mathf.Lerp(.35f, 0, q + .3f); } Doings.Stop(true); if (Pilot.It.seat != null) Pilot.It.Rise(); }); }
        public void Offer(string job, float wait) { if (job != null && Fits.TryGetValue(job, out var j) && Jobs.All.ContainsKey(j)) Lives.It.After(wait, () => { if (Jobs.Now == null && !Ui.Busy) Run(j, q => { }); }); }

        void Run(string j, Action<float> done) { if (Jobs.Now != null || !Jobs.All.TryGetValue(j, out var make)) return; asked = j; if (Pilot.It.seat != null && j != "strings" && j != "shower") Pilot.It.Rise(); if (j == "soundcheck") Flow.It.Put(Lives.Mark(Tour.me)); if (Phone.Up) Phone.Lower(); make().Begin(q => { asked = null; done(Mathf.Clamp01(q)); }); }

        // One weather for the day, the same for everybody: from the date, not from a coin.
        // The sky was painted for Paris on 12 March, sun up 07:07, down 18:52. Five weeks later the evenings are long, Berlin goes dark before Bordeaux, and in June there is light until ten.
        static float Season(float m)
        {
            var r = Tour.road; if (r == null) return m; var s = r.Stop; int n = r.Date.DayOfYear; bool isles = s.country == "United Kingdom" || s.country == "England"; float lon = s.lon == 0 ? 2.35f : (float)s.lon, length = 60 * (12.2f + 4.1f * Mathf.Sin(2 * Mathf.PI * (n - 80) / 365f)), noon = 720 + ((isles ? 0 : 15) - lon) * 4 + 6 + (n >= 87 && n < 304 ? 60 : 0), up = noon - length / 2, down = noon + length / 2;
            Daylight.clock = m; Daylight.tilt = 23.4f * Mathf.Sin(2 * Mathf.PI * (n - 80) / 365f); Daylight.summer = Mathf.InverseLerp(105, 158, n) * Mathf.InverseLerp(300, 250, n); return m < up ? m / up * 427 : m < down ? 427 + (m - up) / (down - up) * 705 : 1132 + (m - down) / (1440 - down) * 308;
        }
        static float Rain(float minute) { int d = Tour.road != null ? Tour.road.Day : 3; float a = Mathf.PerlinNoise(d * 3.7f, minute / 170f), dry = Tour.road != null && Tour.road.Stop.kind == "festival" ? Tour.road.Stop.rain ? .42f : 2 : d % 3 == 0 ? .52f : .66f; return Mathf.Clamp01((a - dry) * 4); }
    }
}
