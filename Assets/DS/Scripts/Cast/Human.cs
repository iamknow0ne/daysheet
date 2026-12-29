using System;
using System.Threading.Tasks;
using DS.Sim;
using Unity.Collections;
using Unity.Mathematics;
using UnityEngine;
using Random = UnityEngine.Random;

namespace DS.Cast
{
    // A person in the world: walks, sits, works, looks, talks. Play tells it where and what; how is decided here.
    public partial class Human : Actor
    {
        public static Human me; public Puppet puppet; public int slot = -1; Task cutting; readonly Face life = new Face(); bool cut, sewn, shown = true; float height, legs;

        // ---------- birth ----------
        public static Actor New(Person p, Transform parent)
        {
            var g = new GameObject(p.Short); g.transform.SetParent(parent, false); g.layer = Layer.Actor; var h = g.AddComponent<Human>(); h.who = p; h.height = p.look.height; Maker.Preload(p.look); h.puppet = new Puppet(p.look, g.transform); h.head = h.puppet.bone[Rig.Head]; h.handL = h.puppet.bone[Rig.L + Rig.Hand]; h.handR = h.puppet.bone[Rig.R + Rig.Hand]; h.head.position = g.transform.position + Vector3.up * (h.height - .14f);
            if (!p.isPlayer) { var c = g.AddComponent<CapsuleCollider>(); c.radius = .23f; c.height = h.height; c.center = Vector3.up * h.height / 2; c.isTrigger = true; } else me = h; h.face = g.transform.rotation; h.mine = g.transform.position;
            var pup = h.puppet; if (!Res.browser) h.cutting = Task.Run(() => pup.Cut()); CastSystem.Wake(); CastSystem.sewing.Enqueue(h); h.rng = new System.Random(p.look.seed); h.Pose("stand", "idle"); return h;
        }
        System.Random rng; float R(float a, float b) => a + (b - a) * (float)rng.NextDouble();
        public bool TrySew()
        {
            if (!this) return true; if (Res.browser && !cut) { cut = true; puppet.Cut(); return false; }       // no threads in a browser: the arithmetic in one frame, the meshes in the next
            if (cutting != null && !cutting.IsCompleted) return false; if (cutting != null && cutting.IsFaulted) { Debug.LogError("cast: " + who?.id + " " + cutting.Exception?.InnerException); return true; }
            puppet.Sew(); sewn = true; legs = puppet.shape.legs; life.Begin(puppet, who); Show(shown); if (isActiveAndEnabled) OnEnable(); return true;
        }
        void OnEnable() { if (!all.Contains(this)) all.Add(this); if (sewn && slot < 0) { slot = CastSystem.Join(this); pace = 0; rise = transform.position.y; facing = transform.eulerAngles.y; } }
        void OnDisable() { CastSystem.Leave(this, slot); slot = -1; all.Remove(this); if (going) { going = false; var d = done; done = null; d?.Invoke(); } }
        void OnDestroy() => puppet?.Free();
        public override void Show(bool v)
        {   // in first person your own head goes, your body, arms and shadow stay
            shown = v; if (!sewn) return; bool own = who != null && who.isPlayer && !Jobs.apart; var s = v ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.ShadowsOnly;
            foreach (var r in new Renderer[] { puppet.face, puppet.hair }) if (r) { r.enabled = v || own; r.shadowCastingMode = s; } puppet.body.enabled = v || own; foreach (var e in new[] { puppet.eyeL, puppet.eyeR }) e.GetChild(0).gameObject.SetActive(v);
        }

