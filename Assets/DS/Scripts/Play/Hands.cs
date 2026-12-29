using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using Social = DS.Sim.Social;

namespace DS
{
    // What the player can reach: things, people, seats. Also manners: a hello counts, and so does walking past without one.
    public class Hands : MonoBehaviour
    {
        public static string prompt, duty;      /* duty: the work that is waiting where you stand, whatever you look at */ Act job; Spot bench; public static Vector3? point; public static Person facing; IUse thing; Actor person; Spot spot; Act act; readonly Dictionary<string, float> near = new Dictionary<string, float>(); readonly HashSet<string> met = new HashSet<string>(); int day = -1; readonly Collider[] hits = new Collider[32]; float next;

        void Update()
        {
            var me = Tour.me; if (me == null || Tour.paused) return; if (Tour.world.Day != day) { day = Tour.world.Day; met.Clear(); } if (Time.time > next) { next = Time.time + .1f; Search(); Manners(); }
            if (Pilot.locked) { prompt = duty = null; return; } if (Keys.work.WasPressedThisFrame()) Work();
            if (Keys.greet.WasPressedThisFrame()) Hello(); if (Keys.use.WasPressedThisFrame() && !(Happening.Open && UnityEngine.InputSystem.Mouse.current != null && UnityEngine.InputSystem.Mouse.current.leftButton.wasPressedThisFrame)) Press();      // while something is being told a click only means: go on
        }
        public void Work() { if (Pilot.locked || job == null || duty == null || Doings.Now != null) return; Pilot.It.Halt(); if (Pilot.It.seat != null) Pilot.It.Rise(); Doings.Begin(job, bench); duty = null; }
        public void Press()
        {
            if (Pilot.locked) return;
            if (thing != null) { Pilot.It.Halt(); thing.Use(); } else if (person != null) Talk(person.who); else if (act != null && Doings.Now == null) Doings.Begin(act, spot);
        }

        void Search()
        {
            job = Doings.Now != null ? null : Doings.Here(Pilot.It.transform.position, out bench); duty = job != null ? Doings.Words(job) : null;
            thing = null; person = null; spot = null; act = null; facing = null; prompt = null; point = null; var p = Pilot.It; if (Doings.Now != null) { prompt = Doings.Now.id == "sleep" ? null : Say.T("Stop", "Arrêter"); if (p.seat == null) prompt = null; return; }
            var eye = p.Eye; if (p.seat != null) eye = p.cam.position; var dir = p.Aim; float best = p.Third ? .6f : .72f; int n = Physics.OverlapSphereNonAlloc(eye, 1.9f, hits, 1 << Layer.Use, QueryTriggerInteraction.Collide);
            for (int i = 0; i < n; i++) { var u = hits[i].GetComponentInParent<IUse>(); if (u == null || !u.Can || Far(u.Point.y)) continue; float d = Vector3.Dot((u.Point - eye).normalized, dir); if (d > best) { best = d; thing = u; } }
            if (p.seat == null && !p.Going) { var w = Ways.Near(p.transform.position, eye, dir, thing != null && (thing.Point - eye).magnitude < .9f ? best : .3f); if (w != null) thing = w; } if (thing != null) { prompt = thing.Prompt; point = thing.Point; return; }
            best = p.Third ? .74f : .86f; foreach (var a in Lives.It.bodies.Values) { if (!a.isActiveAndEnabled || a.head == null || a.who.act == "sleep") continue; var v = a.head.position - eye; float r = v.magnitude; if (r > 2.6f) continue; float d = Vector3.Dot(v / r, dir); if (d > best && Clear(eye, a.head.position)) { best = d; person = a; } }
            if (person != null) { facing = person.who; prompt = Name(person.who); point = person.head.position + Vector3.up * .22f; return; }
            if (p.seat != null || p.Going) return; { var w = Ways.Near(p.transform.position, eye, dir, -1.5f); if (w != null) { thing = w; prompt = w.Prompt; return; } } float near2 = 1.5f * 1.5f, top = .35f;
            foreach (var s in Spot.All) { if (s.user != null || s.pose == "play" || Mathf.Abs(s.transform.position.y - p.transform.position.y) > .9f) continue; var v = s.transform.position + Vector3.up * .7f - eye; v.y *= .35f; if (v.sqrMagnitude > near2) continue; float d = Vector3.Dot(v.normalized, dir) - v.magnitude * .2f; if (d <= top) continue; var l = Doings.At(s); if (l.Count == 0) continue; top = d; spot = s; act = l[0]; }
            if (act != null) { prompt = Doings.Words(act); point = spot.transform.position + Vector3.up * .8f; } else if ((act = Doings.Here(p.transform.position, out spot)) != null) prompt = Doings.Words(act);      /* your own work, anywhere in the place it is done */
        }
        // Through the ceiling there is another room.
        static bool Far(float y) { float d = y - Pilot.It.transform.position.y; return d < -.6f || d > 2.05f; }
        static bool Clear(Vector3 a, Vector3 b) => !Physics.Linecast(a, b, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore);

