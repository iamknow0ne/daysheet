#if !DS_HDRP
using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Runtime.InteropServices;
using DS.Sim;
using UnityEngine;
using Object = UnityEngine.Object;

namespace DS
{
    // The way in for the browser. The page brings the title at once; people, bus, house and band follow in packets while the player reads and fills in the form.
    public class WebBoot : MonoBehaviour
    {
#if UNITY_WEBGL && !UNITY_EDITOR
        [DllImport("__Internal")] static extern void DSGet(string name); [DllImport("__Internal")] static extern void DSReady(); [DllImport("__Internal")] static extern void DSKeep(); [DllImport("__Internal")] static extern void DSLeave(); [DllImport("__Internal")] static extern string DSList(); [DllImport("__Internal")] static extern void DSForget(string name); [DllImport("__Internal")] static extern void DSLay(string name);
#else
        static void DSGet(string name) { It.Got(name + "|file://" + System.IO.Path.GetFullPath("Build/packets/" + name)); } static void DSReady() { } static void DSKeep() { } static void DSLeave() { } static string DSList() => string.Join(",", System.IO.Directory.GetFiles("Build/packets", "*.manifest").Select(System.IO.Path.GetFileNameWithoutExtension)); static void DSForget(string name) { }
#endif
        public static WebBoot It; static readonly HashSet<string> asked = new HashSet<string>(), here = new HashSet<string>(), broken = new HashSet<string>(); static readonly Dictionary<string, string> lies = new Dictionary<string, string>();
        // what has been unpacked, by the name the scripts ask for; and what is still in a packet that stays closed until somebody asks (the clothes: a hundred pieces, of which a tour wears forty)
        static readonly Dictionary<string, Object> held = new Dictionary<string, Object>(); static readonly Dictionary<string, List<string>> of = new Dictionary<string, List<string>>(), inside = new Dictionary<string, List<string>>(); static readonly Dictionary<string, (AssetBundle b, string n)> shut = new Dictionary<string, (AssetBundle, string)>(); static bool opening;
        public static readonly string[] First = { "stuff", "sound", "bus", "show", "paris" }; public static bool Built { get; private set; }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        static void Go() { if (UnityEngine.SceneManagement.SceneManager.GetActiveScene().name != "Game" || It != null) return; var g = new GameObject("Packets"); DontDestroyOnLoad(g); It = g.AddComponent<WebBoot>(); }

        void Awake() { It = this; DontDestroyOnLoad(gameObject); Res.from = Find; Res.all = Folder; WebEye.On(Camera.main); DS.Crowd.most = Application.isMobilePlatform ? 130 : 260; }
        IEnumerator Start()
        {
            Make.Body = null; Ui.Boot(); Ui.NewTour += Early; Ui.Continue += Again; Ui.Saved = () => SaveFile.Exists ? Say.T("Where you left it", "Là où tu l'as laissée") : null; Ui.ShowTitle(); yield return null; yield return null; DSReady();      // from here on there is something to look at
            Fetch("cast"); Fetch("wear"); yield return Open("cast"); yield return Open("wear"); Make.Body = Cast.Human.New; Make.Fan = Cast.Crowd.Fan; foreach (var p in First) Fetch(p); foreach (var p in First) yield return Open(p); Wrap(); Built = true; yield return Build();
        }

        // ---- packets: first they lie with the page, still packed, where they cost the game nothing; then one after the other they are opened, and the wrapping is thrown away
        static HashSet<string> known; public static bool Known(string p) => (known ?? (known = new HashSet<string>(DSList().Split(',')))).Contains(p);
        public static bool Has(string p) => here.Contains(p); public static bool Lies(string p) => lies.ContainsKey(p) || here.Contains(p); public static bool Lost(string p) { if (!broken.Remove(p)) return false; asked.Remove(p); return true; }
        public static void Fetch(string p) { if (!here.Contains(p) && asked.Add(p)) DSGet(p); }
        public void Got(string what) { var q = what.Split(new[] { '|' }, 2); if (q.Length < 2 || q[1] == "") { Debug.LogWarning("packet lost: " + q[0]); broken.Add(q[0]); return; } lies[q[0]] = q[1]; }

