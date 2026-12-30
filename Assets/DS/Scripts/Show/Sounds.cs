using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    public enum Room { None, Stage, Hall, Stairs, Backstage, Dressing, Upstairs, Court, Street, Bus }

    // Everything you hear that is not music or speech: rooms, steps, doors, water, the crowd. Listens to Ev.Sound, Ev.SoundAt and Ev.Entered.
    public class Sounds : MonoBehaviour
    {
        public static Sounds It; public static Room Where; public static string place = ""; public static float duck = 1;     // duck: ears in, the world gets quieter
        readonly Dictionary<string, List<AudioClip>> clips = new Dictionary<string, List<AudioClip>>(); readonly AudioSource[] bed = new AudioSource[2]; readonly List<AudioSource> pool = new List<AudioSource>(); readonly List<AudioLowPassFilter> muffle = new List<AudioLowPassFilter>(); readonly AudioSource[] folk = new AudioSource[4]; AudioSource doing; int b, n; string bedName = "", act = ""; AudioReverbZone echo; float next, talk; Transform ear;
        static readonly string[] Folk = { "murmur_few", "murmur", "murmur_full", "roar" };

        void Awake()
        {
            It = this; foreach (var c in Res.LoadAll<AudioClip>("Show/Fx")) Add(c, c.name); foreach (var c in Res.LoadAll<AudioClip>("Show/Shots")) Add(c, "shot_" + c.name);
            for (int i = 0; i < 2; i++) { bed[i] = Make("bed", true, 0); bed[i].priority = 20; } doing = Make("doing", true, 0); for (int i = 0; i < 4; i++) { folk[i] = Make(Folk[i], true, 0); folk[i].clip = Res.Load<AudioClip>("Show/Bed/" + Folk[i]); folk[i].gameObject.AddComponent<AudioLowPassFilter>(); }
            for (int i = 0; i < 16; i++) { var a = Make("shot", false, 1); a.minDistance = 1.2f; a.maxDistance = 45; a.rolloffMode = AudioRolloffMode.Logarithmic; pool.Add(a); var f = a.gameObject.AddComponent<AudioLowPassFilter>(); f.enabled = false; muffle.Add(f); }
            echo = new GameObject("echo").AddComponent<AudioReverbZone>(); echo.transform.SetParent(transform); echo.minDistance = 60; echo.maxDistance = 70; echo.reverbPreset = AudioReverbPreset.User;
            Ev.Sound += Flat; Ev.SoundAt += At; Ev.Entered += Enter;
        }
        void OnDestroy() { Ev.Sound -= Flat; Ev.SoundAt -= At; Ev.Entered -= Enter; if (It == this) { It = null; Where = Room.None; duck = 1; } }
        AudioSource Make(string n, bool loop, float blend) { var g = new GameObject(n); g.transform.SetParent(transform, false); var a = g.AddComponent<AudioSource>(); a.playOnAwake = false; a.loop = loop; a.spatialBlend = blend; a.dopplerLevel = 0; return a; }
        // door_0, door_1 ... answer to "door"
        void Add(AudioClip c, string n) { int u = n.LastIndexOf('_'); string k = u > 0 && u < n.Length - 1 && char.IsDigit(n[u + 1]) ? n.Substring(0, u) : n; if (!clips.TryGetValue(k, out var l)) clips[k] = l = new List<AudioClip>(); l.Add(c); if (k != n) clips[n] = new List<AudioClip> { c }; }
        public AudioClip Clip(string name) => clips.TryGetValue(name, out var l) ? l[Random.Range(0, l.Count)] : null;

        // ---- one-shots
        public void Flat(string name) { if (name.StartsWith("do_")) { Do(name.Substring(3)); return; } Shot(name, Vector3.zero, true, 1); }
        public void At(string name, Vector3 p) { if (name == "step") { Step(p); return; } Shot(name, p, false, 1); }
        public AudioSource Shot(string name, Vector3 p, bool flat, float v, float pitch = 0)
        {
            var c = Clip(name); if (c == null) return null; int k = n++ % pool.Count; for (int i = 0; i < pool.Count && pool[k].isPlaying; i++) k = n++ % pool.Count;
            var a = pool[k]; a.Stop(); a.clip = c; a.spatialBlend = flat ? 0 : 1; a.transform.position = p; a.pitch = pitch > 0 ? pitch : Random.Range(.96f, 1.04f); bool wall = !flat && Ears() && (ear.position - p).sqrMagnitude > 2 && Physics.Linecast(ear.position, p + Vector3.up * .25f, 1 << Layer.Ground, QueryTriggerInteraction.Ignore);
            muffle[k].enabled = wall; muffle[k].cutoffFrequency = 900; a.volume = v * (wall ? .45f : 1) * duck * (Level.Phone(name) ? Level.phone : Level.room); a.Play(); return a;
        }
        bool Ears() { if (ear == null && Camera.main != null) ear = Camera.main.transform; return ear != null; }

        void Step(Vector3 p)
        {
            string s; float v = .32f; switch (place)
            {
                case "bus_bunks": case "bus_rear": case "bus_front": case "bus_galley": case "bus_cab": case "bus_wc": s = "carpet"; v = .22f; break; case "street": case "queue": case "corner": case "court": case "door": s = "wet"; break;
                case "stage": case "wings": case "mons": case "foh": s = "stage"; v = .45f; break; case "resto": case "bar": case "kitchen": case "wc_public": case "wc_back": case "shower": s = "tile"; break; case "stairs": s = "stairs"; v = .5f; break; case "tiers": case "pit": case "merch": case "hallbar": s = "wood"; v = .4f; break; default: s = "concrete"; v = .5f; break;
            }
            Shot("step_" + s, p, false, v);
        }

        // ---- rooms
        void Enter(string p)
        {
            place = p; var k = Kind(p); if (k == Room.Bus != (Where == Room.Bus)) Shot("bus_door", Vector3.zero, true, .5f); Where = k;
            switch (k)
            {   // decay seconds, level of the tail, brightness of the tail
                case Room.Bus: Echo(.35f, -1600, .35f); break; case Room.Hall: Echo(1.25f, -900, .6f); break; case Room.Stage: Echo(1.1f, -1100, .55f); break; case Room.Stairs: Echo(1.7f, -700, .8f); break; case Room.Backstage: Echo(1.0f, -900, .8f); break; case Room.Dressing: Echo(.55f, -1300, .6f); break;
                case Room.Upstairs: Echo(.8f, -1300, .6f); break; case Room.Court: Echo(1.3f, -1700, .5f); break; default: Echo(1.6f, -2200, .4f); break;
            }
            if (p == "shower" || p == "wc_back" || p == "wc_public") Echo(1.1f, -500, .95f);
        }
        void Echo(float s, int level, float hf) { echo.room = level; echo.roomHF = -100; echo.decayTime = s; echo.decayHFRatio = hf; echo.reflections = level - 200; echo.reflectionsDelay = Mathf.Min(.03f, s * .012f); echo.reverb = level + 300; echo.reverbDelay = .012f; echo.diffusion = 100; echo.density = 100; }
        public static Room Kind(string p)
        {
            switch (p)
            {
                case "stage": case "wings": case "mons": return Room.Stage; case "tiers": case "pit": case "foh": case "merch": case "hallbar": return Room.Hall; case "stairs": return Room.Stairs; case "corridor": case "wc_back": case "shower": return Room.Backstage; case "dressing": case "dressing2": case "office": return Room.Dressing;
                case "resto": case "bar": case "kitchen": case "wc_public": case "box": return Room.Upstairs; case "court": case "door": return Room.Court; case "street": case "queue": case "corner": case "bakery": return Room.Street; case null: case "": return Room.None; default: return p.StartsWith("bus") ? Room.Bus : Room.None;
            }
        }
        string Bed(out float v)
        {
            v = .6f; var w = Tour.world; int m = w != null ? w.Minute : 720; bool night = m > M.At("21:00") || m < M.At("06:30");
            switch (Where)
            {
                case Room.Bus: if (w != null && w.sheet != null && (m > w.sheet.busCall + 14 || Tour.road != null && Tour.road.Rolling)) { v = place == "bus_bunks" ? .6f : .8f; return "bus_drive"; } return place == "bus_bunks" ? "bunk" : "bus_parked"; case Room.Street: v = night ? .55f : .7f; return night ? "night" : "street"; case Room.Court: v = .6f; return night ? "night" : "court";
                case Room.Upstairs: if (place == "wc_public" || place == "kitchen") { v = .4f; return "backstage"; } int h = w != null ? People("resto") + People("bar") : 4; v = Mathf.Clamp(h * .09f, .06f, .7f); return "resto"; case Room.Hall: case Room.Stage: v = Gig.Loud ? .1f : .55f; return "hall"; case Room.Stairs: v = .4f; return "hall"; case Room.Backstage: case Room.Dressing: v = .55f; return "backstage"; default: v = .3f; return "small";
            }
        }
        static int People(string p) { int n = 0; foreach (var o in Tour.world.people.Values) if (o.here && o.place == p) n++; return n; }

        void Update()
        {
            if (!Ears()) return; float dt = Time.deltaTime; echo.transform.position = ear.position; if (Time.time > next) { next = Time.time + .5f; if (Where == Room.None && Tour.me != null && Tour.me.place != null) Enter(Tour.me.place); var name = Bed(out var v); want = v; if (name != bedName) { bedName = name; b = 1 - b; bed[b].clip = Res.Load<AudioClip>("Show/Bed/" + name); bed[b].time = bed[b].clip != null ? Random.value * bed[b].clip.length * .8f : 0; bed[b].Play(); } }
            for (int i = 0; i < 2; i++) { bed[i].volume = Mathf.MoveTowards(bed[i].volume, i == b ? want * duck * Level.room : 0, dt * .8f); if (bed[i].volume <= 0 && bed[i].isPlaying && i != b) bed[i].Stop(); } Public(dt); Doing(dt);
        }
        float want;

        // The crowd: a few voices at doors, a full room before the lights go, a roar between songs. Through walls it is a rumble.
        void Public(float dt)
        {
            float full = Crowd.Inside, up = Crowd.cheer, near = Where == Room.Hall ? 1 : Where == Room.Stage ? .85f : Where == Room.Stairs ? .4f : Where == Room.Backstage ? .22f : Where == Room.Dressing ? .1f : Where == Room.Court ? .07f : 0, cut = Where == Room.Hall || Where == Room.Stage ? 20000 : Where == Room.Stairs ? 1800 : 600; float loud = Gig.Loud ? .22f : 1;
            float[] v = { full > 0 ? Mathf.Clamp01(1.4f - full * 3) : 0, Mathf.Clamp01(full * 3 - .3f) * Mathf.Clamp01(2 - full * 1.6f), Mathf.Clamp01(full * 2 - .9f), up * Mathf.Clamp01(full * 2) * 1.6f };
            for (int i = 0; i < 4; i++) { float t = v[i] * near * (i < 3 ? loud * .75f : 1) * duck * Level.room; folk[i].volume = Mathf.MoveTowards(folk[i].volume, t, dt * (i == 3 ? 2.2f : .5f)); if (folk[i].volume > .002f && !folk[i].isPlaying) folk[i].Play(); else if (folk[i].volume <= .002f && folk[i].isPlaying) folk[i].Stop(); folk[i].GetComponent<AudioLowPassFilter>().cutoffFrequency = cut; }
            if (near > .3f && full > .05f && Time.time > talk) { talk = Time.time + Random.Range(2.5f, 9f) / (1 + up * 6); if (Random.value < .4f + up) Shot("whoo", Site.At(Random.Range(-6f, 6), 0, Random.Range(-11f, -2)), false, .3f + up * .5f); }
        }

        // ---- what you are doing with your hands
        static readonly Dictionary<string, string[]> Acts_ = new Dictionary<string, string[]>
        {
            ["shower"] = new[] { "@shower", "tap_turn", "tap_turn" }, ["coffee"] = new[] { "", "coffee_button", "coffee_machine", "pour", "stir", "cup" }, ["toilet"] = new[] { "", "zip", "", "flush", "wash" }, ["wash_face"] = new[] { "", "wash" }, ["water"] = new[] { "", "bottles", "sip" }, ["beer"] = new[] { "", "can_open", "sip", "sip" }, ["smoke"] = new[] { "", "lighter", "sizzle", "sigh" },
            ["breakfast"] = new[] { "", "spoon", "cup", "stir", "sip" }, ["lunch"] = new[] { "", "clink", "spoon", "cup" }, ["dinner"] = new[] { "", "clink", "spoon", "cup" }, ["snack"] = new[] { "", "bottles", "can_open" }, ["sleep"] = new[] { "", "curtain", "cloth", "sigh" }, ["nap"] = new[] { "", "cloth", "sigh" }, ["strings"] = new[] { "", "case_open", "peg", "peg", "shot_dry" }, ["practise"] = new[] { "", "shot_dry", "shot_dry" },
            ["pad"] = new[] { "", "sticks", "sticks", "sticks" }, ["steam"] = new[] { "", "kettle", "breath" }, ["stretch"] = new[] { "", "breath", "cloth" }, ["scroll"] = new[] { "", "tap" }, ["game"] = new[] { "", "tap", "laugh" }
        };
        string[] steps; int stepAt; float stepWhen;
        void Do(string a) { act = a; steps = Acts_.TryGetValue(a, out var s) ? s : null; stepAt = 1; stepWhen = Time.time + .1f; if (steps != null && steps[0] != "") { doing.clip = Res.Load<AudioClip>("Show/Bed/" + steps[0].Substring(1)); doing.Play(); } }
        void Doing(float dt)
        {
            bool on = steps != null && Tour.me != null && Tour.me.act == act; doing.volume = Mathf.MoveTowards(doing.volume, on && steps[0] != "" ? .7f * duck * Level.room : 0, dt * .9f); if (doing.volume <= 0 && doing.isPlaying && !on) doing.Stop();
            if (!on) { steps = null; return; } if (Time.time < stepWhen) return; var c = stepAt < steps.Length ? steps[stepAt] : steps[Mathf.Max(1, steps.Length - 1)]; if (stepAt >= steps.Length && (act == "toilet" || act == "shower" || act == "coffee" || act == "sleep")) { steps = act == "shower" ? steps : null; stepWhen = Time.time + 999; return; } stepAt++; var a = c == "" ? null : Shot(c, Vector3.zero, true, .5f); stepWhen = Time.time + (a != null ? Mathf.Min(a.clip.length, 5) : 2.5f) + Random.Range(.3f, 1.6f);
        }
        // A sound that goes on until told otherwise: cases rolling, a tap.
        public AudioSource Loop(string name, Transform on, float v) { var a = Make(name, true, on != null ? 1 : 0); if (on != null) { a.transform.SetParent(on, false); a.minDistance = 1.5f; a.maxDistance = 30; } a.clip = Clip(name); if (a.clip == null) a.clip = Res.Load<AudioClip>("Show/Bed/" + name); a.volume = v; a.Play(); return a; }
    }
}
