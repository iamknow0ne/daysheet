using UnityEngine;

namespace DS
{
    // Small things you press: the flush, the hand dryer that does nothing, the kettle.
    public class VenueThing : MonoBehaviour, IUse
    {
        public string what, en, fr, sound; public float rest = 4; float until;
        public Vector3 Point => transform.position; public bool Can => Time.time > until; public string Prompt => Say.T(en, fr);
        public static event System.Action<string, Vector3> Used;                                       // for jokes and consequences elsewhere
        public void Use() { until = Time.time + rest; Ev.SoundAt?.Invoke(sound, transform.position); Used?.Invoke(what, transform.position); }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() => Used = null;
    }
}
