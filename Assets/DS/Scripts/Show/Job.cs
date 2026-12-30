using System;
using System.Collections.Generic;
using DS.Sim;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;
using Social = DS.Sim.Social;

namespace DS
{
    // Hands: the same few gestures for every job, on mouse and keys or on a pad.
    public static class Paw
    {
        public static Auto bot;      // the tests: somebody else's hands
        static Mouse M_ => Mouse.current; static Keyboard K => Keyboard.current; static Gamepad P => Gamepad.current;
        public static Vector2 Look => bot != null ? bot.look : (M_ != null ? M_.delta.ReadValue() * .075f : Vector2.zero) + (P != null ? P.rightStick.ReadValue() * (150 * Time.deltaTime) : Vector2.zero);
        public static Vector2 Move { get { if (bot != null) return bot.move; var v = P != null ? P.leftStick.ReadValue() : Vector2.zero; if (K != null) { v.x += (K.dKey.isPressed || K.rightArrowKey.isPressed ? 1 : 0) - (K.aKey.isPressed || K.leftArrowKey.isPressed ? 1 : 0); v.y += (K.wKey.isPressed || K.upArrowKey.isPressed ? 1 : 0) - (K.sKey.isPressed || K.downArrowKey.isPressed ? 1 : 0); } return Vector2.ClampMagnitude(v, 1); } }
        public static bool Do => bot != null ? bot.act : Down(M_?.leftButton) || Down(K?.eKey) || Down(P?.buttonSouth);
        public static bool Hold => bot != null ? bot.hold || bot.act : On(M_?.leftButton) || On(K?.eKey) || On(P?.buttonSouth);
        public static bool Alt => bot != null ? bot.alt : Down(M_?.rightButton) || Down(K?.rKey) || Down(P?.buttonWest);
        public static bool AltHold => bot != null ? bot.altHold : On(M_?.rightButton) || On(K?.rKey) || On(P?.buttonWest);
        public static bool Nod => bot != null ? bot.nod : Down(K?.spaceKey) || Down(P?.rightTrigger);
        public static bool Leave => bot == null && (On(K?.qKey) || On(P?.buttonEast));
        public static int Pick { get { if (bot != null) return bot.pick; if (K != null) for (int i = 0; i < 6; i++) if (K[(Key)((int)Key.Digit1 + i)].wasPressedThisFrame) return i; if (P != null) { if (P.dpad.left.wasPressedThisFrame) return 0; if (P.dpad.up.wasPressedThisFrame) return 1; if (P.dpad.right.wasPressedThisFrame) return 2; } return -1; } }
        public static int Side => bot != null ? bot.side : Down(K?.aKey) || Down(K?.leftArrowKey) || Down(P?.dpad.left) ? -1 : Down(K?.dKey) || Down(K?.rightArrowKey) || Down(P?.dpad.right) ? 1 : 0;
        public static int Rise => bot != null ? bot.rise : Down(K?.wKey) || Down(K?.upArrowKey) || Down(P?.dpad.up) || (M_ != null && M_.scroll.ReadValue().y > .1f) ? 1 : Down(K?.sKey) || Down(K?.downArrowKey) || Down(P?.dpad.down) || (M_ != null && M_.scroll.ReadValue().y < -.1f) ? -1 : 0;
        static bool Down(UnityEngine.InputSystem.Controls.ButtonControl b) => b != null && b.wasPressedThisFrame; static bool On(UnityEngine.InputSystem.Controls.ButtonControl b) => b != null && b.isPressed;
        // Which of the two is in the hands right now, and what its buttons are called on that make of pad.
        public static bool pad; static bool Ps => P is UnityEngine.InputSystem.DualShock.DualShockGamepad;
        public static void Sense() { if (P != null && (P.leftStick.ReadValue().sqrMagnitude > .2f || P.rightStick.ReadValue().sqrMagnitude > .2f || Down(P.buttonSouth) || Down(P.buttonWest) || Down(P.buttonEast) || Down(P.buttonNorth) || Down(P.rightTrigger) || Down(P.dpad.up) || Down(P.dpad.down) || Down(P.dpad.left) || Down(P.dpad.right))) pad = true; else if (K != null && K.anyKey.wasPressedThisFrame || M_ != null && (M_.delta.ReadValue().sqrMagnitude > 9 || Down(M_.leftButton))) pad = false; }
        public static string Named(string s)
        {
            string N(string x, string en, string fr) => Ps ? Say.T(en, fr) : x; s = s.Replace("A/D", Say.T("left, right", "gauche, droite")).Replace("W/S", Say.T("up, down", "haut, bas")).Replace("Space", Ps ? "R2" : "RT").Replace("Espace", Ps ? "R2" : "RT");
            string R_(string t, string k, string by) => System.Text.RegularExpressions.Regex.Replace(t, @"\b" + k + @"\b(?!')", by); return R_(R_(R_(R_(R_(s, "F", N("Y", "Triangle", "Triangle")), "W", Say.T("up", "haut")), "Q", N("B", "Circle", "Rond")), "R", N("X", "Square", "Carré")), "E", N("A", "Cross", "Croix"));
        }
        public static bool glass, born, used; public static Vector2? finger; public static readonly System.Collections.Generic.List<RectTransform> areas = new System.Collections.Generic.List<RectTransform>(); public static bool On(Vector2 at) { areas.RemoveAll(a => a == null); foreach (var a in areas) if (a.gameObject.activeInHierarchy && RectTransformUtility.RectangleContainsScreenPoint(a, at, null)) return true; return false; }      // on a phone: where the finger is on the picture, and whether it has just come down
    }

