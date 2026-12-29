using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif
using UnityEngine.UI;

namespace DS
{
    public struct Skin { public Color bg, panel, lift, ink, soft, line; public bool dark; }

    // The phone. An invented thing with an invented system. It draws itself into Phone.Screen; Phone.prefab shows that on a piece of glass.
    // Here: power, signal, what comes in, which page is open, and fingers. The pages are in PhoneApps*.cs.
    public class Phone : MonoBehaviour
    {
        public const float W = 390, H = 844; const float Unit = .01f; const int Lay = 5;
        public static Phone It; public static RenderTexture Screen; public static PhoneBody body;
        public static bool Up { get; private set; }
        public static bool locked = true, charging, plane, data = true, hush, autoStory = true; public static float battery = .41f, bright = .9f; public static int night; public static Net joined;      // night: 0 by the hour, 1 always dark, 2 always light

        // Hooks. Story takes over answers and calls by returning true.
        public static Func<Thread, string, bool> Answer; public static Func<string, bool> Dial; public static Func<string, Texture> Portrait; public static Func<Thread, List<(string text, bool call, Action did)>> Suggest; public static Action<Thread> Reading; public static Action EveryMinute;
        public static event Action<Thread, Sms> Sent; public static event Action<string> WalkTo, Photographed; public static event Action<string, int, float> Called;                             // Called: who, seconds, how it went -1..1

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Clear() { It = null; Screen = null; body = null; Up = false; locked = true; charging = plane = hush = false; data = autoStory = true; battery = .41f; joined = null; Answer = null; Dial = null; Portrait = null; Suggest = null; Reading = null; EveryMinute = null; Sent = null; WalkTo = null; Photographed = null; Called = null; }

        public static int Now => Tour.world?.t ?? 0;
        public static int Bars { get { var p = Spot; return plane || p == null ? 0 : Pocket.Bars(p.id, p.zone); } }
        static Place Spot => Tour.world?.places?[Tour.me?.place];
        public static bool Wifi { get { var p = Spot; return !plane && joined != null && p != null && joined.reach(p.id, p.zone); } }
        public static bool Online => battery > 0 && (Wifi || data && Bars > 0);
        public static bool Knows(string place) => Pocket.found.Contains(place);
        public static bool KnowsA(string tag) => Tour.world != null && Tour.world.places.With(tag).Any(p => p.zone != "bus" && (Pocket.found.Contains(p.id) || Pocket.told.Contains(p.id)));
        public static void Learn(string place, bool told = false) { if (place != null) (told ? Pocket.told : Pocket.found).Add(place); }

        internal Skin s; internal RectTransform page; internal Camera cam; Canvas canvas; RectTransform over, bar; Image dim, off, homeBar, cell; Image[] rungs; TextMeshProUGUI clock, wifiSign, share; readonly List<App> stack = new List<App>(); readonly List<Sms> waiting = new List<Sms>();
        PhoneRay ray; PointerEventData finger; readonly List<RaycastResult> hits = new List<RaycastResult>(); bool dirty; int minute = -1; float lastDraw, lockedAt = -1; Coroutine banner; internal readonly Dictionary<string, int> late = new Dictionary<string, int>(); internal int synced = -1; readonly System.Random rng = new System.Random(5);

        // ---- life
        public static Phone Make()
        {
            if (It != null) return It; K.Load(); var g = new GameObject("Phone"); DontDestroyOnLoad(g); g.layer = Lay; g.transform.position = new Vector3(0, -3000, 0); It = g.AddComponent<Phone>(); It.Build(); return It;
        }

