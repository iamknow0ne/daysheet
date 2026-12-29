using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Playing the show. Your hands know the songs; what runs out is attention. Where you look is what you give it to: your hands, the drummer, the faces in front, the tech in the dark.
    public class SetJob : Job
    {
        public override string Title => Say.T("The show", "Le concert"); public static string[] songs = { "cold", "glass", "signal" }; public static float minutes = 75;       // of the day that go by while these are played
        float tight, breath = 1, sum, n, nodAt = -1, dip, smile, hot; int at, good, bad; Vector3 spot, step; Transform axe; Role role; readonly List<(Role r, Vector3 p)> mates = new List<(Role, Vector3)>(); float mateWhen = 14, mateTill; int mate = -1, caught, missed; float gaze; string trouble = ""; float troubleWhen, fixAt; bool asked; float between, room_; string tipFor = ""; Vector3 side = Site.Out(new Vector3(6.3f, -1.95f, 36.0f));
        static readonly (Role, Vector3)[] Marks = { (Role.Vocals, new Vector3(1, -3.6f, 34.45f)), (Role.LeadGuitar, new Vector3(3.55f, -3.6f, 34.95f)), (Role.RhythmGuitar, new Vector3(-1.55f, -3.6f, 34.95f)), (Role.Bass, new Vector3(-2.2f, -3.6f, 36.7f)), (Role.Drums, new Vector3(1, -3.2f, 38.25f)) };

        protected override void Open()
        {
            role = Tour.me != null ? Tour.me.role : Role.RhythmGuitar; bool known = false; foreach (var h in Marks) { var m = (h.Item1, Site.Out(h.Item2)); if (m.Item1 == role) { spot = m.Item2; known = true; } else mates.Add(m); } if (!known) { role = Role.RhythmGuitar; spot = Site.Out(Marks[2].Item2); mates.RemoveAll(m => m.r == role); } if (role == Role.Drums && Backline.marks.TryGetValue("Seat", out var st)) spot = st.position - Vector3.up * .53f;
            Gig.held = true; Gig.It?.Halt(.2f); Gig.It?.Go(Phase.Set); Deck.ears = true; Sounds.duck = .4f; if (Sounds.Where != Room.Stage) Ev.Entered?.Invoke("stage"); Deck.mine = role == Role.LeadGuitar ? 5 : role == Role.RhythmGuitar ? 6 : role == Role.Bass ? 4 : role == Role.Vocals ? 8 : 1; Deck.mineLevel = 1;
            var b = Tour.me?.body; tight = .62f + (b != null ? b.hands * .18f - b.drunk * .3f - Tour.me[Need.Sleep] * .12f : .1f); room_ = Crowd.mood; float len = 0; foreach (var s in songs) len += Songs.Get(s).end + 9; Tour.speed = minutes * Tour.secondsPerMinute / Mathf.Max(60, len); yaw = 180 + Site.Turn; pitch = 4;
            string a = role == Role.LeadGuitar ? "Guitar7" : role == Role.RhythmGuitar ? "Guitar8" : role == Role.Bass ? "Bass5" : null; if (a != null) axe = Thing(a, spot, Quaternion.identity).transform; if (axe != null) foreach (Transform c in axe) if (c.name.EndsWith("_Strap")) c.gameObject.SetActive(false); cam.fieldOfView = 72; Speak(Role.TourManager, "House lights going. Have a good one.", "Noir salle. Allez, merde.", 3); Crowd.Cheer(1); between = 5.5f; at = -1; troubleWhen = Random.Range(45f, 110f);
            Tip("Look around: attention goes where you look.   Space: nod on the beat", "Regarde autour de toi : ton attention va là où tu regardes.   Espace : bouge la tête sur le temps");
        }

        // Whoever stands where your eyes are, your own body included, must not be seen from the inside.
        readonly List<Actor> hidden = new List<Actor>(); float hideAt;
        void Hide() { if (Time.time < hideAt) return; hideAt = Time.time + .4f; foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (!hidden.Contains(a) && ((a.who != null && a.who.isPlayer) || (a.transform.position - spot).sqrMagnitude < .5f)) { a.Show(false); hidden.Add(a); } }

        protected override void Step(float dt)
        {
            Hide(); Head(-400, 400, -50, 68); var g = Gig.It; if (g == null) { End(.5f); return; } step = Vector3.ClampMagnitude(step + Quaternion.Euler(0, yaw, 0) * new Vector3(Paw.Move.x, 0, Paw.Move.y) * (dt * 1.1f), role == Role.Drums ? 0 : .9f); dip = Mathf.MoveTowards(dip, 0, dt * 4.5f); smile = Mathf.MoveTowards(smile, 0, dt * .3f);
            if (!g.playing) { Pause(dt); return; } if (t > 24 && tipFor == "") Tip("", "");
            var p = g.part; if (p == null) return; float hard = p.kind == "solo" ? role == Role.LeadGuitar ? 1 : .6f : p.kind == "riff" ? .8f : p.kind == "breakdown" ? .55f : p.kind == "verse" ? .5f : p.kind == "chorus" ? .38f : p.kind == "pre" ? .6f : .12f; Vector3 eye = Eye(), f = cam.transform.forward;
            bool hands = pitch > 40, crowd = !hands && Vector3.Angle(f, Site.T * Vector3.back) < 48, off = Vector3.Angle(f, side - eye) < 15; int m = -1; for (int i = 0; i < mates.Count; i++) if (Vector3.Angle(f, mates[i].p + Vector3.up * 1.6f - eye) < 13) m = i;
            // time: it leaks in the hard parts, comes back with the eyes on the neck, a look at the drummer, or your own neck moving with the kick
            float leak = hard * (.030f + (1 - breath) * .03f + (Tour.me != null ? Tour.me.body.drunk * .05f : 0)); tight -= leak * dt; if (hands) tight += .075f * dt; if (m >= 0 && mates[m].r == Role.Drums) tight += .06f * dt;
            if (Paw.Nod) Nod(g, hard); breath = Mathf.MoveTowards(breath, 1, dt * (Paw.Move.sqrMagnitude > .1f ? .02f : hard < .3f ? .09f : .035f)); if (breath < .35f && Time.time > hot) { hot = Time.time + 3.5f; Play("breath", .8f); }
            // the room: it wants to be looked at, most of all when the chorus opens and when nothing is played
            float open = p.kind == "chorus" ? 1 : p.kind == "silence" || p.kind == "breakdown" ? .8f : .35f; room_ += (crowd ? .022f * open : hands ? -.010f : -.004f) * dt * (g.energy + .3f); room_ += (tight - .55f) * .010f * dt; room_ = Mathf.Clamp(room_, .12f, 1); Crowd.mood = room_; Mates(dt, m, eye); Trouble(dt, g, off, hands, p);
            tight = Mathf.Clamp(tight, .08f, 1); float sour = trouble == "string" ? -.022f : 0; Deck.mineBend = Mathf.MoveTowards(Deck.mineBend, sour, dt * .03f); float slack = Mathf.Max(0, .62f - tight); Deck.mineLate = slack * .19f * (Mathf.PerlinNoise(t * .9f, 3) * 2 - .75f); Deck.mineLevel = Mathf.MoveTowards(Deck.mineLevel, trouble == "swap" ? 0 : trouble == "pick" ? .35f : Mathf.Lerp(.55f, 1, tight * 1.4f), dt * 3); sum += tight * dt; n += dt;
        }
        // On the beat or not: the body tells the hands where the time is.
        void Nod(Gig g, float hard) { dip = 1; float spb = 60 / g.part.bpm, e = Mathf.Min(g.beatPhase, 1 - g.beatPhase) * spb; if (e < .085f) { good++; tight += .020f; room_ += .0015f; breath -= .011f; } else { bad++; tight -= .018f; breath -= .008f; } }

        // Somebody in the band looks over. Being there for that second is what people remember of a show.
        void Mates(float dt, int looked, Vector3 eye)
        {
            if (mate < 0) { if (t < mateWhen || trouble == "swap") return; mate = Random.Range(0, mates.Count); mateTill = t + 4.6f; var a = Body(mates[mate].r); a?.Look(cam.transform); a?.Feel("smile"); if (caught + missed == 0) Tip(Say.T(Name(mates[mate].r) + " is looking at you", ""), Name(mates[mate].r) + " te cherche du regard"); return; }
            gaze = looked == mate ? gaze + dt : 0; var r = mates[mate].r; if (gaze > .45f) { caught++; smile = 1; tight += .05f; room_ += .01f; Like(r, .05f, .02f, "looked over and grinned in the middle of the set."); Next(r); } else if (t > mateTill) { missed++; Next(r); }
        }
        void Next(Role r) { var a = Body(r); a?.Look(null); a?.Feel("focus"); mate = -1; gaze = 0; mateWhen = t + Random.Range(13f, 26f); Tip("", ""); }
        static string Name(Role r) { var p = Who(r); return p != null ? p.Short : r.ToString(); }
        static Actor Body(Role r) { foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.who != null && a.who.role == r) return a; return null; }

        void Trouble(float dt, Gig g, bool toTech, bool hands, SongPart p)
        {
            if (trouble == "" && t > troubleWhen) { trouble = role == Role.Vocals || role == Role.Drums ? "pick" : Random.value < .6f ? "string" : "pick"; troubleWhen = t; asked = false; Play(trouble == "string" ? "string_snap" : "pick_drop", .9f); tight -= .12f; }
            if (trouble == "string") { if (t - troubleWhen > 4 && !asked) Tip("A string has gone. Look at " + Name(Role.Backline) + " at the side of the stage and click", "Une corde a lâché. Regarde " + Name(Role.Backline) + " en coulisse et clique"); if (toTech && Paw.Do) { asked = true; fixAt = Mathf.Min(t + 9, t + Mathf.Max(1.5f, p.end - g.time)); Speak(Role.Backline, "Got it. At the break.", "Vu. Au prochain break.", 2); Tip("", ""); } if (asked && t > fixAt) { trouble = "swap"; fixAt = t + 3.4f; Play("jack_out", .7f); Play("jack_in", .5f); } if (!asked && t - troubleWhen > 40) { trouble = "done"; Deck.mineBend = 0; } }
            else if (trouble == "swap") { if (axe != null) axe.gameObject.SetActive(t > fixAt - 1.2f); if (t > fixAt) { trouble = "done"; tight = Mathf.Max(tight, .6f); Play("jack_in", .7f); Like(Role.Backline, .04f, .05f, "gave me a clean sign when the string went."); } }
            else if (trouble == "pick") { if (t - troubleWhen > 3) Tip("You dropped it. Look down at your hands and click for the spare", "Médiator par terre. Regarde tes mains et clique pour prendre l'autre"); if ((hands && Paw.Do) || t - troubleWhen > 25) { trouble = "done"; Tip("", ""); } }
        }

        // Between songs: water, a tuner, somebody talks. Then the click again.
        void Pause(float dt)
        {
            between -= dt; breath = Mathf.MoveTowards(breath, 1, dt * .12f); if (Paw.Do && between > 1 && Tour.me != null) { Tour.me[Need.Water] -= .12f; Play("sip", .6f); breath = Mathf.Min(1, breath + .25f); } if (between > 0) return; at++;
            if (at >= songs.Length) { Finish(); return; } if (trouble == "done") { trouble = ""; troubleWhen = t + Random.Range(70f, 160f); } Tip("", ""); Gig.It.Play(songs[at]); between = 7.5f; Crowd.Cheer(at == 0 ? 1 : .5f);
        }
        protected override float Worth => n > 1 ? Mathf.Clamp01(sum / n * .55f + room_ * .3f + Mathf.Clamp01(caught / Mathf.Max(1f, caught + missed)) * .2f) : .3f;
        void Finish()
        {
            float q = Worth; if (Tour.me != null) { Tour.me.body.rush = Mathf.Max(Tour.me.body.rush, .6f + q * .4f); Tour.me.body.back -= .04f; } Crowd.Cheer(.6f + .4f * q);
            if (bad > good * .8f && good + bad > 20) Speak(Role.FrontOfHouse, "Good one. You were fast.", "C'était bien. Vous étiez speed.", 3); else if (q > .72f) Speak(Role.FrontOfHouse, "That was the one. Whatever you ate today, eat it again.", "Celle-là, c'était la bonne. Remange pareil demain.", 3.5f); else if (q > .5f) Speak(Role.FrontOfHouse, "Good one.", "C'était bien.", 2.5f); else Speak(Role.FrontOfHouse, "We've had better Fridays. Nobody noticed. I did.", "On a connu mieux. Personne a entendu. Moi si.", 3.5f); End(q);
        }

        Vector3 Eye() => spot + step + Vector3.up * (role == Role.Drums ? 1.22f : 1.64f);
        protected override void View()
        {
            var g = Gig.It; float k = g != null && g.playing ? g.kick : 0, d = Mathf.Sin(dip * Mathf.PI) * (dip > 0 ? 1 : 0); var q = Quaternion.Euler(pitch + d * 10, yaw, Mathf.Sin(t * .8f) * .25f); cam.transform.SetPositionAndRotation(Eye() + new Vector3(0, -d * .07f - k * .0025f, 0) + Quaternion.Euler(0, yaw, 0) * new Vector3(0, 0, .06f + d * .05f), q); if (axe == null) return;
            var hip = Quaternion.Euler(0, 180 + Site.Turn + Mathf.DeltaAngle(180 + Site.Turn, yaw) * .92f, 0); var at_ = spot + step + hip * new Vector3(.06f, .98f - d * .02f, .20f); axe.SetPositionAndRotation(at_, hip * Quaternion.Euler(-14, 0, 0) * Quaternion.Euler(0, 0, 62));
        }
        protected override void Close() { foreach (var a in hidden) if (a != null && (a.who == null || !a.who.isPlayer)) a.Show(true); Gig.held = false; Gig.It?.Halt(1); Gig.It?.Go(Phase.After); Deck.ears = false; Deck.mine = -1; Deck.mineLate = Deck.mineBend = 0; Deck.mineLevel = 1; Sounds.duck = 1; }
    }
}
