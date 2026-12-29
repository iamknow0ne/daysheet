#if !DS_HDRP
using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;
using UnityEngine;
using UnityEngine.Rendering;

namespace DS.Cast
{
    // The browser gives a page two gigabytes for everything and never takes any back. So: the same arithmetic in arrays that are used again for the next person, corners packed small, and nothing kept once the graphics chip has it.
    public static partial class Maker
    {
        static Vector3[] sQ, sM, sN; static bool[] sHit; static readonly Vector3[][] sDv = new Vector3[Faces.Length][], sDn = new Vector3[Faces.Length][]; static T[] Room<T>(ref T[] a, int n) { if (a == null || a.Length < n) a = new T[n + n / 4]; return a; }
        const float Still = 7e-5f;                                               // metres: a corner that moves less than this does not move

        static void MovesLean(Cloth c, Part p, Vector3[] P, Vector3[] N)
        {
            var b = c.face; if (b.dv == null) { b.dv = sDv; b.dn = sDn; for (int f = 0; f < Faces.Length; f++) { if (sDv[f] != null) { Array.Clear(sDv[f], 0, sDv[f].Length); Array.Clear(sDn[f], 0, sDn[f].Length); } } } var (at, n) = b.own[b.own.Count - 1]; if (n == 0) return; float s = c.shape.bodyScale; var m = Room(ref sM, p.rows); var hit = Room(ref sHit, p.rows); var Q = Room(ref sQ, p.rows); var t = p.tri[0]; var vi = p.vi;
            for (int f = 0; f < Faces.Length; f++)
            {
                if (sDv[f] == null || sDv[f].Length < at + n) { Array.Resize(ref sDv[f], (at + n) * 5 / 4); Array.Resize(ref sDn[f], (at + n) * 5 / 4); } var d = Move(f); bool any = false;
                for (int i = 0; i < p.rows; i++) { int a = p.ptr != null ? p.ptr[i] : i * 4, e = p.ptr != null ? p.ptr[i + 1] : a + 4; float x = 0, y = 0, z = 0; for (; a < e; a++) { var q = d[p.idx[a]]; float w = p.w[a]; x += q.x * w; y += q.y * w; z += q.z * w; } x *= s; y *= s; z *= s; bool on = x * x + y * y + z * z > Still * Still; hit[i] = on; m[i] = on ? new Vector3(x, y, z) : default; any |= on; }
                if (!any) continue; Vector3[] M = null; if (!p.loose && vi != null)
                {   // only the triangles that move can change the way a corner faces
                    M = Room(ref sN, p.rows); Array.Clear(M, 0, M.Length); for (int i = 0; i < p.rows; i++) Q[i] = P[i] + m[i]; for (int i = 0; i < t.Length; i += 3) { int a = vi[t[i]], q = vi[t[i + 1]], r = vi[t[i + 2]]; var k = Vector3.Cross(Q[q] - Q[a], Q[r] - Q[a]); M[a] += k; M[q] += k; M[r] += k; }
                }
                for (int v = at; v < at + n; v++) { int r = (int)b.uv0[v].w; if (!hit[r]) continue; sDv[f][v] = m[r]; if (M != null) sDn[f][v] = M[r].normalized - N[r]; }
            }
        }

