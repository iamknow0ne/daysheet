using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // What the bands put on the stage, and when: cases at load-in, the headliner's kit and racks, the support's few things in front of it, nothing after load-out.
    public class Backline : MonoBehaviour
    {
        public static Backline It; public static Vector3 Front => Site.Now != null ? Site.Now.front : Site.Home;     // the middle of the stage's edge; the house is towards -Z
        public Transform kit; GameObject main, support, cases, pa; readonly Dictionary<string, (Transform t, Vector3 axis, float swing)> cym = new Dictionary<string, (Transform, Vector3, float)>(); readonly List<Transform> plates = new List<Transform>(); Transform beater; float hat; public static readonly Dictionary<string, Transform> marks = new Dictionary<string, Transform>();

        void Awake() { It = this; marks.Clear(); }
        void OnDestroy() { if (It == this) It = null; }
        public static GameObject Prefab(string n) => Resources.Load<GameObject>("Show/Gear/" + n);
        GameObject Put(string n, Transform under, float x, float z, float turn, float y = 0) { var p = Prefab(n); if (p == null) return new GameObject(n); var o = Instantiate(p, under); o.name = n; o.transform.SetPositionAndRotation(new Vector3(Front.x + x, Front.y + y, Front.z + z), Quaternion.Euler(0, turn, 0)); return o; }
        GameObject Group(string n) { var g = new GameObject(n); g.transform.SetParent(transform, false); return g; }

        // x: metres to the audience's left when they look at the stage is minus... from the middle; z: metres away from the edge. 180 faces the room.
        void Start()
        {
            var riser = GameObject.Find("DrumRiser"); main = Group("Headliner"); support = Group("Support"); cases = Group("Cases"); pa = Group("PA"); var m = main.transform;
            kit = Put("DrumKit", m, 0, riser != null ? Mathf.Min(riser.transform.position.z - Front.z, 3.95f) : 3.95f, 180).transform; foreach (var t in kit.GetComponentsInChildren<Transform>()) { if (t.name.StartsWith("Crash") || t.name == "China" || t.name == "Ride" || t.name == "Splash" || t.name == "HatTop") plates.Add(t); if (t.name == "Beater") beater = t; if (t.name == "Seat" || t.name.StartsWith("Hit_") || t.name.StartsWith("Foot")) marks[t.name] = t; }
            Put("MicStand", m, 0, .72f, 180); Put("MicBoom", m, 2.55f, 1.0f, 186); Put("MicBoom", m, -2.55f, 1.0f, 174);
            Put("Wedge", m, .95f, .42f, 8); Put("Wedge", m, -.95f, .42f, -8); Put("Wedge", m, 2.9f, .5f, 14); Put("Wedge", m, -2.9f, .5f, -14);
            Stand(m, "Guitar8", 3.62f, 3.55f, 205); Stand(m, "Guitar7", -3.55f, 3.3f, 150); Stand(m, "Bass5", -3.75f, 2.4f, 140); Put("Rack", m, 3.75f, 4.55f, 215); Put("Rack", m, -3.72f, 4.6f, 145);
            Put("StageBox", m, 1.45f, 2.55f, 190); Put("StageBox", m, -3.3f, 1.7f, 90); Put("PowerDrop", m, 2.2f, 2.9f, 200); Put("PowerDrop", m, -2.1f, 3.1f, 150); Put("Fan", m, 1.75f, 3.0f, 150);
            foreach (var r in new[] { new Vector3(-1.7f, 2.45f, 4), new Vector3(1.5f, 2.42f, -3), new Vector3(2.9f, 2.0f, 82), new Vector3(-2.8f, 2.7f, 96) }) Put("CableRun", m, r.x, r.y, r.z); Put("CableCoil", m, 3.95f, 1.5f, 40); Put("CableCoil", m, -3.9f, 3.9f, 120); Put("Loom", m, -1.55f, 4.9f, 20); Put("EarPack", m, 3.75f, 4.35f, 200, .72f); Put("EarPack", m, -3.7f, 4.4f, 160, .72f); foreach (var x in new[] { -.22f, 2.3f, -2.3f }) Put("SetList", m, x, .55f, 180 + x * 9);
            var s = support.transform; Stand(s, "Guitar7", 2.3f, 2.3f, 200); Stand(s, "Bass5", -2.4f, 2.3f, 160); Put("Case_Small", s, 2.9f, 1.9f, 188); Put("StageBox", s, -1.4f, 1.9f, 170); Put("MicStand", s, 0, .75f, 180); Put("MicBoom", s, 1.7f, .9f, 185);
            var c = cases.transform; (string n, float x, float z, float r, float y)[] C = { ("Case_Trunk", -2.9f, 3.9f, 12, 0), ("Case_Trunk", -2.9f, 3.9f, 9, .72f), ("Case_Drums", 1.6f, 3.6f, 176, 0), ("Case_Drums", 2.9f, 3.9f, 95, 0), ("Case_Vault", -.4f, 4.4f, 182, 0), ("Case_Half", -1.5f, 2.6f, 30, 0), ("Case_Cable", .7f, 2.3f, 160, 0), ("Case_Lights", 3.1f, 2.4f, 100, 0), ("Case_Guitar", -2.4f, 1.6f, 74, 0), ("Case_Guitar", -2.3f, 1.55f, 80, .21f), ("Case_Small", .75f, 2.35f, 150, .60f) }; foreach (var k in C) Put(k.n, c, k.x, k.z, k.r, k.y);
            float pit = -.8f; foreach (float side in new[] { -1f, 1f }) { var g = GameObject.Find(side > 0 ? "PA_L" : "PA_R"); Vector3 p = g != null ? g.transform.position - Front : new Vector3(side * 5.9f, pit, -.6f); for (int i = 0; i < 2; i++) Put("Sub", pa.transform, p.x, p.z, 180 + side * 6, p.y + i * .57f); Put("Top", pa.transform, p.x, p.z, 180 + side * 9, p.y + 1.15f); Put("Top", pa.transform, p.x, p.z, 180 + side * 9, p.y + 1.88f); }
            var bd = GameObject.Find("Backdrop"); Put("Banner", m, 0, bd != null ? bd.transform.position.z - Front.z - .06f : 5.0f, 180, 1.95f);
            foreach (var r in GetComponentsInChildren<Renderer>(true)) r.renderingLayerMask = 1u << 6 | 1u << 7;                                       // the house lights its own things only: ours belong to the hall
            Seat(); Show_(Gig.phase); Gig.Changed += Show_;
        }
        void OnDisable() => Gig.Changed -= Show_;
        void Stand(Transform m, string n, float x, float z, float turn) { var s = Put("GuitarStand", m, x, z, turn); var r = Find(s.transform, "Rest"); var g = Prefab(n); if (g == null) return; var o = Instantiate(g, s.transform); o.name = n; o.transform.localPosition = new Vector3(0, .53f, .045f); o.transform.localRotation = Quaternion.Euler(-9, 0, 0); }
        public static Transform Find(Transform t, string n) { if (t.name == n) return t; foreach (Transform c in t) { var d = Find(c, n); if (d != null) return d; } return null; }

        // The drummer sits where the stool is.
        void Seat() { if (!marks.TryGetValue("Seat", out var s)) return; foreach (var p in Spot.All) if (p.place == "stage" && p.only.Contains("drums")) p.transform.SetPositionAndRotation(new Vector3(s.position.x, Front.y + .4f, s.position.z), Quaternion.Euler(0, 180, 0)); }

        public void Show_(Phase p)
        {
            var w = Tour.world; int m = w != null ? w.Minute : M.At("21:00"); int At(string id, string or, bool end = false) { var i = w?.sheet?.Get(id); return i == null ? M.At(or) : end ? i.End : i.Start; }
            int load = At("loadin", "10:00"), build = At("build", "11:15"), sc = At("sc_support", "16:15"), ch = At("change2", "20:55"), end = At("set", "22:35", true), out_ = At("loadout", "00:10", true);
            bool built = m >= build + 12 && m < end + 14; main.SetActive(built); support.SetActive(built && m >= sc && m < ch + 3); cases.SetActive((m >= load + 8 && !built && m < build + 12) || (m >= end + 14 && m < out_ - 22)); pa.SetActive(true);
        }

        // Cymbals swing when they are hit; the hat opens; the beater moves.
        void LateUpdate()
        {
            var g = Gig.It; if (g == null || !main.activeSelf) return; if (Time.frameCount % 240 == 0) Show_(Gig.phase); if (!g.playing || Gig.phase == Phase.House || Gig.phase == Phase.Change || Gig.phase == Phase.After) return; float t = Time.time;
            for (int i = 0; i < plates.Count; i++) { float a = plates[i].name == "HatTop" ? g.snare * .5f : plates[i].name == "Ride" ? .15f + g.snare * .2f : g.crash * ((i + g.bar) % 2 == 0 ? 1 : .35f); plates[i].localRotation = Quaternion.Euler(Mathf.Sin(t * 11 + i) * a * 13, 0, Mathf.Cos(t * 9.3f + i) * a * 6); }
            if (beater != null) beater.localRotation = Quaternion.Euler(-g.kick * 32, 0, 0);
        }
    }
}
