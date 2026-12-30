using DS.Sim;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // Puts the pieces on the table when the scene starts. Works with whatever is finished: missing parts are simply absent.
    public static class Boot
    {
        public static bool quick;                                               // builders: skip the menus and wake up straight away

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        public static void Go()
        {
            if (Res.held || UnityEngine.SceneManagement.SceneManager.GetActiveScene().name != "Game") return;
            foreach (var n in Res.browser ? new[] { "Bus" } : new[] { "Bus", "Street", "Venue" }) Place(n);
            Sites.Begin();
            var g = new GameObject("Play"); g.AddComponent<Flow>(); g.AddComponent<Lives>(); g.AddComponent<Hands>(); g.AddComponent<Callers>(); g.AddComponent<Tale>(); g.AddComponent<Join>(); g.AddComponent<Indoors>(); if (!Application.isEditor || Res.browser) g.AddComponent<Sharp>(); var p = new GameObject("Player", typeof(CharacterController)); p.AddComponent<Pilot>();
            if (Res.browser) return; if (quick || System.Array.IndexOf(System.Environment.GetCommandLineArgs(), "-ds.quick") >= 0 || Application.isEditor && PlayerPrefs.GetInt("ds.quick", 0) == 1) Quick(); else Ui.ShowTitle();
        }

        // The scene may already hold a part (while it is being built); otherwise its prefab.
        static void Place(string n) { var root = GameObject.Find(n); if (root != null && root.transform.childCount > 0) return; var pre = Res.Load<GameObject>("Set/" + n); if (pre == null) return; var o = Object.Instantiate(pre, root != null ? root.transform : null); o.name = n; }

        static Role Asked() { var a = System.Environment.GetCommandLineArgs(); int i = System.Array.IndexOf(a, "-ds.role"); return i >= 0 && i + 1 < a.Length && System.Enum.TryParse<Role>(a[i + 1], out var r) ? r : Role.RhythmGuitar; }      // tests: -ds.role StageManager
        public static void Quick()
        {
            var me = new Person { id = "me", name = "Alex Moreau", from = "Paris", age = 32, role = Asked(), speaks = new[] { "fr", "en" }, manner = "", home = new Home { city = "Paris", partner = "Lou", partnerMood = .3f, money = .4f } };
            Flow.It.NewTour(me, "Cendre Froide", 7, new Love()); UnityEngine.Object.FindAnyObjectByType<Join>()?.After();
        }
    }
}