    // What all jobs share: they borrow the player's eyes, say little on screen, and hand back a number between 0 and 1. Holding Q (or B on a pad) for a second leaves early.
    [DefaultExecutionOrder(900)]
    public abstract partial class Job : MonoBehaviour, IJob
    {
        public static IJob New<T>() where T : Job => new GameObject(typeof(T).Name).AddComponent<T>();
        public abstract string Title { get; } protected Camera cam; protected Transform set; protected float t; Action<float> done; Vector3 p0; Quaternion q0; float f0, leave, speed0; bool over, began; Text tip, line, big; CanvasGroup tipG; float lineTill; protected float yaw, pitch;

        public void Begin(Action<float> d)
        {
            done = d; Jobs.Now = this; cam = Camera.main; if (cam == null) { cam = new GameObject("Main Camera", typeof(Camera), typeof(AudioListener)) { tag = "MainCamera" }.GetComponent<Camera>(); }
            p0 = cam.transform.position; q0 = cam.transform.rotation; f0 = cam.fieldOfView; yaw = q0.eulerAngles.y; pitch = Mathf.DeltaAngle(0, q0.eulerAngles.x); speed0 = Tour.speed; set = new GameObject("set").transform; set.SetParent(transform); Screen_(); began = true; Open();
        }
        protected abstract void Open(); protected abstract void Step(float dt); protected virtual void View() { } protected virtual void Close() { } protected virtual float Worth => .4f; protected virtual float Limit => 0;      /* seconds the day has for this, 0: it ends by itself */
        void Update() { if (!began || over || Tour.paused) return; t += Time.deltaTime; if (Time.time > lineTill) line.text = ""; leave = Paw.Leave ? leave + Time.deltaTime : 0; if (leave > 1) { End(Worth * .8f); return; } if (Limit > 0 && t > Limit) { Speak(Role.TourManager, "Time. We go with what we have.", "C'est l'heure. On fait avec ce qu'on a.", 2.6f); End(Worth); return; } if (Paw.bot != null) { Paw.bot.Blank(); if (Paw.bot.skill > 0) Hands(Paw.bot, Time.deltaTime); } Step(Time.deltaTime); }
        protected virtual float Lens => 0;      /* degrees; 0: the eyes the player walks with */ void LateUpdate() { if (began && !over) { View(); if (Lens > 0) cam.fieldOfView = Lens; Under(); } Paw.used = false; }
        public void Cancel() { if (!over) Shut(); }
        public float Now => Worth; public static string last = "none"; protected void End(float q) { if (over) return; last = GetType().Name + " " + q.ToString("0.00"); var d = done; Shut(); d?.Invoke(Mathf.Clamp01(q)); }
        void Shut() { over = true; Close(); Back(); Jobs.lift = 0; Paw.areas.Clear(); Tour.speed = speed0; if (cam != null) { cam.transform.SetPositionAndRotation(p0, q0); cam.fieldOfView = f0; } if (Jobs.Now == (IJob)this) Jobs.Now = null; Destroy(gameObject); }

