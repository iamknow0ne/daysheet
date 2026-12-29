using System.IO;
using System.Linq;
using Newtonsoft.Json.Linq;
using UnityEditor;
using UnityEngine;

namespace DS.Ed
{
    // Puts the two halves of a place together (docs/SITES.md): the building from Rooms, everything around it from Grounds. Works out where people can walk and saves Resources/Sites/<id>.
    public static class Sites
    {
        const string Out = "Assets/DS/Resources/Sites/", Art = "Assets/DS/Art/Sites/", Half = "Assets/DS/Art/Sites/Half/";

        public static string Join(string id)
        {
            var spec = JObject.Parse(File.ReadAllText("Tools/Sites/specs/" + id + ".json")); var halves = new[] { "Rooms", "Grounds" }.Select(k => AssetDatabase.LoadAssetAtPath<GameObject>(Art + k + "/" + id + ".prefab")).ToArray(); bool home = (bool?)spec["home"] == true, hotel = home || (bool?)spec["hotel"] == true;      /* home: your own street. Like a hotel it has no stage */ if (halves[1] == null && halves[0] == null) return id + ": nothing there yet";
            var away = new[] { "/Street", "/Venue", "/Greybox" }.Select(GameObject.Find).Where(g => g != null).ToList(); foreach (var g in away) g.SetActive(false); var root = new GameObject(id); string said;
            try
            {
                var site = root.AddComponent<Site>(); foreach (var h in halves.Where(h => h != null)) { var o = (GameObject)PrefabUtility.InstantiatePrefab(h, root.transform); foreach (var own in o.GetComponentsInChildren<Site>(true)) { EditorUtility.CopySerialized(own, site); Object.DestroyImmediate(own); } }
                site.id = id; site.venue = (string)spec["venue"]; site.city = (string)spec["city"]; site.show = !hotel; var q = root.GetComponentsInChildren<Transform>(true).Where(t => t.name.StartsWith("queue_") && t.GetComponent<Spot>() == null).OrderBy(t => int.TryParse(t.name.Substring(6), out int n) ? n : 999).ToArray(); if (q.Length > 0) site.queue = q.Select(t => t.position).ToArray();
                if (spec["hall"] is JObject hall) { var r = hall["r"].Select(x => (float)x).ToArray(); float f = (float?)spec["floor"] ?? 0, h = (float)hall["h"]; var b = new Bounds(); b.SetMinMax(new Vector3(r[0] - .2f, f - .3f, r[2] - .2f), new Vector3(r[1] + .2f, f + h, r[3] + .2f)); site.hall = b; }
                foreach (var t in root.GetComponentsInChildren<Transform>(true)) if (t.gameObject.layer == 0 && t.GetComponent<Collider>() != null && t.GetComponent<UnityEngine.Rendering.Volume>() == null) t.gameObject.layer = Layer.Prop;      /* never the air of a room: its box only says where the room is, and the camera looks for air on layer 0. On layer 7 every room was grey */
                /* a street without its house is kept apart, for looking at: the game takes whatever lies in Resources for a finished town */ bool whole = hotel || halves[0] != null && halves[1] != null; string to = whole ? Out : Half; if (!whole) foreach (var old in new[] { Out + id + ".prefab", Out + id + "_nav.asset" }) AssetDatabase.DeleteAsset(old); else foreach (var old in new[] { Half + id + ".prefab", Half + id + "_nav.asset" }) AssetDatabase.DeleteAsset(old);
                Directory.CreateDirectory(to); string nav = Nav.Bake(to + id + "_nav.asset", new Bounds(new Vector3(0, 0, 24), new Vector3(76, 40, 92)), home ? "home_street" : "street"); PrefabUtility.SaveAsPrefabAsset(root, to + id + ".prefab");
                var places = root.GetComponentsInChildren<Spot>(true).GroupBy(s => s.place).OrderBy(g => g.Key).Select(g => g.Key + " " + g.Count()); var need = home ? "home_street home_hall home_kitchen home_sofa home_bed home_bath home_shop home_cafe".Split(' ') : hotel ? new[] { "hotel_lobby", "hotel_room", "bistro", "street" } : "stage wings mons pit tiers foh hallbar bar resto kitchen merch corridor dressing dressing2 office shower wc_back wc_public stairs box door street court queue corner bakery".Split(' ');
                var none = need.Except(root.GetComponentsInChildren<Spot>(true).Select(s => s.place)).Concat(need.Except(root.GetComponentsInChildren<Zone>(true).Select(z => z.place)).Select(z => z + "(zone)")); int tris = 0; foreach (var f in root.GetComponentsInChildren<MeshFilter>()) if (f.sharedMesh != null) for (int i = 0; i < f.sharedMesh.subMeshCount; i++) tris += (int)f.sharedMesh.GetIndexCount(i) / 3;
                said = id + (whole ? "" : " | NOT IN THE GAME YET, one half is missing") + " | halves " + (halves[0] != null ? "rooms " : "") + (halves[1] != null ? "grounds" : "") + " | " + nav + " | MISSING: " + string.Join(" ", none) + " | front " + site.front.ToString("0.0") + ", crowd areas " + (site.crowd?.Length ?? 0) + ", indoor " + (site.indoor?.Length ?? 0) + ", queue " + (site.queue?.Length ?? 0) + " | " + root.GetComponentsInChildren<Renderer>().Length + (root.GetComponentsInChildren<UnityEngine.Rendering.Volume>(true).Count(v => v.gameObject.layer != 0) is int lost && lost > 0 ? " | GREY: " + lost + " rooms whose air the camera cannot see" : "") + " things, " + tris / 1000 + "k triangles, " + root.GetComponentsInChildren<Light>().Length + " lights";
            }
            finally { Object.DestroyImmediate(root); foreach (var g in away) g.SetActive(true); }
            AssetDatabase.SaveAssets(); return said;
        }
        // Look at a finished place in the open editor, in three calls with at least a frame between them (the renderer notices only then what has gone):  Open("lille")   Stills("...")   Shut()
        public static string Open(string id)
        {
            Shut(); var pre = AssetDatabase.LoadAssetAtPath<GameObject>(Out + id + ".prefab"); if (pre == null) pre = AssetDatabase.LoadAssetAtPath<GameObject>(Half + id + ".prefab"); if (pre == null) return "no " + id; foreach (var n in new[] { "/Street", "/Venue", "/Greybox" }) { var g = GameObject.Find(n); if (g != null) g.SetActive(false); } new GameObject("site_sky").AddComponent<Daylight>(); var o = Object.Instantiate(pre); o.name = "site_open"; return "open: " + id;
        }
        public static string Shut()
        {
            foreach (var g in UnityEngine.SceneManagement.SceneManager.GetActiveScene().GetRootGameObjects()) if (g.name == "site_open" || g.name == "site_sky") Object.DestroyImmediate(g); else if (g.name == "Street" || g.name == "Venue") g.SetActive(true); House.Set("work"); return "shut";
        }
        // "name minute rain house  x y z  x y z [fov] ; ..."  (house: off, work, soundcheck, doors, show, curfew)
        public static string Stills(string views)
        {
            string r = ""; foreach (var v in views.Split(';')) { var w = v.Trim().Split(new[] { ' ' }, System.StringSplitOptions.RemoveEmptyEntries); if (w.Length < 10) continue; float F(int i) => float.Parse(w[i], System.Globalization.CultureInfo.InvariantCulture); House.Set(w[3]); r += BusEye.Shot(w[0], F(1), F(2), new Vector3(F(4), F(5), F(6)), new Vector3(F(7), F(8), F(9)), w.Length > 10 ? F(10) : 68) + " "; } return r;
        }
        public static string All() => string.Join("\n", Directory.GetFiles("Tools/Sites/specs", "*.json").Select(f => Join(Path.GetFileNameWithoutExtension(f))));
    }
}
