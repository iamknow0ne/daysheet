using System;
using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    // In a house where people live nobody works the lights from a day sheet: each circuit has hours of its own, some only burn when it is dark,
    // and the one on the stairs goes out by itself. Whoever uses a switch is right until the next hour comes.
    public class Hours : MonoBehaviour
    {
        [Serializable] public class Rule { public string circuit; public float from, to, timer; public bool dusk; }
        public List<Rule> rules = new List<Rule>(); int[] last; float[] left; float next;
        static bool Within(float m, float a, float b) => a == b ? false : a < b ? m >= a && m < b : m >= a || m < b;
        void OnEnable() { last = new int[rules.Count]; left = new float[rules.Count]; next = 0; }
        void Update()
        {
            if (Time.time < next) return; next = Time.time + .5f; var v = VenueLights.It; if (v == null) return;
            for (int i = 0; i < rules.Count; i++)
            {
                var r = rules[i]; bool on = v.On(r.circuit);
                if (r.timer > 0) { if (last[i] == 0) { last[i] = 1; if (on) v.Switch(r.circuit); continue; } if (!on) left[i] = r.timer; else if ((left[i] -= .5f) <= 0) v.Switch(r.circuit); continue; }
                int want = Within(Daylight.Clock, r.from, r.to) && (!r.dusk || Daylight.Night > .3f) ? 2 : 1; if (want == last[i]) continue; last[i] = want; if (on != (want == 2)) v.Switch(r.circuit);
            }
        }
    }
}
