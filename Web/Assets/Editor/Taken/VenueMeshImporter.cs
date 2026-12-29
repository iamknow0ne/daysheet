using System;
using System.IO;
using System.Text;
using UnityEditor.AssetImporters;
using UnityEngine;
using UnityEngine.Rendering;

namespace DS.Ed
{
    // Reads the meshes that Tools/Venue/kit.py writes. The main asset is the list of meshes as text; the meshes hang below it.
    [ScriptedImporter(4, "dsm")]
    public class VenueMeshImporter : ScriptedImporter
    {
        [Serializable] public class Sub { public string mat; public int start, count; }
        [Serializable] public class One { public string name; public int verts, idx; public long at; public Sub[] subs; }
        [Serializable] public class Head { public One[] meshes; }

        public override void OnImportAsset(AssetImportContext ctx)
        {
            var b = File.ReadAllBytes(ctx.assetPath); int n = BitConverter.ToInt32(b, 4); string js = Encoding.UTF8.GetString(b, 8, n); var head = JsonUtility.FromJson<Head>(js); var main = new TextAsset(js) { name = Path.GetFileNameWithoutExtension(ctx.assetPath) };
            ctx.AddObjectToAsset("list", main); ctx.SetMainObject(main);
            foreach (var o in head.meshes) ctx.AddObjectToAsset(o.name, Read(b, 8 + n + o.at, o));
        }

        static Mesh Read(byte[] b, long at, One o)
        {
            var v = new Vector3[o.verts]; var nn = new Vector3[o.verts]; var uv = new Vector2[o.verts]; var idx = new int[o.idx]; int p = (int)at;
            float F() { float f = BitConverter.ToSingle(b, p); p += 4; return f; }
            for (int i = 0; i < o.verts; i++) v[i] = new Vector3(F(), F(), F()); for (int i = 0; i < o.verts; i++) nn[i] = new Vector3(F(), F(), F()); for (int i = 0; i < o.verts; i++) uv[i] = new Vector2(F(), F());
            Buffer.BlockCopy(b, p, idx, 0, o.idx * 4);
            var m = new Mesh { name = o.name, indexFormat = o.verts > 65000 ? IndexFormat.UInt32 : IndexFormat.UInt16 }; m.vertices = v; m.normals = nn; m.uv = uv; m.subMeshCount = o.subs.Length;
            for (int s = 0; s < o.subs.Length; s++) { var t = new int[o.subs[s].count]; Array.Copy(idx, o.subs[s].start, t, 0, t.Length); m.SetTriangles(t, s, false); }
            m.RecalculateBounds(); m.RecalculateTangents(); return m;
        }
    }
}
