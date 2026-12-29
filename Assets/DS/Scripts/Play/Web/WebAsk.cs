#if !DS_HDRP
using System.IO;
using System.Linq;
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
            if (what.StartsWith("off ") || what.StartsWith("on ")) { bool on = what.StartsWith("on "); string w = what.Substring(on ? 3 : 4); if (w == "crowd") DS.Crowd.hide = !on; else if (w == "beams") LightRig.draw = on; else if (w == "lights") LightRig.real = on; else if (w == "people") foreach (var a in Lives.It.bodies.Values) foreach (var r in a.GetComponentsInChildren<Renderer>(true)) r.enabled = on; else if (w == "walls") foreach (var r in FindObjectsByType<MeshRenderer>(FindObjectsSortMode.None)) { if (r.transform.parent != null && r.transform.parent.name == "walls") r.enabled = on; } else if (w == "hidden") WebLight.all = on; else if (w == "film") Camera.main.GetComponent<UnityEngine.Rendering.Universal.UniversalAdditionalCameraData>().renderPostProcessing = on; else if (w == "cast") foreach (var h in FindObjectsByType<Cast.Human>(FindObjectsSortMode.None)) h.enabled = on; DSSay("ok, cast " + Cast.CastSystem.ms.ToString("0.0") + " ms"); return; }
            if (what == "mem") { DSSay("DONE " + Memory()); return; } if (what == "tidy") { StartCoroutine(Tidy()); return; }
            if (what.StartsWith("ev ")) { WebEye.fixedEv = what == "ev auto" ? float.NaN : float.Parse(what.Substring(3), System.Globalization.CultureInfo.InvariantCulture); DSSay("ok"); return; }
            Directory.CreateDirectory(Dir); if (file == null) { file = Dir; Remote.dir = Dir; new GameObject("Remote").AddComponent<Remote>(); } if (File.Exists(Dir + "/said.txt")) File.Delete(Dir + "/said.txt"); DSSay(""); File.WriteAllText(Dir + "/do.txt", what.Replace(";;", "\n")); wait = true;
        }
        System.Collections.IEnumerator Tidy() { yield return Resources.UnloadUnusedAssets(); System.GC.Collect(); yield return null; DSSay("DONE " + Memory()); }
        // Where the memory goes: what the scripts hold, and pictures, meshes, sounds and files by size as far as one can work it out from outside ("kept": a second copy that scripts can read).
        static string Memory()
        {
            var s = new System.Text.StringBuilder("scripts " + (System.GC.GetTotalMemory(false) >> 20) + " MB, engine " + (UnityEngine.Profiling.Profiler.GetTotalAllocatedMemoryLong() >> 20) + " of " + (UnityEngine.Profiling.Profiler.GetTotalReservedMemoryLong() >> 20) + " MB"); void Say_<T>(string name, System.Func<T, (long size, long kept)> f) where T : Object { var l = Resources.FindObjectsOfTypeAll<T>().Select(o => (o.name, f(o))).ToList(); s.Append("\n" + name + ": " + l.Count + ", " + (l.Sum(q => q.Item2.size) >> 20) + " MB, kept " + (l.Sum(q => q.Item2.kept) >> 20) + " MB: " + string.Join(", ", l.GroupBy(q => q.name).Select(g => (g.Key, n: g.Count(), z: g.Sum(q => q.Item2.size))).OrderByDescending(q => q.z).Take(9).Select(q => q.Key + (q.n > 1 ? " x" + q.n : "") + " " + (q.z / 1048576f).ToString("0.0")))); }
            Say_<Mesh>("meshes", m => { long z = 0; for (int i = 0; i < m.vertexBufferCount; i++) z += (long)m.GetVertexBufferStride(i) * m.vertexCount; for (int i = 0; i < m.subMeshCount; i++) z += m.GetIndexCount(i) * (m.indexFormat == UnityEngine.Rendering.IndexFormat.UInt16 ? 2 : 4); return (z, m.isReadable ? z : 0); });
            Say_<Texture>("pictures", t => { long d = t is Texture3D v ? v.depth : t is Texture2DArray a ? a.depth : 1; long z = (long)(t.width * (double)t.height * d * UnityEngine.Experimental.Rendering.GraphicsFormatUtility.GetBlockSize(t.graphicsFormat) / (UnityEngine.Experimental.Rendering.GraphicsFormatUtility.GetBlockWidth(t.graphicsFormat) * UnityEngine.Experimental.Rendering.GraphicsFormatUtility.GetBlockHeight(t.graphicsFormat)) * (t.mipmapCount > 1 ? 1.333 : 1)); return (z, t.isReadable && !(t is RenderTexture) ? z : 0); });
            Say_<AudioClip>("sounds", c => ((long)c.samples * c.channels * 2, 0)); Say_<TextAsset>("files", t => (t.dataSize, t.dataSize)); Say_<WebVolume>("air", v => (v.data != null ? v.data.Length : 0, v.data != null ? v.data.Length : 0)); Say_<Material>("materials", m => (4096, 0)); Say_<GameObject>("things", g => (1024, 0)); s.Append("\npeople " + (Lives.It != null ? Lives.It.bodies.Count : 0) + ", town " + Sites.Id); return s.ToString();
        }
        void Update() { if (!wait || !File.Exists(Dir + "/said.txt")) return; wait = false; DSSay("DONE " + File.ReadAllText(Dir + "/said.txt")); }
    }
}
#endif
