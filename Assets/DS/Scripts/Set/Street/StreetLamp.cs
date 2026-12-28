using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    // A sodium lamp on its bracket. Daylight switches them all.
    [ExecuteAlways]
    public class StreetLamp : MonoBehaviour
    {
        public static readonly List<StreetLamp> All = new List<StreetLamp>(); public static bool Fresh;     // false when a lamp has come or gone since they were last switched
        public UnityEngine.Light lamp; public Renderer bulb; public int slot; public Material lit, dark;
        public Vector3 Head => lamp != null ? lamp.transform.position : transform.position;
        void OnEnable() { All.Add(this); Fresh = false; } void OnDisable() { All.Remove(this); Fresh = false; }
        public void Light(bool on)
        {
            if (lamp != null) lamp.enabled = on; if (bulb == null || lit == null || dark == null) return;
            var m = bulb.sharedMaterials; if (slot < m.Length) { m[slot] = on ? lit : dark; bulb.sharedMaterials = m; }
        }
    }
}
