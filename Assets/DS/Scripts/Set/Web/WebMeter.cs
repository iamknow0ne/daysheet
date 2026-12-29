#if !DS_HDRP
using System;
using Unity.Collections;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.RenderGraphModule;
using UnityEngine.Rendering.RenderGraphModule.Util;
using UnityEngine.Rendering.Universal;

namespace DS
{
    // The light meter of the browser's eye. It measures the picture itself, people and posters and all, the way the Mac's does: the middle counts most, the darkest third and the few brightest places are left out.
    public class WebMeter : ScriptableRenderPass, IDisposable
    {
        const int W = 32, H = 18; readonly Material mat; readonly RenderTexture tex; readonly RTHandle hand; readonly float[] stop = new float[W * H], weight = new float[W * H]; readonly int[] order = new int[W * H]; Texture2D copy; bool busy, drawn; float taken, sent; int wait;
        public static float Read = float.NaN, At = -99;                         // the last mean, in stops above one nit, and when it was measured

        public static WebMeter Make() { var s = Shader.Find("DS/Meter"); return s != null && s.isSupported ? new WebMeter(s) : null; }
        WebMeter(Shader s)
        {
            mat = new Material(s) { hideFlags = HideFlags.HideAndDontSave }; tex = new RenderTexture(W, H, 0, RenderTextureFormat.ARGB32, RenderTextureReadWrite.Linear) { name = "meter", hideFlags = HideFlags.HideAndDontSave, filterMode = FilterMode.Point }; tex.Create(); hand = RTHandles.Alloc(tex); renderPassEvent = RenderPassEvent.BeforeRenderingPostProcessing;
            for (int i = 0; i < stop.Length; i++) { float x = ((i % W) + .5f) / W * 2 - 1, y = (i / W + .5f) / H * 2 - 1; weight[i] = Mathf.Lerp(1, .12f, Mathf.SmoothStep(0, 1, (Mathf.Sqrt(x * x + y * y) - .15f) / 1.1f)); }
        }
        public override void RecordRenderGraph(RenderGraph g, ContextContainer frame) { var from = frame.Get<UniversalResourceData>().activeColorTexture; if (!from.IsValid()) return; g.AddBlitPass(new RenderGraphUtils.BlitMaterialParameters(from, g.ImportTexture(hand), mat, 0), "meter"); drawn = true; }

        // Before each picture: does the meter want it? ev: how far the eye is open for this one.
        public void Ask(Camera c, float ev) { if (busy || drawn || --wait > 0) return; wait = 5; taken = Mathf.Log(1 / (1.2f * Mathf.Pow(2, ev)), 2); c.GetUniversalAdditionalCameraData().scriptableRenderer.EnqueuePass(this); }
        // In the frame after: fetch it.
        public void Fetch()
        {
            if (!drawn || busy) return; drawn = false; float open = taken; if (SystemInfo.supportsAsyncGPUReadback) { busy = true; AsyncGPUReadback.Request(tex, 0, TextureFormat.RGBA32, r => { busy = false; if (!r.hasError) Weigh(r.GetData<Color32>(), open); }); return; }
            if (copy == null) copy = new Texture2D(W, H, TextureFormat.RGBA32, false, true) { hideFlags = HideFlags.HideAndDontSave }; var was = RenderTexture.active; RenderTexture.active = tex; copy.ReadPixels(new Rect(0, 0, W, H), 0, 0, false); RenderTexture.active = was; Weigh(copy.GetRawTextureData<Color32>(), open);
        }
        void Weigh(NativeArray<Color32> p, float open)
        {
            if (p.Length < stop.Length) return; float all = 0; for (int i = 0; i < stop.Length; i++) { stop[i] = p[i].r / 255f * 32 - 18 - open; order[i] = i; all += weight[i]; } Array.Sort(order, (a, b) => stop[a].CompareTo(stop[b]));
            float sum = 0, w = 0, at = 0; foreach (int i in order) { at += weight[i]; if (at < all * .30f) continue; if (at > all * .94f) break; sum += stop[i] * weight[i]; w += weight[i]; } if (w <= 0) return; Read = sum / w; At = Time.unscaledTime;
        }
        public void Dispose() { hand?.Release(); if (tex != null) UnityEngine.Object.Destroy(tex); if (mat != null) UnityEngine.Object.Destroy(mat); if (copy != null) UnityEngine.Object.Destroy(copy); }
    }
}
#endif
