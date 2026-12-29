using UnityEngine;
using UnityEngine.Rendering;

namespace DS
{
    // The sun that falls into one particular room for part of the day: a lamp with shadows outside the window, because the real one grazes the front.
    // It comes and goes slowly, and not at all when it rains.
    [ExecuteAlways]
    public class WindowSun : MonoBehaviour
    {
        public Light lamp; public float from = 870, to = 1065, soft = 40, full; float was = -1;
        void OnEnable() { was = -1; RenderPipelineManager.beginContextRendering += Look; } void OnDisable() { RenderPipelineManager.beginContextRendering -= Look; }
        void Look(ScriptableRenderContext c, System.Collections.Generic.List<Camera> all)
        {
            if (lamp == null) return; float m = Daylight.minute, dry = 1 - Daylight.rain, k = Mathf.Clamp01((m - from) / soft) * Mathf.Clamp01((to - m) / soft) * dry * dry; if (Mathf.Abs(k - was) < .002f) return; was = k; lamp.enabled = k > .01f; lamp.intensity = full * k;
        }
    }
}
