using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // Gives the people of the simulation their bodies: who stands where, who walks, who talks to whom.
    public class Lives : MonoBehaviour
    {
        public static Lives It; public readonly Dictionary<string, Actor> bodies = new Dictionary<string, Actor>(); readonly Dictionary<string, Spot> at = new Dictionary<string, Spot>(); readonly HashSet<string> gone = new HashSet<string>();
        World w; float carry; readonly List<(float when, System.Action what)> soon = new List<(float, System.Action)>();

        void Awake() => It = this;
        public void Begin(World world)
        {
            w = world; w.embodied = true; w.footMinute = Tour.secondsPerMinute; w.Moved += Set_Off; w.Began += Settle; w.Chatted += Chat;
            foreach (var p in w.people.Values) if (!p.isPlayer) { var a = Body(p); bodies[p.id] = a; Snap(p); }
        }
        void OnDestroy() { if (w == null) return; w.Moved -= Set_Off; w.Began -= Settle; w.Chatted -= Chat; }

        Actor Body(Person p) { var a = Make.Body != null ? Make.Body(p, transform) : null; if (a == null) a = StandIn.New(p, transform); a.who = p; a.name = p.Short; return a; }
        public Actor Of(Person p) => p != null && bodies.TryGetValue(p.id, out var a) ? a : p != null && p.isPlayer ? Pilot.It.body : null;

        void Update()
        {
            // While somebody waits for your answer, the day waits too.
            if (w == null || Tour.paused || Sites.Between) return; bool asked = Tour.road.story.now != null; carry += Time.deltaTime * (asked ? .2f : Tour.speed) / Tour.secondsPerMinute; int n = Mathf.Min((int)carry, 40); carry -= n;
            for (int i = 0; i < n; i++) { Tour.road.Step(); Doings.Tick(); Flow.It?.Minute(); if (Doings.Now == null && Tour.speed > 1 && Flow.It != null && !Flow.It.waiting) Tour.speed = 1; }
            foreach (var p in w.people.Values) if (!p.isPlayer && !bodies.ContainsKey(p.id)) { var n_ = Body(p); bodies[p.id] = n_; n_.gameObject.SetActive(p.here); if (p.here) Snap(p); break; }      /* the crew of the next house, one a frame */
            foreach (var p in w.people.Values) if (!p.isPlayer && bodies.TryGetValue(p.id, out var a) && a.gameObject.activeSelf != p.here) { a.gameObject.SetActive(p.here); if (p.here) Snap(p); else Leave(p); }
            for (int i = soon.Count - 1; i >= 0; i--) if (Time.time >= soon[i].when) { var s = soon[i]; soon.RemoveAt(i); s.what(); }
        }

        // Somebody decided to go somewhere: find them a free spot there and walk.
        void Set_Off(Person p, string from)
        {
            if (p.isPlayer || !bodies.TryGetValue(p.id, out var a) || !p.here) return; var s = Free(p, p.heading); Leave(p);
            if (s == null)
            {   // somewhere that cannot be seen from here: in town, up in a hotel room
                if (Has(p.heading)) { w.Arrived(p); return; } var e = Door(p.heading); if (e == null || gone.Contains(p.id) || Tour.speed > 5 && !Near(a.transform.position)) { Hide(p, a); w.Arrived(p); return; } string to = p.heading;
                a.Go(e.transform.position, e.transform.rotation, () => { if (p.heading != to) return; Hide(p, a); w.Arrived(p); }); return;
            }
            Hold(p, s); if (gone.Contains(p.id)) { var e = Door(from); if (e != null) Put(a, e); } if (Tour.speed > 5 && !Near(a.transform.position) && !Near(s.transform.position)) { Put(a, s); w.Arrived(p); return; }        // out of sight, the day may cut corners
            if (s.pose == "lie") { a.Go(Pilot.Beside(s), Quaternion.LookRotation(s.transform.right), () => { if (at.TryGetValue(p.id, out var mine) && mine == s) Put(a, s); if (p.heading == s.place) w.Arrived(p); }); return; }      // to the alley, and then up into it
            a.Go(s.transform.position, s.transform.rotation, () => { if (p.heading == s.place) w.Arrived(p); });
        }

        void Settle(Person p)
        {
            if (p.isPlayer || !bodies.TryGetValue(p.id, out var a) || !p.here) return; at.TryGetValue(p.id, out var s);
            if (s == null || s.place != p.place || !Suits(s, p)) { var o = Free(p, p.place); if (o != null) { Leave(p); Hold(p, o); if (s != null && s.place == p.place) { a.Go(o.transform.position, o.transform.rotation, () => a.Pose(o.pose, p.act)); return; } Put(a, o); s = o; } }
            a.Pose(s != null ? s.pose : p.pose, p.act); a.Feel(Face(p)); a.Look(s != null ? s.look : null);
        }

        // Another town: every place is another place now.
        // Those whose house we have left are taken off the stage, or every town would leave ten bodies behind.
        public void Bury() { foreach (var id in bodies.Keys.Where(k => !w.people.ContainsKey(k)).ToList()) { if (bodies[id] != null) Destroy(bodies[id].gameObject); bodies.Remove(id); gone.Remove(id); if (at.TryGetValue(id, out var s)) { if (s != null) s.user = null; at.Remove(id); } } }
        public void Rehome() { foreach (var s in at.Values) if (s != null) s.user = null; at.Clear(); Bury(); foreach (var p in w.people.Values) { if (p.isPlayer || !p.here) continue; if (p.heading != null) { p.place = p.heading; p.heading = null; } if (bodies.ContainsKey(p.id)) Snap(p); } }

        static bool Has(string place) => Spot.All.Any(s => s.place == place);
        // Where somebody goes who leaves what we can see, and where they come back from.
        static Spot Door(string place) => (place != null && place.StartsWith("hotel_room") ? Spot.All.FirstOrDefault(s => s.place == "hotel_room") : null) ?? Spot.All.FirstOrDefault(s => s.place == "corner") ?? Spot.All.Where(s => s.place == "street" && s.pose == "stand").OrderByDescending(s => (s.transform.position - new Vector3(-16, 0, -3)).sqrMagnitude).FirstOrDefault();
        void Hide(Person p, Actor a) { Leave(p); gone.Add(p.id); a.Pose("stand", "idle"); var n = a.GetComponent<NavMeshAgent>(); if (n != null) n.enabled = false; a.transform.position = new Vector3(0, -300, 0); }

        public void Snap(Person p)
        {
            var s = Free(p, p.place); Leave(p); if (!bodies.TryGetValue(p.id, out var a)) return;
            if (s == null) { var l = Spot.All.Where(x => x.place == p.place && x.pose == "stand").ToList(); if (l.Count == 0) { Hide(p, a); return; } var any = l[Random.Range(0, l.Count)]; Put(a, any); if (NavMesh.SamplePosition(any.transform.position + Quaternion.Euler(0, Random.value * 360, 0) * Vector3.forward * .7f, out var h, .6f, -1)) a.transform.position = h.position; a.Pose("stand", p.act); return; } Hold(p, s); Put(a, s); a.Pose(s.pose, p.act); a.Feel(Face(p)); }
        void Put(Actor a, Spot s) { if (a.who != null) gone.Remove(a.who.id); var n = a.GetComponent<NavMeshAgent>(); if (n != null && n.enabled && n.isOnNavMesh) n.Warp(s.transform.position); a.transform.SetPositionAndRotation(s.transform.position, s.transform.rotation); }
        void Hold(Person p, Spot s) { at[p.id] = s; s.user = p; } void Leave(Person p) { if (at.TryGetValue(p.id, out var s) && s != null && s.user == p) s.user = null; at.Remove(p.id); }
        bool Near(Vector3 v) => (v - Pilot.It.transform.position).sqrMagnitude < 22 * 22;
        static bool Suits(Spot s, Person p) => (s.only == "" || System.Array.IndexOf(s.only.Split(' '), p.act) >= 0) && (s.pose == p.pose || !(p.pose == "lie" || s.pose == "lie"));

        // The best free spot in a place: made for this act, right pose, then near the people they like.
        Spot Free(Person p, string place)
        {
            Spot best = null; float top = float.MinValue; int bunk = 0;
            foreach (var s in Spot.All)
            {
                if (s.place != place) continue; if (s.pose == "lie") { if (bunk++ == p.bunk) return s; continue; }
                if (s.user != null && s.user != p) continue; float v = Random.value * .5f; var only = s.only == "" ? null : s.only.Split(' '); int part = only == null ? -1 : System.Array.FindIndex(Parts, x => System.Array.IndexOf(only, x) >= 0); if (part >= 0 && part != (int)p.role) continue;       // the drum stool is the drummer's
                if (only != null) v += System.Array.IndexOf(only, p.act) >= 0 ? 4 : -6; if (part >= 0) v += 3; if (s.pose == p.pose) v += 2; if (!p.isPlayer && (s.transform.position - Pilot.It.transform.position).sqrMagnitude < .4f) v -= 9;
                if (v > top) { top = v; best = s; }
            }
            return best;
        }

        static readonly string[] Parts = { "vocals", "lead", "rhythm", "bass", "drums" };       // as in Role
        // Where you play from: your own mark on the stage.
        public static Spot Mark(Person p) => Spot.All.FirstOrDefault(s => s.place == "stage" && (int)p.role < Parts.Length && System.Array.IndexOf(s.only.Split(' '), Parts[(int)p.role]) >= 0);

        static string Face(Person p) => p.act == "sleep" || p.act == "nap" ? "neutral" : p.mood < .28f ? "sad" : p[Need.Sleep] > .7f ? "tired" : p.mood < .42f ? "annoyed" : Acts.All.TryGetValue(p.act, out var a) && a.work ? "focus" : p.mood > .74f ? "smile" : "neutral";

        // Two of them talk. Within earshot the words matter; across the room it is only gestures.
        void Chat(Person a, Person b, Chat c)
        {
            var x = Of(a); var y = Of(b); if (x == null || y == null || !x.isActiveAndEnabled || !y.isActiveAndEnabled) return; x.Look(y.head); y.Look(x.head); string fa = c.kind == "row" ? "annoyed" : c.kind == "joke" && c.tone > .2f ? "laugh" : c.kind == "confide" ? "sad" : "neutral"; x.Feel(fa); y.Feel(c.kind == "joke" && c.tone > .2f ? "laugh" : fa);
            float far = Vector3.Distance(x.transform.position, Pilot.It.transform.position); string Walls(string id) { string z = w.places[id]?.zone; return z == "bus" || z == "home" ? z : ""; }      /* nobody is heard through the side of a bus, the door of a flat or a ceiling */ if (Tour.speed > 2 || far > 7 || Walls(a.place) != Walls(Tour.me.place) || Mathf.Abs(x.transform.position.y - Pilot.It.transform.position.y) > 2.2f || Tour.me.act == "sleep" || Mind.It == null || Jobs.Now != null) { x.Speak(3, null); After(3.2f, () => y.Speak(2, null)); After(9, () => { x.Look(null); y.Look(null); }); return; }
            Mind.It.Overhear(a, b, c, lines => { if (lines == null) return; float t = 0; for (int i = 0; i < lines.Length; i++) { var who = i % 2 == 0 ? a : b; var l = lines[i]; if (l == "") continue; float len = 1.1f + l.Length * .055f; After(t, () => { Ev.Said?.Invoke(who, l, len); Of(who)?.Speak(len, null); }); t += len + .35f; } After(t + 1, () => { x.Look(null); y.Look(null); }); });
        }
        public void After(float s, System.Action what) => soon.Add((Time.time + s, what));

        // Somebody comes over to you: a step or two closer, not into your face.
        public void Come(Person p, float near)
        {
            var a = Of(p); if (a == null || a.Walking) return; var me = Pilot.It.transform.position; var d = a.transform.position - me; d.y = 0; if (d.magnitude < near + .9f || d.magnitude > 14) return; at.TryGetValue(p.id, out var s); if (s != null && (s.pose == "sit" || s.pose == "lie")) return;
            var to = me + d.normalized * near; if (NavMesh.SamplePosition(to, out var h, 1, -1)) a.Go(h.position, Quaternion.LookRotation(-d), () => a.Look(Pilot.It.cam));
        }

        // Skipping time: the simulation runs on without bodies, then everybody is where life has put them.
        public void Skip(int minutes) { w.embodied = false; for (int i = 0; i < minutes; i++) { Tour.road.Step(); Flow.It?.Minute(); } foreach (var p in w.people.Values) if (p.heading != null) { p.place = p.heading; p.heading = null; } w.embodied = true; foreach (var p in w.people.Values.Where(p => !p.isPlayer && p.here)) { if (bodies.TryGetValue(p.id, out var a)) a.gameObject.SetActive(true); Snap(p); } }
    }

    // A plain grey figure, until Cast has made the real one.
    public class StandIn : Actor
    {
        NavMeshAgent nav; System.Action done; Quaternion face; bool going; Transform shape; public override bool Walking => going;
        public static Actor New(Person p, Transform parent)
        {
            var g = new GameObject(p.Short); g.transform.SetParent(parent); g.layer = Layer.Actor; var a = g.AddComponent<StandIn>(); a.shape = GameObject.CreatePrimitive(PrimitiveType.Capsule).transform; Destroy(a.shape.GetComponent<Collider>()); a.shape.SetParent(g.transform); var c = g.AddComponent<CapsuleCollider>(); c.radius = .24f; c.height = p.look.height; c.center = Vector3.up * p.look.height / 2; c.isTrigger = true;
            a.head = new GameObject("head").transform; a.head.SetParent(g.transform); a.nav = g.AddComponent<NavMeshAgent>(); a.nav.radius = .23f; a.nav.height = 1.6f; a.nav.speed = 1.35f; a.nav.angularSpeed = 300; a.nav.obstacleAvoidanceType = ObstacleAvoidanceType.LowQualityObstacleAvoidance; a.nav.avoidancePriority = Random.Range(30, 70); a.nav.enabled = false; a.who = p; a.Pose("stand", ""); return a;
        }
        public override void Go(Vector3 to, Quaternion f, System.Action arrived) { done = arrived; face = f; Pose("stand", "walk"); nav.enabled = true; if (!nav.isOnNavMesh && NavMesh.SamplePosition(transform.position, out var h, 2, -1)) nav.Warp(h.position); if (NavMesh.SamplePosition(to, out var e, 1.2f, -1)) to = e.position; if (!nav.isOnNavMesh || !nav.SetDestination(to)) { End(to); return; } goal = to; going = true; since = Time.time; }
        Vector3 goal; float since;
        void Update() { if (!going) return; if ((!nav.pathPending && nav.remainingDistance < .15f) || Time.time - since > 120) End(goal); }
        void End(Vector3 p) { going = false; nav.enabled = false; transform.SetPositionAndRotation(p, face); done?.Invoke(); }
        public override void Pose(string pose, string act) { float h = who.look.height; bool lie = pose == "lie", sit = pose == "sit"; float s = lie ? h : sit ? .9f : h; shape.localScale = new Vector3(.4f, s / 2, .3f); shape.localPosition = lie ? new Vector3(0, .2f, -h / 2) : new Vector3(0, s / 2 + (sit ? .35f : 0), 0); shape.localRotation = lie ? Quaternion.Euler(90, 0, 0) : Quaternion.identity; head.localPosition = lie ? new Vector3(0, .25f, 0) : new Vector3(0, sit ? 1.17f : h - .12f, 0); }
        public override void Look(Transform at) { } public override void Speak(float seconds, AudioSource voice) { } public override void Feel(string f) { } public override void Show(bool v) { shape.gameObject.SetActive(v); }
    }
}
