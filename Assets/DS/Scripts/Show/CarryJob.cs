using System.Collections.Generic;
using DS.Sim;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // Load-in. One case, ninety kilos, from the trailer to the stage, by the way this house really has: the door, the yard, the stairs. You push; somebody you met four minutes ago is on the other end.
    public partial class CarryJob : Job
    {
        public override string Title => Say.T("Load-in", "Le load-in"); static readonly (string n, string en, string fr, float kg)[] Cases = { ("Case_Drums", "Drums, one.", "Batterie, une.", 95), ("Case_Trunk", "Backline trunk. It bites.", "La malle backline. Elle mord.", 90), ("Case_Cable", "Cable. Heavier than it looks.", "Les câbles. Plus lourd que ça en a l'air.", 70), ("Case_Lights", "Lights. Don't drop Tom's babies.", "Les lumières. Ce sont les bébés de Tom.", 65), ("Case_Vault", "Guitars. Gently.", "Les guitares. Doucement.", 60) };
        static int turn; readonly List<Vector3> way = new List<Vector3>(); readonly List<float> far = new List<float>(); float total, s, v, tilt, drift, side, bangs, called = -9, stop, said = -9, wobble; int stairs, warned; Transform box, bow; float kg = 80; AudioSource roll; bool down; Vector3 lookAt; readonly List<Actor> folk = new List<Actor>(); float listAt; UnityEngine.UI.Image bar, bead; Role mate = Role.Stagehand; string stairSaid = "";

        protected override void Open()
        {
            var c = Cases[turn++ % Cases.Length]; kg = c.kg; Path(); if (way.Count < 2 || total < 6) { End(.6f); return; } box = Thing(c.n, way[0], Quaternion.identity).transform; roll = Sounds.It?.Loop("case_roll", box, 0); cam.fieldOfView = 66; pitch = 14; Tour.speed = 1.6f; lookAt = way[0]; s = 0; yaw = Dir(1.2f).eulerAngles.y; Speak(mate, c.en, c.fr, 2.4f); Tip("W: push    A/D: keep it straight, keep it level    Space: “Mind your backs!”    E: brake", "W : pousser    A/D : la tenir droite, la tenir à plat    Espace : « Chaud devant ! »    E : freiner");
            var t = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 128), new Vector2(330, 26), Dark, 2); bar = Box(t.transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(300, 4), new Color(1, 1, 1, .2f)); Box(t.transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(3, 14), Pale); bead = Slab(t.transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(16, 16), Warm, 4); Jobs.lift = 120;
        }
        // The nav mesh knows the way; the trailer stands behind the bus, the stage is the stage.
        void Path()
        {
            Vector3 from = cam.transform.position; foreach (var p in Spot.All) if (p.place == "street" && (p.only == "" || p.only.Contains("load"))) { from = p.transform.position; if (p.only.Contains("load")) break; } var to = Site.At(0, 0, 1.6f); if (NavMesh.SamplePosition(from, out var a, 2, -1)) from = a.position; if (NavMesh.SamplePosition(to, out var b, 2, -1)) to = b.position; var path = new NavMeshPath(); if (!NavMesh.CalculatePath(from, to, -1, path) || path.corners.Length < 2) return;
            for (int i = 0; i + 1 < path.corners.Length; i++) { var p = path.corners[i]; var q = path.corners[i + 1]; float d = Vector3.Distance(p, q); int n = Mathf.Max(1, Mathf.CeilToInt(d / .22f)); for (int k = 0; k < n; k++) { var x = Vector3.Lerp(p, q, k / (float)n); if (NavMesh.SamplePosition(x + Vector3.up * .1f, out var h, .9f, -1)) x.y = h.position.y; way.Add(x); } } way.Add(to);
            for (int r = 0; r < 3; r++) for (int i = 2; i + 2 < way.Count; i++) { var m = (way[i - 2] + way[i - 1] + way[i] + way[i + 1] + way[i + 2]) / 5; m.y = Mathf.Lerp(way[i].y, m.y, .7f); way[i] = m; } far.Add(0); for (int i = 1; i < way.Count; i++) far.Add(far[i - 1] + Vector3.Distance(way[i], way[i - 1])); total = far[far.Count - 1];
        }
        Vector3 At(float d) { d = Mathf.Clamp(d, 0, total - .01f); int lo = 0, hi = far.Count - 1; while (lo + 1 < hi) { int m = (lo + hi) / 2; if (far[m] <= d) lo = m; else hi = m; } return Vector3.Lerp(way[lo], way[hi], Mathf.InverseLerp(far[lo], far[hi], d)); }
        Quaternion Dir(float d) { var f = At(d + .7f) - At(d - .5f); f.y = 0; return f.sqrMagnitude < .001f ? Quaternion.Euler(0, yaw, 0) : Quaternion.LookRotation(f); }
        float Slope(float d) => (At(d + .55f).y - At(d - .55f).y) / 1.1f;

        protected override void Step(float dt)
        {
            if (box == null) return; Head(-9999, 9999, -25, 55); if (Time.time > listAt) { listAt = Time.time + .4f; folk.Clear(); foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.isActiveAndEnabled && a.who != null && !a.who.isPlayer && (a.transform.position - box.position).sqrMagnitude < 60) folk.Add(a); }
            float cs = s + 1.25f, slope = Slope(cs); bool steps = Mathf.Abs(slope) > .24f; float push = Mathf.Max(0, Paw.Move.y); bool brake = Paw.Hold || Paw.Move.y < -.3f; float top = steps ? .95f : 1.75f, want = brake ? 0 : push * top; if (steps && slope < 0 && !brake) want = Mathf.Max(want, .42f + tilt * tilt * .5f); v = Mathf.MoveTowards(v, want, dt * (brake ? 2.4f : want > v ? 1.5f * 80 / kg : .55f)); if (stop > 0) { stop -= dt; v = 0; }
            // people: they move if you say something, and look at you if you do not
            Actor near = null; float d0 = 9; var front = At(cs + 1.5f); foreach (var a in folk) { if (a == null) continue; float d = (a.transform.position - front).magnitude; if (d < d0) { d0 = d; near = a; } } bool blocked = near != null && d0 < 1.05f; if (Paw.Nod && Time.time - called > 1) { called = Time.time; Ev.Said?.Invoke(Tour.me, Say.T("Mind your backs!", "Chaud devant !"), 1.2f); foreach (var a in folk) if (a != null && (a.transform.position - front).magnitude < 5) a.Aside(Dir(cs) * (Vector3.Dot(a.transform.position - box.position, Dir(cs) * Vector3.right) > 0 ? Vector3.right : Vector3.left)); }
            if (blocked && v > .1f) { v = Mathf.Min(v, .15f); if (Time.time - said > 6) { said = Time.time; warned++; near.Look(cam.transform); if (near.who != null && Time.time - called > 3) Ev.Said?.Invoke(near.who, Say.T("Oi. Use your voice.", "Hé. Ça se dit, « chaud devant »."), 1.8f); } }
            // on the flat it wanders off, on the stairs it leans
            float noise = Mathf.PerlinNoise(t * .55f, 7) * 2 - 1, noise2 = Mathf.PerlinNoise(t * .9f, 31) * 2 - 1; float hand = Paw.Move.x; if (steps) { tilt += (noise * (.75f + v * 1.1f) + tilt * 1.05f + hand * 1.9f) * dt; if (stairSaid == "") { stairSaid = "x"; Speak(mate, slope < 0 ? "Stairs. I'm underneath, so be nice." : "Up. You push, I pull, nobody talks.", slope < 0 ? "Escalier. C'est moi qui suis dessous, alors sois sympa." : "On monte. Tu pousses, je tire, on parle pas.", 3); } stairs = 1; wobble += v * dt; if (wobble > .34f) { wobble = 0; Ev.SoundAt?.Invoke("step", At(s)); PlayAt("latch", box.position, .16f); } }
            else { tilt = Mathf.MoveTowards(tilt, 0, dt * 1.6f); drift += (noise2 * .72f * v + hand * .85f * Mathf.Min(1, v + .3f)) * dt; drift = Mathf.MoveTowards(drift, 0, dt * .04f); if (stairs == 1) { stairs = 2; stairSaid = ""; Speak(mate, bangs > 1 ? "...We're alive." : "Flat. Nice. You've done this.", bangs > 1 ? "...On est vivants." : "C'est plat. Pas mal. T'as déjà fait ça.", 2.2f); } if (Mathf.Abs(drift) > .42f) { drift = Mathf.Sign(drift) * .30f; bangs += .5f; v = 0; stop = .35f; Play("case_close", .5f); } }
            if (Mathf.Abs(tilt) > 1) { bangs++; tilt = -Mathf.Sign(tilt) * .25f; stop = 1.1f; Play("case_close", 1); if (Tour.me != null) Tour.me.body.back = Mathf.Max(.2f, Tour.me.body.back - .012f); if (Time.time - said > 2) { said = Time.time; Speak(mate, bangs < 2 ? "WHOA. Hold. Hold. Okay." : "My FOOT.", bangs < 2 ? "HOLÀ. Tiens. Tiens. C'est bon." : "Mon PIED.", 2); } }
            s += v * dt; if (roll != null) { roll.volume = steps ? 0 : Mathf.Clamp01(v / 1.6f) * .5f; roll.pitch = .85f + v * .12f; } float shown = steps ? tilt : drift / .42f; bead.rectTransform.anchoredPosition = new Vector2(Mathf.Clamp(shown, -1, 1) * 140, 0); bead.color = Mathf.Abs(shown) > .72f ? Bad : Mathf.Abs(shown) > .45f ? Warm : Good;
            var q = Dir(cs); var at = (At(cs - .45f) + At(cs + .45f)) / 2 + q * Vector3.right * drift; float lean = Mathf.Atan(slope) * Mathf.Rad2Deg; box.SetPositionAndRotation(at + Vector3.up * (.012f * Mathf.Abs(Mathf.Sin(s * 17)) * (steps ? 2 : .4f) + (steps ? .06f : 0)), q * Quaternion.Euler(-lean, 0, 0) * Quaternion.Euler(0, 0, -tilt * 17) * Quaternion.Euler(0, 90, 0));
            if (cs + .4f >= total) { Speak(mate, bangs < 1 ? "Down. On three. ...Good hands." : "Down. On three. Next one's yours too.", bangs < 1 ? "On pose. À trois. ...T'as de bonnes mains." : "On pose. À trois. La suivante est pour toi aussi.", 2.8f); Play("case_close", .6f); Like(mate, .05f, .12f - bangs * .02f, bangs < 1.5f ? "carried a case with me and never let go." : "dropped a case on my foot, and stayed for the next one."); End(Worth); }
        }
        protected override float Limit => 190; protected override float Worth => box == null ? .5f : Mathf.Clamp01((.62f + .38f * (s / Mathf.Max(1, total))) - bangs * .09f - warned * .04f) * Mathf.Clamp01(.35f + s / Mathf.Max(1, total));
        float lean = 1, shaded; protected override void View()
        {
            if (box == null) return; if (Time.time > shaded) { shaded = Time.time + .25f; Jobs.shade?.Invoke(box); } var q = Dir(s + .7f); float want = q.eulerAngles.y; if (Paw.Look.sqrMagnitude < .01f) yaw = Mathf.LerpAngle(yaw, want, 1 - Mathf.Exp(-Time.deltaTime * 2.6f)); float slope = Slope(s + .8f); if (Paw.Look.sqrMagnitude < .01f) pitch = Mathf.Lerp(pitch, slope < -.24f ? 26 : slope > .24f ? 2 : 15, Time.deltaTime * 1.8f); var feet = At(s); lookAt = Vector3.Lerp(lookAt, feet, 1 - Mathf.Exp(-Time.deltaTime * 14)); float b = Mathf.Sin(s * 8.2f) * .014f * Mathf.Min(1, v);
            Clear(lookAt + Vector3.up * 1.6f, .95f); // a gate or a corner between the eyes and the case: lean over it, do not look at the wall from inside
            var over = At(s + .75f) + Vector3.up * 1.42f; var eye = lookAt + Vector3.up * (1.60f + b); var d = eye - over; float far = d.magnitude; float room = far > .05f && Physics.SphereCast(over, .13f, d / far, out var hit, far, 1 << Layer.Ground | 1 << Layer.Prop | 1, QueryTriggerInteraction.Ignore) ? hit.distance / far : 1; lean = Mathf.MoveTowards(lean, room, Time.deltaTime * (room < lean ? 9 : 1.2f));
            cam.transform.SetPositionAndRotation(over + d * lean, Quaternion.Euler(pitch, yaw, tilt * 3));
        }
        protected override void Close() { if (roll != null) Destroy(roll.gameObject); if (Tour.me != null) Tour.me.last["load"] = Tour.world.t; }
    }
}