        // ---- words on screen: a reminder of the gesture, low and small, and what people say
        static Font face; void Screen_()
        {
            var c = new GameObject("canvas", typeof(Canvas), typeof(CanvasScaler)); c.transform.SetParent(transform); var v = c.GetComponent<Canvas>(); v.renderMode = RenderMode.ScreenSpaceOverlay; v.sortingOrder = 40; var s = c.GetComponent<CanvasScaler>(); s.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize; s.referenceResolution = Paw.glass ? new Vector2(1280, 720) : new Vector2(1920, 1080); s.matchWidthOrHeight = 1;
            if (face == null) face = Resources.Load<Font>("Show/Face") ?? Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf"); under = Slab(v.transform, new Vector2(.5f, 0), new Vector2(0, 64), Vector2.zero, Color.clear, 1.6f); tip = Label(v.transform, 26, new Vector2(.5f, 0), new Vector2(0, 64), new Color(1, 1, 1, .82f)); line = Label(v.transform, 32, new Vector2(.5f, 0), new Vector2(0, 150), new Color(1, .97f, .9f)); big = Label(v.transform, 44, new Vector2(.5f, .5f), new Vector2(0, -250), Color.white); ui = v.transform;
        }
        protected Transform ui; protected Text Label(Transform u, int size, Vector2 anchor, Vector2 at, Color k) { var g = new GameObject("t", typeof(Text), typeof(Shadow)); g.transform.SetParent(u, false); var x = g.GetComponent<Text>(); x.font = face; x.fontSize = size; x.alignment = TextAnchor.MiddleCenter; x.color = k; x.horizontalOverflow = HorizontalWrapMode.Overflow; x.verticalOverflow = VerticalWrapMode.Overflow; x.raycastTarget = false; var r = x.rectTransform; r.anchorMin = r.anchorMax = anchor; r.anchoredPosition = at; r.sizeDelta = new Vector2(1500, 80); return x; }
        protected Image Box(Transform u, Vector2 anchor, Vector2 at, Vector2 size, Color k) { var g = new GameObject("i", typeof(Image)); g.transform.SetParent(u, false); var x = g.GetComponent<Image>(); x.color = k; x.raycastTarget = false; var r = x.rectTransform; r.anchorMin = r.anchorMax = anchor; r.anchoredPosition = at; r.sizeDelta = size; return x; }
        string tipEn = "", tipFr = ""; bool tipPad, tipGlass; protected void Tip(string en, string fr) { tipEn = en; tipFr = fr; tipPad = Paw.pad; tipGlass = Paw.glass; var s = Say.T(en, fr); tip.text = Paw.glass ? Glass(s) : Paw.pad ? Paw.Named(s) : s; }
        Image under; void Under() { Paw.Sense(); if (tipPad != Paw.pad || tipGlass != Paw.glass) Tip(tipEn, tipFr); bool on = tip.isActiveAndEnabled && tip.text != ""; under.color = new Color(.02f, .02f, .025f, on ? .70f * tip.color.a : 0); if (on) under.rectTransform.sizeDelta = new Vector2(tip.preferredWidth + 46, Mathf.Max(44, tip.preferredHeight + 14)); }
        protected static string Named(string en, string fr) { var s = Say.T(en, fr); return Paw.glass ? Glass(s) : Paw.pad ? Paw.Named(s) : s; }
        // The same line for somebody who has no keys: a stick under the left thumb, a tap, and two round buttons.
        static string Glass(string s)
        {
            (string, string, string)[] W = { ("A/D et E", "tap", "touche"), ("A/D and E", "tap", "touche"), ("W/S and E", "tap", "touche"), ("W/S et E", "tap", "touche"), ("A/D", "stick left, right", "stick à gauche, à droite"), ("W/S", "stick up, down", "stick en haut, en bas"), ("Hold R", "Hold the II button", "Maintiens le bouton II"), ("hold E", "hold the hand", "maintiens la main"), ("maintiens E", "maintiens la main", "maintiens la main"), ("Hold E", "Hold the hand", "Maintiens la main"), ("Maintiens E", "Maintiens la main", "Maintiens la main"), ("Maintiens R", "Maintiens le bouton II", "Maintiens le bouton II") }; foreach (var (k, e, f) in W) s = s.Replace(k, Say.french ? f : e);
            s = System.Text.RegularExpressions.Regex.Replace(s, @"\bE( ?:)", (Say.french ? "toucher" : "tap") + "$1"); s = System.Text.RegularExpressions.Regex.Replace(s, @"\bR( ?:)", (Say.french ? "bouton II" : "button II") + "$1"); s = System.Text.RegularExpressions.Regex.Replace(s, @"\bQ( ?:)", (Say.french ? "flèche" : "arrow") + "$1"); s = System.Text.RegularExpressions.Regex.Replace(s, @"\bW( ?:)", (Say.french ? "stick en avant" : "stick forward") + "$1"); return s.Replace("Space:", Say.french ? "bouton V :" : "button V:").Replace("Espace :", "bouton V :");
        } protected void Big(string s) => big.text = s;
        // Someone from the tour speaks. Through Ev.Said when they are there, so that they get their voice and their mouth moves.
        protected void Speak(Role r, string en, string fr, float s = 2.4f) { var w = Say.T(en, fr); Person p = Who(r) ?? Who(Next_(r)); if (p != null && !p.here) p = null; if (p != null && Ev.Said != null) Ev.Said(p, w, s); else { line.text = w; lineTill = Time.time + s; } }
        // Whoever stands where your eyes are, or right in front of them, is not drawn while you work there.
        readonly System.Collections.Generic.List<Actor> away = new System.Collections.Generic.List<Actor>(); float clearAt;
        protected void Clear(Vector3 eye, float r = .62f, float ahead = 0)
        {
            if (Time.time < clearAt) return; clearAt = Time.time + .4f; var f = cam.transform.forward; f.y = 0; f.Normalize(); foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) { var d = a.transform.position + Vector3.up * 1.5f - eye; bool level = Mathf.Abs(d.y) < 1.2f; d.y = 0; bool near = level && (d.magnitude < r || ahead > 0 && Vector3.Dot(d, f) is var k && k > 0 && k < ahead && (d - f * k).magnitude < .42f); bool hid = away.Contains(a); if (a.who != null && a.who.isPlayer) { near = true; Jobs.apart = true; } if (near && !hid) { a.Show(false); away.Add(a); } else if (!near && hid && !(a.who != null && a.who.isPlayer)) { a.Show(true); away.Remove(a); } }
        }
        void Back() { foreach (var a in away) if (a != null && (a.who == null || !a.who.isPlayer)) a.Show(true); Jobs.apart = false; foreach (var a in away) if (a != null && a.who != null && a.who.isPlayer) a.Show(false); away.Clear(); }
        // A word that hangs over somebody's head.
        protected void Pin(Text x, Vector3 at) { var v = cam.WorldToViewportPoint(at); bool on = v.z > 0; if (x.enabled != on) x.enabled = on; if (!on) return; var r = ((RectTransform)ui).rect; x.rectTransform.anchorMin = x.rectTransform.anchorMax = Vector2.zero; x.rectTransform.anchoredPosition = new Vector2(Mathf.Clamp(v.x, .04f, .96f) * r.width, Mathf.Clamp(v.y, .1f, .95f) * r.height); }

