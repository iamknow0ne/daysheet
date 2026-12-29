using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // The visible person: skeleton, meshes and eyes, with nothing that thinks or moves. Human adds the life.
    public class Puppet
    {
        public readonly Look look; public readonly GameObject root; public readonly Transform[] bone = new Transform[Rig.Count]; public SkinnedMeshRenderer face, body; public Renderer hair; public Transform eyeL, eyeR; public Shape shape; public Material skin; Maker.Cloth cloth; readonly System.Collections.Generic.List<Object> mine = new System.Collections.Generic.List<Object>();

        public Puppet(Look l, Transform parent)
        {
            look = l; Maker.Ready(); root = new GameObject("body"); root.transform.SetParent(parent, false); for (int i = 0; i < Rig.Count; i++) { bone[i] = new GameObject(Rig.Names[i]).transform; bone[i].SetParent(Rig.Parent[i] < 0 ? root.transform : bone[Rig.Parent[i]], false); }
        }
        public void Cut() => cloth = Maker.Cut(look);      // any thread
        public bool Done => face;

        public void Sew(int layer = Layer.Actor)
        {
            shape = cloth.shape; for (int i = 0; i < Rig.Count; i++) { int p = Rig.Parent[i]; bone[i].localPosition = shape.offset[i]; bone[i].localScale = Vector3.one; bone[i].localRotation = p < 0 ? shape.bind[i] : Quaternion.Inverse(shape.bind[p]) * shape.bind[i]; }
            face = Skinned("face", cloth.face, .12f); body = Skinned("clothes", cloth.body, 0); if (cloth.hair.pos.Count > 0) { if (cloth.hairRigid) { var m = Maker.Sew(cloth.hair, shape, look.hair, true); mine.Add(m); var g = Child("hair", bone[Rig.Head]); g.AddComponent<MeshFilter>().sharedMesh = m; hair = g.AddComponent<MeshRenderer>(); hair.sharedMaterials = Mats(cloth.hair); } else hair = Skinned("hair", cloth.hair, .1f); }
            eyeL = Eye(Rig.EyeL, shape.eyeL); eyeR = Eye(Rig.EyeR, shape.eyeR); foreach (var t in root.GetComponentsInChildren<Transform>(true)) t.gameObject.layer = layer; cloth = null;
        }
        GameObject Child(string n, Transform p) { var g = new GameObject(n); g.transform.SetParent(p, false); return g; }
        Material[] Mats(Maker.Buffers b) { var r = new Material[b.mats.Count]; for (int i = 0; i < r.Length; i++) { r[i] = Wardrobe.For(b.mats[i], look); if (Shared(b.mats[i])) continue; if (b.mats[i] == "skin") skin = skin ? r[i] = Same(r[i]) : r[i]; mine.Add(r[i]); } return r; }
        static bool Shared(string n) => n == "teeth" || n == "tongue";      // the same mouth for everybody: never destroyed with one person
        Material Same(Material m) { Object.DestroyImmediate(m); return skin; }
        SkinnedMeshRenderer Skinned(string n, Maker.Buffers b, float extra)
        {
            if (b.pos.Count == 0) return null; var m = Maker.Sew(b, shape, look.seed + " " + n, false); mine.Add(m); var g = Child(n, root.transform); var r = g.AddComponent<SkinnedMeshRenderer>(); r.sharedMesh = m; r.bones = bone; r.rootBone = bone[Rig.Hips]; r.sharedMaterials = Mats(b); r.quality = SkinQuality.Bone4; r.skinnedMotionVectors = true; r.localBounds = new Bounds(new Vector3(0, 0, 0), new Vector3(2.0f, 2.2f, 2.0f)); return r;
        }
        Transform Eye(int b, Vector3 middle)
        {
            var g = Child("eye", bone[b]); g.AddComponent<MeshFilter>().sharedMesh = Wardrobe.Ball(); var r = g.AddComponent<MeshRenderer>(); r.sharedMaterial = Wardrobe.Eye(look); r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off; float s = shape.eye * Wardrobe.BallSize; g.transform.localScale = Vector3.one * s;
            bone[b].localPosition = Quaternion.Inverse(shape.bind[Rig.Head]) * (middle - shape.joint[Rig.Head]); shape.offset[b] = bone[b].localPosition; g.transform.localPosition = new Vector3(0, 0, -Wardrobe.BallMiddle * s); return bone[b];
        }
        // how much detail: 0 at conversation distance, 3 across the hall
        int detail = -2; public void Detail(int l) { if (l == detail) return; detail = l; if (face) face.forceMeshLod = (short)l; if (body) body.forceMeshLod = (short)l; /* hair is cards: with fewer of them somebody is bald on one side */ if (hair) hair.forceMeshLod = 0; }
        public void Free() { foreach (var o in mine) if (o) Object.DestroyImmediate(o); mine.Clear(); if (root) Object.DestroyImmediate(root); }
        public void Set(string expression, float v) { int i = System.Array.FindIndex(Maker.Faces, f => f.n == expression); if (i >= 0 && face) face.SetBlendShapeWeight(i, v * 100); }
    }
}
