using UnityEngine;

namespace DS
{
    // A light switch on a wall.
    public class VenueSwitch : MonoBehaviour, IUse
    {
        public string circuit;
        public Vector3 Point => transform.position; public bool Can => VenueLights.It != null;
        public string Prompt => Say.T("Light", "Lumière");
        public void Use() { VenueLights.It.Switch(circuit); Ev.SoundAt?.Invoke("switch", transform.position); }
    }
}
