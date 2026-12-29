#if !DS_HDRP
using UnityEngine;

namespace DS
{
    // Light that hangs in the air of a place, baked on a grid: for people and small things. Four sources (sky, lamps, work light, house light), each with the direction it comes from.
    [PreferBinarySerialization]
    public class WebVolume : ScriptableObject
    {
        public Vector3 min, size; public int nx, ny, nz; public byte[] data;    // halves: for each point 4 x (all round), 4 x (x), 4 x (y), 4 x (z)
        Texture3D[] tex; public Texture3D[] Tex { get { if (tex == null || tex[0] == null) Make(); return tex; } }

        void Make()
        {
            tex = new Texture3D[4]; int n = nx * ny * nz, part = n * 8; var one = new byte[part]; for (int t = 0; t < 4; t++) { tex[t] = new Texture3D(nx, ny, nz, TextureFormat.RGBAHalf, false) { wrapMode = TextureWrapMode.Clamp, filterMode = FilterMode.Bilinear, name = name + t, hideFlags = HideFlags.DontSave }; System.Buffer.BlockCopy(data, t * part, one, 0, part); tex[t].SetPixelData(one, 0); tex[t].Apply(false, true); }
        }
        public bool Has(Vector3 p) { p -= min; return p.x > 0 && p.y > 0 && p.z > 0 && p.x < size.x && p.y < size.y && p.z < size.z; }
        // The nearest grid point is good enough for the eye. part 0: all round, 1..3: along x, y, z.
        public Vector4 At(Vector3 p, int part)
        {
            var q = p - min; int x = Mathf.Clamp((int)(q.x / size.x * nx), 0, nx - 1), y = Mathf.Clamp((int)(q.y / size.y * ny), 0, ny - 1), z = Mathf.Clamp((int)(q.z / size.z * nz), 0, nz - 1), i = (part * nx * ny * nz + x + nx * (y + ny * z)) * 8;
            float H(int k) => Mathf.HalfToFloat((ushort)(data[i + k * 2] | data[i + k * 2 + 1] << 8)); return new Vector4(H(0), H(1), H(2), H(3));
        }
    }
}
#endif
