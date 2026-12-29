using System;
using System.Collections.Generic;
using System.Text;
using Unity.Burst;
using Unity.Collections;
using Unity.Jobs;
using Unity.Mathematics;
using UnityEngine;

namespace DS.Cast
{
    // What a body wants of its legs this frame. World metres and radians. at/turn: where it will be, and which way it will look, a third, two thirds and a whole second from now.
    public struct Stride
    {
        public int on; public int4 banks; public float miss;                    // in which books to look, best first, -1: none; miss: how much worse the next one is
        public float2 pos, vel; public float face; public float2 at0, at1, at2; public float3 turn; public float dt, legs, slack; public uint seed; public int calm;     // calm: nothing to do but stand; slack: how far the picture may stray from the body that obeys
    }
    public struct Gaiting { public int live, row, range, mir, down, jumps; public float t, rate, wait, vface; public float2 vis; public float3 oh, ov, h, ph; public uint dice; }
    public struct GaitOut { public float3 hip, off; public int down; }          // hip in leg lengths; off: x, z and turn of the picture, seen from the body
    public struct short4 { public short x, y, z, w; }

    // The book of walks: half an hour of real people walking, stopping, turning, running, stepping aside. Baked by Tools/Cast/mocap.py from the 100STYLE and ACCAD recordings.
    // At any moment the job below looks up the place in the book that fits best: feet and hips as they are now, and the way that lies ahead ("motion matching").
    public static class Gaits
    {
        public const int M = 22, F = 27, Lanes = 7; public static readonly Dictionary<string, int> Bank = new Dictionary<string, int>(); public static int rows; public static bool Loaded => X.IsCreated;
        public static NativeArray<float4> X; public static NativeArray<short4> rot; public static NativeArray<float3> hip, vel; public static NativeArray<byte> down; public static NativeArray<int4> ranges; public static NativeArray<int> first, bone; public static NativeArray<float> mu, sc;
        static readonly string[] Names = { "hips", "spine", "chest", "upper", "neck", "head", "clavL", "armL", "foreL", "handL", "clavR", "armR", "foreR", "handR", "thighL", "shinL", "footL", "toeL", "thighR", "shinR", "footR", "toeR" };
        // how much each part of the comparison counts: feet, how they move, the hips, the way ahead, where one looks
        static readonly float[] Weight = { .75f, .75f, .75f, .75f, .75f, .75f, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.1f, 1.1f, 1.2f, 1.2f, 1.3f, 1.3f, 1.5f, 1.5f, 1.7f, 1.7f };

        public static void Load()
        {
            if (Loaded) return; Bank.Clear(); var a = Res.Load<TextAsset>("Cast/walks"); var b = a.GetData<byte>(); var h = b.GetSubArray(4, 20).Reinterpret<int>(1); int n = rows = h[0], banks = h[3], nr = h[4], at = 24;
            first = new NativeArray<int>(banks + 1, Allocator.Persistent); for (int i = 0; i < banks; i++, at += 16) { Bank[Encoding.ASCII.GetString(b.GetSubArray(at, 12).ToArray()).TrimEnd('\0')] = i; first[i] = b.GetSubArray(at + 12, 4).Reinterpret<int>(1)[0]; } first[banks] = nr;
            NativeArray<T> Take<T>(int count) where T : unmanaged { int s = count * Unity.Collections.LowLevel.Unsafe.UnsafeUtility.SizeOf<T>(); var r = new NativeArray<T>(count, Allocator.Persistent, NativeArrayOptions.UninitializedMemory); r.Reinterpret<byte>(s / count).Slice0(b, at, s); at += s; return r; }
            var ra = Take<int3>(nr); mu = Take<float>(F); sc = Take<float>(F); rot = Take<short4>(n * M); hip = Take<float3>(n); vel = Take<float3>(n); down = Take<byte>(n); var half = Take<ushort>(n * F);
            X = new NativeArray<float4>(n * Lanes, Allocator.Persistent); var w = new NativeArray<float>(Weight, Allocator.TempJob); new Unpack { from = half, w = w, to = X }.Schedule(n, 256).Complete(); w.Dispose(); half.Dispose();
            // in every take the first moment where somebody just stands
            ranges = new NativeArray<int4>(nr, Allocator.Persistent); for (int i = 0; i < nr; i++) { int rest = -1, run = 0; for (int k = ra[i].x; k < ra[i].x + ra[i].y; k++) { run = Still(k) ? run + 1 : 0; if (run >= 40) { rest = k - 36; break; } } ranges[i] = new int4(ra[i].x, ra[i].x + ra[i].y, rest, ra[i].z); } ra.Dispose();
            bone = new NativeArray<int>(M, Allocator.Persistent); for (int i = 0; i < M; i++) bone[i] = Rig.Id[Names[i]]; if (!Application.isEditor) Resources.UnloadAsset(a);
        }
        static bool Still(int k) => math.lengthsq(vel[k].xy) < .0036f && math.abs(vel[k].z) < .15f && down[k] == 3;
        static void Slice0(this NativeArray<byte> to, NativeArray<byte> from, int at, int n) => NativeArray<byte>.Copy(from, at, to, 0, n);
        public static void Unload() { if (!Loaded) return; X.Dispose(); rot.Dispose(); hip.Dispose(); vel.Dispose(); down.Dispose(); ranges.Dispose(); first.Dispose(); bone.Dispose(); mu.Dispose(); sc.Dispose(); }
        public static int Id(string n) => Bank.TryGetValue(n, out int i) ? i : 0;