        // ---------- what the body does ----------
        string pose = "stand", act = "idle", doing = ""; bool seated, carrying; float seat, next; Vector3 shift, shiftNow; struct Going { public int clip; public float t, w; } readonly Going[] mix = new Going[4]; int mixes; int current = -1; float fade = .35f, talkW, pace, slow = 4; Vector3 slide; Prop prop; string then; float thenAt;
        public override void Pose(string p, string a)
        {
            pose = p ?? "stand"; act = a ?? ""; bool was = seated; seated = pose == "sit" || pose == "lie" || pose == "stool" || pose == "drive" || (pose == "play" || act == "play") && who.role == Role.Drums; shift = Vector3.zero; carrying = act == "load" || act == "loadin" || act == "loadout" || act == "carry"; var c = doing = who.isPlayer && pose == "stand" && (act == "idle" || act == "walk" || act == "" || act == "hang") ? "idle" : Moves.For(pose, act, who, rng.Next(1000)); then = null; if (!was && pose == "sit" && slot >= 0 && gaitW > .5f && (transform.position - mine).sqrMagnitude < .3f && CastSystem.Close(transform.position, 24)) { Play("sitin", .25f); slow = 2.6f; then = c; thenAt = Time.time + Motions.clips[Motions.Id("sitin")].Length - .1f; } else Play(c, was != seated ? .7f : .4f); next = Time.time + R(9, 24); if (!going) face = transform.rotation;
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

        public bool Prepare(float dt, ref Pose p, ref Stride g, NativeArray<Lay> lay)
        {
            if (!sewn) return false; var s = puppet.shape; var pos = transform.position; bool legsFree = !seated; if (Mathf.Abs(rise - pos.y) > .5f) rise = pos.y; rise = legsFree ? Mathf.Lerp(rise, pos.y, 1 - Mathf.Exp(-13 * dt)) : pos.y;
            if (then != null && Time.time > thenAt) { Play(then, .4f); then = null; } if (!going && !seated && pose == "stand" && Time.time > next && !who.isPlayer) { next = Time.time + R(9, 24); doing = Moves.For(pose, act, who, rng.Next(1000)); Play(doing, .8f); prop?.For(doing); }
            int n = 0; for (int i = 0; i < mixes; i++) { mix[i].t += dt; mix[i].w = i == mixes - 1 || i == 0 ? Mathf.MoveTowards(mix[i].w, 1, dt / fade) : mix[i].w; } if (mixes > 1 && mix[mixes - 1].w >= 1) { mix[0] = mix[mixes - 1]; mixes = 1; }
            for (int i = 0; i < mixes; i++) lay[n++] = new Lay { clip = mix[i].clip, time = mix[i].t, weight = Mathf.SmoothStep(0, 1, mix[i].w), mask = Mask.All };
            // legs, hips and back come from the book of walks; what the hands are busy with is laid on top
            Legs(dt, ref p, ref g); bool busy = Natural(doing) && doing != "idle" && (carrying || Hand(doing) || !going && pace < .4f); armW = Mathf.MoveTowards(armW, busy ? 1 : 0, dt * 2.6f); if (gaitW > 0) { float gw = Mathf.SmoothStep(0, 1, gaitW), aw = Mathf.SmoothStep(0, 1, armW) * gw; lay[n++] = new Lay { clip = -1, weight = gw, mask = Mask.All }; if (aw > .001f) for (int i = 0; i < mixes; i++) lay[n++] = new Lay { clip = mix[i].clip, time = mix[i].t, weight = (i == 0 ? 1 : Mathf.SmoothStep(0, 1, mix[i].w)) * aw, mask = Mask.Arms }; }
            bool gesture = life.Speaking && !carrying && (pose == "stand" || pose == "sit"); talkW = Mathf.MoveTowards(talkW, gesture ? .85f : 0, dt * 2.2f); if (talkW > .001f) lay[n++] = new Lay { clip = Motions.Id(seated ? "sittalk" : "talk"), time = Time.time + who.look.seed % 10, weight = Mathf.SmoothStep(0, 1, talkW) * (1 - Mathf.Clamp01(pace) * .6f), mask = Mask.Arms };
            p.layers = n; p.legs = s.legs; p.sole = s.sole; p.hipOff = -s.offset[Rig.ThighL].y; p.dt = dt; p.time = Time.time; p.seed = (uint)Mathf.Abs(who.look.seed); p.breath = pose == "lie" ? 1.5f : 1 + who.body.rush; p.turn = transform.rotation; p.turnL = p.turnR = quaternion.identity; p.lift = rise - pos.y;
            var goalShift = shift; if (sitting && seated) { var clip = Motions.clips[current]; var down = Motions.hips[then != null ? clip.start + clip.frames - 1 : clip.start]; goalShift.y = seat + .092f - (down.y * s.legs + s.sole + p.hipOff); if (then != null) goalShift.z += (Motions.hips[Motions.clips[Motions.Id(then)].start].z - down.z) * s.legs; } else sitting = false; shiftNow = Vector3.Lerp(shiftNow, goalShift, 1 - Mathf.Exp(-(then != null ? 3.5f : 6) * dt)); slide = Vector3.Lerp(slide, Vector3.zero, 1 - Mathf.Exp(-slow * dt)); var back = who.isPlayer && !shown && !seated ? Vector3.back * .10f : Vector3.zero;
            aside = Vector3.Lerp(aside, !going && !seated && Time.time < asideTill && !(Natural(doing) && pose == "stand") ? asideTo * .8f : Vector3.zero, 1 - Mathf.Exp(-5 * dt)); p.shift = shiftNow + Quaternion.Inverse(transform.rotation) * (slide + aside) + back; p.root = pos; p.lockFeet = legsFree ? 1 : 0; p.duck = Duck(dt);
            // shoulders: turned out of somebody's way, or knocked
            Spring.To(ref twist, ref twistV, legsFree ? twistTo : 0, .16f, dt); for (float t = dt; t > 0; t -= .008f) { float h = Mathf.Min(t, .008f); joltV += (jolt * -190 - joltV * 14) * h; jolt += joltV * h; }
            // how they carry the day
            float low = Mathf.Clamp01(1 - who.mood) * .6f + who[Need.Sleep] * .5f + (1 - who.body.back) * .5f; if (gaitW > .5f && Style() == "sad") low *= .3f; if (pose == "stand" || gaitW > .1f) { p.spine = new float3(low * 7 - who.traits.nerve * 2, 0, 0); p.neck = new float3(low * 6, 0, 0); p.sag = low * 5; } p.spine += new float3(jolt.x, twist + jolt.y, jolt.z); p.neck.y -= twist * .55f; p.neck.x += Mathf.Max(0, -jolt.x) * .5f;
            life.Aim(this, dt, ref p); prop?.Hands(ref p, transform, talkW); return true;
        }
        float duck; int look; float Duck(float dt)
        {   // tall people on a bus know this move
            if (seated || slot < 0) return 0; if (((Time.frameCount + slot) & 7) == 0) { var o = transform.position + Vector3.up * 1.2f; roof = Physics.Raycast(o, Vector3.up, out var h, height - 1.2f + .06f, 1 << Layer.Prop | 1 << Layer.Ground | 1, QueryTriggerInteraction.Ignore) ? Mathf.Clamp(height + .04f - (h.point.y - transform.position.y), 0, .35f) : 0; } duck = Mathf.MoveTowards(duck, roof, dt * .6f); return duck;
        }
        float roof;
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