        void Build()
        {
            Screen = new RenderTexture(Res.browser ? 720 : 1080, Res.browser ? 1558 : 2337, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB) { name = "Phone.Screen", useMipMap = true, autoGenerateMips = Res.browser, filterMode = FilterMode.Trilinear, anisoLevel = 8 }; Screen.Create();
            var cg = new GameObject("lens"); cg.transform.SetParent(transform, false); cg.transform.localPosition = new Vector3(0, 0, -5); cam = cg.AddComponent<Camera>(); cam.orthographic = true; cam.orthographicSize = H * Unit / 2; cam.nearClipPlane = 1; cam.farClipPlane = 10; cam.targetTexture = Screen; cam.cullingMask = 1 << Lay; cam.clearFlags = CameraClearFlags.SolidColor; cam.backgroundColor = Color.black; cam.depth = -50; cam.enabled = false;
#if DS_HDRP
            var hd = cg.AddComponent<HDAdditionalCameraData>(); hd.customRender += Render;
#endif
            var c = new GameObject("face", typeof(RectTransform)); c.layer = Lay; c.transform.SetParent(transform, false); canvas = c.AddComponent<Canvas>(); canvas.renderMode = RenderMode.WorldSpace; canvas.worldCamera = cam; canvas.additionalShaderChannels = AdditionalCanvasShaderChannels.TexCoord1 | AdditionalCanvasShaderChannels.TexCoord2 | AdditionalCanvasShaderChannels.TexCoord3 | AdditionalCanvasShaderChannels.Normal | AdditionalCanvasShaderChannels.Tangent; var r = (RectTransform)c.transform; r.sizeDelta = new Vector2(W, H); r.localScale = Vector3.one * Unit; ray = c.AddComponent<PhoneRay>(); ray.lens = cam;
            page = K.Full(r, "page"); over = K.Full(r, "over"); bar = K.Full(r, "bar"); clock = K.Text(bar, "", K.OsB, 16, Color.white, 30, 15, 80, 22, TextAlignmentOptions.Left, false);
            wifiSign = K.Icon(bar, "wifi", 18, Color.white, 296, 17); rungs = new Image[4]; for (int i = 0; i < 4; i++) rungs[i] = K.Fill(bar, Color.white, 270 + i * 5.5f, 31 - 4 - i * 2.8f, 3.6f, 4 + i * 2.8f, 1);
            K.Ring(bar, Color.white, 323, 18, 27, 14, 4, 1.4f); K.Fill(bar, Color.white, 351, 22.5f, 2, 5, 1); cell = K.Fill(bar, Color.white, 325.5f, 20.5f, 22, 9, 2); share = K.Text(bar, "", K.OsB, 11, Color.white, 323, 32, 27, 12, TextAlignmentOptions.Center, false);
            homeBar = K.Fill(bar, Color.white, W / 2 - 62, H - 12, 124, 4.5f, 2); var grip = K.Box(bar, "grip", W / 2 - 90, H - 26, 180, 26); K.Press(grip, Home, Color.clear);
            var crack = K.Art(r, "crack", Color.white.A(.7f), 0, 0, 92, 92).rectTransform; crack.anchorMin = crack.anchorMax = new Vector2(1, 0); crack.pivot = Vector2.one; crack.anchoredPosition = Vector2.zero; crack.localRotation = Quaternion.Euler(0, 0, -90); dim = K.Paint(K.Full(r, "dim"), Color.clear); off = K.Paint(K.Full(r, "off"), Color.black); K.Ring(r, Color.black, -1, -1, W + 2, H + 2, 46, 3.5f);      // the picture ends inside the picture, so its edge is smooth
            finger = new PointerEventData(EventSystem.current); stack.Add(new AppHome { ph = this }); Ev.Message += Arrive; Ev.Cue += Cue; Ev.Entered += Entered; Tour.Ready += Begin; if (Tour.world != null) Begin(); Redraw();
        }
        void OnDestroy() { Ev.Message -= Arrive; Ev.Cue -= Cue; Ev.Entered -= Entered; Tour.Ready -= Begin; if (Screen != null) Screen.Release(); }

        void Begin()
        {
            Pocket.Clear(); stack.RemoveRange(1, stack.Count - 1); locked = true; waiting.Clear(); late.Clear(); if (Tour.road != null) autoStory = false; Pocket.Fill(Tour.world, Tour.me); joined = Pocket.nets.FirstOrDefault(n => n.known); minute = Now; if (autoStory) PhoneStory.Past(this); foreach (var i in Tour.world.sheet.items) late[i.id] = i.late; synced = Now; if (Tour.me.place != null) Learn(Tour.me.place); if (Tour.road != null) StoryLink.Begin(Tour.road); dirty = true;
        }

