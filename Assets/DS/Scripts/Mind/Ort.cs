using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;
using System.Text;

namespace DS.Brain
{
    // The dozen calls of ONNX Runtime's C interface that the voices need, taken from its function table (version 1.20, whose order never changes).
    // No managed wrapper: nothing for IL2CPP to strip, nothing to keep in step.
    public sealed class Ort : IDisposable
    {
        const CallingConvention C = CallingConvention.Cdecl;
#if UNITY_WEBGL && !UNITY_EDITOR
        static IntPtr OrtGetApiBase() => IntPtr.Zero;
#else
        [DllImport("onnxruntime", CallingConvention = C)] static extern IntPtr OrtGetApiBase();
#endif
        [UnmanagedFunctionPointer(C)] delegate IntPtr GetApi(uint version);
        [UnmanagedFunctionPointer(C)] delegate IntPtr Message(IntPtr status);
        [UnmanagedFunctionPointer(C)] delegate IntPtr NewEnv(int level, byte[] name, out IntPtr env);
        [UnmanagedFunctionPointer(C)] delegate IntPtr NewOptions(out IntPtr options);
        [UnmanagedFunctionPointer(C)] delegate IntPtr SetInt(IntPtr options, int n);
        [UnmanagedFunctionPointer(C)] delegate IntPtr SetText(IntPtr options, byte[] key, byte[] value);
        [UnmanagedFunctionPointer(C)] delegate IntPtr NewSession(IntPtr env, byte[] path, IntPtr options, out IntPtr session);
        [UnmanagedFunctionPointer(C)] delegate IntPtr NewMemory(int allocator, int kind, out IntPtr info);
        [UnmanagedFunctionPointer(C)] delegate IntPtr NewTensor(IntPtr info, IntPtr data, UIntPtr bytes, long[] shape, UIntPtr rank, int type, out IntPtr value);
        [UnmanagedFunctionPointer(C)] delegate IntPtr RunIt(IntPtr session, IntPtr options, IntPtr[] inNames, IntPtr[] ins, UIntPtr n, IntPtr[] outNames, UIntPtr m, [In, Out] IntPtr[] outs);
        [UnmanagedFunctionPointer(C)] delegate IntPtr GetData(IntPtr value, out IntPtr data);
        [UnmanagedFunctionPointer(C)] delegate IntPtr GetInfo(IntPtr value, out IntPtr info);
        [UnmanagedFunctionPointer(C)] delegate IntPtr GetCount(IntPtr info, out UIntPtr n);
        [UnmanagedFunctionPointer(C)] delegate void Free(IntPtr p);

        readonly IntPtr api, env, options, memory; readonly Message message; readonly Free freeStatus, freeValue, freeInfo, freeSession; readonly NewSession newSession; readonly NewTensor newTensor; readonly RunIt run; readonly GetData getData; readonly GetInfo getInfo; readonly GetCount getCount;
        readonly List<IntPtr> sessions = new List<IntPtr>(); readonly Dictionary<string, IntPtr> names = new Dictionary<string, IntPtr>();

        T Fn<T>(int i) where T : Delegate => Marshal.GetDelegateForFunctionPointer<T>(Marshal.ReadIntPtr(api, i * IntPtr.Size));

        public Ort(int threads)
        {
            api = Marshal.GetDelegateForFunctionPointer<GetApi>(Marshal.ReadIntPtr(OrtGetApiBase()))(20); if (api == IntPtr.Zero) throw new Exception("onnxruntime is older than 1.20");
            message = Fn<Message>(2); freeStatus = Fn<Free>(93); newSession = Fn<NewSession>(7); run = Fn<RunIt>(9); newTensor = Fn<NewTensor>(49); getData = Fn<GetData>(51); getCount = Fn<GetCount>(64); getInfo = Fn<GetInfo>(65); freeSession = Fn<Free>(95); freeValue = Fn<Free>(96); freeInfo = Fn<Free>(99);
            Ok(Fn<NewEnv>(3)(3, Z("ds"), out env)); Ok(Fn<NewOptions>(10)(out options)); Ok(Fn<SetInt>(23)(options, 99)); Ok(Fn<SetInt>(24)(options, threads)); Ok(Fn<SetInt>(25)(options, 1)); Ok(Fn<SetText>(130)(options, Z("session.intra_op.allow_spinning"), Z("0")));      // waiting threads sleep: the picture needs those cores
            Ok(Fn<NewMemory>(69)(1, 0, out memory));
        }

        static byte[] Z(string s) => Encoding.UTF8.GetBytes(s + "\0");
        void Ok(IntPtr status) { if (status == IntPtr.Zero) return; var s = Marshal.PtrToStringAnsi(message(status)); freeStatus(status); throw new Exception(s); }
        IntPtr Name(string s) { if (names.TryGetValue(s, out var p)) return p; var b = Z(s); p = Marshal.AllocHGlobal(b.Length); Marshal.Copy(b, 0, p, b.Length); return names[s] = p; }

        public IntPtr Load(string path) { Ok(newSession(env, Z(path), options, out var s)); sessions.Add(s); return s; }

        public struct In { public string name; public Array data; public long[] shape; public In(string name, Array data, params long[] shape) { this.name = name; this.data = data; this.shape = shape; } }

        // Runs a network that has one interesting output of floats.
        public float[] Run(IntPtr session, string output, params In[] ins)
        {
            int n = ins.Length; var pins = new GCHandle[n]; var values = new IntPtr[n]; var inNames = new IntPtr[n]; var outs = new IntPtr[1];
            try
            {
                for (int i = 0; i < n; i++)
                {
                    var a = ins[i]; bool whole = a.data is long[]; pins[i] = GCHandle.Alloc(a.data, GCHandleType.Pinned); inNames[i] = Name(a.name);
                    Ok(newTensor(memory, pins[i].AddrOfPinnedObject(), (UIntPtr)(ulong)(a.data.Length * (whole ? 8L : 4L)), a.shape, (UIntPtr)(uint)a.shape.Length, whole ? 7 : 1, out values[i]));
                }
                Ok(run(session, IntPtr.Zero, inNames, values, (UIntPtr)(uint)n, new[] { Name(output) }, (UIntPtr)1u, outs));
                Ok(getInfo(outs[0], out var info)); var got = getCount(info, out var count); freeInfo(info); Ok(got); Ok(getData(outs[0], out var data));
                var r = new float[(int)(ulong)count]; Marshal.Copy(data, r, 0, r.Length); return r;
            }
            finally { foreach (var v in values) if (v != IntPtr.Zero) freeValue(v); if (outs[0] != IntPtr.Zero) freeValue(outs[0]); foreach (var p in pins) if (p.IsAllocated) p.Free(); }
        }

        public void Dispose()
        {
            foreach (var s in sessions) freeSession(s); sessions.Clear(); foreach (var p in names.Values) Marshal.FreeHGlobal(p); names.Clear();
            Fn<Free>(94)(memory); Fn<Free>(100)(options); Fn<Free>(92)(env);
        }
    }
}
