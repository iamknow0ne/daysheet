using System;
using System.IO;
using System.Linq;
using UnityEditor;

namespace DS.Ed
{
    // The same work without a window, for when the screen of the Mac is locked and no window can have the focus.   Tools/quiet.sh join home birmingham   |   Tools/quiet.sh app
    public static class Quiet
    {
        public static void Go()
        {
            int bad = 0; void Say(string s) { File.AppendAllText("Logs/quiet.txt", s + "\n"); }
            try
            {
                var a = Environment.GetCommandLineArgs(); var w = a.Skip(Array.IndexOf(a, "-ds.do") + 1).ToArray();
                if (w[0] == "join") foreach (var id in w.Skip(1)) Say(Sites.Join(id));
                if (w[0] == "app") { Say(Stage.Set()); Say(Build.Mac()); }
                AssetDatabase.SaveAssets();
            }
            catch (Exception e) { Say("FAILED " + e); bad = 1; }
            EditorApplication.Exit(bad);
        }
    }
}
