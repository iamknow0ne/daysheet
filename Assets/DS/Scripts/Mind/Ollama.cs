using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Net.Sockets;
using System.Text;
using System.Threading;
using System.Threading.Tasks;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;

// The line to the local model. No UnityEngine here: it compiles and is tested in a plain console.
namespace DS.Brain
{
    public enum End { Ok, Offline, NoModel, Busy, Timeout, Cancelled, Broken }

    public class Answer
    {
        public End end; public string text = "", why; public JObject json;      // json is null unless end == Ok
        public int firstMs, totalMs, promptTokens, cachedTokens, outTokens;
    }

    // Work for the main thread. Network threads only ever Post; the game calls Drain once per frame.
    public sealed class MainThread
    {
        readonly ConcurrentQueue<Action> q = new ConcurrentQueue<Action>();
        public void Post(Action a) => q.Enqueue(a);
        public void Drain(double maxMs = 1)
        {
            var w = Stopwatch.StartNew();
            while (w.Elapsed.TotalMilliseconds < maxMs && q.TryDequeue(out var a)) a();
        }
    }

    public sealed class Ollama : IDisposable
    {
        HttpClient http; string key; readonly CancellationTokenSource life = new CancellationTokenSource();
        public bool Own { get; private set; }                                   // talking to our own server (Engine), which speaks another dialect
        public Ollama(string url = "http://127.0.0.1:11434")                    // not "localhost": skips the IPv6 attempt
        { http = new HttpClient { BaseAddress = new Uri(url), Timeout = Timeout.InfiniteTimeSpan }; }

        public void Use(string url, string key) { Own = true; this.key = key; http = new HttpClient { BaseAddress = new Uri(url), Timeout = Timeout.InfiniteTimeSpan }; }
        // Is the server at this address ready to answer?
        public static Task<bool> Ready(string url) => Task.Run(() => Door.Get(url, "/health", 1500, out _) == 200);

        // The same request for our own server. A talk keeps its seat, so the character stays in memory: the one that is going on has one of the first two, what somebody would say next has the other, everything else shares the third.
        internal static string Translate(string body)
        {
            var o = JObject.Parse(body); var m = (JArray)o["messages"]; var opt = o["options"];
            var r = new JObject { ["messages"] = m, ["stream"] = true, ["max_tokens"] = opt?["num_predict"] ?? 100, ["temperature"] = opt?["temperature"] ?? .8, ["top_p"] = opt?["top_p"] ?? .95, ["cache_prompt"] = true, ["id_slot"] = opt?["seat"] ?? 2, ["chat_template_kwargs"] = new JObject { ["enable_thinking"] = false } };
            if (o["format"] is JObject f) { var g = Words(f); if (g != null) r["grammar"] = g; else r["response_format"] = new JObject { ["type"] = "json_schema", ["json_schema"] = new JObject { ["name"] = "a", ["strict"] = true, ["schema"] = f } }; } return r.ToString(Formatting.None);
        }
        // Answers made only of words from a list are written without a single superfluous sign: half the time.
        static string Words(JObject f)
        {
            var g = new StringBuilder("root ::= \"{"); bool first = true;
            foreach (var p in ((JObject)f["properties"]).Properties()) { if (!(p.Value["enum"] is JArray e)) return null; g.Append(first ? "" : ",").Append("\\\"").Append(p.Name).Append("\\\":\\\"\" ("); for (int i = 0; i < e.Count; i++) g.Append(i > 0 ? " | \"" : "\"").Append((string)e[i]).Append('"'); g.Append(") \"\\\""); first = false; }
            return g.Append("}\"").ToString();
        }

        // body is ready-made JSON, built on the main thread. onText runs on a pool thread. Never throws.
        public Task<Answer> Chat(string body, Action<string> onText, int firstMs, int totalMs, CancellationToken ct) =>
            Task.Run(() => Run(body, onText, firstMs, totalMs, ct));            // Task.Run: Unity's context is never captured

