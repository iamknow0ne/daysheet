using System;
using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // The day from the player's side: waking up, where they are, what is about to happen, the show, the bus leaving with or without them.
    public class Flow : MonoBehaviour
    {
        public static Flow It; public bool waiting; public static event Action<Item> Called; int told = -1; string place; readonly Collider[] hits = new Collider[16]; float look;
        World W => Tour.world; Person Me => Tour.me;

        void Awake() => It = this;

        // A new tour: the character, the people, the first morning.
        public void NewTour(Person me, string band, int seed, Love love = null)
        {
            Sites.Load("paris");
            var road = Road.Start(seed, me, band, love); var w = road.w; Tour.road = road; Tour.Begin(w, me); w.embodied = false; int own = Craft.Wake(me.role), wake = own < 0 ? M.At("10:46") + new System.Random(seed).Next(0, 20) : own + new System.Random(seed).Next(0, 8);
            me.bunk = me.role == Role.Driver ? 15 : w.people.Values.Count(p => p.sleepsOnBus && p.role != Role.Driver) - 1; road.story.hold = true; while (w.Minute < wake) { me.act = "sleep"; me.place = "bus_bunks"; me.heading = null; me.until = w.t + 60; road.Step(); } me.until = w.t; road.story.hold = false;
            me[Need.Toilet] = .78f; me[Need.Water] = .6f; me[Need.Food] = .55f; me[Need.Wash] = .7f; me[Need.Sleep] = .34f; me.home.partnerMood = me.home.partner != null ? .3f : .7f; Bodies(); Wake();
        }

        // Back into a tour that was put down.
        public void Resume(Road r) { Tour.road = r; Tour.Begin(r.w, r.w.Player); foreach (var i in r.w.sheet.items) i.done = r.w.Minute > i.Start; bool lying = Me.place == "bus_bunks"; string to = Sites.For(r); There(to, () => { Sites.Load(to); Bodies(); if (lying) Wake(); else Drop(Me.place); }); }

        // Where a town has to be fetched (in a browser) the clock stands still until it is there. Everywhere else: at once.
        void There(string to, Action then) { if (Sites.Coming == null || to == Sites.Id) then(); else StartCoroutine(Fetched(to, then)); }
        System.Collections.IEnumerator Fetched(string to, Action then) { yield return Sites.Coming(to); then(); }

        // Puts the player down in a place, on their feet.
        public void Put(string id) => Drop(id);
        public void Put(Spot s) { if (s == null) return; var c = Pilot.It.GetComponent<CharacterController>(); c.enabled = false; Pilot.It.transform.position = s.transform.position + Vector3.up * .03f; Pilot.It.yaw = s.transform.eulerAngles.y; Pilot.It.pitch = 0; c.enabled = true; place = null; }
        void Drop(string id)
        {
            var s = Spot.All.Where(x => x.place == id && x.user == null && x.pose != "lie").OrderBy(x => Crowded(x) ? 1 : 0).ThenBy(x => x.pose == "stand" ? 0 : 1).FirstOrDefault() ?? Spot.All.Where(x => x.place == id && x.pose != "lie").OrderBy(x => x.pose == "stand" ? 0 : 1).FirstOrDefault() ?? Spot.All.FirstOrDefault(x => x.place == "street" || x.place == "home_hall"); var c = Pilot.It.GetComponent<CharacterController>();      /* no free place left: then between the others */
            if (s == null) { c.enabled = false; Pilot.It.transform.position = Aisle; c.enabled = true; place = null; Ev.Fade?.Invoke(0); return; } var at = s.transform.position;
            if (UnityEngine.AI.NavMesh.SamplePosition(at, out var h, 1.2f, -1)) at = h.position; c.enabled = false; Pilot.It.transform.position = at + Vector3.up * .03f; Pilot.It.yaw = s.transform.eulerAngles.y; c.enabled = true; place = null; Ev.Fade?.Invoke(0);
        }

        static readonly Vector3 Aisle = new Vector3(-19.4f, .33f, -3.4f);       // downstairs in the bus: there is always the bus
        static bool Crowded(Spot s) => Lives.It.bodies.Values.Any(a => a.isActiveAndEnabled && (a.transform.position - s.transform.position).sqrMagnitude < .6f);

        void Bodies()
        {
            foreach (var p in W.people.Values) if (p.heading != null) { p.place = p.heading; p.heading = null; }
            Lives.It.Begin(W); GetComponent<Tale>().Begin(Tour.road); Tour.road.Morning -= NextDay; Tour.road.Morning += NextDay; Tour.road.Leaves -= Off; Tour.road.Leaves += Off; Tour.road.Finished -= Over; Tour.road.Finished += Over; var pi = Pilot.It; pi.Fit(Me); if (Make.Body != null) { pi.body = Make.Body(Me, null); if (pi.body != null) { pi.body.who = Me; pi.body.Show(false); foreach (var c in pi.body.GetComponentsInChildren<Collider>()) c.enabled = false; } }
        }

        // Into the bunk, now: after a night at the wheel.
        public void Bunk() { Wake(); }

        // Eyes open, in the bunk, no idea which city this is.
        void Wake()
        {
            var bunks = Spot.All.Where(s => s.place == "bus_bunks" && s.pose == "lie").ToList(); Me.place = "bus_bunks"; Me.act = "idle"; Doings.Stop();
            if (bunks.Count > 0) Pilot.It.Take(bunks[Mathf.Clamp(Me.bunk, 0, bunks.Count - 1)], "lie"); else { var s = Spot.All.FirstOrDefault(); if (s != null) Pilot.It.transform.position = s.transform.position; }
            Ev.Fade?.Invoke(0); Ev.Entered?.Invoke("bus_bunks");
        }

        // Called by Lives after every minute of the day.
        public void Minute()
        {
            var w = W; if (w == null || w.sheet == null) return; Daylights(w);
            bool crew = !Craft.Plays(Me); string T(Item i) => i.title != "" && !(crew && i.who != null) ? i.title : crew && i.who != null && i.Wants(Me) ? Craft.Title(i, Me.role).In(Say.french) ?? "" : i.title;
            foreach (var i in w.sheet.items) if (!i.done && T(i) != "" && w.Minute >= i.Start) { i.done = true; if (i.title != "") Ev.Cue?.Invoke(i); if (i.Wants(Me)) Called?.Invoke(i); }
            var next = w.sheet.items.Where(i => i.Start > w.Minute && i.Wants(Me) && T(i) != "").OrderBy(i => i.Start).ThenBy(i => i.who == null ? 1 : 0).FirstOrDefault(); if (next != null && next.at != told && next.Start - w.Minute <= 10) { told = next.at; if (Me.place != next.place) Ev.Hint?.Invoke(T(next) + " " + M.Clock(next.Start), 5); }
            if (waiting && (next == null || next.Start - w.Minute <= 8)) Waiting(false);
        }
        static void Daylights(World w) => Hooks.Sky?.Invoke(w.Minute % 1440);

        // Five in the morning: another city. The bus has moved; you have not noticed.
        void NextDay(Stop s)
        {
            if (gone) { told = -1; string where = Sites.For(Tour.road); if (where != Sites.Id) There(where, () => { if (Sites.Load(where)) Lives.It.Rehome(); }); return; } if (Tour.road.After > 0) { told = -1; StartCoroutine(AtHome()); return; }
            Lives.It.Bury(); told = -1; string to = Sites.For(Tour.road); bool stay = Aboard && Tour.world.places["bus_bunks"] != null; if (stay) { bool stops = Sites.Id == "road" && to != "road"; Turn(to, null, stops ? Say.T("The bus has stopped.", "Le bus s'est arrêté.") : null); return; }      // the town changes around the bus while you are having a coffee in it
            if (turning != null) { StopCoroutine(turning); turning = null; } if (Doings.Now != null) Doings.Stop(); if (Pilot.It.seat != null) Pilot.It.Rise(); place = null; There(to, () => { if (Sites.Load(to)) Lives.It.Rehome();
            if (s.kind == "festival") { Wake(); Night(); Ev.Hint?.Invoke(Say.T("June. Somebody has slid a wristband under your curtain.", "Juin. Quelqu'un a glissé un bracelet sous ton rideau."), 6); return; }
            if (Me.place == "bus_bunks" || Tour.world.places["bus_bunks"] == null) Wake(); else if (Tour.world.places[Me.place] != null && Me.place != "street") Drop(Me.place); else Wake(); });
        }

        static bool Aboard { get { var p = Pilot.It.transform.position; return p.x < -8.5f && p.x > -23.5f && p.z < -1.95f && p.z > -4.9f; } }

        // The night: the bus pulls out, with you in it, one way or the other.
        void Off(bool fetched)
        {
            string to = Sites.For(Tour.road); if (!fetched && Aboard) { Turn(to, null, Asleep ? null : Say.T("The bus is moving.", "Le bus roule.")); return; } Jobs.Now?.Cancel(); if (Doings.Now != null) Doings.Stop(); if (Pilot.It.seat != null) Pilot.It.Rise();
            Turn(to, "bus_front", Say.T("Somebody came to get you. The whole bus had been waiting.", "Quelqu'un est venu te chercher. Tout le bus attendait."));
        }
        // Home. You arrive in front of your own door; every other morning there you simply wake up, when you wake up.
        static bool Mine => Sites.Id == "home"; bool gone; public bool Gone => gone;
        System.Collections.IEnumerator AtHome()
        {
            yield return null; bool first = !Mine; int late = W.t - W.Minute + (Tour.road.After == 1 ? M.At("10:20") : M.At("09:10") + new System.Random(W.t).Next(0, 50));
            if (!first) { if (Asleep) Doings.SleepTill(late, Pilot.It.seat); yield break; }
            gone = true; Ev.Fade?.Invoke(1); Jobs.Now?.Cancel(); if (Doings.Now != null) Doings.Stop(); if (Pilot.It.seat != null) Pilot.It.Rise(); yield return new WaitForSecondsRealtime(1.2f); string to = Sites.For(Tour.road); if (to != "home") { while (Ui.Busy) yield return null; Tour.road.chapter = 3; Ui.ShowLater(false); yield break; } if (Sites.Coming != null && to != Sites.Id) yield return Sites.Coming(to); if (Sites.Load(to)) Lives.It.Rehome(); yield return null;
            yield return Pass(late); while (Ui.Busy) yield return null; string at = Tour.road.chapter >= 3 ? "home_sofa" : "home_street"; place = null; Me.place = at; Drop(at); Ev.Fade?.Invoke(1); yield return new WaitForSecondsRealtime(.6f); gone = false; Ev.Fade?.Invoke(0); if (Tour.road.chapter < 3) Ev.Hint?.Invoke(Say.T("Your street. The bus has gone on without you.", "Ta rue. Le bus est reparti sans toi."), 6);
        }
        System.Collections.IEnumerator Pass(int until) { bool held = Tour.road.story.hold; Tour.road.story.hold = true; while (W.t < until) { Lives.It.Skip(Mathf.Min(30, until - W.t)); if (Tour.road.story.now != null) Tour.road.story.Leave(); yield return null; } Tour.road.story.hold = held; }

        // You leave before the end, or for two days because somebody at home needs you: the days go by without you in them.
        void Over(string how) { if (how == "later") { Lives.It.After(4, () => Ui.ShowLater()); return; } if (how == "home" && !gone) StartCoroutine(Away(Say.T("A train, then another one. You sleep through most of it.", "Un train, puis un autre. Tu dors presque tout du long."))); }
        System.Collections.IEnumerator Away(string line)
        {
            gone = true; yield return new WaitForSecondsRealtime(6); while (Ui.Busy) yield return null; Ev.Fade?.Invoke(1); Jobs.Now?.Cancel(); if (Doings.Now != null) Doings.Stop(); if (Pilot.It.seat != null) Pilot.It.Rise(); yield return new WaitForSecondsRealtime(1.2f); Ev.Hint?.Invoke(line, 6); yield return new WaitForSecondsRealtime(3);
            for (int i = 0; i < 24 * 6 && !Me.here; i++) yield return Pass(W.t + 60); gone = false; string to = Sites.For(Tour.road); if (Sites.Coming != null && to != Sites.Id) yield return Sites.Coming(to); if (Tour.road.After > 0) { yield return AtHome(); yield break; } if (Sites.Load(to)) Lives.It.Rehome(); Wake(); Ev.Hint?.Invoke(Say.T("Back in your bunk. Somebody had left the light on for you.", "De retour dans ta bannette. Quelqu'un avait laissé la lumière pour toi."), 5);
        }
        static bool Asleep => Doings.Now != null && Doings.Now.id == "sleep";

        // Another world outside: behind closed eyes if you sleep, in the blink of one if you do not.
        Coroutine turning; void Turn(string to, string put, string line) { if (turning != null) StopCoroutine(turning); if (to == Sites.Id && put == null) return; if (Asleep && put == null) { There(to, () => { if (Sites.Load(to)) Lives.It.Rehome(); }); return; } turning = StartCoroutine(Turning(to, put, line)); }
        System.Collections.IEnumerator Turning(string to, string put, string line)
        {
            Ev.Fade?.Invoke(1); yield return new WaitForSecondsRealtime(put != null ? 1.6f : .9f); if (Sites.Coming != null) { if (put != null) { Drop(put); Ev.Fade?.Invoke(1); } yield return Sites.Coming(to); } if (Sites.Load(to)) Lives.It.Rehome(); if (put != null) { place = null; Me.place = put; Drop(put); Ev.Fade?.Invoke(1); }
            yield return null; yield return new WaitForSecondsRealtime(.5f); Ev.Fade?.Invoke(0); if (line != null) Ev.Hint?.Invoke(line, 4); turning = null;
        }

        // The diary is closed. Whoever is on the bus sleeps on, until about when a musician wakes up.
        public void Night()
        {
            if (W != null && Tour.road.chapter >= 3) { Ui.ShowLater(); return; } if (W != null && Mine && Asleep) { Doings.SleepTill(W.t - W.Minute + M.At("09:10") + new System.Random(W.t).Next(0, 50), Pilot.It.seat); return; }
            bool wheel = W != null && Me.role == Role.Driver; if (W == null || Me.place != "bus_bunks" || W.Minute < 295 || W.Minute > (wheel ? 760 : 420)) return; var b = Pilot.It.seat != null && Pilot.It.seat.pose == "lie" ? Pilot.It.seat : null; if (b == null) return;
            int up = Craft.Wake(Me.role); bool off = Tour.road.Stop.kind == "off"; Doings.SleepTill(W.t - W.Minute + (up < 0 || off && !wheel ? M.At("10:05") + new System.Random(W.t).Next(0, 45) : up + new System.Random(W.t).Next(0, 10)), b);
        }

        // Letting time go by, which is most of touring.
        public void Waiting(bool on) { if (on == waiting) return; waiting = on; Tour.speed = on ? 12 : 1; Me.act = on ? "scroll" : "idle"; }

        void Update()
        {
            if (Tour.world == null || Tour.paused) return; if (!Me.here && !gone && Tour.road.After == 0) StartCoroutine(Away(Say.T("The first train out. The tour goes on without you for a while.", "Le premier train. La tournée continue un peu sans toi."))); if (gone) return; if (Keys.wait.WasPressedThisFrame() && Doings.Now == null && !Pilot.locked) Waiting(!waiting); if (waiting && Keys.Move.sqrMagnitude > .3f) Waiting(false);
            if (Time.time < look) return; look = Time.time + .25f; if (Pilot.It.transform.position.y < -25) { Debug.LogWarning("fell out of the world at " + place); Drop(Me.place ?? "bus_front"); } Where();
        }

        void Where()
        {
            var sat = Pilot.It.seat; if (sat != null && sat.place != null) { if (sat.place != place) { place = sat.place; Me.place = place; Me.heading = null; Ev.Entered?.Invoke(place); } return; }      // in a seat or a bunk there is no doubt
            int n = Physics.OverlapSphereNonAlloc(Pilot.It.transform.position + Vector3.up * .8f, .1f, hits, 1 << Layer.Zone, QueryTriggerInteraction.Collide); Zone best = null; float small = float.MaxValue;
            for (int i = 0; i < n; i++) { var z = hits[i].GetComponent<Zone>(); if (z == null) continue; var s = hits[i].bounds.size; float v = s.x * s.y * s.z; if (v < small) { small = v; best = z; } }
            if (best == null || best.place == place) return; place = best.place; Me.place = place; Me.heading = null; Ev.Entered?.Invoke(place); SaveFile.Write();
        }
    }

    // Loose ends that other parts plug into, so that nothing here depends on them being finished.
    public static class Hooks
    {
        public static Action<float> Sky; public static Func<string, bool> Door;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Sky = null; Door = null; }
    }
}
