using UnityEngine;

namespace DS
{
    // The phone as a thing: a slab, a piece of glass, and the hand's way of bringing it up. Give it a camera and it does the rest.
    public class PhoneBody : MonoBehaviour
    {
        public Transform glass; public Vector2 size = new Vector2(.0669f, .1448f); public Renderer face; public Light glow;
        [Tooltip("How much of the view's height the phone takes when it is up.")] public float fill = .93f;
        [Tooltip("Where it stands in the view, 0 middle, .5 right edge.")] public float aside = .17f;
        Camera eye; float up; MaterialPropertyBlock look; static readonly int map = Shader.PropertyToID("_UnlitColorMap");

        // One call: the phone follows this camera and comes up when Phone.Raise is called.
        public static PhoneBody Attach(Camera cam)
        {
            Phone.Make(); if (Phone.body == null) { var pre = Resources.Load<GameObject>("Ui/Phone"); if (pre == null) return null; var g = Instantiate(pre); g.name = "Phone in hand"; DontDestroyOnLoad(g); Phone.body = g.GetComponent<PhoneBody>(); } Phone.body.eye = cam; Phone.body.gameObject.SetActive(true); return Phone.body;
        }
        void OnEnable() { if (Phone.body == null) Phone.body = this; }
        // How far up it is, 0 to 1: for the hand and arm, and to keep the walk slower.
        public float Raised => up;

        void LateUpdate()
        {
            if (Phone.Screen != null && face != null) { look ??= new MaterialPropertyBlock(); look.SetTexture(map, Phone.Screen); face.SetPropertyBlock(look); }
            up = Mathf.MoveTowards(up, Phone.Up ? 1 : 0, Time.unscaledDeltaTime * (Phone.Up ? 3.4f : 4.2f)); if (glow != null) glow.enabled = up > .3f && Phone.battery > 0; if (eye == null) return; bool seen = up > .001f; foreach (Transform c in transform) if (c.gameObject.activeSelf != seen) c.gameObject.SetActive(seen); if (!seen) return;
            float k = up * up * (3 - 2 * up), tan = Mathf.Tan(eye.fieldOfView * .5f * Mathf.Deg2Rad), d = .1555f / fill / 2 / tan, t = Time.unscaledTime; var raised = new Vector3(aside * 2 * tan * d * eye.aspect, 0, d); var low = raised + new Vector3(.02f, -.26f, .05f); var sway = new Vector3(Mathf.Sin(t * .7f), Mathf.Sin(t * 1.1f + 1) + (Senses.breath - .5f), 0) * .00028f * (1 + Senses.shake * 5);
            transform.SetPositionAndRotation(eye.transform.TransformPoint(Vector3.Lerp(low, raised, k) + sway), eye.transform.rotation * Quaternion.Euler(Mathf.Lerp(48, 0, k), Mathf.Lerp(-22, 3.2f, k), Mathf.Lerp(9, -.4f, k)));
        }

        // Where on the glass a point of the big screen lies. uv from the bottom left.
        public bool Point(Vector2 screen, out Vector2 uv)
        {
            uv = default; var cam = eye != null ? eye : Camera.main; if (cam == null || glass == null) return false; var ray = cam.ScreenPointToRay(screen); var plane = new Plane(-glass.forward, glass.position); if (!plane.Raycast(ray, out float d)) return false; var p = glass.InverseTransformPoint(ray.GetPoint(d)); uv = new Vector2(p.x / size.x + .5f, p.y / size.y + .5f); return uv.x >= 0 && uv.x <= 1 && uv.y >= 0 && uv.y <= 1;
        }
    }
}
