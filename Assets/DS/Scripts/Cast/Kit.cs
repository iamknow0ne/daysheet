using System;
using System.Collections.Generic;
using System.Text;
using UnityEngine;

namespace DS.Cast
{
    // Reads the files Tools/Cast/kit.py writes: a little JSON, then named arrays. x is mirrored on the way in (MakeHuman looks down the other side).
    public class Kit
    {
        [Serializable] public class PartInfo { public string name, tex; public int kind, rows, verts; public int[] lods; public bool face, loose; public float gender; public int slot; public string[] slots; public float height; public string mats; }
        [Serializable] class Meta { public List<PartInfo> parts; public string[] sliders, bones, tails; public int[] parents; }
        readonly byte[] b; readonly Dictionary<string, (int type, int at, int n, int w)> dir = new Dictionary<string, (int, int, int, int)>(); public readonly List<PartInfo> parts; public readonly string[] sliders;
        static readonly int[] Size = { 4, 4, 2, 2, 1, 2, 1 };

        public Kit(byte[] bytes)
        {
            b = bytes; int m = BitConverter.ToInt32(b, 4), k = BitConverter.ToInt32(b, 8), at = 12 + m; var j = JsonUtility.FromJson<Meta>(Encoding.UTF8.GetString(b, 12, m)); parts = j.parts; sliders = j.sliders;
            for (int i = 0; i < k; i++) { int l = BitConverter.ToInt32(b, at), t = BitConverter.ToInt32(b, at + 4); string n = Encoding.ASCII.GetString(b, at + 8, l); at += 8 + l; int c = BitConverter.ToInt32(b, at), w = BitConverter.ToInt32(b, at + 4); at += 8; dir[n] = (t, at, c, w); at += c * Size[t]; }
        }
        public bool Has(string n) => dir.ContainsKey(n);

        public int[] I(string n)
        {
            if (!dir.TryGetValue(n, out var d)) return null; var r = new int[d.n];
            if (d.type == 1) Buffer.BlockCopy(b, d.at, r, 0, d.n * 4); else if (d.type == 2) for (int i = 0; i < d.n; i++) r[i] = b[d.at + i * 2] | b[d.at + i * 2 + 1] << 8; else for (int i = 0; i < d.n; i++) r[i] = b[d.at + i];
            return r;
        }
        // bytes come back as 0..1 (or -1..1), half floats as floats
        public float[] F(string n)
        {
            if (!dir.TryGetValue(n, out var d)) return null; var r = new float[d.n];
            switch (d.type)
            {
                case 0: Buffer.BlockCopy(b, d.at, r, 0, d.n * 4); break;
                case 3: for (int i = 0; i < d.n; i++) r[i] = BitConverter.ToInt16(b, d.at + i * 2); break;
                case 4: for (int i = 0; i < d.n; i++) r[i] = b[d.at + i] / 255f; break;
                case 5: for (int i = 0; i < d.n; i++) r[i] = Mathf.HalfToFloat((ushort)(b[d.at + i * 2] | b[d.at + i * 2 + 1] << 8)); break;
                case 6: for (int i = 0; i < d.n; i++) r[i] = (sbyte)b[d.at + i] / 127f; break;
            }
            return r;
        }
        public Vector3[] V(string n, bool mirror = true) { var f = F(n); if (f == null) return null; var r = new Vector3[f.Length / 3]; float s = mirror ? -1 : 1; for (int i = 0; i < r.Length; i++) r[i] = new Vector3(f[i * 3] * s, f[i * 3 + 1], f[i * 3 + 2]); return r; }
        public Vector2[] V2(string n) { var f = F(n); if (f == null) return null; var r = new Vector2[f.Length / 2]; for (int i = 0; i < r.Length; i++) r[i] = new Vector2(f[i * 2], f[i * 2 + 1]); return r; }
    }

    public enum Kind { Skin, Cloth, Hair, Lash, Mouth, Solid }

    // One piece that can be put on any body: ties (which body points, how much), an offset, uvs, triangles for four distances.
    public class Part
    {
        public readonly string name; public readonly Kind kind; public readonly bool face, loose; public readonly int rows, verts; public readonly Kit.PartInfo info;
        public readonly int[] ptr, idx, vi, bi; public readonly float[] w, bw, ao, slot; public readonly Vector3[] off, rest, n, t; public readonly Vector2[] uv; public readonly Color32[] col; public readonly int[][] tri = new int[4][]; public readonly bool[] hides;

        public Part(Kit k, Kit.PartInfo i)
        {
            info = i; name = i.name; kind = (Kind)i.kind; face = i.face; loose = i.loose; rows = i.rows; verts = i.verts; string p = "p/" + name + "/"; ptr = k.I(p + "ptr"); idx = k.I(p + "idx"); w = k.F(p + "w"); off = k.V(p + "off"); vi = k.I(p + "vi"); uv = k.V2(p + "uv"); bi = k.I(p + "bi"); bw = k.F(p + "bw"); rest = k.V(p + "rest"); ao = k.F(p + "ao"); n = k.V(p + "n"); t = k.V(p + "t"); slot = k.F(p + "slot");
            var c = k.F(p + "col"); if (c != null) { col = new Color32[c.Length / 4]; for (int q = 0; q < col.Length; q++) col[q] = new Color(c[q * 4], c[q * 4 + 1], c[q * 4 + 2], c[q * 4 + 3]); }
            for (int l = 0; l < 4; l++) { var s = k.I(p + "tri" + l) ?? new int[0]; for (int q = 0; q < s.Length; q += 3) { int x = s[q + 1]; s[q + 1] = s[q + 2]; s[q + 2] = x; } tri[l] = s; }
            if (kind == Kind.Cloth || kind == Kind.Solid) for (int l = 1; l < 4; l++) if (tri[l].Length < 3 * 1500) tri[l] = tri[l - 1];      // light garments are never simplified: trousers would shrink to sticks
            var h = k.I(p + "hide"); if (h != null) { hides = new bool[Maker.BasePoints]; foreach (int v in h) hides[v] = true; }
        }

        // the part on this body, one position per tie row
        public Vector3[] Fit(Vector3[] B, float scale)
        {
            var r = new Vector3[rows];
            for (int i = 0; i < rows; i++)
            {
                float x = 0, y = 0, z = 0; int a = ptr != null ? ptr[i] : i * 4, e = ptr != null ? ptr[i + 1] : a + 4;
                for (; a < e; a++) { float q = w[a]; if (q == 0) continue; var v = B[idx[a]]; x += v.x * q; y += v.y * q; z += v.z * q; }
                if (off != null) { var o = off[i]; x += o.x * scale; y += o.y * scale; z += o.z * scale; } r[i] = new Vector3(x, y, z);
            }
            return r;
        }
        public bool Hidden(int row, bool[] h) { int a = ptr != null ? ptr[row] : row * 4, e = ptr != null ? ptr[row + 1] : a + 4; for (; a < e; a++) if (!h[idx[a]]) return false; return e > 0; }
    }
}
