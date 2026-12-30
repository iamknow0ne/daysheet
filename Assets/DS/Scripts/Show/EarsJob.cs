using System.Collections.Generic;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // Monitors. Five people, five private mixes, and nobody can talk: they look at you, point at something and then up or down. Whoever you look at is the one whose ears you are in.
    public partial class EarsJob : Job
    {
        public static bool check; bool rehearse; public override string Title => rehearse ? Say.T("Soundcheck", "Les balances") : Say.T("The show", "Le concert");
        static readonly string[] En = { "DRUMS", "BASS", "GTR L", "GTR R", "TRACKS", "VOX", "CLICK" }, Fr = { "BATT", "BASSE", "GTR G", "GTR D", "SÉQ", "VOIX", "CLIC" };
        static readonly string[] PointE = { "at the drums", "at the bass", "at the left guitar", "at the right guitar", "at the laptop", "at the singer", "at their wrist, tapping" }, PointF = { "la batterie", "la basse", "la guitare de gauche", "la guitare de droite", "l'ordinateur", "le micro du milieu", "son poignet, en tapotant" };
        class Ear { public Role role; public Person who; public Actor body; public Vector3 at; public int own; public readonly float[] mix = new float[7]; public int want = -1, way; public float goal, since = -1, mood = .7f, next; public bool pack, seen; public string name = ""; public Text pin; }
        readonly List<Ear> five = new List<Ear>(); Ear cue; Faders desk; Text top, sign; Image signB; Vector3 eye; int at = -1, done, asked, late, wrong, check_; float between, sum, n, spoken, looked; bool settled;
        static readonly (Role, Vector3, int)[] Marks = { (Role.Vocals, new Vector3(1, -3.6f, 34.45f), 5), (Role.LeadGuitar, new Vector3(3.55f, -3.6f, 34.95f), 2), (Role.RhythmGuitar, new Vector3(-1.55f, -3.6f, 34.95f), 3), (Role.Bass, new Vector3(-2.2f, -3.6f, 36.7f), 1), (Role.Drums, new Vector3(1, -3.2f, 38.25f), 0) };

        protected override void Open()
        {
            rehearse = check; check = false; Gig.held = true; Gig.It?.Halt(.2f); Gig.It?.Go(rehearse ? Phase.Soundcheck : Phase.Set); if (Sounds.Where != Room.Stage) Ev.Entered?.Invoke("mons"); eye = Site.Out(new Vector3(7.0f, -3.6f, 36.1f)) + Vector3.up * 1.64f; foreach (var s in Spot.All) if (s.place == "mons" && s.only.Contains("monitors")) eye = s.transform.position + Vector3.up * 1.64f; cam.fieldOfView = 64;
            foreach (var (r, p, own) in Marks) { var e = new Ear { role = r, who = Who(r), at = Site.Out(p) + Vector3.up * (r == Role.Drums ? 1.15f : 1.6f), own = own, next = Random.Range(4f, 30f) }; for (int i = 0; i < 7; i++) e.mix[i] = Mathf.Clamp01((i == own ? .72f : i == 6 ? .5f : i == 0 ? .5f : i == 5 ? .45f : .34f) + Random.Range(-.05f, .05f)); e.name = e.who != null ? e.who.Short : r.ToString(); foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.who != null && a.who == e.who) e.body = a; five.Add(e); }
            var to = Site.Out(new Vector3(.6f, -2.2f, 35.6f)) - eye; yaw = Quaternion.LookRotation(to).eulerAngles.y; pitch = 6; if (!rehearse) Blue(eye, eye + to); desk = new Faders(this, Say.french ? Fr : En); desk.marks = false; cue = five[0]; Take(cue); Deck.ears = true; Sounds.duck = .4f;
            var tp = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 404), new Vector2(560, 42), Dark, 1.8f); top = Label(tp.transform, 24, new Vector2(.5f, .5f), Vector2.zero, Warm); signB = Slab(ui, new Vector2(.5f, .5f), new Vector2(0, 210), new Vector2(760, 62), Dark, 1.4f); sign = Label(signB.transform, 27, new Vector2(.5f, .5f), Vector2.zero, Color.white); signB.gameObject.SetActive(false); Jobs.lift = 350;
            if (rehearse) { Tour.speed = 45 * Tour.secondsPerMinute / 130f; Gig.It?.Play("glass", 50, true); check_ = 0; five[0].next = 2; for (int i = 1; i < 5; i++) five[i].next = 9999; Tip("Look at whoever looks at you. A/D: what they point at. W/S: more, less", "Regarde qui te regarde. A/D : ce qu'on te montre. W/S : plus, moins"); }
            else { float len = 0; foreach (var id in SetJob.songs) len += Songs.Get(id).end + 9; Tour.speed = SetJob.minutes * Tour.secondsPerMinute / Mathf.Max(60, len); between = 5; Speak(Role.HouseSound, "Packs are on. They're walking.", "Les boîtiers sont allumés. Ils y vont.", 2.4f); Tip("Look at whoever looks at you. A/D: what they point at. W/S: more, less. R: a fresh battery", "Regarde qui te regarde. A/D : ce qu'on te montre. W/S : plus, moins. R : une pile neuve"); }
        }
        void Take(Ear e) { cue = e; for (int i = 0; i < 7; i++) desk.v[i] = e.mix[i]; Hear(); }
        // Their mix in your own ears.
        void Hear() { var m = cue.mix; float[] o = { m[0], m[0], m[0] * .8f, m[0] * .5f, m[1], m[2], m[3], m[4], m[5], m[6] }; for (int i = 0; i < 10; i++) Deck.ear[i] = o[i]; }

        protected override void Step(float dt)
        {
            Head(-400, 400, -30, 55); Clear(eye, .7f, 1.3f); foreach (var e in five) { if (e.pin == null) { e.pin = Label(ui, 22, Vector2.zero, Vector2.zero, Warm); e.pin.rectTransform.sizeDelta = new Vector2(260, 60); } bool wants = e.since >= 0; e.pin.text = (wants ? "<size=34>•</size>\n" : "") + (e == cue || wants ? e.name : ""); e.pin.color = e == cue ? Color.white : Warm; Pin(e.pin, e.at + Vector3.up * .42f); } var g = Gig.It; if (g == null) { End(.5f); return; } if (!rehearse && !g.playing) { between -= dt; if (between <= 0) { at++; if (at >= SetJob.songs.Length) { Over(); return; } g.Play(SetJob.songs[at]); between = 7.5f; Crowd.Cheer(at == 0 ? 1 : .5f); } }
            var f = cam.transform.forward; Ear look = null; float best = 11; foreach (var e in five) { if (e.body != null && e.body.head != null) e.at = e.body.head.position; float a = Vector3.Angle(f, e.at - eye); if (a < best) { best = a; look = e; } } if (look != null && look != cue) { looked += dt; if (looked > .16f) { looked = 0; Take(look); Play("switch", .12f); } } else looked = 0;
            Wants(dt); int was = desk.at; float d = desk.Step(dt, .42f); if (desk.moved) { cue.mix[desk.at] = desk.v[desk.at]; Hear(); Judge(cue, desk.at, d); }
            for (int i = 0; i < 7; i++) { float b = i == 0 ? Mathf.Max(g.kick, g.snare) : i == 5 ? g.song != null && g.song.Singing(g.time) ? 1 : 0 : i == 6 ? g.beatPhase < .3f ? 1 : 0 : .8f; desk.meter[i] = Mathf.Lerp(desk.meter[i], g.playing ? desk.v[i] * Mathf.Lerp(.55f, 1.02f, b) : 0, 1 - Mathf.Exp(-dt * 18)); } desk.Draw(t);
            if (Paw.Alt && cue.pack) { cue.pack = false; done++; cue.mood += .1f; cue.since = -1; Play("latch", .7f); Play("switch", .4f); Speak(Role.Backline, "Pack swapped. He never stopped playing.", "Boîtier changé. Il a pas arrêté de jouer.", 2.2f); Free(cue); }
            float m = 0; foreach (var e in five) m += Mathf.Clamp01(e.mood); sum += m / 5 * dt; n += dt; string w = ""; foreach (var e in five) if (e.since >= 0) w += (w == "" ? "" : "     ") + (e == cue ? "<color=#ffffff>" + e.name + "</color>" : e.name); top.text = cue.name + (w == "" ? "" : "<color=#ffffff70>     |     </color>" + w); Sign(); if (rehearse && check_ >= 5) Over();
        }

        // They want something, or a battery is dying. In the afternoon one after the other; at night whenever it hurts.
        void Wants(float dt)
        {
            foreach (var e in five)
            {
                if (e.since < 0)
                {
                    if (!rehearse && !Gig.It.playing) continue; if (t < e.next) { e.mood = Mathf.MoveTowards(e.mood, .8f, dt * .004f); continue; } if (!rehearse && Waiting() >= 3) { e.next = t + 4; continue; } asked++; e.since = t; e.seen = false; e.pack = !rehearse && Random.value < .14f;
                    if (!e.pack) { do e.want = Random.Range(0, 7); while (e.want == 4 && Random.value < .6f); e.way = e.mix[e.want] > .62f ? -1 : e.mix[e.want] < .32f ? 1 : Random.value < (e.want == e.own ? .85f : .5f) ? 1 : -1; e.goal = Mathf.Clamp(e.mix[e.want] + e.way * Random.Range(.16f, .30f), .05f, .96f); } e.body?.Look(cam.transform); e.body?.Feel(e.mood < .45f ? "annoyed" : "focus"); Play("switch", .05f); continue;
                }
                float wait = t - e.since; if (e == cue && !e.seen) { e.seen = true; } e.mood -= dt * (wait > 7 ? .030f : .008f) * (rehearse ? .4f : 1); if (wait > 16 && Time.time > spoken) { spoken = Time.time + 22; late++; if (e.role == Role.Vocals) Speak(Role.Vocals, "Ears! ...Sorry. Ears.", "Les ears ! ...Pardon. Les ears.", 2); else e.body?.Feel("annoyed"); }
                if (wait > 34) { e.since = -1; e.pack = false; e.mood -= .15f; e.next = t + Random.Range(18f, 30f); Free(e); Like(e.role, -.03f, -.08f, "didn't look at me once when my ears were gone."); if (rehearse) Next(e); }
            }
        }
        int Waiting() { int k = 0; foreach (var e in five) if (e.since >= 0) k++; return k; }
        void Judge(Ear e, int i, float d)
        {
            if (e.since < 0) { if (Mathf.Abs(d) > .001f) e.mood -= Mathf.Abs(d) * .25f; return; } if (e.pack) return; if (i != e.want) { e.mood -= Mathf.Abs(d) * .35f; if (Mathf.Abs(d) > .002f && Time.time > spoken) { spoken = Time.time + 6; wrong++; } return; }
            float left = (e.goal - e.mix[i]) * e.way; if (left > .02f) return; float took = t - e.since; e.mood = Mathf.Clamp01(e.mood + (took < 6 ? .16f : took < 12 ? .09f : .04f)); done++; e.since = -1; e.next = t + Random.Range(16f, 34f); e.body?.Feel("smile"); Play("switch", .16f); if (took < 5) Like(e.role, .012f, .025f, "had it fixed before I had finished pointing."); Free(e); if (rehearse) Next(e);
        }
        void Next(Ear e) { e.next = 9999; if (e.mix[0] >= 0 && Random.value < .45f && e.mood < 1.2f && !settled) { e.next = t + 1.5f; settled = true; return; } settled = false; check_++; if (check_ < 5) five[check_].next = t + 1.2f; }
        void Free(Ear e) => e.body?.Look(null);

        // What the hands say. Only if you are looking.
        void Sign()
        {
            bool on = cue.since >= 0; if (signB.gameObject.activeSelf != on) signB.gameObject.SetActive(on); if (!on) return; bool she = cue.who != null && cue.who.look.woman; if (cue.pack) { sign.text = Say.T(cue.name + " taps the pack on " + (she ? "her" : "his") + " belt. Its light is red", cue.name + " tape sur son boîtier. La diode est rouge"); return; }
            bool own = cue.want == cue.own; string up = cue.way > 0 ? Say.T("thumb up", "pouce en l'air") : Say.T("palm down", "la main vers le bas"); sign.text = own ? Say.T(cue.name + " points at " + (she ? "herself" : "himself") + ", " + up, cue.name + " se montre " + (she ? "elle-même" : "lui-même") + ", " + up) : cue.name + Say.T(" points " + PointE[cue.want] + ", ", " montre " + PointF[cue.want] + ", ") + up;
        }

        void Over()
        {
            float q = Worth; if (rehearse) { Speak(Role.Vocals, q > .7f ? "That's my head. That's exactly the inside of my head." : "It's fine. It's... fine.", q > .7f ? "C'est ma tête. C'est exactement l'intérieur de ma tête." : "Ça va. Ça... ça va.", 3); Like(Role.Vocals, .02f, q * .06f, "made my ears at soundcheck without one sigh."); End(q); return; }
            Crowd.Cheer(.6f); foreach (var e in five) { float v = Mathf.Clamp01(e.mood) - .55f; Like(e.role, v * .06f, v * .16f, v > .15f ? "was looking at me every time I looked over." : "left me alone up there tonight."); } Speak(Role.Backline, q > .72f ? "Nobody threw anything. That's a review." : q > .5f ? "They're talking to each other. Good sign." : "Give them ten minutes before you go in there.", q > .72f ? "Personne a rien jeté. C'est une critique, ça." : q > .5f ? "Ils se parlent. Bon signe." : "Laisse-leur dix minutes avant d'entrer.", 3.6f); End(q);
        }
        protected override float Worth => n > 1 ? Mathf.Clamp01((rehearse ? 1.92f : 1) * (sum / n * (rehearse ? .82f : .70f) + (asked > 0 ? done / (float)asked : 0) * (rehearse ? .18f : .30f) - wrong * .01f) - (rehearse ? .69f : 0)) : .3f;
        protected override void View() { cam.transform.SetPositionAndRotation(eye, Quaternion.Euler(pitch, yaw, 0)); }
        protected override void Close() { foreach (var e in five) Free(e); Gig.held = false; Gig.It?.Halt(1); Gig.It?.Go(rehearse ? Phase.Off : Phase.After); Deck.ears = false; Sounds.duck = 1; Jobs.lift = 0; }
    }
}
