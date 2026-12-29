using System;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace DS.WebEd
{
    // Which surfaces lie in this box? For finding two that flicker through each other:  -executeMethod DS.WebEd.Probe.Run -ds.box paris x0,y0,z0,x1,y1,z1
    public static class Probe
    {
        public static void Run()
        {
            var a = Environment.GetCommandLineArgs(); int i = Array.IndexOf(a, "-ds.box"); var n = a[i + 2].Split(',').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); var b = new Bounds(); b.SetMinMax(new Vector3(n[0], n[1], n[2]), new Vector3(n[3], n[4], n[5])); EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            foreach (var f in a[i + 1] == "paris" ? new[] { "Set/Street", "Set/Venue" } : new[] { "Sites/" + a[i + 1] })
            {
                var g = (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Source/Files/" + f + ".prefab")); foreach (var r in g.GetComponentsInChildren<MeshRenderer>(true))
                {
                    if (!r.bounds.Intersects(b)) continue; var m = r.GetComponent<MeshFilter>()?.sharedMesh; if (m == null) continue; var v = m.vertices.Select(r.transform.TransformPoint).ToArray(); var nn = m.normals; for (int s = 0; s < m.subMeshCount; s++)
                    {
                        var t = m.GetTriangles(s); foreach (var q in Enumerable.Range(0, t.Length / 3).Where(k => { var c = new Bounds(v[t[k * 3]], Vector3.zero); c.Encapsulate(v[t[k * 3 + 1]]); c.Encapsulate(v[t[k * 3 + 2]]); return c.Intersects(b); }).GroupBy(k => { var d = r.transform.TransformDirection(nn[t[k * 3]]); int ax = Mathf.Abs(d.x) > .7f ? 0 : Mathf.Abs(d.y) > .7f ? 1 : 2; return (ax, Mathf.Sign(d[ax]), Mathf.Round(v[t[k * 3]][ax] * 1000) / 1000); })) Debug.Log("WEB box: " + r.name + " / " + m.name + ", " + (s < r.sharedMaterials.Length ? r.sharedMaterials[s]?.name : "-") + ", " + q.Count() + " triangles facing " + (q.Key.Item2 > 0 ? "+" : "-") + "xyz"[q.Key.ax] + " at " + q.Key.Item3 + (r.gameObject.activeInHierarchy && r.enabled ? "" : " (off)"));
                    }
                }
            }
        }
    }
}
