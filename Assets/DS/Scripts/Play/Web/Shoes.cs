#if !DS_HDRP
using UnityEngine;

namespace DS
{
    // The soft dark under everybody who stands near you, indoors as well, where the browser casts no shadows.
    public class Shoes : MonoBehaviour
    {
        const int Most = 40; static readonly Matrix4x4[] at = new Matrix4x4[Most]; Mesh quad; Material mat; Transform eye;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)] static void Go() { var g = new GameObject("Shoes"); DontDestroyOnLoad(g); g.AddComponent<Shoes>(); }
        void LateUpdate()
        {
            if (Tour.world == null || Lives.It == null) return; if (quad == null) { quad = new Mesh { name = "shoes", vertices = new[] { new Vector3(-.5f, 0, -.5f), new Vector3(-.5f, 0, .5f), new Vector3(.5f, 0, .5f), new Vector3(.5f, 0, -.5f) }, uv = new[] { Vector2.zero, Vector2.up, Vector2.one, Vector2.right }, triangles = new[] { 0, 1, 2, 0, 2, 3 } }; var s = Shader.Find("DS/Blob"); if (s == null) { enabled = false; return; } mat = new Material(s) { enableInstancing = true }; }
            if (eye == null) { if (Camera.main == null) return; eye = Camera.main.transform; } int n = 0; foreach (var a in Lives.It.bodies.Values) { if (n >= Most) break; if (a == null || !a.isActiveAndEnabled) continue; var p = a.transform.position; if ((p - eye.position).sqrMagnitude > 18 * 18 || a.who.pose == "lie") continue; bool sat = a.who.pose == "sit" && !a.Walking; at[n++] = Matrix4x4.TRS(p + a.transform.forward * (sat ? .3f : .03f) + Vector3.up * .014f, a.transform.rotation, sat ? new Vector3(.7f, 1, .8f) : new Vector3(.68f, 1, .56f)); }
            if (n > 0) Graphics.DrawMeshInstanced(quad, 0, mat, at, n, null, UnityEngine.Rendering.ShadowCastingMode.Off, false);
        }
    }
}
#endif
