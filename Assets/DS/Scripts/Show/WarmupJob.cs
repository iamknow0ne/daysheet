using DS.Sim;
using UnityEngine;

namespace DS
{
    // Forty minutes before. Neck, wrists, shoulders, fingers. Slow circles with the hand; too fast and something clicks that should not.
    public class WarmupJob : Job
    {
        public override string Title => Say.T("Warming up", "L'échauffement"); static readonly string[] Part = { "Neck", "Shoulders", "Wrists", "Fingers" }, PartF = { "La nuque", "Les épaules", "Les poignets", "Les doigts" }, Stiff = { "Like a rusty door.", "Last night's bunk is still in there.", "Cold. Everything in this building is cold.", "They don't believe in us yet." }, StiffF = { "Une porte rouillée.", "La bannette d'hier est encore là-dedans.", "Froid. Tout est froid ici.", "Ils y croient pas encore." };
        int at; readonly float[] warm = new float[4]; float ang, speed, hurt, said; Vector2 v; float beat; UnityEngine.UI.Text w;
        protected override void Open() { w = Label(ui, 30, new Vector2(.5f, .5f), new Vector2(0, -170), new Color(1, 1, 1, .85f)); Tip("Slow circles with the mouse or the stick. 1 to 4 or click: another part. Q held: enough", "Des cercles lents, souris ou stick. 1 à 4 ou clic : autre chose. Q maintenu : ça ira"); pitch = 6; Show_(); }
        void Show_() => w.text = Say.T(Part[at], PartF[at]) + "\n<size=24><color=#ffffff90>" + (warm[at] < .3f ? Say.T(Stiff[at], StiffF[at]) : warm[at] < .75f ? Say.T("Coming.", "Ça vient.") : Say.T("There it is.", "Voilà.")) + "</color></size>";
        protected override void Step(float dt)
        {
            int k = Paw.Pick; if (k >= 0 && k < 4) { at = k; Show_(); } else if (Paw.Alt || Paw.Do) { at = (at + 1) % 4; Show_(); } var d = Paw.Look + Paw.Move * (dt * 60); v = Vector2.Lerp(v, d / Mathf.Max(dt, .001f), dt * 7); float s = v.magnitude; float was = ang; if (s > 4) ang = Mathf.Atan2(v.y, v.x); float turn = Mathf.Abs(Mathf.DeltaAngle(was * Mathf.Rad2Deg, ang * Mathf.Rad2Deg)); speed = Mathf.Lerp(speed, turn / Mathf.Max(dt, .001f), dt * 4);
            float good = Mathf.InverseLerp(25, 90, speed) * Mathf.InverseLerp(520, 300, speed), was2 = warm[at]; warm[at] = Mathf.Clamp01(warm[at] + good * dt / 13); if ((was2 < .3f && warm[at] >= .3f) || (was2 < .75f && warm[at] >= .75f)) Show_(); if (speed > 620 && Time.time > said) { said = Time.time + 3; hurt += .12f; warm[at] = Mathf.Max(0, warm[at] - .2f); Play("pick_drop", .5f); Tip("Too fast. That clicked.", "Trop vite. Ça a craqué."); } if (at == 3 && good > .3f) { beat += dt; if (beat > .28f) { beat = 0; Play("shot_dry", .22f); } }
            if (t > 95 || warm[0] + warm[1] + warm[2] + warm[3] > 3.6f) { if (Tour.me != null) { Tour.me.body.hands = Mathf.Clamp01(Tour.me.body.hands + .10f * (warm[2] + warm[3]) / 2 - hurt * .2f); Tour.me.body.back = Mathf.Clamp01(Tour.me.body.back + .06f * (warm[0] + warm[1]) / 2 - hurt * .2f); } End(Worth); }
        }
        protected override float Worth => Mathf.Clamp01((warm[0] + warm[1] + warm[2] + warm[3]) / 3.6f - hurt); protected override void View() { float a = at == 0 ? 7 : 2; cam.transform.rotation = Quaternion.Euler(6 + Mathf.Sin(ang) * a * Mathf.Clamp01(speed / 120), yaw + Mathf.Cos(ang) * a * Mathf.Clamp01(speed / 120), Mathf.Cos(ang) * (at == 0 ? 5 : 1) * Mathf.Clamp01(speed / 120)); }
    }
}
