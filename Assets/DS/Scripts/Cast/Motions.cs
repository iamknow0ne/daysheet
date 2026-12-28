using System;
using System.Collections.Generic;
using System.Text;
using Unity.Collections;
using Unity.Mathematics;
using UnityEngine;

namespace DS.Cast
{
    public struct Clip { public int start, frames, loop; public float speed; public float Length => (loop == 1 ? frames : frames - 1) / 30f; }

    // All movements, as rotations on our skeleton. Baked by Tools/Cast/motion.py.
    public static class Motions
    {
        public static NativeArray<Clip> clips; public static NativeArray<quaternion> rot; public static NativeArray<float4> hips;   // hips: position in leg lengths, w = feet on the ground (1 left, 2 right)
        static readonly Dictionary<string, int> index = new Dictionary<string, int>(); public static bool Loaded => clips.IsCreated;

        public static void Load()
        {
            if (Loaded) return; index.Clear(); var b = Resources.Load<TextAsset>("Cast/motion").bytes; int n = BitConverter.ToInt32(b, 8), at = 12, frames = 0; clips = new NativeArray<Clip>(n, Allocator.Persistent); var from = new int[n];
            for (int i = 0; i < n; i++) { index[Encoding.ASCII.GetString(b, at, 24).TrimEnd('\0')] = i; clips[i] = new Clip { start = frames, frames = BitConverter.ToInt32(b, at + 24), loop = BitConverter.ToInt32(b, at + 28), speed = BitConverter.ToSingle(b, at + 32) }; from[i] = at + 40; int f = clips[i].frames; frames += f; at += 40 + f * 16 + f * Rig.Count * 8; }
            rot = new NativeArray<quaternion>(frames * Rig.Count, Allocator.Persistent, NativeArrayOptions.UninitializedMemory); hips = new NativeArray<float4>(frames, Allocator.Persistent, NativeArrayOptions.UninitializedMemory);
            for (int i = 0; i < n; i++)
            {
                var c = clips[i]; int p = from[i]; for (int f = 0; f < c.frames; f++, p += 16) hips[c.start + f] = new float4(BitConverter.ToSingle(b, p), BitConverter.ToSingle(b, p + 4), BitConverter.ToSingle(b, p + 8), BitConverter.ToSingle(b, p + 12));
                for (int k = 0; k < c.frames * Rig.Count; k++, p += 8) rot[c.start * Rig.Count + k] = math.normalize(new quaternion(BitConverter.ToInt16(b, p) / 32767f, BitConverter.ToInt16(b, p + 2) / 32767f, BitConverter.ToInt16(b, p + 4) / 32767f, BitConverter.ToInt16(b, p + 6) / 32767f));
            }
        }
        public static void Unload() { if (!Loaded) return; clips.Dispose(); rot.Dispose(); hips.Dispose(); }
        public static int Id(string name) { Load(); return index.TryGetValue(name, out int i) ? i : index["idle"]; }
    }
}
