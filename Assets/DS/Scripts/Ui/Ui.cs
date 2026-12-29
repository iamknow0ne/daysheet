using System;
using System.Collections;
using System.Collections.Generic;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.UI;
using UnityEngine.UI;

namespace DS
{
    // The one object behind the whole interface. Call Ui.Boot() once; after that it lives on what comes through Ev and Tour.
    public class Ui : MonoBehaviour
    {
        public static Ui It; public static bool pad;                            // pad: moving through things without a mouse, so what is selected must be visible
        public static bool keys = true, cursor = true;                          // keys: phone, pause and back are read here. cursor: the mouse pointer is shown and locked from here
        internal static RectTransform hud, menu; static Canvas hudCanvas, menuCanvas; static int busyFrame = -9; static readonly Dictionary<string, Actor> bodies = new Dictionary<string, Actor>(); static float looked;
        // ---- what the game listens to
        public static event Action<Person, string, Love> NewTour;               // the form is signed: the person, the band's name, and who is at home (null: nobody)
        public static event Action Continue, SaveAndLeave, DiaryClosed;         // Continue: carry on with the saved tour
        public static event Action Quit;                                        // nobody listening: the application closes
        // ---- what the game tells it
        public static Func<string> Saved;                                       // one line about the saved tour ("Paris, 14:32"), or null when there is none
        public static Func<string> Duty, Prompt; public static Func<Vector3?> PromptAt;      // asked every frame: the words, and where the thing is (null: middle of the view)

        // One call from Play, once: everything on, the phone in this camera's hand. Story joins by itself whenever Tour.Begin runs with Tour.road set.
        public static void Join(Camera cam) { Boot(); PhoneBody.Attach(cam); }
        public static void ShowTitle() { Boot(); Menu.Title(); }
        public static void ShowDiary() { if (Tour.world != null) Menu.Diary(Tour.world, Tour.me); }
        public static void ShowLater(bool stay = true) { if (Tour.road != null) Menu.Later(Tour.road, stay); }
        internal enum Said_ { Continue, SaveAndLeave, DiaryClosed, Quit }
        internal static void Fire(Said_ what) { if (what == Said_.Continue) Continue?.Invoke(); else if (what == Said_.SaveAndLeave) SaveAndLeave?.Invoke(); else if (what == Said_.DiaryClosed) DiaryClosed?.Invoke(); else if (Quit != null) Quit(); else Application.Quit(); }
        internal static void Fire(Person p, string band, Love l) => NewTour?.Invoke(p, band, l);

        InputAction phone, pause, back; static CanvasGroup worldWords;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Clear() { NewTour = null; Continue = SaveAndLeave = DiaryClosed = Quit = null; Saved = null; Prompt = null; PromptAt = null; Duty = null; It = null; pad = false; keys = cursor = true; hud = menu = null; busyFrame = -9; bodies.Clear(); looked = 0; }

        // The phone, a talk or a page has the controls. Stays true for one frame after closing, so the key that closed it does nothing else.
        // Hands and eyes are taken: a phone, a talk, a menu, a choice to make. A scene that is only told is no reason to stand still.
        public static bool glass;                                               // played with fingers: no keys to name
        public static bool Hold { get { bool b = Phone.Up || Talk.Open || Menu.Open || Happening.Choosing; if (b) holdFrame = Time.frameCount; return b || Time.frameCount - holdFrame <= 1; } } static int holdFrame = -9;
        public static bool Busy { get { bool b = Phone.Up || Talk.Open || Menu.Open || Happening.Open; if (b) busyFrame = Time.frameCount; return b || Time.frameCount - busyFrame <= 1; } }
        public static bool Typing { get { var g = EventSystem.current != null ? EventSystem.current.currentSelectedGameObject : null; return g != null && g.TryGetComponent<TMP_InputField>(out var f) && f.isFocused; } }
        internal static bool PhoneHasPointer => !Talk.Open && !Menu.Open && !Happening.Open;

        public static void Boot()
        {
            if (It != null) return; K.Load(); var g = new GameObject("Ui"); DontDestroyOnLoad(g); It = g.AddComponent<Ui>(); hud = Canvas(g.transform, "Hud", 100, out hudCanvas); menu = Canvas(g.transform, "Menu", 200, out menuCanvas);
            if (FindAnyObjectByType<EventSystem>() == null) { var e = new GameObject("Events", typeof(EventSystem)); DontDestroyOnLoad(e); var m = e.AddComponent<InputSystemUIInputModule>(); m.AssignDefaultActions(); m.deselectOnBackgroundClick = false; }
            Senses.Make(hud); Hud.Make(hud); Talk.Make(hud); Happening.Make(hud); Hud.Lids(hud); Senses.Front(hud); worldWords = K.Group(hud); Phone.Make(); Menu.Make(menu); It.Bind();
        }
        static RectTransform Canvas(Transform p, string n, int order, out Canvas c)
        {
            var g = new GameObject(n, typeof(RectTransform)); g.layer = 5; g.transform.SetParent(p, false); c = g.AddComponent<Canvas>(); c.renderMode = RenderMode.ScreenSpaceOverlay; c.sortingOrder = order; c.additionalShaderChannels = AdditionalCanvasShaderChannels.TexCoord1 | AdditionalCanvasShaderChannels.TexCoord2 | AdditionalCanvasShaderChannels.TexCoord3 | AdditionalCanvasShaderChannels.Normal | AdditionalCanvasShaderChannels.Tangent; var s = g.AddComponent<CanvasScaler>(); s.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize; s.referenceResolution = new Vector2(1920, 1080); s.matchWidthOrHeight = 1; g.AddComponent<GraphicRaycaster>(); return (RectTransform)g.transform;
        }
        void Bind()
        {
            InputAction B(string n, params string[] l) { var a = new InputAction(n, InputActionType.Button); foreach (var x in l) a.AddBinding(x); a.Enable(); return a; } phone = B("ui phone", "<Keyboard>/tab", "<Keyboard>/p", "<Gamepad>/dpad/up"); pause = B("ui pause", "<Keyboard>/escape", "<Gamepad>/start"); back = B("ui back", "<Keyboard>/q", "<Mouse>/rightButton", "<Gamepad>/buttonEast"); Ev.TalkTo += OnTalk;
        }
        void OnDestroy() { Ev.TalkTo -= OnTalk; phone?.Dispose(); pause?.Dispose(); back?.Dispose(); }
        static void OnTalk(Person p) { if (Phone.Up) Phone.Lower(); Hud.Frame(false); Talk.Begin(p); }

