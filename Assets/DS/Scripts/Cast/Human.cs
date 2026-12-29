using System;
using System.Threading.Tasks;
using DS.Sim;
using Unity.Collections;
using Unity.Mathematics;
using UnityEngine;
using UnityEngine.AI;
using Random = UnityEngine.Random;

namespace DS.Cast
{
    // A person in the world: walks, sits, works, looks, talks. Play tells it where and what; how is decided here.
    public class Human : Actor
    {
        public Puppet puppet; public int slot = -1; public override bool Walking => going; NavMeshAgent nav; Task cutting; readonly Face life = new Face(); bool cut, sewn, shown = true; float height, legs;

        // ---------- birth ----------
        public static Actor New(Person p, Transform parent)
        {
            var g = new GameObject(p.Short); g.transform.SetParent(parent, false); g.layer = Layer.Actor; var h = g.AddComponent<Human>(); h.who = p; h.height = p.look.height; Maker.Preload(p.look); h.puppet = new Puppet(p.look, g.transform); h.head = h.puppet.bone[Rig.Head]; h.handL = h.puppet.bone[Rig.L + Rig.Hand]; h.handR = h.puppet.bone[Rig.R + Rig.Hand]; h.head.position = g.transform.position + Vector3.up * (h.height - .14f);
            if (!p.isPlayer) { var c = g.AddComponent<CapsuleCollider>(); c.radius = .23f; c.height = h.height; c.center = Vector3.up * h.height / 2; c.isTrigger = true; var n = h.nav = g.AddComponent<NavMeshAgent>(); n.radius = .22f; n.height = 1.55f; n.speed = 1.3f; n.acceleration = 3.2f; n.angularSpeed = 0; n.updateRotation = false; n.stoppingDistance = .02f; n.autoBraking = true; n.obstacleAvoidanceType = ObstacleAvoidanceType.LowQualityObstacleAvoidance; n.avoidancePriority = 30 + (p.look.seed * 7 & 31); n.enabled = false; }
            var pup = h.puppet; if (!Res.browser) h.cutting = Task.Run(() => pup.Cut()); CastSystem.Wake(); CastSystem.sewing.Enqueue(h); h.rng = new System.Random(p.look.seed); h.Pose("stand", "idle"); return h;
        }
        System.Random rng; float R(float a, float b) => a + (b - a) * (float)rng.NextDouble();
        public bool TrySew()
        {
            if (!this) return true; if (Res.browser && !cut) { cut = true; puppet.Cut(); return false; }       // no threads in a browser: the arithmetic in one frame, the meshes in the next
            if (cutting != null && !cutting.IsCompleted) return false; if (cutting != null && cutting.IsFaulted) { Debug.LogError("cast: " + who?.id + " " + cutting.Exception?.InnerException); return true; }
            puppet.Sew(); sewn = true; legs = puppet.shape.legs; life.Begin(puppet, who); Show(shown); if (isActiveAndEnabled) OnEnable(); return true;
        }
        void OnEnable() { if (sewn && slot < 0) { slot = CastSystem.Join(this); last = transform.position; pace = 0; } }
        void OnDisable() { CastSystem.Leave(this, slot); slot = -1; if (going) { going = false; var d = done; done = null; if (nav && nav.enabled) nav.enabled = false; d?.Invoke(); } }
        void OnDestroy() => puppet?.Free();
        public override void Show(bool v)
        {   // in first person your own head goes, your body, arms and shadow stay
            shown = v; if (!sewn) return; bool own = who != null && who.isPlayer; var s = v ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.ShadowsOnly;
            foreach (var r in new Renderer[] { puppet.face, puppet.hair }) if (r) { r.enabled = v || own; r.shadowCastingMode = s; } puppet.body.enabled = v || own; foreach (var e in new[] { puppet.eyeL, puppet.eyeR }) e.GetChild(0).gameObject.SetActive(v);
        }

