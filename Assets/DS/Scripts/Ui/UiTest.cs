using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using Social = DS.Sim.Social;
using UnityEngine;

namespace DS
{
    // The builder's bench: a small room, three stand-ins and a day that is already running. Used only by Scenes/UiTest.unity.
    public class UiTest : MonoBehaviour
    {
        public static UiTest It; public Transform[] marks; public bool ready; readonly List<Body_> bodies = new List<Body_>(); float carry; public bool run = true;

        class Body_ : Actor { public override bool Walking => false; public override void Go(Vector3 to, Quaternion face, Action arrived) { } public override void Pose(string pose, string act) { } public override void Look(Transform at) { } public override void Speak(float s, AudioSource v) { } public override void Feel(string f) { } public override void Show(bool v) { } }
        // A mind made of three sentences: enough to see words grow, offers come back and somebody leave.
        class Slow : IMind
        {
            public bool Awake => true; int n;
            public void Talk(Person who, Person to, IReadOnlyList<string> said, string words, Intent? intent, Action<string> partial, Action<Reply> done) { var h = intent ?? Intent.Ask; Social.Do(Tour.world, to, who, h); var l = new[] { Say.T($"{who.Short}. You're the one with the seven-string, right? I moved your cab. Twice, actually, because the first time was wrong and nobody told me until it was at the bottom of the stairs.", $"{who.Short}. C'est toi la sept cordes, non ? J'ai bougé ton baffle. Deux fois, d'ailleurs, parce que la première c'était pas là et personne me l'a dit avant le bas de l'escalier."), Say.T("Thirty years I've been doing these stairs. The fourth one from the bottom is a liar.", "Trente ans que je fais cet escalier. La quatrième marche en partant du bas, c'est une menteuse."), Say.T("Right. They need me on the ladder.", "Bon. On m'attend à l'échelle.") }; string s = l[Mathf.Min(n++, 2)]; It.StartCoroutine(Say_(s, partial, done, h, n > 2)); }
            IEnumerator Say_(string s, Action<string> p, Action<Reply> d, Intent h, bool ends) { yield return new WaitForSecondsRealtime(.6f); for (int i = 4; i < s.Length; i += 5) { p(s.Substring(0, i)); yield return new WaitForSecondsRealtime(.05f); } d(new Reply { text = s, heard = h, ends = ends, face = "smile", offers = new List<string> { Say.T("Sorry about the cab. Coffee's on me.", "Désolé pour le baffle. Le café est pour moi."), Say.T("Which step?", "Laquelle, de marche ?") } }); }
            public void Ready(Person a, Person b) { } public bool Open(Person a, Person b, Action<string> p, Action<Reply> d) => false; public void Overhear(Person a, Person b, Chat c, Action<string[]> l) { } public void Text(string f, string a, Action<string> d) => d(null); public void Reflect(Person p, Action d) => d(); public void Stop() { }
        }

        public static Person Someone() => new Person { id = "me", name = "Alex Moreau", from = "Paris", age = 32, role = Role.RhythmGuitar, speaks = new[] { "fr", "en" }, home = new Home { city = "Paris", partner = "Lou", partnerMood = .3f, money = .12f } };

