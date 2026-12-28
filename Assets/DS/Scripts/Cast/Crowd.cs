using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // The audience. Every fan is a plain MeshRenderer; bones are read from a texture in the shader, so four hundred cost almost nothing on the CPU.
    public static class Crowd
    {
        public static float energy = .3f, applause; public static float phase, bpm = 120;   // both 0 to 1, set them any time; phase counts beats
        static float shown = .3f; static CrowdBook book; static readonly int Now = Shader.PropertyToID("_DSCrowd");
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { energy = .3f; applause = clapping = 0; phase = 0; bpm = 120; shown = .3f; book = null; own = false; looked = false; lastPhase = -1; }
        static bool own; static float clapping; public static void Clock(float beats) { own = true; phase = beats; }      // Show can drive the beat; without it we count at bpm
        // Show is another assembly that knows nothing of us: ten times a second we look at its beat and its energy
        static System.Reflection.FieldInfo gigIt, gigBar, gigBeat, gigPhase, gigPlaying, showEnergy, showCheer; static bool looked; static float ask; static double lastPhase = -1; static float lastAsk;
        static void Listen()
        {
            if (Time.time < ask) return; ask = Time.time + .1f; if (!looked) { looked = true; foreach (var a in System.AppDomain.CurrentDomain.GetAssemblies()) if (a.GetName().Name == "DS.Show") foreach (var t in a.GetTypes()) { if (t.Name == "Gig") { gigIt = t.GetField("It"); gigBar = t.GetField("bar"); gigBeat = t.GetField("beat"); gigPhase = t.GetField("beatPhase"); gigPlaying = t.GetField("playing"); } if (t.Name == "Crowd") { showEnergy = t.GetField("energy"); showCheer = t.GetField("cheer"); } } }
            if (showEnergy != null) energy = Mathf.Max((float)showEnergy.GetValue(null), 0); if (showCheer != null) applause = Mathf.Clamp01((float)showCheer.GetValue(null) * 1.3f); var g = gigIt?.GetValue(null) as Object; if (!g || gigBar == null || gigBeat == null || !(bool)gigPlaying.GetValue(g)) { lastPhase = -1; return; }
            int beat = (int)gigBeat.GetValue(g); double now = (beat < 5 ? (int)gigBar.GetValue(g) * 4 : 0) + beat + (float)gigPhase.GetValue(g); if (lastPhase >= 0 && now > lastPhase && Time.time > lastAsk) bpm = Mathf.Lerp(bpm, Mathf.Clamp((float)(now - lastPhase) / (Time.time - lastAsk) * 60, 50, 260), .3f); lastPhase = now; lastAsk = Time.time; float off = Mathf.Repeat((float)(now % 8) - phase % 8 + 4, 8) - 4; phase += Mathf.Abs(off) > .5f ? off : off * .4f;
        }
        public static void Beat() { Listen(); if (!own) phase += Time.deltaTime * bpm / 60; shown = Mathf.MoveTowards(shown, Mathf.Clamp01(energy), Time.deltaTime * .5f); Shader.SetGlobalVector(Now, new Vector4(shown, phase, Time.time, clapping)); clapping = Mathf.MoveTowards(clapping, Mathf.Clamp01(applause), Time.deltaTime * 1.2f); }

        public static GameObject Fan(int seed, Transform parent)
        {
            if (!book) book = Resources.Load<CrowdBook>("Cast/crowd"); var g = new GameObject("fan"); g.layer = Layer.Actor; g.transform.SetParent(parent, false); if (!book || book.meshes.Length == 0) return g; int k = Mathf.Abs(seed * 7919 + 13) % book.meshes.Length; g.AddComponent<MeshFilter>().sharedMesh = book.meshes[k]; var r = g.AddComponent<MeshRenderer>(); r.sharedMaterial = book.material; r.shadowCastingMode = seed % 3 == 0 ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.Off;
            float s = .95f + .10f * Mathf.Abs(Mathf.Sin(seed * 12.9898f)); g.transform.localScale = Vector3.one * s; return g;
        }
    }
}
