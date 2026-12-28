using UnityEngine;

namespace DS
{
    // One bunk: its curtain, its reading lamp, its bedding. Number = Person.bunk. 14 is the player's.
    public class BusBunk : MonoBehaviour
    {
        public int number, place;                                               // place: pair * 4 + side * 2 + level, the order the shader counts in
        public BusCurtain curtain; public GameObject slept, thrown, things; public UnityEngine.Light lamp, gap; public Spot spot; public bool startLit; bool lying; float peek;
        static BusBunk[] all; public static BusBunk Of(int number) { if (BusLight.It == null || BusLight.It.bunks == null || number < 0 || number >= BusLight.It.bunks.Length) return null; return BusLight.It.bunks[number]; }

        public bool Lit { get => BusLight.read[number] > .5f; set { BusLight.read[number] = value ? 1 : 0; if (lamp != null) lamp.enabled = value; BusLight.Mark(); } }
        void Start() { lying = number < 15; Lit = startLit; Bed(); }

        void Update()
        {
            bool now = spot != null && spot.user != null; if (now != lying && Time.timeSinceLevelLoad > 1) { lying = now; Bed(); }
            // what is behind a drawn curtain is only drawn when somebody is close enough to look through the gap
            peek -= Time.deltaTime; if (peek > 0) return; peek = .2f; var c = Camera.main; bool see = curtain == null || curtain.Open > .01f || c != null && (c.transform.position - transform.position).sqrMagnitude < 3.2f; if (things != null && things.activeSelf != see) { things.SetActive(see); Bed(see); }
        }
        // The duvet lies over whoever sleeps in it, or is thrown back to the wall.
        void Bed(bool see = true) { if (slept != null) slept.SetActive(see && lying); if (thrown != null) thrown.SetActive(see && !lying); }
    }
}