        IEnumerator Start()
        {
            It = this; yield return null; Ui.Boot(); PhoneBody.Attach(Camera.main); Ui.NewTour += (p, b, l) => Begin(p, b); Begin(Someone(), "Cendre Froide"); ready = true;
        }
        public void Begin(Person me, string band)
        {
            Pocket.Clear();
            road = Road.Start(7, me, band, Create.Love); Tour.road = null; road.story.hold = true; var w = road.w;
            while (w.Minute < M.At("11:28")) { Maroquinerie.Arrivals(w); me.act = "sleep"; w.Tick(); } me.act = "idle"; me.place = "bus_bunks"; me[Need.Toilet] = .7f; me[Need.Water] = .6f; me[Need.Food] = .5f; me[Need.Sleep] = .35f; Tour.Begin(w, me); foreach (var b in bodies) Destroy(b.gameObject); bodies.Clear(); string[] ids = { "franck", "lucile", "gareth" };
            for (int i = 0; i < marks.Length && i < ids.Length; i++) { var g = GameObject.CreatePrimitive(PrimitiveType.Capsule); g.transform.position = marks[i].position + Vector3.up * .8f; g.transform.localScale = new Vector3(.42f, .75f, .3f); g.GetComponent<Renderer>().material.color = new Color(.12f, .12f, .13f); var h = GameObject.CreatePrimitive(PrimitiveType.Sphere); h.transform.SetParent(g.transform); h.transform.position = marks[i].position + Vector3.up * 1.68f; h.transform.localScale = new Vector3(.5f, .33f, .7f); h.GetComponent<Renderer>().material.color = new Color(.62f, .45f, .36f); var b = g.AddComponent<Body_>(); b.head = h.transform; b.who = w.people[ids[i]]; b.who.here = true; bodies.Add(b); }
        }
        Road road; static string Story_() { It.run = false; var r = It.road; r.story.hold = false; Tour.road = r; StoryLink.Begin(r); for (int i = 0; i < 200 && r.story.now == null; i++) r.Step(); return r.story.now?.sit.id ?? "nothing"; }
        void Update() { if (!run || Tour.world == null || Tour.paused) return; carry += Time.deltaTime / Tour.secondsPerMinute; while (carry >= 1) { carry--; Maroquinerie.Arrivals(Tour.world); Tour.world.Tick(); } }

        static void Skip(string to) { var w = Tour.world; while (w.Minute < M.At(to)) { Maroquinerie.Arrivals(w); w.Tick(); } }
        static void Shut() { Menu.CloseAll(); if (Talk.Open) Talk.End(); Happening.Leave(); Phone.Lower(); Hud.Frame(false); }
        static T Top<T>() where T : App => Phone.It.Top as T;

