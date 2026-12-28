using System; using System.Diagnostics; using System.IO; using DS.Brain;
// Console check of the voices: speed, pitch of each preset, WAV files to transcribe. Run with Tools/Mind/voice.sh
static class VoiceTest
{
    static void Wav(string f, float[] s, int rate) { using var w = new BinaryWriter(File.Create(f)); w.Write(0x46464952); w.Write(36 + s.Length * 2); w.Write(0x45564157); w.Write(0x20746d66); w.Write(16); w.Write((short)1); w.Write((short)1); w.Write(rate); w.Write(rate * 2); w.Write((short)2); w.Write((short)16); w.Write(0x61746164); w.Write(s.Length * 2); foreach (var v in s) w.Write((short)(v * 32000)); }
    static float Pitch(float[] s, int rate)
    {
        var got = new System.Collections.Generic.List<float>(); int n = rate / 20; for (int o = 0; o + n * 2 < s.Length; o += n) { double e = 0; for (int i = 0; i < n; i++) e += s[o + i] * s[o + i]; if (e / n < .002) continue; double best = 0; int lag = 0; for (int l = rate / 400; l < rate / 65; l++) { double c = 0, e2 = 0; for (int i = 0; i < n; i += 2) { c += s[o + i] * s[o + i + l]; e2 += s[o + i + l] * s[o + i + l]; } c /= Math.Sqrt(e / 2 * e2 + 1e-9); if (c > best) { best = c; lag = l; } } if (best > .6) got.Add(rate / (float)lag); }
        got.Sort(); return got.Count == 0 ? 0 : got[got.Count / 2];
    }
    static void Main(string[] a)
    {
        string dir = a[0], o = a[1]; Directory.CreateDirectory(o); var t = Stopwatch.StartNew(); int threads = int.Parse(a[2]); using var v = new Larynx(dir, threads); Console.WriteLine($"loaded in {t.ElapsedMilliseconds} ms, {v.rate} Hz, {threads} threads");
        if (a.Length > 3) { var me = Process.GetCurrentProcess(); for (int i = 0; i < 4; i++) { me.Refresh(); var c = me.TotalProcessorTime; t.Restart(); var s = v.Speak(i % 2 == 0 ? "Morning. Coffee's upstairs, mind the cable." : "Salut. Le café, c'est en haut, gaffe au câble.", i % 2 == 0 ? "en" : "fr", new Tone { a = "M2", b = "M2" }, 5); me.Refresh(); Console.WriteLine($"{s.Length / (float)v.rate:0.0} s of speech, wall {t.ElapsedMilliseconds} ms, processor {(me.TotalProcessorTime - c).TotalMilliseconds:0} ms"); } return; }
        string en = "Morning. Load-in's done, mind the cable. Coffee's upstairs.", fr = "Salut. Le load-in est fini, fais gaffe au câble. Le café, c'est en haut.";
        foreach (var n in (Environment.GetEnvironmentVariable("ONLY") ?? "M1 M2 M3 M4 M5 F1 F2 F3 F4 F5").Split(' ')) foreach (var l in new[] { "en", "fr" }) { t.Restart(); float[] s; try { s = v.Speak(l == "en" ? en : fr, l, new Tone { a = n, b = n }, 5); } catch (Exception e) { Console.WriteLine(n + " " + l + " FAILED " + e.Message); continue; } double ms = t.ElapsedMilliseconds; Wav($"{o}/{n}_{l}.wav", s, v.rate); Console.WriteLine($"{n} {l}  {s.Length / (float)v.rate:0.0} s of speech in {ms:0} ms  x{s.Length * 1000.0 / v.rate / ms:0.0}  pitch {Pitch(s, v.rate):0} Hz"); }
        foreach (int st in new[] { 3, 5, 8, 12 }) { t.Restart(); var s = v.Speak("Yeah. No. It is what it is.", "en", new Tone { a = "M2", b = "M4", mix = .5f, throat = 1.06f }, st); Console.WriteLine($"short line, {st} steps: {s.Length / (float)v.rate:0.0} s in {t.ElapsedMilliseconds} ms"); Wav($"{o}/mix_{st}.wav", s, v.Rate(new Tone { throat = 1.06f })); }
        foreach (var w in new[] { ("on.", "en"), ("Yep.", "en"), ("Ouais.", "fr"), ("<sigh> Not now.", "en"), ("Bus call is 01:00. Soundcheck's at 14:30.", "en"), ("Balance à 14h30. Départ 1h.", "fr") }) { t.Restart(); var s = v.Speak(w.Item1, w.Item2, new Tone { a = "M3", b = "M3" }, 5); Console.WriteLine($"'{w.Item1}' {s.Length / (float)v.rate:0.0} s in {t.ElapsedMilliseconds} ms"); Wav($"{o}/w_{Math.Abs(w.Item1.GetHashCode()) % 1000}.wav", s, v.rate); }
    }
}