        // HDRP is asked for nothing here: one pass, no lighting, no post, straight into the texture.
#if DS_HDRP
        static ShaderTagId[] tags;
        void Render(ScriptableRenderContext ctx, HDCamera hc)
        {
            tags ??= new[] { new ShaderTagId("SRPDefaultUnlit") }; if (!cam.TryGetCullingParameters(out var p)) return; var cull = ctx.Cull(ref p); ctx.SetupCameraProperties(cam); var cmd = CommandBufferPool.Get("Phone"); cmd.SetRenderTarget(Screen); cmd.ClearRenderTarget(true, true, Color.black);
            var d = new UnityEngine.Rendering.RendererUtils.RendererListDesc(tags, cull, cam) { renderQueueRange = RenderQueueRange.all, sortingCriteria = SortingCriteria.CommonTransparent, layerMask = 1 << Lay }; cmd.DrawRendererList(ctx.CreateRendererList(d)); cmd.GenerateMips(Screen); ctx.ExecuteCommandBuffer(cmd); CommandBufferPool.Release(cmd); ctx.Submit();
        }
#endif

        // ---- up, down, pages
        public static void Raise(string app = null)
        {
            var p = Make(); if (Up) { if (app != null) p.Open(app); return; } Up = true; Ev.Sound?.Invoke("phone_up"); bool longAgo = p.lockedAt < 0 || Now - p.lockedAt > 3; if (app != null) { locked = false; p.Open(app); } else { if (longAgo || Pocket.notices.Count > 0) locked = true; p.Redraw(); }
        }
        public static void Lower() { if (!Up) return; Up = false; It.lockedAt = Now; Ev.Sound?.Invoke("phone_down"); if (EventSystem.current != null) EventSystem.current.SetSelectedGameObject(null); It.dirty = true; }
        internal App Top => locked ? lockPage : stack[stack.Count - 1]; readonly AppLock lockPage = new AppLock();
        public void Open(string app, Action<App> set = null)
        {
            locked = false; App a = app switch { "messages" => new AppMessages(), "sheet" => new AppSheet(), "map" => new AppMap(), "calls" => new AppCalls(), "bank" => new AppBank(), "photos" => new AppPhotos(), "music" => new AppMusic(), "settings" => new AppSettings(), _ => null }; while (stack.Count > 1) stack.RemoveAt(1); if (a != null) { stack.Add(a); set?.Invoke(a); } Pocket.notices.RemoveAll(n => n.app == app && n.thread == null); Redraw(true);
        }
        public void OpenThread(string id) => Open("messages", a => ((AppMessages)a).open = Pocket.Get(id));
        public void Home() { if (locked) { Unlock(); return; } if (stack.Count == 1) { Lower(); return; } while (stack.Count > 1) stack.RemoveAt(1); Redraw(true); }
        public void Unlock() { if (battery <= 0) return; locked = false; Ev.Sound?.Invoke("phone_unlock"); Redraw(true); }
        // One step back. False when there is nothing left to go back from.
        public bool Back() { if (locked) return false; if (Top.Back()) { Redraw(true); return true; } if (stack.Count > 1) { stack.RemoveAt(stack.Count - 1); Redraw(true); return true; } return false; }

        internal void Redraw(bool fresh = false)
        {
            if (page == null) return; var a = Top; a.ph = this; a.typing = Ui.Typing && !fresh; float keep = !fresh && a.scroll != null ? a.scroll.content.anchoredPosition.y : -1; K.Empty(page); s = Theme(); a.at = K.Full(page, "app"); a.scroll = null; a.Draw(); Status(); dirty = true;
            if (keep >= 0 && a.scroll != null && a.keepScroll) a.scroll.content.anchoredPosition = new Vector2(0, Mathf.Clamp(keep, 0, Mathf.Max(0, a.scroll.content.sizeDelta.y - a.scroll.viewport.rect.height)));
            if (fresh) { var g = K.Group(a.at); g.alpha = 0; StartCoroutine(Appear(g)); } if (Ui.pad && Up) StartCoroutine(First());
        }
        static IEnumerator Appear(CanvasGroup g) { for (float t = 0; t < 1 && g != null; t += Time.unscaledDeltaTime / .13f) { g.alpha = t; yield return null; } if (g != null) g.alpha = 1; }
        IEnumerator First() { yield return null; var t = Top.at != null ? Top.at.GetComponentsInChildren<Tap>().FirstOrDefault(x => x.interactable) : null; if (t != null && EventSystem.current != null) EventSystem.current.SetSelectedGameObject(t.gameObject); }

