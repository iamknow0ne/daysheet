#if !DS_HDRP
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;

namespace DS
{
    // Sits on the root of every place that Web/Tools/port.py has carried over, and turns its baked light into what the hour and the house lights say.
    // The bake keeps four sources apart: 0 sky, 1 lamps that are simply on (outside: street lamps), 2 work light, 3 house light. What each is worth right now is set here once a frame.
    public class WebLight : MonoBehaviour
    {
        public bool bus; public WebVolume volume; public Bounds hall;           // hall: the hall and the stage, where the bar and the desk stand for "lamps that are simply on"
        public Color[] tint = new Color[12];                                    // set * 4 + source; sets: 0 outside, 1 rooms, 2 hall
        [Serializable] public class Share { public int set, source; public string circuit; public float part; } public Share[] shares = new Share[0];
        public static WebLight Town, Bus;
        void OnEnable() { if (bus) Bus = this; else { Town = this; Sort(); } } void OnDisable() { if (Bus == this) Bus = null; if (Town == this) Town = null; }

        // What cannot be seen from where the camera is, is not drawn: the street from the hall, the cellar from the street. The merged pieces end in a letter that says where they belong: o outside, i rooms, h hall, d below the ground.
        readonly System.Collections.Generic.List<Renderer>[] parts = { new System.Collections.Generic.List<Renderer>(), new System.Collections.Generic.List<Renderer>(), new System.Collections.Generic.List<Renderer>(), new System.Collections.Generic.List<Renderer>() }; readonly bool[] seen = { true, true, true, true }; float next; bool cellar; public static bool all;
        void Sort() { foreach (var l in parts) l.Clear(); foreach (var r in GetComponentsInChildren<MeshRenderer>(true)) { if (r.transform.parent == null || r.transform.parent.name != "walls") continue; string n = r.name; int i = n.LastIndexOf(' '); if (i < 0 || i + 1 >= n.Length) continue; int k = "oihd".IndexOf(n[i + 1]); if (k >= 0) parts[k].Add(r); } cellar = parts[3].Count > 0 && hall.max.y < 1.5f; for (int k = 0; k < 4; k++) seen[k] = true; next = 0; }
        void Update()
        {
            if (bus || Time.unscaledTime < next || Camera.main == null) return; next = Time.unscaledTime + .15f; var p = Camera.main.transform.position; var site = Site.Now; bool inHall = hall.Contains(p), inBus = Bus != null && Bus.volume != null && Bus.volume.Has(p - Bus.transform.position), room = inHall; if (site != null && site.indoor != null && !inBus) foreach (var b in site.indoor) room |= b.Contains(p); bool below = cellar && p.y < -1.2f, far = !room && Mathf.Sqrt(hall.SqrDistance(p)) > 14;
            See(0, all || !below && !(inHall && WebAir.show > .5f)); See(1, all || !(below && inHall)); See(2, all || !far); See(3, all || !cellar || room);
        }
        void See(int k, bool on) { if (seen[k] == on) return; seen[k] = on; foreach (var r in parts[k]) if (r != null) r.forceRenderingOff = !on; }

        // How bright a source is in a set of rooms, 0 to 1: the mean of its circuits, by how much light each gives.
        public float Level(int set, int source)
        {
            if (source == 0) return 1; float v = 0, all = 0; var h = VenueLights.It; foreach (var s in shares) if (s.set == set && s.source == source) { all += s.part; v += s.part * (s.circuit == "street" ? Glow : h != null ? h.Now(s.circuit) : House.Level(s.circuit, House.State)); }
            return all > 0 ? v / all : 0;
        }
        public static float Glow => Mathf.SmoothStep(0, 1, Mathf.InverseLerp(.35f, .8f, Daylight.Night));
    }

