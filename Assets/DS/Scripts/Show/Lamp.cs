using UnityEngine;

namespace DS
{
    public enum LampKind { Head, Par, Bar, Blinder, Strobe }

    // One lamp: its body, where it points, what colour, how bright. The heads turn at the speed of a small real one.
    public class Lamp
    {
        public LampKind kind; public string group; public int index; public float side;       // -1 stage right wall, 1 left: across the stage as the room sees it
        public Transform body, pan, tilt; Renderer[] face; MaterialPropertyBlock mpb; float p, t; public Vector3 aim; public Color colour = Color.white; public float want, level, angle = 2.2f, peak = 260000, lens = .06f; public float lobes, speed = 230; static Transform eye; static readonly int Emit = Shader.PropertyToID("_EmissiveColor");

        public Lamp(LampKind k, string g, int i, float s, GameObject o)
        {
            kind = k; group = g; index = i; side = s; body = o.transform; pan = Find(body, "Pan"); tilt = pan != null ? Find(pan, "Tilt") : null; var l = Find(body, "Lens"); face = l != null ? l.GetComponents<Renderer>() : new Renderer[0]; mpb = new MaterialPropertyBlock();
            if (k == LampKind.Par) { angle = 14; peak = 9000; lens = .085f; } if (k == LampKind.Blinder) { angle = 30; peak = 26000; lens = .17f; } if (k == LampKind.Strobe) { angle = 45; peak = 60000; lens = .2f; } if (k == LampKind.Bar) { angle = 12; peak = 5000; lens = .04f; } aim = Site.In(body.position + body.forward * 4);
        }
        static Transform Find(Transform t, string n) { foreach (Transform c in t) { if (c.name == n) return c; var d = Find(c, n); if (d != null) return d; } return null; }
        public Vector3 Eye => tilt != null ? tilt.position + tilt.up * .101f : body.position + body.up * (kind == LampKind.Bar ? .1f : .2f) + body.forward * .05f;
        public Vector3 Home => Site.In(Eye);                                    // the same point as if the stage stood in La Maroquinerie: the show was written there, and aim is given in those terms
        public Vector3 Dir => tilt != null ? tilt.up : (Site.Out(aim) - Eye).normalized;

        public void Tick(float dt)
        {
            level = kind == LampKind.Strobe ? want : Mathf.MoveTowards(level, want, dt * (kind == LampKind.Blinder ? want > level ? 14 : 4.5f : 22));       // filament takes its time to die
            if (tilt != null)
            {
                var d = body.InverseTransformDirection((Site.Out(aim) - tilt.position).normalized); float wp = Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg, wt = Mathf.Acos(Mathf.Clamp(d.y, -1, 1)) * Mathf.Rad2Deg; float da = Mathf.DeltaAngle(p, wp); if (Mathf.Abs(da) > 95) { wp += 180; wt = -wt; }      // the short way round
                p = Mathf.MoveTowardsAngle(p, wp, dt * speed); t = Mathf.MoveTowards(t, wt, dt * speed * .8f); pan.localRotation = Quaternion.Euler(0, p, 0); tilt.localRotation = Quaternion.Euler(t, 0, 0);
            }
            else if (kind == LampKind.Par || kind == LampKind.Blinder) body.rotation = Quaternion.Slerp(body.rotation, Quaternion.LookRotation(Site.Out(aim) - body.position, body.up), dt * 6);
            // seen from the side a lens only glows; it blinds when it looks at you
            if (eye == null && Camera.main != null) eye = Camera.main.transform; float to = eye != null ? Mathf.Clamp01(Vector3.Dot(Dir, (eye.position - Eye).normalized)) : 0; float at = kind == LampKind.Head ? .03f + Mathf.Pow(to, 90) : kind == LampKind.Strobe || kind == LampKind.Blinder ? .15f + to : kind == LampKind.Par ? Mathf.Pow(to, 4) : .10f + Mathf.Pow(to, 6);
            float nits = kind == LampKind.Head ? 3000 : kind == LampKind.Par ? 700 : kind == LampKind.Bar ? 420 : kind == LampKind.Blinder ? 1900 : 2600; mpb.SetColor(Emit, colour.linear * (level * nits * at)); foreach (var f in face) f.SetPropertyBlock(mpb);
        }
    }
}