        // ---------- walking ----------
        bool going; float lost; Action done; Quaternion face; Vector3 goal, last; float since, pace, stuck, turning; string gait = "walk";
        public override void Go(Vector3 to, Quaternion f, Action arrived)
        {
            var before = done; done = null; if (going) before?.Invoke(); done = arrived; face = f; goal = to; lost = 0; since = Time.time; stuck = 0; if (seated) { seated = false; Leave(); }
            if (!nav || !isActiveAndEnabled) { transform.SetPositionAndRotation(to, f); going = false; End(); return; }
            nav.enabled = true; if (!nav.isOnNavMesh && NavMesh.SamplePosition(transform.position, out var h, 2.5f, NavMesh.AllAreas)) nav.Warp(h.position); var way = NavMesh.SamplePosition(to, out var e, 1.4f, NavMesh.AllAreas) ? e.position : to;
            if (!nav.isOnNavMesh || !nav.SetDestination(way)) { nav.enabled = false; going = true; lost = Time.time + Mathf.Clamp(Vector3.Distance(transform.position, to) / 1.3f, .3f, 12); return; }   // no floor to walk on: be there a little later bool tired = who.mood < .35f || who[Need.Sleep] > .7f, late = act == "walk" || who.traits.drive > .85f; nav.speed = (tired ? 1.0f : late ? 1.5f : 1.28f) * Mathf.Clamp(height / 1.76f, .92f, 1.08f) * R(.95f, 1.05f); gait = who.traits.pride > .5f ? "stroll" : "walk"; going = true; turning = 0; Play(carrying ? "case" : "idle", .3f);
        }
        Vector3 aside, asideTo; float asideTill; public override void Aside(Vector3 by) { if (seated || who.isPlayer) return; asideTo = by; asideTill = .5f; }
        void Leave() { shift = Vector3.zero; var p = transform.position; if (NavMesh.SamplePosition(p, out var h, 1.6f, NavMesh.AllAreas)) transform.position = h.position; CastSystem.Lift(slot); }
        void Update()
        {
            if (going && lost > 0) { if (Time.time > lost) { lost = 0; End(); } return; }
            if (!going) { if (turning > 0) { transform.rotation = Quaternion.RotateTowards(transform.rotation, face, 200 * Time.deltaTime); turning -= Time.deltaTime; } return; }
            var v = nav.velocity; v.y = 0; if (v.sqrMagnitude > .02f) { var look = Quaternion.LookRotation(v); float off = Quaternion.Angle(transform.rotation, look); transform.rotation = Quaternion.RotateTowards(transform.rotation, look, Mathf.Lerp(90, 420, off / 90) * Time.deltaTime); nav.speed = Mathf.Max(nav.speed, .5f); stuck = 0; } else stuck += Time.deltaTime;
            bool there = nav.isOnNavMesh && !nav.pathPending && nav.remainingDistance < .05f || (transform.position - goal).sqrMagnitude < .0025f; if (there || stuck > 6 || Time.time - since > 150) { if (!there) nav.enabled = false; float a = Quaternion.Angle(transform.rotation, face); transform.rotation = Quaternion.RotateTowards(transform.rotation, face, 230 * Time.deltaTime); if (a < 12 || !there) End(); }
        }
        void End() { going = false; if (nav) nav.enabled = false; turning = .5f; slideFrom = transform.position; transform.position = goal; slide = slideFrom - goal; if (slide.magnitude > .8f) slide = Vector3.zero; if (slot < 0) transform.rotation = face; var d = done; done = null; d?.Invoke(); }
        Vector3 slide, slideFrom;      // the last centimetres on to the exact spot are eased, not jumped

