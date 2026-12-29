using UnityEngine;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS
{
    // Mixes the light that was traced for the bus: what comes in from the street, the strips along the floor, the ceiling lamps, the reading lamps.
    // Also lends real lamps to the people in it, since they move and the traced light does not.
    [ExecuteAlways]
    public class BusLight : MonoBehaviour
    {
        public static BusLight It; public enum Deck { Bunks, Down, Rear }
        // 0 off .. 1 full. Anybody may change these; Hour() sets them by the clock until somebody does.
        public static readonly float[] lamps = { 0, .5f, .5f }; public static readonly float[] strips = { 1, 1, 1 }; public static bool byHand;
        public static readonly float[] open = new float[16], read = new float[16];
        public BusBunk[] bunks; public UnityEngine.Light[] daylight, lampLight; public int[] daylightDeck, lampDeck; public float[] daylightLumen, lampLumen; public GameObject[] inside; public Bounds shell;
#if DS_HDRP
        public HDAdditionalReflectionData[] mirrors;
#endif
        static bool stale = true; public static void Mark() => stale = true;
        static readonly Vector4[] lm = new Vector4[16], bk = new Vector4[16]; static readonly int LmId = Shader.PropertyToID("_DSLm"), BunkId = Shader.PropertyToID("_DSBunk"), BusId = Shader.PropertyToID("_DSBus");
        // Nits of each source, against the strength it had when it was traced
        // daylight is lifted for the room only: what one sees through the window keeps its own light
        const float StripNits = 190 / 40f, LampNits = 9000 / 40f, ReadNits = 14000 / 100f; float mirrored = -999, mirroredLamps; bool seen = true;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { It = null; stale = true; byHand = false; lamps[0] = 0; lamps[1] = lamps[2] = .5f; strips[0] = strips[1] = strips[2] = 1; for (int i = 0; i < 16; i++) open[i] = read[i] = 0; }
        void OnEnable() { It = this; stale = true; mirrored = -999; Shader.SetGlobalVector(BusId, transform.position); Daylight.Roof(0, new Bounds(transform.position + new Vector3(0, 2.2f, 0), new Vector3(14, 3.6f, 2.5f))); }
        void OnDisable() { if (It == this) It = null; }

        // On a bus somebody always leaves the light on downstairs.
        void Hour()
        {
            if (byHand) return; float h = Daylight.minute / 60, evening = Mathf.Clamp01((h - 16.5f) * .8f) + (h < 5 ? 1 : 0); lamps[0] = h > 17 || h < 2 ? .6f : h > 6 && h < 13 ? .45f : .25f; lamps[1] = Mathf.Max(Mathf.Clamp01(evening), h > 6 && h < 12.5f ? .6f : .35f); lamps[2] = Mathf.Max(Mathf.Clamp01(evening) * .8f, .4f);
        }

        public void Refresh() { stale = true; Shader.SetGlobalVector(BusId, transform.position); LateUpdate(); }
        void LateUpdate()
        {
            bool near = Near(); if (near != seen && Application.isPlaying) { seen = near; foreach (var g in inside) if (g != null) g.SetActive(near); }
            if (!stale || !near && Application.isPlaying) return; stale = false; Hour();
            Color street = Daylight.Street, strip = new Color(1, .60f, .30f), warm = new Color(1, .84f, .66f);
            for (int d = 0; d < 3; d++) { lm[d * 4] = street * 3.5f;      /* the eye evens out a dark room and a bright window; a camera does not */ float k = d == 0 ? 11 : 1;      /* four small spots for eight metres of alley: they have to work harder */ Put(d * 4 + 1, Color.white * (StripNits * strips[d] * (d == 0 ? 8 : 1)), strips[d]); Put(d * 4 + 2, new Color(1, .80f, .58f) * (LampNits * k * lamps[d]), lamps[d]); Put(d * 4 + 3, Color.white * ReadNits, 1); }
            for (int i = 0; i < 16; i++) { int k = bunks != null && i < bunks.Length && bunks[i] != null ? bunks[i].place : i; bk[k] = new Vector4(open[i], read[i], 0, 0); }
            Shader.SetGlobalVectorArray(LmId, lm); Shader.SetGlobalVectorArray(BunkId, bk); Bodies(street, warm); Mirrors();
        }
#if !DS_HDRP
        // For the eye of the browser version: which deck a point of the bus is on, and what a source is worth there in nits.
        public static int Set(Vector3 l) => l.y < 2.18f ? 1 : l.x > 4.8f ? 2 : 0;
        public static float Power(int deck, int source) { var v = lm[deck * 4 + source]; return .2126f * v.x + .7152f * v.y + .0722f * v.z; }
#endif
        static void Put(int i, Color c, float on) => lm[i] = new Vector4(c.r, c.g, c.b, on);

        void Bodies(Color street, Color warm)
        {
            float s = .2126f * street.r + .7152f * street.g + .0722f * street.b;
            for (int i = 0; i < daylight.Length; i++) if (daylight[i] != null) { daylight[i].color = s > 0 ? street / Mathf.Max(street.maxColorComponent, 1e-4f) : Color.white; daylight[i].intensity = daylightLumen[i] * s; daylight[i].enabled = s > .01f; }
            for (int i = 0; i < lampLight.Length; i++) if (lampLight[i] != null) { float on = lamps[lampDeck[i]]; lampLight[i].color = warm; lampLight[i].intensity = lampLumen[i] * on; lampLight[i].enabled = on > .01f; }
        }

        // The shine on varnish and chrome comes from small pictures of the room, taken again when the light has changed enough to notice.
        void Mirrors()
        {
            float sum = lamps[0] + lamps[1] * 2 + lamps[2] * 3; if (Mathf.Abs(Daylight.minute - mirrored) < 15 && Mathf.Abs(sum - mirroredLamps) < .15f) return; mirrored = Daylight.minute; mirroredLamps = sum;
#if DS_HDRP
            if (mirrors != null) foreach (var m in mirrors) if (m != null) m.RequestRenderNextUpdate();
#endif
        }
        bool Near() { var c = Camera.main; if (c == null) return true; var p = c.transform.position - transform.position; return p.x > -26 && p.x < 26 && p.y > -1.5f && p.z > -9 && p.z < 7; }
    }
}
