using System;
using System.Collections.Generic;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#else
using UnityEngine.Rendering.Universal;
#endif
using UnityEngine.UI;

namespace DS
{
    // What the player's body has to say. No bars: eyelids, colour, breath, and a small sign that comes when something presses and goes again.
    public class Senses : MonoBehaviour
    {
        // Read by others. breath: 0..1 in and out, for the camera and the sound. muffle: how far the world is behind cotton wool. ring: tinnitus.
        public static float breath, effort, muffle, ring, tired, shake; public static float cold;       // cold and effort are set from outside: standing in a T-shirt in the yard, carrying a cab
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { breath = effort = muffle = ring = tired = shake = cold = 0; }

        class Sign { public string id; public Func<Person, float> v; public TextMeshProUGUI t; public CanvasGroup g; public int step; public float until; }
        readonly List<Sign> signs = new List<Sign>(); static RectTransform signsRow; internal static void Front(RectTransform hud) => signsRow.SetParent(hud, false); Image edge; ColorAdjustments tone; ChromaticAberration split; Volume vol; float blink = 5, lid, phase, nextThought = 40; int thoughts;

        internal static void Make(RectTransform hud) { var g = K.Full(hud, "senses"); g.gameObject.AddComponent<Senses>().Build(g); }
        void Build(RectTransform g)
        {
            edge = K.Paint(K.Full(g, "edge"), Color.black.A(0)); edge.sprite = K.Picture("edge"); var row = K.Pin(g, "signs", 0, 0, 52, 46, 500, 44); signsRow = row;
            void S(string id, Func<Person, float> v) { var b = K.Box(row, id, 0, 0, 40, 40); var s = new Sign { id = id, v = v, g = K.Group(b) }; K.Art(b, "soft", Color.black.A(.5f), -34, -34, 108, 108); s.t = K.Icon(b, id == "back" ? "back_pain" : id, 36, Color.white, 2, 2); s.g.alpha = 0; signs.Add(s); }
            S("toilet", p => p[Need.Toilet]); S("thirst", p => p[Need.Water]); S("hunger", p => p[Need.Food]); S("sleep", p => p[Need.Sleep]); S("cold", _ => cold); S("voice", p => p.role == Role.Vocals ? 1 - p.body.voice : (1 - p.body.voice) * .7f); S("hands", p => 1 - p.body.hands); S("back", p => 1 - p.body.back); S("hearing", p => 1 - p.body.ears);
            var o = new GameObject("Senses volume"); DontDestroyOnLoad(o); vol = o.AddComponent<Volume>(); vol.isGlobal = true; vol.priority = 40; var pr = ScriptableObject.CreateInstance<VolumeProfile>(); vol.sharedProfile = pr; tone = pr.Add<ColorAdjustments>(); tone.saturation.overrideState = true; split = pr.Add<ChromaticAberration>(); split.intensity.overrideState = true; vol.weight = 1;
        }

        void Update()
        {
            var me = Tour.me; float dt = Time.unscaledDeltaTime; if (me == null || Menu.Open) { edge.color = Color.black.A(0); if (!Hud.Waking) Hud.Lid(0); foreach (var s in signs) s.g.alpha = 0; return; }
            float On(float v, float a, float b) => Mathf.SmoothStep(0, 1, Mathf.InverseLerp(a, b, v)); tired = On(me[Need.Sleep], .7f, 1.08f) * (1 - .55f * On(me.body.rush, .3f, .9f));      /* adrenaline keeps eyes open */ float dry = On(me[Need.Water], .75f, 1), low = On(.4f - me.mood, 0, .35f), drunk = On(me.body.drunk, .25f, 1);
            muffle = Mathf.Clamp01(tired * .35f + drunk * .3f + On(1 - me.body.ears, .3f, 1) * .5f + (me.body.rush < .35f && me.body.rush > .05f && me.act != "play" ? .25f : 0)); ring = On(1 - me.body.ears, .15f, .9f); shake = Mathf.Max(On(cold, .6f, 1), On(1 - me.body.hands, .6f, 1) * .5f);
            phase += dt * Mathf.Lerp(1.45f, 3.4f, Mathf.Max(effort, On(me.body.rush, .3f, 1) * .7f)); breath = .5f + .5f * Mathf.Sin(phase);
            edge.color = Color.black.A(Mathf.Clamp01(tired * .26f + dry * .2f + low * .22f + Mathf.Sin(phase) * .03f * (tired + dry))); tone.saturation.value = -(tired * 26 + low * 22 + dry * 12); split.intensity.value = drunk * .45f + tired * .05f; Eyes(dt); Signs(me, dt); Thoughts(me);
        }

        // Tired eyes do not blur. They close, a little longer every time.
        void Eyes(float dt)
        {
            if (Hud.Waking) return; blink -= dt * (Jobs.Now != null && blink > 0 ? .5f : 1); float len = Mathf.Lerp(.16f, .42f, tired); if (blink < -len) blink = Mathf.Lerp(9, 3.2f, tired) * UnityEngine.Random.Range(.7f, 1.4f); float closed = tired < .15f ? 0 : blink < 0 ? Mathf.Sin(Mathf.Clamp01(-blink / len) * Mathf.PI) : 0; float rest = tired * .13f + Mathf.Sin(Time.unscaledTime * .37f) * .03f * tired; lid = Mathf.Max(rest, Mathf.Lerp(rest, 1, closed)); Hud.Lid(Phone.Up || Talk.Open ? lid * .5f : lid);
        }

        // A sign comes when a line is crossed and leaves by itself. Only what cannot wait any more stays.
        void Signs(Person me, float dt)
        {
            float x = 0; foreach (var s in signs)
            {
                float v = s.v(me); int step = v > .92f ? 3 : v > .8f ? 2 : v > .66f ? 1 : 0; if (step > s.step) s.until = Time.unscaledTime + 6; s.step = step; bool on = Time.unscaledTime < s.until || step == 3; float want = !on || Phone.Up ? 0 : step == 3 ? .62f + .3f * Mathf.Sin(Time.unscaledTime * 2.2f) : .85f; s.g.alpha = Mathf.MoveTowards(s.g.alpha, want, dt * 1.4f); var r = (RectTransform)s.g.transform; if (s.g.alpha > 0) { r.anchoredPosition = Vector2.Lerp(r.anchoredPosition, new Vector2(x, 0), 1 - Mathf.Exp(-dt * 7)); x += 58; }
            }
        }
        // Shown by the lead when the player asks the body directly (hold a key), or at the start of a day.
        public static void Ask() { var s = FindAnyObjectByType<Senses>(); if (s != null) foreach (var q in s.signs) if (q.step > 0) q.until = Time.unscaledTime + 5; }

        void Thoughts(Person me)
        {
            if (Time.unscaledTime < nextThought || Ui.Busy) return; nextThought = Time.unscaledTime + 9; string worst = null; float top = .8f; void T(string id, float v) { if (v > top) { top = v; worst = id; } }
            foreach (var s in signs) T(s.id, s.id == "toilet" ? s.v(me) - .14f : s.v(me)); T("wash", me[Need.Wash]); T("quiet", me[Need.Quiet]); T("company", me[Need.Company]); if (worst == null) return; Hud.Think(Words.Thought(worst, thoughts++)); nextThought = Time.unscaledTime + 150;
        }
    }
}
