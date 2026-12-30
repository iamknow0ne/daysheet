using System;
using System.IO;
using System.Linq;
using UnityEditor;

namespace DS.Ed
{
    // The same work without a window, for when the screen of the Mac is locked and no window can have the focus.   Tools/quiet.sh join home birmingham   |   Tools/quiet.sh app
    public static class Quiet
    {
        static string Do(string type, string what, params object[] with) => (string)AppDomain.CurrentDomain.GetAssemblies().Select(a => a.GetType("DS.Ed." + type)).First(t => t != null).GetMethods().First(m => m.Name == what).Invoke(null, with.Length == 0 && what != "Shot" ? null : with);
        public static void Go()
        {
            int bad = 0; void Say(string s) { File.AppendAllText("Logs/quiet.txt", s + "\n"); }
            try
            {
                var a = Environment.GetCommandLineArgs(); var w = a.Skip(Array.IndexOf(a, "-ds.do") + 1).ToArray();
                if (w[0] == "join") foreach (var id in w.Skip(1)) Say(Sites.Join(id));
                foreach (var c in w) { if (c == "bus") Say(BusBuild.Bus().Split('\n')[0]); if (c.StartsWith("faces:")) { var q = c.Split(':'); Say(Do("CastStudio", "Shot", q[1], q[2].Replace(',', ' '), q.Length > 3 ? q[3] : "face", 1f, q.Length > 4 ? float.Parse(q[4]) : 18f, q.Length > 5 ? q[5] : "soft", 2000, 1300, "", q.Length > 6 ? int.Parse(q[6]) : 6, "")); } if (c == "check") Say("compiles"); if (c == "blind") Say(SetKit.RollUpAll()); if (c == "cast") Say(Do("CastImport", "Small")); if (c == "crowd") Say(Do("CrowdBake", "Go")); }
                if (w[0] == "record") Say(Takes.Go(w.Length > 1 ? w[1] : null)); if (w[0] == "app") { Say(Stage.Set()); Say(Build.Mac()); }
                if (w[0] == "play") { if (w.Length > 1 && w[1] == "set") Say(Stage.Set()); else UnityEditor.SceneManagement.EditorSceneManager.OpenScene(Setup.Scene); Say("playing"); EditorApplication.EnterPlaymode(); return; }      /* the game itself without a window, driven by Tools/play.sh */
                AssetDatabase.SaveAssets();
            }
            catch (Exception e) { Say("FAILED " + e); bad = 1; }
            EditorApplication.Exit(bad);
        }
    }
}
