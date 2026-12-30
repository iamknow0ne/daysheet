using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // The world does not wait to be spoken to. Who is looked at begins to think of something to say; who has something on their mind calls out when the player walks past.
    public class Callers : MonoBehaviour
    {
        public static Person who; public static float till; Person looked; float since, next, look; bool asked;
        void OnEnable() { next = Time.time + 40; who = null; }

        void Update()
        {
            if (Tour.world == null || Tour.me == null || Mind.It == null) return; var f = Hands.facing; if (f != looked) { looked = f; since = Time.time; asked = false; } if (f != null && !asked && Mind.It.Awake && !Talk.Open && Time.time - since > .22f) { asked = true; Mind.It.Ready(f, Tour.me); }
            if (who != null && (Talk.Open || Time.time > till)) { if (Talk.Open && Talk.Who == who) { } else if (!Talk.Open) { DS.Sim.Social.Do(Tour.world, Tour.me, who, Intent.Ignore); Lives.It.Of(who)?.Look(null); } who = null; }
            if (Time.time < look) return; look = Time.time + .6f; if (Time.time < next || who != null || Talk.Open || Ui.Busy || Phone.Up || Jobs.Now != null || Doings.Now != null || Pilot.locked || Tour.paused || Tour.speed > 2 || Tour.road?.story.now != null) return; var living = Mind.It as Living; if (living == null) return;
            var me = Pilot.It.transform.position; var w = Tour.world; var l = Lives.It.bodies.Values.Where(a => a != null && a.isActiveAndEnabled && a.head != null && !a.Walking && Near(a, me) && Free(w, a.who)).ToList(); if (l.Count == 0) return;
            var x = l.OrderByDescending(a => Pull(a.who) + Random.value * .5f).First(); var p = x.who; next = Time.time + 25; p.last["called"] = w.t; living.Call(p, Tour.me, (line, feel) =>
            {
                if (line == null || Talk.Open || Jobs.Now != null || Ui.Busy || x == null || !x.isActiveAndEnabled || !Near(x, Pilot.It.transform.position)) return; Ev.Said?.Invoke(p, line, 1.1f + line.Length * .055f); x.Look(Pilot.It.cam); who = p; till = Time.time + 13; next = Time.time + Random.Range(110f, 240f);
            });
        }
        static bool Near(Actor a, Vector3 me) { var d = a.transform.position - me; return Mathf.Abs(d.y) < 1.4f && new Vector2(d.x, d.z).magnitude is float r && r > 1.2f && r < 5.2f && !Physics.Linecast(a.head.position, me + Vector3.up * 1.6f, 1 << Layer.Ground, QueryTriggerInteraction.Ignore); }
        static bool Free(World w, Person p) { if (p == null || p.isPlayer || p.act == "sleep" || p.act == "nap" || p.act == "play" || p.act == "shower" || p.with != null && false) return false; if (p.last.TryGetValue("called", out int t) && w.t - t < 150) return false; if (Acts.All.TryGetValue(p.act ?? "", out var a) && a.work && p.To(Tour.me.id).strain < .2f) return Random.value < .25f; return true; }
        static float Pull(Person p) { var b = p.To(Tour.me.id); return b.known * .5f + b.strain * 1.5f + p.traits.warmth * .4f + (p.memory.Any(m => m.who == Tour.me.id && m.weight > .3f && Tour.world.t - m.t < 1440) ? .4f : 0); }
    }
}