        async Task<Answer> Run(string body, Action<string> onText, int firstMs, int totalMs, CancellationToken ct)
        {
            var r = new Answer(); var sb = new StringBuilder(); var clock = Stopwatch.StartNew();
            using var stop = CancellationTokenSource.CreateLinkedTokenSource(ct, life.Token);
            stop.CancelAfter(Math.Min(firstMs, totalMs));                       // first deadline: something must arrive
            HttpResponseMessage res = null; bool later = false; End Over() => ct.IsCancellationRequested || life.IsCancellationRequested ? End.Cancelled : End.Timeout;
            if (!Door.Open(http.BaseAddress, 400)) { r.end = End.Offline; r.why = "nobody at " + http.BaseAddress; r.totalMs = (int)clock.ElapsedMilliseconds; return r; }
            try
            {
                var req = new HttpRequestMessage(HttpMethod.Post, Own ? "/v1/chat/completions" : "/api/chat") { Content = new StringContent(Own ? Translate(body) : body, Encoding.UTF8, "application/json") }; if (Own) req.Headers.TryAddWithoutValidation("Authorization", "Bearer " + key); req.Headers.ConnectionClose = true;      // its own connection: a stream dropped half way must not be handed to the next request
                // The order to stop is never given to the request itself: it would answer with an exception on a network thread, and the built app has crashed while writing one down.
                var send = http.SendAsync(req, HttpCompletionOption.ResponseHeadersRead); if (!await First(send, stop.Token).ConfigureAwait(false)) { later = true; Leave(send, x => x.Dispose()); r.end = Over(); return r; } res = await send.ConfigureAwait(false);
                if (!res.IsSuccessStatusCode)
                {
                    r.why = await res.Content.ReadAsStringAsync().ConfigureAwait(false);
                    r.end = (int)res.StatusCode == 404 ? End.NoModel : (int)res.StatusCode == 503 ? End.Busy : End.Broken; return r;
                }
                // ReadLineAsync has no token in .NET Standard 2.1. Whoever stops walks away; when the next word comes in, the connection is closed, and that tells the server to stop.
                var lines = new StreamReader(await res.Content.ReadAsStreamAsync().ConfigureAwait(false), Encoding.UTF8);
                string l; bool done = false;
                while (!done)
                {
                    var read = lines.ReadLineAsync(); if (!await First(read, stop.Token).ConfigureAwait(false)) { var mine = res; later = true; Leave(read, _ => mine.Dispose()); r.text = sb.ToString(); r.end = Over(); return r; }
                    l = await read.ConfigureAwait(false); if (l == null) break;
                    if (l.Length == 0) continue; if (Own) { if (!l.StartsWith("data:", StringComparison.Ordinal)) continue; l = l.Substring(5).Trim(); if (l == "[DONE]") { done = true; continue; } } var o = JObject.Parse(l); var c = Own ? (o["choices"] as JArray)?.FirstOrDefault() : null;
                    if (o["error"] != null) { r.end = End.Broken; r.why = o["error"].ToString(); return r; }
                    var t = Own ? (string)c?["delta"]?["content"] : (string)o["message"]?["content"]; if (Own && o["timings"] is JObject g) { r.cachedTokens = (int?)g["cache_n"] ?? 0; r.promptTokens = r.cachedTokens + ((int?)g["prompt_n"] ?? 0); r.outTokens = (int?)g["predicted_n"] ?? 0; }
                    if (!string.IsNullOrEmpty(t))
                    {
                        if (sb.Length == 0) { r.firstMs = (int)clock.ElapsedMilliseconds; stop.CancelAfter(Math.Max(1, totalMs - r.firstMs)); }
                        sb.Append(t); onText?.Invoke(t);
                    }
                    if ((bool?)o["done"] == true)
                    {
                        done = true; r.promptTokens = (int?)o["prompt_eval_count"] ?? 0; r.cachedTokens = (int?)o["prompt_eval_cached_count"] ?? 0; r.outTokens = (int?)o["eval_count"] ?? 0;
                        if ((string)o["done_reason"] == "length") r.why = "cut off by num_predict";
                    }
                }
                r.text = sb.ToString();
                if (!done) { r.end = End.Broken; r.why = "stream ended early"; return r; }
                try { r.json = JObject.Parse(r.text); r.end = End.Ok; } catch (JsonException e) { r.end = End.Broken; r.why ??= e.Message; }
            }
            catch (Exception e)                                                 // a closed stream surfaces as several exception types
            {
                r.text = sb.ToString(); r.why = e.GetType().Name + ": " + e.Message;
                r.end = ct.IsCancellationRequested || life.IsCancellationRequested ? End.Cancelled : stop.IsCancellationRequested ? End.Timeout : e is HttpRequestException && Cause(e).GetType().Name == "SocketException" ? End.Offline : End.Broken;
            }
            finally { if (!later) res?.Dispose(); r.totalMs = (int)clock.ElapsedMilliseconds; }
            return r;
        }
        // True when the work is done, false when the order to stop came first. Nobody waits for work that may never come back, and nothing is thrown.
        static async Task<bool> First(Task work, CancellationToken stop)
        {
            if (work.IsCompleted) return true; var end = new TaskCompletionSource<bool>(TaskCreationOptions.RunContinuationsAsynchronously); using (stop.Register(() => end.TrySetResult(true))) return await Task.WhenAny(work, end.Task).ConfigureAwait(false) == work;
        }
        // Work that is still going on when we leave: tidy up after it, whatever becomes of it.
        static void Leave<T>(Task<T> work, Action<T> tidy) => work.ContinueWith(x => { var e = x.Exception; if (x.Status == TaskStatus.RanToCompletion) tidy(x.Result); }, TaskScheduler.Default);
        static Exception Cause(Exception e) { while (e.InnerException != null) e = e.InnerException; return e; }

