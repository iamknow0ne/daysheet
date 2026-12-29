using System;
using System.Collections.Generic;
using Unity.Burst;
using Unity.Collections;
using Unity.Jobs;
using Unity.Mathematics;
using UnityEngine;

namespace DS.WebEd
{
    // Light for the browser: follows rays through a place and writes down, for every corner of every mesh, how much arrives from each of four sources: sky, lamps, work light, house light.
    // Direct light first, then three rounds in which every corner looks around and collects what the others give back.
    public struct Lamp { public float3 at, dir, ax, ay; public float power, reach, cosOut, cosIn, w, h; public int kind, source; }     // kind 0 point, 1 spot, 2 rectangle, 3 tube. power: candela, or nits for the last two

    public class Room : IDisposable
    {
        public readonly List<float3> pos = new List<float3>(), nor = new List<float3>(); public readonly List<int> tri = new List<int>(); public readonly List<float> alb = new List<float>(); public readonly List<byte> thin = new List<byte>(); public readonly List<Lamp> lamps = new List<Lamp>();
        public NativeArray<float4> light; NativeArray<float3> P, N; NativeArray<int> T; NativeArray<float> A; NativeArray<byte> H; NativeArray<Node> nodes; NativeArray<Tri> tris; NativeArray<Lamp> L; public float skyScale = 1;
        // Adds a mesh in world space; returns where its corners begin.
        public int Add(IList<Vector3> v, IList<Vector3> n, IList<int> t, float albedo, bool leafy) { int s = pos.Count; for (int i = 0; i < v.Count; i++) { pos.Add(v[i]); nor.Add(n[i]); } for (int i = 0; i < t.Count; i++) tri.Add(t[i] + s); for (int i = 0; i < t.Count; i += 3) { alb.Add(albedo); thin.Add((byte)(leafy ? 1 : 0)); } return s; }

        public void Build()
        {
            P = new NativeArray<float3>(pos.ToArray(), Allocator.Persistent); N = new NativeArray<float3>(nor.ToArray(), Allocator.Persistent); T = new NativeArray<int>(tri.ToArray(), Allocator.Persistent); A = new NativeArray<float>(alb.ToArray(), Allocator.Persistent); H = new NativeArray<byte>(thin.ToArray(), Allocator.Persistent); L = new NativeArray<Lamp>(lamps.ToArray(), Allocator.Persistent); light = new NativeArray<float4>(pos.Count, Allocator.Persistent);
            int n = alb.Count; tris = new NativeArray<Tri>(n, Allocator.Persistent); nodes = new NativeArray<Node>(math.max(1, 2 * n), Allocator.Persistent); new Grow { P = P, T = T, H = H, tris = tris, nodes = nodes }.Schedule().Complete();
        }
        public void Dispose() { P.Dispose(); N.Dispose(); T.Dispose(); A.Dispose(); H.Dispose(); L.Dispose(); light.Dispose(); tris.Dispose(); nodes.Dispose(); }

