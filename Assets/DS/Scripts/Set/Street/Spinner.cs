using UnityEngine;

namespace DS
{
    // Something that turns for ever about its own z: the blades of a windmill, a sign, a weather vane.
    public class Spinner : MonoBehaviour
    {
        public float speed = 40, gust = .2f; float phase;      // degrees a second; how much the wind changes it
        void OnEnable() { phase = transform.position.x * .37f; }
        void Update() { transform.Rotate(0, 0, speed * (1 + gust * Mathf.Sin(Time.time * .13f + phase)) * Time.deltaTime, Space.Self); }
    }
}
