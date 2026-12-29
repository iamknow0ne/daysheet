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
            It = this; Ui.Join(Camera.main); Ui.Prompt = () => Pilot.locked ? null : Hands.prompt; Ui.PromptAt = () => Hands.point; Options(); Opt.Changed += Options; Hooks.Sky = m => Daylight.Set(Season(m), Rain(m)); Roofs(); Site.Changed += s => { if (It == this) Roofs(); };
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
        void After() { Tour.road.Morning -= Page; Tour.road.Morning += Page; setPlayed = checkPlayed = false; Cam(); }
        static string Line() { if (!SaveFile.Exists) return null; return Say.T("Where you left it", "Là où tu l'as laissée"); }
        static void Cam() { foreach (var c in FindObjectsByType<Camera>(FindObjectsSortMode.None)) if (c != Camera.main && c.targetTexture == null) c.enabled = false; }

        // Five in the morning: the page of the day that ends, then the next city.
        int paged = -1; void Page(Stop s) { if (paged == Tour.world.Day) return; paged = Tour.world.Day; setPlayed = checkPlayed = false; SaveFile.Write(true); if (Flow.It.Gone || s.kind == "festival" || Tour.road.After > 1) return; Ui.ShowDiary(); }      /* at home nobody writes a diary */

        float pushing; Vector3 from;
        void Update()
        {
            bool job = Jobs.Now != null; if (Happening.Choosing && !Ui.pad && Keys.Move.sqrMagnitude > .3f) { pushing += Time.unscaledDeltaTime; if (pushing > .28f) { Happening.WalkOn(); from = Pilot.It.transform.position; } } else pushing = 0; if (Happening.Walked > .5f && (Happening.Walked > 40 || (Pilot.It.transform.position - from).sqrMagnitude > 36)) { if (Tour.road?.story.now != null) Tour.road.story.Pass(); else Happening.Leave(); } Pilot.locked = Ui.Hold || job || Tour.world == null; Ui.cursor = !job; if (Tour.world == null) return;
            if (!Pilot.locked && Keys.use.WasPressedThisFrame() && Hands.prompt != null) Hud.Pressed();
            if (job) Tour.me.act = Jobs.Now.Title != null && asked == "set" ? "play" : Tour.me.act;
            if (Time.time < next) return; next = Time.time + .5f; Lights(); if (!job && !Ui.Busy) Stage();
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

        // What the player starts by hand has a game in the hands when there is one.
        void Started(Act a) { string j = a.id == "strings" ? "strings" : a.id == "shower" ? "shower" : null; if (j == null || !Jobs.All.ContainsKey(j)) return; var keep = a; Run(j, q => { if (keep.id == "shower") { Tour.me[Need.Wash] = Mathf.Lerp(.35f, 0, q + .3f); } Doings.Stop(true); if (Pilot.It.seat != null) Pilot.It.Rise(); }); }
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