        // rays: how many a corner sends out in each round
        public void Trace(int rays, int rounds)
        {
            int n = P.Length; var direct = new NativeArray<float4>(n, Allocator.Persistent); var next = new NativeArray<float4>(n, Allocator.Persistent); var bad = new NativeArray<byte>(n, Allocator.Persistent);
            new Direct { P = P, N = N, L = L, nodes = nodes, tris = tris, o = direct, soft = 8 }.Schedule(n, 128).Complete(); light.CopyFrom(direct);
            for (int r = 0; r < rounds; r++) { new Gather { P = P, N = N, T = T, A = A, nodes = nodes, tris = tris, direct = direct, light = light, o = next, bad = bad, rays = r == rounds - 1 ? rays : rays / 2, sky = skyScale }.Schedule(n, 128).Complete(); light.CopyFrom(next); Mend(bad); }
            direct.Dispose(); next.Dispose(); bad.Dispose();
        }
        // Corners that stick inside a wall know nothing: they ask their neighbours. And everybody evens out a little of the grain with them.
        void Mend(NativeArray<byte> bad)
        {
            int n = P.Length; var sum = new float4[n]; var cnt = new float[n]; for (int go = 0; go < 5; go++)
            {
                bool any = false; Array.Clear(sum, 0, n); Array.Clear(cnt, 0, n); for (int i = 0; i < T.Length; i += 3) for (int k = 0; k < 3; k++) { int a = T[i + k], b = T[i + (k + 1) % 3]; if (bad[b] == 0) { sum[a] += light[b]; cnt[a]++; } if (bad[a] == 0) { sum[b] += light[a]; cnt[b]++; } }
                for (int i = 0; i < n; i++) if (cnt[i] > 0) { if (bad[i] != 0) { light[i] = sum[i] / cnt[i]; bad[i] = 0; any = true; } else if (go < 2) light[i] = light[i] * .5f + sum[i] / cnt[i] * .5f; } if (!any && go > 1) break;
            }
        }
        // The air: for a grid of points, light all round and the direction it comes from (four numbers each: all round, x, y, z)
        public float4[] Air(float3 min, float3 size, int nx, int ny, int nz, int rays, Bounds? hollow)
        {
            int n = nx * ny * nz; var o = new NativeArray<float4>(n * 4, Allocator.Persistent); var bad = new NativeArray<byte>(n, Allocator.Persistent); float3 h0 = 1e9f, h1 = -1e9f; if (hollow != null) { h0 = hollow.Value.min; h1 = hollow.Value.max; }
            new Hang { P = P, T = T, A = A, L = L, nodes = nodes, tris = tris, light = light, o = o, bad = bad, min = min, size = size, nx = nx, ny = ny, nz = nz, rays = rays, sky = skyScale, h0 = h0, h1 = h1 }.Schedule(n, 16).Complete(); var r = o.ToArray(); var b = bad.ToArray(); o.Dispose(); bad.Dispose();
            for (int go = 0; go < 6; go++) { var was = (byte[])b.Clone(); bool any = false; for (int i = 0; i < n; i++) if (was[i] != 0) { int x = i % nx, y = i / nx % ny, z = i / nx / ny, c = 0; float4 s0 = 0, s1 = 0, s2 = 0, s3 = 0; for (int k = 0; k < 6; k++) { int X = x + (k == 0 ? 1 : k == 1 ? -1 : 0), Y = y + (k == 2 ? 1 : k == 3 ? -1 : 0), Z = z + (k == 4 ? 1 : k == 5 ? -1 : 0); if (X < 0 || Y < 0 || Z < 0 || X >= nx || Y >= ny || Z >= nz) continue; int j = X + nx * (Y + ny * Z); if (was[j] != 0) continue; c++; s0 += r[j]; s1 += r[j + n]; s2 += r[j + 2 * n]; s3 += r[j + 3 * n]; } if (c > 0) { r[i] = s0 / c; r[i + n] = s1 / c; r[i + 2 * n] = s2 / c; r[i + 3 * n] = s3 / c; b[i] = 0; any = true; } } if (!any) break; }
            return r;
        }
    }

    public struct Node { public float3 lo, hi; public int a, n; }        // n > 0: n triangles from a; else children a and a + 1
    public struct Tri { public float3 v, e1, e2; public int id; public byte thin; }

