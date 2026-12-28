using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Stills without play mode, from the height of somebody's eyes, with the house in any state.
    public static class VenueEye
    {
        public static float ev = 0; public static bool bring = true;
        public static string Shot(string name, string state, Vector3 at, Vector3 to, float fov = 68, int w = 1600, int h = 900, int frames = 24)
        {
            var root = Object.FindAnyObjectByType<VenueLights>(); if (root != null) foreach (var l in root.lamps) { float v = House.Level(l.circuit, state); l.light.enabled = v > .004f && VenueLights.Seen(at).Contains(l.room); l.light.intensity = l.full * v; }
            if (root != null) foreach (var g in root.glows) g.material.SetColor("_EmissiveColor", g.full * House.Level(g.circuit, state));
            if (root != null) { foreach (var x in root.airs) if (x.volume != null && x.volume.sharedProfile.TryGet<IndirectLightingController>(out var ic)) { VenueLights.Fill(ic, VenueLights.Bounce(x, n => House.Level(n, state))); if (x.volume.sharedProfile.TryGet<Exposure>(out var ex)) ex.compensation.value = VenueLights.Ev(x, state); } root.Windows(); }
            var c = new GameObject("venue eye") { hideFlags = HideFlags.DontSave }; var cam = c.AddComponent<Camera>(); var hd = c.AddComponent<HDAdditionalCameraData>(); c.transform.position = at; c.transform.LookAt(to); cam.fieldOfView = Camera.HorizontalToVerticalFieldOfView(fov, (float)w / h); cam.nearClipPlane = .04f; cam.farClipPlane = 200; hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; cam.enabled = false;
            var rt = new RenderTexture(w, h, 24, GraphicsFormat.R8G8B8A8_SRGB); cam.targetTexture = rt; var watch = System.Diagnostics.Stopwatch.StartNew(); for (int i = 0; i < frames; i++) cam.Render(); var old = RenderTexture.active; RenderTexture.active = rt; var t = new Texture2D(w, h, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, w, h), 0, 0); RenderTexture.active = old;
            string f = "Captures/venue_" + name + ".jpg"; Directory.CreateDirectory("Captures"); File.WriteAllBytes(f, t.EncodeToJPG(88)); Object.DestroyImmediate(t); Object.DestroyImmediate(c); rt.Release(); Object.DestroyImmediate(rt);
            if (root != null) foreach (var g in root.glows) g.material.SetColor("_EmissiveColor", g.full);
            if (bring && SceneView.lastActiveSceneView is SceneView s) s.LookAt(at + (to - at).normalized * 2, Quaternion.LookRotation(to - at), 1.2f, false, true);       // the owner is watching this window
            return f + " " + watch.ElapsedMilliseconds + " ms";
        }

        // Milliseconds for one whole frame at 2560 x 1440 from a point, with the set and without it.
        public static string Cost(string state, Vector3 at, Vector3 to)
        {
            var root = Object.FindAnyObjectByType<VenueLights>(); Shot("cost", state, at, to, 78, 640, 360, 8); var c = new GameObject("venue cost") { hideFlags = HideFlags.DontSave }; var cam = c.AddComponent<Camera>(); c.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing; c.transform.position = at; c.transform.LookAt(to); cam.fieldOfView = 46; cam.nearClipPlane = .04f; cam.farClipPlane = 200; cam.enabled = false;
            var rt = new RenderTexture(2560, 1440, 24, GraphicsFormat.R8G8B8A8_SRGB); cam.targetTexture = rt; var t = new Texture2D(1, 1, TextureFormat.RGB24, false); string s = "";
            for (int pass = 0; pass < 2; pass++)
            {
                if (pass == 1) root.gameObject.SetActive(false); var w = new System.Diagnostics.Stopwatch(); for (int i = 0; i < 60; i++) { if (i == 20) w.Start(); cam.Render(); RenderTexture.active = rt; t.ReadPixels(new Rect(0, 0, 1, 1), 0, 0); RenderTexture.active = null; }
                s += (pass == 0 ? "with " : ", without ") + (w.Elapsed.TotalMilliseconds / 40).ToString("F1") + " ms";
            }
            root.gameObject.SetActive(true); Object.DestroyImmediate(c); rt.Release(); Object.DestroyImmediate(rt); Object.DestroyImmediate(t); return s;
        }

        // The real sky at a minute of the day, with eyes that adapt at once.
        public static void Sky(float minute)
        {
            var grey = GameObject.Find("Greybox sun"); if (grey != null) Object.DestroyImmediate(grey);
            Daylight.Set(minute, 0); Daylight.It.editMinute = minute; foreach (var n in new[] { "Update", "LateUpdate" }) typeof(Daylight).GetMethod(n, System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Public)?.Invoke(Daylight.It, null);
            var o = GameObject.Find("venue eyes"); if (o != null) Object.DestroyImmediate(o); o = new GameObject("venue eyes") { hideFlags = HideFlags.DontSave }; var v = o.AddComponent<Volume>(); v.isGlobal = true; v.priority = 99; v.sharedProfile = ScriptableObject.CreateInstance<VolumeProfile>(); v.sharedProfile.Add<Exposure>().adaptationMode.Override(AdaptationMode.Fixed);
        }
    }
}
