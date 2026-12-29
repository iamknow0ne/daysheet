#if !DS_HDRP
using UnityEngine;

namespace DS
{
    // Browser only. What the stage tells the eye: how much of a show is going on, and the colour that hangs in the haze.
    public static class WebAir
    {
        public static float show, ev = 3.4f, smoke; public static Color fill;   // show: 0..1; ev: how far the eye is open during it; fill: nits
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { show = smoke = 0; ev = 3.4f; fill = Color.black; }
    }
}
#endif
