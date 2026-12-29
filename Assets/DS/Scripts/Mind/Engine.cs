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
        public static string url, key; static string halt;

#if UNITY_WEBGL && !UNITY_EDITOR
        static int system(string command) => -1; static int getpid() => 0;
#else
        [DllImport("libc")] static extern int system(string command); [DllImport("libc")] static extern int getpid();
#endif

        // The model file: the one named in mind.json, or one we know from the owner's LM Studio folder. Null: there is none, and Ollama answers instead.
        public static string File_(string named)
        {
            if (!string.IsNullOrEmpty(named)) return File.Exists(named) ? named : null;
            var home = Environment.GetEnvironmentVariable("HOME"); if (string.IsNullOrEmpty(home)) return null; foreach (var k in Known) { var f = Path.Combine(home, k); if (File.Exists(f)) return f; } return null;
        }

        // Starts it and returns at once. A small shell stays beside it and stops it as soon as the game is no longer there, even after a crash.
        public static bool Start(string model, string folder)
        {
            if (url != null) return true; if (model == null || !File.Exists(Program)) return false;
            try
            {
                int port; var l = new TcpListener(IPAddress.Loopback, 0); l.Start(); port = ((IPEndPoint)l.LocalEndpoint).Port; l.Stop(); key = Guid.NewGuid().ToString("N"); halt = Path.Combine(folder, "engine.stop"); if (File.Exists(halt)) File.Delete(halt);
                var sh = Path.Combine(folder, "engine.sh"); File.WriteAllText(sh, "#!/bin/sh\n" + Q(Program) + " -m " + Q(model) + " -c 8192 -np 2 -ngl 99 --swa-full -cram 0 --jinja --host 127.0.0.1 --port " + port + " --api-key " + key + " > " + Q(Path.Combine(folder, "engine.log")) + " 2>&1 &\ns=$!\nwhile kill -0 " + getpid() + " 2>/dev/null && kill -0 $s 2>/dev/null && [ ! -f " + Q(halt) + " ]; do sleep 1; done\nkill $s 2>/dev/null\n");
                if (system("/bin/sh " + Q(sh) + " > /dev/null 2>&1 &") != 0) return false; url = "http://127.0.0.1:" + port; return true;
            }
            catch (Exception) { return false; }
        }
        public static void Stop() { if (url == null) return; url = null; try { File.WriteAllText(halt, ""); } catch (IOException) { } }
        static string Q(string s) => "'" + s.Replace("'", "'\\''") + "'";
    }
}
