using System;
using DS.Sim;
using UnityEngine;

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

        CharacterController cc; Vector3 speed; float eye = 1.64f, tall = 1.76f, step, stepped, boom = 1.7f, sink, blend; Camera view; Vector3 seatEye; float seatYaw; Vector3 leaveTo;
        public bool Free => seat == null && pose == "stand";
        public Vector3 Eye => transform.position + Vector3.up * eye;
        public Vector3 Facing => Quaternion.Euler(0, yaw, 0) * Vector3.forward;

        void Awake()
        {
            It = this; cc = GetComponent<CharacterController>(); cc.radius = .23f; cc.stepOffset = .34f; cc.slopeLimit = 52; cc.skinWidth = .02f; gameObject.layer = Layer.Actor; view = Camera.main; cam = view.transform;
        }
        public void Fit(Person p) { tall = p.look.height; cc.height = tall; cc.center = Vector3.up * tall / 2; }

        void Update()
        {
            if (Tour.paused) return; float dt = Time.deltaTime; if (!locked) Turn(dt);
            if (Keys.view.WasPressedThisFrame() && !locked) eyes = eyes == Eyes.First ? Eyes.Shoulder : Eyes.First;
            if (seat != null) { if (!locked && (Keys.back.WasPressedThisFrame() || Keys.move.ReadValue<Vector2>().sqrMagnitude > .5f)) Rise(); }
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
            var i = locked ? Vector2.zero : Vector2.ClampMagnitude(Keys.move.ReadValue<Vector2>(), 1); float tired = Tour.me != null ? Tour.me[Need.Sleep] : 0;
            float v = (Keys.brisk.IsPressed() ? 2.9f : 1.55f) * (1 - tired * .15f); var want = Quaternion.Euler(0, yaw, 0) * new Vector3(i.x, 0, i.y) * v;
            var flat = Vector3.MoveTowards(new Vector3(speed.x, 0, speed.z), want, dt * 9); speed = new Vector3(flat.x, cc.isGrounded ? -2 : speed.y - 9.81f * dt, flat.z);
            var was = transform.position; cc.Move((speed + (locked ? Vector3.zero : Elbow())) * dt); float gone = Vector3.Distance(new Vector3(was.x, 0, was.z), new Vector3(transform.position.x, 0, transform.position.z));
            step += gone; if (step - stepped > .72f) { stepped = step; Ev.SoundAt?.Invoke("step", transform.position); }
            Duck(dt);
        }

        // Nobody walks through anybody: too close, and you are eased aside.
        Vector3 Elbow()
        {
            var push = Vector3.zero; if (Lives.It == null) return push;
            foreach (var a in Lives.It.bodies.Values) { if (!a.isActiveAndEnabled) continue; var d = transform.position - a.transform.position; if (Mathf.Abs(d.y) > .8f) continue; d.y = 0; float m = d.magnitude; if (m < .48f) push += (m > .02f ? d / m : transform.right) * ((.48f - m) * 9); }
            return Vector3.ClampMagnitude(push, 2.2f);
        }

        // Low ceilings: the upper deck of a bus is 1.70 m. Anybody taller walks with a bent neck.
        Vector3 seen, last;
        void Duck(float dt)
        {
            var gone = transform.position - seen; seen = transform.position; gone.y = 0; if (gone.sqrMagnitude > .0001f) last = gone;
            // Look up here and one step ahead: going down the stairs, the edge of the deck comes at your forehead before it is above you.
            float room = 3; var go = new Vector3(last.x, 0, last.z).normalized; for (int i = 0; i < 4; i++) if (Physics.SphereCast(transform.position + go * (i * .22f) + Vector3.up * .45f, .14f, Vector3.up, out var h, 2.5f, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore)) room = Mathf.Min(room, h.distance + .59f);
            float want = Mathf.Min(tall, room - .04f); if (!locked && Keys.duck.IsPressed()) want = Mathf.Min(want, 1.1f); want = Mathf.Max(want, .95f);
            cc.height = Mathf.MoveTowards(cc.height, want, dt * (want < cc.height ? 7 : 2.5f)); cc.center = Vector3.up * cc.height / 2; eye = cc.height - .12f;
        }

        // Takes a seat, a bunk, a stool. The body goes there; the eyes follow.
        public void Take(Spot s, string how = null)
        {
            seat = s; pose = how ?? s.pose; s.user = Tour.me; leaveTo = transform.position; cc.enabled = false; transform.SetPositionAndRotation(s.transform.position, s.transform.rotation); seatYaw = s.transform.eulerAngles.y; yaw = seatYaw; pitch = pose == "lie" ? -18 : 0;
            seatEye = pose == "lie" ? new Vector3(0, .26f, -.05f) : pose == "sit" ? new Vector3(0, 1.17f, .08f) : pose == "stool" ? new Vector3(0, 1.42f, .06f) : pose == "floor" ? new Vector3(0, .78f, 0) : new Vector3(0, tall - .12f, .04f);
            if (body != null) { body.transform.SetPositionAndRotation(s.transform.position, s.transform.rotation); body.Pose(pose, Tour.me.act); } sink = 0;
        }

        public void Rise()
        {
            if (seat == null) return; var s = seat; seat = null; if (s.user == Tour.me) s.user = null; bool lay = pose == "lie"; pose = "stand"; var p = leaveTo;
            if (lay || (p - s.transform.position).sqrMagnitude > 9) p = Beside(s);
            transform.position = p; cc.enabled = true; speed = Vector3.zero; if (body != null) body.Pose("stand", "idle"); Doings.Stop();
        }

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
            blend = Mathf.MoveTowards(blend, eyes == Eyes.Shoulder ? 1 : 0, Time.deltaTime * 2.6f); float b = Mathf.SmoothStep(0, 1, blend); sink = Mathf.MoveTowards(sink, 1, Time.deltaTime * 1.6f);
            var rot = Quaternion.Euler(pitch, yaw, 0); var head = seat != null ? seat.transform.position + Quaternion.Euler(0, seatYaw, 0) * seatEye : transform.position + Vector3.up * eye;
            if (seat == null) head += Gait(); else if (sink < 1) head = Vector3.Lerp(cam.position, head, Mathf.SmoothStep(0, 1, sink));
            var from = head + Vector3.up * .02f; var arm = rot * new Vector3(.42f, .06f, -1.75f); float far = arm.magnitude; if (Physics.SphereCast(from, .14f, arm / far, out var h, far, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore)) far = Mathf.Max(.25f, h.distance - .03f);
            boom = far < boom ? far : Mathf.MoveTowards(boom, far, Time.deltaTime * 2.2f); cam.position = Vector3.Lerp(head + rot * new Vector3(0, .02f, .07f), from + arm.normalized * boom, b);
            cam.rotation = rot * Sway(); view.fieldOfView = Mathf.Lerp(fov, shoulderFov, b); if (body != null) body.Show(b > .35f && boom > .55f);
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
