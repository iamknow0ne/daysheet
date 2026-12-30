using System;
using System.Collections.Generic;
using DS.Sim;
using Unity.Mathematics;
using UnityEngine;
using UnityEngine.AI;

namespace DS.Cast
{
    // How people get from here to there: a way through the house, a pace of their own, and everybody else in the way.
    // The body that obeys is a point with a mass and a front. What one sees is somebody from the book of walks (Gait.cs) who keeps up with it.
    public partial class Human
    {
        public static readonly List<Human> all = new List<Human>(); public override bool Walking => going; public Vector3 Velocity => vel;
        bool going, arriving; Action done; Quaternion face; Vector3 goal, way; float lost, since, stuck, begin, there; NavMeshPath path; readonly Vector3[] line = new Vector3[96]; int at, count;
        Vector3 vel, acc, want, mine, home; float facing, spin, turnTo, cruise = 1.3f, think, off, keep = 1, patience, halfV = .17f, halfF = .17f, slack = .15f; bool homed, late;

        static Vector3 Flat(Vector3 v) { v.y = 0; return v; }
        static float Yaw(Vector3 d) => Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg; static Vector3 Dir(float yaw) => Quaternion.Euler(0, yaw, 0) * Vector3.forward;

        public override void Go(Vector3 to, Quaternion f, Action arrived)
        {
            var before = done; done = null; bool sat = seated; if (going) { going = false; before?.Invoke(); if (!sat) { seated = false; then = null; } } done = arrived;      /* whoever waited for the old errand is told; what they do about it (sit down, for one) is not for halfway */ face = f; goal = to; lost = 0; since = Time.time; stuck = patience = 0; going = true; arriving = false; homed = false; begin = 0; bool up = seated && pose != "lie" && sewn && slot >= 0; if (seated) { seated = false; Leave(up); }
            if (!isActiveAndEnabled) { transform.SetPositionAndRotation(to, f); Finish(); return; }
            if (!Floor(to, f, false, out way)) way = to;
            if (Floor(transform.position, transform.rotation, pose == "lie", out var h)) { var d = transform.position - h; if (!up && d.sqrMagnitude < .3f) slide += d; else if (!up) CastSystem.Fresh(slot); transform.position = mine = h; } if (!Route()) { lost = Time.time + Mathf.Clamp(Vector3.Distance(transform.position, to) / 1.3f, .3f, 12); return; }      // no floor to walk on: be there a little later
            bool tired = who.mood < .35f || who[Need.Sleep] > .7f; late = act == "walk" || who.traits.drive > .85f; cruise = Pace(Style(), tired) * Mathf.Clamp(height / 1.76f, .92f, 1.08f) * R(.95f, 1.05f); if (up) begin = Time.time + Motions.clips[Motions.Id("sitout")].Length - .15f; if (up || !Hand(doing) && !carrying) doing = "idle"; string clip = up ? "sitout" : carrying ? "case" : doing; Play(clip, up ? .2f : .3f); prop?.For(clip); full = Left(transform.position); mouth = 0; near.Clear();
        }
        float full;
        // every manner of walking has its own speed
        float Pace(string style, bool tired) { switch (style) { case "drunk": return .95f; case "sad": return .80f; case "phone": return .98f; case "pockets": return 1.08f; case "heavy": return 1.10f; case "proud": return 1.20f; case "glad": return 1.38f; case "rush": return who.look.woman ? 1.45f : 1.58f; default: return tired ? 1.10f : who.look.woman ? 1.22f : 1.30f; } }
        static bool Hand(string c) => c == "phone" || c == "hold" || c == "drink" || c == "smoke" || c == "call";      // things one keeps in the hand while walking
        bool Route()
        {
            path = path ?? new NavMeshPath(); if (!NavMesh.CalculatePath(transform.position, way, -1, path) || path.status == NavMeshPathStatus.PathInvalid) return false; count = path.GetCornersNonAlloc(line); at = 1; if (count < 2) { count = 2; line[0] = transform.position; line[1] = way; } return true;
        }
        // Up from a seat, on to the floor in front of it.
        void Leave(bool gently)
        {
            var p = transform.position; if (Floor(p, transform.rotation, pose == "lie", out var h)) transform.position = mine = h;
            if (gently) { slide = p - transform.position; slide.y = 0; slow = 2.4f; var c = Motions.clips[Motions.Id("sitout")]; shift = Vector3.zero; if (current >= 0) shiftNow.z += (Motions.hips[Motions.clips[current].start].z - Motions.hips[c.start].z) * legs; } else { shift = Vector3.zero; shiftNow = Vector3.zero; CastSystem.Fresh(slot); }
            CastSystem.Lift(slot);
        }

