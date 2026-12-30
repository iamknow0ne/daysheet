using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // A quarter to two, the room is empty, and somebody pushes the system until it sings. There is one note in it that wants to scream: slide along until it screams loudest, and take that one out. Not its neighbour.
    public partial class RingJob : Job
    {
        public static bool wedges; bool mon; public override string Title => mon ? Say.T("Ringing out the wedges", "Les retours, au larsen") : Say.T("Ringing out the room", "La salle, au larsen");
        const int N = 28, All = 6; float pos = 13.5f, level, since, gap = 4.5f, sum, idle; int target = -1, done, holes, last = -9; readonly bool[] cut = new bool[N]; readonly Image[] bar = new Image[N]; Image strip, pin, heat; Text hz, count; AudioSource howl; Vector3 eye; bool told;
        static float Hz(float i) => 100 * Mathf.Pow(2, i / 4.3f); static string Say_(float h) => h < 1000 ? Mathf.Round(h / 10) * 10 + " Hz" : (h / 1000).ToString("0.0", System.Globalization.CultureInfo.InvariantCulture) + " kHz";

        protected override void Open()
        {
            mon = wedges; wedges = false; Gig.held = true; Gig.It?.Halt(.3f); Gig.It?.Go(Phase.LineCheck); string place = mon ? "mons" : "foh", act = mon ? "monitors" : "mix"; Ev.Entered?.Invoke(place); eye = Site.Out(mon ? new Vector3(7.0f, -3.6f, 36.1f) : new Vector3(.55f, -3.3f, 21.72f)) + Vector3.up * 1.66f; foreach (var s in Spot.All) if (s.place == place && s.only.Contains(act)) { eye = s.transform.position + Vector3.up * 1.66f; if (s.only == act) break; }
            yaw = mon ? Quaternion.LookRotation(Site.Out(new Vector3(.6f, -2.2f, 35.6f)) - eye).eulerAngles.y : Site.Turn; pitch = mon ? 8 : 6; cam.fieldOfView = 62; Sounds.duck = .5f; Tour.speed = 40 * Tour.secondsPerMinute / 110f; Jobs.lift = 330;
            var sl = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 246), new Vector2(1120, 250), Dark); strip = Box(sl.transform, new Vector2(.5f, .5f), new Vector2(0, 8), new Vector2(1064, 150), new Color(1, 1, 1, .03f)); Paw.areas.Add(sl.rectTransform);
            for (int i = 0; i < N; i++) { bar[i] = Slab(strip.transform, new Vector2(0, 0), new Vector2(1064f / N * (i + .5f), 0), new Vector2(1064f / N - 8, 96), new Color(.62f, .74f, .80f, .55f), 4); bar[i].rectTransform.pivot = new Vector2(.5f, 0); }
            foreach (float f in new[] { 125f, 250, 500, 1000, 2000, 4000 }) { var l = Label(sl.transform, 18, new Vector2(0, 0), new Vector2(28 + 1064f / N * (Mathf.Log(f / 100, 2) * 4.3f + .5f), 22), Pale); l.text = f < 1000 ? f.ToString("0") : f / 1000 + "k"; l.rectTransform.sizeDelta = new Vector2(70, 26); }
            pin = Box(strip.transform, new Vector2(0, 0), new Vector2(0, -4), new Vector2(3, 160), Warm); pin.rectTransform.pivot = new Vector2(.5f, 0); hz = Label(sl.transform, 24, new Vector2(.5f, 1), new Vector2(0, -22), Color.white); count = Label(sl.transform, 21, new Vector2(1, 1), new Vector2(-70, -22), Pale); count.rectTransform.sizeDelta = new Vector2(120, 30); heat = Box(sl.transform, new Vector2(0, 1), new Vector2(28, -22), new Vector2(2, 8), Good); heat.rectTransform.pivot = new Vector2(0, .5f);
            howl = Sounds.It?.Loop("feedback", null, 0); Speak(Role.HouseSound, mon ? "I'll open the vocal mic and walk away from it. You find what screams." : "I'll push it till it sings. You find the note.", mon ? "J'ouvre le micro chant et je m'éloigne. Toi, tu trouves ce qui crie." : "Je pousse jusqu'à ce que ça chante. Toi, tu trouves la note.", 3.4f); Tip("A/D: slide until it screams loudest    E: take that note out", "A/D : glisser jusqu'à ce que ça crie le plus    E : couper cette note");
        }
        protected override void Step(float dt)
        {
            Clear(eye); Head(-9999, 9999, -30, 45); float x = Paw.Move.x; if (Mathf.Abs(x) > .25f) pos += x * dt * Mathf.Lerp(3.2f, 9, Mathf.Clamp01(idle * 1.6f)); idle = Mathf.Abs(x) > .25f ? idle + dt : 0; bool hand = Paw.finger != null && RectTransformUtility.ScreenPointToLocalPointInRectangle(strip.rectTransform, Paw.finger.Value, null, out var p) && Slide(p); if (hand) Paw.used = true; pos = Mathf.Clamp(pos, 0, N - 1); int at = Mathf.RoundToInt(pos);
            if (target < 0) { level = Mathf.MoveTowards(level, 0, dt * 3); gap -= dt; if (gap <= 0) { if (done >= All) { Over(); return; } do target = Random.Range(2, N - 2); while (cut[target] || Mathf.Abs(target - last) < 4); last = target; since = 0; } }
            else
            {
                since += dt; float d = pos - target, near = Mathf.Exp(-d * d / 7); level = Mathf.Lerp(level, (.16f + .84f * near) * Mathf.Clamp01(since / 1.8f), 1 - Mathf.Exp(-dt * 12)); if (Paw.Do && !Paw.used || hand && Paw.glass && false) Cut(at);
                if (target >= 0 && since > 26) { Speak(Role.HouseSound, "...I'll take that one. My ears have children.", "...Celle-là, je m'en occupe. J'ai des oreilles, moi.", 2.6f); Close_(target, 0); }
            }
            if (howl != null) { howl.volume = level * level * .42f; howl.pitch = Mathf.Clamp(Hz(last < 0 ? 14 : last) / 1500, .12f, 2.9f); } pin.rectTransform.anchoredPosition = new Vector2(1064f / N * (pos + .5f), -4); hz.text = Say_(Hz(at)); count.text = done + " / " + All; heat.rectTransform.sizeDelta = new Vector2(240 * level, 8); heat.color = level > .75f ? Bad : level > .4f ? Warm : Good;
            for (int i = 0; i < N; i++) { float h = cut[i] ? 22 : 96 + Mathf.Sin(i * .7f) * 8 + (target >= 0 && !cut[i] ? Mathf.PerlinNoise(t * 7, i * 2.3f) * 26 * level : 0); var r = bar[i].rectTransform; r.sizeDelta = new Vector2(r.sizeDelta.x, Mathf.Lerp(r.sizeDelta.y, h, dt * 14)); bar[i].color = cut[i] ? new Color(1, .86f, .56f, .8f) : i == at ? new Color(.80f, .90f, .96f, .85f) : new Color(.62f, .74f, .80f, .42f); }
        }
        bool Slide(Vector2 p) { if (Mathf.Abs(p.y) > 130) return false; pos = Mathf.Lerp(pos, Mathf.Clamp((p.x / 1064 + .5f) * N - .5f, 0, N - 1), .35f); return true; }
        void Cut(int at)
        {
            Play("switch", .5f); if (cut[at]) return; int d = Mathf.Abs(at - target); if (d > 2) { cut[at] = true; holes++; if (!told) { told = true; Speak(Role.HouseSound, "That was a nice note, actually. The other one's still here.", "Elle était jolie, cette note. L'autre est toujours là.", 2.8f); } return; } cut[at] = true; float q = (d == 0 ? 1 : d == 1 ? .8f : .45f) * (since < 6 ? 1 : since < 11 ? .88f : .7f); if (d == 0 && since < 4.5f && done > 1) Speak(Role.HouseSound, "You've got a tuner in your skull.", "T'as un accordeur dans le crâne.", 2); Close_(at, q);
        }
        void Close_(int at, float q) { sum += q; done++; target = -1; gap = Random.Range(1.3f, 2.6f); }
        void Over() { float q = Worth; Speak(Role.HouseSound, q > .8f ? "Listen to that. ...Nothing. Beautiful." : q > .5f ? "It'll hold. If the singer stays off the front fills." : "We'll be fighting that all night.", q > .8f ? "Écoute-moi ça. ...Rien. Magnifique." : q > .5f ? "Ça tiendra. Si le chanteur reste loin des façades." : "On va se battre avec ça toute la soirée.", 3); Like(Role.HouseSound, .02f, q * .10f, "rings out a room without hurting anybody."); End(q); }
        protected override float Limit => 200; protected override float Worth => done > 0 ? Mathf.Clamp01(sum / All - holes * .05f) : .08f;
        protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.Euler(pitch, yaw, 0)); }
        protected override void Close() { if (howl != null) Destroy(howl.gameObject); Gig.held = false; Gig.It?.Go(Phase.Off); Sounds.duck = 1; Jobs.lift = 0; }

        protected override void Hands(Auto b, float dt)
        {
            if (target < 0) { b.Seen("ring", false); return; } if (!b.Seen("ring", since > .8f, .3f)) return; float d = target - b.Felt("pos", pos, dt); float near = Mathf.Lerp(1.6f, .45f, b.skill); if (Mathf.Abs(d) > near) { b.move.x = Mathf.Sign(d); b.Seen("here", false); } else if (b.Seen("here", true, .25f) && b.Ready("cut", 1)) b.act = true;
        }
    }

    // "Nothing on five." A sound goes through five things before anybody hears it, one of them is dead, and the band is standing there. Listen in the middle first: that is the whole secret.
    public partial class FaultJob : Job
    {
        public override string Title => Say.T("Line check", "Le line check"); class Chain { public string en, fr, okE, okF; public (string e, string f)[] links; }
        static readonly Chain[] Book = {
            new Chain { en = "Nothing on two. That's the snare.", fr = "Rien sur la deux. C'est la caisse claire.", okE = "There it is. Two's back.", okF = "Voilà. La deux est revenue.", links = new[] { ("Microphone", "Micro"), ("Its cable", "Son câble"), ("Stage box", "Boîtier de scène"), ("Multicore", "Multipaire"), ("Desk channel", "Tranche console") } },
            new Chain { en = "No guitar on the left. I see a hand moving and I hear nothing.", fr = "Pas de guitare à gauche. Je vois une main qui bouge et j'entends rien.", okE = "Loud. Very loud. Thank you.", okF = "Fort. Très fort. Merci.", links = new[] { ("The guitar", "La guitare"), ("Wireless pack", "Boîtier HF"), ("Pedalboard", "Pédalier"), ("Amplifier", "Ampli"), ("Mic on the amp", "Micro de l'ampli"), ("Desk channel", "Tranche console") } },
            new Chain { en = "The laptop's running and nobody hears it. Nine and ten.", fr = "L'ordi tourne et personne l'entend. La neuf et la dix.", okE = "Nine, ten. There's the choir that isn't here.", okF = "Neuf, dix. Et voilà la chorale qu'on n'a pas.", links = new[] { ("The laptop", "L'ordinateur"), ("Its sound card", "Sa carte son"), ("DI box", "Boîte de direct"), ("Its cable", "Son câble"), ("Stage box", "Boîtier de scène") } },
            new Chain { en = "The bass player has no ears. He's tapping his head at me.", fr = "Le bassiste a rien dans les ears. Il se tape la tête en me regardant.", okE = "Thumb up. He's smiling. It's frightening.", okF = "Pouce en l'air. Il sourit. Ça fait peur.", links = new[] { ("The desk's send", "Le départ console"), ("Transmitter", "Émetteur"), ("Antenna cable", "Câble d'antenne"), ("His pack", "Son boîtier"), ("The earphones", "Les écouteurs") } } };
        readonly List<Chain> deck = new List<Chain>(); Chain on; int bad, at, lo; readonly int[] mark = new int[6]; Image[] box; Text[] name; Text head, state; Image bar; float busy, busyFor, came, gap = 3.2f, sum; bool swap; int n, wasted; const int All = 3; Vector3 eye;

        protected override void Open()
        {
            Gig.held = true; Gig.It?.Halt(.3f); Gig.It?.Go(Phase.LineCheck); Ev.Entered?.Invoke("stage"); eye = Site.Out(new Vector3(3.4f, -3.6f, 34.2f)) + Vector3.up * 1.62f; yaw = Quaternion.LookRotation(Site.Out(new Vector3(1.6f, -3.3f, 36.4f)) - eye).eulerAngles.y; pitch = 16; cam.fieldOfView = 64; Tour.speed = 38 * Tour.secondsPerMinute / 100f; deck.AddRange(Book); for (int i = deck.Count - 1; i > 0; i--) { int j = Random.Range(0, i + 1); (deck[i], deck[j]) = (deck[j], deck[i]); }
            var h = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 338), new Vector2(1000, 56), Dark, 1.6f); head = Label(h.transform, 27, new Vector2(.5f, .5f), Vector2.zero, Color.white); state = Label(ui, 24, new Vector2(.5f, 0), new Vector2(0, 132), Warm); Jobs.lift = 330; Speak(Role.HouseSound, "Line by line. Tell me when you've got something.", "Ligne par ligne. Dis-moi quand t'as quelque chose.", 2.4f); Tip("A/D: where    E: listen there    R: replace it", "A/D : où    E : écouter là    R : remplacer");
        }
        void Next()
        {
            on = deck[0]; deck.RemoveAt(0); bad = Random.Range(0, on.links.Length); at = on.links.Length / 2; came = t; for (int i = 0; i < 6; i++) mark[i] = 0; if (box != null) foreach (var b in box) Destroy(b.gameObject); int k = on.links.Length; box = new Image[k]; name = new Text[k]; float w = 1180f / k; Paw.areas.Clear();
            for (int i = 0; i < k; i++) { box[i] = Slab(ui, new Vector2(.5f, 0), new Vector2((i - (k - 1) / 2f) * w, 236), new Vector2(w - 26, 96), Dark, 1.3f); Paw.areas.Add(box[i].rectTransform); name[i] = Label(box[i].transform, 22, new Vector2(.5f, .5f), Vector2.zero, Color.white); name[i].rectTransform.sizeDelta = new Vector2(w - 40, 80); name[i].horizontalOverflow = HorizontalWrapMode.Wrap; if (i > 0) { var l = Box(box[i].transform, new Vector2(0, .5f), new Vector2(-13, 0), new Vector2(26, 3), Pale); l.transform.SetAsFirstSibling(); } }
            bar = Box(box[0].transform, new Vector2(0, 0), new Vector2(8, 8), new Vector2(2, 5), Warm); bar.rectTransform.pivot = new Vector2(0, .5f); Speak(Role.HouseSound, on.en, on.fr, 3); head.text = Say.T(on.en, on.fr); Draw();
        }
        protected override void Step(float dt)
        {
            Head(-9999, 9999, -30, 60); Clear(eye, .8f, 1.2f); if (on == null) { gap -= dt; head.transform.parent.gameObject.SetActive(false); if (gap > 0) return; if (n >= All) { Over(); return; } head.transform.parent.gameObject.SetActive(true); Next(); return; }
            if (busy > 0) { busy -= dt; bar.transform.SetParent(box[at].transform, false); bar.rectTransform.anchoredPosition = new Vector2(8, 8); bar.rectTransform.sizeDelta = new Vector2((box[at].rectTransform.sizeDelta.x - 16) * (1 - busy / busyFor), 5); if (busy <= 0) Result(); return; } bar.rectTransform.sizeDelta = new Vector2(0, 5);
            int s = Paw.Side; if (s != 0) { at = Mathf.Clamp(at + s, 0, box.Length - 1); Play("switch", .1f); Draw(); } bool listen = Paw.Do && !Paw.used, rep = Paw.Alt; if (Paw.born) for (int i = 0; i < box.Length; i++) if (Touched(box[i].rectTransform, out _)) { Paw.used = true; listen = at == i; at = i; Draw(); }
            if (listen) { swap = false; busy = busyFor = 2.4f; Play("jack_in", .5f); state.text = Say.T("Listening...", "Écoute..."); } else if (rep) { swap = true; busy = busyFor = 4.6f; Play("latch", .6f); state.text = Say.T("Replacing it...", "On remplace..."); } if (t - came > 62) { Speak(Role.HouseSound, "Leave it. I've patched round it. We'll look at it tonight.", "Laisse. J'ai contourné. On verra ça ce soir.", 3); Done(0); }
        }
        void Result()
        {
            state.text = ""; if (!swap) { mark[at] = at < bad ? 1 : 2; Play(at < bad ? "tap" : "switch", .4f); state.text = at < bad ? Say.T("Here there is still sound.", "Ici, il y a encore du son.") : Say.T("Here there is nothing.", "Ici, il n'y a rien."); Draw(); return; }
            if (at != bad) { mark[at] = 3; wasted++; Speak(Role.HouseSound, wasted % 2 == 1 ? "Still nothing." : "No. That one was fine. That one was happy.", wasted % 2 == 1 ? "Toujours rien." : "Non. Lui, il allait bien. Il était heureux.", 2); Draw(); return; }
            mark[at] = 4; Draw(); float took = t - came; Play("shot_snare", .7f); if (at == on.links.Length - 1 && on.links[at].e == "Desk channel") Speak(Role.HouseSound, "...It was muted. We never speak of this.", "...Elle était coupée. On n'en reparlera jamais.", 3); else Speak(Role.HouseSound, on.okE, on.okF, 2.6f); Done(Mathf.Clamp01(1.12f - Mathf.Max(0, took - 11) / 34));
        }
        void Done(float q) { sum += q; n++; on = null; gap = 2.8f; state.text = ""; if (box != null) foreach (var b in box) Destroy(b.gameObject); box = null; Paw.areas.Clear(); }
        void Draw() { for (int i = 0; i < box.Length; i++) { int m = mark[i]; box[i].color = i == at && !Paw.glass ? new Color(.22f, .23f, .27f, .94f) : Dark; name[i].text = Say.T(on.links[i].e, on.links[i].f) + (m == 0 ? "" : "\n<size=18><color=" + (m == 1 || m == 4 ? "#8ce69e>" : m == 2 ? "#ff8a62>" : "#ffffff90>") + (m == 1 ? Say.T("sound", "du son") : m == 2 ? Say.T("nothing", "rien") : m == 3 ? Say.T("new, still nothing", "neuf, toujours rien") : Say.T("that was it", "c'était ça")) + "</color></size>"); } }
        void Over() { float q = Worth; Like(Role.HouseSound, .03f, q * .12f, "finds a dead line faster than I can swear at it."); Like(Role.Drums, .01f, q * .05f, "found it while I was still hitting."); Speak(Role.HouseSound, q > .75f ? "All lines good. We're early. I don't know what that's like." : q > .45f ? "All lines good." : "All lines good. The band is grey, but good.", q > .75f ? "Toutes les lignes sont bonnes. On est en avance. Je sais pas quoi en faire." : q > .45f ? "Toutes les lignes sont bonnes." : "Toutes les lignes sont bonnes. Le groupe a pris dix ans, mais c'est bon.", 3); End(q); }
        protected override float Limit => 260; protected override float Worth => n > 0 ? Mathf.Clamp01(sum / All - wasted * .02f) : .08f;
        protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.Euler(pitch, yaw, 0)); }
        protected override void Close() { Gig.held = false; Gig.It?.Go(Phase.Off); Jobs.lift = 0; }

        int hiB;
        protected override void Hands(Auto b, float dt)
        {
            if (on == null) { b.Seen("chain", false); hiB = -1; return; } if (hiB < 0) { lo = 0; hiB = on.links.Length - 1; } if (busy > 0 || !b.Seen("chain", true, .8f)) return; for (int i = 0; i < on.links.Length; i++) { if (mark[i] == 1) lo = Mathf.Max(lo, i + 1); if (mark[i] == 2) hiB = Mathf.Min(hiB, i); }
            int want; bool rep; if (b.skill < .3f) { want = 0; while (want < on.links.Length - 1 && mark[want] == 3) want++; rep = true; } else if (lo >= hiB) { want = lo; rep = true; } else { want = (lo + hiB) / 2; rep = false; } if (at != want) { if (b.Ready("side", .25f)) b.side = want > at ? 1 : -1; } else if (b.Ready("do", .9f)) { if (rep) b.alt = true; else b.act = true; }
        }
    }

    // Twenty to midnight. Once round the bus with a torch, as every night, because the one night you do not is the night the trailer has no lights.
    public partial class WalkJob : Job
    {
        public override string Title => Say.T("Once round the bus", "Le tour du bus"); class Point { public Vector3 at; public string okE, okF, badE, badF, fixE, fixF; public bool bad, seen, done; public GameObject prop; }
        Image mark_;      // a small light on the thing that is waiting to be looked at
        static Point P(float x, float y, float z, string oe, string of, string be, string bf, string fe, string ff) => new Point { at = new Vector3(x, y, z), okE = oe, okF = of, badE = be, badF = bf, fixE = fe, fixF = ff };
        readonly List<Point> all = new List<Point>(); static readonly Vector3[] Way = { new Vector3(-20.4f, 0, -.95f), new Vector3(-23.9f, 0, -.95f), new Vector3(-24.9f, 0, -2.0f), new Vector3(-24.9f, 0, -4.8f), new Vector3(-23.9f, 0, -5.95f), new Vector3(-4.4f, 0, -5.95f), new Vector3(-2.7f, 0, -5.0f), new Vector3(-2.5f, 0, -3.2f), new Vector3(-3.0f, 0, -1.7f), new Vector3(-4.6f, 0, -.95f), new Vector3(-19.6f, 0, -.95f) };
        float s, total, hold, still, step, shown; Point near; Light torch; Text sign, count; Image signB, ring; int faults, fixed_, seen; Vector3 eye; bool busy;

        protected override void Open()
        {
            all.Add(P(-23.0f, .74f, -2.5f, "Headlights. Both. One has a moth in it.", "Les phares. Les deux. Y a un papillon dans l'un.", "One headlight is dead.", "Un phare est mort.", "The spare bulb is under the seat. Thirty seconds, two burnt fingers.", "L'ampoule de rechange est sous le siège. Trente secondes, deux doigts brûlés."));
            all.Add(P(-20.35f, .42f, -4.75f, "Front wheel. Nuts tight. Good tread.", "Roue avant. Écrous serrés. Gomme correcte.", "There is a screw in the tyre, up to its head. It isn't hissing. Yet.", "Y a une vis dans le pneu, enfoncée jusqu'à la tête. Ça siffle pas. Pas encore.", "The pressure is good. You draw a circle round it in chalk: look again at the first stop.", "La pression est bonne. Tu l'entoures à la craie : à revoir au premier arrêt."));
            all.Add(P(-16.6f, .85f, -4.75f, "The hatch. Shut, both clicks.", "La soute. Fermée, les deux clics.", "The hatch is open, by the width of a hand. Somebody looked for a jumper.", "La soute est ouverte, de la largeur d'une main. Quelqu'un a cherché un pull.", "You lift, you push, you wait for both clicks.", "Tu soulèves, tu pousses, tu attends les deux clics."));
            all.Add(P(-12.8f, .42f, -4.75f, "Back wheels. Warm rubber, nothing in it.", "Roues arrière. Gomme tiède, rien dedans.", "There is still a chock under the back wheel.", "Y a encore une cale sous la roue arrière.", "You kick it out and throw it in the hatch. The whole bus would have found out.", "Un coup de pied, et dans la soute. Tout le bus l'aurait su."));
            all.Add(P(-8.8f, .62f, -4.0f, "The trailer. Pin in, chain on, plug in.", "La remorque. Goupille, chaîne, prise.", "The trailer's plug is hanging. No lights at the back.", "La prise de la remorque pend. Pas de feux derrière.", "Clack. Behind you, twelve metres of red light come on.", "Clac. Derrière toi, les feux rouges s'allument."));
            all.Add(P(-4.0f, 1.15f, -3.4f, "The ramp. Padlock shut. You pull it anyway.", "La rampe. Cadenas fermé. Tu tires dessus quand même.", "The padlock is there. It just isn't closed.", "Le cadenas est là. Il est juste pas fermé.", "Click. Eighty thousand euros of guitars say thank you.", "Clic. Quatre-vingt mille euros de guitares te disent merci."));
            all.Add(P(-10.6f, .72f, -2.08f, "The mains cable is on its reel.", "Le câble secteur est sur son enrouleur.", "The bus is still plugged into the building.", "Le bus est encore branché au bâtiment.", "Out, rolled up, away. Last year another band took the socket with them. And some wall.", "Débranché, enroulé, rangé. L'an dernier, un autre groupe est parti avec la prise. Et un bout de mur."));
            all.Add(P(-16.2f, .30f, -2.05f, "Under the bus. Nobody. Nothing.", "Sous le bus. Personne. Rien.", "A rucksack is leaning on the wheel. A pink key ring.", "Un sac à dos est appuyé contre la roue. Un porte-clés rose.", "Into the lounge with it. Somebody would have noticed at four in the morning.", "Tu le poses dans le salon. Quelqu'un s'en serait rendu compte à quatre heures du matin."));
            all.Add(P(-21.9f, .55f, -2.05f, "The step is in. The door shuts.", "La marche est rentrée. La porte ferme.", "The step is still out, exactly at the height of a kerb.", "La marche est encore sortie, pile à la hauteur d'un trottoir.", "One push on the button. It thinks about it, then goes in.", "Un coup sur le bouton. Elle réfléchit, puis elle rentre."));
            faults = Random.Range(2, 5); foreach (var p in all.OrderBy(_ => Random.value).Take(faults)) { p.bad = true; Prop(p); } for (int i = 1; i < Way.Length; i++) total += Vector3.Distance(Way[i], Way[i - 1]); eye = Way[0] + Vector3.up * 1.66f; yaw = 250; pitch = 8; cam.fieldOfView = 62; Tour.speed = 1.5f;
            torch = Lamp_(eye, eye + Vector3.left, Res.browser ? 1000 : 2600, 54, new Color(1, .95f, .85f)); torch.range = 16; mark_ = Slab(ui, new Vector2(.5f, .5f), Vector2.zero, new Vector2(12, 12), Warm, 6); signB = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 156), new Vector2(1040, 60), Dark, 1.4f); sign = Label(signB.transform, 26, new Vector2(.5f, .5f), Vector2.zero, Color.white); signB.gameObject.SetActive(false); ring = Box(ui, new Vector2(.5f, .5f), new Vector2(-40, -60), new Vector2(2, 4), Warm); ring.rectTransform.pivot = new Vector2(0, .5f); count = Label(ui, 23, new Vector2(Paw.glass ? .5f : 1, 1), new Vector2(Paw.glass ? 0 : -120, Paw.glass ? -44 : -54), Warm); count.rectTransform.sizeDelta = new Vector2(200, 34); Jobs.lift = 120;
            Tip("W/S: walk    Look at a thing and hold E", "W/S : marcher    Regarde une chose et maintiens E");
        }
        void Prop(Point p)
        {
            GameObject Cube(Vector3 at, Vector3 size, string mat, float turn = 0) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); Destroy(g.GetComponent<Collider>()); g.transform.SetParent(set); g.transform.SetPositionAndRotation(at, Quaternion.Euler(0, turn, 0)); g.transform.localScale = size; var m = Res.Load<Material>("Show/Mat/" + mat); if (m != null) g.GetComponent<Renderer>().sharedMaterial = m; return g; }
            if (p.badE.Contains("chock")) p.prop = Cube(new Vector3(-13.4f, .09f, -4.45f), new Vector3(.34f, .18f, .20f), "wood"); else if (p.badE.Contains("rucksack")) { p.prop = Cube(new Vector3(-16.2f, .24f, -1.86f), new Vector3(.34f, .46f, .20f), "blue", 12); Cube(new Vector3(-16.1f, .30f, -1.74f), new Vector3(.05f, .07f, .02f), "red", 12).transform.SetParent(p.prop.transform); }
            else if (p.badE.Contains("plugged")) { p.prop = new GameObject("cable"); p.prop.transform.SetParent(set); Vector3 a = new Vector3(-10.6f, .72f, -2.10f), b = new Vector3(-9.9f, .60f, .08f); Vector3 was = a; for (int i = 1; i <= 14; i++) { float k = i / 14f; var q = Vector3.Lerp(a, b, k); q.y = Mathf.Max(.02f, q.y - Mathf.Sin(k * Mathf.PI) * 1.1f); var c = GameObject.CreatePrimitive(PrimitiveType.Cylinder); Destroy(c.GetComponent<Collider>()); c.transform.SetParent(p.prop.transform); c.transform.position = (was + q) / 2; c.transform.up = q - was; c.transform.localScale = new Vector3(.022f, Vector3.Distance(was, q) / 2 + .004f, .022f); var m = Res.Load<Material>("Show/Mat/blue"); if (m != null) c.GetComponent<Renderer>().sharedMaterial = m; was = q; } }
        }
        Vector3 At(float d) { d = Mathf.Clamp(d, 0, total); for (int i = 1; i < Way.Length; i++) { float l = Vector3.Distance(Way[i], Way[i - 1]); if (d <= l || i == Way.Length - 1) return Vector3.Lerp(Way[i - 1], Way[i], d / l); d -= l; } return Way[Way.Length - 1]; }

        protected override void Step(float dt)
        {
            Head(-9999, 9999, -25, 55); float go = busy ? 0 : Paw.Move.y; s = Mathf.Clamp(s + go * dt * (go > 0 ? 1.9f : 1.3f), 0, total); step += Mathf.Abs(go) * dt * 1.9f; if (step > .74f) { step = 0; Ev.SoundAt?.Invoke("step", eye - Vector3.up * 1.6f); } eye = Vector3.Lerp(eye, At(s) + Vector3.up * (1.66f + Mathf.Sin(step * 8.5f) * .012f), 1 - Mathf.Exp(-dt * 10)); Clear(eye, .8f);
            still = Paw.Look.sqrMagnitude > .02f ? 0 : still + dt; near = null; float best = 3.7f; foreach (var p in all) { if (p.done) continue; float d = Vector3.Distance(p.at, eye); if (d < best) { best = d; near = p; } } Vector3 want = near != null ? near.at - eye : At(Mathf.Min(total, s + 1.6f)) + Vector3.up * 1.2f - eye; float ang = near != null ? Vector3.Angle(cam.transform.forward, near.at - eye) : 180; if (still > .5f && want.sqrMagnitude > .05f) { var e = Quaternion.LookRotation(want).eulerAngles; float k = 1 - Mathf.Exp(-dt * 2.2f); yaw = Mathf.LerpAngle(yaw, e.y, k); pitch = Mathf.LerpAngle(pitch, Mathf.DeltaAngle(0, e.x), k); }
            bool sees = near != null && ang < 13; busy = sees && Paw.Hold; if (busy) { hold += dt; if (!near.seen && hold > .8f) { near.seen = true; seen++; hold = 0; if (near.bad) { Play("breath", .5f); Show(Say.T(near.badE, near.badF) + "   " + Named("Hold E", "Maintiens E"), 99); } else { near.done = true; Play("tap", .3f); Show(Say.T(near.okE, near.okF), 3); } } else if (near.seen && !near.done && hold > 1.5f) { near.done = true; fixed_++; hold = 0; Play("latch", .7f); if (near.prop != null) Destroy(near.prop); Show(Say.T(near.fixE, near.fixF), 4.4f); } } else hold = 0;
            ring.rectTransform.sizeDelta = new Vector2(80 * Mathf.Clamp01(hold / (near != null && near.seen ? 1.5f : .8f)), 4); { var v = near != null ? cam.WorldToViewportPoint(near.at) : -Vector3.one; bool on = v.z > .1f && !busy; mark_.gameObject.SetActive(on); if (on) { var size = ((RectTransform)ui).rect.size; mark_.rectTransform.anchoredPosition = new Vector2((v.x - .5f) * size.x, (v.y - .5f) * size.y); var c = Warm; c.a = sees ? 1 : .45f + .2f * Mathf.Sin(t * 4); mark_.color = c; } } count.text = seen + " / " + all.Count; if (t > shown && signB.gameObject.activeSelf) signB.gameObject.SetActive(false); if (t > 26) Tip("", ""); if (s >= total - .05f && (seen >= all.Count && all.All(p => p.done) || go > .5f && t - 3 > shown || t > shown + 12)) Over();
        }
        void Show(string line, float seconds) { sign.text = line; signB.gameObject.SetActive(true); shown = t + seconds; }
        void Over()
        {
            int left = all.Count(p => p.bad && !p.done); if (left > 0 && Tour.road != null) { var p = all.First(x => x.bad && !x.done); Tour.road.Tell(new Duo("Forty kilometres out you hear it, and you pull over. " + p.badE + " Fifteen people wake up because you were in a hurry.", "Au bout de quarante kilomètres tu l'entends, et tu t'arrêtes. " + p.badF + " Quinze personnes se réveillent parce que t'étais pressé."), "nadia", 95); }
            Speak(Role.Stagehand, left == 0 ? faults > 2 ? "You do that every night? ...Every night. Okay. I'd sleep in your bus." : "All good? Then go. Safe roads." : "All good?", left == 0 ? faults > 2 ? "Tu fais ça tous les soirs ? ...Tous les soirs. D'accord. Moi je dormirais dans ton bus." : "C'est bon ? Alors file. Bonne route." : "C'est bon ?", 3); Like(Role.TourManager, .02f, left == 0 ? .08f : -.02f, "walks round the bus every night, and once a week it saves us."); End(Worth);
        }
        protected override float Limit => 240; protected override float Worth => Mathf.Clamp01(seen / (float)Mathf.Max(1, all.Count) * .5f + fixed_ / (float)Mathf.Max(1, faults) * .5f);
        protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.Euler(pitch, yaw, 0)); if (torch != null) torch.transform.SetPositionAndRotation(eye + cam.transform.right * .18f - Vector3.up * .22f, Quaternion.Slerp(torch.transform.rotation, cam.transform.rotation, 1 - Mathf.Exp(-Time.deltaTime * 11))); }
        protected override void Close() { Jobs.lift = 0; }

        protected override void Hands(Auto b, float dt)
        {
            Point p = null; float best = Mathf.Lerp(2.6f, 3.4f, b.skill); foreach (var x in all) { if (x.done) continue; float d = Vector3.Distance(x.at, eye); if (d < best) { best = d; p = x; } } if (p == null || b.skill < .3f && p.at.x > -9 && p.at.x < -8) { b.move.y = 1; b.Seen("p", false); return; } LookAt(b, p.at, eye, dt); if (Vector3.Angle(cam.transform.forward, p.at - eye) < 11 && b.Seen("p", true, .2f)) b.hold = true;
        }
    }
}
