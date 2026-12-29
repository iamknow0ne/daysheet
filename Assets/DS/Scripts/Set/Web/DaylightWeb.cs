#if !DS_HDRP
using UnityEngine;
using UnityEngine.Rendering;

namespace DS
{
    // The browser's half of Daylight: a painted sky, one sun with a shadow, haze in the shaders. The hours themselves are in Daylight.cs, the same for both.
    public partial class Daylight
    {
        Material dome; static readonly int Top = Shader.PropertyToID("_DSSkyT"), Mid = Shader.PropertyToID("_DSSkyM"), Low = Shader.PropertyToID("_DSSkyB"), Haze = Shader.PropertyToID("_DSHaze"), SunC = Shader.PropertyToID("_DSSun");
        void OnDisable() { if (sun != null) Kill(sun.gameObject); if (fall != null) Kill(fall.gameObject); if (dome != null) Kill(dome); if (It == this) It = null; }

        void Build()
        {
            foreach (var n in new[] { "sun", "rain" }) { var old = transform.Find(n); if (old != null) Kill(old.gameObject); }
            var g = Child("sun"); sun = g.AddComponent<Light>(); sun.type = LightType.Directional; sun.shadows = LightShadows.Soft; sun.useColorTemperature = false; sun.shadowStrength = 1; sun.shadowBias = .04f; sun.shadowNormalBias = .4f; RenderSettings.sun = sun;
            var sh = Shader.Find("DS/Sky"); if (sh != null) { dome = new Material(sh) { hideFlags = HideFlags.DontSave }; RenderSettings.skybox = dome; } RenderSettings.ambientMode = AmbientMode.Flat; RenderSettings.ambientLight = Color.black; RenderSettings.defaultReflectionMode = DefaultReflectionMode.Custom; RenderSettings.fog = false; Rain();
        }

        // haze: how far one sees, metres
        void Air(Color top, Color mid, Color low, float haze, float cloud)
        {
            Shader.SetGlobalVector(Top, top); Shader.SetGlobalVector(Mid, mid); Shader.SetGlobalVector(Low, low); Shader.SetGlobalVector(Haze, new Vector4(1 / haze, cloud, sun.enabled ? 1 : 0, 0)); Shader.SetGlobalVector(SunC, (Vector4)(sun.color * sun.intensity)); sun.shadowStrength = Mathf.Lerp(.55f, 1, Smooth(1500, 9000, sun.intensity));
        }
    }
}
#endif
