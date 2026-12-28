using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // Changing strings. Slacken, pull it out, wind the new one, stretch it more than you think, bring it back to pitch by ear and needle. A string that was not stretched goes flat in the third song.
    public class StringsJob : Job
    {
        public override string Title => Say.T("New strings", "Changer les cordes"); static readonly string[] Note = { "A", "E", "D" }; static readonly float[] Hz = { 55, 82.41f, 146.83f }; int s, stage; float turn, loose, cents, pull, sum, idle; Pluck p; Transform axe, clip; LineRenderer wire; Vector3 a, b, eye; Image needle, back; Text note; int clicks; float shown;
        public static float drift;                                             // how far the guitar will wander tonight, in cents; the show may use it

        protected override void Open()
        {
            var f = Quaternion.Euler(0, yaw, 0); var c = cam.transform.position + f * new Vector3(0, -.42f, .46f); axe = Thing("Guitar8", c, Quaternion.LookRotation(Vector3.up, f * Vector3.left)).transform; foreach (Transform k in axe) if (k.name.EndsWith("_Strap")) k.gameObject.SetActive(false); var nut = Backline.Find(axe, "Nut"); var brd = Backline.Find(axe, "Bridge"); a = nut != null ? nut.position : c + f * Vector3.left * .6f; b = brd != null ? brd.position : c; axe.position += c - (a + (b - a) * .10f); a = nut != null ? nut.position : a; b = brd != null ? brd.position : b;
            clip = Thing("Tuner", a + f * Vector3.left * .16f + Vector3.up * .02f, Quaternion.LookRotation(-(f * Vector3.forward) + Vector3.up * 1.2f)).transform; eye = a + f * new Vector3(.03f, .40f, -.27f); Lamp_(eye + f * new Vector3(-.4f, .5f, .1f), a, 55, 80, new Color(1, .9f, .75f)); var g = new GameObject("string"); g.transform.SetParent(set); p = g.AddComponent<Pluck>(); wire = new GameObject("wire").AddComponent<LineRenderer>(); wire.transform.SetParent(set); wire.positionCount = 24; wire.widthMultiplier = .0016f; wire.material = new Material(Shader.Find("HDRP/Lit")); wire.material.SetFloat("_Metallic", 1); wire.material.SetFloat("_Smoothness", .7f); wire.material.SetColor("_BaseColor", new Color(.7f, .66f, .6f));
            back = Box(ui, new Vector2(.5f, 0), new Vector2(0, 250), new Vector2(360, 74), new Color(.02f, .03f, .03f, .86f)); Box(back.transform, new Vector2(.5f, .5f), new Vector2(0, -8), new Vector2(3, 30), new Color(.3f, 1, .5f, .7f)); needle = Box(back.transform, new Vector2(.5f, .5f), new Vector2(0, -8), new Vector2(5, 40), new Color(1, .3f, .2f)); note = Label(back.transform, 28, new Vector2(.5f, .5f), new Vector2(-140, 0), new Color(.8f, 1, .9f)); note.rectTransform.sizeDelta = new Vector2(60, 40); cam.fieldOfView = 46; Start_();
        }
        void Start_() { stage = 0; cents = Random.Range(-40, 25); loose = 95; turn = 0; Words(); }
        void Words()
        {
            switch (stage) { case 0: Tip("Hold and pull left: slacken the old one (" + Note[s] + ")", "Maintiens et tire vers la gauche : détends la vieille (" + Note[s] + ")"); break; case 1: Tip("Click: pull it out, thread the new one, pull it snug", "Clic : tu la sors, tu passes la neuve, tu la tends à la main"); break; case 2: Tip("Hold and pull right: wind it up. Space: pluck", "Maintiens et tire vers la droite : enroule. Espace : pince-la"); break; default: Tip("R or right button and drag up: stretch it. It will drop; bring it back. Click twice when you trust it", "R ou clic droit et tire vers le haut : étire-la. Elle va descendre ; remonte-la. Double-clic quand tu lui fais confiance"); break; }
        }
        protected override void Step(float dt)
        {
            float x = Paw.Look.x + Paw.Move.x * dt * 45; bool hold = Paw.Hold; if (hold && Mathf.Abs(x) > .02f && stage != 1) { float k = stage == 3 ? 3.2f : 26; float was = cents; cents += x * k; turn += Mathf.Abs(x) * k; if (turn > 40) { turn = 0; Play("peg", .35f); } } if (Paw.Nod) p.Strike(.8f);
            if (stage == 0 && cents < -1300) { stage = 1; Words(); } else if (stage == 1) { p.gain = 0; if (Paw.Do) { Play("cloth", .3f); Play("peg", .5f); clicks = 0; stage = 2; cents = -1500; loose = Random.Range(80f, 120f); p.gain = .5f; Words(); } } else if (stage == 2 && cents > -120) { stage = 3; idle = 0; Words(); }
            if (stage == 3)
            {
                float y = Paw.AltHold ? Mathf.Max(0, Paw.Look.y + Paw.Move.y * dt * 30) : 0; pull = Mathf.MoveTowards(pull, Paw.AltHold ? Mathf.Clamp01(pull + y * .12f) : 0, dt * (Paw.AltHold ? 9 : 5)); if (pull > .7f && !up) { up = true; float give = loose * .38f; loose -= give; cents -= give; Play("peg", .5f); } if (pull < .2f) up = false; if (Paw.Do) { if (Time.time - last < .4f) { Done(); return; } last = Time.time; }
                if (cents > 260) { Play("string_snap", 1); cents = -1500; stage = 1; sum -= .15f; Speak(Role.Backline, "That's why I buy them by the box.", "C'est pour ça que je les achète par boîte.", 2.5f); Words(); }
            }
            p.hz = Hz[s] * Mathf.Pow(2, (cents + pull * 180) / 1200); p.damp = stage == 0 && cents < -800 ? .97f : .9965f; shown = Mathf.Lerp(shown, cents + pull * 180, dt * 6); needle.rectTransform.anchoredPosition = new Vector2(Mathf.Clamp(shown, -50, 50) * 2.4f + 20, -8); needle.color = Mathf.Abs(shown) < 4 ? new Color(.3f, 1, .5f) : new Color(1, .35f, .2f); note.text = p.Level < .002f ? "-" : shown < -550 ? "?" : Note[s];
            float w = stage == 1 ? 0 : 1; var off = Quaternion.Euler(0, yaw, 0) * Vector3.forward * (.012f * (s - 1)); for (int i = 0; i < 24; i++) { float u = i / 23f; var q = Vector3.Lerp(a, b, u) + off + Vector3.up * (.004f + Mathf.Sin(u * Mathf.PI) * (pull * .05f + Mathf.Sin(Time.time * 190) * Mathf.Min(.004f, p.Level * .02f) - (stage < 3 ? Mathf.InverseLerp(-300, -1500, cents) * .02f : 0))); wire.SetPosition(i, q); } wire.enabled = w > 0;
        }
        bool up; float last;
        void Done() { float err = Mathf.Clamp01(1 - Mathf.Max(0, Mathf.Abs(cents) - 3) / 25), firm = Mathf.Clamp01(1.1f - loose / 70); sum += err * .5f + firm * .5f; drift += loose * .3f; if (++s >= Hz.Length) { p.gain = 0; End(sum / Hz.Length); return; } if (s == 1) Speak(Role.Backline, "New strings. Don't hit them like a donkey for two songs.", "Cordes neuves. Tape pas comme un sourd les deux premiers morceaux.", 3); Start_(); }
        protected override float Worth => sum / Hz.Length; protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(a + (b - a) * .07f - eye)); }
    }
}
