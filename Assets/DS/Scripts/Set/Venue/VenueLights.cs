using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS
{
    // Every lamp in the building, by circuit. Fades them when the house changes state, lets switches overrule it,
    // and puts out the ones the player cannot see from where they are: that is most of them, most of the time.
    public class VenueLights : MonoBehaviour
    {
        [Serializable] public class Lamp { public Light light; public string circuit, room; public float full; }
        [Serializable] public class Glow { public Material material; public string circuit; public Color full; public Renderer[] on; }
        // What the walls of a room throw back. The sky lights nothing indoors (Daylight keeps it out), so each room asks for its own small share of it:
        // nits from its lamps ("circuit:share circuit:share") and, by day, what comes in at its windows.
        [Serializable] public class Air { public Volume volume; public string rooms; public float nits, day, ev, shine; /* shine: how much of it metal mirrors; 0 means the usual .3 */ public bool shut; 
#if DS_HDRP
            [NonSerialized] public Exposure eyes;
#endif
        }
        [Serializable] public class Pane { public Light light; public float share; public string room = "resto"; }                             // soft light standing in a window
        public List<Pane> panes = new List<Pane>(); float skied = -1;
        public static VenueLights It;
        public List<Air> airs = new List<Air>();
#if DS_HDRP
        IndirectLightingController[] bounce;
#endif
        public List<Lamp> lamps = new List<Lamp>(); public List<Glow> glows = new List<Glow>();

        class Circuit { public float now, goal, start, wait; public int hand = -1; public bool tube; }     // hand: -1 follows the house, 0 switched off, 1 on
        readonly Dictionary<string, Circuit> all = new Dictionary<string, Circuit>(); readonly List<string> names = new List<string>(); string seen = ""; float next; Camera eye;
        static readonly int Emissive = Shader.PropertyToID("_EmissiveColor");

        void Awake()
        {
            It = this; foreach (var g in glows) Own(g);
            foreach (var l in lamps) Add(l.circuit); foreach (var g in glows) Add(g.circuit);
            foreach (var n in names) { var c = all[n]; c.now = c.goal = House.Level(n, House.State); }
#if DS_HDRP
            bounce = new IndirectLightingController[airs.Count]; for (int i = 0; i < airs.Count; i++) { airs[i].volume.profile.TryGet(out bounce[i]); airs[i].volume.profile.TryGet(out airs[i].eyes); }
#endif
            Light(true);
        }
        void OnEnable() { It = this; seen = ""; House.Changed += Go; } void OnDisable() { House.Changed -= Go; if (It == this) It = null; }

        // The lamps' glass gets a material of its own, so that dimming never writes into the project's files.
        void Own(Glow g)
        {
            var m = new Material(g.material);
            foreach (var r in g.on) { if (r == null) continue; var s = r.sharedMaterials; for (int i = 0; i < s.Length; i++) if (s[i] == g.material) s[i] = m; r.sharedMaterials = s; }
            g.material = m;
        }
        void Add(string n) { if (all.ContainsKey(n)) return; all[n] = new Circuit { tube = n.EndsWith("work") }; names.Add(n); }

        void Go(string state) { foreach (var n in names) { var c = all[n]; if (n.StartsWith("hall") || n.StartsWith("stage")) c.hand = -1; Aim(c, n); } }
        void Aim(Circuit c, string n) { float g = c.hand < 0 ? House.Level(n, House.State) : c.hand; if (Mathf.Approximately(g, c.goal)) return; c.start = c.now; c.goal = g; c.wait = c.tube && g > c.now ? .25f + UnityEngine.Random.value * .5f : 0; }

        public float Now(string circuit) => all.TryGetValue(circuit, out var c) ? c.now : House.Level(circuit, House.State);       // 0 .. 1, while it fades
        public bool On(string circuit) => all.TryGetValue(circuit, out var c) && c.goal > .05f;
        public void Switch(string circuit) { if (!all.TryGetValue(circuit, out var c)) return; c.hand = c.goal > .05f ? 0 : 1; Aim(c, circuit); }

        void Update()
        {
            bool moved = false; float dt = Time.deltaTime;
            for (int i = 0; i < names.Count; i++)
            {
                var c = all[names[i]]; if (c.now == c.goal) continue; moved = true;
                if (c.wait > 0) { c.wait -= dt; c.now = UnityEngine.Random.value > .82f ? c.goal * .5f : 0; if (c.wait <= 0) c.now = c.goal; continue; }      // old tubes stutter before they catch
                c.now = Mathf.MoveTowards(c.now, c.goal, dt * (c.tube ? 20 : .7f));
            }
            if (Time.unscaledTime > next) { next = Time.unscaledTime + .1f; if (airs.Count > 0) Dress(); if (Mathf.Abs(Daylight.minute - skied) > 1) { skied = Daylight.minute; moved = true; } if (eye == null) eye = Camera.main; string s = eye == null ? "all" : Seen(eye.transform.position); if (s != seen) { seen = s; moved = true; } }
            if (moved) Light(false);
        }

        void Light(bool first)
        {
            foreach (var l in lamps) { if (l.light == null) continue; float v = all[l.circuit].now; bool on = v > .004f && (seen == "" || seen == "all" || seen.Contains(l.room)); if (l.light.enabled != on) l.light.enabled = on; if (on) l.light.intensity = l.full * v; }
            foreach (var g in glows) { float v = g.circuit == "sky" ? Lum(Daylight.Street) : all[g.circuit].now; g.material.SetColor(Emissive, g.full * v); }
#if DS_HDRP
            for (int i = 0; i < airs.Count; i++) if (bounce[i] != null) Fill(bounce[i], Bounce(airs[i], n => all.TryGetValue(n, out var c) ? c.now : 0), airs[i].shine);
            foreach (var a in airs) if (a.eyes != null) a.eyes.compensation.value = Ev(a, House.State);
#endif
            Windows();
        }

        // Black rooms and night courtyards must not be lifted to daylight by the eye.
        public static float Ev(Air a, string state)
        {
            if (a.day > .9f) return Mathf.Lerp(a.ev, -1.5f, Daylight.Night); if (!a.rooms.StartsWith("hall_work")) return a.ev;
            return state == "show" ? -1.3f : state == "doors" ? -.45f : state == "soundcheck" ? -.5f : state == "off" ? -1.8f : a.ev;
        }
#if DS_HDRP
        public static void Fill(IndirectLightingController c, float share, float shine = 0) { c.indirectDiffuseLightingMultiplier.value = share; c.reflectionLightingMultiplier.value = share * (shine > 0 ? shine : .3f); }
#endif
        public static float Bounce(Air a, Func<string, float> level)
        {
            float v = .01f; foreach (var p in a.rooms.Split(' ')) { int k = p.IndexOf(':'); if (k > 0) v += level(p.Substring(0, k)) * float.Parse(p.Substring(k + 1), System.Globalization.CultureInfo.InvariantCulture); }
            return (v * a.nits + a.day * Lum(Daylight.Street)) / (a.shut ? 1 : Mathf.Max(Lum(Daylight.Sky), .02f));
        }
        public static float Lum(Color c) => c.r * .2126f + c.g * .7152f + c.b * .0722f;
        public void Windows() => Windows(seen);
        public void Windows(string seen) { var s = Daylight.Street; float n = Lum(s); foreach (var p in panes) { if (p.light == null) continue; p.light.enabled = n > .02f && (seen == "" || seen == "all" || seen.Contains(string.IsNullOrEmpty(p.room) ? "resto" : p.room)); p.light.color = n > .001f ? new Color(s.r / n, s.g / n, s.b / n) : Color.white; p.light.intensity = n * p.share; } }

        // Bodies indoors belong to the indoor light. One room is looked at each time, so this costs next to nothing.
        int turn; static readonly Collider[] who = new Collider[64]; readonly Dictionary<Actor, uint> dressed = new Dictionary<Actor, uint>();
        void Dress()
        {
            var a = airs[turn++ % airs.Count]; var b = a.volume.GetComponent<BoxCollider>(); uint layer = a.day > .9f ? Daylight.Outside : Daylight.HallBodies; if (b == null) return;
            int n = Physics.OverlapBoxNonAlloc(b.transform.position, b.size * .5f, who, Quaternion.identity, 1 << DS.Layer.Actor, QueryTriggerInteraction.Collide);
            for (int i = 0; i < n; i++) { var body = who[i].GetComponentInParent<Actor>(); if (body == null || (dressed.TryGetValue(body, out var was) && was == layer)) continue; dressed[body] = layer; Daylight.Dress(body.transform, layer); }
        }

        // The same for any other house of the tour: its own list of boxes says it.
        public static string Seen(Site s, Vector3 p) { string r = ""; foreach (var q in s.sights) if (q.box.Contains(p) && !r.Contains(q.rooms)) r += " " + q.rooms; return r == "" ? "all" : r; }

        // Which rooms can be seen from a point. Coarse on purpose: a room too many costs little, a dark one shows.
        public static string Seen(Vector3 p)
        {
            if (Site.Now != null && Site.Now.sights != null && Site.Now.sights.Length > 0) return Seen(Site.Now, p);
            if (p.y > -.7f && !(p.x > 21 && p.z > 17.5f)) return p.z > 16 && p.x > 5.5f ? "passage kitchen stairs_back court" : p.z > 16 ? "stairs foyer court wc" : "court resto bar kitchen box stairs passage";
            if (p.x > 21 && p.z < 33.8f) return "stairs_back passage corridor dressing2 laundry";
            if (p.x > 11.1f && p.z > 27.5f) return "corridor dressing dressing2 office shower wc_back wings stairs_back laundry stage";
            if (p.z < 21.2f && p.x > 1.4f && (p.x - 1) * (p.x - 1) + (p.z - 29) * (p.z - 29) > 101) return "foyer stairs wc hall";
            return p.x > 5.2f && p.z > 33.6f ? "hall stage wings corridor" : "hall stage wings foyer";
        }
    }
}
