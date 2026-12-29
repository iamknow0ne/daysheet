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
        static Mouse M_ => Mouse.current; static Keyboard K => Keyboard.current; static Gamepad P => Gamepad.current;
        public static Vector2 Look => (M_ != null ? M_.delta.ReadValue() * .075f : Vector2.zero) + (P != null ? P.rightStick.ReadValue() * (150 * Time.deltaTime) : Vector2.zero);
        public static Vector2 Move { get { var v = P != null ? P.leftStick.ReadValue() : Vector2.zero; if (K != null) { v.x += (K.dKey.isPressed || K.rightArrowKey.isPressed ? 1 : 0) - (K.aKey.isPressed || K.leftArrowKey.isPressed ? 1 : 0); v.y += (K.wKey.isPressed || K.upArrowKey.isPressed ? 1 : 0) - (K.sKey.isPressed || K.downArrowKey.isPressed ? 1 : 0); } return Vector2.ClampMagnitude(v, 1); } }
        public static bool Do => Down(M_?.leftButton) || Down(K?.eKey) || Down(P?.buttonSouth);
        public static bool Hold => On(M_?.leftButton) || On(K?.eKey) || On(P?.buttonSouth);
        public static bool Alt => Down(M_?.rightButton) || Down(K?.rKey) || Down(P?.buttonWest);
        public static bool AltHold => On(M_?.rightButton) || On(K?.rKey) || On(P?.buttonWest);
        public static bool Nod => Down(K?.spaceKey) || Down(P?.rightTrigger);
        public static bool Leave => On(K?.qKey) || On(P?.buttonEast);
        public static int Pick { get { if (K != null) for (int i = 0; i < 6; i++) if (K[(Key)((int)Key.Digit1 + i)].wasPressedThisFrame) return i; if (P != null) { if (P.dpad.left.wasPressedThisFrame) return 0; if (P.dpad.up.wasPressedThisFrame) return 1; if (P.dpad.right.wasPressedThisFrame) return 2; } return -1; } }
        public static int Side => Down(K?.aKey) || Down(K?.leftArrowKey) || Down(P?.dpad.left) ? -1 : Down(K?.dKey) || Down(K?.rightArrowKey) || Down(P?.dpad.right) ? 1 : 0;
        public static int Rise => Down(K?.wKey) || Down(K?.upArrowKey) || Down(P?.dpad.up) || (M_ != null && M_.scroll.ReadValue().y > .1f) ? 1 : Down(K?.sKey) || Down(K?.downArrowKey) || Down(P?.dpad.down) || (M_ != null && M_.scroll.ReadValue().y < -.1f) ? -1 : 0;
        static bool Down(UnityEngine.InputSystem.Controls.ButtonControl b) => b != null && b.wasPressedThisFrame; static bool On(UnityEngine.InputSystem.Controls.ButtonControl b) => b != null && b.isPressed;
        public static bool Pad => P != null && P.wasUpdatedThisFrame;
    }

    // What all jobs share: they borrow the player's eyes, say little on screen, and hand back a number between 0 and 1. Holding Q (or B on a pad) for a second leaves early.
    [DefaultExecutionOrder(900)]
    public abstract class Job : MonoBehaviour, IJob
    {
        public static IJob New<T>() where T : Job => new GameObject(typeof(T).Name).AddComponent<T>();
        public abstract string Title { get; } protected Camera cam; protected Transform set; protected float t; Action<float> done; Vector3 p0; Quaternion q0; float f0, leave, speed0; bool over, began; Text tip, line, big; CanvasGroup tipG; float lineTill; protected float yaw, pitch;

        public void Begin(Action<float> d)
        {
            done = d; Jobs.Now = this; cam = Camera.main; if (cam == null) { cam = new GameObject("Main Camera", typeof(Camera), typeof(AudioListener)) { tag = "MainCamera" }.GetComponent<Camera>(); }
            p0 = cam.transform.position; q0 = cam.transform.rotation; f0 = cam.fieldOfView; yaw = q0.eulerAngles.y; pitch = Mathf.DeltaAngle(0, q0.eulerAngles.x); speed0 = Tour.speed; set = new GameObject("set").transform; set.SetParent(transform); Screen_(); began = true; Open();
        }
        protected abstract void Open(); protected abstract void Step(float dt); protected virtual void View() { } protected virtual void Close() { } protected virtual float Worth => .4f;
        void Update() { if (!began || over || Tour.paused) return; t += Time.deltaTime; if (Time.time > lineTill) line.text = ""; leave = Paw.Leave ? leave + Time.deltaTime : 0; if (leave > 1) { End(Worth * .8f); return; } Step(Time.deltaTime); }
        void LateUpdate() { if (began && !over) View(); }
        public void Cancel() { if (!over) Shut(); }
        public static string last = "none"; protected void End(float q) { if (over) return; last = GetType().Name + " " + q.ToString("0.00"); var d = done; Shut(); d?.Invoke(Mathf.Clamp01(q)); }
        void Shut() { over = true; Close(); Tour.speed = speed0; if (cam != null) { cam.transform.SetPositionAndRotation(p0, q0); cam.fieldOfView = f0; } if (Jobs.Now == (IJob)this) Jobs.Now = null; Destroy(gameObject); }

        // ---- words on screen: a reminder of the gesture, low and small, and what people say
        static Font face; void Screen_()
        {
            var c = new GameObject("canvas", typeof(Canvas), typeof(CanvasScaler)); c.transform.SetParent(transform); var v = c.GetComponent<Canvas>(); v.renderMode = RenderMode.ScreenSpaceOverlay; v.sortingOrder = 40; var s = c.GetComponent<CanvasScaler>(); s.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize; s.referenceResolution = new Vector2(1920, 1080); s.matchWidthOrHeight = 1;
            if (face == null) { var l = Resources.LoadAll<Font>("Ui/Fonts"); face = l.Length > 0 ? l[0] : Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf"); foreach (var f in l) if (f.name.IndexOf("Regular", StringComparison.OrdinalIgnoreCase) >= 0) { face = f; break; } } tip = Label(v.transform, 26, new Vector2(.5f, 0), new Vector2(0, 64), new Color(1, 1, 1, .72f)); line = Label(v.transform, 32, new Vector2(.5f, 0), new Vector2(0, 150), new Color(1, .97f, .9f)); big = Label(v.transform, 44, new Vector2(.5f, .5f), new Vector2(0, -250), Color.white); ui = v.transform;
        }
        protected Transform ui; protected Text Label(Transform u, int size, Vector2 anchor, Vector2 at, Color k) { var g = new GameObject("t", typeof(Text), typeof(Shadow)); g.transform.SetParent(u, false); var x = g.GetComponent<Text>(); x.font = face; x.fontSize = size; x.alignment = TextAnchor.MiddleCenter; x.color = k; x.horizontalOverflow = HorizontalWrapMode.Overflow; x.verticalOverflow = VerticalWrapMode.Overflow; x.raycastTarget = false; var r = x.rectTransform; r.anchorMin = r.anchorMax = anchor; r.anchoredPosition = at; r.sizeDelta = new Vector2(1500, 80); return x; }
        protected Image Box(Transform u, Vector2 anchor, Vector2 at, Vector2 size, Color k) { var g = new GameObject("i", typeof(Image)); g.transform.SetParent(u, false); var x = g.GetComponent<Image>(); x.color = k; x.raycastTarget = false; var r = x.rectTransform; r.anchorMin = r.anchorMax = anchor; r.anchoredPosition = at; r.sizeDelta = size; return x; }
        protected void Tip(string en, string fr) => tip.text = Say.T(en, fr); protected void Big(string s) => big.text = s;
        // Someone from the tour speaks. Through Ev.Said when they are there, so that they get their voice and their mouth moves.
        protected void Speak(Role r, string en, string fr, float s = 2.4f) { var w = Say.T(en, fr); Person p = null; if (Tour.world != null) foreach (var o in Tour.world.people.Values) if (o.role == r && !o.isPlayer) { p = o; break; } if (p != null && Ev.Said != null) Ev.Said(p, w, s); else { line.text = w; lineTill = Time.time + s; } }
        protected static Person Who(Role r) { if (Tour.world != null) foreach (var o in Tour.world.people.Values) if (o.role == r && !o.isPlayer) return o; return null; }
        protected static void Like(Role r, float like, float respect, string why) { var o = Who(r); if (o == null || Tour.me == null) return; Social.Leave(Tour.world, o, Tour.me, like, respect, Mathf.Abs(like) * .2f, 0, like); if (Mathf.Abs(like) + Mathf.Abs(respect) > .06f) Social.Remember(Tour.world, o, Tour.me.id, Tour.me.Short + " " + why, .35f, like + respect > 0 ? .5f : -.5f); }
        protected static void Play(string s, float v = 1) => Sounds.It?.Shot(s, Vector3.zero, true, v);
        protected static AudioSource PlayAt(string s, Vector3 p, float v = 1) => Sounds.It?.Shot(s, p, false, v);
        protected void Head(float minYaw = -400, float maxYaw = 400, float low = -60, float high = 70) { var d = Paw.Look; yaw += d.x; if (maxYaw < 360) yaw = Mathf.Clamp(yaw, minYaw, maxYaw); pitch = Mathf.Clamp(pitch - d.y, low, high); }
        protected GameObject Thing(string n, Vector3 p, Quaternion q) { var f = Backline.Prefab(n); var o = f != null ? Instantiate(f, set) : GameObject.CreatePrimitive(PrimitiveType.Cube); if (f == null) o.transform.SetParent(set); o.transform.SetPositionAndRotation(p, q); foreach (var c in o.GetComponentsInChildren<Collider>()) c.enabled = false; return o; }
        protected Light Lamp_(Vector3 p, Vector3 to, float cd, float angle, Color k) { var g = new GameObject("lamp"); g.transform.SetParent(set); g.transform.SetPositionAndRotation(p, Quaternion.LookRotation(to - p)); var l = g.AddComponent<Light>(); l.type = LightType.Spot; l.spotAngle = angle; l.innerSpotAngle = angle * .4f; l.range = 6; l.color = k; 
#if DS_HDRP
            g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>();
#endif
            l.lightUnit = UnityEngine.Rendering.LightUnit.Candela; l.intensity = cd; return l; }
    }
}