    // The eye of the browser version: opens and closes slowly, by the same rule as on the Mac. It goes by WebMeter; until that has seen something (the first moment in a new town), it feels its way through the baked light in front of it.
    public class WebEye : MonoBehaviour
    {
        public static WebEye It; public static float ev = 6, fixedEv = float.NaN; static readonly Vector4[] L = new Vector4[12], inA = new Vector4[4], inB = new Vector4[4]; float to = 6; bool first = true; Camera cam; int look;
        static readonly int Li = Shader.PropertyToID("_DSL"), Ev = Shader.PropertyToID("_DSEv"), Fogi = Shader.PropertyToID("_DSFog"), Hal = Shader.PropertyToID("_DSHallA"), Hbl = Shader.PropertyToID("_DSHallB"), InA = Shader.PropertyToID("_DSInA"), InB = Shader.PropertyToID("_DSInB"), Fli = Shader.PropertyToID("_DSFlat"), Shw = Shader.PropertyToID("_DSShow");
        static readonly int[] TV = Ids("_DSTv"), BV = Ids("_DSBv"); static readonly int TA = Shader.PropertyToID("_DSTvA"), TB = Shader.PropertyToID("_DSTvB"), BA = Shader.PropertyToID("_DSBvA"), BB = Shader.PropertyToID("_DSBvB"); static int[] Ids(string s) => new[] { Shader.PropertyToID(s + "0"), Shader.PropertyToID(s + "1"), Shader.PropertyToID(s + "2"), Shader.PropertyToID(s + "3") };
        WebLight town, bus;

        public static WebEye On(Camera c) { if (It != null) return It; It = c.gameObject.AddComponent<WebEye>(); return It; }
        WebMeter meter; void Awake() { It = this; meter = WebMeter.Make(); cam = GetComponent<Camera>(); RenderPipelineManager.beginCameraRendering += Before; Noise(); Empty(); } void OnDestroy() { RenderPipelineManager.beginCameraRendering -= Before; meter?.Dispose(); if (It == this) It = null; }

        // Smooth noise for dirt, wear and wet ground: r one step a texel, g four octaves of it, both without a seam.
        static void Noise()
        {
            const int N = 256; var r = new System.Random(7); var h = new float[N * N]; for (int i = 0; i < h.Length; i++) h[i] = (float)r.NextDouble(); float V(int x, int y) => h[(x & (N - 1)) + (y & (N - 1)) * N]; float S(float x, float y) { int i = Mathf.FloorToInt(x), j = Mathf.FloorToInt(y); float a = x - i, b = y - j; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); return Mathf.Lerp(Mathf.Lerp(V(i, j), V(i + 1, j), a), Mathf.Lerp(V(i, j + 1), V(i + 1, j + 1), a), b); }
            var p = new Color32[N * N]; for (int y = 0; y < N; y++) for (int x = 0; x < N; x++) { float u = x / 8f, v = y / 8f, f = Q(u, v, 1, 32) * .5f + Q(u, v, 2, 64) * .27f + Q(u, v, 4, 128) * .15f + Q(u, v, 8, 256) * .08f; p[x + y * N] = new Color(V(x, y), f, 0, 1); }      // g: 32 units a tile
            float Q(float u, float v, int m, int wrap) { float a = u * m, b = v * m; int i = Mathf.FloorToInt(a), j = Mathf.FloorToInt(b); float s = a - i, t = b - j; s = s * s * (3 - 2 * s); t = t * t * (3 - 2 * t); float G(int k, int l) => h[(k % wrap + wrap) % wrap + (l % wrap + wrap) % wrap * N]; return Mathf.Lerp(Mathf.Lerp(G(i, j), G(i + 1, j), s), Mathf.Lerp(G(i, j + 1), G(i + 1, j + 1), s), t); }
            var tex = new Texture2D(N, N, TextureFormat.RGBA32, true, true) { name = "noise", wrapMode = TextureWrapMode.Repeat, filterMode = FilterMode.Trilinear, hideFlags = HideFlags.DontSave }; tex.SetPixels32(p); tex.Apply(true, true); Shader.SetGlobalTexture("_DSNoise", tex);
        }
        // Nothing baked yet: black air instead of an error.
        static void Empty() { var t = new Texture3D(1, 1, 1, TextureFormat.RGBAHalf, false) { hideFlags = HideFlags.DontSave }; t.SetPixelData(new ushort[4], 0); t.Apply(); foreach (var i in TV) Shader.SetGlobalTexture(i, t); foreach (var i in BV) Shader.SetGlobalTexture(i, t); Shader.SetGlobalVector(TA, Vector3.one * 9999); Shader.SetGlobalVector(TB, Vector3.one); Shader.SetGlobalVector(BA, Vector3.one * 9999); Shader.SetGlobalVector(BB, Vector3.one); }