        // ---------- what the body does ----------
        string pose = "stand", act = "idle", doing = ""; bool seated, carrying; float seat, next; Vector3 shift, shiftNow; struct Going { public int clip; public float t, w; } readonly Going[] mix = new Going[4]; int mixes; int current = -1; float fade = .35f, talkW, walkW, phase; Prop prop;
        public override void Pose(string p, string a)
        {
            pose = p ?? "stand"; act = a ?? ""; bool was = seated; seated = pose == "sit" || pose == "lie" || pose == "stool" || pose == "drive" || (pose == "play" || act == "play") && who.role == Role.Drums; shift = Vector3.zero; carrying = act == "load" || act == "loadin" || act == "loadout" || act == "carry"; var c = doing = Moves.For(pose, act, who, rng.Next(1000)); Play(c, was != seated ? .7f : .4f); next = Time.time + R(9, 24);
            if (pose == "lie") { shift = new Vector3(0, 0, .70f * (legs > 0 ? legs / .85f : 1)); } else if (seated) Sit(c); prop = prop ?? new Prop(this); prop.For(c);
        }
        // finds the real surface under the spot, so nobody floats above a sofa or sinks into a stool
        void Sit(string clip)
        {
            float want = pose == "stool" ? .72f : clip == "drums" ? .50f : .455f; seat = want; var o = transform.position + Vector3.up * 1.15f; int m = 1 << Layer.Prop | 1 << Layer.Ground | 1; if (Physics.Raycast(o, Vector3.down, out var h, 1.1f, m, QueryTriggerInteraction.Ignore)) { float y = h.point.y - transform.position.y; bool high = pose == "stool"; if (y > .25f && y < (high ? .84f : .58f)) seat = y; else { string n = h.collider.name.ToLowerInvariant(); if (!high && (n.Contains("sofa") || n.Contains("arm") || n.Contains("couch"))) seat = .42f; } } sitting = true;      /* the box of a chair ends at the top of its back: higher than a seat can be, it is not the seat */
        }
        bool sitting;
        void Play(string clip, float seconds)
        {
            int c = Motions.Id(clip); if (c == current) return; if (mixes == mix.Length) { for (int i = 1; i < mixes; i++) mix[i - 1] = mix[i]; mixes--; } mix[mixes++] = new Going { clip = c, t = Motions.clips[c].loop == 1 ? R(0, Motions.clips[c].Length) : 0, w = current < 0 ? 1 : 0 }; current = c; fade = Mathf.Max(seconds, .05f);
        }

