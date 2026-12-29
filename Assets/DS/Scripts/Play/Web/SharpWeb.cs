#if !DS_HDRP
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace DS
{
    // The browser's Sharp: a page cannot ask the graphics chip how long it took, so the time between two pictures has to do. Draws the world smaller when that is too long, and larger again when there is room.
    public class Sharp : MonoBehaviour
    {
        public static float percent = 100; public static float goal = 1 / 58f, least = 55; float sum, next, calm; int n;
        void Start() { Application.targetFrameRate = -1; percent = Application.isMobilePlatform ? 80 : 100; Set(); next = Time.unscaledTime + 4; }
        static void Set() { var a = GraphicsSettings.currentRenderPipeline as UniversalRenderPipelineAsset; if (a != null) a.renderScale = percent / 100; }
        void Update()
        {
            float dt = Time.unscaledDeltaTime; if (dt > .25f) return; sum += dt; n++; if (Time.unscaledTime < next || n < 20) return; next = Time.unscaledTime + 1.2f; float s = sum / n; sum = 0; n = 0; float was = percent;
            if (s > goal * 1.25f) { percent = Mathf.Max(least, percent * Mathf.Clamp(Mathf.Sqrt(goal / s), .82f, .95f)); calm = Time.unscaledTime + 12; } else if (s < goal * 1.06f && Time.unscaledTime > calm) { percent = Mathf.Min(100, percent + 5); }
            if (Mathf.Abs(percent - was) > 1) Set();
        }
    }
}
#endif
