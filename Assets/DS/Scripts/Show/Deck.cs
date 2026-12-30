using System.Runtime.InteropServices;
using UnityEngine;

namespace DS
{
    // The music as it reaches the ear: every instrument its own source, placed and filtered for where you stand. In the hall it is the PA, on stage it is drums and wedges, with ears in it is your own mix, behind a wall it is the kick and the bass.
    public class Deck : MonoBehaviour
    {
        public static Deck It; public static bool ears; public bool paused;
        public static readonly float[] ear = { .55f, .5f, .35f, .25f, .45f, .5f, .5f, .35f, .5f, .55f };      // kick snare toms cymbals bass gtrL gtrR synth vox click: your monitor mix, kept from soundcheck to the show
        public static float[] desk; static float thrown; public static void Throw(float s) { thrown = Mathf.Max(thrown, s); }      // the desk at front of house, when somebody is working it: one level for every instrument. Throw: the voice into the echo
        public static float mineLate, mineLevel = 1, mineBend; public static int mine = -1;                      // what your own playing does to your own instrument
        const int N = 10; readonly AudioSource[] src = new AudioSource[N + 1]; readonly AudioLowPassFilter[] low = new AudioLowPassFilter[N + 1]; readonly float[] vol = new float[N + 1]; double start; float from, fade = 1, fadeTo = 1, fadeRate = 1; Song song; Transform ear_; bool stems;
        static readonly Vector3[] onStage = { new Vector3(0, .8f, 3.9f), new Vector3(0, 1.1f, 4.1f), new Vector3(0, 1.3f, 4f), new Vector3(0, 1.7f, 4f), new Vector3(-3.2f, .4f, 3.2f), new Vector3(2.6f, .4f, 1.4f), new Vector3(-2.6f, .4f, 1.4f), new Vector3(0, .3f, .4f), new Vector3(0, .3f, .3f), Vector3.zero };

        void Awake()
        {
            It = this; for (int i = 0; i <= N; i++) { var g = new GameObject(i < N ? Songs.Stems[i] : "mix"); g.transform.SetParent(transform, false); var a = src[i] = g.AddComponent<AudioSource>(); a.playOnAwake = false; a.dopplerLevel = 0; a.rolloffMode = AudioRolloffMode.Linear; a.minDistance = 7; a.maxDistance = 90; a.priority = 8; a.volume = 0; low[i] = g.AddComponent<AudioLowPassFilter>(); low[i].cutoffFrequency = 22000; }
        }
        public void Play(Song s, float t)
        {
            song = s; stems = s.stems != null; from = t; start = AudioSettings.dspTime + .3; begun = Time.time + .3f; fade = fadeTo = 1;
#if !DS_HDRP
            // a page unpacks a song when it is asked for it: the clock runs, and the sound joins in where the song has got to
            for (int i = 0; i <= N; i++) src[i].Stop(); band = DSBandPlay(s.id, t, .3f) == 1; if (!band) Whole(); return;
#pragma warning disable 162
#endif
            for (int i = 0; i <= N; i++) { src[i].Stop(); src[i].clip = i < N ? (stems ? s.stems[i] : null) : s.mix; if (src[i].clip == null) continue; src[i].time = t; src[i].pitch = 1; src[i].PlayScheduled(start); }
        }
        public static float rate = 1;      /* tests run faster than the music */ public float Clock => rate == 1 ? band ? DSBandClock() : (float)(AudioSettings.dspTime - start) + from : Time.time - begun + from; float begun;
        public void Halt(float seconds) { fadeTo = 0; fadeRate = 1 / Mathf.Max(.02f, seconds); }
        public void Pause(bool on) { if (paused == on) return; paused = on; if (band) { DSBandPause(on ? 1 : 0); return; } foreach (var a in src) if (on) a.Pause(); else a.UnPause(); if (on) held = AudioSettings.dspTime; else start += AudioSettings.dspTime - held; }
        double held;

