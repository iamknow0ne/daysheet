using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // Small things people hold: phone, cup, can, cigarette, microphone, sticks, and a plain guitar or bass until Show hands over a real one.
    public class Prop
    {
        readonly Human h; string now = ""; readonly Dictionary<string, GameObject> made = new Dictionary<string, GameObject>(); GameObject cur; Transform inst, left, right; static Material dark, metal, paper, wood, glow; float strum;
        public Prop(Human h) { this.h = h; }
        public void Hold(Transform i, Transform l, Transform r) { inst = i; left = l; right = r; if (i) { i.SetParent(h.puppet.bone[Rig.Upper], false); Hang(i); foreach (var kv in made) if (kv.Key == "guitar" || kv.Key == "bass") kv.Value.SetActive(false); } }
        static void Hang(Transform i) { i.localPosition = new Vector3(.03f, -.36f, .17f); i.localRotation = Quaternion.Euler(8, 0, 0); }

        string clip = ""; float board = -1, edge, hungry, looked;       // board: height of the table in front, above the floor
        public void For(string clip)
        {
            if (clip != this.clip) { this.clip = clip; looked = 0; hungry = Random.value * 7; }
            string k = clip == "phone" || clip == "sitphone" || clip == "lieph" || clip == "call" || clip == "film" ? "phone" : clip == "hold" || clip == "drink" ? h.who.act == "coffee" ? "cup" : "can" : clip == "smoke" ? "cigarette" : clip == "sing" || clip == "scream" ? "mic" : clip == "drums" ? "sticks" : clip == "siteat" ? "fork" : clip == "guitar" || clip == "bass" ? clip : "";
            if (k == now) return; now = k; if (cur) cur.SetActive(false); cur = null; if (k == "" || inst && (k == "guitar" || k == "bass")) { if (inst) inst.gameObject.SetActive(k != ""); return; } if (!made.TryGetValue(k, out cur) || !cur) made[k] = cur = (k == "guitar" || k == "bass" ? Real(k) : null) ?? Build(k); cur.SetActive(true); if (k == "sticks") Drums();
        }
        static Material M(Color c, float s, float m = 0, float e = 0) { var x = new Material(Res.Lit) { hideFlags = HideFlags.DontSave }; x.SetColor("_BaseColor", c); x.SetFloat("_Smoothness", s); x.SetFloat("_Metallic", m); if (e > 0) { x.SetColor("_EmissiveColor", new Color(.75f, .85f, 1) * e); } return x; }
        GameObject Build(string k)
        {
            if (!dark) { dark = M(new Color(.02f, .02f, .022f), .6f); metal = M(new Color(.30f, .30f, .31f), .45f, .3f); paper = M(new Color(.52f, .50f, .46f), .15f); wood = M(new Color(.32f, .17f, .07f), .45f); glow = M(new Color(.1f, .1f, .12f), .8f, 0, 60); }
            var g = new GameObject(k); g.layer = Layer.Actor; GameObject P(PrimitiveType t, Vector3 at, Vector3 s, Material m, Vector3 e = default) { var o = GameObject.CreatePrimitive(t); Object.Destroy(o.GetComponent<Collider>()); o.layer = Layer.Actor; o.transform.SetParent(g.transform, false); o.transform.localPosition = at; o.transform.localScale = s; o.transform.localEulerAngles = e; o.GetComponent<Renderer>().sharedMaterial = m; return o; }
            var hr = h.puppet.bone[Rig.R + Rig.Hand]; var hl = h.puppet.bone[Rig.L + Rig.Hand]; g.transform.SetParent(hr, false); Transform T() => g.transform;
            switch (k)
            {   // in the hand's own axes: x runs along the fingers, -y is the palm
                case "phone": T().localPosition = new Vector3(.085f, -.022f, .01f); P(PrimitiveType.Cube, Vector3.zero, new Vector3(.146f, .008f, .070f), dark); P(PrimitiveType.Cube, new Vector3(0, -.0043f, 0), new Vector3(.138f, .0006f, .064f), glow); break;
                case "can": T().localPosition = new Vector3(.075f, -.045f, .0f); P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.064f, .060f, .064f), metal, new Vector3(90, 0, 0)); P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.0646f, .048f, .0646f), dark, new Vector3(90, 0, 0)); break;
                case "cup": T().localPosition = new Vector3(.075f, -.045f, .0f); P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.074f, .048f, .074f), paper, new Vector3(90, 0, 0)); break;
                case "fork": T().localPosition = new Vector3(.105f, -.030f, .012f); P(PrimitiveType.Cube, new Vector3(-.01f, 0, 0), new Vector3(.150f, .0035f, .007f), metal); P(PrimitiveType.Cube, new Vector3(.085f, 0, 0), new Vector3(.045f, .0035f, .020f), metal); break;
                case "cigarette": T().localPosition = new Vector3(.135f, -.008f, .012f); P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.0075f, .034f, .0075f), paper, new Vector3(0, 0, 25)); break;
                case "mic": T().localPosition = new Vector3(.070f, -.034f, .02f); P(PrimitiveType.Cylinder, new Vector3(0, 0, -.03f), new Vector3(.034f, .085f, .034f), dark, new Vector3(90, 0, 0)); P(PrimitiveType.Sphere, new Vector3(0, 0, .078f), new Vector3(.052f, .052f, .058f), metal); break;
                case "sticks": T().SetParent(h.transform, false); first = P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.0145f, .20f, .0145f), wood).transform; second = P(PrimitiveType.Cylinder, Vector3.zero, new Vector3(.0145f, .20f, .0145f), wood).transform; break;
                case "guitar": case "bass":
                    g.transform.SetParent(h.puppet.bone[Rig.Upper], false); Hang(T()); float L = k == "bass" ? .80f : .62f; var tilt = new GameObject("tilt").transform; tilt.SetParent(T(), false); tilt.localEulerAngles = new Vector3(0, 0, -16); void Q(PrimitiveType t, Vector3 a, Vector3 s, Material m, Vector3 e = default) { var o = P(t, a, s, m, e); o.transform.SetParent(tilt, false); }
                    Q(PrimitiveType.Cylinder, new Vector3(.12f, -.015f, 0), new Vector3(.33f, .020f, .30f), dark, new Vector3(90, 0, 0)); Q(PrimitiveType.Cylinder, new Vector3(-.03f, .01f, 0), new Vector3(.25f, .020f, .24f), dark, new Vector3(90, 0, 0)); Q(PrimitiveType.Cube, new Vector3(-.10f - L / 2, .01f, .008f), new Vector3(L, .046f, .024f), wood); gl = null; Q(PrimitiveType.Cube, new Vector3(-.17f - L, .012f, .004f), new Vector3(.16f, .07f, .016f), dark); Q(PrimitiveType.Cube, new Vector3(.10f, .0f, .026f), new Vector3(.05f, .075f, .012f), metal); Q(PrimitiveType.Cube, new Vector3(.02f, .003f, .026f), new Vector3(.035f, .08f, .014f), paper);
                    var a1 = new GameObject("left").transform; a1.SetParent(tilt, false); a1.localPosition = new Vector3(-.10f - L * .62f, .0f, -.010f); var a2 = new GameObject("right").transform; a2.SetParent(tilt, false); a2.localPosition = new Vector3(.045f, .03f, .055f); gl = a1; gr = a2; break;
            }
            return g;
        }
        Transform gl, gr, first, second;

        // a real guitar from Show: neck along y, face along z, HandR at the bridge. It hangs from the chest, neck to the player's left and up.
        GameObject Real(string k)
        {
            string id = k == "bass" ? "Bass5" : h.who.role == Role.LeadGuitar ? "Guitar8" : "Guitar7"; var pre = Res.Load<GameObject>("Show/Gear/" + id); if (!pre) return null; var g = Object.Instantiate(pre, h.puppet.bone[Rig.Upper]); g.name = k; foreach (var c in g.GetComponentsInChildren<Collider>()) Object.Destroy(c); foreach (var t in g.GetComponentsInChildren<Transform>()) t.gameObject.layer = Layer.Actor;
            float s = h.puppet.shape != null ? h.puppet.shape.legs / .85f : 1, a = (k == "bass" ? 24 : 28) * Mathf.Deg2Rad; g.transform.localRotation = Quaternion.LookRotation(new Vector3(0, .10f, 1).normalized, new Vector3(-Mathf.Cos(a), Mathf.Sin(a), 0)); g.transform.localPosition = new Vector3(.085f, k == "bass" ? -.43f : -.40f, .165f) * s; gl = Find(g.transform, "HandL"); gr = Find(g.transform, "HandR"); return g;
        }
        static Transform Find(Transform t, string n) { if (t.name == n) return t; foreach (Transform c in t) { var d = Find(c, n); if (d) return d; } return null; }

        // the kit on this stage: what there is to hit, and with which hand on which half beat
        Transform snare, hat, ride, crash, tom; static readonly string[] Kit = { "Hit_snare", "Hit_hat", "Hit_ride", "Hit_crash1", "Hit_t1" };
        void Drums() { var k = GameObject.Find("DrumKit"); if (!k) { snare = null; return; } snare = Find(k.transform, Kit[0]); hat = Find(k.transform, Kit[1]); ride = Find(k.transform, Kit[2]); crash = Find(k.transform, Kit[3]); tom = Find(k.transform, Kit[4]); if (snare && (snare.position - h.transform.position).sqrMagnitude > 2.5f) snare = null; }

        // instruments steer the hands: left on the neck, right over the strings, sticks on the skins
        public void Hands(ref Pose p, Transform root, float talk = 0)
        {
            if (clip == "siteat" || clip == "sit" || clip == "sitback") { Table(ref p, root, talk); Keep(p); return; }
            if (w > .01f && now != "guitar" && now != "bass" && now != "drums") { w = Mathf.MoveTowards(w, 0, Time.deltaTime * 3); p.gripL = p.gripR = w; p.handL = keepL; p.handR = keepR; p.turnL = keepTL; p.turnR = keepTR; p.curlL = p.curlR = .25f; return; }      // hands leave the table, they do not vanish from it
            bool g = now == "guitar" || now == "bass", d = now == "drums" && snare; w = Mathf.MoveTowards(w, g || d ? 1 : 0, Time.deltaTime * 2.5f); if (w < .01f || !(g || d)) return; float beat = Crowd.phase; var inv = Quaternion.Inverse(root.rotation); var o = root.position; Vector3 In(Vector3 q) => inv * (q - o); p.gripL = p.gripR = w;
            if (d)
            {
                int bar = (int)(beat / 4) % 8; bool open = bar >= 4; var rt = beat % 32 < .5f && crash ? crash : open && ride ? ride : hat ? hat : snare; float r = Stroke(beat * 2), l = Stroke((beat - 1) / 2); bool fill = beat % 16 > 14.5f && tom; if (fill) { rt = tom; l = Stroke(beat * 2 + .5f); } tipR = Vector3.Lerp(tipR, rt.position, 1 - Mathf.Exp(-14 * Time.deltaTime)); tipL = snare.position; upR = r; upL = l;
                Stick(1, In(tipR), r, out p.handR, out p.turnR); Stick(-1, In(tipL), l, out p.handL, out p.turnL); p.curlL = p.curlR = .72f; return;
            }
            var L = inst ? left : gl; var R = inst ? right : gr; if (!L || !R) return; var neck = inv * (L.position - R.position).normalized; var face = inv * (inst ? inst.forward : cur.transform.forward); if (cur && cur.name != "guitar" && cur.name != "bass") face = Vector3.forward; var up = Vector3.ProjectOnPlane(Vector3.up, neck).normalized; strum = Mathf.Sin(beat * Mathf.PI * (now == "bass" ? 2 : 4)); float quiet = h.who.act == "play" || Crowd.energy > .05f ? 1 : .35f, slideN = (Mathf.PerlinNoise(Mathf.Floor(beat / 2) * .37f, h.who.look.seed % 30) - .55f) * .26f; slid = Mathf.Lerp(slid, slideN, 1 - Mathf.Exp(-9 * Time.deltaTime));
            // the palm lies under the neck, the fingers come round to the strings; the other wrist floats over the bridge
            p.handL = In(L.position) + neck * slid - up * .060f + face * .012f; p.turnL = Grip(-1, (up * .86f + neck * .25f + face * .25f).normalized, -face); p.handR = In(R.position) - neck * .070f + up * (.050f + .030f * strum * quiet) + face * .040f; p.turnR = Grip(1, (neck * .80f - up * .52f - face * .12f).normalized, -face); p.curlL = .46f + .10f * Mathf.PerlinNoise(Time.time * 6, 1); p.curlR = .42f;
        }
        // At a table the hands lie on it, and food goes from the plate to the mouth. Without a table they lie on the knees.
        void Table(ref Pose p, Transform root, float talk)
        {
            if (Time.time > looked)
            {
                looked = Time.time + 2.5f + Random.value; board = -1; int m = 1 << Layer.Prop | 1 << Layer.Ground | 1; for (float z = .20f; z < .56f && board < 0; z += .06f) if (Physics.Raycast(root.position + root.forward * z + Vector3.up * 1.25f, Vector3.down, out var at, .75f, m, QueryTriggerInteraction.Ignore)) { float y = at.point.y - root.position.y; if (y > .60f && y < 1.0f) { board = y; edge = z; } }
            }
            bool eats = clip == "siteat"; float want = board > 0 ? 1 - talk * .75f : eats ? 1 - talk * .75f : 0; w = Mathf.MoveTowards(w, want, Time.deltaTime * 1.8f); if (w < .01f) return; var inv = Quaternion.Inverse(root.rotation); var head = inv * (h.head.position - root.position); float y0 = (board > 0 ? board : head.y - .62f) + .035f, z0 = (board > 0 ? edge : .16f) + .11f, sway = Mathf.Sin(Time.time * .6f + h.who.look.seed % 9) * .012f;
            p.gripL = p.gripR = w; p.handL = new Vector3(-.17f + sway, y0, z0); p.turnL = Grip(-1, new Vector3(.45f, -.05f, .89f).normalized, Vector3.down); p.curlL = .22f; var rest = new Vector3(.17f - sway, y0, z0); var flat = Grip(1, new Vector3(-.45f, -.05f, .89f).normalized, Vector3.down); if (!eats) { p.handR = rest; p.turnR = flat; p.curlR = .25f; return; }
            // seven seconds a bite: gather, lift, chew
            hungry += Time.deltaTime; float t = hungry % 7.2f, up = Mathf.SmoothStep(0, 1, Mathf.InverseLerp(1.9f, 2.7f, t)) * (1 - Mathf.SmoothStep(0, 1, Mathf.InverseLerp(3.1f, 3.9f, t))), stir = t < 1.9f ? Mathf.Sin(t * 7) * .02f : 0; var plate = new Vector3(.10f + stir, y0 + .055f, z0 + .06f); var mouth = head + new Vector3(.105f, -.105f, .185f);
            p.handR = Vector3.Lerp(plate, mouth, up) + Vector3.forward * (Mathf.Sin(up * Mathf.PI) * .05f); p.turnR = Quaternion.Slerp(Grip(1, new Vector3(-.35f, -.45f, .82f).normalized, new Vector3(-.5f, -.8f, 0).normalized), Grip(1, new Vector3(-.62f, .22f, -.75f).normalized, new Vector3(-.7f, -.1f, .7f).normalized), up); p.curlR = .55f;
        }
        float slid, upL, upR; Vector3 tipL, tipR;
        static float Stroke(float x) { x -= Mathf.Floor(x); return x < .18f ? x / .18f * .55f : x < .62f ? Mathf.Lerp(.55f, 1, (x - .18f) / .44f) : 1 - Mathf.Pow((x - .62f) / .38f, 2.2f); }   // 0 on the skin, 1 at the top
        void Stick(float s, Vector3 tip, float up, out Unity.Mathematics.float3 hand, out Unity.Mathematics.quaternion turn)
        { var to = new Vector3(s * .16f, 0, .06f) - tip; to.y = 0; to = to.normalized; var at = tip + to * .335f + Vector3.up * (.055f + .15f * up); hand = at; var dir = (tip + Vector3.up * (.02f + .20f * up) - at).normalized; turn = Grip(s, dir, (Vector3.down + new Vector3(-s * .25f, 0, 0)).normalized); }
        static Quaternion Grip(float s, Vector3 fingers, Vector3 palm) { var x = fingers * s; var y = -Vector3.ProjectOnPlane(palm, x).normalized; return Quaternion.LookRotation(Vector3.Cross(x, y), y); }
        float w; Unity.Mathematics.float3 keepL, keepR; Unity.Mathematics.quaternion keepTL, keepTR; void Keep(in Pose p) { if (w < .01f) return; keepL = p.handL; keepR = p.handR; keepTL = p.turnL; keepTR = p.turnR; }
        public void Tick(float dt)
        {   // the sticks point at what they hit
            if (now != "drums" || !cur) return; for (int i = 0; i < 2; i++) { var b = h.puppet.bone[(i == 0 ? Rig.R : Rig.L) + Rig.Hand]; float s = i == 0 ? 1 : -1; var grip = b.TransformPoint(new Vector3(s * .075f, -.030f, .005f)); var tip = snare ? (i == 0 ? tipR : tipL) + Vector3.up * (.012f + .20f * (i == 0 ? upR : upL)) : grip + b.TransformDirection(new Vector3(s, .1f, .3f)); var d = (tip - grip).normalized; var t = i == 0 ? first : second; if (t) { t.position = grip + d * .135f; t.up = d; } }
        }
    }
}
