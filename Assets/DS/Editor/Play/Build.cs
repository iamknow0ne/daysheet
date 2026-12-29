using System.IO;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace DS.Ed
{
    // The game as an app, for Apple silicon.
    public static class Build
    {
        public static string Mac()
        {
            if (EditorApplication.isPlaying) return "stop play mode first"; EditorSceneManager.SaveOpenScenes(); PlayerPrefs.DeleteKey("ds.quick"); var t = NamedBuildTarget.Standalone; PlayerSettings.SetScriptingBackend(t, ScriptingImplementation.IL2CPP); PlayerSettings.SetManagedStrippingLevel(t, ManagedStrippingLevel.Minimal); PlayerSettings.SetIl2CppCompilerConfiguration(t, Il2CppCompilerConfiguration.Release); PlayerSettings.enableFrameTimingStats = true; Arm();
            PlayerSettings.fullScreenMode = FullScreenMode.FullScreenWindow; PlayerSettings.defaultIsNativeResolution = true; PlayerSettings.resizableWindow = true; PlayerSettings.macRetinaSupport = true; PlayerSettings.SplashScreen.show = false; Directory.CreateDirectory("Builds");
            var r = BuildPipeline.BuildPlayer(new BuildPlayerOptions { scenes = new[] { Setup.Scene }, locationPathName = "Builds/Day Sheet.app", target = BuildTarget.StandaloneOSX, options = BuildOptions.CompressWithLz4 });
            var s = r.summary; string line = "BUILD mac " + s.result + ", " + s.totalErrors + " errors, " + (s.totalSize >> 20) + " MB, " + (int)s.totalTime.TotalSeconds + " s"; Debug.Log(line); File.WriteAllText("Logs/build.txt", line); return line;
        }
        // Apple silicon only. The setting lives in the Mac module, which this assembly does not know by name.
        static void Arm()
        {
            foreach (var a in System.AppDomain.CurrentDomain.GetAssemblies())
            {
                var u = a.GetType("UnityEditor.OSXStandalone.UserBuildSettings"); var p = u?.GetProperty("architecture"); if (p == null) continue; p.SetValue(null, System.Enum.Parse(p.PropertyType, "ARM64")); return;
            }
        }
        // From the command line the bridge would time out on a long build: start it and look in Logs/build.txt.
        public static string Later() { if (File.Exists("Logs/build.txt") && (System.DateTime.Now - File.GetLastWriteTime("Logs/build.txt")).TotalSeconds < 90) return "just built"; /* a second call that had to wait for the first build */ File.Delete("Logs/build.txt"); EditorApplication.delayCall += () => Mac(); return "building"; }
    }
}