        // Which models are installed? null when no server answers.
        public Task<List<string>> Models() => Task.Run<List<string>>(() =>
        {
            if (Door.Get(http.BaseAddress.ToString(), "/api/tags", 1500, out var list) != 200) return null;
            try { var r = new List<string>(); foreach (var m in (JArray)JObject.Parse(list)["models"]) r.Add((string)m["name"]); return r; }
            catch (Exception) { return null; }
        });
        public void Dispose() { life.Cancel(); http.Dispose(); }
    }

    // Knocks before going in. Asks a server on this machine without a single exception, also when there is none, or one that is still waking up.
    public static class Door
    {
        static Socket Knock(Uri u, int ms)
        {
            var s = new Socket(AddressFamily.InterNetwork, SocketType.Stream, ProtocolType.Tcp); var e = new SocketAsyncEventArgs { RemoteEndPoint = new IPEndPoint(IPAddress.TryParse(u.Host, out var ip) ? ip : IPAddress.Loopback, u.Port) }; var done = new ManualResetEventSlim(); e.Completed += (_, x) => done.Set();
            if (s.ConnectAsync(e) && !done.Wait(ms)) { Socket.CancelConnectAsync(e); s.Dispose(); return null; } if (e.SocketError != SocketError.Success) { s.Dispose(); return null; } return s;
        }
        public static bool Open(Uri u, int ms) { var s = Knock(u, ms); s?.Dispose(); return s != null; }

        // The number of the answer (200 is good, 0 is none), and what it says.
        public static int Get(string url, string path, int ms, out string body)
        {
            body = null; var u = new Uri(url); var t = Stopwatch.StartNew(); var s = Knock(u, Math.Min(400, ms)); if (s == null) return 0;
            using (s)
            {
                var q = Encoding.ASCII.GetBytes("GET " + path + " HTTP/1.0\r\nHost: " + u.Authority + "\r\nConnection: close\r\n\r\n"); s.Send(q, 0, q.Length, SocketFlags.None, out var err); if (err != SocketError.Success) return 0;
                var all = new MemoryStream(); var b = new byte[8192]; bool end = false;
                while (!end) { int left = ms - (int)t.ElapsedMilliseconds; if (left <= 0) return 0; if (!s.Poll(Math.Min(left, 100) * 1000, SelectMode.SelectRead)) continue; int n = s.Receive(b, 0, b.Length, SocketFlags.None, out err); if (err != SocketError.Success) return 0; if (n == 0) end = true; else all.Write(b, 0, n); if (all.Length > 4000000) return 0; }
                var x = Encoding.UTF8.GetString(all.ToArray()); int cut = x.IndexOf("\r\n\r\n", StringComparison.Ordinal), sp = x.IndexOf(' '); if (cut < 0 || sp < 0 || x.Length < sp + 4 || !int.TryParse(x.Substring(sp + 1, 3), out int code)) return 0; body = x.Substring(cut + 4); return code;
            }
        }
    }