        static void Hang(WebLight w, int[] id, int a, int b)
        {
            if (w == null || w.volume == null) { Shader.SetGlobalVector(a, Vector3.one * 9999); return; } var t = w.volume.Tex; for (int i = 0; i < 4; i++) Shader.SetGlobalTexture(id[i], t[i]); var m = w.volume.min + w.transform.position; var s = w.volume.size; Shader.SetGlobalVector(a, m); Shader.SetGlobalVector(b, new Vector4(1 / s.x, 1 / s.y, 1 / s.z, 1));
        }

        void LateUpdate()
        {
            if (town != WebLight.Town) { town = WebLight.Town; Hang(town, TV, TA, TB); first = true; } if (bus != WebLight.Bus) { bus = WebLight.Bus; Hang(bus, BV, BA, BB); }
            Color sky = Daylight.Street, day = Daylight.Sky; for (int s = 0; s < 3; s++) for (int c = 0; c < 4; c++) { var k = c == 0 ? s == 0 ? day : sky : town != null ? town.tint[s * 4 + c] * town.Level(s, c) : Color.black; L[s * 4 + c] = new Vector4(k.r, k.g, k.b, .2126f * k.r + .7152f * k.g + .0722f * k.b); } Shader.SetGlobalVectorArray(Li, L);
            var site = Site.Now; for (int i = 0; i < 4; i++) { bool on = site != null && site.indoor != null && i < site.indoor.Length; inA[i] = on ? site.indoor[i].min : Vector3.one * 9999; inB[i] = on ? site.indoor[i].max : Vector3.one * 9999; } Shader.SetGlobalVectorArray(InA, inA); Shader.SetGlobalVectorArray(InB, inB);
            var h = town != null ? town.hall : new Bounds(Vector3.one * 9999, Vector3.zero); Shader.SetGlobalVector(Hal, h.min); Shader.SetGlobalVector(Hbl, h.max);
            var p = cam.transform.position; bool inHall = h.Contains(p); show = Mathf.MoveTowards(show, inHall ? WebAir.show : 0, Time.deltaTime * 2); Shader.SetGlobalVector(Shw, new Vector4(WebAir.show, WebAir.smoke, 0, 0)); Shader.SetGlobalVector(Fogi, new Vector4(WebAir.fill.r, WebAir.fill.g, WebAir.fill.b, show));
            meter?.Fetch(); bool sees = !first && Time.unscaledTime - WebMeter.At < 1.5f; if (!sees) Peek(p, cam.transform, first ? Looks : 3); if (hold && !first) look = 4; if (--look <= 0) { look = 4; to = Mathf.Lerp(Meter(p, cam.transform.forward), WebAir.ev, show); } if (first && Time.timeSinceLevelLoad > .5f) { ev = to; first = false; } float speed = to < ev ? 1.4f : 3f; ev = Mathf.Lerp(ev, to, 1 - Mathf.Exp(-speed * Time.deltaTime)); if (!float.IsNaN(fixedEv)) ev = fixedEv;
        }
        float show;