        // Whose voice it is when the one who should say it is the player.
        static Role Next_(Role r) { switch (r) { case Role.FrontOfHouse: case Role.Monitors: return Role.HouseSound; case Role.Lights: return Role.HouseLight; case Role.Backline: return Role.Stagehand; case Role.TourManager: return Role.HouseManager; case Role.Merch: return Role.Bar; default: return r; } }
        static Sprite round; protected static Sprite Round { get { if (round != null) return round; const int N = 48; var t = new Texture2D(N, N, TextureFormat.RGBA32, true) { hideFlags = HideFlags.DontSave }; var p = new Color32[N * N]; for (int y = 0; y < N; y++) for (int x = 0; x < N; x++) { float dx = Mathf.Max(0, Mathf.Abs(x + .5f - N / 2f) - N / 2f + 16), dy = Mathf.Max(0, Mathf.Abs(y + .5f - N / 2f) - N / 2f + 16); p[x + y * N] = new Color32(255, 255, 255, (byte)(Mathf.Clamp01(16 - Mathf.Sqrt(dx * dx + dy * dy)) * 255)); } t.SetPixels32(p); t.Apply(true, true); return round = Sprite.Create(t, new Rect(0, 0, N, N), Vector2.one / 2, 100, 0, SpriteMeshType.FullRect, new Vector4(17, 17, 17, 17)); } }
        // A sheet of something dark behind words or faders.
        protected Image Slab(Transform u, Vector2 anchor, Vector2 at, Vector2 size, Color k, float corner = 1) { var i = Box(u, anchor, at, size, k); i.sprite = Round; i.type = Image.Type.Sliced; i.pixelsPerUnitMultiplier = corner; return i; }
        protected static readonly Color Dark = new Color(.045f, .047f, .055f, .86f), Warm = new Color(1, .86f, .56f), Pale = new Color(1, 1, 1, .62f), Bad = new Color(1, .36f, .22f), Good = new Color(.55f, .9f, .62f);
        protected static bool Touched(RectTransform r, out Vector2 at) { at = default; if (Paw.finger == null) return false; return RectTransformUtility.ScreenPointToLocalPointInRectangle(r, Paw.finger.Value, null, out at) && r.rect.Contains(at); }

