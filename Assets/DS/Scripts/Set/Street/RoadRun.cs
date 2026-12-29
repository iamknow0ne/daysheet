using UnityEngine;

namespace DS
{
    // The road at night. The bus stands still and the country goes by: everything here moves past it and comes round again. Bus front: -X.
    public class RoadRun : MonoBehaviour
    {
        [System.Serializable] public class Loop { public Transform what; public float period = 100, speed = 1; [System.NonSerialized] public Vector3 home; }       // speed: times the bus's; 1 stands still in the world, 2.2 comes the other way
        public Loop[] loops; public float kmh = 92; public Transform[] blades; float way, v; [System.NonSerialized] public bool brisk;      /* somebody is at the wheel: the pedals answer, the hills keep out of it */ public static float Now;     // metres a second
        void OnEnable() { foreach (var l in loops) l.home = l.what.localPosition; v = kmh / 3.6f; way = Random.value * 5000; Move(); }
        void OnDisable() => Now = 0;

        void Update() { float hill = Mathf.PerlinNoise(Time.time * .02f, 4) - .5f; v = Mathf.MoveTowards(v, (kmh + (brisk ? 0 : hill * 14)) / 3.6f, Time.deltaTime * (brisk ? 7 : .4f)); Now = v; way += v * Time.deltaTime; Move(); if (blades != null) for (int i = 0; i < blades.Length; i++) blades[i].Rotate(0, 0, Time.deltaTime * (58 + i % 4 * 6), Space.Self); }
        void Move() { foreach (var l in loops) l.what.localPosition = l.home + new Vector3(Mathf.Repeat(way * l.speed, l.period), 0, 0); }
    }
}
