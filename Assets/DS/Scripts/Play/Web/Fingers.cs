#if !DS_HDRP
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.UI;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace DS
{
    // Playing on glass: a stick wherever the left thumb lands, the view under the right one, a tap on people and things, and a few round buttons that only show when they do something.
    // Everything else in the game goes on believing in a mouse and a keyboard: this presses them.
    public class Fingers : MonoBehaviour
    {
        public static bool on; public static float feel = 1; Mouse mouse; Keyboard keys; RectTransform root, ring, knob; CanvasGroup stick; Canvas canvas; int walk = -1, view = -1, hand = -1, own = -1; Vector2 from, mark; float since, moved; bool ran;
        class Round { public string id; public Key key; public RectTransform at; public CanvasGroup g; public TMPro.TextMeshProUGUI sign, word; public int finger = -1; public bool show, hold; public System.Action did; public float r; } readonly List<Round> rounds = new List<Round>(); readonly HashSet<Key> down = new HashSet<Key>(), was = new HashSet<Key>(); Vector2 delta, pointer; bool press; static Sprite disc, circle;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)] static void Go() { var g = new GameObject("Fingers"); DontDestroyOnLoad(g); g.AddComponent<Fingers>(); }
        void OnEnable() { UnityEngine.InputSystem.EnhancedTouch.EnhancedTouchSupport.Enable(); }
        void Begin()
        {
            on = Ui.glass = Paw.glass = true; mouse = Mouse.current ?? InputSystem.AddDevice<Mouse>(); keys = Keyboard.current ?? InputSystem.AddDevice<Keyboard>(); disc = Disc(false); circle = Disc(true); var g = new GameObject("Glass", typeof(RectTransform)); g.transform.SetParent(transform, false); canvas = g.AddComponent<Canvas>(); canvas.renderMode = RenderMode.ScreenSpaceOverlay; canvas.sortingOrder = 90; var s = g.AddComponent<CanvasScaler>(); s.uiScaleMode = CanvasScaler.ScaleMode.ConstantPixelSize; root = (RectTransform)g.transform;
            ring = Put("stick", 128, circle, new Color(1, 1, 1, .34f)); knob = Put("knob", 58, disc, new Color(1, 1, 1, .42f)); stick = ring.gameObject.AddComponent<CanvasGroup>(); knob.SetParent(ring, false); stick.alpha = 0;
            Add("phone", Key.Tab, "messages", 30); Add("menu", Key.Escape, "settings", 21); Add("up", Key.Q, "back", 25); Add("use", Key.E, "hand", 35); Add("hello", Key.G, "wave", 25); Add("time", Key.T, "clock", 23); Add("run", Key.None, "run", 23); Add("second", Key.R, "2", 27); Add("nod", Key.Space, "3", 27); Add("work", Key.F, "case", 29); foreach (var r in rounds) if (r.id == "run") r.did = () => ran = !ran;
        }
        RectTransform Put(string n, float size, Sprite s, Color c) { var g = new GameObject(n, typeof(Image)); g.transform.SetParent(root, false); var i = g.GetComponent<Image>(); i.sprite = s; i.color = c; i.raycastTarget = false; var r = i.rectTransform; r.anchorMin = r.anchorMax = Vector2.zero; r.sizeDelta = Vector2.one * size; return r; }
        void Add(string id, Key k, string sign, float r) { var q = new Round { id = id, key = k, r = r }; q.at = Put(id, r * 2, disc, new Color(.06f, .06f, .06f, .46f)); var edge = Put("edge", r * 2, circle, new Color(1, 1, 1, .30f)); edge.SetParent(q.at, false); edge.anchorMin = Vector2.zero; edge.anchorMax = Vector2.one; edge.sizeDelta = Vector2.zero; edge.anchoredPosition = Vector2.zero; q.g = q.at.gameObject.AddComponent<CanvasGroup>(); q.g.alpha = 0; q.sign = Glyph.On(q.at, id, r); rounds.Add(q); }
        // A soft-edged disc, or only its rim.
        static Sprite Disc(bool rim) { const int N = 128; var t = new Texture2D(N, N, TextureFormat.RGBA32, true) { hideFlags = HideFlags.DontSave }; var p = new Color32[N * N]; for (int y = 0; y < N; y++) for (int x = 0; x < N; x++) { float d = new Vector2(x - N / 2f + .5f, y - N / 2f + .5f).magnitude, a = Mathf.Clamp01(N / 2f - 1 - d); if (rim) a *= Mathf.Clamp01(d - (N / 2f - 5)); p[x + y * N] = new Color32(255, 255, 255, (byte)(a * 255)); } t.SetPixels32(p); t.Apply(true, true); return Sprite.Create(t, new Rect(0, 0, N, N), Vector2.one / 2, 100); }

        float Unit => Mathf.Clamp(Mathf.Min(UnityEngine.Screen.width, UnityEngine.Screen.height) / 390f, .8f, 3.2f);      // sizes are those of a phone held sideways
        void Update()
        {
            var all = Finger.activeTouches; if (!on) { if (all.Count == 0) return; Begin(); } bool job = Jobs.Now != null, busy = Ui.Hold || Tour.world == null, live = !busy, legs = live || Happening.Open && Tour.world != null; float u = Unit; canvas.scaleFactor = u; delta = Vector2.zero; down.Clear(); foreach (var r in rounds) r.hold = false; Lay(job, live, u); Paw.born = false; Paw.finger = null;
            foreach (var f in all)
            {
                int id = f.touchId; var at = f.screenPosition; bool born = f.phase == UnityEngine.InputSystem.TouchPhase.Began, gone = f.phase == UnityEngine.InputSystem.TouchPhase.Ended || f.phase == UnityEngine.InputSystem.TouchPhase.Canceled;
                if (born) { var r = live || Phone.Up ? Under(at, u) : null; if (r != null) { r.finger = id; r.did?.Invoke(); } else if (job && live && Paw.On(at)) { own = id; Paw.born = true; } else if (Phone.Up && Ui.Busy) hand = id; else if (legs && at.x < UnityEngine.Screen.width * .42f && walk < 0 && (live || !Hud_(at))) { walk = id; from = at; } else if (live && view < 0) { view = id; mark = at; since = Time.unscaledTime; moved = 0; } }
                foreach (var r in rounds) if (r.finger == id) { r.hold = true; if (gone) r.finger = -1; }
                if (id == own) { Paw.finger = at; if (gone) own = -1; }
                if (id == hand) { pointer = at; press = !gone; if (gone) hand = -1; }
                if (id == walk) { var d = (at - from) / (52 * u); if (d.magnitude > 1.35f) from = at - d.normalized * (1.35f * 52 * u); Keys.thumb = Vector2.ClampMagnitude(d, 1) * Mathf.InverseLerp(.10f, .35f, d.magnitude); if (gone) { walk = -1; Keys.thumb = Vector2.zero; } }
                if (id == view) { var d = at - mark; mark = at; moved += d.magnitude; delta += d / u * (2.35f * feel); if (gone) { view = -1; if (live && moved < 14 * u && Time.unscaledTime - since < .32f) Tap(at, job); } }
            }
            if (walk >= 0 && !all.Any(f => f.touchId == walk) || !legs) { walk = -1; Keys.thumb = Vector2.zero; } if (view >= 0 && !all.Any(f => f.touchId == view)) view = -1; if (hand >= 0 && !all.Any(f => f.touchId == hand)) { hand = -1; press = false; } foreach (var r in rounds) if (r.finger >= 0 && !all.Any(f => f.touchId == r.finger)) r.finger = -1;
            stick.alpha = Mathf.MoveTowards(stick.alpha, walk >= 0 ? 1 : 0, Time.unscaledDeltaTime * 8); if (walk >= 0) { ring.anchoredPosition = from / u; knob.anchorMin = knob.anchorMax = Vector2.one / 2; knob.anchoredPosition = Keys.thumb * 46; }
            foreach (var r in rounds) { if (r.hold && r.key != Key.None) down.Add(r.key); r.at.localScale = Vector3.one * (r.hold ? .92f : 1); } if (ran && walk >= 0) down.Add(Key.LeftShift); if (job) { if (Keys.thumb.y > .4f) down.Add(Key.W); if (Keys.thumb.y < -.4f) down.Add(Key.S); if (Keys.thumb.x > .4f) down.Add(Key.D); if (Keys.thumb.x < -.4f) down.Add(Key.A); } foreach (var k in once) down.Add(k); once.Clear(); Send();
        }
        readonly List<Key> once = new List<Key>(); bool pressed; Vector2 sentAt;
        void Send()
        {
            if (!down.SetEquals(was)) { InputSystem.QueueStateEvent(keys, new KeyboardState(down.ToArray())); was.Clear(); was.UnionWith(down); }
            if (delta != Vector2.zero || lastDelta || press != pressed || (pointer - sentAt).sqrMagnitude > .1f) { var s = new MouseState { position = pointer, delta = delta }; if (press) s = s.WithButton(MouseButton.Left); InputSystem.QueueStateEvent(mouse, s); lastDelta = delta != Vector2.zero; pressed = press; sentAt = pointer; }
        }
        bool lastDelta;

        // Which buttons there are right now, and where: bottom right under the thumb, the two quiet ones in the upper corner.
        void Lay(bool job, bool live, float u)
        {
            var safe = UnityEngine.Screen.safeArea; float w = safe.xMax / u, h = safe.yMax / u, b = safe.yMin / u; bool tall = h > w, seat = Pilot.It != null && Pilot.It.seat != null, ready = Tour.world != null; foreach (var r in rounds)
            {
                bool s = false; Vector2 p = default; switch (r.id)
                {
                    case "phone": s = ready && !job && (live || Phone.Up) && Phone.battery > 0; p = Phone.Up ? new Vector2(w - 44, b + 44) : new Vector2(w - 46, b + 54); break;
                    case "menu": s = live && !job; p = new Vector2(w - 34, h - 34); break;
                    case "time": s = live && !job; p = new Vector2(w - 88, h - 34); break;
                    case "use": s = live && (job || Hands.prompt != null && !seat); p = new Vector2(w - 122, b + 76); break;
                    case "up": s = live && (seat || job); p = job ? new Vector2(w - 34, h - 34) : new Vector2(w - 116, b + 48); break;
                    case "hello": s = live && !job && !seat && Hands.facing == null && Someone(); p = new Vector2(w - 58, b + 122); break;
                    case "run": s = live && !job && !seat && walk >= 0; p = new Vector2(from.x / u, Mathf.Min(from.y / u + 98, h - 40)); break;
                    case "work": s = live && !job && Hands.duty != null; p = new Vector2(w - 196, b + 58); break;
                    case "second": s = job; p = new Vector2(w - 52, b + 52); break;
                    case "nod": s = job; p = new Vector2(w - 54, b + 124); break;
                }
                r.show = s; r.g.alpha = Mathf.MoveTowards(r.g.alpha, s ? r.id == "run" && ran ? 1 : .86f : 0, Time.unscaledDeltaTime * 7); r.at.anchoredPosition = p;
            }
        }
        float looked; bool someone; bool Someone() { if (Time.unscaledTime < looked) return someone; looked = Time.unscaledTime + .3f; var c = Pilot.It.cam; someone = Lives.It.bodies.Values.Any(a => a.isActiveAndEnabled && a.head != null && a.who.act != "sleep" && (a.head.position - c.position).magnitude is var m && m < 6 && m > 2.4f && Vector3.Dot((a.head.position - c.position) / m, c.forward) > .8f); return someone; }
        Round Under(Vector2 at, float u) { Round best = null; float d = 0; foreach (var r in rounds) { if (!r.show) continue; float m = (at / u - r.at.anchoredPosition).magnitude - r.r; if (m < 9 && (best == null || m < d)) { best = r; d = m; } } return best; }

        // A tap means what lies under it: somebody's face, a door, a chair. Nothing there: what the words on the screen say.
        static readonly Collider[] hits = new Collider[48];
        void Tap(Vector2 at, bool job)
        {
            if (job) { once.Add(Key.E); return; } var p = Pilot.It; if (p == null || Pilot.locked) return; if (EventSystem.current != null && Hud_(at)) return; var ray = Camera.main.ScreenPointToRay(at); var eye = ray.origin; if (Doings.Now != null) { once.Add(Key.E); return; }
            Actor who = null; float best = .975f; foreach (var a in Lives.It.bodies.Values) { if (!a.isActiveAndEnabled || a.head == null || a.who.act == "sleep") continue; foreach (var y in new[] { 0f, .35f, .7f }) { var v = a.head.position - Vector3.up * y - eye; float m = v.magnitude; if (m > 3.6f) continue; float d = Vector3.Dot(v / m, ray.direction); if (d > best && !Physics.Linecast(eye, a.head.position, 1 << Layer.Ground | 1 << Layer.Prop, QueryTriggerInteraction.Ignore)) { best = d; who = a; } } } if (who != null) { FindAnyObjectByType<Hands>().Talk(who.who); return; }
            IUse thing = null; best = .94f; int n = Physics.OverlapSphereNonAlloc(eye, 2.6f, hits, 1 << Layer.Use, QueryTriggerInteraction.Collide); for (int i = 0; i < n; i++) { var q = hits[i].GetComponentInParent<IUse>(); if (q == null || !q.Can) continue; float d = Vector3.Dot((q.Point - eye).normalized, ray.direction); if (d > best) { best = d; thing = q; } } if (thing != null) { thing.Use(); return; }
            if (p.seat == null && Physics.Raycast(ray, out var h, 3.2f, 1 << Layer.Ground | 1 << Layer.Prop | 1, QueryTriggerInteraction.Ignore)) { Spot seat = null; float near = .75f; Act act = null; foreach (var s in Spot.All) { if (s.user != null || s.pose == "play") continue; float d = Vector3.Distance(s.transform.position + Vector3.up * .35f, h.point); if (d > near) continue; var l = Doings.At(s); if (l.Count == 0) continue; near = d; seat = s; act = l[0]; } if (seat != null) { Doings.Begin(act, seat); return; } }
            if (Hands.prompt != null) { once.Add(Key.E); return; } if (p.seat == null && Physics.Raycast(ray, out var g, 14, 1 << Layer.Ground | 1 << Layer.Prop | 1, QueryTriggerInteraction.Ignore) && g.normal.y > .6f) p.GoTo(g.point);      // the bare floor: walk there
        }
        static readonly List<RaycastResult> under = new List<RaycastResult>(); static bool Hud_(Vector2 at) { under.Clear(); EventSystem.current.RaycastAll(new PointerEventData(EventSystem.current) { position = at }, under); return under.Count > 0; }
    }

    // The little pictures on the round buttons, drawn with a few strokes so that they need no font.
    static class Glyph
    {
        public static TMPro.TextMeshProUGUI On(RectTransform at, string id, float r)
        {
            void Line(params float[] p) { for (int i = 0; i + 3 < p.Length; i += 2) { Vector2 a = new Vector2(p[i], p[i + 1]) * r, b = new Vector2(p[i + 2], p[i + 3]) * r; var g = new GameObject("line", typeof(Image)); g.transform.SetParent(at, false); var m = g.GetComponent<Image>(); m.color = new Color(1, .98f, .94f, .92f); m.raycastTarget = false; var q = m.rectTransform; q.sizeDelta = new Vector2((b - a).magnitude + 1.8f, 1.9f); q.anchoredPosition = (a + b) / 2; q.localRotation = Quaternion.Euler(0, 0, Mathf.Atan2(b.y - a.y, b.x - a.x) * Mathf.Rad2Deg); } }
            void Arc(float x, float y, float s, float a0, float a1, int n = 10) { var p = new float[(n + 1) * 2]; for (int i = 0; i <= n; i++) { float a = Mathf.Lerp(a0, a1, i / (float)n) * Mathf.Deg2Rad; p[i * 2] = x + Mathf.Cos(a) * s; p[i * 2 + 1] = y + Mathf.Sin(a) * s; } Line(p); }
            switch (id)
            {
                case "phone": Line(-.26f, -.5f, .26f, -.5f, .26f, .5f, -.26f, .5f, -.26f, -.5f); Line(-.08f, -.38f, .08f, -.38f); break;
                case "menu": Line(-.4f, .24f, .4f, .24f); Line(-.4f, 0, .4f, 0); Line(-.4f, -.24f, .4f, -.24f); break;
                case "time": Arc(0, 0, .46f, 0, 360, 16); Line(0, .28f, 0, 0, .2f, -.12f); break;
                case "up": Line(-.34f, -.02f, 0, .34f, .34f, -.02f); Line(0, .3f, 0, -.42f); break;
                case "use": Arc(0, -.12f, .30f, 180, 360, 10); Line(-.30f, -.12f, -.30f, .22f); Line(-.10f, -.02f, -.10f, .44f); Line(.10f, -.02f, .10f, .40f); Line(.30f, -.12f, .30f, .28f); break;
                case "hello": Arc(-.12f, .02f, .34f, 60, 330, 12); Line(-.32f, -.3f, -.44f, -.5f); Arc(.02f, .02f, .5f, -28, 28, 6); break;
                case "run": Line(-.34f, .3f, -.02f, 0, -.34f, -.3f); Line(.04f, .3f, .36f, 0, .04f, -.3f); break;
                case "second": Line(-.2f, .3f, -.2f, -.3f); Line(.2f, .3f, .2f, -.3f); break;
                case "work": Line(-.44f, -.32f, .44f, -.32f, .44f, .18f, -.44f, .18f, -.44f, -.32f); Line(-.16f, .18f, -.16f, .36f, .16f, .36f, .16f, .18f); Line(-.44f, -.04f, .44f, -.04f); break;
                case "nod": Line(-.3f, .14f, 0, -.16f, .3f, .14f); break;
            }
            return null;
        }
    }
}
#endif
