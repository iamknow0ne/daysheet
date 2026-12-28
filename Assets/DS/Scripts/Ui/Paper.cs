using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // A printed sheet, taped up, filled in with a ballpoint. Every page that is not the phone and not the world is made of this.
    public class Paper
    {
        public static readonly Color Ink = K.Hex("1B1D20"), Grey = K.Hex("6A6F74"), Ball = K.Hex("23409A"), Line = K.Hex("B4B9BD");
        public readonly RectTransform at; public readonly float w, h, edge; public float y;

        public Paper(Transform p, float cx, float cy, float w, float h, float tilt, float edge = 58, bool taped = true)
        {
            this.w = w; this.h = h; this.edge = edge; at = K.Pin(p, "sheet", .5f, .5f, cx, cy, w, h); at.localRotation = Quaternion.Euler(0, 0, tilt); K.Art(at, "soft", Color.black.A(.85f), -w * .16f, -h * .08f, w * 1.34f, h * 1.22f); K.Art(at, "paper", Color.white, 0, 0, w, h); if (!taped) return;
            Tape(w * .5f - 95, -34, -1.5f, 190); void Tape(float x, float ty, float a, float tw) { var t = K.Art(at, "tape", Color.white, x, ty, tw, 54).rectTransform; t.localRotation = Quaternion.Euler(0, 0, a); }
        }
        internal TextMeshProUGUI Say(string s, TMP_FontAsset f, float size, Color c, float gap = 0, float x = 0, float width = 0) { var t = K.Text(at, s, f, size, c, edge + x, y, width > 0 ? width : w - edge * 2 - x); y += t.rectTransform.sizeDelta.y + gap; return t; }
        public void Rule(float thick, float gap) { K.Fill(at, Ink, edge, y, w - edge * 2, thick); y += thick + gap; }

        // A line of the schedule that can be pressed: it gets the highlighter.
        public Tap Entry(string time, string title, string note, Action did, float high = 74)
        {
            var r = K.Box(at, title, edge - 14, y, w - edge * 2 + 28, high); var mark = K.Art(r, "mark", K.Yellow.A(.9f), 0, 5, w - edge * 2 + 28, note == null ? high - 12 : 42); mark.canvasRenderer.SetAlpha(0); K.Text(r, time, K.Print, 25, did == null ? Grey : Ink, 14, 9, 90, 34, TextAlignmentOptions.Left, false); K.Text(r, title, K.PrintB, 27, did == null ? Grey : Ink, 122, 8, w - edge * 2 - 118, 36, TextAlignmentOptions.Left, false); if (note != null) K.Text(r, note, K.Print, 18.5f, Grey, 122, 45, w - edge * 2 - 118, 26, TextAlignmentOptions.Left, false); y += high; if (did == null) return null; var t = K.Press(r, did, Color.clear); t.wash = mark; t.soft = 1; return t;
        }

        // Printed answers; the pen goes round one of them (or several).
        public void Choice(string label, string[] options, Func<int, bool> on, Action<int> pick, float x = 0, float width = 0, float size = 22)
        {
            float full = width > 0 ? width : w - edge * 2 - x; if (label != null) { K.Text(at, label, K.Print, 17.5f, Grey, edge + x, y, full, 24, TextAlignmentOptions.Left, false); y += 27; } float cx = 0, row = size + 21; for (int i = 0; i < options.Length; i++)
            {
                int n = i; var t = K.Text(at, options[i], K.Print, size, Ink, 0, 0, 400, 30, TextAlignmentOptions.Center, false); float tw = K.Wide(t) + 1; if (cx > 0 && cx + tw > full) { cx = 0; y += row; } var r = K.Box(at, "choice", edge + x + cx - 13, y - 3, tw + 26, row - 4); t.transform.SetParent(r, false); t.rectTransform.anchoredPosition = new Vector2(0, 0); t.rectTransform.sizeDelta = new Vector2(tw + 26, row - 5); var tap = Mark(r, () => pick(n)); if (on(i)) Loop(r); cx += tw + 27;
            } y += row + 9;
        }
        public static Tap Mark(RectTransform r, Action did) { var m = K.Paint(K.Full(r, "mark"), K.Yellow.A(.75f)); m.sprite = K.Picture("mark"); m.rectTransform.offsetMin = new Vector2(3, 6); m.rectTransform.offsetMax = new Vector2(-3, -6); m.transform.SetAsFirstSibling(); m.canvasRenderer.SetAlpha(0); var t = K.Press(r, did, Color.clear); t.wash = m; t.soft = 1; return t; }
        public static void Loop(RectTransform r) { float a = r.sizeDelta.x / r.sizeDelta.y; var l = K.Paint(K.Full(r, "loop"), Ball); l.sprite = K.Picture(a < 1.7f ? "loop1" : a < 3.3f ? "loop2" : "loop4"); l.rectTransform.offsetMin = new Vector2(-4, -2); l.rectTransform.offsetMax = new Vector2(4, 2); l.rectTransform.localRotation = Quaternion.Euler(0, 0, r.anchoredPosition.x * 7 % 3 - 1.5f); }

        // Little paint chips, for colours.
        public void Chips(string label, Color[] cs, int on, Action<int> pick, float x = 0) { K.Text(at, label, K.Print, 17.5f, Grey, edge + x, y, 300, 24, TextAlignmentOptions.Left, false); y += 29; for (int i = 0; i < cs.Length; i++) { int n = i; var r = K.Box(at, "chip", edge + x + i * 52 - 5, y - 5, 48, 42); K.Fill(r, cs[i], 9, 8, 30, 26, 3); var t = K.Press(r, () => pick(n), Color.clear); t.lit = l => { if (r != null) r.localScale = Vector3.one * (l ? 1.12f : 1); }; if (on == i) Loop(r); } y += 50; }

        // Something to write on the dotted line.
        internal TMP_InputField Write(string label, string value, string ghost, Action<string> changed, float x = 0, float width = 0, float size = 33)
        {
            float full = width > 0 ? width : w - edge * 2 - x; K.Text(at, label, K.Print, 17.5f, Grey, edge + x, y, full, 24, TextAlignmentOptions.Left, false); K.Fill(at, Line, edge + x, y + 66, full, 1.5f); var i = K.Input(at, edge + x, y + 23, full, 44, K.Pen, size, Ball, Ball.A(.3f), ghost, value, null, changed); y += 82; return i;
        }
        // Ten boxes, filled in as far as you like.
        public void Scale(string label, float value, Action<float> set, float x = 0) { K.Text(at, label, K.Print, 21, Ink, edge + x, y, 300, 34, TextAlignmentOptions.Left, false); for (int i = 0; i < 10; i++) { int n = i; var r = K.Box(at, "box", edge + x + 312 + i * 33, y + 3, 31, 28); K.Ring(r, Grey, 2, 2, 25, 24, 2, 1.4f); if (value * 10 > i + .5f) K.Art(r, "mark", Ball.A(.88f), 4, 4, 22, 20); K.Press(r, () => set(n == 0 && value * 10 < 1.5f && value > .05f ? 0 : (n + 1) / 10f), K.Yellow.A(.6f)); } y += 43; }
    }
}
