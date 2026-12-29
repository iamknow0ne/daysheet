using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    // People are lit by the room they are in, not by the open sky: their light changes when they step in or out. And whoever is right in front of the eye is not drawn.
    public class Indoors : MonoBehaviour
    {
        static readonly Bounds bus = Box(-23.1f, -8.9f, -.3f, 4.1f, -4.75f, -2.05f); float next; int turn; readonly HashSet<Actor> gone = new HashSet<Actor>();
        static Bounds Box(float x0, float x1, float y0, float y1, float z0, float z1) { var b = new Bounds(); b.SetMinMax(new Vector3(x0, y0, z0), new Vector3(x1, y1, z1)); return b; }
        static uint Light(Vector3 p) { if (bus.Contains(p)) return Daylight.BusBodies; var s = Site.Now; if (s != null && s.indoor != null) foreach (var b in s.indoor) if (b.Contains(p)) return Daylight.HallBodies; return Daylight.Outside; }

        void Awake() => Jobs.shade = t => { if (t != null) Daylight.Dress(t, Light(t.position + Vector3.up * .5f)); };
        void Update()
        {
            if (Tour.world == null || Time.time < next) return; next = Time.time + .4f; turn++;
            foreach (var a in Lives.It.bodies.Values) Look(a); Look(Pilot.It.body);
        }
        // Clothes and instruments arrive late, so those inside are looked over again every few seconds.
        void Look(Actor a)
        {
            if (a == null || !a.isActiveAndEnabled) return; var r = a.GetComponentInChildren<SkinnedMeshRenderer>(true); if (r == null) return;
            uint want = Light(a.transform.position + Vector3.up * .3f); if (r.renderingLayerMask != want || want != Daylight.Outside && turn % 8 == 0) Daylight.Dress(a.transform, want);
        }

        // Nose to nose there is nothing to see but the inside of somebody's hair.
        void LateUpdate()
        {
            if (Tour.world == null || Jobs.Now != null) return; var eye = Pilot.It.cam.position;
            foreach (var a in Lives.It.bodies.Values)
            {
                if (a.head == null) continue; float d = (a.head.position + Vector3.up * .06f - eye).sqrMagnitude; bool hid = gone.Contains(a);
                if (!hid && a.isActiveAndEnabled && d < .30f * .30f) { a.Show(false); gone.Add(a); } else if (hid && d > .36f * .36f) { a.Show(true); gone.Remove(a); }
            }
        }
    }
}