        // The piece of floor that belongs to a seat, a mark or a bunk: in front of it if there is room, else beside it, on the same storey and on this side of the wall. From a bunk it goes down, never up.
        static readonly float[] Round = { 0, 25, -25, 50, -50, 90, -90, 180 };
        static bool Floor(Vector3 to, Quaternion f, bool bunk, out Vector3 floor)
        {
            floor = to; if (!bunk && NavMesh.SamplePosition(to, out var h, .22f, -1)) { floor = h.position; return true; }
            for (float down = 0; down < (bunk ? 1.9f : .2f); down += .35f) for (float r = .42f; r < 1.2f; r += .22f) foreach (float a in Round)
            {
                var q = to + Vector3.down * down + f * Quaternion.Euler(0, a, 0) * Vector3.forward * r; if (!NavMesh.SamplePosition(q, out h, .22f, -1) || h.position.y > to.y + .3f || !bunk && h.position.y < to.y - .5f) continue;
                if (!bunk && Physics.Linecast(to + Vector3.up * 1.0f, h.position + Vector3.up * 1.0f, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore)) continue; floor = h.position; return true;
            }
            if (!NavMesh.SamplePosition(to, out h, 1.5f, -1)) return false; floor = h.position; return true;
        }

        void Update()
        {
            Tally(); if (who == null || who.isPlayer) return; float dt = Time.deltaTime; if (dt <= 0) return; if (going && lost > 0) { if (Time.time > lost) { lost = 0; Finish(); } return; }
            var p = transform.position; float y = transform.eulerAngles.y; if ((p - mine).sqrMagnitude > .0009f || Mathf.Abs(Mathf.DeltaAngle(y, facing)) > 1.5f) Placed(p, y); squeezed -= dt; if (squeezed <= 0) { squeezed = .1f; Squeeze(); }
            if (going) Travel(dt); else Stand(dt); mine = transform.position; transform.rotation = Quaternion.Euler(0, facing, 0);
        }
        // Somebody else has put us somewhere: the last step means nothing here.
        void Placed(Vector3 p, float y) { if ((p - mine).sqrMagnitude > .16f) { CastSystem.Fresh(slot); slide = Vector3.zero; rise = p.y; } mine = p; facing = y; spin = 0; vel = acc = want = Vector3.zero; if (!going) { face = transform.rotation; homed = false; } else if ((goal - p).sqrMagnitude < 1.5f) { going = false; done = null; face = transform.rotation; homed = false; } else if (!Route()) lost = Time.time + 2; }

        // Standing somewhere is not standing still: you turn to who is talking to you, and take a step when somebody wants to pass.
        void Stand(float dt)
        {
            if (!homed) { homed = true; home = transform.position; } if (seated) { vel = acc = want = Vector3.zero; Spring.Turn(ref facing, ref spin, face.eulerAngles.y, .16f, dt); return; }
            bool free = Natural(doing) && pose == "stand"; turnTo = face.eulerAngles.y; if (free && life.at) { var d = Flat(life.at.position - transform.position); if (d.sqrMagnitude > .09f && Mathf.Abs(Mathf.DeltaAngle(turnTo, Yaw(d))) > 50) turnTo = Yaw(d); }
            var to = home; if (free && Time.time < asideTill) { var q = home + asideTo; if (NavMesh.SamplePosition(q, out var h, .12f, -1)) to = h.position; } var go = Flat(to - transform.position); float m = go.magnitude; want = m < .04f ? Vector3.zero : Vector3.ClampMagnitude(go * 2.8f, .75f);
            if (want != Vector3.zero || vel.sqrMagnitude > .0004f) { var p = transform.position; Spring.Move(ref p, ref vel, ref acc, want, .16f, dt); if (m < .04f && vel.sqrMagnitude < .003f) vel = acc = Vector3.zero; p.y = transform.position.y; transform.position = p; } Spring.Turn(ref facing, ref spin, turnTo, .26f, dt);
        }

