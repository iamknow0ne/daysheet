using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using System.Text.RegularExpressions;
using Newtonsoft.Json.Linq;

namespace DS.Brain
{
    // One made-up voice: two preset styles mixed, and a throat a little longer or shorter than average.
    public class Tone { public string a = "M1", b = "M1"; public float mix, throat = 1, pace = 1; }

    // Text to speech on the processor, after Supertonic 3 (code MIT, weights OpenRAIL-M). Use from one thread only.
    public sealed class Larynx : IDisposable
    {
        readonly Ort ort; readonly string dir; readonly IntPtr duration, text, estimator, vocoder; readonly int[] letters; readonly Dictionary<string, (float[] ttl, float[] dp)> styles = new Dictionary<string, (float[], float[])>();
        public readonly int rate, chunk, width; readonly Random rng; static readonly Regex Space = new Regex(@"\s+", RegexOptions.Compiled);

        public Larynx(string dir, int threads, int seed = 5)
        {
            rng = new Random(seed);             this.dir = dir; var c = JObject.Parse(File.ReadAllText(dir + "/tts.json")); rate = (int)c["ae"]["sample_rate"]; chunk = (int)c["ae"]["base_chunk_size"] * (int)c["ttl"]["chunk_compress_factor"]; width = (int)c["ttl"]["latent_dim"] * (int)c["ttl"]["chunk_compress_factor"];
            letters = Ints(File.ReadAllText(dir + "/unicode_indexer.json")); ort = new Ort(threads);
            duration = ort.Load(dir + "/duration_predictor.onnx"); text = ort.Load(dir + "/text_encoder.onnx"); estimator = ort.Load(dir + "/vector_estimator.onnx"); vocoder = ort.Load(dir + "/vocoder.onnx");
        }

        static int[] Ints(string json) { var r = new List<int>(70000); int v = 0; bool minus = false, any = false; foreach (char k in json) if (k >= '0' && k <= '9') { v = v * 10 + k - '0'; any = true; } else { if (any) r.Add(minus ? -v : v); if (k == '-') minus = true; else minus = false; v = 0; any = false; } return r.ToArray(); }
        static float[] Floats(JToken t) { var r = new List<float>(); void Walk(JToken x) { if (x is JArray a) foreach (var y in a) Walk(y); else r.Add((float)x); } Walk(t); return r.ToArray(); }

        (float[] ttl, float[] dp) Style(string name)
        {
            if (styles.TryGetValue(name, out var s)) return s; var j = JObject.Parse(File.ReadAllText(dir + "/" + name + ".json")); return styles[name] = (Floats(j["style_ttl"]["data"]), Floats(j["style_dp"]["data"]));
        }
        static float[] Mix(float[] a, float[] b, float k) { if (k <= 0 || a == b) return a; var r = new float[a.Length]; for (int i = 0; i < r.Length; i++) r[i] = a[i] + (b[i] - a[i]) * k; return r; }

        static string Clean(string s, string lang)
        {
            s = s.Replace("…", "...").Replace("—", ", ").Replace("–", "-").Replace("«", "").Replace("»", "").Replace("“", "").Replace("”", "").Replace("\"", "").Replace("’", "'").Replace("/", " ").Replace("_", " ");
            s = Space.Replace(s.Normalize(NormalizationForm.FormKD), " ").Trim(); if (s.Length > 0 && ".!?;:,'".IndexOf(s[s.Length - 1]) < 0) s += "."; return "<" + lang + ">" + s + "</" + lang + ">";
        }

        // Mono samples at Rate(tone). steps: 5 quick, 8 better. slow > 1 for tired mouths.
        public float[] Speak(string words, string lang, Tone tone, int steps, float slow = 1)
        {
            var s = Clean(words, lang); int n = s.Length; var ids = new long[n]; var mask = new float[n]; for (int i = 0; i < n; i++) { int k = s[i] < letters.Length ? letters[s[i]] : 0; ids[i] = k < 0 ? 0 : k; mask[i] = 1; }
            var a = Style(tone.a); var b = Style(tone.b); var ttl = Mix(a.ttl, b.ttl, tone.mix); var dp = Mix(a.dp, b.dp, tone.mix); long L = n; var tt = new long[] { 1, ttl.Length / 256, 256 }; var td = new long[] { 1, dp.Length / 16, 16 };
            float sec = ort.Run(duration, "duration", new Ort.In("text_ids", ids, 1, L), new Ort.In("style_dp", dp, td), new Ort.In("text_mask", mask, 1, 1, L))[0] * slow / (1.05f * tone.pace * tone.throat);     // a longer throat is played back slower: pay for it here
            var emb = ort.Run(text, "text_emb", new Ort.In("text_ids", ids, 1, L), new Ort.In("style_ttl", ttl, tt), new Ort.In("text_mask", mask, 1, 1, L)); long E = emb.Length / n;
            int len = Math.Max(1, (int)((sec * rate + chunk - 1) / chunk)); var x = new float[width * len]; for (int i = 0; i < x.Length; i++) x[i] = (float)(Math.Sqrt(-2 * Math.Log(1 - rng.NextDouble())) * Math.Cos(2 * Math.PI * rng.NextDouble()));
            var lm = new float[len]; for (int i = 0; i < len; i++) lm[i] = 1; var total = new float[] { steps };
            for (int k = 0; k < steps; k++)
                x = ort.Run(estimator, "denoised_latent", new Ort.In("noisy_latent", x, 1, width, len), new Ort.In("text_emb", emb, 1, E, L), new Ort.In("style_ttl", ttl, tt), new Ort.In("text_mask", mask, 1, 1, L), new Ort.In("latent_mask", lm, 1, 1, len), new Ort.In("total_step", total, 1), new Ort.In("current_step", new float[] { k }, 1));
            var w = ort.Run(vocoder, "wav_tts", new Ort.In("latent", x, 1, width, len)); int end = Math.Min(w.Length, (int)(sec * rate)); return Finish(w, end);
        }
        public int Rate(Tone t) => (int)(rate / t.throat);

        // Cuts the silence at both ends, brings everybody to the same loudness, no clicks.
        float[] Finish(float[] w, int end)
        {
            int a = 0, z = end - 1; while (a < z && Math.Abs(w[a]) < .008f) a++; while (z > a && Math.Abs(w[z]) < .008f) z--; a = Math.Max(0, a - rate / 50); z = Math.Min(w.Length - 1, z + rate / 25); int n = z - a + 1; var r = new float[n]; Array.Copy(w, a, r, 0, n);
            double sum = 0; int loud = 0; foreach (var v in r) if (Math.Abs(v) > .02f) { sum += v * v; loud++; } float g = loud > 0 ? Math.Min(4, .13f / (float)Math.Sqrt(sum / loud)) : 1; int f = Math.Min(n / 2, rate / 120);
            for (int i = 0; i < n; i++) { float v = r[i] * g, e = Math.Min(1, Math.Min(i, n - 1 - i) / (float)Math.Max(1, f)); r[i] = (float)Math.Tanh(v * 1.1) * .95f * e; } return r;
        }
        public void Dispose() => ort.Dispose();
    }
}