    [BurstCompile] struct Grow : Unity.Jobs.IJob
    {
        [ReadOnly] public NativeArray<float3> P; [ReadOnly] public NativeArray<int> T; [ReadOnly] public NativeArray<byte> H; public NativeArray<Tri> tris; public NativeArray<Node> nodes;
        public void Execute()
        {
            int n = tris.Length; var mid = new NativeArray<float3>(n, Allocator.Temp); for (int i = 0; i < n; i++) { float3 a = P[T[i * 3]], b = P[T[i * 3 + 1]], c = P[T[i * 3 + 2]]; tris[i] = new Tri { v = a, e1 = b - a, e2 = c - a, id = i, thin = H[i] }; mid[i] = (a + b + c) / 3; }
            var todo = new NativeList<int3>(64, Allocator.Temp); int used = 1; todo.Add(new int3(0, 0, n));
            while (todo.Length > 0)
            {
                var j = todo[todo.Length - 1]; todo.RemoveAt(todo.Length - 1); float3 lo = 1e9f, hi = -1e9f, ml = 1e9f, mh = -1e9f; for (int i = j.y; i < j.y + j.z; i++) { var t = tris[i]; lo = math.min(lo, math.min(t.v, math.min(t.v + t.e1, t.v + t.e2))); hi = math.max(hi, math.max(t.v, math.max(t.v + t.e1, t.v + t.e2))); ml = math.min(ml, mid[i]); mh = math.max(mh, mid[i]); }
                if (j.z <= 4 || math.cmax(mh - ml) < 1e-5f) { nodes[j.x] = new Node { lo = lo, hi = hi, a = j.y, n = j.z }; continue; }
                // sixteen shelves along each axis: cut where the two halves are cheapest to visit
                int axis = 0, cut = 8; float best = 1e30f; for (int ax = 0; ax < 3; ax++)
                {
                    float w = mh[ax] - ml[ax]; if (w < 1e-6f) continue; var bl = new NativeArray<float3>(16, Allocator.Temp); var bh = new NativeArray<float3>(16, Allocator.Temp); var bn = new NativeArray<int>(16, Allocator.Temp); for (int b = 0; b < 16; b++) { bl[b] = 1e9f; bh[b] = -1e9f; }
                    int step = math.max(1, j.z / 4096); for (int i = j.y; i < j.y + j.z; i += step) { int b = math.min(15, (int)((mid[i][ax] - ml[ax]) / w * 16)); var t = tris[i]; bl[b] = math.min(bl[b], math.min(t.v, math.min(t.v + t.e1, t.v + t.e2))); bh[b] = math.max(bh[b], math.max(t.v, math.max(t.v + t.e1, t.v + t.e2))); bn[b]++; }
                    for (int c = 1; c < 16; c++) { float3 l0 = 1e9f, h0 = -1e9f, l1 = 1e9f, h1 = -1e9f; int n0 = 0, n1 = 0; for (int b = 0; b < c; b++) if (bn[b] > 0) { l0 = math.min(l0, bl[b]); h0 = math.max(h0, bh[b]); n0 += bn[b]; } for (int b = c; b < 16; b++) if (bn[b] > 0) { l1 = math.min(l1, bl[b]); h1 = math.max(h1, bh[b]); n1 += bn[b]; } if (n0 == 0 || n1 == 0) continue; float cost = Skin(h0 - l0) * n0 + Skin(h1 - l1) * n1; if (cost < best) { best = cost; axis = ax; cut = c; } }
                }
                float at = ml[axis] + (mh[axis] - ml[axis]) * cut / 16f; int p = j.y, q = j.y + j.z - 1; while (p <= q) { if (mid[p][axis] < at) p++; else { var t = tris[p]; tris[p] = tris[q]; tris[q] = t; var m = mid[p]; mid[p] = mid[q]; mid[q] = m; q--; } }
                int left = p - j.y; if (left == 0 || left == j.z) left = j.z / 2; int c0 = used; used += 2; nodes[j.x] = new Node { lo = lo, hi = hi, a = c0, n = 0 }; todo.Add(new int3(c0, j.y, left)); todo.Add(new int3(c0 + 1, j.y + left, j.z - left));
            }
        }
        static float Skin(float3 d) => d.x * d.y + d.y * d.z + d.z * d.x;
    }

    static class Ray
    {
        // The nearest triangle; t is its distance, side < 0 when it is seen from behind. Leaves let half of the rays through.
        public static unsafe int Hit(in NativeArray<Node> nodes, in NativeArray<Tri> tris, float3 o, float3 d, float max, bool any, uint salt, out float t, out float2 uv, out float side)
        {
            t = max; uv = 0; side = 1; int best = -1; float3 inv = 1 / math.select(d, 1e-9f, math.abs(d) < 1e-9f); int* st = stackalloc int[64]; int sp = 0; st[sp++] = 0;
            while (sp > 0)
            {
                var n = nodes[st[--sp]]; float3 a = (n.lo - o) * inv, b = (n.hi - o) * inv; float lo = math.cmax(math.min(a, b)), hi = math.cmin(math.max(a, b)); if (hi < math.max(lo, 0) || lo > t) continue;
                if (n.n == 0) { if (sp < 62) { var l = nodes[n.a]; var r = nodes[n.a + 1]; bool near = math.dot((l.lo + l.hi) - (r.lo + r.hi), d) < 0; st[sp++] = near ? n.a + 1 : n.a; st[sp++] = near ? n.a : n.a + 1; } continue; }
                for (int i = n.a; i < n.a + n.n; i++)
                {
                    var k = tris[i]; float3 p = math.cross(d, k.e2); float det = math.dot(k.e1, p); if (math.abs(det) < 1e-12f) continue; float f = 1 / det; float3 s = o - k.v; float u = f * math.dot(s, p); if (u < 0 || u > 1) continue; float3 q = math.cross(s, k.e1); float v = f * math.dot(d, q); if (v < 0 || u + v > 1) continue; float h = f * math.dot(k.e2, q); if (h < 1e-4f || h >= t) continue;
                    if (k.thin != 0 && (math.hash(new uint3((uint)k.id, salt, 77)) & 1) == 0) continue; t = h; uv = new float2(u, v); side = k.thin != 0 ? 1 : det; best = k.id; if (any) return best;
                }
            }
            return best;
        }
        public static float2 R2(int i, float2 s) => math.frac(s + i * new float2(.754877666f, .569840291f));
        public static void Frame(float3 n, out float3 x, out float3 y) { x = math.normalize(math.cross(math.abs(n.y) > .9f ? new float3(1, 0, 0) : new float3(0, 1, 0), n)); y = math.cross(n, x); }
        public static float2 Seed(float3 p) => math.frac(new float2(math.dot(p, new float3(12.99f, 78.23f, 37.72f)), math.dot(p, new float3(39.35f, 11.14f, 83.16f))) * 43.7585f);

