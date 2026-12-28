using System;
using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    [Serializable] public class SongPart { public string name, kind; public float energy, start, end, bpm; public int bars, beats; }

    // The map of a song: where the sections, beats and hits are, in seconds. Written by Tools/Show/render.py next to the recordings.
    [Serializable] public class Song
    {
        public string id, title, key; public float bpm, length, end; public SongPart[] sections; public float[] bars, beats, kick, snare, crash, toms, words, left, right;
        [NonSerialized] public AudioClip[] stems; [NonSerialized] public AudioClip mix;
        public SongPart At(float t) { foreach (var s in sections) if (t < s.end) return s; return sections[sections.Length - 1]; }
        // The last entry not later than t; -1 before the first.
        public static int Last(float[] a, float t) { int lo = 0, hi = a.Length - 1, r = -1; while (lo <= hi) { int m = (lo + hi) / 2; if (a[m] <= t) { r = m; lo = m + 1; } else hi = m - 1; } return r; }
        public bool Singing(float t) { for (int i = 0; i + 1 < words.Length; i += 2) if (t >= words[i] - .05f && t < words[i] + words[i + 1]) return true; return false; }
    }

    public static class Songs
    {
        public static readonly string[] Stems = { "kick", "snare", "toms", "cymbals", "bass", "gtrL", "gtrR", "synth", "vox", "click" };
        public static readonly string[] Set = { "cold", "glass", "signal" };          // the headliner, stem by stem; "salt" (support), "kiosk" (opener) and "tape" (house) are mixed down
        static readonly Dictionary<string, Song> all = new Dictionary<string, Song>();

        public static Song Get(string id)
        {
            if (all.TryGetValue(id, out var s) && s.mix != null) return s; var t = Resources.Load<TextAsset>("Show/Music/" + id + "/map"); if (t == null) return null;
            s = JsonUtility.FromJson<Song>(t.text); s.mix = Resources.Load<AudioClip>("Show/Music/" + id + "/mix"); if (Array.IndexOf(Set, id) >= 0) { s.stems = new AudioClip[Stems.Length]; for (int i = 0; i < Stems.Length; i++) s.stems[i] = Resources.Load<AudioClip>("Show/Music/" + id + "/" + Stems[i]); }
            all[id] = s; return s;
        }
    }
}