        public static bool Dark { get { if (night > 0) return night == 1; int h = Now / 60 % 24; return h < 8 || h >= 19; } }
        static Skin Theme() => Dark ? new Skin { dark = true, bg = Color.black, panel = K.Hex("16181B"), lift = K.Hex("26292D"), ink = K.Hex("F1F3F2"), soft = K.Hex("9BA2A6"), line = K.Hex("2A2E32") } : new Skin { bg = K.Hex("F3F5F6"), panel = Color.white, lift = K.Hex("E1E6E8"), ink = K.Hex("14181B"), soft = K.Hex("5F676D"), line = K.Hex("D7DDE0") };

        void Status()
        {
            bool glass = Top.Glass; var ink = glass || s.dark ? Color.white : s.ink; clock.text = locked ? "" : M.Clock(Now); clock.color = ink; int b = Bars; for (int i = 0; i < 4; i++) rungs[i].color = ink.A(i < b ? 1 : .28f);
            foreach (var g in bar.GetComponentsInChildren<Image>()) if (g != cell && g != homeBar && Array.IndexOf(rungs, g) < 0 && g.color.a > 0 && g.name != "wash" && g.name != "grip") g.color = ink.A(.75f);
            wifiSign.text = K.Sign(plane ? "plane" : "wifi"); wifiSign.color = ink.A(plane || Wifi ? 1 : .22f); cell.rectTransform.sizeDelta = new Vector2(Mathf.Max(1.5f, 22 * battery), 9); cell.color = charging ? K.Green : battery < .2f ? K.Red : ink; share.text = Mathf.CeilToInt(battery * 100).ToString(); share.color = Color.clear; homeBar.color = ink.A(.9f);
            off.color = battery <= 0 ? Color.black : Color.clear; dim.color = Color.black.A((1 - bright) * .72f);
        }

        // ---- every frame
        void Update()
        {
            if (Tour.world != null) { if (minute < 0) minute = Now; int n = 0; while (minute < Now && n++ < 600) { minute++; Minute(); } if (n > 0) { Status(); if (Up || locked) Top.Minute(); dirty = true; } }
            if (Up) { Top.Tick(); dirty = true; Touch(); if (Ui.pad) Follow(); }
        }
        void LateUpdate() { bool now = dirty && (Up || Time.unscaledTime - lastDraw > .5f); cam.enabled = now; if (now) { lastDraw = Time.unscaledTime; dirty = false; } }

        void Minute()
        {
            float use = Up ? .0011f : .00034f; if (Wifi) use *= .8f; if (Bars == 0 && !plane) use *= 1.7f; float was = battery; battery = Mathf.Clamp01(battery + (charging ? .011f : -use * (.4f + bright * .6f)));            // hunting for signal eats a battery
            if (was >= .2f && battery < .2f) Tell("settings", Say.T("Battery", "Batterie"), Say.T("20% left. It is a long day.", "Il reste 20 %. La journée est longue.")); if (was >= .05f && battery < .05f) Tell("settings", Say.T("Battery", "Batterie"), Say.T("5% left.", "Il reste 5 %."));
            if (was > 0 && battery <= 0) { Ev.Sound?.Invoke("phone_dead"); if (Up) Lower(); } if (battery <= 0) return;
            if (autoStory) PhoneStory.Minute(this); EveryMinute?.Invoke(); if (Online) { if (waiting.Count > 0) { var l = waiting.OrderBy(m => m.t).ToList(); waiting.Clear(); StartCoroutine(Flood(l)); } Sync(); }
        }
        // Coming back up the stairs: everything that was waiting arrives at once.
        IEnumerator Flood(List<Sms> l) { foreach (var m in l) { Put(m, true); yield return new WaitForSecondsRealtime(.28f); } }