        // What one lamp gives at a point: towards the lamp, and how much (lux on a surface that faces it). s: which of its many points
        public static float Give(in Lamp l, float3 p, float2 s, out float3 dir, out float dist)
        {
            float3 at = l.at; float e = 1; if (l.kind == 2) at += l.ax * (s.x - .5f) * l.w + l.ay * (s.y - .5f) * l.h; else if (l.kind == 3) at += l.ax * (s.x - .5f) * l.w; else { float z = s.x * 2 - 1, r = math.sqrt(1 - z * z), a = s.y * 6.2832f; at += new float3(math.cos(a) * r, z, math.sin(a) * r) * math.max(.05f, l.w * .35f); }
            float3 d = at - p; float q = math.max(math.lengthsq(d), .0025f); dist = math.sqrt(q); dir = d / dist; if (dist > l.reach) return 0; float w = q / (l.reach * l.reach); w = math.saturate(1 - w * w); e = l.power / (q + (l.kind == 0 ? l.w * l.w : 0)) * w * w;      /* a bare bulb a hand below a ceiling burns a hole in it: w of a point lamp is the size of its shade */
            if (l.kind == 1) { float c = math.saturate((math.dot(-dir, l.dir) - l.cosOut) / math.max(l.cosIn - l.cosOut, 1e-3f)); e *= c * c; } else if (l.kind == 2) e *= l.w * l.h * math.max(0, math.dot(-dir, l.dir)); else if (l.kind == 3) { float c = math.dot(dir, l.ax); e *= l.w * math.sqrt(math.max(0, 1 - c * c)); } return e;
        }
        public static float4 One(int i) => new float4(i == 0 ? 1 : 0, i == 1 ? 1 : 0, i == 2 ? 1 : 0, i == 3 ? 1 : 0);
    }

    [BurstCompile(FloatMode = FloatMode.Fast)] struct Direct : IJobParallelFor
    {
        [ReadOnly] public NativeArray<float3> P, N; [ReadOnly] public NativeArray<Lamp> L; [ReadOnly] public NativeArray<Node> nodes; [ReadOnly] public NativeArray<Tri> tris; [WriteOnly] public NativeArray<float4> o; public int soft;
        public void Execute(int i)
        {
            float3 n = N[i], p = P[i] + n * .012f; float4 sum = 0; var seed = Ray.Seed(P[i]);
            for (int k = 0; k < L.Length; k++) { var l = L[k]; if (math.distancesq(l.at, p) > (l.reach + l.w) * (l.reach + l.w)) continue; int m = l.kind < 2 ? 3 : soft; float s = 0; for (int q = 0; q < m; q++) { float e = Ray.Give(l, p, Ray.R2(q, seed), out var d, out float far); float c = math.dot(n, d); if (e * c < 1e-4f) continue; if (Ray.Hit(nodes, tris, p, d, far - .06f, true, (uint)(i * 7 + q), out _, out _, out _) < 0) s += e * c; } sum += Ray.One(l.source) * (s / m * .3183099f); }
            o[i] = sum;
        }
    }

