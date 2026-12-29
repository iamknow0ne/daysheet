using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // Everything above the collar that shows somebody is home: blinks, darting eyes, breath, a mouth that follows a voice, a mood.
    public class Face
    {
        static readonly Dictionary<string, (string, float)[]> Moods = new Dictionary<string, (string, float)[]>
        {
            ["neutral"] = new (string, float)[0], ["smile"] = new[] { ("smile", .52f), ("squint", .28f), ("browIn", .08f) }, ["laugh"] = new[] { ("smile", .85f), ("open", .34f), ("squint", .60f), ("noseUp", .18f), ("browUp", .15f) }, ["tired"] = new[] { ("blinkL", .30f), ("blinkR", .33f), ("frown", .14f), ("browIn", .16f) },
            ["annoyed"] = new[] { ("browDown", .55f), ("press", .38f), ("squint", .28f), ("flare", .15f) }, ["sad"] = new[] { ("browIn", .65f), ("frown", .42f), ("blinkL", .16f), ("blinkR", .16f) }, ["focus"] = new[] { ("browDown", .30f), ("squint", .30f), ("press", .16f) }, ["surprised"] = new[] { ("browUp", .70f), ("wide", .60f), ("open", .20f) }
        };
        static int open = -1, funnel, pucker, stretch, press, bl, br, wide, raise; Puppet p; Person who; float[] want, now, sent; float blink, nextBlink, until, start, jump, next, level, syll; Vector2 dart, eye; AudioSource voice; static readonly float[] wave = new float[128]; string mood = "neutral"; float moodUntil; public Transform at; Vector3 wander; float wanderNext; int near;
        public bool Speaking => Time.time < until;
        static int I(string n) => System.Array.FindIndex(Maker.Faces, f => f.n == n);

        public void Begin(Puppet q, Person w)
        { p = q; who = w; int n = Maker.Faces.Length; want = new float[n]; now = new float[n]; sent = new float[n]; if (open < 0) { funnel = I("funnel"); pucker = I("pucker"); stretch = I("stretch"); press = I("press"); bl = I("blinkL"); br = I("blinkR"); wide = I("wide"); raise = I("raise"); open = I("open"); } nextBlink = Time.time + Random.value * 4; Feel("neutral"); }
        float glance; public void Glance(float s) => glance = Time.time + s;
        public void Speak(float s, AudioSource v) { until = Time.time + s; start = Time.time; voice = v; }
        public void Feel(string f) { mood = f != null && Moods.ContainsKey(f) ? f : "neutral"; moodUntil = Time.time + 7; Fill(); }
        void Fill() { if (want == null) return; System.Array.Clear(want, 0, want.Length); foreach (var (n, v) in Moods[mood]) want[I(n)] += v; float tired = who[Need.Sleep]; float lids = .07f + tired * .22f + who.look.seed % 5 * .012f; if (mood != "surprised") { want[bl] = Mathf.Max(want[bl], lids); want[br] = Mathf.Max(want[br], lids + .01f); } want[I("smile")] += Mathf.Max(0, who.mood - .6f) * .25f; want[I("frown")] += Mathf.Max(0, .4f - who.mood) * .4f; }

        // the head turns towards what matters; called before the body is posed
        public void Aim(Human h, float dt, ref Pose pose)
        {
            var at = this.at ? this.at : Time.time < glance && Human.me && Human.me != h ? Human.me.head : null; Vector3 to; float w; if (at) { to = at.position; w = .85f; } else { if (Time.time > wanderNext) { wanderNext = Time.time + Random.Range(2.5f, 8f); wander = new Vector3(Random.Range(-.9f, .9f), Random.Range(-.35f, .10f), 1.4f); } to = h.transform.TransformPoint(wander + Vector3.up * 1.6f); w = h.Moving ? .25f : .35f; }
            string c = Moves.last; var d = to - p.bone[Rig.Head].position; var l = Quaternion.Inverse(h.transform.rotation) * d; if (at && l.z < -.25f * l.magnitude) w = .3f; if (!at && Busy(h)) w = 0; lookW = Mathf.MoveTowards(lookW, w, dt * 1.8f); aim = Vector3.Slerp(aim, l.normalized, 1 - Mathf.Exp(-5.5f * dt)); pose.look = aim; pose.lookW = lookW; target = to; sees = at || !Busy(h);
        }
        static bool Busy(Human h) => h.who.pose == "lie" || h.who.pose == "play" || h.who.act == "scroll" || h.who.act == "sleep"; float lookW; Vector3 aim = Vector3.forward, target; bool sees;

        public void Tick(Human h, float dt)
        {
            var cam = Camera.main; float far = cam ? (cam.transform.position - p.bone[Rig.Head].position).sqrMagnitude : 0; near++; p.Detail(far < 6.5f ? 0 : far < 30 ? 1 : far < 160 ? 2 : 3); if (far > 400 && (near & 15) != 0) return; if (far > 60 && (near & 1) != 0) return; if (far > 60) dt *= 2;
            // eyes: fast jumps, then still. They lead, the head follows.
            var head = p.bone[Rig.Head]; var d = sees ? head.InverseTransformDirection(target - p.bone[Rig.EyeL].position) : new Vector3(0, -.45f, 1); var g = new Vector2(Mathf.Clamp(Mathf.Atan2(d.x, Mathf.Max(d.z, .01f)) * Mathf.Rad2Deg, -26, 26), Mathf.Clamp(-Mathf.Atan2(d.y, new Vector2(d.x, d.z).magnitude) * Mathf.Rad2Deg, -18, 22));
            if (Time.time > jump) { jump = Time.time + (at ? Random.Range(.5f, 2.2f) : Random.Range(.3f, 1.6f)); dart = at ? new Vector2(Random.Range(-2.6f, 2.6f), Random.Range(-1.2f, 2.4f)) : new Vector2(Random.Range(-7f, 7f), Random.Range(-3f, 4f)); } eye = Vector2.MoveTowards(eye, g + dart, 420 * dt); float cross = at ? Mathf.Clamp(1.75f / Mathf.Max(d.magnitude, .4f), 0, 4) : .5f;
            p.eyeL.localRotation = Quaternion.Euler(eye.y, eye.x + cross, 0); p.eyeR.localRotation = Quaternion.Euler(eye.y, eye.x - cross, 0);
            // blinks: every few seconds, more when tired, and often together with a glance
            bool asleep = h.who.act == "sleep" || h.who.act == "nap"; if (Time.time > nextBlink) { blink = 1; nextBlink = Time.time + Random.Range(1.6f, 6.5f) * (1 - who[Need.Sleep] * .5f); } blink = Mathf.MoveTowards(blink, 0, dt * 6.2f); float lid = blink > .62f ? Mathf.InverseLerp(1, .62f, blink) : blink / .62f; lid = Mathf.Clamp01(lid * 1.15f); if (blink <= 0) lid = 0; if (asleep) lid = 1;
            if (mood != "neutral" && Time.time > moodUntil) { mood = "neutral"; Fill(); }
            for (int i = 0; i < now.Length; i++) now[i] = Mathf.Lerp(now[i], want[i], 1 - Mathf.Exp(-7 * dt)); float mouth = Mouth(dt), look = Mathf.Clamp01(eye.y / 30f) * .45f;
            for (int i = 0; i < now.Length; i++)
            {
                float v = now[i]; if (i == bl || i == br) v = Mathf.Max(v + look, lid); else if (i == wide) v = Mathf.Max(0, v - look); else if (i == open) v += mouth * .62f; else if (i == funnel) v += mouth * .35f * Mathf.PerlinNoise(syll, 3); else if (i == pucker) v += mouth * .55f * Mathf.Max(0, Mathf.PerlinNoise(syll, 9) - .45f) * 2; else if (i == stretch) v += mouth * .40f * Mathf.Max(0, Mathf.PerlinNoise(syll, 15) - .4f) * 2; else if (i == raise) v += mouth * .16f; else if (i == press && Speaking) v += Mathf.Clamp01(.12f - level) * 1.6f;
                v = Mathf.Clamp01(v); if (Mathf.Abs(v - sent[i]) > .004f) { sent[i] = v; p.face.SetBlendShapeWeight(i, v * 100); }
            }
        }
        float Mouth(float dt)
        {
            float t = 0; if (Speaking) { if (voice && voice.isPlaying) { voice.GetOutputData(wave, 0); float s = 0; for (int i = 0; i < wave.Length; i++) s += wave[i] * wave[i]; t = Mathf.Clamp01(Mathf.Sqrt(s / wave.Length) * 6.5f); } else { float x = Time.time - start; float word = Mathf.PerlinNoise(x * 1.7f, who.look.seed % 50) > .28f ? 1 : 0; t = word * Mathf.Pow(Mathf.Abs(Mathf.Sin(x * 13.2f + Mathf.PerlinNoise(x * 2, 1) * 7)), .8f) * (.45f + .65f * Mathf.PerlinNoise(x * 3.1f, 5)); if (until - Time.time < .12f) t = 0; } }
            level = Mathf.Lerp(level, t, 1 - Mathf.Exp(-(t > level ? 28 : 16) * dt)); syll += dt * 4.5f; return level;
        }
    }
}
