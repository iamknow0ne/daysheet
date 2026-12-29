#if !DS_HDRP
using System.IO;
using UnityEngine;
#if UNITY_WEBGL && !UNITY_EDITOR
using System.Runtime.InteropServices;
#endif

namespace DS
{
    // For testing the page: the same commands as Tools/drive.sh, spoken by the page (game.SendMessage('ask', 'Say', 'go stage 21:21')). The answer lies in window.dsSaid.
    public class WebAsk : MonoBehaviour
    {
#if UNITY_WEBGL && !UNITY_EDITOR
        [DllImport("__Internal")] static extern void DSSay(string text);
#else
        static void DSSay(string text) => Debug.Log("ASK " + text);
#endif
        const string Dir = "/tmp/remote"; string file; bool wait;
        void Awake() => DontDestroyOnLoad(gameObject);
        public void Say(string what)
        {
            if (what == "state") { var c = Camera.main; DSSay("ready " + WebBoot.Ready + " place " + Tour.Place + " t " + Tour.world?.Clock + " fps " + (1 / Mathf.Max(.001f, Time.smoothDeltaTime)).ToString("0") + " scale " + Sharp.percent.ToString("0") + " ev " + WebEye.ev.ToString("0.0") + " nits " + WebEye.nits.ToString("0.00") + " at " + (c != null ? c.transform.position.ToString("0.0") : "") + " mem " + (System.GC.GetTotalMemory(false) >> 20)); return; }
            if (what.StartsWith("off ") || what.StartsWith("on ")) { bool on = what.StartsWith("on "); string w = what.Substring(on ? 3 : 4); if (w == "crowd") DS.Crowd.hide = !on; else if (w == "beams") LightRig.draw = on; else if (w == "lights") LightRig.real = on; else if (w == "people") foreach (var a in Lives.It.bodies.Values) foreach (var r in a.GetComponentsInChildren<Renderer>(true)) r.enabled = on; else if (w == "walls") foreach (var r in FindObjectsByType<MeshRenderer>(FindObjectsSortMode.None)) { if (r.transform.parent != null && r.transform.parent.name == "walls") r.enabled = on; } else if (w == "film") Camera.main.GetComponent<UnityEngine.Rendering.Universal.UniversalAdditionalCameraData>().renderPostProcessing = on; else if (w == "cast") foreach (var h in FindObjectsByType<Cast.Human>(FindObjectsSortMode.None)) h.enabled = on; DSSay("ok, cast " + Cast.CastSystem.ms.ToString("0.0") + " ms"); return; }
            if (what.StartsWith("ev ")) { WebEye.fixedEv = what == "ev auto" ? float.NaN : float.Parse(what.Substring(3), System.Globalization.CultureInfo.InvariantCulture); DSSay("ok"); return; }
            Directory.CreateDirectory(Dir); if (file == null) { file = Dir; Remote.dir = Dir; new GameObject("Remote").AddComponent<Remote>(); } if (File.Exists(Dir + "/said.txt")) File.Delete(Dir + "/said.txt"); DSSay(""); File.WriteAllText(Dir + "/do.txt", what.Replace(";;", "\n")); wait = true;
        }
        void Update() { if (!wait || !File.Exists(Dir + "/said.txt")) return; wait = false; DSSay("DONE " + File.ReadAllText(Dir + "/said.txt")); }
    }
}
#endif
