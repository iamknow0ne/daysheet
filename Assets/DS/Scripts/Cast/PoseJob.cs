using Unity.Burst;
using Unity.Collections;
using Unity.Collections.LowLevel.Unsafe;
using Unity.Jobs;
using Unity.Mathematics;
using UnityEngine.Jobs;

namespace DS.Cast
{
    public struct Lay { public int clip, mask; public float time, weight; }      // weight: how far this one covers those below it; clip -1: the walk of the moment (Gait.cs)
    public struct Foot { public float3 a, b, err; public int on; }               // where ankle and ball were in the recording, a frame ago; how far the real foot is from there

    // What the main thread tells the pose job about one body this frame. Points are seen from the body, in metres.
    public struct Pose
    {
        public int alive, layers; public uint seed; public float legs, sole, hipOff, dt, time, breath, duck, lockFeet; public float lift; public float2 ground;      /* the floor under each foot, against the floor under the person */ public float3 root, shift; public quaternion turn;
        public float3 spine, neck; public float sag;                              // posture: bend, turn, lean in degrees; how much the shoulders hang
        public float3 look; public float lookW;                                  // where to look, how much the head goes along
        public float3 handL, handR; public quaternion turnL, turnR; public float gripL, gripR;   // where the hands must be (an instrument, a case)
        public float curlL, curlR;
    }
    public static class Mask { public const int All = 0, Upper = 1, Legs = 2, ArmR = 3, ArmL = 4, Arms = 5, Count = 6; }

    [BurstCompile(FloatMode = FloatMode.Fast)]
    public struct PoseJob : IJobParallelFor
    {
        public const int MaxLayers = 12, N = Rig.Count, M = Gaits.M;
        [ReadOnly] public NativeArray<Clip> clips; [ReadOnly] public NativeArray<quaternion> clipRot; [ReadOnly] public NativeArray<float4> clipHips; [ReadOnly] public NativeArray<int> parent; [ReadOnly] public NativeArray<float> masks;
        [ReadOnly] public NativeArray<Pose> poses; [ReadOnly] public NativeArray<Lay> lays; [ReadOnly, NativeDisableParallelForRestriction] public NativeArray<float3> offsets;
        [ReadOnly, NativeDisableParallelForRestriction] public NativeArray<quaternion> gaitRot; [ReadOnly] public NativeArray<GaitOut> gait; [ReadOnly] public NativeArray<int> gaitBone;
        [NativeDisableParallelForRestriction] public NativeArray<quaternion> local; [NativeDisableParallelForRestriction] public NativeArray<Foot> feet; [NativeDisableParallelForRestriction] public NativeArray<float3> hips;

        public void Execute(int b)
        {
            var p = poses[b]; if (p.alive == 0) return; var q = new NativeArray<quaternion>(N, Allocator.Temp, NativeArrayOptions.UninitializedMemory); float4 h = default;
            float3 off = 0; for (int l = 0; l < p.layers; l++) { var y = lays[b * MaxLayers + l]; if (y.clip < 0) Walk(b, y, q, ref h, ref off); else Blend(y, l == 0, q, ref h); } Posture(p, q); var spin = quaternion.RotateY(off.z); q[0] = math.mul(spin, q[0]);
            var G = new NativeArray<quaternion>(N, Allocator.Temp, NativeArrayOptions.UninitializedMemory); var P = new NativeArray<float3>(N, Allocator.Temp, NativeArrayOptions.UninitializedMemory); float drop = math.max(0, -math.cmin(p.ground)) * .92f + math.max(0, math.cmin(p.ground)) * -.5f; float3 hip = math.mul(spin, h.xyz * p.legs) + new float3(off.x, p.sole + p.hipOff - p.duck * .55f - drop + p.lift, off.y) + p.shift;
            Forward(b, q, hip, G, P); if (p.lookW > .01f) { Look(p, q, G); Forward(b, q, hip, G, P); }
            Feet(b, p, (int)(h.w + .5f), drop, q, G, P); Hand(p.handL, p.turnL, p.gripL, p.curlL, Rig.L, q, G, P); Hand(p.handR, p.turnR, p.gripR, p.curlR, Rig.R, q, G, P); Twist(q); for (int i = 0; i < N; i++) local[b * N + i] = q[i]; hips[b] = hip;
        }

