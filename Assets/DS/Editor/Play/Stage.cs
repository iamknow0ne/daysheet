using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace DS.Ed
{
    // Puts the finished parts of the set into the one scene, with the grey stand-in for whatever is missing, works out where people can walk, and saves.
    public static class Stage
    {
        public static string Set()
        {
            if (EditorSceneManager.GetActiveScene().path != Setup.Scene) EditorSceneManager.OpenScene(Setup.Scene); bool[] has = new bool[3]; string[] parts = { "Bus", "Street", "Venue" };
            for (int i = 0; i < 3; i++)
            {
                var root = GameObject.Find("/" + parts[i]); if (root != null) Object.DestroyImmediate(root); var pre = Resources.Load<GameObject>("Set/" + parts[i]); has[i] = pre != null;
                if (pre != null) { var o = (GameObject)PrefabUtility.InstantiatePrefab(pre); o.name = parts[i]; }
            }
            var grey = GameObject.Find("/Greybox"); if (grey != null) Object.DestroyImmediate(grey); if (has.Any(h => !h)) { Greybox.Go(!has[0], !has[1], !has[2]); var sun = GameObject.Find("Greybox sun"); if (has[1] && sun != null) Object.DestroyImmediate(sun); }
            string nav = Nav.Bake(); EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene()); return "bus " + has[0] + ", street " + has[1] + ", venue " + has[2] + " | " + nav;
        }
    }
}
