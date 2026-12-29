using UnityEngine;

namespace DS
{
    // Every moving leaf of the bus. slide: along its rail. plug: a coach door, out and then along the side. ramp: the back of the trailer, down to the road.
    public class BusDoor : MonoBehaviour, IUse
    {
        public string kind = "slide"; public Vector3 travel, grip, hinge; public string en = "Door", fr = "Porte"; public bool locked, alone; [Range(0, 1)] public float start; public bool shutAtOne;      /* sliding doors were built open: 1 is shut */ float at = -1, to, keep; Vector3 home; Quaternion turn; bool ready; static readonly Collider[] near = new Collider[8];
        public float Open => at; public string Prompt => (to > .5f != shutAtOne ? Say.T("Close: ", "Fermer : ") : Say.T("Open: ", "Ouvrir : ")) + Say.T(en, fr); public bool Can => !locked && (kind != "plug" || Shut);      /* the driver shuts the outer doors, not whoever wants to get out */ public Vector3 Point => home == default && !ready ? transform.position + grip : transform.position + transform.rotation * grip;
        public bool Shut => shutAtOne ? at > .5f : at < .5f; public void Use() { Go(to < .5f ? 1 : 0); keep = 6; }
        public void Go(float open) { if (open == to) return; to = open; Ev.SoundAt?.Invoke(kind == "plug" ? "busdoor" : kind == "ramp" ? "ramp" : "slidedoor", Point); }
        void Awake() { home = transform.localPosition; turn = transform.localRotation; ready = true; to = start; Pose(start); }

        void Update()
        {
            if (at != to) Pose(Mathf.MoveTowards(at, to, Time.deltaTime / (kind == "plug" ? 1.8f : kind == "ramp" ? 3.5f : .7f)));
            if (!alone) return; keep -= Time.deltaTime; if (keep > 0) return; keep = .25f;      // opens by itself for whoever walks up, and shuts behind them
            var c = transform.parent.TransformPoint(home) + grip; bool someone = Physics.OverlapSphereNonAlloc(c, 1.1f, near, 1 << Layer.Actor, QueryTriggerInteraction.Collide) > 0; Go(someone ? 1 : 0); if (someone) keep = 1.2f;
        }

        void Pose(float k)
        {
            at = k; float s = Mathf.SmoothStep(0, 1, k); if (kind == "ramp") { var q = Quaternion.Euler(0, 0, -Mathf.Lerp(0, 104, s)); transform.localRotation = turn * q; transform.localPosition = home + hinge - q * hinge; return; }
            if (kind == "plug") { float o = Mathf.Clamp01(k / .22f), l = Mathf.SmoothStep(0, 1, Mathf.Clamp01((k - .16f) / .84f)); transform.localPosition = home + new Vector3(travel.x * l, 0, travel.z * Mathf.SmoothStep(0, 1, o)); return; }
            transform.localPosition = home + travel * s;
        }
    }
}