        void Blend(Lay l, bool first, NativeArray<quaternion> q, ref float4 h)
        {
            var c = clips[l.clip]; float f = l.time * 30; int i0, i1; if (c.loop == 1) { f = f % c.frames; if (f < 0) f += c.frames; i0 = (int)f; i1 = (i0 + 1) % c.frames; } else { f = math.clamp(f, 0, c.frames - 1.001f); i0 = (int)f; i1 = i0 + 1; }
            float t = f - (int)f; int a = (c.start + i0) * N, d = (c.start + i1) * N, m = l.mask * N; float4 A = clipHips[c.start + i0], B = clipHips[c.start + i1]; var hh = new float4(math.lerp(A.xyz, B.xyz, t), A.w); float w0 = first ? 1 : l.weight * masks[m]; h = new float4(math.lerp(h.xyz, hh.xyz, w0), w0 > .5f ? hh.w : h.w);
            for (int i = 0; i < N; i++) { float w = first ? 1 : l.weight * masks[m + i]; if (w < .001f) continue; var s = math.nlerp(clipRot[a + i], clipRot[d + i], t); q[i] = w > .999f ? s : math.nlerp(q[i], s, w); }
        }
        void Walk(int b, Lay l, NativeArray<quaternion> q, ref float4 h, ref float3 off)
        {
            int m = l.mask * N; var g = gait[b]; float w0 = l.weight * masks[m]; h = new float4(math.lerp(h.xyz, g.hip, w0), w0 > .5f ? g.down : h.w); off = math.lerp(off, g.off, w0);
            for (int i = 0; i < M; i++) { int k = gaitBone[i]; float w = l.weight * masks[m + k]; if (w < .001f) continue; var s = gaitRot[b * M + i]; q[k] = w > .999f ? s : math.nlerp(q[k], s, w); }
        }
        static quaternion Deg(float x, float y, float z) => quaternion.EulerZXY(math.radians(new float3(x, y, z)));
        static float Wave(float t, float s) => noise.snoise(new float2(t, s * 17.3f));

        // The person's own way of carrying themselves, laid over whatever is playing, and breath.
        void Posture(in Pose p, NativeArray<quaternion> q)
        {
            float s = p.seed % 1000, t = p.time, br = math.sin(t * 1.45f + s) * p.breath; float3 sp = p.spine; sp.z += 1.1f * Wave(t * .21f, s + 1); sp.y += 1.6f * Wave(t * .17f, s + 2); sp.x += br * 1.1f + p.duck * 55;
            for (int i = Rig.Spine; i <= Rig.Upper; i++) q[i] = math.mul(q[i], Deg(sp.x / 3, sp.y / 3, sp.z / 3));
            float3 n = p.neck; n.x += 1.3f * Wave(t * .31f, s + 7) - br * .8f + p.duck * 60; n.z += 1.8f * Wave(t * .23f, s + 8); for (int i = Rig.Neck; i <= Rig.Head; i++) q[i] = math.mul(q[i], Deg(n.x * .5f, n.y * .5f, n.z * .5f));
            for (int k = 0; k < 2; k++) { int o = k == 0 ? Rig.L : Rig.R; float sg = k == 0 ? -1 : 1; q[o + Rig.Clav] = math.mul(q[o + Rig.Clav], Deg(0, 0, (br * 1.3f - p.sag) * sg)); }
        }
        void Forward(int b, NativeArray<quaternion> q, float3 hip, NativeArray<quaternion> G, NativeArray<float3> P) { int o = b * N; G[0] = q[0]; P[0] = hip; for (int i = 1; i < N; i++) { int r = parent[i]; G[i] = math.mul(G[r], q[i]); P[i] = P[r] + math.mul(G[r], offsets[o + i]); } }

        // the head follows part of the way, shared with the neck; the eyes do the rest (Human.cs)
        static void Look(in Pose p, NativeArray<quaternion> q, NativeArray<quaternion> G)
        {
            var d = math.normalizesafe(math.mul(math.conjugate(G[Rig.Upper]), p.look), new float3(0, 0, 1)); float yaw = math.clamp(math.degrees(math.atan2(d.x, d.z)), -70, 70), pitch = math.clamp(-math.degrees(math.asin(math.clamp(d.y, -1, 1))), -35, 40);
            q[Rig.Neck] = math.nlerp(q[Rig.Neck], Deg(pitch * .4f, yaw * .42f, 0), p.lookW); q[Rig.Head] = math.nlerp(q[Rig.Head], Deg(pitch * .45f, yaw * .46f, yaw * .03f), p.lookW);
        }

