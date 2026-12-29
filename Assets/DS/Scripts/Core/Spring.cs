using UnityEngine;

namespace DS
{
    // Weight: nothing with a mass changes its speed or its direction at once. Critically damped, exact for any frame time; half: seconds until half the way is done.
    public static class Spring
    {
        public static void Move(ref Vector3 p, ref Vector3 v, ref Vector3 a, Vector3 want, float half, float dt)
        {
            float y = 1.3863f / half, e = Mathf.Exp(-y * dt); var j0 = v - want; var j1 = a + j0 * y; p += e * (-j1 / (y * y) + (-j0 - j1 * dt) / y) + j1 / (y * y) + j0 / y + want * dt; v = e * (j0 + j1 * dt) + want; a = e * (a - j1 * (y * dt));
        }
        public static void To(ref float x, ref float v, float goal, float half, float dt) { float y = 1.3863f / half, e = Mathf.Exp(-y * dt), j0 = x - goal, j1 = v + j0 * y; x = e * (j0 + j1 * dt) + goal; v = e * (v - j1 * y * dt); }
        public static void To(ref Vector3 x, ref Vector3 v, Vector3 goal, float half, float dt) { float y = 1.3863f / half, e = Mathf.Exp(-y * dt); var j0 = x - goal; var j1 = v + j0 * y; x = e * (j0 + j1 * dt) + goal; v = e * (v - j1 * (y * dt)); }
        // angles in degrees, the short way round
        public static void Turn(ref float x, ref float v, float goal, float half, float dt) { goal = x + Mathf.DeltaAngle(x, goal); To(ref x, ref v, goal, half, dt); }
    }
}