        [BurstCompile] struct Unpack : IJobParallelFor
        {
            [ReadOnly] public NativeArray<ushort> from; [ReadOnly] public NativeArray<float> w; [NativeDisableParallelForRestriction] public NativeArray<float4> to;
            public void Execute(int r) { for (int l = 0; l < Lanes; l++) { float4 v = 0; for (int k = 0; k < 4; k++) { int i = l * 4 + k; if (i < F) v[k] = math.f16tof32(from[r * F + i]) * w[i]; } to[r * Lanes + l] = v; } }
        }
    }

    [BurstCompile(FloatMode = FloatMode.Fast)]
    public struct MatchJob : IJobParallelFor
    {
        const int M = Gaits.M, F = Gaits.F, Lanes = Gaits.Lanes; public int skip; public float every;       // the browser reads every second line, and less often
        [ReadOnly] public NativeArray<float4> X; [ReadOnly] public NativeArray<short4> rot; [ReadOnly] public NativeArray<float3> hip, vel; [ReadOnly] public NativeArray<byte> down; [ReadOnly] public NativeArray<int4> ranges; [ReadOnly] public NativeArray<int> first; [ReadOnly] public NativeArray<float> mu, sc;
        [ReadOnly] public NativeArray<Stride> ask; public NativeArray<Gaiting> state; [WriteOnly] public NativeArray<GaitOut> outs;
        [NativeDisableParallelForRestriction] public NativeArray<quaternion> q, pq; [NativeDisableParallelForRestriction] public NativeArray<float3> oq, ow;

        static float Wrap(float a) => a - 2 * math.PI * math.round(a / (2 * math.PI));
        static float W(int i) => i < 6 ? .75f : i < 17 ? 1 : i < 19 ? 1.1f : i < 21 ? 1.2f : i < 23 ? 1.3f : i < 25 ? 1.5f : 1.7f;
        static int Swap(int i) => i < 6 ? i : i < 14 ? (i < 10 ? i + 4 : i - 4) : i < 18 ? i + 4 : i - 4;
        // the same line of the comparison, seen in a mirror
        static int MirAt(int i) => i < 6 ? (i + 3) % 6 : i < 12 ? 6 + (i - 3) % 6 : i; static float MirSign(int i) => i < 15 ? (i % 3 == 0 ? -1 : 1) : (i % 2 == 1 ? -1 : 1);