        void Travel(float dt)
        {
            var p = transform.position; if (Time.time < begin) { vel = acc = want = Vector3.zero; return; } while (at < count - 1 && Flat(line[at] - p).sqrMagnitude < .03f) at++; float left = Left(p);
            if (left < .10f || arriving)
            {   // the last few centimetres and the turn on the spot
                if (!arriving) { arriving = true; there = Time.time; } want = Vector3.ClampMagnitude(Flat(way - p) * 3, .4f); turnTo = face.eulerAngles.y; if (Mathf.Abs(Mathf.DeltaAngle(facing, turnTo)) < 9 && vel.sqrMagnitude < .03f && Time.time - there > .25f || Time.time - there > 1.6f) { Finish(); return; }
            }
            else { think -= dt; if (think <= 0) { think = .1f; Think(p, left); } if (want.sqrMagnitude > .03f) turnTo = Mathf.Abs(off) < 9 ? Yaw(Along(p, .40f, out _)) : Yaw(want); }
            if (left < .28f && begin >= 0) turnTo = face.eulerAngles.y; Spring.Move(ref p, ref vel, ref acc, want, halfV, dt); if (polite && !arriving) p = Apart(p, dt); if (NavMesh.SamplePosition(p, out var h, .4f, -1) && Mathf.Abs(h.position.y - p.y) < .5f) p = h.position; else p = transform.position; var real = Flat(p - transform.position); float gone = real.magnitude; transform.position = p; if (gone < vel.magnitude * dt * .8f) { vel = Vector3.Lerp(vel, real / dt, 1 - Mathf.Exp(-12 * dt)); acc *= .6f; } Spring.Turn(ref facing, ref spin, turnTo, arriving ? .20f : halfF, dt);
            if (gone < .3f * want.magnitude * dt + .05f * dt && !arriving && mouth == 0) { stuck += dt; if (stuck > 2.5f && stuck - dt <= 2.5f) Route(); } else stuck = Mathf.Max(0, stuck - dt * 2); if (stuck > 7 || Time.time - since > 150) { gave++; Finish(); }
        }
        float Left(Vector3 p) { if (at >= count) return 0; float s = Flat(line[at] - p).magnitude; for (int i = at; i < count - 1; i++) s += Flat(line[i + 1] - line[i]).magnitude; return s; }
        // where one is after so many metres along the way
        Vector3 Along(Vector3 p, float s, out Vector3 spot)
        {
            spot = p; var d = Dir(facing); for (int i = at; i < count; i++) { var e = line[i] - spot; float m = Flat(e).magnitude; if (m > .001f) d = Flat(e) / m; if (m >= s) { spot += e * (s / Mathf.Max(m, .001f)); return d; } s -= m; spot = line[i]; } return d;
        }

