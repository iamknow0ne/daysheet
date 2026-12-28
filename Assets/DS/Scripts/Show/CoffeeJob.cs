using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Six coffees, said once, on the way out of the door.
    public class CoffeeJob : Job
    {
        public override string Title => Say.T("Six coffees", "Six cafés"); struct Cup { public string who; public int kind, milk, sugar; public Role role; } static readonly string[] Kind = { "short", "long", "decaf" }, KindF = { "court", "allongé", "déca" }, Milk = { "black", "milk", "oat milk" }, MilkF = { "noir", "au lait", "lait d'avoine" };
        readonly List<Cup> want = new List<Cup>(); int at = -1, col; readonly int[] pick = new int[3]; float when = 1; bool telling = true; float right; readonly List<Transform> cups = new List<Transform>(); Quaternion f; Vector3 bar; UnityEngine.UI.Text menu; bool busy; float ready;
        protected override void Open()
        {
            var l = new List<Person>(); if (Tour.world != null) foreach (var p in Tour.world.people.Values) if (!p.isPlayer && (p.party == Party.Band || p.party == Party.Crew)) l.Add(p); string[] names = { "Nadia", "Kéké", "Gaz", "Ilse", "Dyl", "Cléa" }; Role[] roles = { Role.TourManager, Role.Drums, Role.FrontOfHouse, Role.Monitors, Role.Backline, Role.Merch };
            for (int i = 0; i < 6; i++) { var c = new Cup { who = names[i], role = roles[i], kind = Random.Range(0, 5) switch { 0 => 1, 1 => 1, 2 => 2, _ => 0 }, milk = Random.Range(0, 4) switch { 0 => 1, 1 => 2, _ => 0 }, sugar = Random.Range(0, 3) }; foreach (var p in l) if (p.role == roles[i]) c.who = p.Short; want.Add(c); }
            f = Quaternion.Euler(0, yaw, 0); bar = cam.transform.position + f * new Vector3(0, -.55f, .62f); menu = Label(ui, 32, new Vector2(.5f, .5f), new Vector2(0, -160), Color.white); pitch = 22; Speak(Role.TourManager, "You're going to the bar? Listen, then.", "Tu vas au bar ? Écoute bien, alors.", 2.2f);
        }
        static string Say_(Cup c) => c.who + ": " + Say.T(Kind[c.kind], KindF[c.kind]) + ", " + Say.T(Milk[c.milk], MilkF[c.milk]) + (c.sugar == 0 ? "" : ", " + c.sugar + Say.T(c.sugar > 1 ? " sugars" : " sugar", c.sugar > 1 ? " sucres" : " sucre")) + ".";
        protected override void Step(float dt)
        {
            if (telling) { if (t < when) return; at++; if (at < 6) { menu.text = Say_(want[at]); when = t + 2.7f; return; } telling = false; at = 0; menu.text = ""; Tip("A/D: what. W/S: change it. Click: make it", "A/D : quoi. W/S : change. Clic : lance"); return; }
            if (busy) { if (t > ready) { busy = false; at++; if (at >= 6) { Serve(); return; } pick[0] = pick[1] = pick[2] = 0; } else return; } int s = Paw.Side; if (s != 0) col = (col + s + 3) % 3; int u = Paw.Rise; if (u != 0) { pick[col] = (pick[col] + u + 3) % 3; Play("coffee_button", .15f); }
            string M(int i, string w) => i == col ? "<color=#ffe0a0>[ " + w + " ]</color>" : w; menu.text = want[at].who + "\n<size=28>" + M(0, Say.T(Kind[pick[0]], KindF[pick[0]])) + "    " + M(1, Say.T(Milk[pick[1]], MilkF[pick[1]])) + "    " + M(2, pick[2] == 0 ? Say.T("no sugar", "sans sucre") : pick[2] + Say.T(" sugar", " sucre")) + "</size>";
            if (Paw.Do) { var c = want[at]; float r = (c.kind == pick[0] ? .4f : 0) + (c.milk == pick[1] ? .35f : 0) + (c.sugar == pick[2] ? .25f : 0); right += r; Like(c.role, r > .9f ? .06f : r > .6f ? .02f : -.01f, r > .9f ? .06f : 0, r > .9f ? "brought me a coffee, exactly right." : "brought me a coffee, not mine but still."); busy = true; ready = t + 2.6f; Play("coffee_machine", .45f); cups.Add(Thing("PaperCup", bar + f * new Vector3(-.24f + (at % 3) * .11f, 0, (at / 3) * .11f), Quaternion.Euler(0, at * 40, 0)).transform); menu.text = ""; }
        }
        void Serve() { Play("cup", .5f); if (right > 5.3f) Speak(Role.TourManager, "All six. Who are you?", "Les six. Mais t'es qui, toi ?", 2.5f); else if (right > 3.5f) Speak(Role.Drums, "It's coffee. It's fine.", "C'est du café. Ça va.", 2.2f); else Speak(Role.Drums, "What is this?", "C'est quoi, ça ?", 2); if (Tour.me != null) Tour.me[Need.Sleep] -= .04f; End(right / 6); }
        protected override float Worth => right / 6; protected override void View() { cam.transform.rotation = Quaternion.Euler(telling ? 6 : 24, yaw, 0); }
    }
}
