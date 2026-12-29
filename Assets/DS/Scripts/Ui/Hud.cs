using System.Collections;
using System.Collections.Generic;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace DS
{
    // The little that may stand between the player and the world: a dot and two words, a line of what was said, eyelids.
    public class Hud : MonoBehaviour
    {
        static Hud it; public static bool Framing { get; private set; }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { it = null; Framing = false; }

        RectTransform root, prompt, hint, frame, buzz; CanvasGroup promptG, hintG, buzzG, frameG; Image dot, flash, black, top, bottom, promptShade, hintShade; TextMeshProUGUI promptT, key, hintT, buzzT, frameT; string words; Vector3? at; int asked, usedKey; TextMeshProUGUI dutyT; CanvasGroup dutyG; float hintEnd, buzzEnd, dark = 0, wantDark = 0, lids = 0; Coroutine eyes;

        internal static void Make(RectTransform hud) { var g = K.Full(hud, "hud"); it = g.gameObject.AddComponent<Hud>(); it.Build(g); Subs.Make(g); }
        // Lids and black go on top of everything else that belongs to the world.
        internal static void Lids(RectTransform hud)
        {
            it.top = K.Paint(K.Full(hud, "lid top"), Color.white); it.top.sprite = K.Picture("lid"); it.bottom = K.Paint(K.Full(hud, "lid bottom"), Color.white); it.bottom.sprite = K.Picture("lid"); it.bottom.rectTransform.localScale = new Vector3(1, -1, 1); it.black = K.Paint(K.Full(hud, "black"), Color.black.A(0)); it.flash = K.Paint(K.Full(hud, "flash"), Color.white.A(0)); it.Shut(0);
        }
        void Build(RectTransform g)
        {
            root = g; prompt = K.Box(g, "prompt", 0, 0, 500, 44); promptG = K.Group(prompt); promptG.alpha = 0; promptShade = K.Art(prompt, "soft", Color.black.A(.5f), -90, -70, 420, 180); dot = K.Fill(prompt, Color.white, -4.5f, 17.5f, 9, 9, 4.5f); promptT = K.Text(prompt, "", K.Os, 26, Color.white, 20, 4, 460, 36, TextAlignmentOptions.Left, false); key = K.Text(prompt, "", K.OsB, 19, Color.white.A(.72f), 20, 38, 200, 26, TextAlignmentOptions.Left, false);
            hint = K.Pin(g, "hint", .5f, 1, 0, -96, 1100, 60); hintG = K.Group(hint); hintG.alpha = 0; hintShade = K.Art(hint, "soft", Color.black.A(.5f), 150, -60, 800, 180); hintT = K.Text(hint, "", K.Os, 28, Color.white.A(.92f), 0, 0, 1100, 60, TextAlignmentOptions.Center);
            { var d = K.Pin(g, "duty", .5f, 0, 0, 38, 900, 40); dutyG = K.Group(d); dutyG.alpha = 0; K.Art(d, "soft", Color.black.A(.5f), 190, -56, 520, 150); dutyT = K.Text(d, "", K.Os, 25, Color.white.A(.92f), 0, 0, 900, 40, TextAlignmentOptions.Center, false); }
            buzz = K.Pin(g, "buzz", 1, 0, -54, 50, 60, 60); buzzG = K.Group(buzz); buzzG.alpha = 0; K.Art(buzz, "soft", Color.black.A(.5f), -50, -50, 160, 160); buzzT = K.Icon(buzz, "phone", 40, Color.white.A(.9f), 10, 10);
            frame = K.Full(g, "frame"); frameG = K.Group(frame); frameG.alpha = 0; foreach (var (x, y) in new[] { (0, 0), (0, 1), (1, 0), (1, 1) }) { K.Paint(K.Pin(frame, "h", x, y, x == 0 ? 210 : -210, y == 0 ? 90 : -90, 54, 2.5f), Color.white.A(.85f)); K.Paint(K.Pin(frame, "v", x, y, x == 0 ? 210 : -210, y == 0 ? 90 : -90, 2.5f, 54), Color.white.A(.85f)); } frameT = K.Text(K.Pin(frame, "how", .5f, 0, 0, 40, 700, 34), "", K.Os, 23, Color.white.A(.85f), 0, 0, 700, 34, TextAlignmentOptions.Center, false);
            Ev.Hint += OnHint; Ev.Fade += OnFade;
        }
        void OnDestroy() { Ev.Hint -= OnHint; Ev.Fade -= OnFade; }

        // ---- what you can do with the thing you look at. Call it every frame; null hides it. at: where the thing is, or null for the middle of the view.
        public static void Prompt(string text, Vector3? where = null) { if (it == null) return; if (text != null && text != it.words) { it.words = text; it.promptT.text = Cap(text); it.asked++; } it.at = where; it.showPrompt = text != null; }
        bool showPrompt; static string Cap(string s) => s.Length > 0 ? char.ToUpper(s[0]) + s.Substring(1) : s;
        // The key is written next to the words until it has been learnt.
        public static void Pressed() { if (it != null) it.usedKey++; }

        static void OnHint(string s, float t) { if (it == null) return; it.hintT.text = s; it.hintEnd = Time.unscaledTime + t; it.hintT.fontSize = 28; it.hintT.color = Color.white.A(.92f); }
        // A thought: the same place, quieter.
        internal static void Think(string s) { if (it == null || string.IsNullOrEmpty(s) || Time.unscaledTime < it.hintEnd) return; it.hintT.text = s; it.hintEnd = Time.unscaledTime + 2.5f + s.Length * .05f; it.hintT.fontSize = 25; it.hintT.color = Color.white.A(.66f); }
        // One small thing you notice about the others.
        public static void Notice(string s) { if (it == null || string.IsNullOrEmpty(s)) return; OnHint(K.Clean(s), 2.5f + s.Length * .045f); it.hintT.fontSize = 26; it.hintT.color = Color.white.A(.8f); }
        // The phone moves in a pocket.
        public static void Buzz() { if (it == null || Phone.Up) return; it.buzzEnd = Time.unscaledTime + 2.4f; }

        void OnFade(float v)
        {
            wantDark = v; if (v < .05f && dark > .9f && Tour.me != null && (Tour.me.place ?? "").StartsWith("bus_bunks")) { if (eyes != null) StopCoroutine(eyes); dark = 0; black.color = Color.clear; eyes = StartCoroutine(Wake()); } if (v >= 1 && Time.timeSinceLevelLoad < 1) { dark = 1; black.color = Color.black; }
        }
        public static void Black() { if (it != null) { it.dark = it.wantDark = 1; it.black.color = Color.black; } }
        // Eyes that open, think better of it, and open again.
        IEnumerator Wake() { float[] to = { .72f, .97f, .5f, .8f, 0 }, s = { 1.1f, .5f, .9f, .35f, 1.5f }; Shut(1); waking = true; yield return new WaitForSecondsRealtime(.6f); float from = 1; for (int i = 0; i < to.Length; i++) { for (float t = 0; t < 1; t += Time.unscaledDeltaTime / s[i]) { Shut(Mathf.Lerp(from, to[i], Mathf.SmoothStep(0, 1, t))); yield return null; } from = to[i]; } Shut(0); waking = false; }
        bool waking; internal static bool Waking => it != null && it.waking;
        // 0 open, 1 closed
        internal static void Lid(float v) { if (it != null && !it.waking) it.Shut(v); }
        void Shut(float v)
        {
            float under = v * Mathf.Lerp(.35f, 1, v);                              // the lower lid hardly moves until the eye really closes
            if (Mathf.Approximately(v, lids) && top.enabled == v > .001f) return; lids = v; top.enabled = bottom.enabled = v > .001f; float h = root.rect.height > 0 ? root.rect.height : 1080, cover = h * 1.08f, gone = cover * .88f; top.rectTransform.anchorMin = new Vector2(0, 1); top.rectTransform.anchorMax = new Vector2(1, 1); top.rectTransform.pivot = new Vector2(.5f, 1); top.rectTransform.sizeDelta = new Vector2(400, cover); top.rectTransform.anchoredPosition = new Vector2(0, gone * (1 - v)); bottom.rectTransform.anchorMin = new Vector2(0, 0); bottom.rectTransform.anchorMax = new Vector2(1, 0); bottom.rectTransform.pivot = new Vector2(.5f, 1); bottom.rectTransform.sizeDelta = new Vector2(400, cover); bottom.rectTransform.anchoredPosition = new Vector2(0, -gone * (1 - under));
        }

        // ---- the camera of the phone: only its frame
        public static void Frame(bool on) { if (it == null || Framing == on) return; Framing = on; it.frameT.text = on ? (Ui.pad ? Say.T(Ui.Button("A") + " to take it, " + Ui.Button("B") + " to put the phone away", Ui.Button("A") + " pour la prendre, " + Ui.Button("B") + " pour ranger le téléphone") : Say.T("Click to take it, Esc to put the phone away", "Clic pour la prendre, Échap pour ranger le téléphone")) : ""; it.framedAt = Time.unscaledTime; }
        float framedAt; internal static void Flash() { if (it != null) it.flash.color = Color.white.A(.85f); }

        void Update()
        {
            float dt = Time.unscaledDeltaTime; bool calm = !Ui.Hold && !Framing; promptG.alpha = Mathf.MoveTowards(promptG.alpha, showPrompt && calm ? 1 : 0, dt * 7); bool teach = usedKey < 5; if (teach && !Ui.glass && promptG.alpha > 0) { string k = Ui.pad ? Ui.Button("A") : "E"; if (key.text != k) key.text = k; } else if (key.text != "") key.text = "";
            if (promptG.alpha > 0) { var cam = Camera.main; Vector2 p = new Vector2(root.rect.width * .5f, root.rect.height * .56f); if (at.HasValue && cam != null) { var v = cam.WorldToViewportPoint(at.Value); if (v.z > 0) p = new Vector2(Mathf.Clamp(v.x, .08f, .8f) * root.rect.width, Mathf.Clamp(1 - v.y, .1f, .88f) * root.rect.height); } p.y -= 22; prompt.anchoredPosition = promptG.alpha < .1f ? new Vector2(p.x, -p.y) : Vector2.Lerp(prompt.anchoredPosition, new Vector2(p.x, -p.y), 1 - Mathf.Exp(-dt * 16)); }
            { string d = Ui.Duty?.Invoke(); if (d != null) { d = Cap(d) + (Ui.glass ? "" : "   <size=76%><color=#FFFFFFB8><b>" + (Ui.pad ? Ui.Button("X") : "F") + "</b></color></size>"); if (dutyT.text != d) dutyT.text = d; } dutyG.alpha = Mathf.MoveTowards(dutyG.alpha, d != null && calm && !Phone.Up ? 1 : 0, dt * 4); } hintG.alpha = Mathf.MoveTowards(hintG.alpha, Time.unscaledTime < hintEnd && !Menu.Open ? 1 : 0, dt * 2.6f); float b = buzzEnd - Time.unscaledTime; buzzG.alpha = Mathf.MoveTowards(buzzG.alpha, b > 0 && !Phone.Up ? 1 : 0, dt * 5); if (buzzG.alpha > 0) buzzT.rectTransform.anchoredPosition = new Vector2(10 + (b > 1.7f || b < 1.3f && b > .8f ? Mathf.Sin(Time.unscaledTime * 90) * 2 : 0), -10);
            frameG.alpha = Mathf.MoveTowards(frameG.alpha, Framing ? 1 : 0, dt * 6); if (Framing && Time.unscaledTime - framedAt > .35f && (Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame || Gamepad.current != null && Gamepad.current.buttonSouth.wasPressedThisFrame)) { framedAt = Time.unscaledTime; Phone.It.Shoot(); }
            if (dark != wantDark) { dark = Mathf.MoveTowards(dark, wantDark, dt / .8f); black.color = Color.black.A(dark); } if (flash.color.a > 0) flash.color = Color.white.A(Mathf.Max(0, flash.color.a - dt * 3.4f)); black.enabled = black.color.a > 0; flash.enabled = flash.color.a > 0;
        }
    }

    // What people say around you. Quieter with distance, in the language they speak. "original || translation" carries both.
    public class Subs : MonoBehaviour
    {
        class Line { public RectTransform r; public CanvasGroup g; public float end, level; public Person who; }
        static Subs it; RectTransform root; readonly List<Line> lines = new List<Line>(); public static System.Action<string, string, System.Action<string>> Translate;       // words, to "en" or "fr", back: for text that comes without
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { it = null; Translate = null; }
        internal static void Make(RectTransform hud) { var g = K.Pin(hud, "subtitles", .5f, 0, 0, 96, 1160, 300); it = g.gameObject.AddComponent<Subs>(); it.root = g; Ev.Said += it.Said; }
        void OnDestroy() => Ev.Said -= Said;
        public static string Own(string s) { int i = s.IndexOf("||"); return i < 0 ? s : s.Substring(0, i).Trim(); }
        static string Other(string s) { int i = s.IndexOf("||"); return i < 0 ? null : s.Substring(i + 2).Trim(); }

        void Said(Person p, string words, float seconds)
        {
            if (!Opt.subtitles || string.IsNullOrEmpty(words) || Talk.Open && (p == Talk.Who || p == Tour.me)) return; float level = 1; var b = p != Tour.me ? Ui.BodyOf(p) : null; if (b != null && Camera.main != null) { float d = Vector3.Distance(b.head != null ? b.head.position : b.transform.position, Camera.main.transform.position); if (d > 14) return; level = Mathf.Lerp(1, .38f, Mathf.InverseLerp(2.5f, 11, d)); }
            string own = K.Clean(Own(words)), other = Opt.translate ? K.Clean(Other(words)) : null; float size = 29 * Opt.textSize * Mathf.Lerp(.86f, 1, level); var r = K.Pin(root, "line", .5f, 0, 0, 0, 1160, 40); var g = K.Group(r); g.alpha = 0; K.Art(r, "soft", Color.black.A(.55f), 60, -34, 1040, 120); string name = p == null ? "" : $"<color=#FFFFFF99>{(p == Tour.me ? Say.T("You", "Toi") : Words.Name(p))}</color>   "; var t = K.Text(r, name + own, K.Os, size, Color.white, 0, 0, 1160, 0, TextAlignmentOptions.Top); float h = t.rectTransform.sizeDelta.y; var l = new Line { r = r, g = g, end = Time.unscaledTime + seconds + .8f, level = level, who = p };
            void Under(string s) { if (r == null || string.IsNullOrEmpty(s)) return; var u = K.Text(r, s, K.Os, size * .78f, Color.white.A(.62f), 0, h, 1160, 0, TextAlignmentOptions.Top); r.sizeDelta = new Vector2(1160, h + u.rectTransform.sizeDelta.y); l.end = Time.unscaledTime + seconds + 1.6f; } r.sizeDelta = new Vector2(1160, h); if (other != null) Under(other); else if (Opt.translate && Translate != null && p != null && p.speaks != null && p.speaks.Length > 0 && p.speaks[0] != (Say.french ? "fr" : "en")) Translate(own, Say.french ? "fr" : "en", Under);
            for (int i = lines.Count - 1; i >= 0; i--) if (lines[i].who == p) Drop(i); lines.Add(l); while (lines.Count > 3) Drop(0);
        }
        void Drop(int i) { Destroy(lines[i].r.gameObject); lines.RemoveAt(i); }
        void Update() { float lift = 96 + Happening.High + Jobs.lift; root.anchoredPosition = new Vector2(0, Mathf.Lerp(root.anchoredPosition.y, lift, 1 - Mathf.Exp(-Time.unscaledDeltaTime * 9))); float y = 0, dt = Time.unscaledDeltaTime; for (int i = lines.Count - 1; i >= 0; i--) { var l = lines[i]; bool on = Time.unscaledTime < l.end && !Menu.Open; l.g.alpha = Mathf.MoveTowards(l.g.alpha, on ? l.level : 0, dt * 4); l.r.anchoredPosition = Vector2.Lerp(l.r.anchoredPosition, new Vector2(0, y), l.g.alpha < .05f ? 1 : 1 - Mathf.Exp(-dt * 12)); y += l.r.sizeDelta.y + 8; if (!on && l.g.alpha <= 0) Drop(i); } }
    }
}
