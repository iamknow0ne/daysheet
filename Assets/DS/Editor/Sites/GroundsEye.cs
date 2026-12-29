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
        // The renderer's own list of things only follows when a whole frame of the editor has gone by; behind other windows it takes no frames unless it is asked.
        static void Forget() => AppDomain.CurrentDomain.GetAssemblies().Select(x => x.GetType("UnityEngine.Rendering.GPUResidentDrawer", false)).FirstOrDefault(x => x != null)?.GetMethod("Reinitialize", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Static, null, Type.EmptyTypes, null)?.Invoke(null, null);
        public static string Tick() { Forget(); EditorApplication.QueuePlayerLoopUpdate(); SceneView.RepaintAll(); UnityEditorInternal.InternalEditorUtility.RepaintAllViews(); return "tick " + Time.renderedFrameCount; }
        public static string Hour(float minute, float rain) { var day = UnityEngine.Object.FindAnyObjectByType<Daylight>(); day.Refresh(minute, rain); EditorApplication.QueuePlayerLoopUpdate(); SceneView.RepaintAll(); return "hour " + minute; }
        // The light of the sky comes back from the card some frames after it was asked for: a small picture asks for it, the frames between two calls bring it.
        public static string Warm() { var pic = new Texture2D(64, 36, TextureFormat.RGB24, false); One(pic, 0, 0, 64, 36, new Vector3(-12, 1.65f, -1), new Vector3(20, 2, -4), 68, 3); UnityEngine.Object.DestroyImmediate(pic); return Tick(); }
        public static string Shut() => Sites.Shut();

        // views: "name|minute|rain|eye x y z|at x y z|fov", one per picture. Where Rooms has not built yet, plain grey blocks stand for the building.
        public static string Sheet(string file, int across, int w, int h, params string[] views)
        {
            var day = UnityEngine.Object.FindAnyObjectByType<Daylight>(); if (day == null) return "no Daylight in the scene"; ShaderUtil.allowAsyncCompilation = false; var pic = new Texture2D(w * across, h * ((views.Length + across - 1) / across), TextureFormat.RGB24, false); float last = -1;
            for (int i = 0; i < views.Length; i++)
            {
                var a = views[i].Split('|'); float[] F(string s) => s.Split(' ').Select(x => float.Parse(x, System.Globalization.CultureInfo.InvariantCulture)).ToArray(); float min = F(a[1])[0], rain = F(a[2])[0]; day.Refresh(min, rain); House.Set("doors");
                if (min != last) foreach (var q in UnityEngine.Object.FindObjectsByType<HDAdditionalReflectionData>(FindObjectsSortMode.None)) if (q.realtimeMode == ProbeSettings.RealtimeMode.OnDemand) q.RequestRenderNextUpdate(); var e = F(a[3]); var t = F(a[4]); One(pic, i % across * w, pic.height - (i / across + 1) * h, w, h, new Vector3(e[0], e[1], e[2]), new Vector3(t[0], t[1], t[2]), F(a[5])[0], min != last ? 34 : 22); last = min;
            }
            Directory.CreateDirectory("Captures"); File.WriteAllBytes("Captures/" + file + ".jpg", pic.EncodeToJPG(84)); UnityEngine.Object.DestroyImmediate(pic); return file + " " + views.Length;
        }
        // What the mirror of the street has seen: how bright it is, and every point of it that is no number (one such pixel, once blurred, whitens each rough surface of the town), with what stands there.
        public static string Mirrors()
        {
            string r = ""; foreach (var q in UnityEngine.Object.FindObjectsByType<HDAdditionalReflectionData>(FindObjectsSortMode.None))
            {
                if (q.GetComponent<StreetMirror>() == null || q.transform.root.name != "site_open") continue; var t = q.realtimeTexture; if (t == null) { r += "no picture; "; continue; } var a = AsyncGPUReadback.Request(t, 0, 0, t.width, 0, t.height, 0, 6, UnityEngine.Experimental.Rendering.GraphicsFormat.R32G32B32A32_SFloat); a.WaitForCompletion(); if (a.hasError) { r += "cannot be read; "; continue; }
                int w = t.width, bad = 0; double sum = 0; float top = 0; string where = ""; for (int f = 0; f < 6; f++)
                {
                    var d = a.GetData<Vector4>(f); for (int i = 0; i < d.Length; i++)
                    {
                        float l = Mathf.Max(d[i].x, Mathf.Max(d[i].y, d[i].z)); if (l < 65500) { sum += l; top = Mathf.Max(top, l); continue; }
                        if (bad++ > 5) continue; float u = 2 * (i % w + .5f) / w - 1, v = 2 * (i / w + .5f) / w - 1; foreach (float s in new[] { -1f, 1f }) { float y = v * s; var n = f == 0 ? new Vector3(1, y, -u) : f == 1 ? new Vector3(-1, y, u) : f == 2 ? new Vector3(u, 1, -y) : f == 3 ? new Vector3(u, -1, y) : f == 4 ? new Vector3(u, y, 1) : new Vector3(-u, y, -1); where += (s < 0 ? " (" : " or (") + At(q.transform.position, n.normalized) + ")"; } where += " " + l.ToString("0") + ",";
                    }
                }
                r += q.transform.parent.name.Replace("(Clone)", "") + " mean " + (sum / (6 * w * w)).ToString("0") + " top " + top.ToString("0") + ", no numbers: " + bad + where + "; ";
            }
            return r;
        }
        // The thing a ray from here meets first, and the material it is made of.
        static System.Reflection.MethodInfo hits; static string At(Vector3 o, Vector3 n)
        {
            hits ??= typeof(HandleUtility).GetMethod("IntersectRayMesh", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Static); if (hits == null) return "no way to look"; string best = "nothing"; float near = 1e9f; var ray = new Ray(o, n);
            foreach (var m in UnityEngine.Object.FindObjectsByType<MeshRenderer>(FindObjectsSortMode.None))
            {
                var f = m.GetComponent<MeshFilter>(); if (!m.enabled || f == null || f.sharedMesh == null || !m.bounds.IntersectRay(ray, out float d0) || d0 > near) continue; var x = new object[] { ray, f.sharedMesh, m.transform.localToWorldMatrix, null }; if (!(bool)hits.Invoke(null, x)) continue; var h = (RaycastHit)x[3]; if (h.distance >= near || h.distance < .01f) continue; near = h.distance; best = m.name + " ?";
                for (int k = 0; k < f.sharedMesh.subMeshCount; k++) { var b = f.sharedMesh.GetSubMesh(k); if (h.triangleIndex * 3 >= b.indexStart && h.triangleIndex * 3 < b.indexStart + b.indexCount && k < m.sharedMaterials.Length && m.sharedMaterials[k] != null) best = m.name + " " + m.sharedMaterials[k].name + " normal " + h.normal.ToString("0.00"); }
            }
            return best + (near < 1e8f ? " at " + (o + n * near).ToString("0.00") : " towards " + n.ToString("0.00"));
        }
        // Compiles every pass of our own shaders, also those the editor has not needed yet, and says what is wrong with them.
        public static string Passes() => string.Join(" | ", new[] { "DS/GWater", "DS/GPane" }.Select(n => { var sh = Shader.Find(n); if (sh == null) return n + " missing"; var m = new Material(sh); for (int i = 0; i < m.passCount; i++) ShaderUtil.CompilePass(m, i, true); int c = m.passCount; UnityEngine.Object.DestroyImmediate(m); return n + ": " + c + " passes, " + string.Join("; ", ShaderUtil.GetShaderMessages(sh).Select(q => q.severity + " " + q.message + " " + q.file + ":" + q.line).Distinct()); }));
        // After Sites.Join: every place nobody can walk to, by name, with where it is.
        public static string Lost(string id)
        {
            var o = UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DS/Resources/Sites/" + id + ".prefab")); UnityEngine.AI.NavMesh.RemoveAllNavMeshData(); var h = UnityEngine.AI.NavMesh.AddNavMeshData(AssetDatabase.LoadAssetAtPath<UnityEngine.AI.NavMeshData>("Assets/DS/Resources/Sites/" + id + "_nav.asset")); string r = id + ": ";
            var S = o.GetComponentsInChildren<Spot>(true); var f = (S.FirstOrDefault(x => x.place == "street") ?? S.First(x => x.place == "home_street")); UnityEngine.AI.NavMesh.SamplePosition(f.transform.position, out var a, 1.5f, -1); var path = new UnityEngine.AI.NavMeshPath();
            foreach (var s in S) { bool near = UnityEngine.AI.NavMesh.SamplePosition(s.pose == "lie" ? Pilot.Beside(s) : s.transform.position, out var b, 1.2f, -1); if (near && UnityEngine.AI.NavMesh.CalculatePath(a.position, b.position, -1, path) && path.status == UnityEngine.AI.NavMeshPathStatus.PathComplete) continue; r += s.place + " " + s.pose + " " + s.transform.position.ToString("0.0") + (near ? " island at " + b.position.ToString("0.0") : " nothing near") + "; "; }
            UnityEngine.AI.NavMesh.RemoveNavMeshData(h); UnityEngine.Object.DestroyImmediate(o); return r;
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
