using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Somebody who plays the jobs for the tests, with hands that need time: from their first evening (.15) to their tenth tour (.9). Only what a person sees on the screen may be used here.
    public class Auto
    {
        public float skill; public Vector2 move, look; public bool act, hold, alt, altHold, nod; public int pick = -1, side, rise;
        readonly Dictionary<string, float> due = new Dictionary<string, float>(), since = new Dictionary<string, float>(), felt = new Dictionary<string, float>();
        public float Reflex => Mathf.Lerp(1.25f, .30f, skill);
        public bool Slips => Random.value < Mathf.Lerp(.30f, .01f, skill);
        public void Blank() { move = look = Vector2.zero; act = hold = alt = altHold = nod = false; pick = -1; side = rise = 0; }
        // One press, then a pause: longer for a beginner.
        public bool Ready(string what, float gap) { due.TryGetValue(what, out var d); if (Time.time < d) return false; due[what] = Time.time + gap * Mathf.Lerp(2.3f, 1, skill) * Random.Range(.85f, 1.25f); return true; }
        // True when something has been there long enough to be noticed.
        public bool Seen(string what, bool on, float more = 0) { if (!on) { since.Remove(what); return false; } if (!since.TryGetValue(what, out var s)) { since[what] = s = Time.time; } return Time.time - s > Reflex + more; }
        // What the hand believes a needle says: a little behind the needle.
        public float Felt(string what, float v, float dt) { felt.TryGetValue(what, out var f); f = Mathf.Lerp(f, v, 1 - Mathf.Exp(-dt / (Reflex * .45f))); felt[what] = f; return f; }
        public static int Way(int from, int to, int n) { int d = ((to - from) % n + n) % n; return d == 0 ? 0 : d <= n / 2 ? 1 : -1; }
        public static float Bell() => (Random.value + Random.value + Random.value) / 1.5f - 1;      // about -1 to 1, mostly near 0
    }

    public abstract partial class Job
    {
        // What a person would do right now. The plain case: a question on the screen.
        protected virtual void Hands(Auto b, float dt) { if (Asking && b.Seen("card", true, 1.2f) && b.Ready("card", 2)) b.pick = 0; if (!Asking) b.Seen("card", false); }
        protected void LookAt(Auto b, Vector3 at, Vector3 from, float dt)
        {
            var e = Quaternion.LookRotation(at - from).eulerAngles; float dy = Mathf.DeltaAngle(yaw, e.y), dp = Mathf.DeltaAngle(pitch, Mathf.DeltaAngle(0, e.x)), v = Mathf.Lerp(70, 210, b.skill) * dt; b.look = new Vector2(Mathf.Clamp(dy, -v, v), Mathf.Clamp(-dp, -v, v));
        }
    }

    public partial class MixJob
    {
        int bothers = -1;
        protected override void Hands(Auto b, float dt)
        {
            if (lines)
            {
                if (at < 0) { if (b.Ready("line", .8f)) b.act = true; return; } if (called < 0) { if (b.Ready("line", .7f)) b.act = true; return; }
                float d = desk.mark[at] - desk.meter[at]; if (Mathf.Abs(d) > Mathf.Lerp(.09f, .035f, b.skill)) { b.move.y = Mathf.Sign(d) * Mathf.Clamp(Mathf.Abs(d) * 6, .32f, 1); b.Seen("good", false); } else if (b.Seen("good", t - called > 1.7f)) { b.act = true; b.Seen("good", false); } return;
            }
            bool alarm = ringing >= 0 && b.Seen("ring", ringFor > .7f, .6f); if (ringing < 0) b.Seen("ring", false);
            if (alarm) { int w = Auto.Way(desk.at, ringing, 9); if (w != 0) { if (b.Ready("side", .15f)) b.side = w; } else if (b.Ready("cut", .3f)) b.alt = true; return; }
            if (dot.color == Warm && !rehearse && b.skill > .3f && Random.value < dt * Mathf.Lerp(.2f, 3, b.skill)) b.nod = true;
            float worst = 0; int k = -1; for (int i = 0; i < 9; i++) { float e = Mathf.Max(0, Mathf.Abs(desk.meter[i] - desk.mark[i]) - .06f) * Weight[i]; if (i == bothers) e *= 1.8f; if (e > worst) { worst = e; k = i; } }
            if (rehearse && k < 0 && t - started > 8.5f && b.Seen("done", true, 1)) b.act = true; if (k < 0) { bothers = -1; return; } if (k != bothers && !b.Ready("mind", .6f)) k = bothers; if (k < 0) return; bothers = k;
            int s = Auto.Way(desk.at, k, 9); if (s != 0) { if (b.Ready("side", .15f)) b.side = s; return; } float o = desk.mark[k] - b.Felt("meter", desk.meter[k], dt); if (Mathf.Abs(o) > .03f) b.move.y = Mathf.Sign(o) * Mathf.Clamp(Mathf.Abs(o) * 6, .32f, 1);
        }
    }

    public partial class EarsJob
    {
        Ear after; int guess = -1;
        protected override void Hands(Auto b, float dt)
        {
            if (after == null || after.since < 0) { Ear e = null; foreach (var x in five) if (x.since >= 0 && t - x.since > b.Reflex && (e == null || x.since < e.since)) e = x; if (e != after) guess = -1; after = e; } if (after == null) return;
            LookAt(b, after.at, eye, dt); if (cue != after) return; if (after.pack) { if (b.Seen("pack", true, .5f)) { b.alt = true; b.Seen("pack", false); } return; }
            if (guess < 0) { if (!b.Seen("sign", true, .35f)) return; b.Seen("sign", false); guess = b.Slips ? Random.Range(0, 7) : after.want; } int s = Auto.Way(desk.at, guess, 7); if (s != 0) { if (b.Ready("side", .17f)) b.side = s; return; }
            b.move.y = after.way * (guess == after.want ? 1 : .6f); if (guess != after.want && b.Seen("wrong", true, .7f)) { guess = after.want; b.Seen("wrong", false); }
        }
    }

    public partial class LightsJob
    {
        float mine; int planned = -1; Song plannedIn;
        protected override void Hands(Auto b, float dt)
        {
            if (m == 2) { var c = Cross[lamp]; var d = new Vector2(c.x - aim.x, c.z - aim.z); var f = new Vector2(b.Felt("x", d.x, dt), b.Felt("z", d.y, dt)); if (f.magnitude > Mathf.Lerp(.30f, .10f, b.skill)) b.move = Vector2.ClampMagnitude(f * 1.6f, 1); else b.hold = true; return; }
            var g = Gig.It; if (g == null || !g.playing || g.part == null) return; int pi = System.Array.IndexOf(g.song.sections, g.part); if (pi != planned || g.song != plannedIn) { planned = pi; plannedIn = g.song; mine = Auto.Bell() * Mathf.Lerp(.75f, .10f, b.skill) + Mathf.Lerp(.25f, 0, b.skill); }
            float left = g.part.end - g.time; bool wrong = live < 0 || live != Idx(g.part.kind); if (wrong && g.time - g.part.start > .3f && b.Seen("late", true, .3f) && b.Ready("go", .5f)) { b.act = true; b.Seen("late", false); } else if (!wrong) b.Seen("late", false);
            if (!wrong && pi + 1 < g.song.sections.Length && left < -mine + .05f && b.Ready("go", 1.2f)) b.act = true;
            int n = Song.Last(g.song.crash, g.time) + 1; if (b.skill > .3f && n < g.song.crash.Length && g.song.crash[n] - g.time < .04f + Mathf.Abs(Auto.Bell()) * Mathf.Lerp(.2f, .06f, b.skill) && Random.value < Mathf.Lerp(.2f, .7f, b.skill) && b.Ready("hit", .5f)) b.nod = true;
        }
    }

    public partial class SideJob
    {
        Worry going; int took = -1;
        protected override void Hands(Auto b, float dt)
        {
            if (phase == 2) { if (on != null && on.tool == tool) b.hold = true; return; } if (phase != 0) return; if (going == null || !open.Contains(going)) { going = null; took = -1; foreach (var w in open) if (t - w.since > b.Reflex * 3 + 1.5f && (going == null || w.now)) going = w; } if (going == null) return;
            LookAt(b, mark[going.role] + Vector3.up * 1.25f, cam.transform.position, dt); if (!signB.gameObject.activeSelf || !b.Seen("read", true, 1.1f)) return; if (took < 0) took = b.Slips ? Random.Range(0, 6) : going.tool; if (tool != took) { if (b.Ready("tool", .4f)) b.pick = took; return; }
            bool patient = b.skill > .4f, now = Quiet(Gig.It) || going.now || t - going.since > 24 || !patient; if (now && b.Ready("run", .6f)) { b.act = true; b.Seen("read", false); took = -1; }
        }
    }

    public partial class CallJob
    {
        float aimAt = -1; int aimCue = -1;
        protected override void Hands(Auto b, float dt)
        {
            if (calling) { if (cueAt > 0) return; if (aimCue != cue) { aimCue = cue; aimAt = 555 / 680f + Auto.Bell() * Mathf.Lerp(.17f, .035f, b.skill); } if (needle >= aimAt && b.Ready("cue", .5f)) b.act = true; return; } if (Asking) { base.Hands(b, dt); return; }
            Hand h = null; Task k = null; int best = -99; foreach (var x in hands) { if (x.on != null) continue; for (int i = 0; i < tasks.Count; i++) { var y = tasks[i]; if (y.done || y.by != null || !Ready(y)) continue; int v = (Fits(x, y) ? y.skill == Skill.Any ? 1 : 10 : -20) + (int)(y.time / 4); foreach (var z in tasks) if (System.Array.IndexOf(z.after, i) >= 0) v += 4; if (v > best) { best = v; h = x; k = y; } } }
            if (h == null || best < 0 && b.skill > .3f) return; int want = tasks.IndexOf(k); if (pick != want) { if (b.Ready("row", .17f)) b.rise = Auto.Way(pick, want, tasks.Count) > 0 ? -1 : 1; return; } if (b.Ready("give", 1.1f)) b.pick = b.Slips ? Random.Range(0, hands.Count) : hands.IndexOf(h);
        }
    }

    public partial class CarryJob
    {
        protected override void Hands(Auto b, float dt)
        {
            if (box == null) return; float cs = s + 1.25f; bool steps = Mathf.Abs(Slope(cs)) > .24f; b.move.y = steps ? Mathf.Lerp(1, .6f, b.skill) : 1; float e = b.Felt("bead", steps ? tilt : drift / .42f, dt); if (steps) { b.move.x = Mathf.Clamp(-e * 3.2f, -1, 1); if (b.skill > .4f && Mathf.Abs(e) > .55f) b.hold = true; } else if (Mathf.Abs(e) > .2f) b.move.x = -Mathf.Sign(e);
            var front = At(cs + 1.5f); bool people = false; foreach (var a in folk) if (a != null && (a.transform.position - front).magnitude < Mathf.Lerp(1.3f, 2.6f, b.skill)) people = true; if (b.Seen("folk", people) && b.Ready("call", 2)) b.nod = true;
        }
    }

    public partial class SettleJob
    {
        readonly HashSet<Line> read = new HashSet<Line>();
        protected override void Hands(Auto b, float dt)
        {
            if (Time.time < said || !b.Seen("read", true, 4) || !b.Ready("line", .55f)) return; if (pick == lines.Count - 1 && read.Count >= lines.Count - 1) { b.act = true; return; } var l = lines[pick];
            if (pick < lines.Count - 1 && !read.Contains(l)) { read.Add(l); if (l.bad != b.Slips && !l.asked) { b.act = true; return; } } b.rise = -1;
        }
    }

    public partial class CountJob
    {
        protected override void Hands(Auto b, float dt)
        {
            if (!b.Ready("row", .5f)) return; int want = -1; for (int i = 0; i < rows.Count; i++) { var r = rows[i]; if (!Aboard(r.p) && !Coming(r.p) && t >= r.till) { want = i; break; } } if (want < 0) return; if (pick != want) b.rise = -1; else b.act = true;
        }
    }

    public abstract partial class ServeJob
    {
        protected override void Hands(Auto b, float dt)
        {
            if (v == null) { b.Seen("v", false); return; } if (!b.Seen("v", true, 1.6f) || !b.Ready("answer", 1)) return; int k = 0; for (int i = 1; i < v.worth.Length; i++) if (v.worth[i] > v.worth[k]) k = i; b.pick = Random.value < Mathf.Lerp(.55f, .08f, b.skill) ? Random.Range(0, v.worth.Length) : k;
        }
    }

    public partial class KitchenJob
    {
        protected override void Hands(Auto b, float dt)
        {
            int hot = 0; for (int i = 1; i < 3; i++) if (pots[i].stick > pots[hot].stick) hot = i; bool burns = pots[hot].stick > Mathf.Lerp(.72f, .55f, b.skill); if (now == null) b.Seen("who", false);
            if (now != null && b.Seen("who", true, .9f) && !(burns && pots[hot].stick > .85f) && b.Ready("plate", .5f)) { Eats.TryGetValue(now.id, out var d); if (b.Slips) d = Diet.None; int k = 0; float best = -9; for (int i = 0; i < 4; i++) { bool veg = i >= 2, free = i % 2 == 1, nut = dinner ? veg : !veg; float w = (d & Diet.NoGluten) != 0 && !free || (d & Diet.Nuts) != 0 && nut ? -5 : (d & Diet.NoMeat) != 0 && !veg ? -2 : d == Diet.None && veg ? .5f : 1; if (w > best) { best = w; k = i; } } b.pick = k; return; }
            if (!burns || !b.Seen("pot", true, -.1f)) { if (!burns) b.Seen("pot", false); return; } int s = Auto.Way(pot, hot, 3); if (s != 0) { if (b.Ready("side", .2f)) b.side = s; } else if (b.Ready("stir", .42f)) b.act = true;
        }
    }

    public partial class DriveJob
    {
        protected override void Hands(Auto b, float dt)
        {
            if (Asking) { base.Hands(b, dt); return; } if (run == null || end_ >= 0 || rest > 0) return; float want = 0; Car ahead = null; foreach (var c in cars) if (c.lorry && c.x > -24 && c.x < 75) ahead = c; bool free = true; foreach (var c in cars) if (!c.lorry && Mathf.Abs(c.z + 7.15f) < 1 && c.x > -46 && c.x < 14) free = false;
            bool out_ = off < -2; if (ahead != null && b.Seen("lorry", true, .4f) && (free || out_)) want = -3.75f; if (ahead == null) b.Seen("lorry", false); float lazy = b.Felt("off", off - want, dt), go = b.Felt("slide", slide, dt); float x = Mathf.Clamp(-lazy * 1.1f - go * 1.6f, -.8f, .8f); b.move.x = Mathf.Abs(x) > Mathf.Lerp(.22f, .06f, b.skill) ? x : 0;
            if (ahead != null && !free && !out_ && ahead.x < 34) b.move.y = -.6f; else if (kmh < 92) b.move.y = 1; if (tired > Mathf.Lerp(.72f, .5f, b.skill) && b.Ready("sip", 5)) { if (coffee > 0) b.act = true; else b.alt = true; } else if (tired > .6f && b.Ready("air", 11)) b.alt = true;
        }
    }
}
