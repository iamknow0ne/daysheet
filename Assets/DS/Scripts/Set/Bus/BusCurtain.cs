using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    // The only door a musician owns. Slides along its rail; the cloth gathers as it goes.
    public class BusCurtain : MonoBehaviour, IUse
    {
        public BusBunk bunk; public MeshFilter cloth; public Mesh shut; public Vector3 grip; [Range(0, 1)] public float start; Mesh mine; Vector3[] a, b, na, nb, v, n; float at = -1, to; static readonly List<Vector3> second = new List<Vector3>();
        public float Open => Mathf.Max(at, 0);
        public string Prompt => to > .5f ? Say.T("Close the curtain", "Fermer le rideau") : Say.T("Open the curtain", "Ouvrir le rideau");
        public bool Can { get { if (bunk == null || bunk.spot == null) return true; var u = bunk.spot.user; return u == null || Tour.me == null || u == Tour.me; } }      // a closed curtain is a locked door
        public Vector3 Point => transform.TransformPoint(grip);
        public void Use() { Pull(to < .5f); }
        public void Pull(bool open) { float want = open ? 1 : 0; if (Mathf.Approximately(want, to)) return; to = want; Ev.SoundAt?.Invoke("curtain", Point); }
        public void Snap(float k) { to = k; Shape(k); }

        void Awake()
        {
            // the open position is kept in the spare channels of the mesh: 2 where a thread goes, 3 which way it faces
            a = shut.vertices; na = shut.normals; shut.GetUVs(2, second); b = second.ToArray(); shut.GetUVs(3, second); nb = second.ToArray(); v = new Vector3[a.Length]; n = new Vector3[a.Length]; mine = Instantiate(shut); mine.name = shut.name + " live"; mine.MarkDynamic(); cloth.sharedMesh = mine; to = start; Shape(start);
        }
        void OnDestroy() { if (mine != null) Destroy(mine); }
        void Update() { if (at != to) Shape(Mathf.MoveTowards(at, to, Time.deltaTime * Mathf.Lerp(.9f, 1.9f, Mathf.Sin(at * Mathf.PI)))); }

        void Shape(float k)
        {
            at = k; if (mine == null) { if (bunk != null) BusLight.open[bunk.number] = k; return; } float swing = Mathf.Sin(k * Mathf.PI) * .018f;
            for (int i = 0; i < v.Length; i++) { v[i] = Vector3.LerpUnclamped(a[i], b[i], k); v[i].z += swing * Mathf.Sin(a[i].x * 23); n[i] = Vector3.LerpUnclamped(na[i], nb[i], k); }
            mine.SetVertices(v); mine.SetNormals(n); mine.RecalculateBounds(); if (bunk != null) { BusLight.open[bunk.number] = k; if (bunk.gap != null) { bunk.gap.enabled = k > .02f; bunk.gap.intensity = k * 6; } } BusLight.Mark();
        }
    }
}