        void Update()
        {
            worldWords.alpha = Menu.Open ? 0 : 1; if (Prompt != null) Hud.Prompt(Prompt(), PromptAt?.Invoke()); Device(); if (keys) Keys_(); bool b = Hold; if (cursor && b != wasBusy | pad != wasPad) { wasBusy = b; wasPad = pad; Cursor.visible = b && !pad; Cursor.lockState = b && !pad ? CursorLockMode.None : CursorLockMode.Locked; }
        }
        bool wasBusy, wasPad;

        // Whichever was touched last decides whether selection is drawn.
        // What a button is called on the pad somebody is holding.
        public static string Button(string x) { if (!(Gamepad.current is UnityEngine.InputSystem.DualShock.DualShockGamepad)) return x; switch (x) { case "A": return Say.T("Cross", "Croix"); case "B": return Say.T("Circle", "Rond"); case "X": return Say.T("Square", "Carré"); case "Y": return "Triangle"; default: return x; } }
        void Device()
        {
            var g = Gamepad.current; var k = Keyboard.current; var m = Mouse.current; if (m != null && (m.delta.ReadValue().sqrMagnitude > 9 || m.leftButton.wasPressedThisFrame)) { if (pad) { pad = false; if (!Typing) EventSystem.current?.SetSelectedGameObject(null); } return; }
            bool go = g != null && (g.leftStick.ReadValue().sqrMagnitude > .25f || g.dpad.ReadValue().sqrMagnitude > .1f || g.buttonSouth.wasPressedThisFrame || g.buttonEast.wasPressedThisFrame) || k != null && Busy && !Typing && (k.upArrowKey.wasPressedThisFrame || k.downArrowKey.wasPressedThisFrame || k.leftArrowKey.wasPressedThisFrame || k.rightArrowKey.wasPressedThisFrame); if (!go) return; pad = true;
            var e = EventSystem.current; if (Busy && e != null && (e.currentSelectedGameObject == null || !e.currentSelectedGameObject.activeInHierarchy)) { var root = Menu.Open ? (Component)menu : Talk.Open || Happening.Open ? hud : Phone.It; foreach (var t in root.GetComponentsInChildren<Tap>()) if (t.IsInteractable()) { e.SetSelectedGameObject(t.gameObject); break; } }
        }

        void Keys_()
        {
            if (Typing) { if (Keyboard.current != null && Keyboard.current.escapeKey.wasPressedThisFrame) EventSystem.current.SetSelectedGameObject(null); return; } if (Menu.Open) { if (pause.WasPressedThisFrame() || back.WasPressedThisFrame()) Menu.Back(); return; }
            bool out_ = pause.WasPressedThisFrame() || back.WasPressedThisFrame(); if (Talk.Open) { if (out_) Talk.End(); return; } if (Happening.Open) { if (out_) Happening.Leave(); return; } if (Hud.Framing) { if (out_ || phone.WasPressedThisFrame()) Hud.Frame(false); return; }
            if (Phone.Up) { if (phone.WasPressedThisFrame() && !(Gamepad.current != null && Gamepad.current.dpad.up.wasPressedThisFrame)) Phone.Lower(); else if (out_ && !Phone.It.Back()) Phone.Lower(); return; } if (Tour.me == null) return; if (phone.WasPressedThisFrame() && Phone.battery > 0) Phone.Raise(); else if (pause.WasPressedThisFrame()) Menu.Pause();
        }

        // For stills without words on them.
        public static void Hide(bool on) { if (hudCanvas != null) hudCanvas.enabled = !on; if (menuCanvas != null) menuCanvas.enabled = !on; }

        // The body a person has in the world. Looked up rarely, remembered after.
        public static Actor BodyOf(Person p)
        {
            if (p == null) return null; if (bodies.TryGetValue(p.id, out var a) && a != null && a.who == p) return a; if (Time.unscaledTime - looked < 1.5f && looked > 0) return null; looked = Time.unscaledTime; foreach (var x in FindObjectsByType<Actor>()) if (x.who != null) bodies[x.who.id] = x; return bodies.TryGetValue(p.id, out a) && a != null ? a : null;
        }
    }
}
