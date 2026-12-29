using System;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using UnityEditor.AssetImporters;
using UnityEngine;
using UnityEngine.Rendering;

namespace DS.Ed
{
    // Reads the meshes that Tools/Sites/grounds_kit.py writes (see write_gnd there) and packs them small: 32 bytes a point.
    [ScriptedImporter(2, "gnd")]
    public class GroundsImporter : ScriptedImporter
    {
        [Serializable] public class Sub { public string mat; public int start, count; }
        [Serializable] public class One { public string name; public int verts, idx; public bool big; public long at; public Sub[] subs; }
        [Serializable] public class Head { public One[] meshes; }
        [StructLayout(LayoutKind.Sequential)] struct Point { public Vector3 p; public sbyte nx, ny, nz, nw, tx, ty, tz, tw; public Color32 c; public Vector2 u; }
        static readonly VertexAttributeDescriptor[] Shape = { new VertexAttributeDescriptor(VertexAttribute.Position), new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.SNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.Tangent, VertexAttributeFormat.SNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.Color, VertexAttributeFormat.UNorm8, 4), new VertexAttributeDescriptor(VertexAttribute.TexCoord0, VertexAttributeFormat.Float32, 2) };

        public override void OnImportAsset(AssetImportContext ctx)
        {
            var b = File.ReadAllBytes(ctx.assetPath); int n = BitConverter.ToInt32(b, 4); string js = Encoding.UTF8.GetString(b, 8, n); var main = new TextAsset(js) { name = Path.GetFileNameWithoutExtension(ctx.assetPath) }; ctx.AddObjectToAsset("list", main); ctx.SetMainObject(main);
            foreach (var o in JsonUtility.FromJson<Head>(js).meshes) ctx.AddObjectToAsset(o.name, Read(b, 8 + n + (int)o.at, o));
        }
        static T[] Cut<T>(byte[] b, ref int at, int count, int size) where T : struct { var a = new T[count]; var h = GCHandle.Alloc(a, GCHandleType.Pinned); Marshal.Copy(b, at, h.AddrOfPinnedObject(), count * size); h.Free(); at += count * size; return a; }

        static Mesh Read(byte[] b, int at, One o)
        {
            var v = Cut<Vector3>(b, ref at, o.verts, 12); var n = Cut<int>(b, ref at, o.verts, 4); var u = Cut<Vector2>(b, ref at, o.verts, 8); var c = Cut<Color32>(b, ref at, o.verts, 4); var idx = new int[o.idx]; if (o.big) idx = Cut<int>(b, ref at, o.idx, 4); else { var s = Cut<ushort>(b, ref at, o.idx, 2); for (int i = 0; i < idx.Length; i++) idx[i] = s[i]; }
            // the tangents, worked out by Unity on a loose copy
            var nn = new Vector3[o.verts]; for (int i = 0; i < nn.Length; i++) nn[i] = new Vector3((sbyte)(n[i] & 255), (sbyte)(n[i] >> 8 & 255), (sbyte)(n[i] >> 16 & 255)).normalized; var q = new Mesh { indexFormat = IndexFormat.UInt32, vertices = v, normals = nn, uv = u, triangles = idx }; q.RecalculateTangents(); var t = q.tangents; DestroyImmediate(q);
            var p = new Point[o.verts]; sbyte S(float x) => (sbyte)Mathf.RoundToInt(Mathf.Clamp(x, -1, 1) * 127); for (int i = 0; i < p.Length; i++) p[i] = new Point { p = v[i], nx = S(nn[i].x), ny = S(nn[i].y), nz = S(nn[i].z), tx = S(t[i].x), ty = S(t[i].y), tz = S(t[i].z), tw = S(t[i].w), c = c[i], u = u[i] };
            var m = new Mesh { name = o.name, indexFormat = o.big ? IndexFormat.UInt32 : IndexFormat.UInt16 }; m.SetVertexBufferParams(o.verts, Shape); m.SetVertexBufferData(p, 0, 0, o.verts); m.subMeshCount = o.subs.Length; for (int s = 0; s < o.subs.Length; s++) m.SetTriangles(idx, o.subs[s].start, o.subs[s].count, s, false); m.RecalculateBounds(); return m;
        }
    }
}
