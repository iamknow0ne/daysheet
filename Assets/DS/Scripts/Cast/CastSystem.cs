using System.Collections.Generic;
using Unity.Collections;
using Unity.Jobs;
using Unity.Mathematics;
using UnityEngine;
using UnityEngine.Jobs;

namespace DS.Cast
{
    // Poses every body once per frame, all together, on worker threads, after the game has moved them. Also sews new people, one per frame.
    [DefaultExecutionOrder(5000)]
    public class CastSystem : MonoBehaviour
    {
        const int Max = 72, N = Rig.Count; static CastSystem me; static readonly Human[] who = new Human[Max]; static int top; static bool ready;
        static NativeArray<Pose> poses; static NativeArray<Lay> lays; static NativeArray<quaternion> local; static NativeArray<float3> hips, offsets; static NativeArray<Foot> feet; static NativeArray<int> parent; static NativeArray<float> masks; static NativeArray<Stride> strides; static NativeArray<Gaiting> gaits; static NativeArray<GaitOut> gaitOut; static NativeArray<quaternion> gq, gpq; static NativeArray<float3> goq, gow; static TransformAccessArray bones; public static readonly Queue<Human> sewing = new Queue<Human>(); public static float ms; static readonly System.Diagnostics.Stopwatch clock = new System.Diagnostics.Stopwatch();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Free(); me = null; top = 0; sewing.Clear(); for (int i = 0; i < Max; i++) who[i] = null; }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)] static void Hook() { Make.Body = Human.New; Make.Fan = Crowd.Fan; }

        public static void Wake() => Ready();     // it must run before the first person is finished, because it is what finishes them
        static void Ready()
        {
            if (!me && Application.isPlaying) { me = new GameObject("cast").AddComponent<CastSystem>(); DontDestroyOnLoad(me.gameObject); } if (ready) return; ready = true; Motions.Load(); Gaits.Load(); strides = new NativeArray<Stride>(Max, Allocator.Persistent); gaits = new NativeArray<Gaiting>(Max, Allocator.Persistent); gaitOut = new NativeArray<GaitOut>(Max, Allocator.Persistent); gq = new NativeArray<quaternion>(Max * Gaits.M, Allocator.Persistent); gpq = new NativeArray<quaternion>(Max * Gaits.M, Allocator.Persistent); goq = new NativeArray<float3>(Max * Gaits.M, Allocator.Persistent); gow = new NativeArray<float3>(Max * Gaits.M, Allocator.Persistent);
            poses = new NativeArray<Pose>(Max, Allocator.Persistent); lays = new NativeArray<Lay>(Max * PoseJob.MaxLayers, Allocator.Persistent); local = new NativeArray<quaternion>(Max * N, Allocator.Persistent); hips = new NativeArray<float3>(Max, Allocator.Persistent); offsets = new NativeArray<float3>(Max * N, Allocator.Persistent); feet = new NativeArray<Foot>(Max * 2, Allocator.Persistent); parent = new NativeArray<int>(Rig.Parent, Allocator.Persistent); bones = new TransformAccessArray(new Transform[Max * N], 6);
            masks = new NativeArray<float>(Mask.Count * N, Allocator.Persistent);
            for (int i = 0; i < N; i++) { bool leg = i == Rig.Hips || i >= Rig.ThighL, l = i >= Rig.L && i < Rig.R, r = i >= Rig.R && i < Rig.ThighL; float back = i == Rig.Spine ? .5f : i >= Rig.Neck && i <= Rig.EyeR ? .4f : 1; masks[Mask.All * N + i] = 1; masks[Mask.Upper * N + i] = leg ? 0 : back; masks[Mask.Legs * N + i] = leg ? 1 : 0; masks[Mask.ArmL * N + i] = l ? 1 : 0; masks[Mask.ArmR * N + i] = r ? 1 : 0; masks[Mask.Arms * N + i] = l || r ? 1 : 0; }
#if UNITY_EDITOR
            UnityEditor.AssemblyReloadEvents.beforeAssemblyReload -= Free; UnityEditor.AssemblyReloadEvents.beforeAssemblyReload += Free;
#endif
        }
        public static void Free() { if (!ready) return; ready = false; poses.Dispose(); lays.Dispose(); local.Dispose(); hips.Dispose(); offsets.Dispose(); feet.Dispose(); parent.Dispose(); masks.Dispose(); bones.Dispose(); strides.Dispose(); gaits.Dispose(); gaitOut.Dispose(); gq.Dispose(); gpq.Dispose(); goq.Dispose(); gow.Dispose(); Motions.Unload(); Gaits.Unload(); }
        void OnDestroy() { if (me == this) { me = null; Free(); } }

        public static int Join(Human h)
        {
            Ready(); int s = 0; while (s < Max && who[s]) s++; if (s == Max) { Debug.LogWarning("cast: too many bodies"); return -1; }
            who[s] = h; top = Mathf.Max(top, s + 1); for (int i = 0; i < N; i++) { bones[s * N + i] = h.puppet.bone[i]; offsets[s * N + i] = h.puppet.shape.offset[i]; local[s * N + i] = quaternion.identity; } feet[s * 2] = feet[s * 2 + 1] = default; poses[s] = default; gaits[s] = default; return s;
        }
        public static void Leave(Human h, int s) { if (!ready || s < 0 || who[s] != h) return; who[s] = null; poses[s] = default; for (int i = 0; i < N; i++) bones[s * N + i] = null; while (top > 0 && !who[top - 1]) top--; }
        public static void Lift(int s) { if (ready && s >= 0) feet[s * 2] = feet[s * 2 + 1] = default; }

        public static void Fresh(int s) { if (ready && s >= 0) { gaits[s] = default; feet[s * 2] = feet[s * 2 + 1] = default; } }      // put somewhere else: the last step means nothing here
        static Vector3 eye; public static bool Close(Vector3 v, float r) => !Application.isPlaying || (v - eye).sqrMagnitude < r * r;
        public static Gaiting Gait(int s) => ready && s >= 0 ? gaits[s] : default;

        void LateUpdate() { Crowd.Beat(); if (sewing.Count > 0 && sewing.Peek().TrySew()) sewing.Dequeue(); if (Time.deltaTime > 0) Step(Time.deltaTime); }

        public static void Step(float dt)
        {
            if (!ready || top == 0) return; clock.Restart(); var cam = Camera.main; if (cam) eye = cam.transform.position;
            for (int s = 0; s < top; s++) { var h = who[s]; var p = default(Pose); var g = default(Stride); if (h && h.Prepare(dt, ref p, ref g, lays.GetSubArray(s * PoseJob.MaxLayers, PoseJob.MaxLayers))) p.alive = 1; poses[s] = p; strides[s] = g; }
            var m = new MatchJob { skip = Res.browser ? 2 : 1, every = Res.browser ? .18f : .12f, X = Gaits.X, rot = Gaits.rot, hip = Gaits.hip, vel = Gaits.vel, down = Gaits.down, ranges = Gaits.ranges, first = Gaits.first, mu = Gaits.mu, sc = Gaits.sc, ask = strides, state = gaits, outs = gaitOut, q = gq, pq = gpq, oq = goq, ow = gow }.Schedule(top, 1);
            var j = new PoseJob { clips = Motions.clips, clipRot = Motions.rot, clipHips = Motions.hips, parent = parent, masks = masks, poses = poses, lays = lays, offsets = offsets, local = local, feet = feet, hips = hips, gaitRot = gq, gait = gaitOut, gaitBone = Gaits.bone }.Schedule(top, 2, m); new WriteJob { local = local, hips = hips, poses = poses }.Schedule(bones, j).Complete();
            for (int s = 0; s < top; s++) if (who[s]) who[s].After(dt); ms = Mathf.Lerp(ms, (float)clock.Elapsed.TotalMilliseconds, .1f);
        }
    }
}
