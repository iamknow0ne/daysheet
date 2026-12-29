#if !DS_HDRP
using System.Collections;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // The world outside the bus, in the browser: one town in memory, never two. The next one is fetched while the day goes on (WebBoot); when the bus leaves, the old one is thrown out first, down to the last picture, and only then the new one is unpacked.
    public static partial class Sites
    {
        static void BeginWeb() { Id = ""; Coming = Come; open = "paris"; LoadWeb("paris"); }

        // One journey at a time, and nobody can stop one half way.
        static string open; static IEnumerator Come(string id) { while (Between) yield return null; if (id == Id) yield break; Between = true; WebBoot.It.StartCoroutine(Bring(id)); while (Between) yield return null; }

        // Behind closed eyes: wait for the packet, let go of the town that was, open the packet.
        static IEnumerator Bring(string id)
        {
            WebBoot.Fetch(id); float asked = Time.realtimeSinceStartup, told = 0; while (!WebBoot.Lies(id)) { if (WebBoot.Lost(id)) { Between = false; yield break; } if (Time.realtimeSinceStartup > told + 6 && Time.realtimeSinceStartup > asked + 2) { told = Time.realtimeSinceStartup; Ev.Hint?.Invoke(id == "road" ? Say.T("The driver is having a last look round.", "Le chauffeur fait un dernier tour du bus.") : Say.T("Still a few kilometres. A moment.", "Encore quelques kilomètres. Un instant."), 6); } yield return null; }
            string was = open; Id = ""; open = id; if (nav.valid) NavMesh.RemoveNavMeshData(nav); if (world != null) { world.SetActive(false); Object.Destroy(world); world = null; } yield return null; if (was != id) { WebBoot.Drop(was); yield return Resources.UnloadUnusedAssets(); System.GC.Collect(); yield return WebBoot.Open(id); } if (LoadWeb(id)) { if (Tour.world != null && Lives.It != null && Lives.It.bodies.Count > 0) Lives.It.Rehome(); } else { Debug.LogError("could not get to " + id); if (was != id) { WebBoot.Fetch(was); yield return WebBoot.Open(was); open = was; LoadWeb(was); } } Between = false;
        }

        static bool LoadWeb(string id)
        {
            if (id == Id) return false; bool home = id == "paris"; var pre = Res.Load<GameObject>(home ? "Set/Venue" : "Sites/" + id); if (pre == null) { if (Id == "" && !home) Debug.LogWarning("no town: " + id); return false; } Id = id; if (nav.valid) NavMesh.RemoveNavMeshData(nav); if (world != null) { world.SetActive(false); Object.Destroy(world); }
            var map = Res.Load<NavMeshData>(home ? "Play/Nav" : "Sites/" + id + "_nav"); if (map != null) nav = NavMesh.AddNavMeshData(map);
            if (!home) { world = Object.Instantiate(pre); world.name = id; } else { world = new GameObject("Paris"); world.SetActive(false); Paris(world.AddComponent<Site>()); foreach (var n in new[] { "Street", "Venue" }) { var g = Object.Instantiate(Res.Load<GameObject>("Set/" + n), world.transform); g.name = n; var d = g.GetComponentInChildren<Daylight>(true); if (d == null) continue; if (Daylight.It != null) Object.DestroyImmediate(d.gameObject); else d.transform.SetParent(null, true); /* the sky belongs to every town */ } world.SetActive(true); }
            Physics.SyncTransforms(); return true;
        }
    }
}
#endif
