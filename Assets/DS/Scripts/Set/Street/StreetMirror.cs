using UnityEngine;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS
{
    // The picture of the street that wet ground and car paint fall back on. Taken again when the light has moved.
    [ExecuteAlways]
    public class StreetMirror : MonoBehaviour
    {
#if DS_HDRP
        public HDAdditionalReflectionData probe; float taken = -999; int wait = 3;
        void OnEnable() { taken = -999; wait = 3; }
        void Update() { if (wait-- > 0) return; wait = 20; if (probe != null && Mathf.Abs(Daylight.minute - taken) > 12) { taken = Daylight.minute; probe.RequestRenderNextUpdate(); } }
#endif
    }
}
