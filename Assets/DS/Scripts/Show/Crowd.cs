using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // The people who paid. They queue, come down the stairs, fill the front first, talk through the support, and turn into one animal when the lights go.
    public class Crowd : MonoBehaviour
    {
        public static Crowd It; public static float energy, cheer, mood = .6f; public static int most = 400; public static float Inside { get; private set; }     // energy: how much they move; mood: how good tonight is; Inside: 0 empty to 1 full
        static float wish = -1; public static void Fill(float share) => wish = share;                        // jobs and tests may decide how full it is
        public static void Cheer(float v) => cheer = Mathf.Clamp01(Mathf.Max(cheer, v));
        class Fan { public Transform t; public Animator a; public MeshRenderer r; public Vector3 home, at; public float wild, phase, tall, when; public bool pit, here; public float face; public string mesh; }
        readonly List<Fan> fans = new List<Fan>(), queue = new List<Fan>(); Transform room, line; float ring, ringTo, spin; readonly Vector3 mid = Site.Out(new Vector3(1, -4.4f, 29.6f)); Vector3 door = new Vector3(.5f, 0, 20.5f); int made; System.Random r = new System.Random(11); static Mesh cap, ball; static Material[] coat;

        void Awake() { It = this; room = new GameObject("Crowd").transform; room.SetParent(transform); line = new GameObject("Queue").transform; line.SetParent(transform); Places(); Gig.Part += Turn; Gig.SongOver += Clap; }
        void OnDestroy() { Gig.Part -= Turn; Gig.SongOver -= Clap; if (It == this) { It = null; energy = cheer = Inside = 0; wish = -1; } }
        float R(float a = 0, float b = 1) => a + (float)r.NextDouble() * (b - a);

        // Everybody's favourite spot: the pit first, close to the stage, then the steps.
        void Places()
        {
            var s = Site.Now; if (s != null && (s.crowd != null && s.crowd.Length > 0 || !s.show)) { if (s.show) Fill(s); if (s.queue != null) for (int i = 0; i < s.queue.Length; i++) queue.Add(new Fan { home = s.queue[i] + new Vector3(R(-.1f, .1f), 0, R(-.15f, .15f)), wild = R(), phase = R(), face = R(-60, 60) + Along(s.queue, i) }); return; }
            var l = new List<(Vector3 p, bool pit, float want)>(); for (int k = 0; k < 7000; k++) { var p = new Vector3(R(-4f, 6f), 0, R(24f, 33.05f)); if (new Vector2(p.x - 1, p.z - 29).magnitude > 5.0f) continue; bool near = false; float gap = p.z > 31 ? .43f : .47f; foreach (var o in l) if ((o.p - p).sqrMagnitude < gap * gap) { near = true; break; } if (!near) l.Add((p, true, (33.4f - p.z) * .32f + Mathf.Abs(p.x - 1) * .10f + R(0, 1.1f))); }      // people, not a grid: as close as shoulders allow and no closer
            foreach (var (rad, n) in new[] { (5.75f, 26), (6.75f, 30), (7.85f, 34), (9.2f, 38) }) for (int i = 0; i < n; i++) { float a = Mathf.Lerp(-200, 20, (i + R(.2f, .8f)) / n) * Mathf.Deg2Rad; var p = new Vector3(1 + Mathf.Cos(a) * rad, 0, 29 + Mathf.Sin(a) * rad); if (p.z > 32.6f || (Mathf.Abs(p.x - .6f) < 2 && p.z < 22.8f) || (p.x > 5 && rad > 8)) continue; l.Add((p, false, 1.6f + (rad - 5) * .28f + R(0, 1.6f))); }
            l.Sort((a, b) => a.want.CompareTo(b.want)); foreach (var q in l) { if (fans.Count >= most) break; float y = Floor(q.p.x, q.p.z); fans.Add(new Fan { home = new Vector3(q.p.x, y, q.p.z), pit = q.pit, wild = Mathf.Pow(R(), q.pit ? .7f : 1.8f), phase = R(0, .12f), when = R(), face = R(-14, 14) }); }
            for (int i = 0; i < 34; i++) queue.Add(new Fan { home = new Vector3(4.2f + i * .48f + R(-.1f, .1f), 0, -1.15f + R(-.35f, .35f)), wild = R(), phase = R(), face = R(-60, 60) - 90 });
        }
        // Another house: boxes on the floor instead of a round pit. Where people like to stand is the same everywhere: near the stage, near the middle, not alone.
        void Fill(Site s)
        {
            door = s.crowdDoor; var l = new List<(Vector3 p, bool pit, float want)>(); foreach (var a in s.crowd)
            {
                float w = a.max.x - a.min.x, d = a.max.z - a.min.z; int tries = Mathf.Min(9000, (int)(w * d * 60)); var own = new List<Vector3>(); for (int k = 0; k < tries && own.Count < most; k++) { var p = new Vector3(R(a.min.x, a.max.x), a.min.y, R(a.min.z, a.max.z)); var lp = Site.Local(p); float far = -lp.z, gap = (far < 3 ? .43f : .47f) * (a.pit ? 1 : 1.18f); bool near = false; foreach (var o in own) if ((o - p).sqrMagnitude < gap * gap) { near = true; break; } if (near) continue; own.Add(p); l.Add((p, a.pit, a.want + far * .30f + Mathf.Abs(lp.x) * .10f + R(0, 1.1f))); }
            }
            l.Sort((a, b) => a.want.CompareTo(b.want)); foreach (var q in l) { if (fans.Count >= most) break; float y = Physics.Raycast(q.p + Vector3.up * .8f, Vector3.down, out var h, 1.7f, 1 << Layer.Ground, QueryTriggerInteraction.Ignore) ? h.point.y : q.p.y; fans.Add(new Fan { home = new Vector3(q.p.x, y, q.p.z), pit = q.pit, wild = Mathf.Pow(R(), q.pit ? .7f : 1.8f), phase = R(0, .12f), when = R(), face = R(-14, 14) }); }
        }
        static float Along(Vector3[] q, int i) { var d = i > 0 ? q[i - 1] - q[i] : q.Length > 1 ? q[0] - q[1] : Vector3.forward; return Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg; }
        static float Floor(float x, float z) { float d = new Vector2(x - 1, z - 29).magnitude; float y = d < 5.35f ? -4.4f : d < 6.35f ? -4.05f : d < 7.35f ? -3.7f : d < 8.5f ? -3.35f : -3; return Physics.Raycast(new Vector3(x, y + .7f, z), Vector3.down, out var h, 1.6f, 1 << Layer.Ground, QueryTriggerInteraction.Ignore) ? h.point.y : y; }

        // How many are in at this hour. Doors at seven; most come for the second band; some have a train to catch.
        float Share()
        {
            if (wish >= 0) return wish; var w = Tour.world; if (w == null) return 0; float m = w.Minute, sold = w.show != null ? Mathf.Clamp01(w.show.sold / (float)Mathf.Max(1, fans.Count)) : .8f, d = w.sheet.Get("doors") != null ? w.sheet.Get("doors").Start : 0, s = 0, e = 0; if (w.sheet.Get("doors") == null || w.sheet.Get("set") == null) return 0; s = w.sheet.Get("set").Start; e = w.sheet.Get("set").End;
            if (m < d || m > e + 34) return 0; if (m > e) return sold * Mathf.Clamp01(1 - (m - e) / 26); return sold * Mathf.Clamp01(.06f + .42f * Mathf.InverseLerp(d, d + 45, m) + .30f * Mathf.InverseLerp(d + 45, d + 95, m) + .25f * Mathf.InverseLerp(d + 95, s, m));
        }
        void Turn(SongPart p) { if (Gig.phase != Phase.Set) { ringTo = 0; return; } if (p.kind == "silence" || p.kind == "pre") { ringTo = 1; if (p.kind == "silence") cheer = Mathf.Max(cheer, .3f); } else if (p.kind == "breakdown") { ringTo = 0; ring = Mathf.Max(ring, .8f); mosh = 1; } else { ringTo = 0; mosh = p.kind == "chorus" || p.kind == "riff" ? .35f : 0; } if (p.kind == "intro") Cheer(.7f * mood + .3f); if (p.kind == "chorus") Cheer(.35f); }
        void Clap() { Cheer(Gig.phase == Phase.Set ? .55f + .45f * mood : Gig.phase == Phase.Support ? .45f : .3f); }
        public static readonly HashSet<string> Skip = new HashSet<string> { "fan 1", "fan 11", "fan 7", "fan 4", "fan 9" };                                 // heads that do not hold up at this distance
        float mosh; bool cast; Transform eye; int was; public static bool hide;

        void Update()
        {
            float dt = Time.deltaTime; var g = Gig.It; bool song = Gig.Loud && g != null; int now = Tour.world != null ? Tour.world.t : 0; if (Mathf.Abs(now - was) > 8) Inside = Share(); was = now;          // the clock has jumped: so has the room
            Inside = Mathf.MoveTowards(Inside, Share(), dt * (Tour.speed > 2 ? .3f : wish >= 0 ? 1 : .02f)); float to = !song ? .04f : Gig.phase == Phase.Set ? g.energy * (.55f + .6f * mood) : Gig.phase == Phase.Support ? g.energy * .38f : Gig.phase == Phase.Opener ? g.energy * .25f : 0;
            energy = Mathf.MoveTowards(energy, to, dt * .6f); cheer = Mathf.MoveTowards(cheer, 0, dt * .16f); ring = Mathf.MoveTowards(ring, ringTo, dt * (ringTo > ring ? .22f : 1.6f)); mosh = Mathf.MoveTowards(mosh, 0, dt * .05f); spin += dt * ring * 40;
            var w = Sounds.Where; bool see = !hide && (w == Room.Hall || w == Room.Stage || w == Room.Stairs || (w == Room.None && Inside > 0)); if (room.gameObject.activeSelf != see) room.gameObject.SetActive(see); if (eye == null && Camera.main != null) eye = Camera.main.transform; if (see) Hall(dt, g, song); bool out_ = w == Room.Street || w == Room.Court || w == Room.Bus; if (line.gameObject.activeSelf != out_) line.gameObject.SetActive(out_); if (out_ && w == Room.Street || w == Room.Court) Street(dt);
        }

        void Hall(float dt, Gig g, bool song)
        {
            int n = Mathf.RoundToInt(Inside * fans.Count), born = 0; float t = Time.time, spb = song && g.song != null && g.part != null ? 60 / g.part.bpm : .6f, ph = song ? g.beat + g.beatPhase : t / spb; bool half = song && g.part != null && (g.part.kind == "breakdown" || g.part.bpm > 150); if (half) ph *= .5f; var stage = Site.At(0, 0, 1.5f);
            for (int i = 0; i < fans.Count; i++)
            {
                var f = fans[i]; bool on = i < n; if (on && f.t == null) { if (born++ > 7) continue; f.t = Body(100 + i, room, out f.a, out f.tall, f, fans); f.r = f.t.GetComponentInChildren<MeshRenderer>(); f.at = Inside > .5f && t < 3 ? f.home : new Vector3(door.x + R(-1.6f, 1.6f), f.home.y, door.z); if (wish >= 0) f.at = f.home; } if (f.t == null) continue; if (f.here != on) { f.here = on; f.t.gameObject.SetActive(on); if (on && wish < 0 && t > 5) f.at = new Vector3(door.x + R(-1.6f, 1.6f), f.home.y, door.z); } if (!on) continue;
                Vector3 to = f.home; var o = new Vector2(f.home.x - mid.x, f.home.z - mid.z); float d = o.magnitude; if (f.pit && ring > .02f && d < 2.7f) { var u = d > .1f ? o / d : new Vector2(1, 0); float out_ = Mathf.Lerp(d, 2.55f + d * .12f, ring); to.x = mid.x + u.x * out_; to.z = mid.z + u.y * out_; }
                float hop = 0, lean = 0, sway = 0; float e = energy * (.35f + .9f * f.wild), q = ph + f.phase; if (f.pit && mosh > .4f && d < 2.4f && e > .3f) { float a = spin * .03f + f.when * 6.28f + t * (1.2f + f.wild); to += new Vector3(Mathf.Cos(a) * 1.1f + Mathf.PerlinNoise(t * 1.7f, i) - .5f, 0, Mathf.Sin(a * 1.13f) * .9f + Mathf.PerlinNoise(i, t * 1.5f) - .5f) * mosh; }
                float s = Mathf.Abs(Mathf.Sin(q * Mathf.PI)); if (e > .62f) hop = s * (cast ? .07f : .17f) * Mathf.InverseLerp(.62f, 1.1f, e); else hop = 0; lean = song ? (1 - s) * (cast ? 5 : 13) * Mathf.Clamp01(e * 1.3f) : 0; if (cast) lean -= 6; sway = Mathf.Sin(t * .7f + i) * (1.2f + 2 * f.wild) + (cheer > .2f ? Mathf.Sin(t * 9 + i) * cheer * 2 : 0); if (cheer > .5f && f.wild > .4f) hop = Mathf.Max(hop, Mathf.Abs(Mathf.Sin(t * 5 + i)) * .10f * cheer);
                if (cast && f.r != null && (i + Time.frameCount) % 24 == 0 && eye != null) { float far = (eye.position - f.at).magnitude; f.r.forceMeshLod = (short)Mathf.Min(4, (far < 2 ? 0 : far < 4.5f ? 1 : far < 7.5f ? 2 : far < 11 ? 3 : 4) + (Application.isMobilePlatform ? 1 : 0)); }      // sixty thousand triangles are for faces at arm's length
                if (eye != null) { var gap = new Vector3(f.at.x - eye.position.x, 0, f.at.z - eye.position.z); float g2 = gap.magnitude; bool level_ = Mathf.Abs(eye.position.y - f.at.y - 1.6f) < .9f; if (level_ && g2 < .62f) to = f.at + (g2 > .02f ? gap / g2 : Vector3.right) * (.64f - g2); if (f.r != null) f.r.enabled = !(level_ && g2 < .36f); }      // nobody stands inside your eyes
                float sp = (to - f.at).magnitude; f.at = Vector3.MoveTowards(f.at, to, dt * (mosh > .3f ? 2.6f : sp > 3 ? 1.35f : 1.1f)); f.at.y = Mathf.Lerp(f.at.y, to.y, dt * 5); var look = sp > .6f && mosh < .1f ? to - f.at : stage - f.at; look.y = 0; var face = Quaternion.LookRotation(look) * Quaternion.Euler(0, song ? f.face * .5f : f.face * 4 * (f.wild - .3f), 0); f.t.SetPositionAndRotation(f.at + Vector3.up * hop, Quaternion.Slerp(f.t.rotation, face * Quaternion.Euler(lean, 0, sway), dt * 9)); if (f.a != null) { f.a.SetFloat(En, e); f.a.SetFloat(Ch, cheer); }
            }
        }
        static readonly int En = Animator.StringToHash("Energy"), Ch = Animator.StringToHash("Cheer");

        // Along the front of the building, from late afternoon, in the cold.
        void Street(float dt)
        {
            var w = Tour.world; int m = w != null ? w.Minute : 0; float k = Mathf.InverseLerp(M.At("18:12"), M.At("18:52"), m) * (m > M.At("19:00") ? Mathf.Clamp01(1 - (m - M.At("19:00")) / 35f) : 1); int n = Mathf.RoundToInt(k * queue.Count);
            for (int i = 0; i < queue.Count; i++) { var f = queue[i]; bool on = i < n; if (on && f.t == null) { f.t = Body(700 + i, line, out f.a, out f.tall, f, queue); f.t.SetPositionAndRotation(f.home, Quaternion.Euler(0, f.face, 0)); } if (f.t != null && f.t.gameObject.activeSelf != on) f.t.gameObject.SetActive(on); if (on) f.t.rotation = Quaternion.Euler(0, f.face + Mathf.Sin(Time.time * .3f + i) * 12, Mathf.Sin(Time.time * .8f + i) * 1.5f); }
        }

        // A person from Cast, or a plain dark figure until Cast has delivered.
        Transform Body(int seed, Transform under, out Animator a, out float tall, Fan me, List<Fan> all)
        {
            // Nobody stands next to their own twin: a face that is already within two steps is not taken again.
            bool Twin(string n) { foreach (var o_ in all) if (o_ != me && o_.mesh == n && (o_.home - me.home).sqrMagnitude < 3.4f) return true; return false; }
            tall = 1.58f + (float)new System.Random(seed).NextDouble() * .34f; GameObject o = null; if (Make.Fan != null) { cast = true; for (int go = 0; go < 14; go++) { o = Make.Fan(seed + go * 1013, under); var fm = o != null ? o.GetComponentInChildren<MeshFilter>() : null; if (fm == null || fm.sharedMesh == null || !Skip.Contains(fm.sharedMesh.name) && (go > 6 || !Twin(fm.sharedMesh.name))) { if (fm != null && fm.sharedMesh != null) me.mesh = fm.sharedMesh.name; break; } Destroy(o); } if (o != null) foreach (var mf in o.GetComponentsInChildren<MeshFilter>(true)) if (mf.sharedMesh != null) { var lod = Res.Load<Mesh>("Show/Crowd/" + mf.sharedMesh.name); if (lod != null && lod.vertexCount == mf.sharedMesh.vertexCount) mf.sharedMesh = lod; } if (o != null) foreach (var q in o.GetComponentsInChildren<MeshRenderer>(true)) { q.renderingLayerMask = under == room ? 1u << 7 : 1u; if (under == room) q.motionVectorGenerationMode = MotionVectorGenerationMode.Camera; if (under == room) q.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off; } } if (o != null) { a = o.GetComponentInChildren<Animator>(); if (a != null && a.runtimeAnimatorController == null) a = null; return o.transform; } a = null;
            if (cap == null) { var p = GameObject.CreatePrimitive(PrimitiveType.Capsule); cap = p.GetComponent<MeshFilter>().sharedMesh; var q = GameObject.CreatePrimitive(PrimitiveType.Sphere); ball = q.GetComponent<MeshFilter>().sharedMesh; var sh = p.GetComponent<MeshRenderer>().sharedMaterial; coat = new Material[7]; Color[] C = { new Color(.02f, .02f, .02f), new Color(.03f, .03f, .035f), new Color(.05f, .02f, .02f), new Color(.02f, .03f, .06f), new Color(.45f, .30f, .22f), new Color(.24f, .14f, .09f), new Color(.62f, .45f, .35f) }; for (int i = 0; i < 7; i++) { coat[i] = new Material(sh); coat[i].SetColor("_BaseColor", C[i]); coat[i].SetFloat("_Smoothness", .2f); coat[i].enableInstancing = true; } Destroy(p); Destroy(q); }
            o = new GameObject("fan" + seed); o.transform.SetParent(under, false); void Bit(Mesh m, Vector3 p, Vector3 s, Material k) { var g = new GameObject("b", typeof(MeshFilter), typeof(MeshRenderer)); g.transform.SetParent(o.transform, false); g.transform.localPosition = p; g.transform.localScale = s; g.GetComponent<MeshFilter>().sharedMesh = m; g.GetComponent<MeshRenderer>().sharedMaterial = k; }
            Bit(cap, new Vector3(0, tall * .43f, 0), new Vector3(.40f, tall * .42f, .26f), coat[seed % 4]); Bit(ball, new Vector3(0, tall * .92f, .01f), new Vector3(.17f, .23f, .20f), coat[4 + seed % 3]); return o.transform;
        }
    }
}
