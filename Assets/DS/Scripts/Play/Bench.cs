using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // For testing by hand or by script: be somewhere, at some hour, looking at whoever is there.
    public static class Bench
    {
        public static string Go(string place, string clock = null, bool quiet = true)
        {
            var w = Tour.world; if (w == null) return "no tour"; if (Tour.road.story.now != null) Tour.road.story.Leave(); if (Phone.Up) Phone.Lower(); Jobs.Now?.Cancel(); if (Pilot.It.seat != null) Pilot.It.Rise(); if (Flow.It.waiting) Flow.It.Waiting(false);
            if (clock != null) { int d = M.At(clock) - w.Minute; if (d > 0) { Tour.road.story.hold = true; Lives.It.Skip(d); Tour.road.story.hold = false; } } if (Tour.road.story.now != null) Tour.road.story.Leave(); if (quiet) Tour.road.story.quiet = w.t + 30;
            Tour.me.place = place; Flow.It.Put(place); var near = Lives.It.bodies.Values.Where(a => a.isActiveAndEnabled && a.head != null && (a.transform.position - Pilot.It.transform.position).magnitude < 14).OrderBy(a => (a.transform.position - Pilot.It.transform.position).magnitude).ToList();
            var see = near.Where(a => a.who.place == place && (a.transform.position - Pilot.It.transform.position).magnitude > 1.2f).ToList(); if (see.Count == 0) see = near; if (see.Count > 0) Face(see[0].head.position);
            return w.Clock + " " + place + ": " + string.Join(", ", w.Here.Where(p => p.place == place && !p.isPlayer).Select(p => p.Short + " " + p.act)) + " | house " + House.State + " | near " + near.Count;
        }
        public static void Face(Vector3 v) { var d = v - Pilot.It.Eye; Pilot.It.yaw = Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg; Pilot.It.pitch = Mathf.Clamp(-Mathf.Atan2(d.y, new Vector2(d.x, d.z).magnitude) * Mathf.Rad2Deg, -50, 50); }
        public static string Look(float yaw, float pitch = 0) { Pilot.It.yaw = yaw; Pilot.It.pitch = pitch; return ""; }
        public static string Meet(string id) { var a = Lives.It.bodies[id]; var f = a.transform.position + a.transform.forward * 1.25f; var c = Pilot.It.GetComponent<CharacterController>(); c.enabled = false; Pilot.It.transform.position = f; c.enabled = true; Face(a.head.position); return a.who.Short + " " + a.who.act + " at " + a.who.place; }
    }
}