    [BurstCompile(FloatMode = FloatMode.Fast)] struct Gather : IJobParallelFor
    {
        [ReadOnly] public NativeArray<float3> P, N; [ReadOnly] public NativeArray<int> T; [ReadOnly] public NativeArray<float> A; [ReadOnly] public NativeArray<Node> nodes; [ReadOnly] public NativeArray<Tri> tris; [ReadOnly] public NativeArray<float4> direct, light; [WriteOnly] public NativeArray<float4> o; [WriteOnly] public NativeArray<byte> bad; public int rays; public float sky;
        public void Execute(int i)
        {
            float3 n = N[i], p = P[i] + n * .012f; Ray.Frame(n, out var x, out var y); float4 sum = 0; int behind = 0; var seed = Ray.Seed(P[i]);
            for (int k = 0; k < rays; k++)
            {
                var s = Ray.R2(k, seed); float r = math.sqrt(s.x), a = s.y * 6.2831853f; float3 d = x * (r * math.cos(a)) + y * (r * math.sin(a)) + n * math.sqrt(math.max(0, 1 - s.x)); int h = Ray.Hit(nodes, tris, p, d, 400, false, (uint)(i * 13 + k), out float t, out var uv, out float side);
                if (h < 0) { if (d.y > -.04f) sum.x += sky; else sum.x += sky * .12f; continue; } if (side < 0) { if (t < .6f) behind++; continue; } sum += (light[T[h * 3]] * (1 - uv.x - uv.y) + light[T[h * 3 + 1]] * uv.x + light[T[h * 3 + 2]] * uv.y) * A[h];
            }
            bad[i] = (byte)(behind > rays * .45f ? 1 : 0); o[i] = direct[i] + sum / math.max(1, rays);
        }
    }

    [BurstCompile(FloatMode = FloatMode.Fast)] struct Hang : IJobParallelFor
    {
        [ReadOnly] public NativeArray<float3> P; [ReadOnly] public NativeArray<int> T; [ReadOnly] public NativeArray<float> A; [ReadOnly] public NativeArray<Lamp> L; [ReadOnly] public NativeArray<Node> nodes; [ReadOnly] public NativeArray<Tri> tris; [ReadOnly] public NativeArray<float4> light; [NativeDisableParallelForRestriction, WriteOnly] public NativeArray<float4> o; [WriteOnly] public NativeArray<byte> bad; public float3 min, size, h0, h1; public int nx, ny, nz, rays; public float sky;
        public void Execute(int i)
        {
            int3 c = new int3(i % nx, i / nx % ny, i / nx / ny); float3 p = min + size * ((float3)c + .5f) / new float3(nx, ny, nz); var seed = Ray.Seed(p); float4 s0 = 0, s1 = 0, s2 = 0, s3 = 0; int behind = 0, m = nx * ny * nz;
            for (int k = 0; k < rays; k++)
            {
                var s = Ray.R2(k, seed); float z = 1 - 2 * s.x, r = math.sqrt(math.max(0, 1 - z * z)), a = s.y * 6.2831853f; var d = new float3(r * math.cos(a), z, r * math.sin(a)); int h = Ray.Hit(nodes, tris, p, d, 400, false, (uint)(i * 13 + k), out float t, out var uv, out float side); float4 v = 0;
                if (h < 0) v.x = d.y > -.04f ? sky : sky * .12f; else if (side < 0) { behind++; continue; } else v = (light[T[h * 3]] * (1 - uv.x - uv.y) + light[T[h * 3 + 1]] * uv.x + light[T[h * 3 + 2]] * uv.y) * A[h]; s0 += v; s1 += v * d.x; s2 += v * d.y; s3 += v * d.z;
            }
            float f = 1f / rays; s0 *= f; s1 *= 2 * f; s2 *= 2 * f; s3 *= 2 * f;
            for (int k = 0; k < L.Length; k++) { var l = L[k]; if (math.distancesq(l.at, p) > (l.reach + l.w) * (l.reach + l.w)) continue; for (int q = 0; q < 6; q++) { float e = Ray.Give(l, p, Ray.R2(q, seed), out var d, out float far); if (e < 1e-4f || Ray.Hit(nodes, tris, p, d, far - .06f, true, (uint)(i * 7 + q), out _, out _, out _) >= 0) continue; e = math.min(e, 4000) / 6 * .0795775f; var w = Ray.One(l.source) * e; s0 += w; s1 += w * (2 * d.x); s2 += w * (2 * d.y); s3 += w * (2 * d.z); } }
            bool gone = behind > rays * .35f || math.all(p > h0) && math.all(p < h1); bad[i] = (byte)(gone ? 1 : 0); o[i] = s0; o[i + m] = s1; o[i + 2 * m] = s2; o[i + 3 * m] = s3;
        }
    }
}