        bool late;
        void LateUpdate()
        {
#if !DS_HDRP
            if (late && song != null && song.mix.loadState == AudioDataLoadState.Loaded && Clock >= 0) { late = false; if (Clock < song.mix.length - .1f) { src[N].time = Clock; src[N].Play(); } }
#endif
            if (song == null) return; if (band && DSBandState() < 0) { DSBandStop(0); start = AudioSettings.dspTime - (Time.time - begun); band = false; Whole(); } if (ear_ == null) { var l = Camera.main; if (l == null) return; ear_ = l.transform; }
            float dt = Time.deltaTime; fade = Mathf.MoveTowards(fade, fadeTo, dt * fadeRate); if (fade <= 0 && band) { DSBandStop(.1f); band = false; song = null; return; } if (fade <= 0 && src[N].isPlaying) { foreach (var a in src) a.Stop(); return; }
            var where = Sounds.Where; bool stems = this.stems || band, ear = ears && stems, stage = where == Room.Stage, hall = where == Room.Hall; bool one = !ear && !(stems && (hall || stage)); float quiet = Gig.phase == Phase.House || Gig.phase == Phase.Change || Gig.phase == Phase.After ? .3f : Gig.phase == Phase.Soundcheck ? .8f : 1; quiet *= Level.music;
            float off = Vector3.Distance(ear_.position, Backline.Front + Vector3.up * 1.5f), back = Mathf.InverseLerp(4, 15, off);
            for (int i = 0; i <= N; i++)
            {
                float v = 0, cut = 22000, blend = 0; Vector3 at = Site.At(0, 2.4f, -.4f);
                if (i == N) { if (one) Wall(where, ref v, ref cut); if (one && (hall || stage)) { v = hall ? desk != null ? Mathf.Clamp01(Loud() * 1.15f) : .9f - back * .2f : .5f; cut = hall ? 16000 : 5200; blend = .4f; } }
                else if (ear) { v = i == 9 ? Deck.ear[9] * .5f : Deck.ear[i]; if (i == mine) v *= mineLevel; }
                else if (hall && i != 9) { v = desk != null ? desk[i] * .96f : .82f - back * .22f; cut = Mathf.Lerp(20000, 9000, back); blend = .55f; at += Site.T * new Vector3(i == 5 ? 5 : i == 6 ? -5 : 0, 0, 0); if (i == mine) v *= mineLevel; }
                else if (stage && i != 9) { v = i == 1 || i == 3 ? .95f : i == 0 || i == 2 ? .75f : .42f; cut = i < 4 ? 20000 : 5200; blend = .85f; at = Backline.Front + Site.T * onStage[i]; if (i == mine) v *= mineLevel; }
                if (band && one && i < 9) { Wall(where, ref v, ref cut); v *= .9f; } if (band) { if (i < N) Send(i, v * fade * quiet, cut, blend, at, ear); continue; }
                v *= fade * quiet; vol[i] = Mathf.Lerp(vol[i], v, 1 - Mathf.Exp(-dt * 7)); src[i].volume = vol[i]; src[i].spatialBlend = Mathf.MoveTowards(src[i].spatialBlend, blend, dt * 2); src[i].reverbZoneMix = ear || i == N && one && !hall ? 0 : 1; src[i].transform.position = at; src[i].panStereo = ear ? (i == 5 ? .55f : i == 6 ? -.55f : 0) : i == 5 ? .3f : i == 6 ? -.3f : 0;
                float c = low[i].cutoffFrequency; c = Mathf.Lerp(c, cut, 1 - Mathf.Exp(-dt * 5)); low[i].cutoffFrequency = c; low[i].enabled = c < 19000;
            }
            if (band) { Sent(ear, hall, stage, dt); return; } if (mine >= 0 && stems && src[mine].isPlaying) Drift(); if (stems) Thrown(dt);
        }