        public bool Prepare(float dt, ref Pose p, NativeArray<Lay> lay)
        {
            if (!sewn) return false; var s = puppet.shape; var pos = transform.position; var move = pos - last; move.y = 0; last = pos; float v = dt > 0 ? move.magnitude / dt : 0; if (v > 6) v = 0; pace = Mathf.Lerp(pace, going || who.isPlayer ? v : 0, 1 - Mathf.Exp(-10 * dt)); bool legsFree = !seated;
            if (!going && !seated && pose == "stand" && Time.time > next) { next = Time.time + R(9, 24); doing = Moves.For(pose, act, who, rng.Next(1000)); Play(doing, .8f); prop?.For(doing); }
            int n = 0; for (int i = 0; i < mixes; i++) { mix[i].t += dt; mix[i].w = i == mixes - 1 || i == 0 ? Mathf.MoveTowards(mix[i].w, 1, dt / fade) : mix[i].w; } if (mixes > 1 && mix[mixes - 1].w >= 1) { mix[0] = mix[mixes - 1]; mixes = 1; }
            for (int i = 0; i < mixes; i++) lay[n++] = new Lay { clip = mix[i].clip, time = mix[i].t, weight = Mathf.SmoothStep(0, 1, mix[i].w), mask = Mask.All };
            float wantWalk = legsFree && pace > .12f ? Mathf.Clamp01(pace / .55f) : 0; walkW = Mathf.MoveTowards(walkW, wantWalk, dt * 4.5f); if (walkW > .001f) { int c = Motions.Id(pace > 2.1f ? "jog" : carrying ? "walk" : gait); var k = Motions.clips[c]; phase += dt * Mathf.Clamp(pace / Mathf.Max(k.speed * legs, .3f), .45f, 1.7f); lay[n++] = new Lay { clip = c, time = phase, weight = Mathf.SmoothStep(0, 1, walkW), mask = carrying ? Mask.Legs : Mask.All }; }
            bool gesture = life.Speaking && !carrying && (pose == "stand" || pose == "sit"); talkW = Mathf.MoveTowards(talkW, gesture ? .85f : 0, dt * 2.2f); if (talkW > .001f) lay[n++] = new Lay { clip = Motions.Id(seated ? "sittalk" : "talk"), time = Time.time + who.look.seed % 10, weight = Mathf.SmoothStep(0, 1, talkW) * (1 - walkW * .6f), mask = Mask.Arms };
            p.layers = n; p.legs = s.legs; p.sole = s.sole; p.hipOff = -s.offset[Rig.ThighL].y; p.dt = dt; p.time = Time.time; p.seed = (uint)Mathf.Abs(who.look.seed); p.breath = pose == "lie" ? 1.5f : 1 + who.body.rush; p.turn = transform.rotation; p.turnL = p.turnR = quaternion.identity;
            var goalShift = shift; if (sitting && seated) { var clip = Motions.clips[current]; goalShift.y = seat + .092f - (Motions.hips[clip.start].y * s.legs + s.sole + p.hipOff); } else sitting = false; shiftNow = Vector3.Lerp(shiftNow, goalShift, 1 - Mathf.Exp(-6 * dt)); slide = Vector3.Lerp(slide, Vector3.zero, 1 - Mathf.Exp(-5 * dt)); var back = who.isPlayer && !shown && !seated ? Vector3.back * .10f : Vector3.zero;
            asideTill -= dt; aside = Vector3.Lerp(aside, asideTill > 0 ? asideTo : Vector3.zero, 1 - Mathf.Exp(-(asideTill > 0 ? 9 : 2.5f) * dt)); p.shift = shiftNow + Quaternion.Inverse(transform.rotation) * (slide + aside) + back; p.root = pos; bool planted = legsFree; p.lockFeet = planted ? 1 : 0; p.duck = Duck(dt);
            // how they carry the day
            float low = Mathf.Clamp01(1 - who.mood) * .6f + who[Need.Sleep] * .5f + (1 - who.body.back) * .5f; if (pose == "stand" || walkW > .1f) { p.spine = new float3(low * 9 - who.traits.nerve * 2, 0, 0); p.neck = new float3(low * 9, 0, 0); p.sag = low * 5; }
            life.Aim(this, dt, ref p); prop?.Hands(ref p, transform, talkW); return true;
        }
        float duck; int look; float Duck(float dt)
        {   // tall people on a bus know this move
            if (seated || slot < 0) return 0; if (((Time.frameCount + slot) & 7) == 0) { var o = transform.position + Vector3.up * 1.2f; want = Physics.Raycast(o, Vector3.up, out var h, height - 1.2f + .06f, 1 << Layer.Prop | 1 << Layer.Ground | 1, QueryTriggerInteraction.Ignore) ? Mathf.Clamp(height + .04f - (h.point.y - transform.position.y), 0, .35f) : 0; } duck = Mathf.MoveTowards(duck, want, dt * .6f); return duck;
        }
        float want;
        public void After(float dt) { life.Tick(this, dt); prop?.Tick(dt); }

        // ---------- faces ----------
        public override void Look(Transform at) => life.at = at;
        public override void Speak(float seconds, AudioSource voice) => life.Speak(seconds, voice);
        public override void Feel(string f) => life.Feel(f);
        // Show hands over a real instrument: it hangs from the chest and the hands find these two places on it.
        public void Hold(Transform instrument, Transform left, Transform right) { prop = prop ?? new Prop(this); prop.Hold(instrument, left, right); }
        public string State => (sewn ? "" : "NOT SEWN ") + (slot < 0 ? "no slot " : "") + who.id + " " + who.place + " " + pose + ":" + act + " " + doing + (going ? " walking" : "") + " y" + transform.position.y.ToString("0.0") + (seated ? " seat " + seat.ToString("0.00") : "");
        public bool Moving => pace > .1f; public Look Looks => who.look;
    }
}
