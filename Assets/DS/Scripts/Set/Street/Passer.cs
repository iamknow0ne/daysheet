using UnityEngine;

namespace DS
{
    // Something that comes by every few minutes on a straight line and is gone again: the yellow train on its viaduct, a tram, a goods train. Two of them with from and to swapped make two directions.
    public class Passer : MonoBehaviour
    {
        public Vector3 from, to; public float speed = 9, every = 150, first = 20, stopAt = -1, stop = 0;      // metres a second; seconds between two; stopAt: share of the way where it halts (a station), stop: how long
        public float nightEvery = 600;                                                                         // after one in the morning there are few
        public static Passer Near; public float Loud { get; private set; }                                    // for the sound: 0 far or away .. 1 right here
        float gone, wait, v; bool on, halted; Renderer[] all; Light[] lamps;
        void OnEnable() { all = GetComponentsInChildren<Renderer>(true); lamps = GetComponentsInChildren<Light>(true); wait = first; Show(false); }
        void Show(bool yes) { on = yes; foreach (var r in all) r.enabled = yes; foreach (var l in lamps) l.enabled = yes && Daylight.Night > .3f; if (!yes) { Loud = 0; if (Near == this) Near = null; } }
        void Update()
        {
            float dt = Time.deltaTime; if (!on) { if ((wait -= dt) > 0) return; gone = 0; v = speed; halted = false; transform.localPosition = from; transform.localRotation = Quaternion.LookRotation(to - from); Show(true); }
            float way = Vector3.Distance(from, to), halt = stopAt < 0 ? -1 : way * stopAt, left = halt - gone; float want = speed; if (halt > 0 && !halted && left < speed * speed / 1.8f) want = Mathf.Sqrt(Mathf.Max(.02f, 1.8f * Mathf.Max(0, left)));
            if (halt > 0 && !halted && left < .3f) { halted = true; v = 0; wait = stop; } if (halted && wait > 0) { wait -= dt; return; }
            v = Mathf.MoveTowards(v, want, dt * (want < v ? 4 : .9f)); gone += v * dt; transform.localPosition = Vector3.Lerp(from, to, gone / way);
            var c = Camera.main; if (c != null) { float d = Vector3.Distance(c.transform.position, transform.position); Loud = Mathf.Clamp01(1 - d / 90) * Mathf.Clamp01(v / speed); if (Near == null || Loud > Near.Loud) Near = this; }
            if (gone >= way) { bool late = Daylight.minute > 60 && Daylight.minute < 280; wait = (late ? nightEvery : every) * Random.Range(.7f, 1.3f); Show(false); }
        }
    }
}