        void Sync()
        {
            foreach (var i in Tour.world.sheet.items) { late.TryGetValue(i.id, out int was); if (was == i.late) continue; late[i.id] = i.late; if (i.title != "" && i.End > Tour.world.Minute && i.Wants(Tour.me)) Tell("sheet", "Day Sheet", Say.T($"{Words.Title(i)} moved to {M.Clock(i.Start)}. It was {M.Clock(i.at + was)}.", $"{Words.Title(i)} : {M.Clock(i.Start)} au lieu de {M.Clock(i.at + was)}.")); }
            synced = Now;
        }
        public int StartOf(Item i) => i.at + (late.TryGetValue(i.id, out int l) ? l : 0);

        void Cue(Item i) { if (i.id == "drive_in" || i.id == "drive" && Jobs.Now != null) return; if (i.title != "" && Tour.me != null && i.Wants(Tour.me)) Tell("sheet", "Day Sheet", Say.T($"Now: {Words.Title(i)}. {Words.Place(i.place)}.", $"Maintenant : {Words.Title(i)}. {Words.Place(i.place)}.")); }
        void Entered(string p) { Learn(p); Status(); dirty = true; }

        // ---- messages
        void Arrive(Sms m) { if (m.t == 0) m.t = Now; if (!Online && !m.mine) { waiting.Add(m); return; } Put(m, true); }
        internal void Put(Sms m, bool ring)
        {
            m.text = K.Clean(m.text); var th = Pocket.Get(Pocket.Box(m.from)); int at = th.all.Count; while (at > 0 && th.all[at - 1].t > m.t) at--; th.all.Insert(at, m); if (m.mine) { Touched(); return; } th.typing = false; bool open = Up && !locked && Top is AppMessages a && a.open == th;
            if (open) m.read = true; else { string who = Pinged(th, m); if (ring) Ring(who, m.text, () => OpenThread(th.id)); }
            Touched();
        }
        internal string Pinged(Thread th, Sms m) { string who = th.group ? Pocket.NameOf(Pocket.Sender(m.from)) + ", " + th.name : th.name; Pocket.notices.Add(new Ping { app = "messages", thread = th.id, title = who, text = m.text, t = m.t }); return who; }
        public void Tell(string app, string title, string text) { Pocket.notices.Add(new Ping { app = app, title = title, text = text, t = Now }); Ring(title, text, () => Open(app)); Touched(); }
        void Touched() { if (Up || locked) Redraw(); dirty = true; }
        void Ring(string title, string text, Action go)
        {
            if (!hush) Ev.Sound?.Invoke("phone_buzz"); if (!Up) { if (!hush) Hud.Buzz(); return; } if (locked) return; if (banner != null) StopCoroutine(banner); banner = StartCoroutine(Drop(title, text, go));
        }
        IEnumerator Drop(string title, string text, Action go)
        {
            K.Empty(over); var r = K.Box(over, "banner", 10, 52, W - 20, 66); K.Paint(r, s.dark ? s.lift : s.ink, 16); K.Text(r, title, K.OsB, 15, Color.white, 16, 11, W - 60, 20, TextAlignmentOptions.TopLeft, false); K.Text(r, text, K.Os, 15, Color.white.A(.82f), 16, 33, W - 60, 22, TextAlignmentOptions.TopLeft, false); K.Press(r, () => { K.Empty(over); go(); }, Color.white.A(.12f), 16);
            for (float t = 0; t < 1; t += Time.unscaledDeltaTime / .2f) { r.anchoredPosition = new Vector2(10, Mathf.Lerp(90, -52, 1 - (1 - t) * (1 - t))); yield return null; } r.anchoredPosition = new Vector2(10, -52); yield return new WaitForSecondsRealtime(3.6f); if (r != null) K.Empty(over);
        }