        // Ten times a second: where to put the next steps. Every direction is weighed: does it lead there, is there a wall, whom would I bump into and how soon.
        // It is the time that is left, not the distance, that makes people give way; and they do it early, by a few degrees.
        static readonly float[] Fan = { 0, 9, -9, 18, -18, 30, -30, 45, -45, 65, -65, 90, -90 }, Speeds = { 1, .55f, .12f }; static readonly List<Human> close = new List<Human>();
        void Think(Vector3 p, float left)
        {
            if (at < count - 1 && Mathf.Abs(line[at + 1].y - p.y) < 1 && !NavMesh.Raycast(p, line[at + 1], out _, -1)) at++; var dir = Along(p, .35f, out _); float v0 = Mathf.Min(cruise, .22f + Mathf.Sqrt(left * 1.7f)); if (polite && Passage(p, dir, left)) return; close.Clear();
            foreach (var o in all) { if (o == this || !o.Upright) continue; var d = o.transform.position - p; if (Mathf.Abs(d.y) > .9f || d.sqrMagnitude > 20 || o.vel.sqrMagnitude < .01f && Vector3.Dot(Flat(d), dir) < -.2f) continue; if ((o.transform.position - way).sqrMagnitude < .1f && left < 1) continue; close.Add(o); }
            float best = 1e9f, a1 = 0, k1 = 1; if (close.Count == 0 && patience <= 0) { off = 0; keep = 1; want = dir * v0; return; } float need = Mathf.Lerp(.52f, .24f, patience / 1.4f), len = .40f + .45f * v0, shy = Mathf.Lerp(1, .10f, Mathf.InverseLerp(.9f, 1.6f, patience));      /* after a while one squeezes through */
            foreach (float a in Fan)
            {
                var e = Quaternion.Euler(0, a, 0) * dir; float wall = NavMesh.Raycast(p, p + e * len, out var hit, -1) ? 1 - hit.distance / len : 0; if (a == 0) wall *= .3f;
                foreach (float k in Speeds)
                {
                    float c = (1 - Mathf.Cos(a * Mathf.Deg2Rad)) * 1.7f + (1 - k) * 1.0f + wall * 2.4f * Mathf.Lerp(.3f, 1, k) + Mathf.Abs(a - off) * .006f + Mathf.Abs(k - keep) * .2f + (a < 0 ? .035f : 0); var v = e * (v0 * k);
                    foreach (var o in close)
                    {
                        var d = Flat(o.transform.position - p); var rel = v - o.vel; float rr = rel.sqrMagnitude, t = rr > .0025f ? Vector3.Dot(d, rel) / rr : 0, n = need * (o.who.isPlayer ? 1.12f : 1), wide = n + .20f; if (t <= 0) { if (d.sqrMagnitude < n * n * .6f && Vector3.Dot(d, e) > 0) c += 1.5f * k * shy; continue; } if (t > 2.8f) continue;
                        float m = (d - rel * t).magnitude; if (m < wide) c += (wide - m) / wide * (m < n ? 5.5f : 3) * Mathf.Exp(-t / 1.1f) * shy;
                    }
                    if (c < best) { best = c; a1 = a; k1 = k; }
                }
            }
            off = a1; keep = k1; want = Quaternion.Euler(0, a1, 0) * dir * (v0 * k1); patience = Mathf.Clamp(patience + (k1 < .5f ? .1f : -.05f), 0, 1.6f); if (patience > .9f && k1 < .5f && Time.time > asked && me != null && close.Contains(me) && (me.transform.position - p).sqrMagnitude < 1.4f) { asked = Time.time + 14; bool fr = Say.french || who.speaks[0] == "fr" && me.who != null && System.Array.IndexOf(me.who.speaks, "fr") >= 0; string w = fr ? patience > 0 && rng.Next(2) == 0 ? "Pardon." : "Je peux passer ?" : rng.Next(2) == 0 ? "Sorry, can I…" : "Mind your back."; Ev.Said?.Invoke(who, w, 1.4f); Speak(1.2f, null); life.Glance(1.6f); }
            // whoever stands in the way hears you coming
            foreach (var o in close) { if (o.going || o.who.isPlayer || o.seated) continue; var d = Flat(o.transform.position - p); float ahead = Vector3.Dot(d, dir); if (ahead < 0 || ahead > 1.5f) continue; var side = d - dir * ahead; float m = side.magnitude; if (m < .5f) o.Aside((m > .03f ? side / m : Vector3.Cross(Vector3.up, dir)) * Mathf.Min(.34f, .56f - m)); }
        }
        public bool Seated => seated; bool Upright => sewn && slot >= 0 && !seated && transform.position.y > -100;

        void Finish()
        {
            if (counting && going && count > 1 && full > 1.5f) { trips++; taken += Time.time - Mathf.Max(since, begin); ideal += full / cruise + .6f; } mouth = 0; near.Clear(); going = arriving = false; homed = false; stuck = patience = off = 0; keep = 1; vel = acc = want = Vector3.zero; var p = transform.position; transform.position = mine = goal; if (slot < 0) { transform.rotation = face; facing = face.eulerAngles.y; } var d = p - goal; slide = d.magnitude > .9f ? Vector3.zero : slide + d; slow = 4; if (d.magnitude > .9f) CastSystem.Fresh(slot); if (Mathf.Abs(d.y) < .5f) rise = p.y; var f = done; done = null; f?.Invoke();
        }

