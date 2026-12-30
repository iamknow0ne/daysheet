using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using Social = DS.Sim.Social;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace DS
{
    // Talking to someone. Their words stand by their shoulder; under them, a few things you might say, a line to write your own, and time passing.
    // Mind weighs what was said (Social.Do) inside IMind.Talk. Only when there is no mind at all does this page call the rules itself.
    public class Talk : MonoBehaviour
    {
        public static bool Open { get; private set; } public static Person Who { get; private set; } public static float Warmth { get; private set; }      // Warmth: how the talk has gone so far, -1 to 1
        public static event Action<Person, string, Intent> Turn;                 // after each answer: who, what the player said, how it was heard
        static Talk it; const float Wide = 560;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { it = null; Open = false; Who = null; Warmth = 0; Turn = null; }

        RectTransform at, options; CanvasGroup all, choice; TextMeshProUGUI who, mine, words, write; Image shade, thread, listening; TMP_InputField pen; readonly List<string> said = new List<string>(); readonly HashSet<Intent> used = new HashSet<Intent>(); Reply last; bool phone, waiting, known; float quiet, patience = 14, seenChars, side = 1; int turn, silences; string full = ""; Actor body; Coroutine running;

        internal static void Make(RectTransform hud)
        {
            var g = K.Full(hud, "talk"); it = g.gameObject.AddComponent<Talk>(); it.Build(g);
        }
        void Build(RectTransform g)
        {
            at = K.Box(g, "beside", 0, 0, Wide, 600); all = K.Group(at); all.alpha = 0; shade = K.Art(at, "soft", Color.black.A(.62f), -260, -210, Wide + 520, 860); who = K.Text(at, "", K.Os, 23, Color.white.A(.72f), 0, 0, Wide, 30, TextAlignmentOptions.Left, false); mine = K.Text(at, "", K.Os, 23, Color.white.A(.5f), 0, 34, Wide, 30, TextAlignmentOptions.TopLeft);
            words = K.Text(at, "", K.Os, 35, Color.white, 0, 40, Wide, 60, TextAlignmentOptions.TopLeft); words.lineSpacing = -6; listening = K.Fill(at, Color.white, 2, 52, 9, 9, 4.5f); options = K.Box(at, "options", 0, 200, Wide, 300); choice = K.Group(options); at.gameObject.SetActive(false);
        }

        public static void Begin(Person p, bool byPhone = false) { if (it == null || p == null) return; if (Open) End(); it.Start_(p, byPhone); }
        // The player leaves, or life does it for them.
        public static void End() { if (!Open) return; it.Close(); }
        // They turn away in the middle of a sentence: somebody called them, or they have had enough.
        public static void TurnAway() { if (Open) it.Cut(); }

        void Start_(Person p, bool byPhone)
        {
            StopAllCoroutines(); Open = true; Who = p; Warmth = 0; phone = byPhone; Mind.OnPhone = byPhone ? p : null; Mind.With = p; said.Clear(); used.Clear(); last = null; full = ""; seenChars = 0; silences = 0; turn++; waiting = false; known = Words.Knows(Tour.me, p); words.text = ""; mine.text = ""; who.text = Words.Name(p); who.alpha = 1; body = byPhone ? null : Ui.BodyOf(p); at.gameObject.SetActive(true); listening.color = Color.clear; Place(true); if (!They()) Choices(); StartCoroutine(Fade(all, 1, .25f));
            if (body != null) body.Look(Camera.main != null ? Camera.main.transform : null);
        }

        // They speak first, when there is somebody thinking behind the face: you walked up to them, not they to you.
        bool They()
        {
            if (Mind.It == null || Tour.me == null) return false; int mark = turn; var p = Who; Reply got = null; bool back = false; aloud = 0; if (!Mind.It.Open(p, Tour.me, s => { if (mark == turn) Hear(p, s); }, r => { got = r; back = true; })) return false; waiting = true; K.Empty(options); choice.alpha = 0; StartCoroutine(Wait()); return true;
            IEnumerator Wait()
            {
                while (!back) yield return null; if (mark != turn || !Open) yield break; if (got == null) { waiting = false; Choices(); yield break; } if (got.said) { aloud = got.text.Length; full = K.Clean(Subs.Own(got.text)); seenChars = full.Length; } else Hear(p, got.text); said.Add("them: " + got.text); last = got; if (body != null) body.Feel(got.face); Turn?.Invoke(p, "", Intent.Greet);
                while (seenChars < full.Length - 1) yield return null; waiting = false; yield return new WaitForSecondsRealtime(.25f); if (mark == turn && Open) Choices();
            }
        }
        // A sentence is said as soon as it is there, not when the whole answer is.
        int aloud; float hold; void OnEnable() => Mind.Began += Now_; void OnDisable() => Mind.Began -= Now_; void Now_(Person p) { if (p == Who) hold = 0; } void Hear(Person p, string s) { if (string.IsNullOrEmpty(s)) return; full = K.Clean(Subs.Own(s)); if (s.Length <= aloud) return; var fresh = s.Substring(aloud).Trim(); if (aloud == 0 && Mind.voiced) hold = Time.unscaledTime + 1.9f; aloud = s.Length; if (fresh != "" && fresh != "…") Ev.Said?.Invoke(p, fresh, Seconds(fresh)); }

        void Close()
        {
            Open = false; turn++; if (phone) Mind.Hush?.Invoke(Who); Mind.OnPhone = Mind.With = null; Mind.It?.Stop(); if (pen != null) pen.DeactivateInputField(); if (EventSystem.current != null) EventSystem.current.SetSelectedGameObject(null); StopAllCoroutines(); StartCoroutine(Leave()); if (body != null) body.Look(null); Ev.TalkEnded?.Invoke(); Who = null;
        }
        IEnumerator Leave() { yield return Fade(all, 0, .35f); if (!Open) { K.Empty(options); at.gameObject.SetActive(false); } }
        static IEnumerator Fade(CanvasGroup g, float to, float s) { float from = g.alpha; for (float t = 0; t < 1; t += Time.unscaledDeltaTime / s) { g.alpha = Mathf.Lerp(from, to, t); yield return null; } g.alpha = to; }

        // ---- what you can do
        void Choices()
        {
            K.Empty(options); choice.alpha = 0; choice.interactable = choice.blocksRaycasts = true; quiet = 0; patience = Opt.patient ? float.MaxValue : last == null ? 20 : Mathf.Lerp(9, 16, Tour.me != null ? Who.To(Tour.me.id).Warm + .4f : .5f); float y = 0; var l = Words.Offers(Tour.world, Tour.me, Who, used, last); int n = 0;
            foreach (var o in l) { var r = Row(ref y, o.text, ++n); var off = o; K.Press(r, () => Speak(off.text, off.intent), Color.white.A(.16f), 6); }
            // your own words
            var w = K.Box(options, "own", -12, y + 6, Wide + 12, 44); K.Fill(w, Color.white.A(.30f), 12, 41, Wide - 12, 1.5f); pen = K.Input(w, 12, 2, Wide - 20, 38, K.Os, 25, Color.white, Color.white.A(.42f), Say.T("Say something else…", "Dis autre chose…"), "", v => { if (!string.IsNullOrWhiteSpace(v)) Speak(v.Trim(), null); }, _ => quiet = 0); y += 62;
            // and nothing at all, which is also an answer. The line gets shorter while you say nothing.
            var s = K.Box(options, "nothing", -12, y, 300, 40); K.Text(s, Say.T("Say nothing", "Ne rien dire"), K.Os, 23, Color.white.A(.6f), 12, 4, 260, 30, TextAlignmentOptions.Left, false); K.Press(s, Silence, Color.white.A(.12f), 6); thread = K.Fill(s, Color.white.A(.55f), 12, 37, 130, 1.5f); options.sizeDelta = new Vector2(Wide, y + 40); StartCoroutine(Fade(choice, 1, .25f)); if (Ui.pad) StartCoroutine(First());
        }
        RectTransform Row(ref float y, string s, int n) { var t = K.Text(options, s, K.Os, 25, Color.white.A(.94f), 0, 0, Wide - 40, 0); float h = t.rectTransform.sizeDelta.y + 13; var r = K.Box(options, "say " + n, -12, y, Wide + 12, h); t.transform.SetParent(r, false); t.rectTransform.anchoredPosition = new Vector2(40, -6); K.Text(r, n.ToString(), K.Os, 19, Color.white.A(.42f), 13, 6, 20, h - 14, TextAlignmentOptions.TopLeft, false).margin = new Vector4(0, 4, 0, 0); y += h + 1; return r; }
        IEnumerator First() { yield return null; var t = options.GetComponentInChildren<Tap>(); if (t != null) EventSystem.current?.SetSelectedGameObject(t.gameObject); }

        void Silence() { silences++; Say_("", Intent.Ignore); }
        void Speak(string text, Intent? i) { silences = 0; Say_(text, i); }

        void Say_(string text, Intent? i)
        {
            if (!Open || waiting) return; waiting = true; Mind.Hush?.Invoke(Who); if (i != null) used.Add(i.Value); if (pen != null) pen.DeactivateInputField(); if (EventSystem.current != null) EventSystem.current.SetSelectedGameObject(null); choice.interactable = choice.blocksRaycasts = false; StartCoroutine(Fade(choice, 0, .15f)); mine.text = text; mine.color = Color.white.A(.5f); words.text = full = ""; seenChars = 0; if (text != "") Ev.Said?.Invoke(Tour.me, text, Seconds(text)); int mark = ++turn; running = StartCoroutine(Turn_(text, i, mark));
        }
        static float Seconds(string s) => 1.1f + s.Length * .055f;

        IEnumerator Turn_(string text, Intent? i, int mark)
        {
            var me = Tour.me; var p = Who; Reply got = null; var before = new List<string>(said); aloud = 0; if (Mind.It != null) Mind.It.Talk(p, me, before, text, i, s => { if (mark == turn) Hear(p, s); }, r => { if (mark == turn) got = r; });
            else { yield return new WaitForSecondsRealtime(.5f); var heard = i ?? Guess(text); if (Tour.world != null) { var o = Social.Do(Tour.world, me, p, heard); Warmth = Mathf.Clamp(Warmth + (o.like + o.respect + o.trust - o.strain) * 2, -1, 1); } var r = Words.Plain(Tour.world, p, me, heard); if (silences > 1) r.ends = true; for (int n = 1; n <= r.text.Length; n += 2) { full = r.text.Substring(0, n); yield return new WaitForSecondsRealtime(.03f); } full = r.text; got = r; }
            for (float t = 0; got == null && t < 45; t += Time.unscaledDeltaTime) yield return null; if (mark != turn) yield break; if (got == null) { full = "…"; got = new Reply { text = "…" }; }
            if (string.IsNullOrEmpty(got.text)) { Close(); yield break; }                       // Mind has put up its own plain page (DS.Safe): step back quietly
            full = K.Clean(Subs.Own(got.text)); if (text != "") said.Add("me: " + text); said.Add("them: " + got.text); last = got; if (Mind.It != null) Warmth = Mathf.Clamp(Warmth + Tone(got.heard), -1, 1); if (body != null) body.Feel(got.face); Hear(p, got.text); Turn?.Invoke(p, text, got.heard); Named();
            while (seenChars < full.Length - 1) yield return null; waiting = false; if (got.ends) { yield return new WaitForSecondsRealtime(Mathf.Min(1.2f + full.Length * .03f, 4)); if (mark == turn && Open) Close(); yield break; } yield return new WaitForSecondsRealtime(.25f); if (mark == turn && Open) Choices();
        }
        static float Tone(Intent i) => i switch { Intent.Snap => -.5f, Intent.Ignore => -.15f, Intent.Complain => -.1f, Intent.Apologise => .3f, Intent.Thank => .2f, Intent.Confide => .25f, Intent.HowAreYou => .15f, _ => .08f };
        // Only for the built-in lines: a guess at what free typing meant.
        static Intent Guess(string s) { s = s.ToLowerInvariant(); bool Has(params string[] a) => a.Any(s.Contains); return Has("sorry", "pardon", "désol", "excuse") ? Intent.Apologise : Has("thank", "cheers", "merci") ? Intent.Thank : Has("help", "carry", "aide", "coup de main", "porte") ? Intent.OfferHelp : Has("how are", "how's", "ça va", "you ok") ? Intent.HowAreYou : Has("i'm ", "moi c'est", "je m'appelle") ? Intent.Introduce : Has("shut", "fuck", "ta gueule", "lâche") ? Intent.Snap : Has("bye", "see you", "later", "à plus", "à tout") ? Intent.Bye : s.EndsWith("?") ? Intent.Ask : Intent.Greet; }

        // The moment a stranger gets a name.
        void Named() { if (known || !Words.Knows(Tour.me, Who)) return; known = true; StartCoroutine(Rename()); }
        IEnumerator Rename() { for (float t = 1; t > 0; t -= Time.unscaledDeltaTime / .3f) { who.alpha = t * .72f; yield return null; } who.text = Words.Name(Who); for (float t = 0; t < 1; t += Time.unscaledDeltaTime / .5f) { who.alpha = Mathf.Lerp(0, .95f, t); yield return null; } }

        void Cut() { Mind.Hush?.Invoke(Who); if (waiting && running != null) StopCoroutine(running); turn++; if (full.Length > 0) { int n = Mathf.Min(full.Length, (int)seenChars); full = full.Substring(0, n).TrimEnd(' ', ',', '.') + " —"; words.text = full; words.maxVisibleCharacters = 9999; } StartCoroutine(Fade(choice, 0, .15f)); StartCoroutine(Gone()); }
        IEnumerator Gone() { int mark = turn; if (body != null) body.Look(null); yield return new WaitForSecondsRealtime(1.3f); if (mark == turn && Open) Close(); }

        // ---- every frame
        void Update()
        {
            if (!Open) return; float dt = Time.unscaledDeltaTime; if (Who != null && !phone && !Who.here) { Cut(); return; }
            // words arrive at the speed of speech, however fast or slow the mind is
            if (seenChars < full.Length && Time.unscaledTime > hold) seenChars = Mathf.Min(full.Length, seenChars + dt * Mathf.Max(Mind.voiced ? 19 : 34, (full.Length - seenChars) * (Mind.voiced ? .22f : .9f))); if (words.text != full) words.text = full; words.maxVisibleCharacters = Mathf.CeilToInt(seenChars); Flow(); Place(false);
            bool listen = waiting && full == ""; listening.color = Color.white.A(listen ? .25f + .5f * Mathf.Abs(Mathf.Sin(Time.unscaledTime * 2.4f)) : 0);
            if (!waiting && choice.alpha > .9f) { if (Keyboard.current != null && !Ui.Typing) { for (int i = 0; i < 4; i++) if (Keyboard.current[Key.Digit1 + i].wasPressedThisFrame) { var t = options.Find("say " + (i + 1)); if (t != null) t.GetComponent<Tap>().did(); break; } if (Keyboard.current.enterKey.wasPressedThisFrame && !Ui.pad) pen.ActivateInputField(); } bool typing = pen != null && pen.isFocused; if (!typing && patience < 1e6f) { quiet += dt; if (thread != null) { thread.rectTransform.sizeDelta = new Vector2(130 * Mathf.Clamp01(1 - quiet / patience), 1.5f); } if (quiet > patience) Silence(); } }
        }
        // the page grows downwards as they speak
        float lastH = -1; void Flow() { float y = 34; if (mine.text != "") { float h = K.High(mine, Wide); mine.rectTransform.sizeDelta = new Vector2(Wide, h); y += h + 8; } if (words.rectTransform.anchoredPosition.y != -y) words.rectTransform.anchoredPosition = new Vector2(0, -y); listening.rectTransform.anchoredPosition = new Vector2(2, -y - 16); float wh = full == "" ? (last == null && !waiting ? 0 : 46) : K.High(words, Wide); if (Mathf.Abs(wh - lastH) > .5f) { lastH = wh; words.rectTransform.sizeDelta = new Vector2(Wide, wh); } options.anchoredPosition = new Vector2(0, -(y + wh + 22)); }

        void Place(bool now)
        {
            var hud = (RectTransform)at.parent; float w = hud.rect.width, h = hud.rect.height; Vector2 want; var cam = Camera.main; float tall = -options.anchoredPosition.y + options.sizeDelta.y; if (phone) want = new Vector2(w * .5f - Wide - 60, h * .32f);
            else if (body != null && body.head != null && cam != null) { var v = cam.WorldToViewportPoint(body.head.position); if (v.z < .1f) v = new Vector3(.5f, .6f, 1); if (now) side = v.x < .56f ? 1 : -1; float gap = Mathf.Clamp(.17f / Mathf.Max(.5f, v.z) * h * .9f, 90, 330); float x = side > 0 ? v.x * w + gap : v.x * w - gap - Wide; want = new Vector2(x, (1 - v.y) * h + 26); } else want = new Vector2(w * .56f, h * .34f);
            want.x = Mathf.Clamp(want.x, 90, w - Wide - 90); want.y = Mathf.Clamp(want.y, 80, Mathf.Max(80, h - tall - 70)); var p = new Vector2(want.x, -want.y); at.anchoredPosition = now ? p : Vector2.Lerp(at.anchoredPosition, p, 1 - Mathf.Exp(-Time.unscaledDeltaTime * 6)); shade.rectTransform.sizeDelta = new Vector2(Wide + 520, tall + 420);
        }
    }
}