        // Strangers have no name until somebody says it.
        public static string Name(Person o) { if (Tour.me.To(o.id).introduced) return o.Short; return Job(o); }
        public static string Job(Person o)
        {
            switch (o.role)
            {
                case Role.HouseManager: return Say.T("the guy with the keys", "le gars avec les clés"); case Role.HouseSound: return Say.T("someone from the house, sound", "quelqu'un de la salle, au son"); case Role.HouseLight: return Say.T("the woman up the ladder", "la fille sur l'échelle"); case Role.Stagehand: return Say.T("a stagehand", "un roadie local"); case Role.Cook: return Say.T("the cook", "la cuisinière"); case Role.Runner: return Say.T("a kid with a van key", "un gamin avec une clé de camion");
                case Role.Bar: return Say.T("the bartender", "la barmaid"); case Role.Door: return Say.T("security", "la sécu"); case Role.PromoterRep: return Say.T("the promoter's rep", "la fille de la prod"); case Role.Photographer: return Say.T("the photographer", "la photographe"); case Role.LocalMusician: return Say.T("someone from the opener", "quelqu'un de la première partie"); case Role.SupportMusician: return Say.T("someone from the support", "quelqu'un du support"); default: return Craft.Plays(Tour.me) || !o.onTour ? Say.T("someone", "quelqu'un") : o.Short;
            }
        }

        public void Talk(Person o) { met.Add(o.id); o.until = Mathf.Max(o.until, Tour.world.t + 6); var b = Lives.It.Of(o); b?.Look(Pilot.It.cam); Ev.TalkTo?.Invoke(o); }

        // A quick hello on the move. The smallest thing on tour, and the one people remember.
        void Hello()
        {
            var w = Tour.world; var p = Pilot.It; var o = Lives.It.bodies.Values.Where(a => a.isActiveAndEnabled && a.who.act != "sleep" && a.head != null && (a.head.position - p.Eye).magnitude < 6.5f && Vector3.Dot((a.head.position - p.Eye).normalized, p.cam.forward) > .5f && Clear(p.Eye, a.head.position)).OrderBy(a => (a.head.position - p.Eye).magnitude).FirstOrDefault(); if (o == null) return;
            bool first = met.Add(o.who.id); string mine = w.Minute < M.At("12:00") ? Say.T("Morning.", "Salut, bien dormi ?") : Say.T("Hey.", "Salut."); Ev.Said?.Invoke(Tour.me, mine, 1.1f); Social.Do(w, Tour.me, o.who, Intent.Greet); o.Look(p.cam);
            Lives.It.After(1.0f, () => { var l = Short(o.who, first); Ev.Said?.Invoke(o.who, l, 1.2f); o.Speak(1.2f, null); o.Feel(o.who.mood > .5f ? "smile" : "tired"); }); Lives.It.After(3.5f, () => o.Look(null));
        }
        static string Short(Person o, bool first)
        {
            string[] en, fr; if (!first) { en = new[] { "Again?", "Mm.", "Hey." }; fr = new[] { "Encore toi ?", "Mm.", "Re." }; } else if (o.mood < .35f) { en = new[] { "Mm.", "Is it?", "Hey." }; fr = new[] { "Mm.", "Ouais.", "J'ai connu mieux." }; }
            else if (o.To(Tour.me.id).known > .4f) { en = new[] { "Look who's alive.", "Morning, princess.", "There he is. Well. There you are.", "Coffee's upstairs." }; fr = new[] { "Tiens, un revenant.", "Bien dormi, princesse ?", "Ah, quand même.", "Le café est en haut." }; } else { en = new[] { "Morning.", "Hey, how's it going?", "Hi." }; fr = new[] { "Bonjour.", "Salut, ça va ?", "Salut." }; }
            bool f = Say.french || (o.speaks[0] == "fr" && Tour.me.speaks.Contains("fr")); var l = f ? fr : en; return l[Random.Range(0, l.Length)];
        }

        // Passing somebody close by, awake, twice, and never a word: they notice.
        void Manners()
        {
            foreach (var a in Lives.It.bodies.Values)
            {
                var o = a.who; if (!a.isActiveAndEnabled || o.act == "sleep" || met.Contains(o.id)) continue; float d = (a.transform.position - Pilot.It.transform.position).magnitude; bool was = near.ContainsKey(o.id);
                if (d < 1.7f && !was && Clear(Pilot.It.Eye, a.head.position)) near[o.id] = Time.time; else if (d > 4 && was) { near.Remove(o.id); met.Add(o.id); Social.Do(Tour.world, Tour.me, o, Intent.Ignore); }
            }
        }
    }
}