        // ---------- the player's body is steered from outside ----------
        public override void Drive(Vector3 v, Vector3 a, Vector3 wish, float f, float s, float to, float hv, float hf, float loose) { vel = Flat(v); acc = Flat(a); want = Flat(wish); facing = f; spin = s; turnTo = to; halfV = hv; halfF = hf; slack = loose; squeezed -= Time.deltaTime; if (squeezed <= 0) { squeezed = .1f; Squeeze(); } }

        public string Legwork { get { var g = CastSystem.Gait(slot); string b = "-"; if (g.live == 1) foreach (var k in Gaits.Bank) if (k.Value == Gaits.ranges[g.range].w) b = k.Key; return b + " row " + g.row + " rate " + g.rate.ToString("0.00") + " w " + gaitW.ToString("0.0") + " arms " + armW.ToString("0.0") + " v " + vel.magnitude.ToString("0.00") + " of " + cruise.ToString("0.00") + " " + (Style() ?? "plain") + " off " + off + " legs " + legs.ToString("0.00") + " far " + Vector2.Distance(new Vector2(transform.position.x, transform.position.z), g.vis).ToString("0.00") + " at " + transform.position.ToString("0.00") + " face " + facing.ToString("0") + " vface " + (g.vface * Mathf.Rad2Deg).ToString("0") + " to " + turnTo.ToString("0") + " vel " + vel.ToString("0.00") + " book " + (g.live == 1 ? Gaits.vel[g.row].ToString() : "") + " mir " + g.mir + " vis " + g.vis; } }

        public string Road { get { var s = who.id + " goal " + goal.ToString("0.0") + " way " + way.ToString("0.0") + " " + (path == null ? "-" : path.status.ToString()) + " left " + (count > 0 ? Left(transform.position).ToString("0.0") : "") + " at " + at + "/" + count + ":"; for (int i = 0; i < count; i++) s += " " + line[i].ToString("0.0"); return s; } }

        // ---------- close by ----------
        Vector3 aside, asideTo; float asideTill, squeezed, twistTo, twist, twistV; Vector3 jolt, joltV; float jolted;
        public override void Aside(Vector3 by) { if (seated || who.isPlayer || going) return; asideTo = Flat(by); asideTill = Time.time + 1.1f; }
        // Passing somebody closely one turns the shoulder that is nearer.
        float glances, asked; void Squeeze()
        {
            twistTo = 0; if (!Upright) return; float best = 0; foreach (var o in all)
            {
                if (o == this || !o.Upright) continue; var d = o.transform.position - transform.position; if (Mathf.Abs(d.y) > .9f) continue; d.y = 0; float m = d.magnitude; if (o == me && m < 2.6f && Time.time > glances && who.act != "sleep") { glances = Time.time + R(7, 18); if (Vector3.Dot(d, Dir(facing)) > 0 && rng.Next(3) > 0) life.Glance(R(.9f, 1.8f)); } if (m > 1.05f || (vel - o.vel).sqrMagnitude < .12f) continue; var l = Quaternion.Euler(0, -facing, 0) * d; float side = Mathf.Clamp01((.62f - Mathf.Abs(l.x)) / .3f), near = Mathf.Clamp01((1.05f - m) / .35f), k = side * near * (l.z > -.45f ? 1 : .3f); if (k > best) { best = k; twistTo = 30 * k * (l.x >= 0 ? 1 : -1); }
            }
        }
        // Somebody ran into you.
        public override void Bump(Vector3 push, float how)
        {
            if (Time.time < jolted) return; jolted = Time.time + .9f; var l = Quaternion.Euler(0, -facing, 0) * push.normalized; joltV += new Vector3(l.z * 150, -l.x * 110, -l.x * 90) * how; if (who.isPlayer || seated) return; if (!going) Aside(push.normalized * (.16f + .16f * how)); else { vel += push.normalized * (.5f * how); patience = Mathf.Max(patience, .5f); } if (who.act == "sleep" || who.act == "play") return; life.Glance(1.4f + how); life.Feel(how > .6f && who.mood < .7f ? "annoyed" : "surprised");
        }

