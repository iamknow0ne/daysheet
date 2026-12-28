using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Contact sheets of a site from the open editor, without play mode: rue Boyer and the venue step aside, the site takes their place, and everything is put back afterwards.
    public static class GroundsEye
    {
        [Serializable] class Box { public float[] r; public float h; } [Serializable] class Spec { public Box[] building; public Box front_house; public float floor; }
        // Three calls with a frame between them, because the renderer only notices then what has gone: Open("lille"), Sheet(...), Shut().
        public static string Open(string id)
        {
            Shut(); foreach (var n in new[] { "/Street", "/Venue", "/Greybox" }) { var o = GameObject.Find(n); if (o != null) o.SetActive(false); }
            var g = AssetDatabase.LoadAssetAtPath<GameObject>(GroundsMats.Art + id + ".prefab"); if (g == null) return "no prefab " + id; new GameObject("site_sky").AddComponent<Daylight>(); var root = new GameObject("site_open"); UnityEngine.Object.Instantiate(g, root.transform);
            var rooms = AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DS/Art/Sites/Rooms/" + id + ".prefab"); if (rooms != null) UnityEngine.Object.Instantiate(rooms, root.transform); else Blocks(id, root.transform); return "open " + id + (rooms != null ? " with its rooms" : "");
        }
        public static string Hour(float minute, float rain) { var day = UnityEngine.Object.FindAnyObjectByType<Daylight>(); day.Refresh(minute, rain); EditorApplication.QueuePlayerLoopUpdate(); SceneView.RepaintAll(); return "hour " + minute; }
        public static string Shut() => Sites.Shut();

        // views: "name|minute|rain|eye x y z|at x y z|fov", one per picture. Where Rooms has not built yet, plain grey blocks stand for the building.
        public static string Sheet(string file, int across, int w, int h, params string[] views)
        {
            var day = UnityEngine.Object.FindAnyObjectByType<Daylight>(); if (day == null) return "no Daylight in the scene"; ShaderUtil.allowAsyncCompilation = false; var pic = new Texture2D(w * across, h * ((views.Length + across - 1) / across), TextureFormat.RGB24, false); float last = -1;
            for (int i = 0; i < views.Length; i++)
            {
                var a = views[i].Split('|'); float[] F(string s) => s.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); float min = F(a[1])[0], rain = F(a[2])[0]; day.Refresh(min, rain); House.Set("doors");
                if (min != last) foreach (var q in UnityEngine.Object.FindObjectsByType<HDAdditionalReflectionData>(FindObjectsSortMode.None)) if (q.realtimeMode == ProbeSettings.RealtimeMode.OnDemand) q.RequestRenderNextUpdate(); var e = F(a[3]); var t = F(a[4]); One(pic, i % across * w, pic.height - (i / across + 1) * h, w, h, new Vector3(e[0], e[1], e[2]), new Vector3(t[0], t[1], t[2]), F(a[5])[0], min != last ? 14 : 9); last = min;
            }
            Directory.CreateDirectory("Captures"); File.WriteAllBytes("Captures/" + file + ".jpg", pic.EncodeToJPG(84)); UnityEngine.Object.DestroyImmediate(pic); return file + " " + views.Length;
        }
        static void Blocks(string id, Transform home)
        {
            var f = "Tools/Sites/specs/" + id + ".json"; var s = JsonUtility.FromJson<Spec>(File.ReadAllText(f)); var m = GroundsMats.Get("g_conc"); foreach (var b in (s.building ?? new Box[0]).Concat(new[] { s.front_house })) { if (b == null || b.r == null || b.r.Length < 4) continue; var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.transform.SetParent(home); g.transform.position = new Vector3(b.r[0] + b.r[1], b.h, b.r[2] + b.r[3]) / 2; g.transform.localScale = new Vector3(b.r[1] - b.r[0], b.h, b.r[3] - b.r[2]); var r = g.GetComponent<Renderer>(); r.sharedMaterial = m; r.renderingLayerMask = Daylight.Outside; }
        }
        static void One(Texture2D pic, int x, int y, int w, int h, Vector3 eye, Vector3 at, float fov, int frames)
        {
            var g = new GameObject("eye") { hideFlags = HideFlags.HideAndDontSave }; var c = g.AddComponent<Camera>(); c.nearClipPlane = .05f; c.farClipPlane = 1000; c.fieldOfView = fov; g.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(at - eye)); var hd = g.AddComponent<HDAdditionalCameraData>(); hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; hd.hasPersistentHistory = true; hd.volumeLayerMask = 1;
            var v = new GameObject("still") { hideFlags = HideFlags.HideAndDontSave }.AddComponent<Volume>(); v.isGlobal = true; v.priority = 100; var p = ScriptableObject.CreateInstance<VolumeProfile>(); p.Add<Exposure>(false).adaptationMode.Override(AdaptationMode.Fixed); v.sharedProfile = p;
            var rt = new RenderTexture(w, h, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB); c.targetTexture = rt; for (int i = 0; i < frames; i++) c.Render(); var old = RenderTexture.active; RenderTexture.active = rt; pic.ReadPixels(new Rect(0, 0, w, h), x, y); RenderTexture.active = old; pic.Apply(); c.targetTexture = null; rt.Release();
            UnityEngine.Object.DestroyImmediate(rt); UnityEngine.Object.DestroyImmediate(g); UnityEngine.Object.DestroyImmediate(v.gameObject); UnityEngine.Object.DestroyImmediate(p);
        }
    }
}
