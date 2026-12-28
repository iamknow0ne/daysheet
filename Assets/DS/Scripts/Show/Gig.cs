using System;
using DS.Sim;
using UnityEngine;

namespace DS
{
    public enum Phase { Off, House, Build, LineCheck, Soundcheck, Opener, Support, Change, Intro, Set, Between, After }

    // The conductor. Knows what is happening on the stage right now and where we are in the song, for the lamps, the crowd, the mix and the jobs.
    public class Gig : MonoBehaviour
    {
        public static Gig It; public static Phase phase = Phase.Off; public static bool held;    // held: a job is running the show, the day sheet waits
        public Song song; public float time; public bool playing; public float kick, snare, crash; public int beat, bar; public float beatPhase, energy; public SongPart part;
        public static event Action<SongPart> Part; public static event Action<Phase> Changed; public static event Action SongOver;
        Deck deck; float next, sinceOver; int set; int iK, iS, iC; string looping;

        public static bool Loud => It != null && It.playing && phase != Phase.House && phase != Phase.Change;
        void Awake() { It = this; deck = gameObject.AddComponent<Deck>(); }
        void OnDestroy() { if (It == this) { It = null; held = false; phase = Phase.Off; Part = null; Changed = null; SongOver = null; } }

        public void Go(Phase p) { if (p == phase) return; phase = p; Changed?.Invoke(p); }

        // Starts a song at a given second. Everything on the deck starts on the same sample.
        public void Play(string id, float from = 0, bool loop = false)
        {
            var s = Songs.Get(id); if (s == null) return; song = s; looping = loop ? id : null; deck.Play(s, from); time = from - .3f; playing = true; part = null; iK = iS = iC = -1; sinceOver = 0;
        }
        public void Halt(float fade = .4f) { playing = false; looping = null; deck.Halt(fade); energy = 0; part = null; }

        void Update()
        {
            if (!held && Time.time > next) { next = Time.time + .5f; Follow(); }
            float dt = Time.deltaTime; kick = Mathf.MoveTowards(kick, 0, dt * 7); snare = Mathf.MoveTowards(snare, 0, dt * 5); crash = Mathf.MoveTowards(crash, 0, dt * 1.6f);
            if (!playing) { energy = Mathf.MoveTowards(energy, 0, dt * .5f); return; }
            if (Tour.paused != deck.paused) deck.Pause(Tour.paused); if (Tour.paused) return;
            float d = deck.Clock; time = Mathf.Abs(d - time) > .08f ? d : Mathf.Lerp(time + dt, d, dt * 4);      // smooth between audio buffers, never away from them
            var p = song.At(time); if (p != part) { part = p; Part?.Invoke(p); } energy = Mathf.MoveTowards(energy, p.energy, dt * 1.5f);
            int b = Song.Last(song.beats, time); beat = b; bar = Song.Last(song.bars, time); if (b >= 0 && b + 1 < song.beats.Length) beatPhase = Mathf.Clamp01((time - song.beats[b]) / (song.beats[b + 1] - song.beats[b]));
            kick = Hit(song.kick, ref iK, kick); snare = Hit(song.snare, ref iS, snare); crash = Hit(song.crash, ref iC, crash);
            if (time > song.end + (looping != null ? .4f : 3.2f)) Over();
        }
        float Hit(float[] a, ref int i, float v) { int n = Song.Last(a, time + .008f); if (n > i) { i = n; return 1; } i = n; return v; }

        void Over()
        {
            if (looping != null) { Play(looping, 0, true); return; }
            playing = false; deck.Halt(1.2f); energy = 0; SongOver?.Invoke();
        }

        // Without a job, the stage does what the day sheet says.
        void Follow()
        {
            var w = Tour.world; if (w == null || w.sheet == null) return; int m = w.Minute; Phase p = Phase.Off; float into = 0;
            bool In(string id) { var i = w.sheet.Get(id); if (i == null || m < i.Start || m >= i.End) return false; into = (m - i.Start) / (float)Mathf.Max(1, i.dur); return true; }
            if (In("set")) p = Phase.Set; else if (In("support")) p = Phase.Support; else if (In("local")) p = Phase.Opener; else if (In("change1") || In("change2")) p = Phase.Change; else if (In("soundcheck")) p = into < .45f ? Phase.LineCheck : Phase.Soundcheck; else if (In("sc_support") || In("sc_local")) p = Phase.Soundcheck; else if (In("linecheck")) p = Phase.LineCheck; else if (In("build")) p = Phase.Build;
            else if (m >= M.At("18:55") && m < M.At("21:20")) p = Phase.House; else if (m >= M.At("22:30") && m < M.At("23:30")) p = Phase.After;
            if (p != phase) { Go(p); set = 0; Begin(p); } else if (!playing) Again(p);
        }
        void Begin(Phase p)
        {
            Halt(.8f); switch (p) { case Phase.House: case Phase.Change: case Phase.After: Play("tape", 0, true); break; case Phase.Opener: Play("kiosk"); break; case Phase.Support: Play("salt"); break; case Phase.Set: Play(Songs.Set[0]); break; case Phase.Soundcheck: Play("glass", 60); break; }
        }
        void Again(Phase p)
        {
            if ((sinceOver += .5f) < (p == Phase.Set ? 7 : 5)) return; sinceOver = 0;
            switch (p) { case Phase.Set: set = (set + 1) % Songs.Set.Length; Play(Songs.Set[set]); break; case Phase.Support: Play("salt"); break; case Phase.Opener: Play("kiosk"); break; case Phase.Soundcheck: Play(UnityEngine.Random.value < .5f ? "glass" : "cold", 50); break; case Phase.LineCheck: Line(); sinceOver = 3; break; }
        }

        // One instrument at a time, a few hits, a pause.
        int line; static readonly string[] Lines = { "kick", "kick", "snare", "snare", "t1", "t2", "t4", "hat", "crash1", "bass", "chug", "chord", "riff", "clean", "seq", "vox" };
        void Line() { Ev.SoundAt?.Invoke("shot_" + Lines[line % Lines.Length], Backline.Front + new Vector3(0, 1, 2)); if (UnityEngine.Random.value < .35f) line++; }
    }
}
