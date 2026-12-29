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
        public static Eyes eyes = Eyes.First; public static float fov = 68, shoulderFov = 52, mouse = .085f, pad = 150, headMove = 1;
        public Actor body; public Spot seat; public string pose = "stand"; public Transform cam; public float yaw, pitch;

        CharacterController cc; Vector3 speed; float eye = 1.64f, tall = 1.76f, stand = 1.76f, step, stepped, boom = 1.7f, sink, blend; Camera view; Vector3 seatEye; float seatYaw; Vector3 leaveTo;
        public bool Free => seat == null && pose == "stand";
        public Vector3 Eye => transform.position + Vector3.up * eye;
        public Vector3 Facing => Quaternion.Euler(0, yaw, 0) * Vector3.forward;

        void Awake()
        {
            It = this; cc = GetComponent<CharacterController>(); cc.radius = .19f; cc.stepOffset = .34f; cc.slopeLimit = 52; cc.skinWidth = .02f; gameObject.layer = Layer.Actor; view = Camera.main; cam = view.transform;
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
            yaw += m.x; pitch = Mathf.Clamp(pitch - m.y, -78, 78);
            if (seat != null) { float away = Mathf.DeltaAngle(seatYaw, yaw), most = pose == "lie" ? 100 : 115; yaw = seatYaw + Mathf.Clamp(away, -most, most); }
        }

        void Walk(float dt)
        {
            var i = locked ? Vector2.zero : Vector2.ClampMagnitude(Keys.Move, 1); if (Going) { if (locked || i.y < -.3f || Mathf.Abs(i.x) > .75f && !walked) Halt(); else { Follow(dt); Duck(dt); return; } }
            bool tight = Aboard(transform.position); cc.radius = tight ? .14f : .19f; float tired = Tour.me != null ? Tour.me[Need.Sleep] : 0;
            float v = (Keys.brisk.IsPressed() ? 2.9f : 1.55f) * (1 - tired * .15f); var want = Quaternion.Euler(0, yaw, 0) * new Vector3(i.x, 0, i.y) * v; float asked = want.magnitude; if (tight && i.y > .3f) { var w = Ways.Into(transform.position, want); if (w != null) { w.Take(true); if (Going) return; } } want = Bend(want, tight);
            var flat = Vector3.MoveTowards(new Vector3(speed.x, 0, speed.z), want, dt * (want.sqrMagnitude < .01f ? 14 : 9)); speed = new Vector3(flat.x, cc.isGrounded ? -2 : speed.y - 9.81f * dt, flat.z);
            var was = transform.position; cc.Move((speed + (locked ? Vector3.zero : Elbow(asked > .2f))) * dt); float gone = Vector3.Distance(new Vector3(was.x, 0, was.z), new Vector3(transform.position.x, 0, transform.position.z));
            if (asked > .6f && gone < asked * dt * .35f) { held += dt; if (held > .22f) { held = -.9f; Push(want / Mathf.Max(want.magnitude, .01f)); } } else if (held > 0) held = 0; else held = Mathf.Min(0, held + dt);
            step += gone; if (step - stepped > .72f) { stepped = step; Ev.SoundAt?.Invoke("step", transform.position); }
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

        // Nobody stands like a wall: whoever is in your way leans aside, and you slip past.
        Vector3 Elbow(bool walking)
        {
            var push = Vector3.zero; if (Lives.It == null) return push;
            foreach (var a in Lives.It.bodies.Values) { if (!a.isActiveAndEnabled) continue; var d = transform.position - a.transform.position; if (Mathf.Abs(d.y) > .8f) continue; d.y = 0; float m = d.magnitude; if (m > .62f) continue; var away = m > .02f ? d / m : transform.right; if (walking) { var side = Vector3.Cross(Vector3.up, Facing); a.Aside(side * (Vector3.Dot(side, -away) >= 0 ? .24f : -.24f)); } if (m < .40f) push += away * ((.40f - m) * (walking ? 1.2f : 2.5f)); }
            return Vector3.ClampMagnitude(push, .4f);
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
        readonly NavMeshPath path = new NavMeshPath(); Vector3[] way; int next; float still, end; bool rail, walked; float? after;
        public bool Going => way != null; public void Halt() { way = null; pace = 0; if (rail) { rail = false; cc.enabled = true; speed = Vector3.zero; } }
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
            var d = way[next] - transform.position; d.y = 0; while (d.magnitude < (next == way.Length - 1 ? .06f : .14f)) { if (++next >= way.Length) { Halt(); speed = Vector3.zero; return; } d = way[next] - transform.position; d.y = 0; } if (Time.time > end) { Halt(); return; }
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
            transform.position = p; cc.enabled = true; speed = Vector3.zero; seen = p; if (body != null) body.Pose("stand", "idle"); Doings.Stop();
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

        void LateUpdate()
        {
            if (body != null && seat == null) { body.transform.position = transform.position; float turn = eyes == Eyes.First || speed.sqrMagnitude > .1f ? 1 : .15f; body.transform.rotation = Quaternion.Slerp(body.transform.rotation, Quaternion.Euler(0, yaw, 0), Time.deltaTime * 9 * turn); }
            blend = Mathf.MoveTowards(blend, eyes == Eyes.Shoulder ? 1 : 0, Time.deltaTime * 2.6f); squeeze = Mathf.MoveTowards(squeeze, boom < (squeeze > .5f ? 1.25f : .85f) ? 1 : 0, Time.deltaTime * 2.5f); float b = Mathf.SmoothStep(0, 1, blend) * (1 - Mathf.SmoothStep(0, 1, squeeze)); sink = Mathf.MoveTowards(sink, 1, Time.deltaTime * 1.6f);
            var rot = Quaternion.Euler(pitch, yaw, 0); var head = seat != null ? seat.transform.position + Quaternion.Euler(0, seatYaw, 0) * seatEye : transform.position + Vector3.up * eye;
            if (seat == null) head += Gait(); else if (sink < 1) head = Vector3.Lerp(cam.position, head, Mathf.SmoothStep(0, 1, sink));
            var from = head + Vector3.up * .02f; var arm = rot * new Vector3(.42f, .06f, -1.75f); float far = arm.magnitude; if (Physics.SphereCast(from, .14f, arm / far, out var h, far, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore)) far = Mathf.Max(.25f, h.distance - .03f);
            boom = far < boom ? far : Mathf.MoveTowards(boom, far, Time.deltaTime * 2.2f); cam.position = Vector3.Lerp(head + rot * new Vector3(0, .02f, cc.radius < .16f ? .03f : .07f), from + arm.normalized * boom, b);
            cam.rotation = rot * Sway(); if (up < 1 && seat == null) { up = Mathf.Min(1, up + Time.deltaTime * 1.5f); float k = Mathf.SmoothStep(0, 1, up); cam.position = Vector3.Lerp(upFrom, cam.position, k); cam.rotation = Quaternion.Slerp(upTurn, cam.rotation, k); } view.fieldOfView = Mathf.Lerp(fov, shoulderFov, b); if (body != null) body.Show(b > .35f && boom > .55f);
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
