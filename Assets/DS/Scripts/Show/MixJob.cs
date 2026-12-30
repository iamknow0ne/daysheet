using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // Front of house. In the afternoon: line by line, "please" and "thanks", and then all of it at once. At night: four hundred people have eaten the top end, the guitarist has turned himself up, and the voice is what they came for.
    public partial class MixJob : Job
    {
        public static bool check; bool lines, rehearse; public override string Title => rehearse ? Say.T("Soundcheck", "Les balances") : Say.T("The show", "Le concert");
        static readonly string[] En = { "KICK", "SNARE", "TOMS", "CYMB", "BASS", "GTR L", "GTR R", "TRACKS", "VOX" }, Fr = { "GC", "CC", "TOMS", "CYMB", "BASSE", "GTR G", "GTR D", "SÉQ", "VOIX" }, Shot = { "kick", "snare", "t1", "crash1", "bass", "riff", "chug", "seq", "vox" };
        static readonly string[] CallE = { "Kick, please.", "Snare.", "Toms. All of them, slowly.", "Overheads.", "Bass.", "Guitar left.", "Guitar right.", "Tracks.", "Vocal. Sing me something you hate." }, CallF = { "Grosse caisse, s'te plaît.", "Caisse claire.", "Les toms. Tous, doucement.", "Les overs.", "Basse.", "Guitare lead.", "Guitare rythmique.", "Les séquences.", "Voix. Chante-moi un truc que tu détestes." };
        static readonly float[] Sat = { .66f, .62f, .50f, .40f, .60f, .57f, .57f, .44f, .70f }, Weight = { 1, 1, .5f, .5f, 1.2f, 1.1f, 1.1f, .5f, 2.2f };
        Faders desk; readonly float[] push = new float[9], hit = new float[9]; int at = -1, calls; float next, called = -1, room = .6f, sum, n, between, pushAt, ringAt, ring, ringFor, dB = 96, over, said, throwTill, echoed; int ringing = -1, throws, howls, told; Vector3 eye; Text info, meterT; Image dot, bar; AudioSource howl; AudioEchoFilter echo; string pushed = ""; float started; Role who;

        protected override void Open()
        {
            rehearse = check; check = false; lines = rehearse; Gig.held = true; Gig.It?.Halt(.2f); Gig.It?.Go(rehearse ? Phase.LineCheck : Phase.Set); if (Sounds.Where != Room.Hall) Ev.Entered?.Invoke("foh"); eye = Seat(new Vector3(.55f, -3.3f, 21.72f)); yaw = Site.Turn; pitch = 9; cam.fieldOfView = 62; room = Crowd.mood;
            desk = new Faders(this, Say.french ? Fr : En); Deck.desk = new float[10]; for (int i = 0; i < 9; i++) { desk.v[i] = rehearse ? .3f + Random.value * .5f : Sat[i] + Random.Range(-.05f, .05f); desk.mark[i] = Sat[i]; } desk.at = rehearse ? 0 : 8;
            var s = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 402), new Vector2(520, 38), Dark, 1.8f); meterT = Label(s.transform, 21, new Vector2(1, .5f), new Vector2(-74, 0), Color.white); meterT.rectTransform.sizeDelta = new Vector2(140, 34); Box(s.transform, new Vector2(0, .5f), new Vector2(190, 0), new Vector2(340, 7), new Color(1, 1, 1, .14f)); bar = Box(s.transform, new Vector2(0, .5f), new Vector2(20, 0), new Vector2(10, 7), Good); bar.rectTransform.pivot = new Vector2(0, .5f); Box(s.transform, new Vector2(0, .5f), new Vector2(20 + 340 * .8f, 0), new Vector2(3, 18), Bad); s.gameObject.SetActive(!rehearse); dot = Slab(desk.slab.transform, new Vector2(1, 1), new Vector2(-30, -20), new Vector2(18, 18), Color.clear, 4);
            if (rehearse) { Tour.speed = 40 * Tour.secondsPerMinute / 150f; next = 1.5f; Tip("E: call the line, bring the meter to the mark with W/S, E again: thanks", "E : appeler la ligne, amener le niveau au repère avec W/S, E encore : merci"); }
            else { float len = 0; foreach (var id in SetJob.songs) len += Songs.Get(id).end + 9; Tour.speed = SetJob.minutes * Tour.secondsPerMinute / Mathf.Max(60, len); between = 5.5f; pushAt = Random.Range(20f, 30f); ringAt = Random.Range(45f, 75f); Speak(Role.HouseSound, "Room's yours. Don't wake the neighbours.", "La salle est à toi. Réveille pas les voisins.", 3); Tip("A/D: channel    W/S: fader    R: cut what rings    Space: echo on the last word", "A/D : tranche    W/S : fader    R : couper ce qui siffle    Espace : écho sur le dernier mot"); }
            howl = Sounds.It?.Loop("feedback", null, 0);
        }
        static Vector3 Seat(Vector3 paris) { foreach (var s in Spot.All) if (s.place == "foh" && s.only == "mix") return s.transform.position + Vector3.up * 1.66f; foreach (var s in Spot.All) if (s.place == "foh" && s.only.Contains("mix")) return s.transform.position + Vector3.up * 1.66f; return Site.Out(paris) + Vector3.up * 1.66f; }

        protected override void Step(float dt)
        {
            Clear(eye); Head(Site.Turn - 70, Site.Turn + 70, -30, 50); var g = Gig.It; if (g == null) { End(.5f); return; } if (lines) Lines_(dt); else Mix(dt, g);
        }

        // ---- the afternoon
        void Lines_(float dt)
        {
            if (at < 0) { if (t < next && !Paw.Do) return; at = 0; calls = 0; desk.at = 0; Ready(); return; }
            desk.at = at; desk.Step(dt); desk.at = at; bool on = called >= 0; if (on && Time.time > next) { next = Time.time + (Shot[at] == "seq" || Shot[at] == "vox" || Shot[at] == "riff" ? 1.5f : .75f) * Random.Range(.9f, 1.15f); PlayAt("shot_" + Shot[at], Site.At(0, 1.2f, 2), desk.v[at] * 1.2f); hit[at] = 1; } hit[at] = Mathf.MoveTowards(hit[at], .72f, dt * .9f); for (int i = 0; i < 9; i++) desk.meter[i] = i == at && on ? desk.v[i] * Mathf.Lerp(.9f, 1.02f, hit[i]) : Mathf.MoveTowards(desk.meter[i], 0, dt * 1.6f); desk.Draw(t);
            if (Paw.Do && !Paw.used && t - started > .4f) { if (!on) { called = t; next = Time.time + .5f; started = t; Play("talkback", .5f); if (Tour.me != null) Ev.Said?.Invoke(Tour.me, Say.T(CallE[at], CallF[at]), 1.8f); } else if (t - called > 1.6f) { float e = Mathf.Abs(desk.v[at] - desk.mark[at]); sum += Mathf.Clamp01(1.15f - e * 5); n++; called = -1; started = t; Play("talkback", .5f); Ev.Said?.Invoke(Tour.me, Say.T("Thanks.", "Merci."), 1); at++; if (at >= 9) { All(); return; } Ready(); } }
            else if (on && t - called > 16 && told != at + 1) { told = at + 1; Speak(at < 4 ? Role.Drums : at == 4 ? Role.Bass : at == 8 ? Role.Vocals : Role.LeadGuitar, "Is that enough? My arm's getting old.", "Ça suffit ? J'ai le bras qui vieillit.", 2.4f); }
        }
        void Ready() { float w = Sat[at] + Random.Range(-.12f, .12f); desk.mark[at] = Mathf.Clamp(w, .2f, .9f); }
        void All() { lines = false; for (int i = 0; i < 9; i++) { desk.mark[i] = Sat[i]; desk.v[i] = Mathf.Clamp(desk.v[i] + Random.Range(-.16f, .16f), .1f, .95f); } Gig.It.Go(Phase.Soundcheck); Gig.It.Play("glass", 50, true); started = t; Ev.Said?.Invoke(Tour.me, Say.T("Everybody. The chorus, till I wave.", "Tout le monde. Le refrain, jusqu'à ce que je fasse signe."), 2.6f); pushAt = t + 14; ringAt = t + 9999; Tip("Bring every meter to its mark. E: that's it", "Amène chaque niveau à son repère. E : c'est bon"); sum = sum * .5f; n *= .5f; }

        // ---- all of it at once
        void Mix(float dt, Gig g)
        {
            desk.Step(dt); if (!rehearse && !g.playing) { Pause(dt); Sound(dt, false); desk.Draw(t); return; } var p = g.part; if (p == null) return; if (t > 30 && !rehearse && told == 0) { told = 1; Tip("", ""); }
            for (int i = 0; i < 9; i++) desk.mark[i] = Mathf.MoveTowards(desk.mark[i], Mathf.Clamp(Sat[i] + (rehearse ? 0 : Ride(i, p.kind)), .1f, .92f), dt * .5f); Pushes(dt); Ringing(dt, p); Echo(g, dt); Sound(dt, true); desk.Draw(t);
            float e = 0, w = 0; for (int i = 0; i < 9; i++) { e += Mathf.Max(0, Mathf.Abs(desk.v[i] + push[i] - desk.mark[i]) - .042f) * Weight[i]; w += Weight[i]; } float good = Mathf.Clamp01(1.03f - e / w * 13f) * (over > 0 ? .8f : 1) * (ring > .5f ? .6f : 1); sum += good * dt * (rehearse ? .05f : 1); n += dt * (rehearse ? .05f : 1); room = Mathf.Clamp(room + (good - .58f) * .020f * dt * (g.energy + .3f), .1f, 1); if (!rehearse) Crowd.mood = room; Words(g, p, dt);
            if (rehearse) { if (Paw.Do && !Paw.used && t - started > 8 || t - started > 95) { Ev.Said?.Invoke(Tour.me, Say.T("That's us. Thank you, everybody.", "C'est bon pour nous. Merci tout le monde."), 2.4f); Like(Role.Drums, .02f, .05f, "didn't make us play the same bar forty times."); End(Worth); } }
        }
        // What the song asks for from bar to bar.
        static float Ride(int i, string kind)
        {
            switch (kind) { case "solo": return i == 5 ? .20f : i == 6 ? -.10f : 0; case "verse": return i == 8 ? .05f : i == 5 || i == 6 ? -.12f : 0; case "chorus": return i == 8 ? .12f : i == 7 ? .12f : 0; case "breakdown": return i == 0 || i == 4 ? .13f : i == 7 ? -.12f : 0; case "bridge": case "silence": return i == 8 ? .10f : i < 4 ? -.12f : 0; default: return 0; }
        }
        // Somebody on stage has found their volume knob.
        void Pushes(float dt)
        {
            for (int i = 0; i < 9; i++) push[i] = Mathf.MoveTowards(push[i], push[i], dt); if (t < pushAt) return; pushAt = t + Random.Range(9f, 17f) * (rehearse ? .8f : 1); int[] can = { 5, 5, 6, 4, 8, 8, 1 }; int k = can[Random.Range(0, can.Length)]; push[k] = k == 8 ? push[k] < -.1f ? 0 : -.19f : push[k] > .1f ? 0 : .22f; who = k == 5 ? Role.LeadGuitar : k == 6 ? Role.RhythmGuitar : k == 4 ? Role.Bass : k == 8 ? Role.Vocals : Role.Drums; if (push[k] == 0) return; var x = Who(who); string nm = x != null ? x.Short : "";
            if (Time.time > said) { said = Time.time + 12; if (k == 8) Speak(Role.HouseSound, nm + "'s come off the mic.", nm + " s'est " + (x != null && x.look.woman ? "éloignée" : "éloigné") + " du micro.", 2.2f); else if (k == 5 || k == 6) Speak(Role.HouseSound, "Someone's found their volume knob again.", "Y en a un qui a retrouvé son potard.", 2.4f); }
        }
        void Ringing(float dt, SongPart p)
        {
            if (ringing < 0) { if (howl != null) howl.volume = Mathf.MoveTowards(howl.volume, 0, dt * 2); ring = Mathf.MoveTowards(ring, 0, dt); if (t < ringAt || rehearse) return; int[] can = { 8, 8, 2, 4 }; ringing = can[Random.Range(0, can.Length)]; ringFor = 0; return; }
            ringFor += dt; ring = Mathf.Clamp01(ringFor / 6); desk.alarm[ringing] = 1; if (howl != null) { howl.volume = ring * ring * .55f; howl.pitch = ringing == 8 ? 1 : ringing == 2 ? .5f : .34f; }
            if (Paw.Alt) { if (desk.at == ringing) { desk.alarm[ringing] = 0; ringing = -1; ringAt = t + Random.Range(50f, 90f); Play("switch", .5f); if (ringFor < 3) { room += .01f; Speak(Role.HouseSound, "Nice ears.", "Belle oreille.", 1.6f); } } else { Play("switch", .4f); sum -= 1.5f; } }
            else if (ringFor > 8.5f) { howls++; desk.alarm[ringing] = 0; ringing = -1; ringAt = t + Random.Range(60f, 100f); room -= .07f; sum -= 6; foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.who != null && a.who.party == Party.Band) a.Look(cam.transform); Speak(Role.HouseSound, "...Everybody's looking at you, mate.", "...Tout le monde te regarde, là.", 2.6f); }
        }
        // The last word of a line, thrown to the back wall.
        void Echo(Gig g, float dt)
        {
            var w = g.song.words; bool open = false; int i = 0; for (; i + 1 < w.Length; i += 2) if (g.time < w[i] + w[i + 1] + .32f) break; if (i + 1 < w.Length) { float end = w[i] + w[i + 1], gap = i + 2 < w.Length ? w[i + 2] - end : 9; open = gap > 1.15f && g.time > end - .55f && g.time < end + .30f; } dot.color = open ? Warm : new Color(1, .86f, .56f, .12f);
            if (Paw.Nod && Time.time > echoed) { echoed = Time.time + 1; if (open) { throws++; room += .012f; sum += .8f; throwTill = Time.time + 1.6f; Play("switch", .2f); } else { sum -= .5f; throwTill = Time.time + .5f; } Deck.Throw(Mathf.Max(.4f, throwTill - Time.time)); }
        }

        void Sound(float dt, bool on)
        {
            float v = 0, w = 0; for (int i = 0; i < 9; i++) { float o = Mathf.Clamp01(desk.v[i] + push[i]); Deck.desk[i] = Mathf.Clamp01(o * o * 1.55f); float k = i == 0 ? Gig.It.kick : i == 1 ? Gig.It.snare : i == 3 ? Gig.It.crash : i == 8 ? Gig.It.song != null && Gig.It.song.Singing(Gig.It.time) ? 1 : 0 : .85f; float show = on ? o * Mathf.Lerp(.94f, 1.03f, k) + Mathf.PerlinNoise(t * 9, i * 3.7f) * .03f - .015f : 0; desk.meter[i] = Mathf.Lerp(desk.meter[i], show, 1 - Mathf.Exp(-dt * (show > desk.meter[i] ? 26 : 7))); v += o * Weight[i]; w += Weight[i]; }
            if (rehearse) return; float loud = on ? 76 + v / w * 42 + (Gig.It.energy - .7f) * 6 : 86; dB = Mathf.Lerp(dB, loud, dt * .22f); bar.rectTransform.sizeDelta = new Vector2(340 * Mathf.Clamp01((dB - 82) / 25), 7); bar.color = dB > 102 ? Bad : dB > 100.5f ? Warm : Good; meterT.text = dB.ToString("0.0") + " dB"; if (dB > 102) { over += dt; if (over > 5 && Time.time > said) { said = Time.time + 20; Speak(Role.HouseSound, "A hundred and three. The limit's a hundred and two, and it's my name on it.", "Cent trois. La limite c'est cent deux, et c'est mon nom dessus.", 3.4f); room -= .02f; Like(Role.HouseSound, -.03f, -.06f, "went over the limit in my room."); } } else over = 0;
        }
        void Words(Gig g, SongPart p, float dt)
        {
            if (rehearse || Time.time < said) return; float vox = desk.v[8] + push[8] - desk.mark[8], gt = desk.v[5] + push[5] - desk.mark[5]; if (vox < -.17f && g.song.Singing(g.time)) { said = Time.time + 18; Speak(Role.HouseSound, "I can't hear a word.", "J'entends pas un mot.", 2); } else if (p.kind == "solo" && gt < -.18f) { said = Time.time + 18; Speak(Role.HouseSound, "Solo. It's a solo.", "Le solo. C'est le solo, là.", 2); } else if (Mathf.Abs(vox) < .05f && Mathf.Abs(gt) < .07f && room > .72f) { said = Time.time + 40; Speak(Role.HouseSound, "That. Leave that alone.", "Ça. Touche plus à rien.", 2.2f); }
        }
        // Between two songs: hands off. Almost.
        void Pause(float dt)
        {
            between -= dt; for (int i = 0; i < 9; i++) desk.mark[i] = Mathf.MoveTowards(desk.mark[i], Sat[i], dt); if (ringing >= 0) { desk.alarm[ringing] = 0; ringing = -1; ringAt = t + 40; } if (howl != null) howl.volume = 0; if (between > 0) return; at++; if (at >= SetJob.songs.Length) { Over(); return; } Gig.It.Play(SetJob.songs[at]); between = 7.5f; Crowd.Cheer(at == 0 ? 1 : .5f);
        }
        void Over()
        {
            float q = Worth; Crowd.Cheer(.5f + .5f * q); if (howls == 0) Like(Role.Vocals, .04f, .08f, "let me hear myself sing tonight, without one squeal."); if (throws > 5) Like(Role.HouseSound, .05f, .10f, "throws the echo like somebody who has listened to the record.");
            Speak(Role.HouseSound, q > .74f ? "I've stood here eleven years. That was one of them." : q > .5f ? "Good. Nobody noticed you. That's the job." : "It got better. They all do.", q > .74f ? "Ça fait onze ans que je suis là. Celle-là, c'en est une." : q > .5f ? "Bien. Personne t'a remarqué. C'est le métier." : "Ça s'est arrangé. Ça s'arrange toujours.", 4); End(q);
        }
        protected override float Limit => rehearse ? 270 : 0; protected override float Worth => n > .5f ? Mathf.Clamp01(sum / n * .82f + (rehearse ? .18f : room * .16f + Mathf.Min(.08f, throws * .01f)) - howls * .05f) : .3f;
        protected override void View() { cam.transform.SetPositionAndRotation(eye + Site.T * new Vector3(0, Mathf.Sin(t * .7f) * .004f, 0), Quaternion.Euler(pitch, yaw, 0)); }
        protected override void Close() { Deck.desk = null; if (howl != null) Destroy(howl.gameObject); Gig.held = false; Gig.It?.Halt(1); Gig.It?.Go(rehearse ? Phase.Off : Phase.After); Jobs.lift = 0; foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.who != null && a.who.party == Party.Band) a.Look(null); }
    }
}
