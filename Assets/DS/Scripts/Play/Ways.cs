using UnityEngine;

namespace DS
{
    // The tight places of the bus: the stairs and the doors. One press and your legs do it; any step of your own takes over again.
    public class Ways : IUse
    {
        // where you have to be, where the words hang, where it leads: metres in the bus, x towards the tail, z towards the pavement
        readonly Vector3 at, sign, to; readonly float r; readonly string en, fr; Ways(string en, string fr, float r, Vector3 at, Vector3 sign, Vector3 to) { this.en = en; this.fr = fr; this.r = r; this.at = at; this.sign = sign; this.to = to; }
        float side = -1;      // which way you look when you are there
        const float Low = .36f, High = 2.22f; static Vector3 V(float x, float y, float z) => new Vector3(x, y, z);
        static readonly Ways[] all =
        {
            // from the bunks, and from the seats up front
            new Ways("Downstairs", "Descendre", 1.5f, V(-2.5f, High, 0), V(-3.75f, High + .55f, -.55f), V(-5.25f, Low, .30f)), new Ways("Downstairs", "Descendre", 1.6f, V(-4.9f, High, 0), V(-4.45f, High + .55f, -.62f), V(-5.25f, Low, .30f)),
            new Ways("Upstairs, to the bunks", "Monter aux couchettes", 1.05f, V(-5.15f, Low, -.25f), V(-4.7f, Low + 1.0f, -.58f), V(-2.7f, High, 0)),
            new Ways("Get off the bus", "Sortir du bus", 1.5f, V(-5.9f, Low, .45f), V(-6.0f, Low + 1.15f, 1.15f), V(-6.0f, .12f, 2.35f)) { side = 90 }, new Ways("Get off the bus", "Sortir du bus", 1.25f, V(.86f, Low, .5f), V(.86f, Low + 1.15f, 1.15f), V(.86f, .12f, 2.35f)) { side = 90 },
            new Ways("Get on the bus", "Monter dans le bus", 1.5f, V(-6.0f, .12f, 1.9f), V(-6.0f, 1.45f, 1.2f), V(-5.2f, Low, .30f)), new Ways("Get on the bus", "Monter dans le bus", 1.5f, V(.86f, .12f, 1.9f), V(.86f, 1.45f, 1.2f), V(.86f, Low, .45f)),
        };
        static Transform Bus => BusLight.It != null && BusLight.It.gameObject.activeInHierarchy ? BusLight.It.transform : null;
        public string Prompt => Say.T(en, fr); public bool Can => Bus != null; public Vector3 Point => Bus.TransformPoint(sign); bool known; public bool New => !known;      // the first time it is offered wherever you look: a stranger in a bus does not know where the stairs are
        public void Use() => Take(false); public void Take(bool walking) { foreach (var w in all) if (w.en == en) w.known = true; foreach (var d in Bus.GetComponentsInChildren<BusDoor>()) if (d.Shut && d.kind == "plug" && (d.Point - Point).magnitude < 1.6f) d.Go(1); Pilot.It.GoTo(Bus.TransformPoint(to), true, side < 0 ? (float?)null : Bus.eulerAngles.y + side, walking); }

        // Walking at the stairs is taking them: the first steps are too narrow to have to aim for.
        public static Ways Into(Vector3 feet, Vector3 go)
        {
            var b = Bus; if (b == null || RoadRun.Now > 1) return null; var q = b.InverseTransformPoint(feet); var d = b.InverseTransformDirection(go); d.y = 0; bool At(float x, float y, float z, float r, float tx, float tz) => Mathf.Abs(q.y - y) < .4f && new Vector2(q.x - x, q.z - z).magnitude < r && Vector3.Dot(d.normalized, new Vector3(tx - q.x, 0, tz - q.z).normalized) > .92f;
            return At(-3.4f, High, -.35f, .72f, -3.95f, -.60f) ? all[0] : At(-5.15f, Low, -.40f, .55f, -4.45f, -.58f) ? all[2] : null;
        }

        // The way you are standing at, if you look anything like in its direction.
        public static Ways Near(Vector3 feet, Vector3 eye, Vector3 dir, float least)
        {
            var b = Bus; if (b == null || RoadRun.Now > 1) return null; bool lost = least < -1; var q = b.InverseTransformPoint(feet); Ways best = null; foreach (var w in all) { var v = q - w.at; if (Mathf.Abs(v.y) > .5f || w.at.z > 1 != q.z > 1.15f) continue; v.y = 0; if (v.magnitude > (lost ? w.r + .4f : w.r) || lost && (w.known || w.at.z > 1 || w.en.StartsWith("Up"))) continue; var to = w.Point - eye; to.y *= .4f; var d = dir; d.y *= .4f; float k = Vector3.Dot(to.normalized, d.normalized); if (k > least) { least = k; best = w; } } return best;
        }
    }
}
