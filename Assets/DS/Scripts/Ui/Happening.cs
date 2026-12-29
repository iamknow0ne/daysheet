using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace DS
{
    public struct Seen_ { public string kind, text, name; public Person who; }                    // kind: see, say, think, hear, text

    // Something happens. A few lines low in the view, one after another, then two to four things you can do. No frame, no title, and no word about what it cost.
    public class Happening : MonoBehaviour
    {
        public static bool Open { get; private set; }
        // Words never stop your legs. Choices do, until you walk on: then they wait in the corner, for the number keys or a finger, and after a while nobody waits for an answer any more.
        public static bool Choosing => Open && it != null && it.asked && !it.aside; public static void WalkOn() { if (Open && it != null && it.asked && !it.aside) { it.aside = true; it.walked = Time.unscaledTime; } } bool asked, aside; float walked; public static float Walked => Open && it != null && it.aside ? Time.unscaledTime - it.walked : 0;
        internal static float High => it != null && it.all.alpha > .02f ? it.at.sizeDelta.y + 24 : 0; static Happening it; const float Wide = 860;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { it = null; Open = false; }
        RectTransform at; CanvasGroup all; Image shade; float y; int mark; bool hurry; readonly List<RectTransform> rows = new List<RectTransform>(); Action leave;

        internal static void Make(RectTransform hud) { var g = K.Full(hud, "happening"); it = g.gameObject.AddComponent<Happening>(); it.at = K.Pin(g, "lines", .5f, 0, 0, 84, Wide, 10); it.all = K.Group(it.at); it.all.alpha = 0; it.shade = K.Art(it.at, "soft", Color.black.A(.66f), -330, -200, Wide + 660, 600); }

        // Shows the lines, then the choices; pick gets the number of the one taken. leave: the player turns away without choosing.
        public static void Play(List<Seen_> lines, List<string> choices, Action<int> pick, Action leave) { if (it == null) return; it.mark++; it.StopAllCoroutines(); Open = true; it.leave = leave; it.StartCoroutine(it.Run(lines, choices, pick, it.mark)); }
        // What is seen or said right after. Nobody has to answer; it goes by itself.
        public static void After(List<Seen_> lines) { if (it == null) return; it.mark++; it.StopAllCoroutines(); Open = false; it.StartCoroutine(it.Run(lines, null, null, it.mark)); }
        public static void Over() { if (!Open) return; Open = false; it.mark++; it.StopAllCoroutines(); it.StartCoroutine(it.Gone(.6f)); }      /* it was not waited for */
        public static void Leave() { if (!Open) return; var l = it.leave; Open = false; it.mark++; it.StopAllCoroutines(); it.StartCoroutine(it.Gone(.3f)); l?.Invoke(); }

        IEnumerator Run(List<Seen_> lines, List<string> choices, Action<int> pick, int m)
        {
            asked = aside = false; Wipe(); all.interactable = all.blocksRaycasts = true; foreach (var l in lines)
            {
                if (string.IsNullOrEmpty(l.text)) continue; Line(l); if (l.kind == "say" && l.who != null) { var b = Ui.BodyOf(l.who); if (b != null) b.Speak(1 + l.text.Length * .055f, null); } if (l.kind == "hear") Ev.Sound?.Invoke("scene_hear"); hurry = false; for (float t = 0, need = .9f + l.text.Length * .034f; t < need && !hurry; t += Time.unscaledDeltaTime) yield return null;
            }
            if (choices == null || choices.Count == 0) { yield return new WaitForSecondsRealtime(1.4f); if (m == mark) { Open = false; yield return Gone(.8f); } yield break; }
            asked = true; Lay(12); for (int i = 0; i < choices.Count; i++) Choice(i, choices[i], pick); if (Ui.pad) { yield return null; var t = at.GetComponentInChildren<Tap>(); if (t != null) EventSystem.current?.SetSelectedGameObject(t.gameObject); }
        }
        void Wipe() { foreach (var r in rows) if (r != null) Destroy(r.gameObject); rows.Clear(); y = 0; if (all.alpha < .05f) shade.rectTransform.sizeDelta = new Vector2(Wide + 660, 400); }

        void Line(Seen_ l)
        {
            bool say = l.kind == "say", think = l.kind == "think", text = l.kind == "text"; string s = K.Clean(l.text); var r = K.Box(at, "line", 0, 0, Wide, 0); float x = text ? 34 : 0, top = 0; if (text) K.Icon(r, "phone", 24, Color.white.A(.7f), 0, 5); if ((say || text) && !string.IsNullOrEmpty(l.name)) { K.Text(r, l.name, K.Os, 21, Color.white.A(.66f), x, 0, Wide, 27, TextAlignmentOptions.Left, false); top = 28; }
            var t = K.Text(r, s, K.Os, (say ? 31 : 27) * Opt.textSize, Color.white.A(think ? .68f : say ? 1 : .9f), x, top, Wide - x); r.sizeDelta = new Vector2(Wide, top + t.rectTransform.sizeDelta.y); rows.Add(r); var g = K.Group(r); g.alpha = 0; StartCoroutine(Up(g)); Lay(0);
        }
        void Choice(int i, string s, Action<int> pick)
        {
            var r = K.Box(at, "do " + (i + 1), 0, 0, Wide + 24, 0); var t = K.Text(r, K.Clean(s), K.Os, 25 * Opt.textSize, Color.white.A(.95f), 40, 7, Wide - 40); r.sizeDelta = new Vector2(Wide + 24, t.rectTransform.sizeDelta.y + 14); K.Text(r, (i + 1).ToString(), K.Os, 19, Color.white.A(.45f), 13, 11, 20, 24, TextAlignmentOptions.TopLeft, false); K.Press(r, () => Take(i, pick), Color.white.A(.16f), 6); rows.Add(r); var g = K.Group(r); g.alpha = 0; StartCoroutine(Up(g)); Lay(0);
        }
        void Take(int i, Action<int> pick) { if (!Open) return; Open = false; mark++; StopAllCoroutines(); EventSystem.current?.SetSelectedGameObject(null); all.interactable = all.blocksRaycasts = false; Wipe(); all.alpha = 0; pick?.Invoke(i); }

        // Everything rests on the bottom edge, so older lines rise as new ones come.
        float gap; void Lay(float more) { gap = more > 0 ? more : gap; float h = 0; foreach (var r in rows) { bool c = r.name[0] == 'd'; r.anchoredPosition = new Vector2(c ? -12 : 0, -h); h += r.sizeDelta.y + (c ? 1 : 9); } if (rows.Count > 0 && rows[rows.Count - 1].name[0] == 'd' == false) gap = 0; at.sizeDelta = new Vector2(Wide, h); }
        IEnumerator Up(CanvasGroup g) { for (float t = 0; t < 1 && g != null; t += Time.unscaledDeltaTime / .35f) { g.alpha = t; if (all.alpha < 1) all.alpha = Mathf.Max(all.alpha, t); yield return null; } if (g != null) g.alpha = 1; all.alpha = 1; }
        IEnumerator Gone(float s) { all.interactable = all.blocksRaycasts = false; for (; all.alpha > 0; all.alpha -= Time.unscaledDeltaTime / s) yield return null; Wipe(); }

        void Update()
        {
            if (all.alpha > 0) { var z = shade.rectTransform; z.sizeDelta = Vector2.Lerp(z.sizeDelta, new Vector2(Wide + 660, at.sizeDelta.y + 420), 1 - Mathf.Exp(-Time.unscaledDeltaTime * 8)); z.anchoredPosition = new Vector2(-330, 210); z.SetAsFirstSibling(); } if (!Open || Ui.Typing) return; var k = Keyboard.current;
            for (int i = 0; k != null && i < 5; i++) if (k[Key.Digit1 + i].wasPressedThisFrame) { var t = at.Find("do " + (i + 1)); if (t != null) { t.GetComponent<Tap>().did(); return; } } if (Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame || k != null && k.spaceKey.wasPressedThisFrame || Gamepad.current != null && Gamepad.current.buttonSouth.wasPressedThisFrame) hurry = true;
        }
    }
}