    // Reads {"say":["..","..."] while it is still being written and gives each line as soon as its closing quote arrives.
    public sealed class SayStream
    {
        readonly StringBuilder b = new StringBuilder(); readonly Action<string> line; int at, from = -1, state;     // 0 before the list, 1 between lines, 2 in a line, 3 finished
        public SayStream(Action<string> line) { this.line = line; }
        public string Feel { get { var m = System.Text.RegularExpressions.Regex.Match(b.ToString(0, Math.Min(b.Length, 80)), "\"feel\"\\s*:\\s*\"([a-z]+)\""); return m.Success ? m.Groups[1].Value : null; } }
        public void Add(string t)
        {
            b.Append(t);
            if (state == 0)
            {
                var s = b.ToString(); int k = s.IndexOf("\"say\"", StringComparison.Ordinal); if (k < 0) return;
                int o = s.IndexOf('[', k); if (o < 0) return; at = o + 1; state = 1;
            }
            for (; at < b.Length && state != 3; at++)
            {
                char c = b[at];
                if (state == 1) { if (c == '"') { state = 2; from = at; } else if (c == ']') state = 3; }
                else if (c == '\\') { if (at + 1 >= b.Length) return; at++; }  // wait for the other half of the escape
                else if (c == '"') { state = 1; line(JsonConvert.DeserializeObject<string>(b.ToString(from, at - from + 1))); }
            }
        }
    }

    public enum Lane { Now, Overheard, Phone, Night }                           // smaller goes first

    public class Ask
    {
        public Lane lane; public string key;                                    // a new job with the same key replaces the old one
        public Func<string> body;                                               // runs on the main thread at the last moment, so it sees the present
        public Func<bool> still;                                                // is anybody there to hear it?
        public Action<string> onLine; public Action<Answer> done;                // both on the main thread; done always comes, exactly once
        public int firstMs = 4000, totalMs = 12000; public double before = double.MaxValue;     // game clock, seconds
        internal int tries; public string feel;                                 // how the line that is coming in sounds; known before the first of them
    }

    // Decides who gets the model. One job at a time; a person waiting for an answer always wins. Call only from the main thread.
    public sealed class MindQueue
    {
        readonly Ollama net; readonly MainThread main; readonly List<Ask> wait = new List<Ask>(); Ask now; CancellationTokenSource cut;
        int fails; double quietUntil; public bool on = true; public int Waiting => wait.Count; public Ask Running => now;
        public MindQueue(Ollama net, MainThread main) { this.net = net; this.main = main; }
        public bool Up(double t) => on && t >= quietUntil;                      // false: do not even ask, use written lines

        public void Add(Ask j, double t)
        {
            if (!Up(t)) { j.done(new Answer { end = End.Offline, why = "switched off or resting" }); return; }
            int old = wait.FindIndex(x => x.key == j.key); if (old >= 0) { var o = wait[old]; wait.RemoveAt(old); o.done(new Answer { end = End.Cancelled, why = "replaced" }); }
            wait.Add(j); if (now != null && j.lane == Lane.Now && now.lane != Lane.Now) cut.Cancel();       // take the model back from background work
        }

        // It is wanted now: to the front.
        public void Hurry(string key) { var j = wait.Find(x => x.key == key); if (j == null) return; j.lane = Lane.Now; if (now != null && now.lane != Lane.Now) cut.Cancel(); }

        // Nobody wants this any more. done is not called.
        public void Drop(string key)
        {
            wait.RemoveAll(j => j.key == key); if (now != null && now.key == key) { now.tries = 99; now.done = _ => { }; now.onLine = null; cut.Cancel(); }
        }

        public void Tick(double t)
        {
            for (int i = wait.Count - 1; i >= 0; i--)
                if (t > wait[i].before || (wait[i].still != null && !wait[i].still())) { var j = wait[i]; wait.RemoveAt(i); j.done(new Answer { end = End.Cancelled, why = "too late" }); }
            if (now != null || wait.Count == 0 || !Up(t)) return;
            var best = wait[0]; foreach (var j in wait) if (j.lane < best.lane || (j.lane == best.lane && j.before < best.before)) best = j;
            wait.Remove(best); now = best; cut = new CancellationTokenSource(); var me = best; SayStream say = null; say = new SayStream(s => { var f = say.Feel; main.Post(() => { if (now == me) { me.feel = f; me.onLine?.Invoke(s); } }); });
            net.Chat(best.body(), me.onLine == null ? (Action<string>)null : say.Add, me.firstMs, me.totalMs, cut.Token).ContinueWith(x => main.Post(() => Finish(me, x.Result, t)));
        }

        void Finish(Ask j, Answer r, double t)
        {
            now = null; cut.Dispose();
            if (r.end == End.Cancelled && j.lane != Lane.Now && j.tries++ < 2 && Up(t)) { wait.Add(j); return; }     // it was pushed aside: later
            if (r.end == End.Ok) fails = 0; else if (r.end != End.Cancelled && (++fails >= 3 || r.end == End.Offline || r.end == End.NoModel)) { quietUntil = t + 60; fails = 0; }
            j.done(r);
        }
    }

}
