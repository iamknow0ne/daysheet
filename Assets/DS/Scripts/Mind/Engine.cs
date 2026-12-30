using System;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Runtime.InteropServices;

namespace DS.Brain
{
    // Our own model server, started with the game and gone with it. Ollama's app brings the program (llama-server); what we change is its memory:
    // two seats, one for the talk and one for everything else, and a full window, so that a character is read once and not again at every sentence.
    public static class Engine
    {
        const string Program = "/Applications/Ollama.app/Contents/Resources/llama-server";
        public static readonly string[] Known = { ".cache/lm-studio/models/zaakirio/gemma-4-12b-it-uncensored-GGUF/gemma-4-12b-it-uncensored-Q4_K_S.gguf", ".lmstudio/models/zaakirio/gemma-4-12b-it-uncensored-GGUF/gemma-4-12b-it-uncensored-Q4_K_S.gguf" };
        public static string url, key, name = "day-sheet-12b";

#if UNITY_WEBGL && !UNITY_EDITOR
        static int system(string command) => -1; static int getpid() => 0;
#else
        [DllImport("libc")] static extern int system(string command); [DllImport("libc")] static extern int getpid();
#endif

        // The model file: the one named in mind.json, or one we know from the owner's LM Studio folder. Null: there is none, and Ollama answers instead.
        // The best one there is: a file in the game's own folder "minds" comes before the one we know from LM Studio.
        public static string File_(string named, string folder = null)
        {
            var f = Find(named, folder); if (f != null) name = new FileInfo(f).Length > 11000000000 ? "day-sheet-26b" : "day-sheet-12b"; return f;
        }
        static string Find(string named, string folder)
        {
            if (!string.IsNullOrEmpty(named)) return File.Exists(named) ? named : null; if (folder != null && Directory.Exists(Path.Combine(folder, "minds"))) { string best = null; long big = 0; foreach (var g in Directory.GetFiles(Path.Combine(folder, "minds"), "*.gguf")) { long n = new FileInfo(g).Length; if (n > big && g.IndexOf("mmproj", StringComparison.OrdinalIgnoreCase) < 0) { big = n; best = g; } } if (best != null) return best; }
            var home = Environment.GetEnvironmentVariable("HOME"); if (string.IsNullOrEmpty(home)) return null; foreach (var k in Known) { var f = Path.Combine(home, k); if (File.Exists(f)) return f; } return null;
        }

        // Starts it and returns at once. A small shell stays beside it and stops it as soon as the game is no longer there, even after a crash.
        public static bool Start(string model, string folder)
        {
            if (url != null) return true; if (model == null || !File.Exists(Program)) return false;
            try
            {
                int port; var l = new TcpListener(IPAddress.Loopback, 0); l.Start(); port = ((IPEndPoint)l.LocalEndpoint).Port; l.Stop(); key = Guid.NewGuid().ToString("N"); 
                if (!Keep("engine", folder, Q(Program) + " -m " + Q(model) + " -c 18432 -np 3 -ngl 99 --swa-full -cram 0 --jinja --host 127.0.0.1 --port " + port + " --api-key " + key)) return false; url = "http://127.0.0.1:" + port; return true;
            }
            catch (Exception) { return false; }
        }
        public static void Stop() { if (url == null) return; url = null; Halt("engine"); }

        // A free door on this machine.
        public static int Door_() { var l = new TcpListener(IPAddress.Loopback, 0); l.Start(); int port = ((IPEndPoint)l.LocalEndpoint).Port; l.Stop(); return port; }
        // Runs a program next to the game. A small shell watches both: it ends the program when the game is gone, or when a file called <name>.stop appears.
        static string home; public static bool Keep(string name, string folder, string command)
        {
            home = folder; var stop = Path.Combine(folder, name + ".stop"); if (File.Exists(stop)) File.Delete(stop); var sh = Path.Combine(folder, name + ".sh");
            File.WriteAllText(sh, "#!/bin/sh\n" + command + " > " + Q(Path.Combine(folder, name + ".log")) + " 2>&1 &\ns=$!\nwhile kill -0 " + getpid() + " 2>/dev/null && kill -0 $s 2>/dev/null && [ ! -f " + Q(stop) + " ]; do sleep 1; done\nkill $s 2>/dev/null; sleep 2; kill -9 $s 2>/dev/null\nexit 0\n");
            return system("/bin/sh " + Q(sh) + " > /dev/null 2>&1 &") == 0;
        }
        public static void Halt(string name) { if (home == null) return; try { File.WriteAllText(Path.Combine(home, name + ".stop"), ""); } catch (IOException) { } }
        public static string Q(string s) => "'" + s.Replace("'", "'\\''") + "'";
    }
}
