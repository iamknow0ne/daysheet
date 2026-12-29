using UnityEngine;
using UnityEngine.Rendering;

namespace DS
{
#if DS_HDRP
    // Keeps the picture moving: when the graphics chip is too busy, the world is drawn a little smaller and scaled up, and grows back when there is room.
    public class Sharp : MonoBehaviour
    {
        public static float percent = 100; const float Goal = 14.2f; readonly FrameTiming[] ft = new FrameTiming[1]; float sum, next; int n;

        void Start()
        {
            QualitySettings.vSyncCount = Screen.currentResolution.refreshRateRatio.value > 100 ? 2 : 1; percent = Most;      // sixty a second, also on a screen that could do twice that
            DynamicResolutionHandler.SetDynamicResScaler(() => percent, DynamicResScalePolicyType.ReturnsPercentage);
        }
        // Never more pixels than a 2560 x 1440 picture, never fewer than about 1280 x 720; the interface always stays at full size.
        static float Most => Mathf.Min(100, 100 * Mathf.Sqrt(3.7e6f / Mathf.Max(1, (float)Screen.width * Screen.height)));
        static float Least => Mathf.Clamp(100 * Mathf.Sqrt(.92e6f / Mathf.Max(1, (float)Screen.width * Screen.height)), 50, 100);

        void Update()
        {
            FrameTimingManager.CaptureFrameTimings(); if (FrameTimingManager.GetLatestTimings(1, ft) > 0 && ft[0].gpuFrameTime > .1) { sum += Mathf.Min((float)ft[0].gpuFrameTime, 60); n++; }
            if (Time.unscaledTime < next || n < 8) return; next = Time.unscaledTime + .4f; float ms = sum / n; sum = 0; n = 0;
            float want = percent * Mathf.Sqrt(Goal / ms); if (want < percent || ms < Goal * .82f) percent = Mathf.Clamp(Mathf.Lerp(percent, want, want < percent ? .5f : .2f), Least, Mathf.Max(Least, Most));
        }
    }
#endif
}
