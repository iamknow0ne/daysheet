using System.Collections.Generic;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // The one who plays the dark. The looks were written in the afternoon; at night somebody has to press the button exactly when the song turns over, and hit the accents by hand.
    // mode 0: the show. 1: the afternoon, one song. 2: the focus, lamp by lamp.
    public partial class LightsJob : Job
    {
        public static int mode; int m; public override string Title => m == 0 ? Say.T("The show", "Le concert") : m == 1 ? Say.T("Soundcheck", "Les balances") : Say.T("Focus", "Le pointage");
        static readonly string[] Look = { "intro", "verse", "riff", "pre", "chorus", "breakdown", "silence", "solo", "outro" }; static readonly string[] En = { "BLUE BREATH", "CURTAIN", "FLIP", "CLIMB", "WIDE OPEN", "DARK HITS", "ONE LAMP", "WHITE ON HIM", "LET GO" }, Fr = { "SOUFFLE BLEU", "RIDEAU", "BASCULE", "MONTÉE", "GRAND LARGE", "NOIR ET COUPS", "UNE LAMPE", "BLANC SUR LUI", "LÂCHER" };
        static readonly Color[] Tint = { new Color(.25f, .5f, 1), new Color(.4f, .55f, .9f), new Color(.8f, .35f, .3f), new Color(.9f, .8f, .5f), new Color(1, .7f, .3f), new Color(.6f, .1f, .1f), new Color(.85f, .85f, .9f), Color.white, new Color(.5f, .4f, .6f) };
        Image[] pads, blocks; Text[] padT; RectTransform track, head; Text say, nextT; int pick, live = -1, at = -1, hits, tries, late; SongPart early; int lay = -1; float sum, n, between, strobe, tired, said, flashAt = -9, room = .6f, goAt = -9, lastCrash = -9; Vector3 eye; bool told; string[] songs; readonly List<float> gos = new List<float>(); Song laid;

        protected override void Open()
        {
            m = mode; mode = 0; if (Sounds.Where != Room.Hall) Ev.Entered?.Invoke("foh"); eye = Site.Out(new Vector3(1.75f, -3.3f, 21.72f)) + Vector3.up * 1.68f; foreach (var s in Spot.All) if (s.place == "foh" && s.only.StartsWith("lights")) eye = s.transform.position + Vector3.up * 1.68f; yaw = Site.Turn; pitch = 3; cam.fieldOfView = 64; room = Crowd.mood; songs = m == 1 ? new[] { "glass" } : SetJob.songs; if (m == 2) { Focus(); return; }
            Gig.held = true; Gig.It?.Halt(.2f); Gig.It?.Go(Phase.Set); LightRig.hand = "black"; LightRig.handAt = Time.time; Pads(); between = m == 1 ? 3 : 6; float len = 0; foreach (var id in songs) len += Songs.Get(id).end + 9; Tour.speed = (m == 1 ? 60 : SetJob.minutes) * Tour.secondsPerMinute / Mathf.Max(60, len);
            if (m == 0) Speak(Role.HouseLight, "Dimmers are yours. Don't point it at my eyes.", "Les gradas sont à toi. Me vise pas dans les yeux.", 3); else Speak(Role.HouseLight, "Run one song. I'll shout if something doesn't move.", "Fais-en tourner une. Je crie si un truc bouge pas.", 3); Tip("A/D: next look    E: go, when the song turns    Space: hit the accent    R: strobe, briefly", "A/D : l'effet suivant    E : envoyer, quand le morceau bascule    Espace : frapper l'accent    R : strobe, pas longtemps");
        }

        void Pads()
        {
            var s = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 226), new Vector2(1240, 216), Dark); Jobs.lift = 300; pads = new Image[9]; padT = new Text[9]; for (int i = 0; i < 9; i++) { pads[i] = Slab(s.transform, new Vector2(0, 0), new Vector2(13 + 135 * (i + .5f), 48), new Vector2(127, 72), Tint[i] * new Color(.35f, .35f, .35f, 1), 1.6f); Paw.areas.Add(pads[i].rectTransform); padT[i] = Label(pads[i].transform, 17, new Vector2(.5f, .5f), Vector2.zero, Color.white); padT[i].text = Say.french ? Fr[i] : En[i]; padT[i].rectTransform.sizeDelta = new Vector2(120, 60); padT[i].horizontalOverflow = HorizontalWrapMode.Wrap; }
            track = Box(s.transform, new Vector2(.5f, 0), new Vector2(0, 124), new Vector2(1212, 46), new Color(0, 0, 0, .55f)).rectTransform; track.gameObject.AddComponent<RectMask2D>(); head = Box(s.transform, new Vector2(.5f, 0), new Vector2(-404, 124), new Vector2(4, 58), Warm).rectTransform; nextT = Label(s.transform, 23, new Vector2(.5f, 0), new Vector2(0, 178), Warm); nextT.rectTransform.sizeDelta = new Vector2(1200, 40);
        }
        // The song as a strip of coloured tape going by; the present is a third of the way in.
        const float Px = 34; void Lay(Song s) { laid = s; foreach (Transform c in track) Destroy(c.gameObject); blocks = new Image[s.sections.Length]; for (int i = 0; i < s.sections.Length; i++) { var p = s.sections[i]; float w = (p.end - p.start) * Px; blocks[i] = Box(track, new Vector2(0, .5f), Vector2.zero, new Vector2(w - 3, 40), Tint[Idx(p.kind)] * new Color(.5f, .5f, .5f, 1)); blocks[i].rectTransform.pivot = new Vector2(0, .5f); var l = Label(blocks[i].transform, 18, new Vector2(0, .5f), new Vector2(76, 0), Color.white); l.alignment = TextAnchor.MiddleLeft; l.rectTransform.sizeDelta = new Vector2(130, 34); l.text = p.name.ToLowerInvariant(); } }
        static int Idx(string k) { int i = System.Array.IndexOf(Look, k); return i < 0 ? k == "bridge" ? 1 : 8 : i; }

        protected override void Step(float dt)
        {
            if (m == 2) { Focus(dt); return; } Head(Site.Turn - 75, Site.Turn + 75, -32, 50); var g = Gig.It; if (g == null) { End(.5f); return; } if (!g.playing) { Pause(dt); return; } if (laid != g.song) { Lay(g.song); lay = -1; } var p = g.part; if (p == null) return; int pi = System.Array.IndexOf(g.song.sections, p), ni = pi + 1; var nx = ni < g.song.sections.Length ? g.song.sections[ni] : null;
            for (int i = 0; i < blocks.Length; i++) blocks[i].rectTransform.anchoredPosition = new Vector2(202 + (g.song.sections[i].start - g.time) * Px, 0);
            // the look that is written down for what comes next lies ready under the thumb
            float spb = 60 / Mathf.Max(60, p.bpm); bool fits_ = live >= 0 && live == Idx(p.kind); int say_ = fits_ && nx != null ? Idx(nx.kind) : Idx(p.kind); if (say_ != lay) { lay = say_; pick = say_; }
            int s = Paw.Side; if (s != 0) { pick = (pick + s + 9) % 9; Play("switch", .1f); } bool go = Paw.Do && !Paw.used; if (Paw.born) for (int i = 0; i < 9; i++) if (Touched(pads[i].rectTransform, out _)) { pick = i; go = true; Paw.used = true; }
            float into = g.time - p.start, left = p.end - g.time; if (go) Go(g, p, nx, into, left, spb); nextT.text = nx != null && left < 8.2f ? new string('•', Mathf.Clamp(Mathf.CeilToInt(left / spb), 1, 16)) : live < 0 && into > 1.5f ? Say.T("the stage is dark", "la scène est dans le noir") : p.name.ToLowerInvariant();
            bool right = fits_ || p.kind == "outro" && live == 6; if (into > spb * 3 && !right) { if (goAt < p.start - spb * 3 && into < spb * 3 + dt * 2) { late++; sum -= .4f; } room -= dt * .012f; } else room += dt * .008f * (.4f + g.energy); Hits(g, p); Strobe(dt, p); room = Mathf.Clamp(room, .12f, 1); Crowd.mood = room; n += dt; sum += dt * (right ? .92f : .35f);
            for (int i = 0; i < 9; i++) { bool on = i == live; pads[i].color = i == pick ? Color.Lerp(Tint[i], Color.white, .25f) * new Color(.8f, .8f, .8f, 1) : Tint[i] * new Color(on ? .62f : .26f, on ? .62f : .26f, on ? .62f : .26f, 1); padT[i].color = i == pick || on ? Color.white : new Color(1, 1, 1, .6f); } if (t > 34 && !told) { told = true; Tip("", ""); }
        }
        void Go(Gig g, SongPart p, SongPart nx, float into, float left, float spb)
        {
            live = pick; goAt = g.time; LightRig.hand = Look[live]; LightRig.handAt = Time.time; Play("switch", .18f); bool ahead = nx != null && left < into && left < spb * 3 && Idx(p.kind) != live; var target = ahead ? nx : p; float e = (ahead ? left : into) / spb; bool fits = live == Idx(target.kind); if (e > 6) return; float q = (e < .42f ? 1 : e < .85f ? .82f : e < 1.7f ? .58f : e < 3.2f ? .32f : .15f) * (fits ? 1 : .55f); gos.Add(q); room += (q - .4f) * .03f;
            if (q > .9f) { Crowd.Cheer(.25f); if (target.kind == "chorus") { room += .015f; Play("whoo_0", .25f); } } if (ahead) { early = target; }
        }
        // By hand, on the crash.
        void Hits(Gig g, SongPart p)
        {
            int c = Song.Last(g.song.crash, g.time); if (c >= 0) lastCrash = g.song.crash[c]; if (!Paw.Nod) return; LightRig.bump = 1; tries++; float best = 9; foreach (var a in new[] { g.song.crash, p.kind == "breakdown" || p.kind == "silence" ? g.song.kick : g.song.snare }) { int i = Song.Last(a, g.time); if (i >= 0) best = Mathf.Min(best, g.time - a[i]); if (i + 1 < a.Length) best = Mathf.Min(best, a[i + 1] - g.time); } if (best < .11f) { hits++; room += .006f; sum += .25f; } else { room -= .002f; }
        }
        void Strobe(float dt, SongPart p)
        {
            bool on = Paw.AltHold; LightRig.strobing = on; strobe = on ? strobe + dt : Mathf.MoveTowards(strobe, 0, dt * .35f); tired = on ? tired + dt : tired; if (!on) return; room += (p.energy > .75f && strobe < 2.5f ? .02f : -.03f) * dt; if (strobe > 4.5f) { LightRig.strobing = false; if (Time.time > said) { said = Time.time + 25; Speak(Role.HouseLight, "Enough. There are people with eyes in here.", "Stop. Y a des gens avec des yeux, ici.", 2.6f); Like(Role.HouseLight, -.03f, -.08f, "held the strobe until people looked away."); sum -= 3; } }
        }
        void Pause(float dt)
        {
            between -= dt; LightRig.strobing = false; if (nextT != null) nextT.text = ""; if (live != -1 && between < 7) { live = -1; LightRig.hand = "black"; LightRig.handAt = Time.time; } if (between > 0) return; at++; if (at >= songs.Length) { Over(); return; } Gig.It.Play(songs[at]); between = 8.5f; pick = 0; live = -1; Crowd.Cheer(at == 0 ? 1 : .5f); if (m == 1) between = 2;
        }
        void Over()
        {
            float q = Worth; Crowd.Cheer(.5f + q * .5f); float g = 0; foreach (var x in gos) g += x; g /= Mathf.Max(1, gos.Count); if (m == 0) { if (g > .8f) Like(Role.Drums, .05f, .12f, "is a drummer who plays lamps."); Speak(Role.HouseLight, q > .75f ? "You breathe with them. It's annoying, how good that is." : q > .5f ? "Clean. A bit late on the second one." : "The lamps all came on. Eventually.", q > .75f ? "Tu respires avec eux. C'est énervant, tellement c'est bien." : q > .5f ? "Propre. Un peu en retard sur la deuxième." : "Toutes les lampes se sont allumées. À la fin.", 4); } else Speak(Role.HouseLight, "It moves. Save it. Save it twice.", "Ça bouge. Sauvegarde. Deux fois.", 2.6f); End(q);
        }
        protected override float Limit => m == 2 ? 170 : 0; protected override float Worth { get { if (m == 2) return n; float g = 0; foreach (var x in gos) g += x; return Mathf.Clamp01((gos.Count > 0 ? g / gos.Count : 0) * .58f + (n > 1 ? sum / n : .3f) * .35f + Mathf.Min(.14f, hits * .008f) - late * .012f); } }

        // ---------------------------------------------------------------- the focus: five lamps, five crosses of tape, somebody standing on each
        int lamp; Vector3 aim; readonly List<Transform> tape = new List<Transform>(); static readonly Vector3[] Cross = { new Vector3(-2.2f, -3.6f, 36.7f), new Vector3(-1.55f, -3.6f, 34.95f), new Vector3(1, -3.6f, 34.45f), new Vector3(3.55f, -3.6f, 34.95f), new Vector3(1, -3.2f, 37.9f) };
        void Focus()
        {
            eye = Site.Out(new Vector3(1, -4.4f, 31.2f)) + Vector3.up * 1.68f; pitch = 4; cam.fieldOfView = 66; Gig.held = true; Gig.It?.Go(Phase.Build); var yel = Res.Load<Material>("Show/Mat/tape") ?? Res.Load<Material>("Show/Mat/white"); foreach (var c in Cross) { var o = new GameObject("cross").transform; o.SetParent(set); o.position = Site.Out(c) + Vector3.up * .012f; o.rotation = Site.T; for (int k = 0; k < 2; k++) { var q = GameObject.CreatePrimitive(PrimitiveType.Cube); Destroy(q.GetComponent<Collider>()); q.transform.SetParent(o, false); q.transform.localScale = new Vector3(.34f, .006f, .05f); q.transform.localRotation = Quaternion.Euler(0, 45 + 90 * k, 0); if (yel != null) q.GetComponent<Renderer>().sharedMaterial = yel; } tape.Add(o); }
            lamp = 0; aim = new Vector3(1, -3.6f, 33.6f); LightRig.focus = 0; LightRig.focusAt = aim; n = 0; Speak(Role.HouseLight, "I'm up the ladder. Tell me left or right, and not with your hands.", "Je suis sur l'échelle. Dis-moi gauche ou droite, et pas avec les mains.", 3.4f); Tip("Put each lamp on its cross. Move, then hold E to lock it", "Mets chaque lampe sur sa croix. Bouge, puis maintiens E pour bloquer"); Tour.speed = 6; nextT = Label(ui, 26, new Vector2(.5f, 0), new Vector2(0, 118), Warm); between = 0;
        }
        void Focus(float dt)
        {
            Clear(cam.transform.position, .8f);
            var d = Paw.Look * .035f + Paw.Move * (dt * 1.7f); aim += new Vector3(d.x, 0, d.y); aim.x = Mathf.Clamp(aim.x, -4.4f, 6.4f); aim.z = Mathf.Clamp(aim.z, 33.4f, 39f); aim.y = -3.6f; var c = Cross[lamp]; aim.y = c.y; LightRig.focusAt = aim; float e = Vector2.Distance(new Vector2(aim.x, aim.z), new Vector2(c.x, c.z)); nextT.text = Say.T("Lamp ", "Lampe ") + (lamp + 1) + " / 5" + (e < .22f ? "   •" : ""); var to = Quaternion.LookRotation(Site.Out(Vector3.Lerp(c, aim, .5f)) + Vector3.up * .7f - eye); yaw = Mathf.LerpAngle(yaw, to.eulerAngles.y, dt * 2); pitch = Mathf.LerpAngle(pitch, Mathf.DeltaAngle(0, to.eulerAngles.x) * .6f, dt * 2);
            between = Paw.Hold ? between + dt : 0; if (between < .55f) return; between = -9; float q = Mathf.Clamp01(1.12f - e * 1.5f); n += q / 5; Play("ratchet", .6f); if (q < .55f) Speak(Role.HouseLight, "If you say so.", "Si tu le dis.", 1.6f); else if (lamp == 2) Speak(Role.HouseLight, "That's where the singer never stands. Good.", "C'est là que le chanteur va jamais. Parfait.", 2.4f); lamp++; if (lamp >= 5) { Like(Role.HouseLight, .05f, .10f + n * .06f, "focused with me instead of pointing from the floor."); Speak(Role.HouseLight, "Lock it. I'm coming down.", "On bloque. Je descends.", 2.2f); End(n); return; } aim = new Vector3(Random.Range(-2f, 4f), -3.6f, Random.Range(33.6f, 35)); LightRig.focus = lamp;
        }
        protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.Euler(pitch, yaw, 0)); Clear(eye); }
        protected override void Close() { LightRig.hand = null; LightRig.strobing = false; LightRig.focus = -1; Gig.held = false; Gig.It?.Halt(1); Gig.It?.Go(m == 0 ? Phase.After : Phase.Off); Jobs.lift = 0; }
    }
}
