using UnityEngine;

namespace DS
{
    // One real string for the workbench: struck, bent and tuned while it sounds. The same idea as Tools/Show/strings.py, small enough for the audio thread.
    [RequireComponent(typeof(AudioSource))]
    public class Pluck : MonoBehaviour
    {
        public volatile float hz = 55, damp = .996f, gain = .5f; float[] b = new float[8192]; int w, sr; float lp, dc; volatile float hit; System.Random r = new System.Random(3); float out1;
        void Awake() { sr = AudioSettings.outputSampleRate; var a = GetComponent<AudioSource>(); a.spatialBlend = 0; a.loop = true; a.clip = AudioClip.Create("silence", 1024, 1, sr, false); a.Play(); }
        public void Strike(float v) => hit = v; public float Level => Mathf.Abs(out1);
        void OnAudioFilterRead(float[] d, int ch)
        {
            for (int i = 0; i < d.Length; i += ch)
            {
                float n = sr / Mathf.Max(20, hz) - .5f; int k = (int)n; float f = n - k; if (hit > 0) { float v = hit; hit = 0; int L = Mathf.Max(8, (int)(n * .14f)); for (int j = 0; j < 8192; j++) b[j] *= .3f; for (int j = 0; j < (int)n; j++) b[(w - 1 - j) & 8191] += v * ((j < L ? 1 : -.16f) + ((float)r.NextDouble() - .5f) * .5f); }
                float x = b[(w - k) & 8191] * (1 - f) + b[(w - k - 1) & 8191] * f; lp += (x - lp) * .62f; float y = lp * damp; dc += (y - dc) * .001f; b[w & 8191] = y - dc * .1f; w++; float o = y * gain; out1 = o; for (int c = 0; c < ch; c++) d[i + c] += o;
            }
        }
    }
}