        public void Execute(int b)
        {
            var a = ask[b]; var s = state[b]; if (a.on == 0) { if (s.live != 0) { s.live = 0; state[b] = s; } return; } float dt = a.dt, L = a.legs; bool fresh = s.live == 0; int o = b * M;
            if (fresh)
            {
                s = new Gaiting { live = 1, vis = a.pos, vface = a.face, rate = 1, dice = a.seed * 7919 + 13 }; for (int k = 0; k < 4 && s.row == 0; k++) if (a.banks[k] >= 0) for (int r = first[a.banks[k]]; r < first[a.banks[k] + 1]; r++) if (ranges[r].z >= 0) { s.row = ranges[r].z; s.range = r; break; }
                Read(s.row, s.range, 0, 0, o, out s.h); s.ph = s.h; for (int i = 0; i < M; i++) { pq[o + i] = q[o + i]; oq[o + i] = ow[o + i] = 0; }
            }
            // the picture goes where the recorded person went, and is drawn gently on to the body that obeys
            var vl = vel[s.row]; float sx = s.mir == 1 ? -1 : 1, spd = math.length(vl.xy) * L, has = math.length(a.vel); float rate = spd > .5f && has > .3f ? math.clamp(has / spd, .86f, 1.2f) : 1; s.rate = math.lerp(s.rate, rate, 1 - math.exp(-8 * dt));
            s.vface += vl.z * sx * dt * s.rate; math.sincos(s.vface, out float sn, out float cs); s.vis += new float2(vl.x * sx * cs + vl.y * sn, -vl.x * sx * sn + vl.y * cs) * (L * dt * s.rate); s.vis += (a.pos - s.vis) * (1 - math.exp(-dt * .6931f / .16f)); var d = s.vis - a.pos; float m = math.length(d); if (m > a.slack) s.vis = a.pos + d * (a.slack / m);
            float e = Wrap(a.face - s.vface); s.vface += e * (1 - math.exp(-dt * .6931f / .14f)); e = Wrap(s.vface - a.face); float most = a.slack > .1f ? .6f : .2f; s.vface = a.face + math.clamp(e, -most, most);
            var R = ranges[s.range]; s.t += dt * 30 * s.rate; while (s.t >= 1) { s.t -= 1; s.row = math.min(s.row + 1, R.y - 1); }

            // something better in the book?
            s.wait -= dt; bool idle = math.lengthsq(vel[s.row].xy) < .0036f && math.abs(vel[s.row].z) < .15f && down[s.row] == 3, over = s.row >= R.y - 3, home = false; for (int k = 0; k < 4; k++) if (a.banks[k] == R.w) { home = k == 0 || a.banks[0] < 0; break; }
            if (s.wait <= 0 && !(a.calm == 1 && idle && home) || over || fresh)
            {
                s.dice = s.dice * 1664525 + 1013904223; s.wait = every * (.8f + (s.dice >> 16 & 255) / 640f); var x = new NativeArray<float4>(Lanes * 2, Allocator.Temp); var f = new NativeArray<float>(F, Allocator.Temp);
                if (s.mir == 0) for (int i = 0; i < 15; i++) f[i] = X[s.row * Lanes + i / 4][i % 4]; else for (int i = 0; i < 15; i++) f[i] = X[s.row * Lanes + MirAt(i) / 4][MirAt(i) % 4] * MirSign(i);
                math.sincos(-s.vface, out sn, out cs); for (int k = 0; k < 3; k++) { var p = ((k == 0 ? a.at0 : k == 1 ? a.at1 : a.at2) - s.vis) / L; Put(f, 15 + k * 2, p.x * cs + p.y * sn); Put(f, 16 + k * 2, -p.x * sn + p.y * cs); math.sincos(a.turn[k] - s.vface, out float ts, out float tc); Put(f, 21 + k * 2, ts); Put(f, 22 + k * 2, tc); }
                for (int l = 0; l < Lanes; l++) { float4 u = 0, v = 0; for (int k = 0; k < 4; k++) { int i = l * 4 + k; if (i >= F) continue; u[k] = f[i]; v[k] = f[MirAt(i)] * MirSign(i); } x[l * 2] = u; x[l * 2 + 1] = v; }
                float now = Cost(s.row, x, s.mir) + Miss(a, R.w), top = over || fresh ? 1e9f : now * .93f - .15f; int row = -1, range = 0, mir = 0;
                for (int k = 0; k < 4; k++)
                {
                    if (a.banks[k] < 0) continue; float miss = k * a.miss;
                    for (int r = first[a.banks[k]]; r < first[a.banks[k] + 1]; r++)
                    {
                        int end = ranges[r].y - 12; for (int i = ranges[r].x + (int)(s.dice >> 8 & 1) * (skip - 1); i < end; i += skip)
                        {
                            float4 c = 0; int g = i * Lanes; float c0 = miss, c1 = miss; for (int l = Lanes - 1; l >= 3; l--) { var v = X[g + l]; var u = v - x[l * 2]; var w = v - x[l * 2 + 1]; c0 += math.dot(u, u); c1 += math.dot(w, w); } if (math.min(c0, c1) >= top) continue;
                            for (int l = 0; l < 3; l++) { var v = X[g + l]; var u = v - x[l * 2]; var w = v - x[l * 2 + 1]; c0 += math.dot(u, u); c1 += math.dot(w, w); }
                            if (c0 < top) { top = c0; row = i; range = r; mir = 0; } if (c1 < top) { top = c1; row = i; range = r; mir = 1; }
                        }
                    }
                }
                if (row >= 0 && !(mir == s.mir && math.abs(row - s.row) < 9 && !over && !fresh))
                {
                    // jump there, and keep what is different as an offset that melts away: nothing ever snaps
                    s.jumps++; var qa = new NativeArray<quaternion>(M, Allocator.Temp); for (int i = 0; i < M; i++) qa[i] = q[o + i]; float3 ha = s.h; int r2 = math.min(row + 1, ranges[range].y - 1); Read(r2, range, 0, mir, o, out var h2); var qb = new NativeArray<quaternion>(M, Allocator.Temp); for (int i = 0; i < M; i++) qb[i] = q[o + i]; Read(row, range, 0, mir, o, out var h1);
                    if (fresh) s.h = s.ph = h1; else { float inv = 1 / math.max(dt, .004f); s.oh = ha - h1; s.ov = math.clamp((ha - s.ph) * inv - (h2 - h1) * 30, -2, 2); for (int i = 0; i < M; i++) { oq[o + i] = Log(math.mul(qa[i], math.conjugate(q[o + i]))); ow[o + i] = math.clamp(Log(math.mul(qa[i], math.conjugate(pq[o + i]))) * inv - Log(math.mul(qb[i], math.conjugate(q[o + i]))) * 30, -8, 8); } }
                    if (!fresh) for (int i = 0; i < M; i++) q[o + i] = qa[i]; s.row = row; s.range = range; s.mir = mir; s.t = 0;
                }
            }
            Read(s.row, s.range, s.t, s.mir, o, out var h0, true); float y = 2 * .6931f / .125f, ex = math.exp(-y * dt); s.ph = s.h; var jh = s.ov + s.oh * y; s.oh = ex * (s.oh + jh * dt); s.ov = ex * (s.ov - jh * y * dt); s.h = h0 + s.oh;
            for (int i = 0; i < M; i++) { var j = ow[o + i] + oq[o + i] * y; var v = ex * (oq[o + i] + j * dt); oq[o + i] = v; ow[o + i] = ex * (ow[o + i] - j * y * dt); q[o + i] = math.mul(Exp(v), q[o + i]); }
            int dn = down[s.row]; s.down = s.mir == 1 ? dn >> 1 | (dn & 1) << 1 : dn; state[b] = s; var off = s.vis - a.pos; math.sincos(-a.face, out sn, out cs); outs[b] = new GaitOut { hip = s.h, down = s.down, off = new float3(off.x * cs + off.y * sn, -off.x * sn + off.y * cs, Wrap(s.vface - a.face)) };
        }
        void Put(NativeArray<float> f, int i, float v) => f[i] = (v - mu[i]) / sc[i] * W(i);
        static float Miss(in Stride a, int bank) { for (int k = 0; k < 4; k++) if (a.banks[k] == bank) return k * a.miss; return 6; }
        float Cost(int row, NativeArray<float4> x, int mir) { float c = 0; for (int l = 0; l < Lanes; l++) { var u = X[row * Lanes + l] - x[l * 2 + mir]; c += math.dot(u, u); } return c; }

