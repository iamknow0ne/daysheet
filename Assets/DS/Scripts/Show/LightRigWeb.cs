#if !DS_HDRP
using UnityEngine;
using UnityEngine.Rendering;

namespace DS
{
    // The browser's half of LightRig: the haze goes to the shaders through WebAir, and the beams are one mesh of cones whose numbers travel in four short lists.
    public partial class LightRig
    {
        const int Most = 40; static readonly Vector4[] bA = new Vector4[Most], bD = new Vector4[Most], bC = new Vector4[Most], bG = new Vector4[Most]; Mesh fan; float shown;
        void Air(bool on, float ev, Color fill, float dt) { shown = Mathf.MoveTowards(shown, on ? 1 : 0, dt * .8f); WebAir.show = shown; WebAir.ev = ev; WebAir.fill = fill; WebAir.smoke = smoke; }
        void OnDisable() { WebAir.show = 0; }

        void Draw(int n, float t)
        {
            if (fan == null) Fan(); n = Mathf.Min(n, Most); for (int i = 0; i < Most; i++) if (i < n) { bA[i] = beams[i].a; bD[i] = beams[i].d; bC[i] = beams[i].c; bG[i] = beams[i].g; } else bC[i] = bA[i] = Vector4.zero;
            mat.SetVectorArray("_BA", bA); mat.SetVectorArray("_BD", bD); mat.SetVectorArray("_BC", bC); mat.SetVectorArray("_BG", bG); mat.SetFloat("_Haze", .055f * smoke * haze); mat.SetFloat("_Clock", t); Graphics.DrawMesh(fan, Matrix4x4.identity, mat, 0, null, 0, null, false, false);
        }
        // All cones in one: uv.x says which lamp a corner belongs to.
        void Fan()
        {
            var v = cone.vertices; var f = cone.triangles; var vv = new Vector3[v.Length * Most]; var uu = new Vector2[vv.Length]; var ff = new int[f.Length * Most]; for (int k = 0; k < Most; k++) { for (int i = 0; i < v.Length; i++) { vv[k * v.Length + i] = v[i]; uu[k * v.Length + i] = new Vector2(k, 0); } for (int i = 0; i < f.Length; i++) ff[k * f.Length + i] = f[i] + k * v.Length; }
            fan = new Mesh { name = "beams", vertices = vv, uv = uu, triangles = ff, bounds = new Bounds(Vector3.zero, Vector3.one * 2000) }; fan.UploadMeshData(true);
        }
    }
}
#endif