        // A foot that is down does not slide: whatever of it moves least (the ankle, or the ball once the heel is up) is held where it is, and the knee takes up the difference.
        // On stairs each foot finds the floor under itself.
        void Feet(int b, in Pose p, int down, float drop, NativeArray<quaternion> q, NativeArray<quaternion> G, NativeArray<float3> P)
        {
            if (p.lockFeet < .01f) { feet[b * 2] = feet[b * 2 + 1] = default; return; }
            for (int k = 0; k < 2; k++)
            {
                int th = k == 0 ? Rig.ThighL : Rig.ThighR, sh = th + 1, fo = th + 2; var f = feet[b * 2 + k]; float3 a = P[fo], wa = p.root + math.mul(p.turn, a), wb = p.root + math.mul(p.turn, P[fo + 1]);
                if ((down & (k + 1)) != 0)
                {
                    float3 da = wa - f.a, db = wb - f.b; da.y = db.y = 0; var d = math.lengthsq(da) < math.lengthsq(db) ? da : db; if (f.on == 1 && math.lengthsq(d) < .04f) f.err -= d; f.on = 1; f.err *= math.exp(-.12f * p.dt); float m = math.length(f.err), most = .20f * p.legs; if (m > most) f.err *= most / m;
                }
                else { f.on = 0; f.err *= math.exp(-10 * p.dt); }
                f.a = wa; f.b = wb; feet[b * 2 + k] = f; float floor = p.sole + p.ground[k] + p.lift; float3 goal = a + math.mul(math.conjugate(p.turn), f.err); goal.y += drop + p.ground[k]; if (goal.y < floor) goal.y = floor; if (math.lengthsq(goal - a) < 1e-7f) continue;
                Reach(P[th], P[sh], P[fo], goal, G[th], G[sh], out var gt, out var gs); var keep = G[fo]; q[th] = math.mul(math.conjugate(G[Rig.Hips]), gt); q[sh] = math.mul(math.conjugate(gt), gs); q[fo] = math.mul(math.conjugate(gs), keep); G[th] = gt; G[sh] = gs;
            }
        }
        static void Hand(float3 at, quaternion turn, float w, float curl, int o, NativeArray<quaternion> q, NativeArray<quaternion> G, NativeArray<float3> P)
        {
            if (w < .01f) return; int a = o + Rig.Arm, f = o + Rig.Fore, h = o + Rig.Hand; var goal = math.lerp(P[h], at, w); Reach(P[a], P[f], P[h], goal, G[a], G[f], out var ga, out var gf); q[a] = math.mul(math.conjugate(G[o + Rig.Clav]), ga); q[f] = math.mul(math.conjugate(ga), gf); q[h] = math.mul(math.conjugate(gf), math.nlerp(G[h], turn, w)); float s = o == Rig.L ? -1 : 1;
            for (int k = 1; k < 5; k++) for (int i = 0; i < 3; i++) q[o + Rig.Fingers + k * 3 + i] = math.nlerp(q[o + Rig.Fingers + k * 3 + i], Deg(0, 0, -s * curl * (i == 0 ? 70 : i == 1 ? 90 : 55)), w);
        }

        // two-bone reach: turns the upper and lower bone so the end lands on the goal, keeping the bend's plane
        public static void Reach(float3 a, float3 b, float3 c, float3 goal, quaternion ga, quaternion gb, out quaternion oa, out quaternion ob)
        {
            float la = math.length(b - a), lb = math.length(c - b); float3 d = goal - a; float D = math.max(math.length(d), math.abs(la - lb) + .01f), all = la + lb, soft = all * .972f; if (D > soft) D = soft + (all * .9985f - soft) * (1 - math.exp(-(D - soft) / (all * .9985f - soft)));      /* a knee never snaps straight */  d = math.normalizesafe(d, new float3(0, -1, 0)); float3 pole = b - a; pole -= d * math.dot(pole, d); if (math.lengthsq(pole) < 1e-6f) pole = math.mul(ga, new float3(0, 0, 1)); pole = math.normalizesafe(pole - d * math.dot(pole, d), new float3(0, 0, 1));
            float x = (la * la - lb * lb + D * D) / (2 * D), y = math.sqrt(math.max(0, la * la - x * x)); float3 nb = a + d * x + pole * y, nc = a + d * D; oa = math.mul(Turn(b - a, nb - a), ga); ob = math.mul(Turn(c - b, nc - nb), gb);
        }
        public static quaternion Turn(float3 from, float3 to) { from = math.normalizesafe(from); to = math.normalizesafe(to); float d = math.dot(from, to); if (d < -.9999f) return quaternion.AxisAngle(math.normalizesafe(math.cross(from, new float3(.3f, .7f, .1f))), math.PI); return math.normalize(new quaternion(new float4(math.cross(from, to), 1 + d))); }

        // rolls of the arm shared out along its length, so shoulders and wrists do not wring like a towel
        static void Twist(NativeArray<quaternion> q) { for (int k = 0; k < 2; k++) { int o = k == 0 ? Rig.L : Rig.R; Roll(q[o + Rig.Arm], .4f, out var a); q[o + Rig.ArmT] = a; q[o + Rig.ForeT] = Only(q[o + Rig.Hand], .62f); } }
        static void Roll(quaternion r, float keep, out quaternion o) { var tw = math.normalizesafe(new quaternion(r.value.x, 0, 0, r.value.w)); var sw = math.mul(r, math.conjugate(tw)); o = math.mul(sw, math.slerp(quaternion.identity, tw, keep)); }
        static quaternion Only(quaternion r, float k) { var tw = math.normalizesafe(new quaternion(r.value.x, 0, 0, r.value.w)); if (tw.value.w < 0) tw.value = -tw.value; return math.slerp(quaternion.identity, tw, k); }
    }

    [BurstCompile]
    public struct WriteJob : IJobParallelForTransform
    {
        [ReadOnly] public NativeArray<quaternion> local; [ReadOnly] public NativeArray<float3> hips; [ReadOnly] public NativeArray<Pose> poses;
        public void Execute(int i, TransformAccess t) { int b = i / Rig.Count, k = i - b * Rig.Count; if (poses[b].alive == 0 || !t.isValid || k == Rig.EyeL || k == Rig.EyeR) return; if (k == 0) t.SetLocalPositionAndRotation(hips[b], local[i]); else t.localRotation = local[i]; }
    }
}
