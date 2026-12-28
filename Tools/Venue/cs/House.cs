using System;
using UnityEngine;

namespace DS
{
    // The house lights. One word for the whole building: "off", "work", "soundcheck", "doors", "show", "curfew". Anybody may call it.
    public static class House
    {
        public static string State { get; private set; } = "work";
        public static event Action<string> Changed;
        public static void Set(string state) { if (State == state) return; State = state; Changed?.Invoke(state); }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { State = "work"; Changed = null; }

        // How bright each circuit is in each state, 0 to 1. A circuit that is not named here follows "rooms".
        public static float Level(string circuit, string state)
        {
            bool off = state == "off", show = state == "show", work = state == "work" || state == "curfew", check = state == "soundcheck", doors = state == "doors";
            switch (circuit)
            {
                case "hall_work": return work ? 1 : 0;
                case "stage_work": return work ? 1 : check ? .22f : 0;
                case "hall_house": return doors ? .85f : check ? .4f : state == "curfew" ? .5f : 0;
                case "hallbar": return doors ? 1 : show ? .32f : check ? .35f : state == "curfew" ? .6f : 0;
                case "merch": return doors ? 1 : show ? .45f : state == "curfew" ? 1 : check ? .5f : 0;
                case "foh": return off || work ? .15f : show ? .7f : 1;
                case "aisle": return off || work ? 0 : 1;
                case "running": return check ? .6f : show || doors ? 1 : 0;
                case "fridge": case "gear": return 1;
                case "corridor": return off ? 0 : show ? .55f : 1;
                default: return off ? 0 : 1;
            }
        }
    }
}