        // ---------- what the legs should look up ----------
        static bool Natural(string c) => c == "idle" || c == "pockets" || c == "fold" || c == "phone" || c == "hold" || c == "drink" || c == "talk" || c == "call" || c == "guard" || c == "smoke" || c == "case" || c == "sitout"; float gaitW, armW, rise; float2 ground; float slope;
        string Style()
        {
            if (who.body.drunk > .45f) return "drunk"; if (doing == "call") return "phone"; if (who.mood < (who.isPlayer ? .2f : .26f)) return "sad"; if (who.look.weight > .82f) return "heavy"; if (going && late) return "rush"; if (who.isPlayer) return null; if (!going && doing == "fold") return "folded"; if (doing == "pockets") return "pockets"; if (who.mood > .8f) return "glad"; if (who.traits.pride > .65f && !who.look.woman) return "proud"; return null;
        }
        void Legs(float dt, ref Pose p, ref Stride g)
        {
            bool up = !seated && Time.time >= begin; float v = vel.magnitude; bool move = up && (going || v > .08f || want.sqrMagnitude > .003f || Mathf.Abs(Mathf.DeltaAngle(facing, turnTo)) > 25 && Natural(doing)); bool on = up && (move || Natural(doing) && pose == "stand"); gaitW = Mathf.MoveTowards(gaitW, on ? 1 : 0, dt * (on ? 4.5f : 3)); pace = v; if (gaitW <= 0) return;
            string st = Style(); int s = st == null ? -1 : Gaits.Id(st), own = Gaits.Id(who.look.woman ? "woman" : "man"), easy = Gaits.Id("easy"); float fast = Mathf.Max(v, want.magnitude); g.on = 1; g.calm = v < .08f && want.sqrMagnitude < .0025f && Mathf.Abs(Mathf.DeltaAngle(facing, turnTo)) < 8 ? 1 : 0; g.banks = fast > 1.95f ? new int4(own, Gaits.Id("jog"), easy, -1) : g.calm == 1 ? new int4(st == "rush" ? -1 : s, easy, own, -1) : st == "rush" ? new int4(own, s, easy, -1) : new int4(s, own, easy, -1); g.miss = s >= 0 && st != "rush" && fast <= 1.95f ? .9f : .35f;
            var o = transform.position; g.pos = new float2(o.x, o.z); g.vel = new float2(vel.x, vel.z); g.face = facing * Mathf.Deg2Rad; g.dt = dt; g.legs = Mathf.Max(legs, .5f); g.slack = slack; g.seed = (uint)Mathf.Abs(who.look.seed) + 1; bool onWay = going && !arriving && lost <= 0 && count > 1 && Mathf.Abs(off) < 9 && Time.time >= begin;
            for (int i = 0; i < 3; i++)
            {
                float t = (i + 1) / 3f; var q = o; var a = vel; var b = acc; Spring.Move(ref q, ref a, ref b, want, halfV, t); float to = turnTo; if (onWay) { float m = Flat(q - o).magnitude; to = Yaw(Along(o, m + .2f, out _)); Along(o, m, out q); if (Left(o) < m + .15f) to = face.eulerAngles.y; } float f = facing, w = spin; Spring.Turn(ref f, ref w, to, halfF, t); g.turn[i] = f * Mathf.Deg2Rad; var z = new float2(q.x, q.z); if (i == 0) g.at0 = z; else if (i == 1) g.at1 = z; else g.at2 = z;
            }
            // stairs: each foot looks for the floor under itself
            if (Mathf.Abs(o.y - rise) > .012f) slope = Time.time + .7f; var under = new float2(0, 0); if (Time.time < slope && CastSystem.Close(o, 14)) for (int k = 0; k < 2; k++) { var b = puppet.bone[k == 0 ? Rig.FootL : Rig.FootR]; var from = b.position + transform.forward * .05f; from.y = o.y + .55f; if (Physics.Raycast(from, Vector3.down, out var h, 1.1f, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore) && h.normal.y > .7f) under[k] = Mathf.Clamp(h.point.y - rise, -.34f, .34f); }
            ground = math.lerp(ground, under, 1 - math.exp(-18 * dt)); p.ground = ground;
        }
    }
}