        // The player answers. Then somebody, somewhere, reads it, and maybe writes back.
        public void Send(Thread th, string text)
        {
            text = text?.Trim(); if (string.IsNullOrEmpty(text) || th == null) return; var last = th.all.LastOrDefault(x => !x.mine); var m = new Sms { from = th.id, text = text, t = Now, mine = true, read = Online }; if (last != null) last.replies = null; th.all.Add(m); Ev.Sound?.Invoke("phone_send"); Sent?.Invoke(th, m); Redraw(); if (Answer != null && Answer(th, text)) return; StartCoroutine(TheyAnswer(th, last?.text, text));
        }
        IEnumerator TheyAnswer(Thread th, string theirs, string mine)
        {
            var me = Tour.me; if (autoStory && th.id == "partner" && me != null) me.home.partnerMood = M.Clamp(me.home.partnerMood + (mine.Length > 24 ? .09f : .04f)); yield return new WaitForSecondsRealtime(2.5f + (float)rng.NextDouble() * 5); while (!Online) yield return new WaitForSecondsRealtime(1); th.seen = Now; Touched();
            if (th.id == "bank" || th.id == "tm" && rng.NextDouble() < .5) yield break; yield return new WaitForSecondsRealtime(1.5f + (float)rng.NextDouble() * 4); th.typing = true; Touched(); string got = null; string who = th.group ? PhoneStory.Someone(th.id, rng) : th.id;
            if (Mind.It != null && Mind.It.Awake) { bool back = false; Mind.It.Text(who, $"They wrote: \"{theirs}\". The answer they just got: \"{mine}\". Write their next text.", t => { got = t; back = true; }); for (float t = 0; !back && t < 25; t += .2f) yield return new WaitForSecondsRealtime(.2f); }
            if (string.IsNullOrEmpty(got)) { yield return new WaitForSecondsRealtime(1.5f + (float)rng.NextDouble() * 2.5f); got = PhoneStory.Reply(th.id, mine, rng); } th.typing = false; if (got == null) { Touched(); yield break; } Arrive(new Sms { from = th.group ? th.id + ":" + who : th.id, text = got, t = Now });
        }
        internal static void Read(Thread th) { Reading?.Invoke(th); foreach (var m in th.all) m.read = true; Pocket.notices.RemoveAll(n => n.thread == th.id); }

        // ---- calls
        public void CallUp(string id)
        {
            Pocket.calls.Insert(0, (id, Now, true, false, 0)); if (Dial != null && Dial(id)) return; Open("calls", a => ((AppCalls)a).Start(id));
        }
        internal static void Done(string id, int seconds, float went) => Called?.Invoke(id, seconds, went);
        internal static void Walk(string id) => WalkTo?.Invoke(id);

        // ---- the camera: the phone goes away, the frame stays
        public void Shoot() { StartCoroutine(Shot()); }
        IEnumerator Shot()
        {
            string dir = System.IO.Path.Combine(Application.persistentDataPath, "Photos"), f = System.IO.Path.Combine(dir, $"d{Tour.world?.Day ?? 0}_{M.Clock(Now).Replace(":", "")}_{Pocket.photos.Count}.jpg"); Ui.Hide(true); yield return null; yield return null; Eye.file = f; Ev.Sound?.Invoke("shutter"); yield return new WaitForSecondsRealtime(.12f); Ui.Hide(false); Hud.Flash(); for (int i = 0; i < 40 && !System.IO.File.Exists(f); i++) yield return new WaitForSecondsRealtime(.05f); Pocket.photos.Add(f); Photographed?.Invoke(f);
        }