        // A question with two to six answers: a number, the arrows and E, or a finger.
        Image[] rows; Text ask; Text[] opts; Image plate; int askAt; float askSince;
        protected void Ask(string q, params string[] o)
        {
            Unask(); float w = 940, h = 50 + (q == "" ? 0 : 66), y0 = 196 + (o.Length * 54); plate = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 150 + (h + o.Length * 54) / 2), new Vector2(w, h + o.Length * 54), Dark); ask = Label(plate.transform, 29, new Vector2(.5f, 1), new Vector2(0, -52), Color.white); ask.horizontalOverflow = HorizontalWrapMode.Wrap; ask.rectTransform.sizeDelta = new Vector2(w - 70, 90); ask.text = q; rows = new Image[o.Length]; opts = new Text[o.Length]; askAt = 0; askSince = Time.time;
            for (int i = 0; i < o.Length; i++) { rows[i] = Slab(plate.transform, new Vector2(.5f, 1), new Vector2(0, -(q == "" ? 52 : 118) - i * 54), new Vector2(w - 36, 50), Color.clear, 1.6f); var n = Label(rows[i].transform, 24, new Vector2(0, .5f), new Vector2(30, 0), Warm); n.rectTransform.sizeDelta = new Vector2(40, 50); n.text = (i + 1).ToString(); opts[i] = Label(rows[i].transform, 27, new Vector2(.5f, .5f), new Vector2(28, 0), Color.white); opts[i].alignment = TextAnchor.MiddleLeft; opts[i].rectTransform.sizeDelta = new Vector2(w - 130, 50); opts[i].text = o[i]; Paw.areas.Add(rows[i].rectTransform); } tip.gameObject.SetActive(false);
        }
        protected bool Asking => plate != null; protected void Unask() { if (plate != null) Destroy(plate.gameObject); plate = null; if (tip != null) tip.gameObject.SetActive(true); }
        // -1 until somebody has decided.
        protected int Answer()
        {
            if (plate == null || Time.time - askSince < .35f) return -1; int u = Paw.Rise; if (u != 0) askAt = (askAt - u + rows.Length) % rows.Length; int k = Paw.Pick; if (k >= rows.Length) k = -1; if (k < 0 && Paw.finger != null) { if (Paw.born) for (int i = 0; i < rows.Length; i++) if (Touched(rows[i].rectTransform, out _)) k = i; if (k >= 0) Paw.used = true; } else if (k < 0 && Paw.Do && !Paw.glass) k = askAt;
            for (int i = 0; i < rows.Length; i++) rows[i].color = i == askAt && !Paw.glass ? new Color(1, 1, 1, .13f) : new Color(1, 1, 1, .045f); if (k >= 0) { Unask(); Play("switch", .35f); } return k;
        }
        protected static Person Who(Role r) { if (Tour.world != null) foreach (var o in Tour.world.people.Values) if (o.role == r && !o.isPlayer) return o; return null; }
        protected static void Like(Role r, float like, float respect, string why) { var o = Who(r); if (o == null || Tour.me == null) return; Social.Leave(Tour.world, o, Tour.me, like, respect, Mathf.Abs(like) * .2f, 0, like); if (Mathf.Abs(like) + Mathf.Abs(respect) > .06f) Social.Remember(Tour.world, o, Tour.me.id, Tour.me.Short + " " + why, .35f, like + respect > 0 ? .5f : -.5f); }
        protected static void Play(string s, float v = 1) => Sounds.It?.Shot(s, Vector3.zero, true, v);
        protected static AudioSource PlayAt(string s, Vector3 p, float v = 1) => Sounds.It?.Shot(s, p, false, v);
        protected void Head(float minYaw = -400, float maxYaw = 400, float low = -60, float high = 70) { var d = Paw.Look; yaw += d.x; if (maxYaw < 360) yaw = Mathf.Clamp(yaw, minYaw, maxYaw); pitch = Mathf.Clamp(pitch - d.y, low, high); }
        protected GameObject Thing(string n, Vector3 p, Quaternion q) { var f = Backline.Prefab(n); var o = f != null ? Instantiate(f, set) : GameObject.CreatePrimitive(PrimitiveType.Cube); if (f == null) o.transform.SetParent(set); o.transform.SetPositionAndRotation(p, q); foreach (var c in o.GetComponentsInChildren<Collider>()) c.enabled = false; return o; }
        // The blue working light that every side of stage has: without it nobody there could read a face.
        protected void Blue(Vector3 from, Vector3 to, float cd = 9000) { var l = Lamp_(from + Vector3.up * .5f, new Vector3(to.x, from.y - .1f, to.z), cd, 66, new Color(.66f, .78f, 1), Daylight.HallBodies); l.range = 16; l.innerSpotAngle = 44; l.shadows = LightShadows.None; }
        protected Light Lamp_(Vector3 p, Vector3 to, float cd, float angle, Color k, uint layers = 255) { var g = new GameObject("lamp"); g.transform.SetParent(set); g.transform.SetPositionAndRotation(p, Quaternion.LookRotation(to - p)); var l = g.AddComponent<Light>(); l.type = LightType.Spot; l.spotAngle = angle; l.innerSpotAngle = angle * .4f; l.range = 6; l.color = k;
#if DS_HDRP
            g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>().lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)layers;      // the pipeline listens to this one, not to the light's own mask
#else
            l.renderingLayerMask = -1;
#endif
            l.lightUnit = UnityEngine.Rendering.LightUnit.Candela; l.intensity = cd; return l; }
    }
}