        // Puts one screen up by name. Used from outside: DS.UiTest.Go("thread").
        public static string Go(string what)
        {
            var me = Tour.me; var w = Tour.world; if (what != "say1") Shut(); Hud.Prompt(null);
            switch (what)
            {
                case "lock": Phone.locked = true; Phone.Raise(); break; case "home": Phone.locked = false; Phone.Raise(); Phone.It.Open("home"); break; case "messages": case "sheet": case "map": case "calls": case "bank": case "photos": case "music": case "settings": Phone.Raise(what); break;
                case "partner": case "band": case "tm": case "mum": Phone.Raise("messages"); Phone.It.OpenThread(what); break; case "typing": Pocket.Get("partner").typing = true; Phone.Raise("messages"); Phone.It.OpenThread("partner"); break; case "sent": Pocket.Get("partner").typing = false; Phone.Raise("messages"); Phone.It.OpenThread("partner"); Phone.It.Send(Pocket.Get("partner"), Say.T("I fell asleep with the phone in my hand. I'm sorry.", "J'ai dormi avec le téléphone dans la main. Pardon.")); break;
                case "slip": w.sheet.Slip("soundcheck", 20); Phone.Raise("sheet"); break; case "sheet_all": Phone.Raise("sheet"); Top<AppSheet>().who = 3; Phone.It.Redraw(true); break; case "venue": case "people": case "guests": case "set": case "next": Phone.Raise("sheet"); Top<AppSheet>().tab = Array.IndexOf(new[] { "day", "venue", "people", "guests", "set", "next" }, what); Phone.It.Redraw(true); break;
                case "map2": foreach (var p in new[] { "court", "resto", "bar", "stairs", "corridor", "dressing", "wings" }) Phone.Learn(p); Phone.Learn("wc_public", true); me.place = "resto"; Phone.Raise("map"); Top<AppMap>().pick = "wc_public"; Phone.It.Redraw(true); break;
                case "basement": me.place = "pit"; Ev.Entered?.Invoke("pit"); Phone.night = 1; Phone.Raise("messages"); Phone.It.OpenThread("partner"); break; case "bus": me.place = "bus_front"; Ev.Entered?.Invoke("bus_front"); Phone.night = 0; break; case "calling": Phone.Raise("calls"); Phone.It.CallUp("partner"); break;
                case "stranger": Mind.It = null; Ev.TalkTo?.Invoke(w.people["franck"]); break; case "mind": Mind.It = new Slow(); Ev.TalkTo?.Invoke(w.people["lucile"]); break; case "friend": Mind.It = null; Ev.TalkTo?.Invoke(w.people["gareth"]); break;
                case "say1": FindFirst("say 1"); break; case "subs": Ev.Said?.Invoke(w.people["franck"], "C'est à nous, ça ? || Is this one ours?", 60); Ev.Said?.Invoke(w.people["gareth"], "So we're in Bratislava, and the promoter comes in with a goat.", 60); break;
                case "prompt": Hud.Prompt(Say.T("Open the curtain", "Ouvrir le rideau"), It.marks[1].position + Vector3.up * 1.1f); break; case "hint": Ev.Hint?.Invoke(Say.T("Soundcheck, 14:30. Down the stairs.", "Balance, 14 h 30. En bas de l'escalier."), 60); break;
                case "photo": Create.Show(); Create.Turn(1); break; case "scene": Happening.Play(new List<Seen_> { new Seen_ { kind = "see", text = Say.T("Franck is halfway down the stairs, alone, with your cab.", "Franck est au milieu de l'escalier, seul, avec ton baffle.") }, new Seen_ { kind = "say", who = w.people["franck"], name = Words.Name(w.people["franck"]), text = Say.T("If you're here to watch, there are seats upstairs.", "Si c'est pour regarder, y a des chaises en haut.") }, new Seen_ { kind = "think", text = Say.T("I haven't brushed my teeth.", "Je me suis même pas lavé les dents.") } }, new List<string> { Say.T("Take the other side", "Prendre l'autre côté"), Say.T("Hold the doors for him", "Lui tenir les portes"), Say.T("“Coffee first. Then I'm yours.”", "« Un café d'abord. Après je suis à toi. »") }, i => Happening.After(new List<Seen_> { new Seen_ { kind = "say", who = w.people["franck"], name = Words.Name(w.people["franck"]), text = Say.T("Knees, not back. There.", "Avec les genoux, pas le dos. Voilà.") } }), null); break;
                case "body": me[Need.Toilet] = .95f; me[Need.Sleep] = .93f; me[Need.Water] = .85f; me[Need.Food] = .7f; Senses.cold = .7f; me.body.voice = .1f; break; case "well": me[Need.Toilet] = .1f; me[Need.Sleep] = .2f; me[Need.Water] = .2f; me[Need.Food] = .2f; Senses.cold = 0; me.body.voice = 1; break;
                case "frame": Hud.Frame(true); break; case "shoot": Phone.It.Shoot(); break; case "title": Menu.Title(); break; case "pause": Menu.Pause(); break; case "options": Menu.Settings(); break; case "create": Create.Show(); break; case "create1": case "create2": case "create3": Create.Show(); Create.Turn(what[6] - '0'); break; case "diary": Menu.Diary(w, me); break;
                case "evening": Skip("23:40"); break; case "fr": Opt.french = Say.french = true; break; case "en": Opt.french = Say.french = false; break; case "wake": Hud.Black(); Ev.Fade?.Invoke(0); break;
                case "story": return Story_(); case "ghost": Phone.night = 0; Phone.Raise("messages"); Phone.It.OpenThread("partner"); break;
                default: return "?";
            }
            return what;
        }
        static void FindFirst(string n) { var t = Ui.hud.GetComponentsInChildren<Tap>().FirstOrDefault(x => x.name == n); t?.did(); }

        // One picture after another: "name" or "name:seconds to wait". Files go to Captures/Ui.
        public static string Shots(string list, string prefix) { done = false; It.StartCoroutine(It.Take(list, prefix)); return "started"; }
        public static bool done;
        IEnumerator Take(string list, string prefix)
        {
            foreach (var x in list.Split(' ')) { var p = x.Split(':'); if (p[0] != "") Go(p[0]); yield return new WaitForSecondsRealtime(p.Length > 1 ? float.Parse(p[1], System.Globalization.CultureInfo.InvariantCulture) : 1.1f); if (p.Length > 2) continue; string f = $"Captures/Ui/{prefix}{p[0]}.jpg"; if (System.IO.File.Exists(f)) System.IO.File.Delete(f); Eye.file = f; for (int i = 0; i < 60 && !System.IO.File.Exists(f); i++) yield return null; yield return null; } done = true;
        }
    }
}