        // What a camera would measure looking this way, in stops, bent by the same curve as Daylight's: a night stays a night.
        static readonly AnimationCurve eyes = new AnimationCurve(new Keyframe(-6, -1.0f, 0, .3f), new Keyframe(0, 1.1f, .5f, .5f), new Keyframe(3, 3.1f, .72f, .72f), new Keyframe(7, 6.7f, .92f, .92f), new Keyframe(12, 11.7f, .97f, .97f), new Keyframe(16, 15.6f, 1, 1));
        public static float nits, bias = 0; public static bool hold;       // hold: something lies in front of the eye (the phone): do not go by the picture now
        // Two dozen looks into the room, a few a frame, more of them near the middle: what does each surface throw back? The mean is taken in stops, so that a window does not turn the room black.
        const int Looks = 24; readonly float[] seen = new float[Looks]; int turn; static readonly float[] order = new float[Looks];
        void Peek(Vector3 p, Transform eye, int n)
        {
            for (; n > 0; n--)
            {
                int i = turn++ % Looks; float r = Mathf.Sqrt((i + .5f) / Looks) * 34, a = i * 2.39996f; var d = eye.rotation * Quaternion.Euler(Mathf.Sin(a) * r * .8f + 4, Mathf.Cos(a) * r * 1.25f, 0) * Vector3.forward; float v; if (Physics.Raycast(p, d, out var h, 60, 1 << Layer.Ground | 1 << Layer.Prop | 1, QueryTriggerInteraction.Ignore)) v = Back(h.point + h.normal * .25f, h.normal) * .24f; else if (d.y > 0) v = VenueLights.Lum(Daylight.Sky); else v = Back(p + d * 5, Vector3.up) * .24f; seen[i] = Mathf.Log(Mathf.Max(v, .004f), 2);
            }
        }
        // What a white wall would throw back here, facing n.
        float Back(Vector3 p, Vector3 n) { if (bus != null && bus.volume != null && bus.volume.Has(p - bus.transform.position)) return Sum(bus, p, n, BusLight.Set(p - bus.transform.position), true); if (town != null && town.volume != null) return Sum(town, p, n, Where(p), false); return VenueLights.Lum(Daylight.Sky) * .3f; }
        float Meter(Vector3 p, Vector3 f)
        {
            float mean; if (!first && Time.unscaledTime - WebMeter.At < 1.5f) mean = WebMeter.Read; else { System.Array.Copy(seen, order, Looks); System.Array.Sort(order); float sum = 0; int from = Looks / 4, to_ = Looks - 2; for (int i = from; i < to_; i++) sum += order[i]; mean = sum / (to_ - from); } nits = Mathf.Pow(2, mean); float e = eyes.Evaluate(Mathf.Clamp(mean + 3, -6, 16)), extra = 0; var v = VenueLights.It;
            if (v != null) foreach (var a in v.airs) { if (a.volume == null) continue; var b = a.volume.GetComponent<BoxCollider>(); if (b != null && b.bounds.Contains(p)) { extra = VenueLights.Ev(a, House.State); break; } } return Mathf.Clamp(e - extra + bias - Daylight.compensation, .2f, 14.5f);
        }
        int Where(Vector3 p) { if (town.hall.Contains(p)) return 2; if (Site.Now != null && Site.Now.indoor != null) foreach (var b in Site.Now.indoor) if (b.Contains(p)) return 1; return 0; }
        static float Sum(WebLight w, Vector3 p, Vector3 f, int set, bool bus)
        {
            var q = p - w.transform.position; Vector4 a = w.volume.At(q, 0), x = w.volume.At(q, 1), y = w.volume.At(q, 2), z = w.volume.At(q, 3); float s = 0; for (int c = 0; c < 4; c++) { float k = bus ? BusLight.Power(set, c) : L[set * 4 + c].w; s += k * Mathf.Max(a[c] * .1f, a[c] + x[c] * f.x + y[c] * f.y + z[c] * f.z); } return s;
        }

        // Every camera has its own eye: the pass photographer's corner far below the world is always lit the same.
        void Before(ScriptableRenderContext c, Camera who)
        {
            bool studio = who.transform.position.y < -1000; float e = studio ? 8.6f : ev; if (who == cam) meter?.Ask(cam, e); Shader.SetGlobalVector(Ev, new Vector4(1 / (1.2f * Mathf.Pow(2, e)), e, 0, 0)); Shader.SetGlobalVector(Fli, studio ? new Vector4(95, 100, 108, 1) : Vector4.zero);
        }
    }
}
#endif