        public static IEnumerator Open(string p)
        {
            while (opening) yield return null; if (here.Contains(p)) yield break; bool town = p != "stuff" && Built; if (town && Known("stuff")) yield return Open("stuff"); opening = true; while (!lies.ContainsKey(p)) { if (Lost(p)) { yield return new WaitForSecondsRealtime(3); Fetch(p); } yield return null; }
            // The page lays it into a file system that lives outside the game's own memory, and the bundle is read from there, piece by piece.
            laid = null; DSLay(p); while (laid != p) { if (laid == "") { lies.Remove(p); asked.Remove(p); opening = false; yield break; } yield return null; }
            {
                var r = AssetBundle.LoadFromFileAsync(Lay + p); yield return r; var b = r.assetBundle; if (b == null) { Debug.LogError("packet " + p + " cannot be read"); lies.Remove(p); asked.Remove(p); opening = false; yield break; } var names = b.GetAllAssetNames(); var mine = of[p] = new List<string>();
                if (p == "stuff") stuff = b; else if (p == "wear" || p == "sound") foreach (var n in names) { string k = n.ToLowerInvariant(); mine.Add(k); shut[k] = (b, n); File(k); }
                else
                {
                    var a = b.LoadAllAssetsAsync(); while (!a.isDone) yield return null; foreach (var n in names) { string k = n.ToLowerInvariant(); held[k] = b.LoadAsset(n); mine.Add(k); File(k); }
                    yield return null; b.Unload(false); Bin(p);
                }
                here.Add(p);
            }
            opening = false; if (p == "stuff") yield break; lies.Remove(p); asked.Remove(p); DSForget(p); if (town) Wrap();
        }
        static string laid; public void Laid(string p) => laid = p;
#if UNITY_WEBGL && !UNITY_EDITOR
        const string Lay = "/packets/"; static void Bin(string p) { try { System.IO.File.Delete(Lay + p); } catch (Exception e) { Debug.LogWarning("could not throw away " + p + ": " + e.Message); } }
#else
        const string Lay = "Build/packets/"; static void Bin(string p) { } static void DSLay(string p) => It.Laid(p);
#endif
        static void File(string k) { int i = k.LastIndexOf('/'); while (i > 0) { string f = k.Substring(0, i); if (!inside.TryGetValue(f, out var l)) inside[f] = l = new List<string>(); l.Add(k); i = f.LastIndexOf('/'); } }
        // The pictures that all places share lie with the page the whole time and are only unpacked while a place is being opened.
        static AssetBundle stuff; static void Wrap() { if (stuff != null) { stuff.Unload(false); Bin("stuff"); } stuff = null; here.Remove("stuff"); }
        // Everything that came in this packet may go. Resources.UnloadUnusedAssets does the rest.
        public static void Drop(string p) { if (!of.TryGetValue(p, out var l)) return; var out_ = new HashSet<string>(l); foreach (var k in l) held.Remove(k); foreach (var f in inside.Values) f.RemoveAll(out_.Contains); of.Remove(p); here.Remove(p); }
        static Object Find(string path, Type t) { string k = path.ToLowerInvariant(); if (held.TryGetValue(k, out var o)) return t.IsInstanceOfType(o) ? o : null; return shut.TryGetValue(k, out var s) ? s.b.LoadAsset(s.n, t) : null; }
        static Object[] Folder(string f, Type t) { if (!inside.TryGetValue(f.ToLowerInvariant(), out var l)) return null; return l.Select(k => held.TryGetValue(k, out var o) ? o : Find(k, t)).Where(t.IsInstanceOfType).ToArray(); }

        // While the day goes on, the next place is brought to the page: tonight's road and tomorrow's town.
        static void Ahead() { var r = Tour.road; if (r == null || Sites.Between) return; string now = Sites.For(r); if (now != Sites.Id) { Fetch(now); return; } if (Known("road") && Sites.Id != "road") Fetch("road"); if (r.Tonight != r.Stop && r.Tonight != null) Fetch(Sites.For(r.Tonight, false)); }

        // ---- the world is put together behind the title, one thing a frame
        IEnumerator Build()
        {
            Ui.NewTour -= Early; Ui.Continue -= Again; Res.held = false; ShowBoot.Go(); yield return null; Boot.Go(); Ready = true; if (early != null) { var e = early; early = null; yield return null; e(); }
        }
        public static bool Ready { get; private set; } static Action early;
        // Quicker with the form than the network: the pen waits.
        void Early(Person p, string band, Love l) { early = () => Join.It.New(p, band, l); StartCoroutine(Hold()); }
        void Again() { early = () => Join.It.Carry(); StartCoroutine(Hold()); }
        IEnumerator Hold() { while (early != null) { Ev.Fade?.Invoke(1); Ev.Hint?.Invoke(Say.T("The bus is still on its way. A moment.", "Le bus est encore en route. Un instant."), 1.5f); yield return new WaitForSecondsRealtime(1); } }

        // The browser keeps files only when it is told to.
        float keep; void Update() { if (Time.unscaledTime < keep) return; keep = Time.unscaledTime + 20; DSKeep(); if (Ready && Time.unscaledTime > 60) Ahead(); }
        // The page goes out of sight, perhaps for ever: write everything down now.
        public void Hide() { SaveFile.Write(true); DSKeep(); }
        public static void Keep() => DSKeep(); public static void Leave() { DSKeep(); DSLeave(); }
    }
}
#endif
