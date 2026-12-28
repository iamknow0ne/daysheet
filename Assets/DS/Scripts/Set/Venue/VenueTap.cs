using UnityEngine;

namespace DS
{
    // A tap, or the shower: water while it is open. A public tap shuts itself off, as they do.
    public class VenueTap : MonoBehaviour, IUse
    {
        public GameObject water; public float seconds = 7; public string sound = "tap"; float left;
        public Vector3 Point => transform.position; public bool Can => true; public bool On => left > 0;
        public string Prompt => On ? Say.T("Turn off", "Fermer l'eau") : Say.T("Turn on", "Ouvrir l'eau");
        void Awake() { if (water != null) water.SetActive(false); }
        public void Use() => Run(On ? 0 : seconds);
        public void Run(float s) { bool was = On; left = s; if (water != null) water.SetActive(On); if (On != was) Ev.SoundAt?.Invoke(sound + (On ? "_on" : "_off"), transform.position); }
        void Update() { if (left <= 0) return; left -= Time.deltaTime; if (left <= 0) { left = .001f; Run(0); } }
    }
}