        // ---- fingers. The mouse is on the big screen, the page is on a small one far away: this carries one to the other.
        GameObject pressed; bool drags; Vector2 was;
        void Touch()
        {
            if (body == null || Ui.pad || Mouse.current == null || !Ui.PhoneHasPointer) { if (hover != null) Leave(); return; } var m = Mouse.current; bool on = body.Point(m.position.ReadValue(), out var uv); var at = new Vector2(uv.x * Screen.width, uv.y * Screen.height); if (EventSystem.current == null) return;
            finger.delta = at - was; was = at; finger.position = at; finger.scrollDelta = m.scroll.ReadValue() * .12f; finger.button = PointerEventData.InputButton.Left; var hit = on ? Under(at) : default; finger.pointerCurrentRaycast = hit; var go = hit.gameObject;
            var over = go != null ? ExecuteEvents.GetEventHandler<IPointerEnterHandler>(go) : null; if (over != hover) { Leave(); hover = over; if (hover != null) ExecuteEvents.Execute(hover, finger, ExecuteEvents.pointerEnterHandler); } if (go != null && finger.scrollDelta.sqrMagnitude > 0) ExecuteEvents.ExecuteHierarchy(go, finger, ExecuteEvents.scrollHandler);
            if (m.leftButton.wasPressedThisFrame && on)
            {
                finger.pressPosition = at; finger.pointerPressRaycast = hit; finger.eligibleForClick = true; finger.dragging = false; finger.useDragThreshold = true; finger.clickCount = 1; var sel = ExecuteEvents.GetEventHandler<ISelectHandler>(go); if (sel != EventSystem.current.currentSelectedGameObject) EventSystem.current.SetSelectedGameObject(null, finger);
                pressed = go != null ? ExecuteEvents.ExecuteHierarchy(go, finger, ExecuteEvents.pointerDownHandler) ?? ExecuteEvents.GetEventHandler<IPointerClickHandler>(go) : null; finger.pointerPress = pressed; finger.rawPointerPress = go; finger.pointerDrag = go != null ? ExecuteEvents.GetEventHandler<IDragHandler>(go) : null; if (finger.pointerDrag != null) ExecuteEvents.Execute(finger.pointerDrag, finger, ExecuteEvents.initializePotentialDrag);
            }
            if (m.leftButton.isPressed && finger.pointerDrag != null)
            {
                if (!finger.dragging && (at - finger.pressPosition).magnitude > 14) { finger.dragging = true; ExecuteEvents.Execute(finger.pointerDrag, finger, ExecuteEvents.beginDragHandler); if (pressed != null && pressed != finger.pointerDrag) { ExecuteEvents.Execute(pressed, finger, ExecuteEvents.pointerUpHandler); finger.eligibleForClick = false; pressed = null; } } if (finger.dragging) ExecuteEvents.Execute(finger.pointerDrag, finger, ExecuteEvents.dragHandler);
            }
            if (m.leftButton.wasReleasedThisFrame)
            {
                if (pressed != null) { ExecuteEvents.Execute(pressed, finger, ExecuteEvents.pointerUpHandler); var click = go != null ? ExecuteEvents.GetEventHandler<IPointerClickHandler>(go) : null; if (finger.eligibleForClick && click == pressed) ExecuteEvents.Execute(click, finger, ExecuteEvents.pointerClickHandler); } if (finger.dragging && finger.pointerDrag != null) ExecuteEvents.Execute(finger.pointerDrag, finger, ExecuteEvents.endDragHandler); finger.dragging = false; finger.pointerDrag = null; pressed = null;
            }
        }
        GameObject hover; void Leave() { if (hover != null) ExecuteEvents.Execute(hover, finger, ExecuteEvents.pointerExitHandler); hover = null; }
        RaycastResult Under(Vector2 at)
        {
            Graphic top = null; int depth = -1; var l = GraphicRegistry.GetRaycastableGraphicsForCanvas(canvas);
            for (int i = 0; i < l.Count; i++) { var g = l[i]; if (!g.raycastTarget || g.canvasRenderer.cull || g.depth <= depth) continue; if (!RectTransformUtility.RectangleContainsScreenPoint(g.rectTransform, at, cam) || !g.Raycast(at, cam)) continue; top = g; depth = g.depth; }
            return top == null ? default : new RaycastResult { gameObject = top.gameObject, module = ray, screenPosition = at, worldPosition = cam.ScreenToWorldPoint(new Vector3(at.x, at.y, 5)), worldNormal = Vector3.back };
        }
        // With a pad, the page follows what is selected.
        void Follow()
        {
            var a = Top; var sel = EventSystem.current != null ? EventSystem.current.currentSelectedGameObject : null; if (a.scroll == null || sel == null || !sel.transform.IsChildOf(a.scroll.content)) return; var r = (RectTransform)sel.transform; var c = a.scroll.content; float y = -(c.InverseTransformPoint(r.TransformPoint(new Vector3(0, r.rect.yMax))).y), h = r.rect.height, v = a.scroll.viewport.rect.height, now = c.anchoredPosition.y, want = Mathf.Clamp(now, y + h + 20 - v, Mathf.Max(0, y - 20));
            c.anchoredPosition = new Vector2(0, Mathf.Lerp(now, Mathf.Clamp(want, 0, Mathf.Max(0, c.sizeDelta.y - v)), Time.unscaledDeltaTime * 14));
        }
    }

    // Never answers a cast itself; it only lends its camera to the events made above.
    public class PhoneRay : BaseRaycaster { public Camera lens; public override Camera eventCamera => lens; public override void Raycast(PointerEventData e, List<RaycastResult> l) { } }
}