        [StructLayout(LayoutKind.Sequential)] struct Where_ { public Vector3 p, n; public Vector4 t; }
        [StructLayout(LayoutKind.Sequential)] struct What { public Color32 c; public ushort u, v, x, y, z, o, a, b, d, e; }
        [StructLayout(LayoutKind.Sequential)] struct Tied { public ushort w0, w1, w2, w3, b0, b1, b2, b3; }
        static readonly VertexAttributeDescriptor[] Soft = { new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3, 0), new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float32, 3, 0), new VertexAttributeDescriptor(VertexAttribute.Tangent, VertexAttributeFormat.Float32, 4, 0), new VertexAttributeDescriptor(VertexAttribute.Color, VertexAttributeFormat.UNorm8, 4, 1), new VertexAttributeDescriptor(VertexAttribute.TexCoord0, VertexAttributeFormat.Float16, 2, 1), new VertexAttributeDescriptor(VertexAttribute.TexCoord1, VertexAttributeFormat.Float16, 4, 1), new VertexAttributeDescriptor(VertexAttribute.TexCoord2, VertexAttributeFormat.Float16, 4, 1), new VertexAttributeDescriptor(VertexAttribute.BlendWeight, VertexAttributeFormat.UNorm16, 4, 2), new VertexAttributeDescriptor(VertexAttribute.BlendIndices, VertexAttributeFormat.UInt16, 4, 2) };
        static readonly VertexAttributeDescriptor[] Hard = { Soft[0], Soft[1], Soft[2], Soft[3], Soft[4], Soft[5], Soft[6] };
        static Where_[] sA; static What[] sB; static Tied[] sC; static Vector3[] sT, sU; static ushort[] sI; static int[] sJ;
        static ushort H(float x) => Mathf.FloatToHalf(x);

        static Mesh SewLean(Buffers b, Shape s, string name, bool rigid)
        {
            int n = b.pos.Count; var bp = new Matrix4x4[Rig.Count]; for (int i = 0; i < bp.Length; i++) bp[i] = Matrix4x4.TRS(s.joint[i], s.bind[i], Vector3.one).inverse; var k = bp[Rig.Head]; var A = Room(ref sA, n); var B = Room(ref sB, n); var C = rigid ? null : Room(ref sC, n); var T = Room(ref sT, n); var U = Room(ref sU, n); Array.Clear(T, 0, n); Array.Clear(U, 0, n);
            // which way the pictures run over the surface, from the finest triangles
            for (int q = 0; q < b.tri.Count; q++) { var l = b.tri[q][0]; for (int i = 0; i < l.Count; i += 3) { int x = l[i], y = l[i + 1], z = l[i + 2]; if (b.tan[x].w != 0) continue; Vector3 e = b.pos[y] - b.pos[x], f = b.pos[z] - b.pos[x]; Vector4 ux = b.uv0[x], uy = b.uv0[y], uz = b.uv0[z]; float a1 = uy.x - ux.x, a2 = uz.x - ux.x, b1 = uy.y - ux.y, b2 = uz.y - ux.y, det = a1 * b2 - a2 * b1; if (Mathf.Abs(det) < 1e-14f) continue; det = 1 / det; var tx = (e * b2 - f * b1) * det; var ty = (f * a1 - e * a2) * det; float area = Vector3.Cross(e, f).magnitude; tx = tx.normalized * area; ty = ty.normalized * area; T[x] += tx; T[y] += tx; T[z] += tx; U[x] += ty; U[y] += ty; U[z] += ty; } }
            for (int i = 0; i < n; i++)
            {
                Vector3 p = b.pos[i], nn = b.nor[i]; Vector4 t = b.tan[i]; if (t.w == 0) { var v = Vector3.ProjectOnPlane(T[i], nn); v = v.sqrMagnitude > 1e-16f ? v.normalized : Vector3.Cross(nn, Mathf.Abs(nn.y) > .9f ? Vector3.right : Vector3.up).normalized; t = v; t.w = Vector3.Dot(Vector3.Cross(nn, v), U[i]) < 0 ? -1 : 1; } if (rigid) { p = k.MultiplyPoint3x4(p); nn = k.MultiplyVector(nn); float w = t.w; t = k.MultiplyVector(t); t.w = w; } A[i] = new Where_ { p = p, n = nn, t = t };
                Vector4 u = b.uv0[i], g = b.uv1[i], h = b.uv2[i]; B[i] = new What { c = b.col[i], u = H(u.x), v = H(u.y), x = H(g.x), y = H(g.y), z = H(g.z), o = H(g.w), a = H(h.x), b = H(h.y), d = H(h.z), e = H(h.w) }; if (rigid) continue;
                var q = b.bone[i]; float sum = q.weight0 + q.weight1 + q.weight2 + q.weight3; sum = sum > 1e-5f ? 65535 / sum : 0; ushort w1 = (ushort)(q.weight1 * sum), w2 = (ushort)(q.weight2 * sum), w3 = (ushort)(q.weight3 * sum); C[i] = new Tied { w0 = (ushort)(65535 - w1 - w2 - w3), w1 = w1, w2 = w2, w3 = w3, b0 = (ushort)q.boneIndex0, b1 = (ushort)q.boneIndex1, b2 = (ushort)q.boneIndex2, b3 = (ushort)q.boneIndex3 };
            }
            var m = new Mesh { name = name, hideFlags = HideFlags.DontSave }; m.SetVertexBufferParams(n, rigid ? Hard : Soft); m.SetVertexBufferData(A, 0, 0, n, 0); m.SetVertexBufferData(B, 0, 0, n, 1); if (!rigid) { m.SetVertexBufferData(C, 0, 0, n, 2); m.bindposes = bp; }
            int all = 0; for (int i = 0; i < b.tri.Count; i++) for (int l = 0; l < 4; l++) all += b.tri[i][l].Count; bool big = n > 65535; m.SetIndexBufferParams(all, big ? IndexFormat.UInt32 : IndexFormat.UInt16); var I = big ? null : Room(ref sI, all); var J = big ? Room(ref sJ, all) : null; int at = 0; var lod = new MeshLodRange[b.mats.Count][]; var sub = new SubMeshDescriptor[b.mats.Count]; var box = new Bounds(A[0].p, Vector3.zero); for (int i = 1; i < n; i += 3) box.Encapsulate(A[i].p); box.Expand(.1f);
            for (int i = 0; i < b.mats.Count; i++) { int first = at; lod[i] = new MeshLodRange[4]; for (int l = 0; l < 4; l++) { var q = b.tri[i][l]; lod[i][l] = new MeshLodRange((uint)(at - first), (uint)q.Count); for (int v = 0; v < q.Count; v++) if (big) J[at++] = q[v]; else I[at++] = (ushort)q[v]; } sub[i] = new SubMeshDescriptor(first, at - first) { bounds = box, vertexCount = n }; }
            const MeshUpdateFlags quiet = MeshUpdateFlags.DontRecalculateBounds | MeshUpdateFlags.DontValidateIndices; if (big) m.SetIndexBufferData(J, 0, 0, all, quiet); else m.SetIndexBufferData(I, 0, 0, all, quiet); m.subMeshCount = sub.Length; for (int i = 0; i < sub.Length; i++) m.SetSubMesh(i, sub[i], quiet); m.bounds = box; m.lodCount = 4; for (int i = 0; i < lod.Length; i++) m.SetLods(lod[i], i); m.lodSelectionCurve = new Mesh.LodSelectionCurve(1.6f, 0);
            if (b.dv != null) { var dv = new Vector3[n]; var dn = new Vector3[n]; for (int f = 0; f < Faces.Length; f++) { Array.Clear(dv, 0, n); Array.Clear(dn, 0, n); if (sDv[f] != null) { int c = Mathf.Min(n, sDv[f].Length); Array.Copy(sDv[f], dv, c); Array.Copy(sDn[f], dn, c); } m.AddBlendShapeFrame(Faces[f].n, 100, dv, dn, null); } }
            m.UploadMeshData(true); return m;
        }
    }
}
#endif
