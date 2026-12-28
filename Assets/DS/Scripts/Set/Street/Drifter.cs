using UnityEngine;

namespace DS
{
    // Something that swims a round and is in no hurry: the swan, a boat on its rope. Goes from point to point in a curve, rests at some of them, rides the small waves.
    public class Drifter : MonoBehaviour
    {
        public Vector3[] way; public float speed = .35f, bob = .015f, rest = 6; float at, wait; Vector3 ahead = Vector3.forward;
        Vector3 P(int i) => way[((i % way.Length) + way.Length) % way.Length];
        Vector3 On(float t) { int i = Mathf.FloorToInt(t); float f = t - i; Vector3 a = P(i - 1), b = P(i), c = P(i + 1), d = P(i + 2); return .5f * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f * f * f); }
        void OnEnable() { if (way == null || way.Length < 3) enabled = false; }
        void Update()
        {
            if (wait > 0) wait -= Time.deltaTime;
            else { float leg = Mathf.Max(.2f, Vector3.Distance(P(Mathf.FloorToInt(at)), P(Mathf.FloorToInt(at) + 1))), was = at; at += speed * Time.deltaTime / leg; if (Mathf.FloorToInt(at) != Mathf.FloorToInt(was) && Mathf.FloorToInt(at) % 2 == 0) wait = rest * (.5f + Random.value); if (at > way.Length) at -= way.Length; }
            var p = On(at); var to = On(at + .05f) - p; to.y = 0; if (to.sqrMagnitude > 1e-6f) ahead = Vector3.Slerp(ahead, to.normalized, 1 - Mathf.Exp(-1.2f * Time.deltaTime)); float t = Time.time;
            transform.localPosition = p + Vector3.up * bob * (Mathf.Sin(t * 1.1f) + .5f * Mathf.Sin(t * 1.9f + 1)); transform.localRotation = Quaternion.LookRotation(ahead) * Quaternion.Euler(Mathf.Sin(t * .9f) * 1.2f, 0, Mathf.Sin(t * 1.3f + 2) * 1.5f);
        }
    }
}
