using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace DS
{
    // The small set of parts every screen is made from. Coordinates are measured from the top left, y down, in the units of the canvas.
    public static class K
    {
        internal static TMP_FontAsset Os, OsB, Print, PrintB, Big, Pen, Marker, Signs;
        static readonly Dictionary<string, Sprite> made = new Dictionary<string, Sprite>(), art = new Dictionary<string, Sprite>();
        static readonly Dictionary<string, char> signs = new Dictionary<string, char>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Clear() { made.Clear(); art.Clear(); signs.Clear(); Os = null; }

        public static void Load()
        {
            if (Os != null) return;
            TMP_FontAsset F(string n) => Resources.Load<TMP_FontAsset>("Ui/Fonts/" + n);
            Os = F("Os"); OsB = F("OsStrong"); Print = F("Print"); PrintB = F("PrintStrong"); Big = F("PrintBig"); Pen = F("Pen"); Marker = F("Marker"); Signs = F("Signs");
            var t = Resources.Load<TextAsset>("Ui/Fonts/signs");
            if (t != null) foreach (var l in t.text.Split('\n')) { var p = l.Trim().Split(' '); if (p.Length == 2) signs[p[0]] = (char)Convert.ToInt32(p[1], 16); }
        }

        public static Color Hex(string h, float a = 1) { ColorUtility.TryParseHtmlString("#" + h, out var c); c.a = a; return c; }
        public static Color A(this Color c, float a) { c.a = a; return c; }

        // The colours of the tape on a stage floor. They always mean something: yours, moved, trouble, fine.
        public static readonly Color Yellow = Hex("F2E22E"), Orange = Hex("FF7A2F"), Pink = Hex("FF5FA2"), Green = Hex("2FBF69"), Blue = Hex("3D8BFF"), Red = Hex("E8412F");

        // ---- boxes
        public static RectTransform Box(Transform p, string n, float x, float y, float w, float h)
        {
            var g = new GameObject(n, typeof(RectTransform)); g.layer = p.gameObject.layer; var r = (RectTransform)g.transform; r.SetParent(p, false);
            r.anchorMin = r.anchorMax = r.pivot = new Vector2(0, 1); r.anchoredPosition = new Vector2(x, -y); r.sizeDelta = new Vector2(w, h); return r;
        }
        public static RectTransform Full(Transform p, string n)
        {
            var r = Box(p, n, 0, 0, 0, 0); r.anchorMin = Vector2.zero; r.anchorMax = Vector2.one; r.offsetMin = r.offsetMax = Vector2.zero; r.pivot = new Vector2(.5f, .5f); return r;
        }
        // a box held by a corner, an edge or the middle of its parent: ax, ay from 0 to 1, y up
        public static RectTransform Pin(Transform p, string n, float ax, float ay, float x, float y, float w, float h)
        {
            var r = Box(p, n, 0, 0, w, h); r.anchorMin = r.anchorMax = r.pivot = new Vector2(ax, ay); r.anchoredPosition = new Vector2(x, y); return r;
        }
        public static void Empty(Transform t) { for (int i = t.childCount - 1; i >= 0; i--) { var g = t.GetChild(i).gameObject; g.SetActive(false); UnityEngine.Object.Destroy(g); } }
        public static CanvasGroup Group(Component c) => c.TryGetComponent<CanvasGroup>(out var g) ? g : c.gameObject.AddComponent<CanvasGroup>();

        // ---- pictures
        public static Image Fill(Transform p, Color c, float x, float y, float w, float h, float radius = 0) => Paint(Box(p, "fill", x, y, w, h), c, radius);
        public static Image Paint(RectTransform r, Color c, float radius = 0)
        {
            var i = r.gameObject.AddComponent<Image>(); i.color = c; i.raycastTarget = false; if (radius > 0) { i.sprite = Round(radius); i.type = Image.Type.Sliced; } return i;
        }
        public static Image Ring(Transform p, Color c, float x, float y, float w, float h, float radius, float line)
        {
            var i = Box(p, "ring", x, y, w, h).gameObject.AddComponent<Image>(); i.sprite = RingSprite(radius, line); i.type = Image.Type.Sliced; i.color = c; i.raycastTarget = false; return i;
        }
        public static Image Art(Transform p, string name, Color c, float x, float y, float w, float h)
        {
            var i = Box(p, name, x, y, w, h).gameObject.AddComponent<Image>(); i.sprite = Picture(name); i.color = c; i.raycastTarget = false; return i;
        }
        public static Sprite Picture(string n) { if (!art.TryGetValue(n, out var s) || s == null) art[n] = s = Resources.Load<Sprite>("Ui/" + n); return s; }

        const int Dense = 4;                                                    // pixels per unit in the shapes made below
        static Sprite Round(float r) => Shape("r" + r, r, 0);
        static Sprite RingSprite(float r, float line) => Shape("o" + r + "/" + line, r, line);
        static Sprite Shape(string key, float r, float line)
        {
            if (made.TryGetValue(key, out var s) && s != null) return s;
            int R = Mathf.Max(1, Mathf.RoundToInt(r * Dense)), n = R * 2 + 4; var t = new Texture2D(n, n, TextureFormat.RGBA32, false) { wrapMode = TextureWrapMode.Clamp, name = key }; var px = new Color32[n * n]; float c = (n - 1) / 2f, w = line * Dense;
            for (int y = 0; y < n; y++) for (int x = 0; x < n; x++)
            {
                float dx = Mathf.Max(0, Mathf.Abs(x - c) - 1), dy = Mathf.Max(0, Mathf.Abs(y - c) - 1), d = Mathf.Sqrt(dx * dx + dy * dy); float a = Mathf.Clamp01(R - d + .5f); if (line > 0) a *= Mathf.Clamp01(d - (R - w) + .5f);
                px[y * n + x] = new Color32(255, 255, 255, (byte)(a * 255));
            }
            t.SetPixels32(px); t.Apply(false, true); s = Sprite.Create(t, new Rect(0, 0, n, n), new Vector2(.5f, .5f), 100 * Dense, 0, SpriteMeshType.FullRect, Vector4.one * (R + 1)); made[key] = s; return s;
        }

        // ---- words
        internal static TextMeshProUGUI Text(Transform p, string s, TMP_FontAsset f, float size, Color c, float x, float y, float w, float h = 0, TextAlignmentOptions al = TextAlignmentOptions.TopLeft, bool wrap = true)
        {
            var t = Box(p, "text", x, y, w, h).gameObject.AddComponent<TextMeshProUGUI>(); t.font = f; t.fontSize = size; t.color = c; t.alignment = al; t.raycastTarget = false; t.textWrappingMode = wrap ? TextWrappingModes.Normal : TextWrappingModes.NoWrap;
            if (s != null && s.IndexOf('\u202f') >= 0) s = s.Replace('\u202f', '\u00a0');
            t.overflowMode = wrap ? TextOverflowModes.Overflow : TextOverflowModes.Ellipsis; t.extraPadding = true; t.text = s; if (h <= 0) t.rectTransform.sizeDelta = new Vector2(w, High(t, w)); else if (!wrap) t.margin = (al & (TextAlignmentOptions)0x200) != 0 ? new Vector4(0, -h, 0, -h) : new Vector4(0, 0, 0, -h); return t;     // a line that is a little taller than its box still shows
        }
        internal static float High(TMP_Text t, float w) => Mathf.Ceil(t.GetPreferredValues(t.text, w, 10000).y);
        internal static float Wide(TMP_Text t) => Mathf.Ceil(t.GetPreferredValues(t.text, 10000, 10000).x);
        // Words from a mind may hold signs the letters do not have (emoji, mostly). They are left out, not shown as boxes.
        public static string Clean(string s)
        {
            if (string.IsNullOrEmpty(s) || Os == null) return s; bool bad = false; foreach (char c in s) if (c > 126 && !Os.HasCharacter(c)) { bad = true; break; } if (!bad) return s; var b = new System.Text.StringBuilder(); foreach (char c in s) if (c <= 126 || Os.HasCharacter(c)) b.Append(c); else if (char.IsWhiteSpace(c)) b.Append(' '); return b.ToString().Trim();
        }
        public static string Sign(string n) => signs.TryGetValue(n, out var c) ? c.ToString() : "";
        internal static TextMeshProUGUI Icon(Transform p, string n, float size, Color c, float x, float y) { var t = Text(p, Sign(n), Signs, size, c, x, y, size, size, TextAlignmentOptions.Center, false); t.overflowMode = TextOverflowModes.Overflow; t.name = "icon " + n; return t; }

        // ---- things to press
        public static Tap Press(RectTransform r, Action did, Color wash, float radius = 0)
        {
            var hit = r.gameObject.GetComponent<Graphic>(); if (hit == null) { var i = r.gameObject.AddComponent<Image>(); i.color = Color.clear; hit = i; } hit.raycastTarget = true;
            var w = Paint(Full(r, "wash"), wash, radius); w.transform.SetAsFirstSibling(); var t = r.gameObject.AddComponent<Tap>(); t.transition = Selectable.Transition.None; t.wash = w; t.did = did; w.canvasRenderer.SetAlpha(0); return t;
        }

        internal static TMP_InputField Input(Transform p, float x, float y, float w, float h, TMP_FontAsset f, float size, Color ink, Color soft, string ghost, string text, Action<string> done, Action<string> changed = null)
        {
            var r = Box(p, "input", x, y, w, h); var hit = r.gameObject.AddComponent<Image>(); hit.color = Color.clear; r.gameObject.SetActive(false); var area = Full(r, "area"); area.gameObject.AddComponent<RectMask2D>();
            var t = Text(area, "", f, size, ink, 0, 0, 0, 1, TextAlignmentOptions.Left, false); Stretch(t.rectTransform); t.overflowMode = TextOverflowModes.Overflow; var g = Text(area, ghost, f, size, soft, 0, 0, 0, 1, TextAlignmentOptions.Left, false); Stretch(g.rectTransform);
            var i = r.gameObject.AddComponent<TMP_InputField>(); i.textViewport = area; i.textComponent = t; i.placeholder = g; i.fontAsset = f; i.pointSize = size; i.lineType = TMP_InputField.LineType.SingleLine; i.customCaretColor = true; i.caretColor = ink; i.caretWidth = 2; i.selectionColor = Blue.A(.45f); i.transition = Selectable.Transition.None;
            i.richText = false; i.characterLimit = 220; i.text = text ?? ""; i.onFocusSelectAll = false; i.resetOnDeActivation = false; if (changed != null) i.onValueChanged.AddListener(v => changed(v)); if (done != null) i.onSubmit.AddListener(v => done(v)); r.gameObject.SetActive(true); return i;
        }
        public static void Stretch(RectTransform r) { r.anchorMin = Vector2.zero; r.anchorMax = Vector2.one; r.pivot = new Vector2(.5f, .5f); r.offsetMin = r.offsetMax = Vector2.zero; }

        public static ScrollRect Scroll(Transform p, float x, float y, float w, float h, out RectTransform inside)
        {
            var r = Box(p, "scroll", x, y, w, h); var i = r.gameObject.AddComponent<Image>(); i.color = Color.clear; r.gameObject.AddComponent<RectMask2D>(); inside = Box(r, "inside", 0, 0, w, h); var s = r.gameObject.AddComponent<ScrollRect>();
            s.content = inside; s.viewport = r; s.horizontal = false; s.scrollSensitivity = 28; s.movementType = ScrollRect.MovementType.Clamped; s.decelerationRate = .06f; return s;
        }
    }

    // Anything that can be pressed, by mouse, key or pad. It answers a finger with light and nothing else.
    public class Tap : Selectable, IPointerClickHandler, ISubmitHandler
    {
        public Action did; public Action<bool> lit; public Graphic wash; public float soft = .5f, strong = 1; public bool quiet;
        protected override void DoStateTransition(SelectionState s, bool now)
        {
            base.DoStateTransition(s, now); bool on = s == SelectionState.Highlighted || s == SelectionState.Selected && Ui.pad, down = s == SelectionState.Pressed;
            if (wash != null) wash.CrossFadeAlpha(down ? strong : on ? soft : 0, now ? 0 : .09f, true); lit?.Invoke(on || down);
        }
        public void OnPointerClick(PointerEventData e) { if (e.button != PointerEventData.InputButton.Left || !interactable) return; if (!Ui.pad && EventSystem.current != null && EventSystem.current.currentSelectedGameObject == gameObject) EventSystem.current.SetSelectedGameObject(null); Do(); }
        public void OnSubmit(BaseEventData e) { if (interactable) Do(); }
        void Do() { if (!quiet) Ev.Sound?.Invoke("ui_tap"); did?.Invoke(); }
        public override void OnPointerEnter(PointerEventData e) { base.OnPointerEnter(e); }
    }

    // Writes downwards: each thing added moves the pen.
    public class Col
    {
        public readonly RectTransform at; public float x, y, w; public Color ink = Color.white, soft = Color.grey; internal TMP_FontAsset plain, strong;
        public Col(RectTransform at, float x, float y, float w) { this.at = at; this.x = x; this.y = y; this.w = w; plain = K.Os; strong = K.OsB; }
        internal TextMeshProUGUI Say(string s, float size, Color? c = null, bool bold = false, float gap = 0, float inset = 0) { var t = K.Text(at, s, bold ? strong : plain, size, c ?? ink, x + inset, y, w - inset); y += t.rectTransform.sizeDelta.y + gap; return t; }
        public Col Gap(float g) { y += g; return this; }
        public void Rule(Color c, float inset = 0, float gap = 0) { K.Fill(at, c, x + inset, y, w - inset, 1); y += 1 + gap; }
        public RectTransform Row(float h, float bleed = 0) { var r = K.Box(at, "row", x - bleed, y, w + bleed * 2, h); y += h; return r; }
    }
}