        // one moment of the book into this body's place; keep: remember what was there (its speed is needed at the next jump)
        void Read(int row, int range, float t, int mir, int o, out float3 h, bool keep = false)
        {
            int r2 = math.min(row + 1, ranges[range].y - 1); h = math.lerp(hip[row], hip[r2], t); if (mir == 1) h.x = -h.x;
            for (int i = 0; i < M; i++) { int k = mir == 1 ? Swap(i) : i; var u = Q(rot[row * M + k]); var v = Q(rot[r2 * M + k]); if (math.dot(u, v) < 0) v = -v; u = math.normalize(math.lerp(u, v, t)); if (mir == 1) { u.y = -u.y; u.z = -u.z; } if (keep) pq[o + i] = q[o + i]; q[o + i] = u; }
        }
        static float4 Q(short4 s) => new float4(s.x, s.y, s.z, s.w) / 32767f;
        static float3 Log(quaternion r) { var v = r.value; if (v.w < 0) v = -v; float n = math.length(v.xyz); return v.xyz * (n < 1e-6f ? 2 : 2 * math.atan2(n, v.w) / n); }
        static quaternion Exp(float3 v) { float a = math.length(v); return a < 1e-6f ? math.normalize(new quaternion(new float4(v * .5f, 1))) : new quaternion(new float4(v * (math.sin(a / 2) / a), math.cos(a / 2))); }
    }
}
