#if !DS_HDRP
using System;
using System.Collections;
using System.Collections.Generic;
using System.Runtime.InteropServices;
using DS.Sim;
using UnityEngine;
using UnityEngine.Networking;
using Object = UnityEngine.Object;

namespace DS
{
    // The way in for the browser. The page brings the title at once; people, bus, house and band follow in packets while the player reads and fills in the form.
    public class WebBoot : MonoBehaviour
    {
#if UNITY_WEBGL && !UNITY_EDITOR
        [DllImport("__Internal")] static extern void DSGet(string name); [DllImport("__Internal")] static extern void DSReady(); [DllImport("__Internal")] static extern void DSKeep(); [DllImport("__Internal")] static extern void DSLeave();
#else
        static void DSGet(string name) { It.Got(name + "|file://" + System.IO.Path.GetFullPath("Build/packets/" + name)); } static void DSReady() { } static void DSKeep() { } static void DSLeave() { }
#endif
        public static WebBoot It; static readonly Dictionary<string, AssetBundle> where = new Dictionary<string, AssetBundle>(); static readonly Dictionary<string, string> spelt = new Dictionary<string, string>(); readonly HashSet<string> asked = new HashSet<string>(), here = new HashSet<string>(), broken = new HashSet<string>(); static readonly Dictionary<string, List<string>> inside = new Dictionary<string, List<string>>();
        public static readonly string[] First = { "bus", "show", "paris" }; public static bool Built { get; private set; }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        static void Go() { if (UnityEngine.SceneManagement.SceneManager.GetActiveScene().name != "Game" || It != null) return; var g = new GameObject("Packets"); DontDestroyOnLoad(g); It = g.AddComponent<WebBoot>(); }

        void Awake() { It = this; DontDestroyOnLoad(gameObject); Res.from = Find; Res.all = Folder; WebEye.On(Camera.main); DS.Crowd.most = Application.isMobilePlatform ? 130 : 260; }
        IEnumerator Start()
        {
            Make.Body = null; Ui.Boot(); Ui.NewTour += Early; Ui.Continue += Again; Ui.Saved = () => SaveFile.Exists ? Say.T("Where you left it", "Là où tu l'as laissée") : null; Ui.ShowTitle(); yield return null; yield return null; DSReady();      // from here on there is something to look at
            Fetch("cast"); while (!Has("cast")) yield return null; Make.Body = Cast.Human.New; Make.Fan = Cast.Crowd.Fan; foreach (var p in First) Fetch(p); while (!All(First)) yield return null; Built = true; yield return Build();
        }

        // ---- packets
        public static bool Has(string p) => It != null && It.here.Contains(p); static bool All(string[] l) { foreach (var p in l) if (!Has(p)) return false; return true; }
        public static void Fetch(string p) { if (It.asked.Add(p)) DSGet(p); }
        public void Got(string what) { var q = what.Split(new[] { '|' }, 2); if (q.Length < 2 || q[1] == "") { Debug.LogWarning("packet lost: " + q[0]); asked.Remove(q[0]); broken.Add(q[0]); here.Add(q[0]); return; } StartCoroutine(Open(q[0], q[1])); }
        IEnumerator Open(string name, string url)
        {
            using (var r = UnityWebRequestAssetBundle.GetAssetBundle(url))
            {
                yield return r.SendWebRequest(); if (r.result != UnityWebRequest.Result.Success) { Debug.LogError("packet " + name + ": " + r.error); asked.Remove(name); yield break; }
                var b = DownloadHandlerAssetBundle.GetContent(r); foreach (var n in b.GetAllAssetNames()) { string k = n.ToLowerInvariant(); where[k] = b; spelt[k] = n; int i = k.LastIndexOf('/'); while (i > 0) { string f = k.Substring(0, i); if (!inside.TryGetValue(f, out var l)) inside[f] = l = new List<string>(); l.Add(k); i = f.LastIndexOf('/'); } } here.Add(name);
            }
        }
        static Object Find(string path, Type t) { string k = path.ToLowerInvariant(); return where.TryGetValue(k, out var b) ? b.LoadAsset(spelt[k], t) : null; }
        static Object[] Folder(string f, Type t) { if (!inside.TryGetValue(f.ToLowerInvariant(), out var l)) return null; var r = new List<Object>(); foreach (var k in l) { var o = where[k].LoadAsset(spelt[k], t); if (o != null) r.Add(o); } return r.ToArray(); }

        // ---- the world is put together behind the title, one thing a frame
        IEnumerator Build()
        {
            foreach (var n in new[] { "Bus", "Street", "Venue" }) { var k = ("Set/" + n).ToLowerInvariant(); if (where.TryGetValue(k, out var b)) { var a = b.LoadAssetAsync<GameObject>(spelt[k]); while (!a.isDone) yield return null; } yield return null; }
            Ui.NewTour -= Early; Ui.Continue -= Again; Res.held = false; ShowBoot.Go(); yield return null; Boot.Go(); Ready = true; if (early != null) { var e = early; early = null; yield return null; e(); }
        }
        public static bool Ready { get; private set; } static Action early;
        // Quicker with the form than the network: the pen waits.
        void Early(Person p, string band, Love l) { early = () => Join.It.New(p, band, l); StartCoroutine(Hold()); }
        void Again() { early = () => Join.It.Carry(); StartCoroutine(Hold()); }
        IEnumerator Hold() { while (early != null) { Ev.Fade?.Invoke(1); Ev.Hint?.Invoke(Say.T("The bus is still on its way. A moment.", "Le bus est encore en route. Un instant."), 1.5f); yield return new WaitForSecondsRealtime(1); } }

        // The browser keeps files only when it is told to.
        float keep; void Update() { if (Time.unscaledTime < keep) return; keep = Time.unscaledTime + 20; DSKeep(); }
        // The page goes out of sight, perhaps for ever: write everything down now.
        public void Hide() { SaveFile.Write(true); DSKeep(); }
        public static void Keep() => DSKeep(); public static void Leave() { DSKeep(); DSLeave(); }
    }
}
#endif
