using System.IO;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Stills of the bus and the street from the open editor, without entering play mode.
    public static class BusEye
    {
        // minute of the day, rain, where from, looking at. bunk 14's curtain can be pulled open (0..1). Writes Captures/name.jpg
        public static string Shot(string name, float minute, float rain, Vector3 eye, Vector3 at, float fov = 68, float open = 0, int w = 1440, int h = 810)
        {
            UnityEditor.ShaderUtil.allowAsyncCompilation = false; var day = Object.FindAnyObjectByType<Daylight>(); if (day == null) return "no Daylight in the scene"; day.Refresh(minute, rain); BusLight.open[14] = open; if (BusLight.It != null) BusLight.It.Refresh();
            foreach (var m in Object.FindObjectsByType<HDAdditionalReflectionData>(FindObjectsSortMode.None)) if (m.realtimeMode == ProbeSettings.RealtimeMode.OnDemand) m.RequestRenderNextUpdate();
            var g = new GameObject("eye") { hideFlags = HideFlags.HideAndDontSave }; var c = g.AddComponent<Camera>(); c.nearClipPlane = .02f; c.farClipPlane = 400; c.fieldOfView = fov; g.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(at - eye)); var hd = g.AddComponent<HDAdditionalCameraData>(); hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; hd.hasPersistentHistory = true; hd.volumeLayerMask = 1;
            var v = new GameObject("still") { hideFlags = HideFlags.HideAndDontSave }.AddComponent<Volume>(); v.isGlobal = true; v.priority = 100; var p = ScriptableObject.CreateInstance<VolumeProfile>(); p.Add<Exposure>(false).adaptationMode.Override(AdaptationMode.Fixed); v.sharedProfile = p;
            var rt = new RenderTexture(w, h, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB); c.targetTexture = rt; for (int i = 0; i < 20; i++) c.Render();
            var old = RenderTexture.active; RenderTexture.active = rt; var t = new Texture2D(w, h, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, w, h), 0, 0); t.Apply(); RenderTexture.active = old; Directory.CreateDirectory("Captures"); File.WriteAllBytes("Captures/" + name + ".jpg", t.EncodeToJPG(88)); BusLight.open[14] = 0;
            c.targetTexture = null; Object.DestroyImmediate(t); rt.Release(); Object.DestroyImmediate(rt); Object.DestroyImmediate(g); Object.DestroyImmediate(v.gameObject); Object.DestroyImmediate(p); return name;
        }
        // The same view with other settings of the traced light, to compare
        public static string Try(string name, float x, float y) { var was = Daylight.soft; Daylight.soft = new Vector2(x, y); Shot(name, 650, 0, B(.56f, 2.74f, .745f), B(-.6f, 2.60f, .68f)); Daylight.soft = was; return name + " "; }
        // How far each bunk is from the nearest place where somebody can stand
        public static string Reach() { var map = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AI.NavMeshData>("Assets/DS/Resources/Play/Nav.asset"); var h = UnityEngine.AI.NavMesh.AddNavMeshData(map); var r = ""; foreach (var s in Object.FindObjectsByType<Spot>(FindObjectsSortMode.None)) if (s.pose == "lie") r += (UnityEngine.AI.NavMesh.SamplePosition(s.transform.position, out var hit, 2, -1) ? hit.distance.ToString("0.00") + (hit.position.y > 1.9f ? "" : "(below)") : "none") + " "; UnityEngine.AI.NavMesh.RemoveNavMeshData(h); return r; }
        // The set of views worth looking at after a change. which: letters, for example "abf"
        public static string Views(string which)
        {
            var r = ""; foreach (var c in which) switch (c)
            {
                case 'a': r += Shot("bus_bunk", 690, 0, B(.56f, 2.74f, .745f), B(-.6f, 2.60f, .68f)); break; case 'b': r += Shot("bus_bunk_open", 690, 0, B(.56f, 2.74f, .745f), B(-.6f, 2.62f, -.2f), 68, 1); break;
                case 'c': r += Shot("bus_alley", 690, 0, B(-2.7f, 3.72f, 0), B(2, 3.3f, .05f)); break; case 'd': r += Shot("bus_down", 690, 0, B(-3.75f, 1.95f, .25f), B(-1.5f, 1.2f, -.05f)); break;
                case 'e': r += Shot("bus_rear_night", 60, 0, B(4.95f, 3.7f, -.1f), B(6.6f, 2.95f, .15f)); break; case 'f': r += Shot("street_day", 690, 0, new Vector3(-2.5f, 1.65f, -6.8f), new Vector3(6, 2.4f, 0)); break;
                case 'g': r += Shot("street_night", 60, .6f, new Vector3(-2.5f, 1.65f, -6.8f), new Vector3(6, 2.4f, 0)); break; case 'h': r += Shot("street_dusk", 1170, 0, new Vector3(13, 1.65f, -7.2f), new Vector3(-4, 2.6f, -1.5f)); break;
                case 'i': r += Shot("bus_outside", 690, 0, new Vector3(-27.5f, 1.65f, -7.0f), new Vector3(-15, 1.9f, -3)); break; case 'j': r += Shot("street_bakery", 1020, 0, new Vector3(27.5f, 1.65f, -4.6f), new Vector3(30.6f, 1.7f, 0)); break;
            }
            return r;
        }
        public static Vector3 B(float x, float y, float z) => new Vector3(x - 16, y - .12f, z - 3.4f);      // the bus's own axes to the world
    }
}
