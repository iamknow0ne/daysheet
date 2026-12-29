using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.Rendering;

namespace DS.Cast
{
    // Turns a Look into meshes. The arithmetic can run on any thread (Cut); only Sew touches Unity objects.
    public static partial class Maker       // MakerWeb.cs: how the browser sews, with a tenth of the memory
    {
        public const int BasePoints = 19158; public static float refHead;
        static Kit kit; static Vector3[] points; static readonly Dictionary<string, int> slider = new Dictionary<string, int>(); static int[] tAt, tI, jAt, jI; static float[] tD, tK, jW; static readonly Dictionary<string, Part> parts = new Dictionary<string, Part>(); static readonly Dictionary<string, (int[] p, int[] i, float[] w, Vector3[] o)> eyes = new Dictionary<string, (int[], int[], float[], Vector3[])>(); static string[] tails;
        public static string[] Features, Asym;

        // expressions: name, and the MakeHuman units that make it
        public static readonly (string n, string[] u)[] Faces =
        {
            ("blinkL", new[] { "eye-left-closure" }), ("blinkR", new[] { "eye-right-closure" }), ("squint", new[] { "eye-left-slit", "eye-right-slit" }), ("wide", new[] { "eye-left-opened-up", "eye-right-opened-up" }), ("browIn", new[] { "eyebrows-left-inner-up", "eyebrows-right-inner-up" }), ("browUp", new[] { "eyebrows-left-up", "eyebrows-right-up" }), ("browDown", new[] { "eyebrows-left-down", "eyebrows-right-down" }),
            ("browOutL", new[] { "eyebrows-left-extern-up" }), ("browOutR", new[] { "eyebrows-right-extern-up" }), ("noseUp", new[] { "nose-left-elevation", "nose-right-elevation" }), ("flare", new[] { "nose-left-dilatation", "nose-right-dilatation" }), ("press", new[] { "mouth-compression" }), ("smile", new[] { "mouth-corner-puller" }), ("frown", new[] { "mouth-depression" }), ("grim", new[] { "mouth-depression-retraction" }),
            ("raise", new[] { "mouth-elevation" }), ("funnel", new[] { "mouth-eversion" }), ("open", new[] { "mouth-open" }), ("part", new[] { "mouth-parling" }), ("push", new[] { "mouth-protusion" }), ("pucker", new[] { "mouth-pursing" }), ("stretch", new[] { "mouth-retraction" }), ("snarl", new[] { "mouth-upward-retraction" }), ("neck", new[] { "neck-platysma" })
        };

        public static void Ready()
        {
            if (kit != null) return; kit = new Kit(Res.Load<TextAsset>("Cast/kit").bytes); points = kit.V("base"); tAt = kit.I("t/at"); tI = kit.I("t/i"); tD = kit.F("t/d"); tK = kit.F("t/k"); for (int i = 0; i < tD.Length; i += 3) tD[i] = -tD[i]; for (int i = 0; i < kit.sliders.Length; i++) slider[kit.sliders[i]] = i;
            jAt = kit.I("j/at"); jI = kit.I("j/i"); jW = kit.F("j/w"); foreach (var p in kit.parts) parts[p.name] = new Part(kit, p); foreach (var s in new[] { "L", "R" }) eyes[s] = (kit.I("eye/ptr" + s), kit.I("eye/idx" + s), kit.F("eye/w" + s), kit.V("eye/off" + s));
            tails = new[] { "head" }.Concat(new[] { "L", "R" }.SelectMany(s => new[] { "thumb3", "index3", "mid3", "ring3", "pinky3", "toe" }.Select(f => f + s))).ToArray();
            Features = kit.sliders.Where(s => s.EndsWith("+") || s.EndsWith("-")).Select(s => s.Substring(0, s.Length - 1)).Distinct().OrderBy(s => s, StringComparer.Ordinal).ToArray(); Asym = kit.sliders.Where(s => s.StartsWith("asym/")).ToArray();
            var mid = new Dictionary<string, float>(); foreach (var g in new[] { "male", "female" }) { mid["race/caucasian-" + g + "-young"] = .45f; mid["race/caucasian-" + g + "-old"] = .05f; mid["body/" + g + "-young-average-average"] = .45f; mid["body/" + g + "-old-average-average"] = .05f; } refHead = HeadSize(Blend(mid));
        }
        // hair is scaled by the size of the head: ear to ear, and crown to nose
        static int[] span; public static float HeadSize(Vector3[] b) { span = span ?? kit.I("span"); return (b[span[0]] - b[span[1]]).magnitude + (b[span[2]] - b[span[3]]).magnitude; }

