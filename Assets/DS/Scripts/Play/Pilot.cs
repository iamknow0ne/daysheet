using System;
using DS.Sim;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    public enum Eyes { First, Shoulder }

    // The player's own body: walking, looking, sitting, lying in a bunk. First person or over the shoulder, switchable at any moment.
    [RequireComponent(typeof(CharacterController))]
    public class Pilot : MonoBehaviour
    {
        public static Pilot It; public static bool locked;                     // locked: something else has the controls (phone, talk, a job)
        public static Eyes eyes = Eyes.First; public static float fov = 68, shoulderFov = 54, mouse = .085f, pad = 150, headMove = 1;
        public Actor body; public Spot seat; public string pose = "stand"; public Transform cam; public float yaw, pitch;

        CharacterController cc; Vector3 speed; float eye = 1.64f, tall = 1.76f, stand = 1.76f, step, stepped, boom = 1.7f, sink, blend; Camera view; Vector3 seatEye; float seatYaw; Vector3 leaveTo;
        public bool Free => seat == null && pose == "stand";
        public Vector3 Eye => transform.position + Vector3.up * eye;
        public Vector3 Facing => Quaternion.Euler(0, yaw, 0) * Vector3.forward;
        // Over the shoulder the camera and the body are two things: you look where you like, and the body turns to where it goes.
        public bool Third => eyes == Eyes.Shoulder && squeeze < .5f && seat == null; float face, spin, faceTo, blocked, quiet, fall; Vector3 legs, acc, wish, bodyAt, against, moves; static Vector3 Flat(Vector3 v) { v.y = 0; return v; } static float Way(Vector3 d) => Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg;
        public Vector3 Aim => Third ? (cam.forward + Quaternion.Euler(0, face, 0) * Vector3.forward * .9f).normalized : cam.forward;

        void Awake()
        {
            It = this; path = new NavMeshPath(); cc = GetComponent<CharacterController>(); cc.radius = .19f; cc.stepOffset = .34f; cc.slopeLimit = 52; cc.skinWidth = .02f; gameObject.layer = Layer.Actor; view = Camera.main; cam = view.transform;
        }
        public void Fit(Person p) { tall = stand = p.look.height; }
        // Inside the bus everything is narrower: so is what others bump into of you.
        public static bool Aboard(Vector3 v) { var b = BusLight.It; if (b == null || !b.gameObject.activeInHierarchy) return false; var q = b.transform.InverseTransformPoint(v); return Mathf.Abs(q.x) < 6.97f && Mathf.Abs(q.z) < 1.24f && q.y > .2f && q.y < 3.9f; }

        void Update()
        {
            if (Tour.paused || Sites.Between) return; float dt = Time.deltaTime; if (!locked) Turn(dt);
            if (Keys.view.WasPressedThisFrame() && !locked) eyes = eyes == Eyes.First ? Eyes.Shoulder : Eyes.First;
            if (seat != null) { if (!locked && (Keys.back.WasPressedThisFrame() || Keys.Move.sqrMagnitude > .5f)) Rise(); }
            else Walk(dt);
        }

        void Turn(float dt)
        {
            var m = Keys.look.ReadValue<Vector2>() * mouse; var s = Keys.stick.ReadValue<Vector2>(); s *= s.magnitude; m += new Vector2(s.x, s.y * .7f) * (pad * dt);
            yaw += m.x; pitch = Mathf.Clamp(pitch - m.y, -78, Third ? 62 : 78); if (m.sqrMagnitude > .0004f) quiet = 0; else quiet += dt;
            // left alone, the camera drifts round behind you; never while you are coming towards it
            if (Third && !Going && quiet > 1.6f && legs.magnitude > .7f) { float off = Mathf.DeltaAngle(yaw, Way(legs)), k = Mathf.Abs(Mathf.Sin(off * Mathf.Deg2Rad)) * Mathf.Clamp01((quiet - 1.6f) / 1.5f); yaw += Mathf.Clamp(off, -60, 60) * (1 - Mathf.Exp(-.85f * k * dt)); pitch = Mathf.Lerp(pitch, 7, 1 - Mathf.Exp(-.35f * Mathf.Clamp01((quiet - 1.6f) / 1.5f) * dt)); }
            if (seat != null) { float away = Mathf.DeltaAngle(seatYaw, yaw), most = pose == "lie" ? 100 : 115; yaw = seatYaw + Mathf.Clamp(away, -most, most); }
        }

        void Walk(float dt)
        {
            var i = locked ? Vector2.zero : Vector2.ClampMagnitude(Keys.Move, 1); if (Going) { if (locked || i.y < -.3f || Mathf.Abs(i.x) > .75f && !walked) Halt(); else { Follow(dt); Duck(dt); return; } }
            bool tight = Aboard(transform.position), third = Third; cc.radius = tight ? .14f : .19f; float tired = Tour.me != null ? Tour.me[Need.Sleep] : 0;
            float v = (Keys.brisk.IsPressed() || Keys.sprint) ? tight ? 1.8f : 3.1f : 1.5f; if (!third) v *= i.y < -.1f ? .68f : Mathf.Lerp(1, .82f, Mathf.Abs(i.x)); v *= 1 - tired * .15f; var want = Quaternion.Euler(0, yaw, 0) * new Vector3(i.x, 0, i.y) * v; float asked = want.magnitude;
            if (tight && i.y > .3f) { var w = Ways.Into(transform.position, want); if (w != null) { w.Take(true); if (Going) return; } } want = Bend(want, tight);
            // a body has weight: it takes a step to get going, half a step to stop
            var go = Vector3.zero; Spring.Move(ref go, ref legs, ref acc, want, asked < .05f ? .10f : third ? .15f : .11f, dt); fall = cc.isGrounded ? -2 : fall - 9.81f * dt; var was = transform.position; cc.Move(go + (Vector3.up * fall + (locked ? Vector3.zero : Elbow(asked > .2f))) * dt);
            var real = Flat(transform.position - was) / Mathf.Max(dt, .001f); float gone = real.magnitude * dt; bool wall = asked > .3f && real.magnitude < asked * .4f; blocked = wall ? blocked + dt : 0; if (legs.magnitude > .3f && real.magnitude < legs.magnitude * .75f) { legs = Vector3.Lerp(legs, real, 1 - Mathf.Exp(-18 * dt)); acc *= .5f; }
            wish = blocked > .12f ? real.magnitude < .3f ? Vector3.zero : Vector3.ClampMagnitude(real, .6f) : want; if (asked > .3f && Vector3.Dot(want.normalized, against) < .8f) { against = want.normalized; blocked = 0; } moves = blocked > .12f ? real : legs; speed = new Vector3(legs.x, fall, legs.z);     // in front of a wall one stands, one does not march on the spot
            if (third) { if (want.magnitude > .25f) faceTo = Way(want); else if (locked && Talk.Open && Lives.It.Of(Talk.Who) is Actor o && o.isActiveAndEnabled && (o.transform.position - transform.position).sqrMagnitude < 16) faceTo = Way(o.transform.position - transform.position); } else if (legs.magnitude > .15f || Mathf.Abs(Mathf.DeltaAngle(face, yaw)) > 45) faceTo = yaw; Spring.Turn(ref face, ref spin, faceTo, third ? legs.magnitude > 2 ? .13f : .155f : .08f, dt);
            if (asked > .6f && gone < asked * dt * .35f) { held += dt; if (held > .22f) { held = -.9f; Push(want / Mathf.Max(want.magnitude, .01f)); } } else if (held > 0) held = 0; else held = Mathf.Min(0, held + dt);
            step += gone; if (step - stepped > (legs.magnitude > 2.2f ? 1.05f : .72f)) { stepped = step; Ev.SoundAt?.Invoke("step", transform.position); }
            Duck(dt);
        }

        // Walls, doorways and stairs lend a hand: when the way straight on ends within half a step, take the nearest direction that goes on. Off the middle, you are eased back to it.
        float held, lean; 
        Vector3 Bend(Vector3 want, bool tight)
        {
            float v = want.magnitude; if (v < .2f || !NavMesh.SamplePosition(transform.position, out var h, .45f, -1)) return want; var d = want / v; float far = tight ? .55f : .42f; var off = h.position - transform.position; off.y = 0; var from = h.position;
            bool Free(Vector3 e) => !NavMesh.Raycast(from, from + e * far, out _, -1); if (off.sqrMagnitude > .0004f) from += off.normalized * .03f; if (Free(d)) { lean = 0; return want + off * 3; }
            int most = tight ? 6 : 4; float side = lean != 0 ? Mathf.Sign(lean) : 1; for (int k = 1; k <= most; k++) for (int j = 0; j < 2; j++) { float a = k * 12 * (j == 0 ? side : -side); var e = Quaternion.Euler(0, a, 0) * d; if (!Free(e)) continue; lean = a; return e * (v * Mathf.Lerp(1, .72f, k / 6f)) + off * 3; }
            lean = 0; return want + off * 2;
        }

        // Pushing against a closed door opens it.
        static readonly Collider[] doors = new Collider[24];
        void Push(Vector3 d)
        {
            IUse best = null; float top = .2f; int n = Physics.OverlapSphereNonAlloc(transform.position + Vector3.up * 1.05f + d * .5f, 1.0f, doors, 1 << Layer.Use | 1 << Layer.Prop, QueryTriggerInteraction.Collide);
            for (int i = 0; i < n; i++) { var u = doors[i].GetComponentInParent<IUse>(); bool shut = u is BusDoor b ? b.Shut && b.Can : u is VenueDoor q && !q.IsOpen; if (!shut) continue; var to = u.Point - transform.position; to.y = 0; float k = Vector3.Dot(to.normalized, d) - to.magnitude * .2f; if (k > top) { top = k; best = u; } } best?.Use();
        }

        // Nobody stands like a wall: whoever is in your way hears you coming and makes room. Run into them, and both of you feel it.
        Vector3 Elbow(bool walking)
        {
            var push = Vector3.zero; if (Lives.It == null) return push; var to = legs.sqrMagnitude > .04f ? legs.normalized : Facing; float pace_ = legs.magnitude;
            foreach (var a in Lives.It.bodies.Values)
            {
                if (!a.isActiveAndEnabled) continue; var d = transform.position - a.transform.position; if (Mathf.Abs(d.y) > .8f) continue; d.y = 0; float m = d.magnitude; if (m > 1.5f) continue; var away = m > .02f ? d / m : transform.right; float ahead = -Vector3.Dot(d, to); var side = Vector3.Cross(Vector3.up, to); float beside = -Vector3.Dot(d, side);
                if (walking && !a.Walking && (m < .62f || ahead > 0 && ahead < .5f + pace_ * .6f && Mathf.Abs(beside) < .48f)) a.Aside(side * ((beside >= 0 ? 1 : -1) * Mathf.Clamp(.58f - Mathf.Abs(beside), .12f, .36f)));
                if (m > .44f) continue; push += away * ((.44f - m) * (walking ? 2.2f : 2.8f)); float into = Vector3.Dot(legs, -away); if (into > 1.0f) { float how = Mathf.Clamp01(into / 3); a.Bump(-away, how); if (body != null) body.Bump(away, how * .7f); legs += away * (into * .6f); acc = Vector3.zero; Ev.SoundAt?.Invoke("bump", transform.position); }
            }
            return Vector3.ClampMagnitude(push, .8f);
        }

        // Low ceilings: the upper deck of a bus is 1.70 m. Only the eyes bend down for them; the feet go where they like.
        Vector3 seen, last;
        void Duck(float dt)
        {
            var gone = transform.position - seen; seen = transform.position; gone.y = 0; if (gone.sqrMagnitude > .0001f) last = gone; bool tight = cc.radius < .16f;
            // Look up here and a step ahead: going down the stairs, the edge of the deck comes at your forehead before it is above you. What counts is the height above the floor there.
            float room = 3; var go = new Vector3(last.x, 0, last.z).normalized; int m = 1 << Layer.Ground | 1 << Layer.Prop; for (int i = 0; i < 3; i++) { var at = transform.position + go * (i * .2f); float low = 0; if (i > 0 && Physics.Raycast(at + Vector3.up * .5f, Vector3.down, out var f, 1.2f, m, QueryTriggerInteraction.Ignore)) low = .5f - f.distance; if (Physics.SphereCast(at + Vector3.up * (.55f + low), .10f, Vector3.up, out var h, 2.4f, m, QueryTriggerInteraction.Ignore)) room = Mathf.Min(room, h.distance + .65f); }
            float want = Mathf.Min(tall, room - .03f); bool low_ = !locked && Keys.duck.IsPressed(); if (low_) want = Mathf.Min(want, 1.1f); want = Mathf.Max(want, 1.05f);
            stand = Mathf.MoveTowards(stand, want, dt * (want < stand ? 4 : 2)); eye = stand - .12f; cc.height = tight ? 1.0f : Mathf.Min(1.3f, stand); cc.center = Vector3.up * cc.height / 2;
        }

        // ---------- going somewhere by yourself: down the stairs, off the bus, to where a finger points ----------
        NavMeshPath path; Vector3[] way; int next; float still, end; bool rail, walked; float? after;
        public bool Going => way != null; public void Halt() { way = null; pace = 0; if (rail) { rail = false; cc.enabled = true; speed = legs = acc = Vector3.zero; } }
        // rail: along the line itself, past every edge. Only for ways that are always open.
        public bool GoTo(Vector3 to, bool rail = false, float? face = null, bool walking = false)
        {
            if (locked || seat != null || !NavMesh.SamplePosition(transform.position, out var a, 1, -1) || !NavMesh.SamplePosition(to, out var b, 1.2f, -1)) return false; NavMesh.CalculatePath(a.position, b.position, -1, path); if (path.status == NavMeshPathStatus.PathInvalid || path.corners.Length < 2) return false;
            Halt(); way = rail ? Laid(path.corners) : path.corners; next = 1; still = 0; end = Time.time + 40; after = walking ? null : face; walked = walking; this.rail = rail; if (rail) cc.enabled = false; return true;
        }
        // The whole way in steps of ten centimetres, each with the floor under it: on stairs with a deck beside them the nearest floor is not always the right one.
        static Vector3[] Laid(Vector3[] c)
        {
            var l = new System.Collections.Generic.List<Vector3> { c[0] }; float y = c[0].y;
            for (int i = 1; i < c.Length; i++)
            {
                Vector3 a = c[i - 1], b = c[i]; int n = Mathf.Max(1, Mathf.CeilToInt(new Vector2(b.x - a.x, b.z - a.z).magnitude / .1f));
                for (int k = 1; k <= n; k++)
                {
                    var p = Vector3.Lerp(a, b, k / (float)n); bool ok = false; for (int j = 0; j < 9 && !ok; j++) { p.y = y + (j + 1) / 2 * .13f * (j % 2 == 0 ? -1 : 1); if (NavMesh.SamplePosition(p, out var h, .2f, -1) && new Vector2(h.position.x - p.x, h.position.z - p.z).sqrMagnitude < .005f) { y = h.position.y; ok = true; } }
                    if (!ok) y = Mathf.Lerp(y, b.y, 1f / (n - k + 1)); p.y = y; l.Add(p);
                }
            }
            return l.ToArray();
        }
        void Follow(float dt)
        {
            if (rail) { Ride(dt); return; }
            var d = way[next] - transform.position; d.y = 0; while (d.magnitude < (next == way.Length - 1 ? .06f : .14f)) { if (++next >= way.Length) { Halt(); speed = legs = acc = Vector3.zero; return; } d = way[next] - transform.position; d.y = 0; } if (Time.time > end) { Halt(); return; }
            float turn = Mathf.DeltaAngle(yaw, Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg); if (d.magnitude > .12f) yaw += turn * (1 - Mathf.Exp(-5.5f * dt)); bool stairs = NavMesh.SamplePosition(transform.position + d.normalized * .5f, out var f, .5f, -1) && f.position.y < transform.position.y - .12f; pitch = Mathf.Lerp(pitch, stairs ? 24 : 3, 1 - Mathf.Exp(-3 * dt));
            float v = Mathf.MoveTowards(new Vector2(speed.x, speed.z).magnitude, 1.5f * Mathf.Lerp(1, .3f, Mathf.Abs(turn) / 100), dt * 5); var go = d.normalized * v; var was = transform.position;
            cc.Move((go + Vector3.down * 2 + Elbow(true)) * dt);
            speed = new Vector3(go.x, 0, go.z); var off = transform.position - was; off.y = 0; float gone = off.magnitude; step += gone; if (step - stepped > .72f) { stepped = step; Ev.SoundAt?.Invoke("step", transform.position); }
            if (gone < v * dt * .3f) { still += dt; if (still > .3f && held <= 0) { held = .01f; Push(d.normalized); } if (still > 2.2f) Halt(); } else { still = 0; held = 0; }
        }

        // Along the laid line: legs, eyes and steps, no walls to catch on.
        float pace; void Ride(float dt)
        {
            if (Time.time > end) { Halt(); return; } if (next >= way.Length) { if (after.HasValue && Mathf.Abs(Mathf.DeltaAngle(yaw, after.Value)) > 2 && still < 1.2f) { still += dt; yaw += Mathf.DeltaAngle(yaw, after.Value) * (1 - Mathf.Exp(-5 * dt)); pitch = Mathf.Lerp(pitch, 0, 1 - Mathf.Exp(-4 * dt)); speed = Vector3.zero; return; } Halt(); pace = 0; return; }
            if (walked && Keys.Move.y < .15f) { pace = Mathf.MoveTowards(pace, 0, dt * 8); speed = Vector3.zero; return; }      // let go, and you stop where you are
            var far = way[Mathf.Min(next + 5, way.Length - 1)] - transform.position; float drop = far.y; far.y = 0; float turn = far.magnitude > .1f ? Mathf.DeltaAngle(yaw, Mathf.Atan2(far.x, far.z) * Mathf.Rad2Deg) : 0; yaw += turn * (1 - Mathf.Exp(-5 * dt)); pitch = Mathf.Lerp(pitch, drop < -.2f ? 22 : drop > .2f ? -6 : 3, 1 - Mathf.Exp(-3 * dt));
            bool steps = Mathf.Abs(drop) > .15f; pace = Mathf.MoveTowards(pace, (steps ? 1.05f : 1.45f) * Mathf.Lerp(1, .35f, Mathf.Abs(turn) / 90), dt * 4); float left = pace * dt, gone = left; var was = transform.position; var p = was;
            while (left > 0 && next < way.Length) { var d = way[next] - p; float m = new Vector2(d.x, d.z).magnitude; if (m <= left || m < .004f) { p = way[next++]; left -= m; } else { p += d * (left / m); left = 0; } }
            transform.position = p; Elbow(true); var v = (p - was) / Mathf.Max(dt, .001f); speed = new Vector3(v.x, 0, v.z); step += gone; if (step - stepped > (steps ? .42f : .72f)) { stepped = step; Ev.SoundAt?.Invoke("step", p); }
        }

        float Roof(Vector3 at) => Physics.SphereCast(at + Vector3.up * .55f, .10f, Vector3.up, out var h, 2.4f, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore) ? Mathf.Clamp(h.distance + .62f, 1.05f, tall) : tall;
        // Takes a seat, a bunk, a stool. The body goes there; the eyes follow.
        public void Take(Spot s, string how = null)
        {
            Halt(); seat = s; pose = how ?? s.pose; s.user = Tour.me; leaveTo = transform.position; cc.enabled = false; transform.SetPositionAndRotation(s.transform.position, s.transform.rotation); seatYaw = s.transform.eulerAngles.y; yaw = seatYaw; pitch = pose == "lie" ? -18 : 0;
            seatEye = pose == "lie" ? new Vector3(0, .26f, -.05f) : pose == "sit" ? new Vector3(0, 1.17f, .08f) : pose == "stool" ? new Vector3(0, 1.42f, .06f) : pose == "floor" ? new Vector3(0, .78f, 0) : new Vector3(0, Roof(s.transform.position) - .12f, .04f);
            if (body != null) { body.transform.SetPositionAndRotation(s.transform.position, s.transform.rotation); body.Pose(pose, Tour.me.act); } sink = 0;
        }

        public void Rise()
        {
            if (seat == null) return; var s = seat; seat = null; if (s.user == Tour.me) s.user = null; bool lay = pose == "lie"; pose = "stand"; var p = leaveTo;
            if (lay || (p - s.transform.position).sqrMagnitude > 9) p = Beside(s); up = 0; upFrom = cam.position; upTurn = cam.rotation;
            transform.position = p; cc.enabled = true; speed = legs = acc = Vector3.zero; seen = p; level = p.y; if (body != null) body.Pose("stand", "idle"); Doings.Stop();
            if (lay && Tour.road != null && Tour.road.story.now?.sit.id == "wake") Tour.road.story.Pass();      // you are up: that was that
            if (lay) { pitch = 4; stand = Mathf.Min(tall, 1.62f); var c = BusLight.It != null && Tour.me != null ? s.GetComponentInParent<BusBunk>() : null; if (c != null) { if (c.curtain != null) c.curtain.Pull(true); yaw = BusLight.It.transform.eulerAngles.y - 90; if (!shown && Tour.road != null && Tour.road.Day <= 4) { shown = true; Ev.Hint?.Invoke(Say.T("The stairs are ahead of you, on the left.", "L'escalier est devant toi, à gauche."), 5); } } else { var d = p - s.transform.position; yaw = Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg; } }
        }
        static bool shown; float up = 1, squeeze; Vector3 upFrom; Quaternion upTurn;

        // A free patch of floor next to a seat.
        public static Vector3 Beside(Spot s)
        {
            // Down or level, never up: above a top bunk is the roof of the bus.
            foreach (var d in new[] { s.transform.right, -s.transform.right, s.transform.forward, -s.transform.forward }) for (float r = .5f; r < 1.3f; r += .2f) for (float down = 0; down < 1.7f; down += .4f)
                if (UnityEngine.AI.NavMesh.SamplePosition(s.transform.position + d * r + Vector3.down * down, out var h, .45f, -1) && h.position.y < s.transform.position.y + .12f && !Physics.CheckCapsule(h.position + Vector3.up * .4f, h.position + Vector3.up * 1.3f, .2f, 1 << Layer.Prop | 1 << Layer.Ground, QueryTriggerInteraction.Ignore)) return h.position;
            return s.transform.position + s.transform.right * .7f;
        }

        Vector3 pivot, pivotV; float level, side, runs, outs, tightFor, lift, liftTo; readonly System.Collections.Generic.HashSet<Actor> gone = new System.Collections.Generic.HashSet<Actor>();
        void LateUpdate()
        {
            float dt = Time.deltaTime; if ((transform.position - bodyAt).sqrMagnitude > 1) { face = faceTo = yaw; spin = 0; level = transform.position.y; } bodyAt = transform.position;
            if (seat == null)
            {
                if (Going) { legs = moves = Flat(speed); acc = Vector3.zero; wish = legs; faceTo = legs.sqrMagnitude > .05f && Third ? Way(legs) : yaw; Spring.Turn(ref face, ref spin, faceTo, .12f, dt); } else if (Tour.paused || Sites.Between) legs = moves = wish = acc = Vector3.zero;
                if (body != null) { body.transform.SetPositionAndRotation(transform.position, Quaternion.Euler(0, face, 0)); body.Drive(moves, moves == legs ? acc : Vector3.zero, wish, face, spin, faceTo, .15f, Third ? .155f : .08f, Third ? .15f : .03f); }
            }
            else { face = faceTo = body != null ? body.transform.eulerAngles.y : yaw; spin = 0; legs = acc = wish = Vector3.zero; }
            blend = Mathf.MoveTowards(blend, eyes == Eyes.Shoulder ? 1 : 0, dt * 2.6f); /* a lamp post in the way is no reason to change the view; a corridor is */ tightFor = Mathf.Clamp(tightFor + (boom < (squeeze > .5f ? 1.20f : .80f) ? dt : -dt * 1.5f), 0, .5f); squeeze = Mathf.MoveTowards(squeeze, tightFor > (squeeze > .5f ? .02f : .45f) ? 1 : 0, dt * 2.5f); float b = Mathf.SmoothStep(0, 1, blend) * (1 - Mathf.SmoothStep(0, 1, squeeze)); sink = Mathf.MoveTowards(sink, 1, dt * 1.6f);
            // steps are climbed by the feet; the eyes go up a slope
            level = Mathf.Abs(level - transform.position.y) > .6f ? transform.position.y : Mathf.Lerp(level, transform.position.y, 1 - Mathf.Exp(-12 * dt));
            var rot = Quaternion.Euler(pitch, yaw, 0); var head = seat != null ? seat.transform.position + Quaternion.Euler(0, seatYaw, 0) * seatEye : new Vector3(transform.position.x, level + eye, transform.position.z);
            var hub = head - Vector3.up * .10f; if (seat == null) head += Gait(); else if (sink < 1) head = Vector3.Lerp(cam.position, head, Mathf.SmoothStep(0, 1, sink));
            lift = Mathf.Lerp(lift, liftTo, 1 - Mathf.Exp(-3.5f * dt)); var over = Quaternion.Euler(Mathf.Min(pitch + lift * b, 80), yaw, 0); var shot = Shoulder(hub, over, dt); rot = Quaternion.Slerp(rot, over, b); cam.position = Vector3.Lerp(head + rot * new Vector3(0, .02f, cc.radius < .16f ? .03f : .07f), shot, b);
            cam.rotation = rot * Sway(); if (up < 1 && seat == null) { up = Mathf.Min(1, up + dt * 1.5f); float k = Mathf.SmoothStep(0, 1, up); cam.position = Vector3.Lerp(upFrom, cam.position, k); cam.rotation = Quaternion.Slerp(upTurn, cam.rotation, k); } view.fieldOfView = Mathf.Lerp(fov, shoulderFov + runs * 5, b); if (body != null) body.Show(b > .35f && boom > .55f); Unblock(b, shot);
        }

        // The camera over the shoulder: it follows a little late, keeps off the walls before it touches them, comes in fast and goes out slowly.
        static readonly float[] Whiskers = { -26, -13, 13, 26 };
        Vector3 Shoulder(Vector3 hub, Quaternion rot, float dt)
        {
            if ((hub - pivot).sqrMagnitude > 2.2f) { pivot = hub; pivotV = Vector3.zero; } Spring.To(ref pivot, ref pivotV, hub, .055f, dt); int m = 1 << Layer.Ground | 1 << Layer.Prop; runs = Mathf.Lerp(runs, Mathf.Clamp01((legs.magnitude - 1.7f) / 1.2f), 1 - Mathf.Exp(-3 * dt));
            var right = Quaternion.Euler(0, yaw, 0) * Vector3.right; float s = .36f; if (Physics.SphereCast(pivot, .12f, right, out var h, s, m, QueryTriggerInteraction.Ignore)) s = Mathf.Max(0, h.distance - .02f); side = Mathf.Lerp(side, s, 1 - Mathf.Exp(-(s < side ? 16 : 3) * dt)); var from = pivot + right * side; var back = rot * Vector3.back; float len = Mathf.Lerp(2.2f, 2.75f, runs), hard = len, soft = len;
            if (Physics.SphereCast(from, .15f, back, out h, len, m, QueryTriggerInteraction.Ignore)) hard = Mathf.Max(.2f, h.distance - .02f); foreach (float a in Whiskers) if (Physics.Raycast(from, Quaternion.Euler(0, a, 0) * back, out h, len, m, QueryTriggerInteraction.Ignore)) soft = Mathf.Min(soft, Mathf.Lerp(len, h.distance, .75f * (1 - Mathf.Abs(a) / 36)));
            // something right behind you, and the sky above it: the camera climbs and looks down
            if (hard < 1.35f && pitch < 45) { float best = hard; float to = 0; for (int i = 1; i < 4 && best < 1.6f; i++) { float up_ = i * 14; var b2 = Quaternion.Euler(pitch + up_, yaw, 0) * Vector3.back; float d2 = Physics.SphereCast(from, .15f, b2, out h, len, m, QueryTriggerInteraction.Ignore) ? h.distance - .02f : len; if (d2 > best + .25f) { best = d2; to = up_; } } liftTo = to; } else if (hard > 1.9f) liftTo = Mathf.MoveTowards(liftTo, 0, dt * 25);
            float far = Mathf.Min(hard, soft); if (far < boom) { boom = Mathf.Lerp(boom, far, 1 - Mathf.Exp(-9 * dt)); outs = .25f; } else if ((outs -= dt) <= 0) boom = Mathf.Lerp(boom, far, 1 - Mathf.Exp(-2.6f * dt)); if (boom > hard) boom = Mathf.Lerp(boom, hard, 1 - Mathf.Exp(-45 * dt)); return from + back * boom + Vector3.up * (.05f * boom);
        }
        // Whoever stands between the camera and you is not drawn; their shadow stays.
        void Unblock(float b, Vector3 eye_)
        {
            if (Lives.It == null || Jobs.Now != null) return; bool on = b > .6f && seat == null; if (!on && gone.Count == 0) return; var d = eye_ - pivot; float len = d.magnitude; if (len < .1f) return; d /= len;
            foreach (var a in Lives.It.bodies.Values) { if (a == null) continue; bool hide = false; if (on && a.isActiveAndEnabled && Mathf.Abs(a.transform.position.y - transform.position.y) < .8f) { var q = a.transform.position + Vector3.up * 1.45f - pivot; float t = Vector3.Dot(q, d); bool was = gone.Contains(a); hide = t > .3f && t < len + .30f && (q - d * t).magnitude < (was ? .34f : .27f) || (a.head.position - eye_).sqrMagnitude < (was ? .55f : .40f); } if (hide == gone.Contains(a)) continue; if (hide) gone.Add(a); else gone.Remove(a); a.Show(!hide); }
        }

        // The small rise and fall of walking; nothing that makes anyone seasick.
        Vector3 Gait() { float v = Mathf.Clamp01(new Vector2(speed.x, speed.z).magnitude / 1.6f) * headMove, f = step * Mathf.PI / .72f; return new Vector3(0, Mathf.Abs(Mathf.Sin(f)) * .022f - .011f, 0) * v + transform.right * (Mathf.Sin(f) * .008f * v); }
        Quaternion Sway()
        {
            if (Tour.me == null) return Quaternion.identity; float d = Tour.me.body.drunk * 2.4f + Mathf.Max(0, Tour.me[Need.Sleep] - .6f) * 1.4f, t = Time.time; d *= headMove; float road = RoadRun.Now > 1 ? headMove : 0; var bumps = Quaternion.Euler((Mathf.PerlinNoise(t * 3.1f, 1) - .5f) * .34f * road, 0, (Mathf.PerlinNoise(t * .8f, 5) - .5f) * 1.1f * road);
            return bumps * Quaternion.Euler(Mathf.Sin(t * .7f) * d * .5f, Mathf.Sin(t * .43f) * d * .6f, Mathf.Sin(t * .55f + 1) * d);
        }
    }
}
