using System.Collections.Generic;
using UnityEngine;
using UnityEngine.AI;

namespace DS.Cast
{
    // Two rules for close quarters. Where to step is weighed in HumanWalk (Think); the way through the house comes from Unity's navigation, which is Recast.
    // 1. Where there is only room for one, whoever is in there comes out first: the aisle of the bus, a door, a stair.
    // 2. Nobody stands inside anybody. This is the last pass of Detour Crowd, the part of Recast Navigation that moves crowds (Mikko Mononen and others, zlib licence; written anew here, docs/CREDITS.md).
    // Detour's own way of choosing steps was tried against ours, in a circle, a corridor, a door and an aisle: ours got people there sooner and touched less, so only its last pass is here.
    public partial class Human
    {
        public static bool polite = true;                                                                                  // false: without the two rules, for comparing
        readonly List<Human> near = new List<Human>(); float mouth, courteous; bool narrow;
        static bool Tight(Vector3 p) => NavMesh.FindClosestEdge(p, out var e, -1) && e.distance < .15f;

        // Looks along the way ahead for a place that holds one person, and for somebody in it, or with an older right to it, who comes towards us.
        bool Passage(Vector3 p, Vector3 dir, float left)
        {
            narrow = Tight(p); near.Clear(); foreach (var o in all) if (o != this && o.Upright) { var d = o.transform.position - p; if (Mathf.Abs(d.y) < .9f && d.x * d.x + d.z * d.z < 2) near.Add(o); }
            Human comes = narrow || left < 1.2f ? null : Comes(p); if (comes == null) { if (mouth > 0 && (Time.time - mouth < 15 || Time.time - mouth > 18)) mouth = 0; return false; }
            if (mouth == 0) { mouth = Time.time; if (comes == me && Time.time > courteous) { courteous = Time.time + 40; life.Glance(2); if (rng.Next(3) > 0 && who.mood > .3f) { bool fr = Say.french || who.speaks[0] == "fr" && me.who != null && System.Array.IndexOf(me.who.speaks, "fr") >= 0; Ev.Said?.Invoke(who, fr ? rng.Next(2) == 0 ? "Vas-y, passe." : "Après toi." : rng.Next(2) == 0 ? "After you." : "Go on, you first.", 1.3f); Speak(1.1f, null); } } }
            float t = Time.time - mouth; if (t > 15) return false; var side = Vector3.Cross(Vector3.up, dir); if (NavMesh.Raycast(p, p + side * .7f, out _, -1)) side = -side; want = t < 1.6f ? side * .2f : Vector3.zero; off = 0; keep = 0; return true;      /* a small step to the side, so that they can get out */
        }
        Human Comes(Vector3 p)
        {
            float first = -1; int clear = 0, k = at; var x = p; for (float s = 0; s < 9 && k < count;)
            {
                var e = Flat(line[k] - x); float d = e.magnitude; if (d < .35f) { x = line[k]; s += d; k++; continue; } e /= d; x += (line[k] - x) * (.35f / d); s += .35f; bool t = Tight(x); if (first < 0) { if (s > 1.9f) return null; if (t) first = s; } else if (!t) { if (++clear > 4) return null; } else clear = 0; if (first < 0) continue;
                foreach (var o in all) { if (o == this || !o.Upright) continue; bool mine = o == me; if (!(o.going || mine && o.vel.sqrMagnitude > .05f)) continue; var q = o.transform.position - x; if (Mathf.Abs(q.y) > .9f || q.x * q.x + q.z * q.z > .36f || Vector3.Dot(mine ? o.vel : o.want, e) > -.05f) continue; if (mine ? Tight(o.transform.position) : o.narrow || o.slot < slot) return o; }
            }
            return null;
        }
        // The two share the way out; who doesn't walk leaves all of it to the other. A push, not a jump. Who has waited long enough makes themselves thin.
        Vector3 Apart(Vector3 p, float dt)
        {
            Vector3 push = Vector3.zero; int n = 0; float mine = Mathf.Lerp(.18f, .08f, Mathf.InverseLerp(.65f, 1.6f, patience)); foreach (var o in near)
            {
                if (o == null || !o.Upright) continue; var d = Flat(p - o.transform.position); float r = mine + (o.who.isPlayer ? .19f : mine), m = d.magnitude; if (m > r) continue; float pen = r - m; if (m < .001f) d = Vector3.Cross(Vector3.up, Dir(facing)) * (slot > o.slot ? 1 : -1); else d /= m; push += d * (pen * (o.going && !o.who.isPlayer ? .5f : 1) * .7f); n++;
            }
            return n == 0 ? p : p + Vector3.ClampMagnitude(push / n, .9f * dt);
        }

        // ---- for the tests: who touches whom, who gets stuck
        static float walked, touched, inside, taken, ideal; static int gave, trips; static float next_; static bool counting;
        public static void Count() { walked = touched = inside = taken = ideal = 0; gave = trips = 0; counting = true; }
        public static string Counted => $"{(polite ? "with" : "without")} the two rules: {walked / 60:0.0} min of walking, {trips} walks; touching (under 32 cm) {touched / Mathf.Max(1, walked) * 60:0.0} s a minute, inside each other (under 22 cm) {inside / Mathf.Max(1, walked) * 60:0.0} s a minute; gave up {gave}; {taken / Mathf.Max(.1f, ideal):0.00} times as long as an empty house";
        static void Tally()
        {
            if (!counting || Time.time < next_) return; next_ = Time.time + .1f; for (int i = 0; i < all.Count; i++)
            {
                var a = all[i]; if (!a.going || a.lost > 0 || a.arriving || !a.Upright || a.who.isPlayer) continue; walked += .1f; float m = 9; foreach (var o in all) { if (o == a || !o.Upright || o.who.isPlayer) continue; var d = o.transform.position - a.transform.position; if (Mathf.Abs(d.y) > .9f) continue; d.y = 0; m = Mathf.Min(m, d.magnitude); } if (m < .32f) touched += .1f; if (m < .22f) inside += .1f;
            }
        }
    }
}