        public static Vector3[] Blend(Dictionary<string, float> s, bool body = true)
        {
            var b = new Vector3[BasePoints]; if (body) Array.Copy(points, b, BasePoints);
            foreach (var kv in s) { if (!slider.TryGetValue(kv.Key, out int k)) continue; float q = tK[k] * kv.Value; for (int a = tAt[k], e = tAt[k + 1]; a < e; a++) { ref var v = ref b[tI[a]]; v.x += tD[a * 3] * q; v.y += tD[a * 3 + 1] * q; v.z += tD[a * 3 + 2] * q; } }
            return b;
        }
        public static void Joints(Vector3[] b, Vector3[] joint, Dictionary<string, Vector3> tail)
        { for (int r = 0; r < jAt.Length - 1; r++) { var p = Vector3.zero; for (int a = jAt[r]; a < jAt[r + 1]; a++) p += b[jI[a]] * jW[a]; if (r == 0) p.y += .045f; if (r < Rig.Count) joint[r] = p; else tail[tails[r - Rig.Count]] = p; } }
        public static Vector3 Eye(Vector3[] b, string s, out float radius)
        {
            var (p, i, w, o) = eyes[s]; Vector3 lo = Vector3.one * 9, hi = -lo; for (int r = 0; r < o.Length; r++) { var v = o[r]; for (int a = p[r]; a < p[r + 1]; a++) v += b[i[a]] * w[a]; lo = Vector3.Min(lo, v); hi = Vector3.Max(hi, v); } radius = (hi.x - lo.x) / 2; return new Vector3((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z - radius * 1.03f);
        }

        public static Part Find(string name)
        {
            Ready(); lock (parts) if (parts.TryGetValue(name, out var p)) return p; var t = Res.Load<TextAsset>("Cast/parts/" + name); if (!t) { Debug.LogWarning("cast: no part " + name); lock (parts) parts[name] = null; return null; }
            var k = new Kit(t.bytes); Part first = null; foreach (var i in k.parts) { var q = new Part(k, i); first = first ?? q; lock (parts) parts[i.name] = q; } Resources.UnloadAsset(t); lock (parts) return parts.TryGetValue(name, out var z) ? z : parts[name] = first;
        }

        // files can only be read on the main thread: fetch what Cut will ask for
        public static void Preload(Look l) { Ready(); Find(l.woman ? "brow_f" : "brow_m"); var b = Closet.Beard(l); if (b != null) Find(b); var h = Closet.Hair(l); if (h != null) Find(h); Closet.For(l); }

        // ---------- arithmetic ----------
        public class Buffers   // vertices of one renderer, grouped by material
        {
            public readonly List<Vector3> pos = new List<Vector3>(), nor = new List<Vector3>(); public readonly List<Vector4> tan = new List<Vector4>(), uv0 = new List<Vector4>(), uv1 = new List<Vector4>(), uv2 = new List<Vector4>(); public readonly List<Color32> col = new List<Color32>(); public readonly List<BoneWeight> bone = new List<BoneWeight>();
            public readonly List<string> mats = new List<string>(); public readonly List<List<int>[]> tri = new List<List<int>[]>(); public readonly List<(int at, int n)> own = new List<(int, int)>(); public Vector3[][] dv, dn;
            public List<int>[] For(string mat) { int i = mats.IndexOf(mat); if (i < 0) { i = mats.Count; mats.Add(mat); tri.Add(new[] { new List<int>(), new List<int>(), new List<int>(), new List<int>() }); } return tri[i]; }
        }
        public class Cloth { public Shape shape; public Buffers face = new Buffers(), body = new Buffers(), hair = new Buffers(); public bool hairRigid; }

        public static Cloth Cut(Look look)
        {
            var c = new Cloth { shape = new Shape(look) }; var s = c.shape; var wear = Closet.For(look); var hidden = new bool[BasePoints]; foreach (var (p, _) in wear) if (p?.hides != null) for (int i = 0; i < BasePoints; i++) hidden[i] |= p.hides[i];
            Put(c, parts["body"], "skin", hidden, Where.Split); Put(c, parts["teeth"], "teeth", null, Where.Face); Put(c, parts["tongue"], "tongue", null, Where.Face); Put(c, parts["lash"], "lash", null, Where.Face); Put(c, Find(look.woman ? "brow_f" : "brow_m"), "brow", null, Where.Face);
            var beard = Closet.Beard(look); if (beard != null) Put(c, Find(beard), "beard", null, Where.Face); var hair = Closet.Hair(look); if (hair != null) { var h = Find(hair); c.hairRigid = false;      /* bent with the face, or it comes a frame late when they walk */ float brim = c.shape.eyeL.y + .030f; Put(c, h, "hair", null, Where.Hair, null, Closet.Hat(look) ? brim : 9); }
            foreach (var (p, mat) in wear) if (p != null) Put(c, p, mat, null, Where.Body, Under(p, mat, wear)); int leg = 0; foreach (var (p, mat) in wear) if (p != null) { leg++; if (mat == "legs") break; } Tuck(c, wear.Any(w => w.Item1 != null && w.Item2 == "legs") ? leg : 0); return c;
        }
        // Skin under cloth and hair is drawn in a little. Seen from further off, with fewer triangles, or in the middle of a long step, it would come through: bald patches, holes in the trousers.
        static void Tuck(Cloth c, int leg)
        {
            var skull = c.shape.joint[Rig.Head] + Vector3.up * .09f; float ear = c.shape.eyeL.y - .05f; int split = c.body.own.Count > 0 ? c.body.own[0].n : 0;
            In(new Net(c.hair.pos, 0, c.hair.pos.Count, .035f), .0065f, .012f, true); In(new Net(c.body.pos, split, c.body.pos.Count - split, .045f), .011f, .024f, false);
            void In(Net net, float depth, float side, bool scalp)
            {
                if (net.n <= 0) return; foreach (var b in new[] { c.face, c.body })
                {
                    if (b.own.Count == 0 || scalp && b == c.body) continue; var (at, count) = b.own[0];
                    for (int i = at; i < at + count; i++) { var v = b.pos[i]; var m = b.nor[i]; if (scalp && (v.y < ear || Vector3.Dot(m, (v - skull).normalized) < .35f)) continue; if (net.Over(v, m, side)) b.pos[i] = v - m * depth; }
                }
            }
            if (leg > 0 && leg < c.body.own.Count)
            {   // inside trousers, round the hips, there is nobody to be seen
                float hip = c.shape.joint[Rig.Hips].y; var b = c.body; var (at, count) = b.own[0]; var under = new bool[count]; var net = new Net(b.pos, split, b.pos.Count - split, .045f); for (int i = 0; i < count; i++) { var v = b.pos[at + i]; under[i] = v.y < hip + .16f && v.y > hip - .30f && net.Near(v); }
                int skin = b.mats.IndexOf("skin"); if (skin >= 0) for (int l = 0; l < 4; l++) { var t = b.tri[skin][l]; int w = 0; bool U(int v) => v >= at && v < at + count && under[v - at]; for (int q = 0; q < t.Count; q += 3) { if (U(t[q]) && U(t[q + 1]) && U(t[q + 2])) continue; t[w] = t[q]; t[w + 1] = t[q + 1]; t[w + 2] = t[q + 2]; w += 3; } t.RemoveRange(w, t.Count - w); }
            }
        }
        // points in boxes, so that a neighbour is found without asking everybody
        class Net
        {
            public readonly int n; readonly List<Vector3> p; readonly int from; readonly float r; readonly int[] head = new int[8192], next;
            public Net(List<Vector3> points, int from, int n, float r) { p = points; this.from = from; this.n = n; this.r = r; next = new int[Mathf.Max(0, n)]; for (int i = 0; i < 8192; i++) head[i] = -1; for (int i = 0; i < n; i++) { var v = p[from + i]; int k = Cell(G(v.x), G(v.y), G(v.z)); next[i] = head[k]; head[k] = i; } }
            int G(float v) => Mathf.FloorToInt(v / r); static int Cell(int x, int y, int z) => (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 8191;
            public bool Near(Vector3 v) { int a = G(v.x), b = G(v.y), c = G(v.z); for (int x = -1; x < 2; x++) for (int y = -1; y < 2; y++) for (int z = -1; z < 2; z++) for (int k = head[Cell(a + x, b + y, c + z)]; k >= 0; k = next[k]) if ((p[from + k] - v).sqrMagnitude < r * r) return true; return false; }
            // is there something above this skin, looking along its normal?
            public bool Over(Vector3 v, Vector3 m, float side) { int a = G(v.x), b = G(v.y), c = G(v.z); for (int x = -1; x < 2; x++) for (int y = -1; y < 2; y++) for (int z = -1; z < 2; z++) for (int k = head[Cell(a + x, b + y, c + z)]; k >= 0; k = next[k]) { var d = p[from + k] - v; float h = Vector3.Dot(d, m); if (h > -.008f && h < r && (d - m * h).sqrMagnitude < side * side) return true; } return false; }
        }
        // what another garment covers is left out, or it would poke through: trousers under a hanging hem, a shirt under a hoodie
        static Func<Vector3, bool> Under(Part p, string mat, List<(Part, string)> wear)
        {
            if (mat == "legs") { float hem = 9; foreach (var (q, m) in wear) if (m == "top" && q?.rest != null) foreach (var v in q.rest) hem = Mathf.Min(hem, v.y); return r => r.y > hem + .040f; }
            if (mat == "under") return r => r.y < .50f || Mathf.Abs(r.x) > .085f || r.z < .035f; if (mat == "top") foreach (var (_, m) in wear) if (m == "apron") return r => r.z > .04f && Mathf.Abs(r.x) < .095f && r.y < .43f; return null;
        }
        enum Where { Face, Body, Hair, Split }
        static bool Rigid(Part p) { for (int i = 0; i < p.rows; i += 7) for (int k = 0; k < 4; k++) if (p.bi[i * 4 + k] != Rig.Head && p.bw[i * 4 + k] > .12f) return false; return true; }

        static void Put(Cloth c, Part p, string mat, bool[] hidden, Where where, Func<Vector3, bool> under = null, float brim = 9)
        {
            if (p == null) return; var s = c.shape; var P = p.Fit(s.B, p.loose || p.face ? s.headScale : s.bodyScale); var N = p.loose ? p.n : Normals(P, p); bool[] gone = null; if (hidden != null) { gone = new bool[p.rows]; for (int i = 0; i < p.rows; i++) gone[i] = p.Hidden(i, hidden); }
            bool Head(int v) => p.rest[v].y > .54f && (p.uv[v].x > .632f && p.uv[v].y > .135f && p.uv[v].y < .829f || p.rest[v].y > .59f && Mathf.Abs(p.rest[v].x) < .12f); /* the lining of the eyes and mouth is painted elsewhere, but it is head */ int n = p.verts; if (where == Where.Split) { One(c.face, Head); One(c.body, Head, true); /* what is not wholly head is body: nothing may fall between the two */ } else One(where == Where.Face ? c.face : where == Where.Hair ? c.hair : c.body, null); if (where == Where.Face || where == Where.Split) Moves(c, p, P, N);

            bool Fringe(Vector3 v) => v.z > s.eyeL.z - .035f && Mathf.Abs(v.x) < .058f;      // a hat holds the fringe back
            void One(Buffers b, Func<int, bool> only, bool rest = false)
            {
                var map = new int[n]; for (int i = 0; i < n; i++) map[i] = -1; var tri = b.For(mat); int start = b.pos.Count;
                for (int l = 0; l < 4; l++) { var t = p.tri[l]; for (int q = 0; q < t.Length; q += 3) { int x = t[q], y = t[q + 1], z = t[q + 2]; if (only != null && (only(x) && only(y) && only(z)) == rest) continue; if (gone != null) { int g = (gone[p.vi[x]] ? 1 : 0) + (gone[p.vi[y]] ? 1 : 0) + (gone[p.vi[z]] ? 1 : 0); if (g == 3) continue; } if (brim < 9 && (P[x].y > brim && P[y].y > brim && P[z].y > brim || Fringe(P[x]) || Fringe(P[y]) || Fringe(P[z]))) continue; if (under != null && under(p.rest[x]) && under(p.rest[y]) && under(p.rest[z])) continue; tri[l].Add(V(x)); tri[l].Add(V(y)); tri[l].Add(V(z)); } }
                int V(int v)
                {
                    if (map[v] >= 0) return map[v]; int r = p.vi != null ? p.vi[v] : v, at = b.pos.Count; map[v] = at; b.pos.Add(P[r]); b.nor.Add(N[r]); b.tan.Add(p.t != null ? new Vector4(p.t[r].x, p.t[r].y, p.t[r].z, 1) : Vector4.zero); var u = p.uv[v]; b.uv0.Add(new Vector4(u.x, u.y, v, r)); var q = p.rest != null ? p.rest[v] : P[r]; b.uv1.Add(new Vector4(q.x, q.y, q.z, p.ao != null ? p.ao[v] : 1));
                    b.uv2.Add(p.slot != null ? new Vector4(p.slot[v * 4], p.slot[v * 4 + 1], p.slot[v * 4 + 2], p.slot[v * 4 + 3]) : Vector4.zero); b.col.Add(p.col != null ? p.col[v] : new Color32(0, 0, 0, 255)); int k = r * 4; b.bone.Add(new BoneWeight { boneIndex0 = p.bi[k], boneIndex1 = p.bi[k + 1], boneIndex2 = p.bi[k + 2], boneIndex3 = p.bi[k + 3], weight0 = p.bw[k], weight1 = p.bw[k + 1], weight2 = p.bw[k + 2], weight3 = p.bw[k + 3] }); return at;
                }
                b.own.Add((start, b.pos.Count - start));
            }
        }
        static Vector3[] Normals(Vector3[] P, Part p)
        {
            var N = new Vector3[P.Length]; var t = p.tri[0]; var vi = p.vi;
            for (int i = 0; i < t.Length; i += 3) { int a = vi[t[i]], b = vi[t[i + 1]], c = vi[t[i + 2]]; var n = Vector3.Cross(P[b] - P[a], P[c] - P[a]); N[a] += n; N[b] += n; N[c] += n; }
            for (int i = 0; i < N.Length; i++) N[i] = N[i].normalized; return N;
        }

        static readonly Vector3[][] move = new Vector3[Faces.Length][]; static Vector3[] Move(int f) { lock (move) return move[f] ?? (move[f] = Blend(Faces[f].u.ToDictionary(u => "x/" + u, u => 1f), false)); }
        // how this part moves with each expression
        static void Moves(Cloth c, Part p, Vector3[] P, Vector3[] N)
        {
#if !DS_HDRP
            MovesLean(c, p, P, N); return;
#pragma warning disable 162
#endif
            var b = c.face; if (b.dv == null) { b.dv = new Vector3[Faces.Length][]; b.dn = new Vector3[Faces.Length][]; } var (at, n) = b.own[b.own.Count - 1]; if (n == 0) return; float s = c.shape.bodyScale;
            for (int f = 0; f < Faces.Length; f++)
            {
                var d = Move(f); var m = new Vector3[p.rows]; var hit = new bool[p.rows]; bool any = false;
                for (int i = 0; i < p.rows; i++) { int a = p.ptr != null ? p.ptr[i] : i * 4, e = p.ptr != null ? p.ptr[i + 1] : a + 4; Vector3 v = default; for (; a < e; a++) v += d[p.idx[a]] * p.w[a]; if (v.sqrMagnitude > 1e-11f) { m[i] = v * s; hit[i] = any = true; } }
                if (b.dv[f] == null) { b.dv[f] = new Vector3[0]; b.dn[f] = new Vector3[0]; } Array.Resize(ref b.dv[f], b.pos.Count); Array.Resize(ref b.dn[f], b.pos.Count); if (!any) continue; Vector3[] M = null; if (!p.loose) { var Q = new Vector3[p.rows]; for (int i = 0; i < p.rows; i++) Q[i] = P[i] + m[i]; M = Normals(Q, p); }
                for (int v = at; v < at + n; v++) { int r = (int)b.uv0[v].w; b.dv[f][v] = m[r]; if (M != null) b.dn[f][v] = M[r] - N[r]; }
            }
        }

        // ---------- Unity objects ----------
        public static Mesh Sew(Buffers b, Shape s, string name, bool rigid)
        {
            if (b.pos.Count == 0) return null;
#if !DS_HDRP
            return SewLean(b, s, name, rigid);
#pragma warning disable 162
#endif
             var m = new Mesh { name = name, indexFormat = IndexFormat.UInt32, hideFlags = HideFlags.DontSave }; var bp = Enumerable.Range(0, Rig.Count).Select(i => Matrix4x4.TRS(s.joint[i], s.bind[i], Vector3.one).inverse).ToArray();
            if (rigid) { var k = bp[Rig.Head]; for (int i = 0; i < b.pos.Count; i++) { b.pos[i] = k.MultiplyPoint3x4(b.pos[i]); b.nor[i] = k.MultiplyVector(b.nor[i]); Vector4 t = k.MultiplyVector(b.tan[i]); t.w = 1; b.tan[i] = t; } }
            m.SetVertices(b.pos); m.SetNormals(b.nor); m.SetUVs(0, b.uv0); m.SetUVs(1, b.uv1); m.SetUVs(2, b.uv2); m.SetColors(b.col); if (!rigid) { m.boneWeights = b.bone.ToArray(); m.bindposes = bp; } m.subMeshCount = b.mats.Count; var lod = new List<MeshLodRange[]>();
            for (int i = 0; i < b.mats.Count; i++) { var all = new List<int>(); var r = new MeshLodRange[4]; for (int l = 0; l < 4; l++) { r[l] = new MeshLodRange((uint)all.Count, (uint)b.tri[i][l].Count); all.AddRange(b.tri[i][l]); } lod.Add(r); m.SetTriangles(all, i, false); }
            m.RecalculateBounds(); m.RecalculateTangents(); var tn = m.tangents; bool own = false; for (int i = 0; i < tn.Length; i++) if (b.tan[i].w != 0) { tn[i] = b.tan[i]; own = true; } if (own) m.tangents = tn;
            m.lodCount = 4; for (int i = 0; i < lod.Count; i++) m.SetLods(lod[i], i); m.lodSelectionCurve = new Mesh.LodSelectionCurve(1.6f, 0);
            if (b.dv != null) for (int f = 0; f < Faces.Length; f++) if (b.dv[f] != null) { Array.Resize(ref b.dv[f], b.pos.Count); Array.Resize(ref b.dn[f], b.pos.Count); m.AddBlendShapeFrame(Faces[f].n, 100, b.dv[f], b.dn[f], null); }
            m.UploadMeshData(false); return m;
        }
    }
}
