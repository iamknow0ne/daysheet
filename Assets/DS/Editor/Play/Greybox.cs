using System.Collections.Generic;
using DS.Sim;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace DS.Ed
{
    // A plain grey version of the whole route, true to the map in docs/BRIEF.md. It stands in for any part of the set that is not finished, so the day can be played and tested from the first hour.
    public static class Greybox
    {
        static Material floor, wall, prop; static Transform root;

        public static string Go(bool bus = true, bool street = true, bool venue = true)
        {
            var old = GameObject.Find("Greybox"); if (old != null) Object.DestroyImmediate(old); root = new GameObject("Greybox").transform; floor = Mat(new Color(.32f, .32f, .33f)); wall = Mat(new Color(.55f, .54f, .52f)); prop = Mat(new Color(.4f, .3f, .22f));
            if (street) Street(); if (bus) Bus(); if (venue) Venue();
            var sun = new GameObject("Greybox sun").AddComponent<Light>(); sun.transform.SetParent(root); sun.type = LightType.Directional; sun.transform.rotation = Quaternion.Euler(38, 200, 0); sun.intensity = 9000; sun.shadows = LightShadows.Soft; sun.gameObject.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>();
            EditorSceneManager.MarkSceneDirty(EditorSceneManager.GetActiveScene()); return "grey box: " + root.GetComponentsInChildren<Spot>().Length + " spots";
        }

        static void Street()
        {
            Box("road", -2.5f, -5, 85, 6, -.1f, .1f, floor); Box("pavement", -2.5f, -1, 85, 2, -.02f, .12f, floor); Box("far pavement", -2.5f, -9, 85, 2, -.02f, .12f, floor);
            Box("facade a", -22.5f, .15f, 45, .3f, 0, 9, wall); Box("facade b", 21.5f, .15f, 37, .3f, 0, 9, wall); Box("lintel", 1.5f, .15f, 3, .3f, 3, 6, wall); Box("far side", -2.5f, -10.2f, 85, .3f, 0, 12, wall);
            Zone("street", -20, -5, 50, 10, 0, 4, "street"); Zone("queue", 12, -1, 18, 2, 0, 3, "street"); Zone("corner", -42, -5, 6, 10, 0, 4, "street"); Zone("bakery", 30, -1, 5, 2, 0, 3, "street");
            Spots("street", -6, -1.2f, 14, 1.1f, 0, "stand", 180); for (int i = 0; i < 40; i++) Put("queue", new Vector3(4 + i * .45f, 0, -.6f - (i % 2) * .5f), 270, "stand", "queue"); Spots("corner", -42, -1.2f, 10, .9f, 0, "stand", 90); Spots("bakery", 29, -1.1f, 4, .9f, 0, "stand", 0);
        }

        static void Bus()
        {
            const float x = -16, z = -3.4f; Box("lower deck", x, z, 14, 2.5f, .28f, .1f, floor); Box("upper deck a", x - 4.1f, z, 5.8f, 2.5f, 2.12f, .08f, floor); Box("upper deck b", x + 4.1f, z, 5.8f, 2.5f, 2.12f, .08f, floor); Box("upper deck c", x, z - .8f, 2.6f, .9f, 2.12f, .08f, floor); Box("roof", x, z, 14, 2.55f, 3.9f, .06f, wall);
            Box("side road", x, z - 1.27f, 14, .05f, .3f, 3.6f, wall); Box("side a", x - 4.75f, z + 1.27f, 4.5f, .05f, .3f, 3.6f, wall); Box("side b", x + 2.8f, z + 1.27f, 8.4f, .05f, .3f, 3.6f, wall); Box("front", x - 7, z, .05f, 2.5f, .3f, 3.6f, wall); Box("back", x + 7, z, .05f, 2.5f, .3f, 3.6f, wall);
            Ramp("bus step", new Vector3(x - 1.95f, .12f, -1.55f), new Vector3(x - 1.95f, .36f, -2.35f), .8f); Ramp("bus stairs", new Vector3(x - 1, .36f, z + .65f), new Vector3(x + 1.3f, 2.19f, z + .65f), .75f);
            for (int i = 0; i < 16; i++) { float bx = x + new[] { -5.9f, -3.9f, 2.5f, 4.5f }[i / 4]; int side = i % 2; bool top = (i / 2) % 2 == 1; float by = 2.24f + (top ? .72f : .02f), bz = z + (side == 0 ? -.88f : .88f); Box("bunk", bx, bz, 1.95f, .68f, by, .1f, prop); Put("bus_bunks", new Vector3(bx + .85f, by + .12f, bz), 90, "lie", ""); }
            Spots("bus_rear", x + 6.2f, z, 7, .45f, 2.2f, "sit", 270); Spots("bus_front", x - 4.4f, z, 7, .6f, .38f, "sit", 90); Spots("bus_galley", x + 3.2f, z, 2, .7f, .38f, "stand", 180); Spots("bus_wc", x + 5.2f, z - .6f, 1, .5f, .38f, "stand", 180); Put("bus_cab", new Vector3(x - 6.2f, .38f, z - .7f), 270, "sit", "");
            Zone("bus_bunks", x - .8f, z, 12.4f, 2.4f, 2.2f, 1.7f, "bunk"); Zone("bus_rear", x + 6.2f, z, 1.4f, 2.4f, 2.2f, 1.7f, "bunk"); Zone("bus_front", x - 3.8f, z, 4.4f, 2.4f, .35f, 1.75f, "small"); Zone("bus_galley", x + 1.6f, z, 5, 2.4f, .35f, 1.75f, "small"); Zone("bus_wc", x + 5.4f, z, 2.2f, 2.4f, .35f, 1.75f, "small"); Zone("bus_cab", x - 6.4f, z, 1.1f, 2.4f, .35f, 1.75f, "small");
        }

        static void Venue()
        {
            Box("passage", 1.5f, 2, 3, 4.2f, 0, .1f, floor); Box("court", 2.5f, 10, 11, 12, 0, .1f, floor); Box("resto floor", 14.5f, 9, 13, 14, 0, .1f, floor); Box("kitchen floor", 23.5f, 9, 5, 14, 0, .1f, floor); Box("wc floor", 14.5f, 18.5f, 6, 5, 0, .1f, floor);
            Ramp("down", new Vector3(1, .1f, 15.9f), new Vector3(1, -2.9f, 20.4f), 2.4f); Ring(1, 29, 10, 7.6f, -3); Ring(1, 29, 7.6f, 6.6f, -3.35f); Ring(1, 29, 6.6f, 5.6f, -3.7f); Ring(1, 29, 5.6f, 4.8f, -4.05f); Box("pit", 1, 30, 9.6f, 9, -4.4f, .1f, floor); Box("stage", 1, 36.5f, 8.4f, 5, -3.7f, .1f, prop); Ramp("stage step", new Vector3(-3.2f, -4.3f, 32.4f), new Vector3(-2.4f, -3.6f, 34.3f), .9f);
            Box("backstage", 14, 33, 18, 17, -3.7f, .1f, floor); Ramp("back stairs", new Vector3(20, -3.6f, 24.6f), new Vector3(9.5f, .1f, 15), 1.3f); Box("landing", 8.6f, 14.6f, 2.2f, 2, 0, .1f, floor);
            Spots("door", 1.5f, 2, 5, .7f, .1f, "stand", 180); Spots("box", .6f, 1.4f, 2, .7f, .1f, "sit", 90, ""); Spots("court", 2.5f, 9.5f, 30, 1.25f, .1f, "stand", 180); Spots("resto", 14, 8, 30, 1.3f, .1f, "sit", 0, "", 3); Spots("bar", 18.5f, 4, 8, .9f, .1f, "stand", 90); Spots("kitchen", 23.5f, 8, 3, 1.2f, .1f, "stand", 90, "cook"); Spots("wc_public", 14.5f, 19, 6, .9f, .1f, "stand", 0);
            Spots("stairs", 1, 20.9f, 4, .8f, -2.9f, "stand", 0); for (int i = 0; i < 40; i++) { float a = (200 + i % 20 * 7.2f) * Mathf.Deg2Rad, r = i < 20 ? 8.4f : 7.1f; Put("tiers", new Vector3(1 + Mathf.Cos(a) * r, i < 20 ? -2.9f : -3.25f, 29 + Mathf.Sin(a) * r), 0, i % 3 == 0 ? "sit" : "stand", ""); }
            Spots("pit", 1, 30.5f, 30, .9f, -4.3f, "stand", 0); Spots("foh", 1, 21.6f, 4, .9f, -2.9f, "work", 0); Spots("merch", -6.4f, 24.2f, 4, .8f, -2.9f, "stand", 60); Spots("hallbar", 7.4f, 23.8f, 10, .7f, -2.9f, "stand", 90);
            Put("stage", new Vector3(1, -3.6f, 34.6f), 180, "play", "soundcheck play"); Put("stage", new Vector3(-1.4f, -3.6f, 35), 180, "play", "soundcheck play"); Put("stage", new Vector3(3.4f, -3.6f, 35), 180, "play", "soundcheck play"); Put("stage", new Vector3(-.4f, -3.6f, 36.2f), 180, "play", "soundcheck play"); Put("stage", new Vector3(1.2f, -3.6f, 37.6f), 180, "play", "soundcheck play"); Spots("stage", 1, 36.4f, 8, 1.2f, -3.6f, "work", 180, "build check_rig load");
            Spots("wings", 6.8f, 36.4f, 6, .7f, -3.6f, "stand", 270); Spots("mons", 5.8f, 34.6f, 2, .8f, -3.6f, "work", 270); Spots("corridor", 12, 31, 6, .8f, -3.6f, "stand", 180); Spots("dressing", 15.6f, 36.4f, 10, 1, -3.6f, "sit", 180); Spots("dressing2", 20.4f, 36.4f, 8, .9f, -3.6f, "sit", 180); Put("shower", new Vector3(15, -3.6f, 28), 180, "stand", ""); Put("wc_back", new Vector3(17, -3.6f, 28), 180, "stand", ""); Spots("office", 12.5f, 27.5f, 4, .9f, -3.6f, "sit", 0);
            Zone("door", 1.5f, 2, 3, 4, 0, 3, "small"); Zone("court", 2.5f, 10, 11, 12, 0, 4, "court"); Zone("resto", 13, 9, 9, 14, 0, 3.4f, "small"); Zone("bar", 19.2f, 5, 3.6f, 6, 0, 3.4f, "small"); Zone("kitchen", 23.5f, 9, 5, 14, 0, 3.4f, "small"); Zone("wc_public", 14.5f, 18.6f, 6, 5, 0, 3, "small"); Zone("stairs", 1, 18.6f, 3, 4.6f, -3, 6, "corridor");
            Zone("tiers", 1, 27, 20, 14, -4.2f, 5, "hall"); Zone("pit", 1, 30, 9.6f, 8, -4.4f, 3.6f, "hall"); Zone("merch", -6.4f, 24.2f, 3, 3, -3, 3, "hall"); Zone("hallbar", 7.4f, 23.8f, 3, 4, -3, 3, "hall"); Zone("foh", 1, 21.6f, 3, 1.6f, -3, 3, "hall"); Zone("stage", 1, 36.5f, 8, 5, -3.6f, 3, "hall"); Zone("wings", 7, 36.5f, 3, 5, -3.6f, 3, "corridor"); Zone("corridor", 14, 32, 18, 5, -3.6f, 3, "corridor"); Zone("dressing", 15.6f, 37, 4.6f, 6, -3.6f, 3, "small"); Zone("dressing2", 20.5f, 37, 4.6f, 6, -3.6f, 3, "small"); Zone("shower", 15, 27.6f, 1.6f, 2.6f, -3.6f, 3, "small"); Zone("wc_back", 17, 27.6f, 1.6f, 2.6f, -3.6f, 3, "small"); Zone("office", 12.4f, 27.4f, 3, 3, -3.6f, 3, "small");
        }

        static Material Mat(Color c) { var m = new Material(Shader.Find("HDRP/Lit")); m.SetColor("_BaseColor", c); m.SetFloat("_Smoothness", .2f); return m; }
        static void Box(string n, float x, float z, float sx, float sz, float y, float h, Material m) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.name = n; g.layer = Layer.Ground; g.transform.SetParent(root); g.transform.position = new Vector3(x, y + h / 2, z); g.transform.localScale = new Vector3(sx, h, sz); g.GetComponent<Renderer>().sharedMaterial = m; }
        static void Ramp(string n, Vector3 a, Vector3 b, float w) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.name = n; g.layer = Layer.Ground; g.transform.SetParent(root); g.transform.position = (a + b) / 2 + Vector3.down * .05f; g.transform.rotation = Quaternion.LookRotation(b - a); g.transform.localScale = new Vector3(w, .1f, (b - a).magnitude + .12f); g.GetComponent<Renderer>().sharedMaterial = floor; }

        // One level of the round hall, open towards the stage.
        static void Ring(float x, float z, float outer, float inner, float y)
        {
            var v = new List<Vector3>(); var t = new List<int>(); const int n = 40; for (int i = 0; i <= n; i++) { float a = (168 + i * (204f / n)) * Mathf.Deg2Rad; foreach (var h in new[] { y + .1f, y - 1.4f }) foreach (var r in new[] { outer, inner }) v.Add(new Vector3(x + Mathf.Cos(a) * r, h, z + Mathf.Sin(a) * r)); }
            for (int i = 0; i < n; i++) { int k = i * 4; t.AddRange(new[] { k, k + 1, k + 4, k + 1, k + 5, k + 4, k + 1, k + 3, k + 5, k + 3, k + 7, k + 5 }); }
            var m = new Mesh { vertices = v.ToArray(), triangles = t.ToArray() }; m.RecalculateNormals(); var g = new GameObject("tier", typeof(MeshFilter), typeof(MeshRenderer), typeof(MeshCollider)); g.layer = Layer.Ground; g.transform.SetParent(root); g.GetComponent<MeshFilter>().sharedMesh = m; g.GetComponent<MeshCollider>().sharedMesh = m; g.GetComponent<Renderer>().sharedMaterial = floor;
        }
        static void Zone(string place, float x, float z, float sx, float sz, float y, float h, string room) { var g = new GameObject("zone " + place) { layer = Layer.Zone }; g.transform.SetParent(root); g.transform.position = new Vector3(x, y + h / 2, z); var c = g.AddComponent<BoxCollider>(); c.isTrigger = true; c.size = new Vector3(sx, h, sz); var o = g.AddComponent<Zone>(); o.place = place; o.room = room; }
        static void Put(string place, Vector3 p, float turn, string pose, string only) { var g = new GameObject("spot " + place); g.transform.SetParent(root); g.transform.SetPositionAndRotation(p, Quaternion.Euler(0, turn, 0)); var s = g.AddComponent<Spot>(); s.place = place; s.pose = pose; s.only = only; }
        static void Spots(string place, float x, float z, int n, float gap, float y, string pose, float turn, string only = "", int every = 1) { int side = Mathf.CeilToInt(Mathf.Sqrt(n)); for (int i = 0; i < n; i++) Put(place, new Vector3(x + (i % side - (side - 1) / 2f) * gap, y, z + (i / side - (n / side - 1) / 2f) * gap), turn + (i % every) * 120, pose, only); }
    }
}