        // In the browser the page itself plays the ten instruments (Web/Tools/page/band.js): it can hold a song in pieces, and it has the filters and the room that Unity leaves out there. We tell it how loud, from where and how dull.
        bool band; readonly float[] tell = new float[44];
#if UNITY_WEBGL && !UNITY_EDITOR
        [DllImport("__Internal")] static extern int DSBandPlay(string song, float at, float wait); [DllImport("__Internal")] static extern float DSBandClock(); [DllImport("__Internal")] static extern int DSBandState(); [DllImport("__Internal")] static extern void DSBandSet(float[] v); [DllImport("__Internal")] static extern void DSBandPause(int on); [DllImport("__Internal")] static extern void DSBandStop(float seconds);
#else
        static int DSBandPlay(string song, float at, float wait) => 0; static float DSBandClock() => 0; static int DSBandState() => 0; static void DSBandSet(float[] v) { } static void DSBandPause(int on) { } static void DSBandStop(float seconds) { }
#endif
        void Whole() { src[N].clip = song.mix; late = song.mix != null; if (late && song.mix.loadState != AudioDataLoadState.Loaded) song.mix.LoadAudioData(); }
        void Send(int i, float v, float cut, float blend, Vector3 at, bool ear)
        {
            Vector3 d = at - ear_.position; float far = d.magnitude, side = far > .1f ? Vector3.Dot(ear_.right, d / far) : 0, near = 1 - Mathf.Clamp01((far - 7) / 83); tell[i] = v * Mathf.Lerp(1, near, blend); tell[10 + i] = ear ? i == 5 ? .55f : i == 6 ? -.55f : 0 : Mathf.Clamp((i == 5 ? .3f : i == 6 ? -.3f : 0) * (1 - blend) + side * blend * .8f, -.9f, .9f); tell[20 + i] = Mathf.Clamp(cut, 60, 20000); tell[30 + i] = i == mine ? Mathf.Clamp(mineLate, -.05f, .2f) : 0;
        }
        void Sent(bool ear, bool hall, bool stage, float dt) { thrown -= dt; tell[40] = ear ? .05f : hall ? .30f : stage ? .24f : .5f; tell[41] = thrown > 0 ? .8f : 0; if (thrown < 0) thrown = 0; tell[42] = Level.all; DSBandSet(tell); }

        static float Loud() { float a = 0; for (int i = 0; i < 9; i++) a += desk[i]; return a / 9 + desk[8] * .3f; }
#if DS_HDRP
        AudioEchoFilter echo; void Thrown(float dt) { if (echo == null) { if (thrown <= 0) return; echo = src[8].gameObject.AddComponent<AudioEchoFilter>(); echo.delay = 420; echo.decayRatio = .52f; echo.dryMix = 1; echo.wetMix = 0; } thrown -= dt; echo.wetMix = Mathf.MoveTowards(echo.wetMix, thrown > 0 ? .75f : 0, dt * (thrown > 0 ? 9 : .5f)); }
#else
        void Thrown(float dt) => thrown = 0;
#endif

        // Loose playing is heard as loose: your instrument slides behind or ahead of the band and is pulled back when you lock in again.
        void Drift() { var a = src[mine]; float want = song.length > 0 ? Clock - mineLate : a.time, now = a.time; float e = want - now; a.pitch = Mathf.Clamp(1 + e * 1.2f, .95f, 1.05f) * (1 + mineBend); if (Mathf.Abs(e) > .25f && want > 0 && want < a.clip.length) a.time = want; }

        // How much of a concert comes through the building.
        static void Wall(Room r, ref float v, ref float cut)
        {
            switch (r) { case Room.Stairs: v = .5f; cut = 1100; break; case Room.Backstage: v = .42f; cut = 420; break; case Room.Dressing: v = .34f; cut = 230; break; case Room.Upstairs: v = .22f; cut = 130; break; case Room.Court: v = .14f; cut = 170; break; case Room.Street: v = .09f; cut = 115; break; case Room.Bus: v = .04f; cut = 80; break; default: v = 0; cut = 200; break; }
        }
    }
}
