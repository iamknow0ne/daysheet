using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.AI;

namespace DS.Ed
{
    // Where people can walk, worked out from the colliders of the set. Run again whenever the set changes.
    public static class Nav
    {
        const string Path = "Assets/DS/Resources/Play/Nav.asset";
        public static string Bake() => Bake(Path, new Bounds(new Vector3(0, 0, 10), new Vector3(130, 40, 90)), "street");
        // from: the place everything is measured from. Whoever cannot walk there from here has been forgotten.
        public static string Bake(string Path, Bounds box, string from_)
        {
            Physics.SyncTransforms(); var src = new List<NavMeshBuildSource>(); NavMeshBuilder.CollectSources(box, 1 << Layer.Ground | 1 << Layer.Prop, NavMeshCollectGeometry.PhysicsColliders, 0, new List<NavMeshBuildMarkup>(), src);
            var s = NavMesh.GetSettingsByIndex(0); s.agentRadius = .22f; s.agentHeight = 1.55f; s.agentClimb = .33f; s.agentSlope = 48; s.overrideVoxelSize = true; s.voxelSize = .055f; s.minRegionArea = .4f; s.overrideTileSize = true; s.tileSize = 256;
            var d = NavMeshBuilder.BuildNavMeshData(s, src, box, Vector3.zero, Quaternion.identity); if (d == null) return "no mesh"; Directory.CreateDirectory(System.IO.Path.GetDirectoryName(Path)); AssetDatabase.DeleteAsset(Path); AssetDatabase.CreateAsset(d, Path); AssetDatabase.SaveAssets(); return Check(d, src.Count, from_);
        }

        // Can everybody get everywhere? Names every spot that nobody could reach from the street.
        static string Check(NavMeshData d, int sources, string from_)
        {
            NavMesh.RemoveAllNavMeshData(); var h = NavMesh.AddNavMeshData(d); var bad = new List<string>(); var spots = Object.FindObjectsByType<Spot>(FindObjectsSortMode.None); int good = 0;
            var from = spots.FirstOrDefault(s => s.place == from_); NavMeshHit a = default; bool ok = from != null && NavMesh.SamplePosition(from.transform.position, out a, 1.5f, -1); var path = new NavMeshPath();
            foreach (var s in spots) { if (!ok || !NavMesh.SamplePosition(s.pose == "lie" ? Pilot.Beside(s) : s.transform.position, out var b, 1.2f, -1) || !NavMesh.CalculatePath(a.position, b.position, -1, path) || path.status != NavMeshPathStatus.PathComplete) bad.Add(s.place); else good++; }
            NavMesh.RemoveNavMeshData(h); return sources + " colliders, " + good + " of " + spots.Length + " spots reachable. Not: " + string.Join(", ", bad.GroupBy(x => x).Select(g => g.Key + " x" + g.Count()));
        }
    }
}
