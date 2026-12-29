using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // Soundcheck. First line by line: play when you are named, stop when he says thanks. Then your ears: one thing at a time, by hand, to someone who has to be looking.
    public class SoundcheckJob : Job
    {
        public override string Title => Say.T("Soundcheck", "Les balances"); struct Line { public string en, fr, shot; public int stem; public bool you; }
        static Line L(string en, string fr, string shot, int stem) => new Line { en = en, fr = fr, shot = shot, stem = stem }; readonly Line[] lines = { L("Kick, please.", "Grosse caisse.", "kick", 0), L("Snare.", "Caisse claire.", "snare", 1), L("Toms, round the kit.", "Les toms, tu fais le tour.", "t1", 2), L("Overheads. Cymbals.", "Les overs. Cymbales.", "crash1", 3), L("Bass.", "Basse.", "bass", 4), L("Guitar left.", "Guitare lead.", "riff", 5), L("Guitar right.", "Guitare rythmique.", "chug", 6), L("Tracks.", "Les séquences.", "seq", 7), L("Vocal. Count to a lot.", "Voix. Compte jusqu'à beaucoup.", "vox", 8) };
        int at = -1, mine; float when, till, noise, played, late, score = .6f, spm; bool ears, thanked; float next, see, busy; int src; int sign; float[] want = new float[10]; float ask, patience = 1; Text[] rows; Image[] bars; bool seen; Vector3 desk; static readonly string[] Names = { "kick", "snare", "toms", "cymbals", "bass", "guitar L", "guitar R", "tracks", "vocal", "click" }, NamesF = { "grosse caisse", "caisse claire", "toms", "cymbales", "basse", "guitare G", "guitare D", "séquences", "voix", "clic" };

        protected override void Open()
        {
            desk = Desk();      /* not in the constructor: places may not be asked there */
            var r = Tour.me != null ? Tour.me.role : Role.RhythmGuitar; mine = r == Role.LeadGuitar ? 5 : r == Role.Bass ? 4 : r == Role.Vocals ? 8 : r == Role.Drums ? 1 : 6; for (int i = 0; i < lines.Length; i++) lines[i].you = lines[i].stem == mine || (mine == 1 && i < 4); Gig.held = true; Gig.It?.Halt(.2f); Gig.It?.Go(Phase.LineCheck); if (Sounds.Where != Room.Stage) Ev.Entered?.Invoke("stage");
            yaw = 180 + Site.Turn; pitch = 4; spm = 0; when = 2.5f; cam.fieldOfView = 68; Speak(Role.FrontOfHouse, "Right. Line by line. Nobody noodle.", "Bon. On fait ligne par ligne. Personne ne gratouille.", 3); Tip("Wait for your line. Hold E or click to play; let go when he says thanks", "Attends ta ligne. Maintiens E ou clic pour jouer ; lâche quand il dit merci"); Shuffle();
        }
        static Vector3 Desk() { foreach (var s in Spot.All) if (s.place == "mons" && s.only.Contains("monitors")) return s.transform.position + Vector3.up * 1.55f; return Site.Out(new Vector3(6.75f, -2.05f, 36.15f)); }      // whoever makes your ears stands where this house has put the desk
        // The mix as you find it: someone else's from yesterday.
        void Shuffle() { for (int i = 0; i < 10; i++) { Deck.ear[i] = Mathf.Clamp(.45f + Random.Range(-.33f, .4f), .05f, .9f); want[i] = i == mine ? .72f : i == 9 ? .5f : i == 0 || i == 1 ? .5f : i == 8 ? .42f : i == 3 ? .22f : .34f; } Deck.ear[mine] = .12f; }

        protected override void Step(float dt)
        {
            Head(); if (!ears) Lines_(dt); else Ears(dt);
        }
        void Lines_(float dt)
        {
            Vector3 stage = Site.At(0, 1, 2); if (at >= 0 && at < lines.Length)
            {
                var l = lines[at]; bool now = l.you && t > when && t < till; if (l.you) { if (Paw.Hold && Time.time > next) { next = Time.time + (l.shot == "chug" ? .62f : 1.15f); Play("shot_" + l.shot, .8f); if (now) played += .6f; else if (thanked && t > till + 1.1f) late += .5f; } if (now && Paw.Hold) played += dt; if (now && played < .1f && t - when > 4) { when = t; till += 2; Speak(Role.FrontOfHouse, "Whenever you're ready.", "Quand tu veux, hein.", 2); score -= .06f; } }
                else { if (t > when && t < till && Time.time > next) { next = Time.time + Random.Range(.7f, 1.2f); PlayAt("shot_" + l.shot, stage, .9f); } if (Paw.Do && t > 2) { noise++; Play("shot_" + lines[Mine()].shot, .7f); score -= .05f; if (noise == 1) Speak(Role.FrontOfHouse, "Not you. Yet.", "Pas toi. Pas encore.", 2); else if (noise == 3) { Speak(Role.FrontOfHouse, "Whose noise is that? Oh, I know whose noise that is.", "C'est qui qui gratouille ? Ah bah oui, je sais qui.", 3); Like(Role.FrontOfHouse, -.05f, -.10f, "kept noodling during line check."); } } }
                if (t > till && !thanked) { thanked = true; Play("talkback", .5f); if (l.you) { score += Mathf.Clamp(played * .02f, 0, .1f); Speak(Role.FrontOfHouse, "Thanks.", "Merci.", 1.4f); } else Speak(Role.FrontOfHouse, "Thanks.", "Merci.", 1); } if (t < till + (l.you ? 1.9f : 1.2f)) return; if (late > .8f) { score -= .08f; late = 0; Speak(Role.FrontOfHouse, "Thanks means stop.", "Merci, ça veut dire stop.", 2); }
            }
            else if (t < when) return; at++; if (at >= lines.Length) { ToEars(); return; } var q = lines[at]; Play("talkback", .5f); Speak(Role.FrontOfHouse, q.en, q.fr, 2); when = t + 1.1f; till = when + (q.you ? 6.5f : Random.Range(2.4f, 3.6f)); thanked = false; played = late = 0; next = 0;
        }
        int Mine() { for (int i = 0; i < lines.Length; i++) if (lines[i].stem == mine) return i; return 6; }

        void ToEars()
        {
            ears = true; Gig.It?.Go(Phase.Soundcheck); Gig.It?.Play("glass", 50, true); Deck.ears = true; Sounds.duck = .4f; Speak(Role.FrontOfHouse, "Everybody. The chorus.", "Tous ensemble, le refrain.", 2.5f); Tip("Your ears are somebody else's mix. Look at " + (Who(Role.Monitors)?.Short ?? "monitors") + " at the side. A/D: point at what. W/S: more, less. Click: thumb up, it's good", "Tes ears, c'est le mix d'un autre. Regarde " + (Who(Role.Monitors)?.Short ?? "les retours") + " en coulisse. A/D : tu montres quoi. W/S : plus, moins. Clic : pouce, c'est bon"); src = mine; ask = t;
            rows = new Text[1]; rows[0] = Label(ui, 30, new Vector2(.5f, .5f), new Vector2(0, -190), new Color(1, 1, 1, .85f));
        }
        void Ears(float dt)
        {
            bool at_ = Vector3.Angle(cam.transform.forward, desk - cam.transform.position) < 17; busy -= dt; see = at_ ? see + dt : 0; if (!at_) seen = false; else if (!seen && busy <= 0 && see > .7f) { seen = true; Body()?.Look(cam.transform); }
            int s = Paw.Side; if (s != 0) src = (src + s + 10) % 10; int u = Paw.Rise; rows[0].text = at_ ? (seen ? "" : "... ") + Say.T(Names[src], NamesF[src]) + (sign > 0 ? "  +" : sign < 0 ? "  -" : "") : ""; rows[0].color = new Color(1, 1, 1, seen ? .95f : .4f);
            if (u != 0 && at_) { sign = u; if (seen) { Deck.ear[src] = Mathf.Clamp(Deck.ear[src] + u * .10f, 0, 1); seen = false; see = -.3f; busy = Random.Range(.5f, 1.3f); patience -= .025f; if (patience < .5f && patience > .47f) Speak(Role.Monitors, "One at a time. I'm not going anywhere.", "Un par un. Je bouge pas d'ici.", 2.5f); } else { score -= .01f; if (Random.value < .3f) Tip("She isn't looking yet. Hold her eye first", "Elle ne regarde pas encore. Accroche son regard d'abord"); } }
            if (Paw.Do && at_ && seen && t - ask > 4) { Finish(); return; } if (t - ask > 150) { Speak(Role.FrontOfHouse, "We have to give them the stage.", "Faut qu'on leur laisse le plateau.", 3); Finish(); }
        }
        static Actor Body() { foreach (var a in FindObjectsByType<Actor>(FindObjectsSortMode.None)) if (a.who != null && a.who.role == Role.Monitors) return a; return null; }
        float Mix() { float e = 0; for (int i = 0; i < 10; i++) e += Mathf.Abs(Deck.ear[i] - want[i]) * (i == mine || i == 9 ? 2.2f : 1); return Mathf.Clamp01(1.15f - e * .30f); }        // your own instrument and the click matter most
        protected override float Worth => ears ? Mathf.Clamp01(score * .5f + Mix() * .5f) : score * .6f;
        void Finish() { Speak(Role.Monitors, "Saved. Don't touch that knob.", "C'est sauvé. Touche pas au potard.", 2.5f); Like(Role.Monitors, .04f, .06f * patience, "asked for one thing at a time at soundcheck."); if (noise == 0) Like(Role.FrontOfHouse, .03f, .08f, "stopped when I said thanks."); End(Worth); }
        protected override void View() { var p = mine == 5 ? new Vector3(3.55f, -1.96f, 34.95f) : mine == 6 ? new Vector3(-1.55f, -1.96f, 34.95f) : mine == 4 ? new Vector3(-2.2f, -1.96f, 36.7f) : mine == 8 ? new Vector3(1, -1.96f, 34.45f) : new Vector3(1, -2.0f, 38.25f); cam.transform.SetPositionAndRotation(Site.Out(p), Quaternion.Euler(pitch, yaw, 0)); }
        protected override void Close() { Gig.held = false; Gig.It?.Halt(.5f); Gig.It?.Go(Phase.Off); Deck.ears = false; Sounds.duck = 1; }
    }
}
