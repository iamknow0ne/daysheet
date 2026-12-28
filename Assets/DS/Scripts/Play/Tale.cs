using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Carries the situations of the story into the world: people turn to you, speak, wait for an answer, and go back to their day.
    // What is seen and said on screen is the interface's business; this moves the bodies and keeps the engine from talking over something else.
    public class Tale : MonoBehaviour
    {
        Road road; Moment open;

        public void Begin(Road r)
        {
            road = r; r.story.Opened += Open; r.story.Closed += Close; r.story.Between += Aside; r.w.Happened += (k, p, s) => { };
        }
        void OnDestroy() { if (road == null) return; road.story.Opened -= Open; road.story.Closed -= Close; road.story.Between -= Aside; }

        // Nothing new starts while the player has their hands or their head full.
        void Update() { if (road != null) road.story.hold = Busy; }
        static bool Busy => Tour.paused || Jobs.Now != null || Pilot.locked || Doings.Now != null && (Doings.Now.id == "toilet" || Doings.Now.id == "shower" || Doings.Now.id == "sleep");

        void Open(Moment m)
        {
            open = m; if (Flow.It.waiting) Flow.It.Waiting(false); float t = .2f;
            foreach (var p in m.cast.Values) { var a = Lives.It.Of(p); if (a == null || p.isPlayer || p.place != Tour.me.place) continue; p.until = Mathf.Max(p.until, road.w.t + m.sit.wait + 2); a.Look(Pilot.It.cam); Lives.It.Come(p, 1.5f); }
            foreach (var b in m.beats) t = Speak(b, t);
        }

        void Close(Moment m, Choice c)
        {
            float t = .1f; if (c != null) foreach (var b in c.after) if (b.mark == null || b.mark == m.mark) t = Speak(b, t);
            if (c?.job != null) Join.It?.Offer(c.job, t + 1); var cast = m.cast.Values.ToList(); Lives.It.After(t + 1.5f, () => { foreach (var p in cast) Lives.It.Of(p)?.Look(null); }); if (open == m) open = null;
        }

        float Speak(Beat b, float t)
        {
            float len = 1.1f + b.text.In(Say.french).Length * .052f; var p = b.person; if (b.kind != "say" || p == null || p.isPlayer) return t + (b.kind == "say" ? len : .6f + len * .5f);
            Lives.It.After(t, () => { var a = Lives.It.Of(p); if (a != null && a.isActiveAndEnabled) { a.Speak(len, null); a.Feel(p.mood < .3f ? "annoyed" : p.mood > .65f ? "smile" : "neutral"); } }); return t + len + .25f;
        }

        // Something settled between two others. If they are in the room you see them at it.
        void Aside(Moment m, Choice c) { var l = m.cast.Values.Select(p => Lives.It.Of(p)).Where(a => a != null && a.isActiveAndEnabled).Take(2).ToList(); if (l.Count < 2) return; l[0].Look(l[1].head); l[1].Look(l[0].head); l[0].Speak(3, null); Lives.It.After(3.3f, () => l[1].Speak(2, null)); Lives.It.After(8, () => { l[0].Look(null); l[1].Look(null); }); }
    }
}
