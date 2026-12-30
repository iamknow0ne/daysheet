using System;
using System.IO;
using System.Net.Http;
using System.Text;
using System.Threading;
using Newtonsoft.Json.Linq;

namespace DS.Brain
{
    // The better voice: Ming 3.0 on the graphics chip, in a program of its own (Tools/Voice/serve.py). It can laugh, sigh, hesitate and be angry; every person has a sample of their own.
    // Where it lies stands in voices/run.json beside the saves. Without it, or while it wakes, the small voice in Larynx speaks.
    public sealed class Ming : IDisposable
    {
        readonly HttpClient http; readonly string url, cast; public static string state = "not here"; volatile bool up; int fails; public bool Up => up && fails < 4 && clock.ElapsedMilliseconds > rest;      /* somebody else has the graphics chip: the small voice speaks for a while */ static readonly System.Diagnostics.Stopwatch clock = System.Diagnostics.Stopwatch.StartNew(); long rest; public bool cut; public static volatile float speed = 3;      /* seconds of speech made in a second */

        public static Ming Start(string folder)
        {
            try
            {
                var f = Path.Combine(folder, "voices", "run.json"); if (!File.Exists(f)) return null; var j = JObject.Parse(File.ReadAllText(f)); string python = (string)j["python"], script = (string)j["script"], model = (string)j["model"], cast = (string)j["cast"]; if (!File.Exists(python) || !File.Exists(script) || !File.Exists(Path.Combine(model, "model.safetensors"))) { state = "not complete"; return null; }
                int port = Engine.Door_(); var key = Guid.NewGuid().ToString("N"); if (!Engine.Keep("voice", folder, Engine.Q(python) + " -u " + Engine.Q(script) + " " + port + " " + key + " " + Engine.Q(model) + " " + Engine.Q(cast))) return null; state = "waking"; return new Ming("http://127.0.0.1:" + port, key, cast);
            }
            catch (Exception e) { state = e.Message; return null; }
        }
        Ming(string url, string key, string cast)
        {
            this.url = url; this.cast = cast; http = new HttpClient(new HttpClientHandler { UseProxy = false }) { Timeout = TimeSpan.FromSeconds(14) }; http.DefaultRequestHeaders.TryAddWithoutValidation("Authorization", "Bearer " + key);
            var t = new Thread(() => { for (int i = 0; i < 160 && !up; i++) { if (Brain.Door.Get(url, "/health", 900, out _) == 200) { up = true; state = "ready"; return; } Thread.Sleep(500); } if (!up) state = "did not wake"; }) { IsBackground = true, Name = "voice door" }; t.Start();
        }
        public bool Knows(string who) => File.Exists(Path.Combine(cast, who + ".wav"));

        // Piece by piece while it is made: got is told of every piece, on this thread. Returns how much there was; 0: somebody else has to say it. Waits; call it from the voices' own thread.
        public int Speak(string who, string words, string lang, string feel, Action<float[], int> got)
        {
            int all = 0; cut = false; var began = System.Diagnostics.Stopwatch.StartNew(); double first = 0; try
            {
                var body = new JObject { ["who"] = who, ["words"] = words, ["lang"] = lang, ["feel"] = feel, ["steps"] = steps, ["live"] = true }.ToString(Newtonsoft.Json.Formatting.None); using var q = new HttpRequestMessage(HttpMethod.Post, url + "/say") { Content = new StringContent(body, Encoding.UTF8, "application/json") }; using var late = new CancellationTokenSource(4200);
                using var r = http.SendAsync(q, HttpCompletionOption.ResponseHeadersRead, late.Token).GetAwaiter().GetResult(); if (!r.IsSuccessStatusCode) { fails++; state = "error " + (int)r.StatusCode; return 0; }
                int rate = 44100; if (r.Headers.TryGetValues("X-Rate", out var v)) foreach (var x in v) int.TryParse(x, out rate); using var s = r.Content.ReadAsStreamAsync().GetAwaiter().GetResult(); var b = new byte[1 << 16]; int have = 0;
                while (true) { int n = s.ReadAsync(b, have, b.Length - have, late.Token).GetAwaiter().GetResult(); have += n; int whole = have / 2; if (whole > 0 && (n == 0 || whole > 800)) { var f = new float[whole]; for (int i = 0; i < whole; i++) f[i] = (short)(b[2 * i] | b[2 * i + 1] << 8) / 32768f; got(f, rate); if (all == 0) { first = began.Elapsed.TotalSeconds; late.CancelAfter(3000 + words.Length * 200); } all += whole; if (have % 2 == 1) b[0] = b[have - 1]; have %= 2; } if (n == 0) break; }
                double took = began.Elapsed.TotalSeconds - first; if (all > rate) speed = (float)(all / (double)rate / Math.Max(.05, took)); if (first > 3) Rest(); if (all > 0) { fails = 0; state = "ready"; } return all;
            }
            catch (OperationCanceledException) { cut = true; state = "too slow"; Rest(); return all; }
            catch (Exception e) { cut = true; fails++; state = e.GetType().Name; if (fails >= 4) new Thread(() => { Thread.Sleep(45000); fails = 0; }) { IsBackground = true }.Start(); return all; }
        }
        void Rest() => rest = clock.ElapsedMilliseconds + 25000;
        public static int steps = 10;
        public void Dispose() { up = false; http.Dispose(); Engine.Halt("voice"); }
    }
}
