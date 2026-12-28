using System.Collections.Generic;
using UnityEngine;

namespace DS
{
    // A door leaf on its hinge. The player opens it by hand; anybody else who walks up to it pushes it open and lets it fall shut.
    public class VenueDoor : MonoBehaviour, IUse
    {
        public float open = 95; public string en = "Door", fr = "Porte", place = ""; public bool auto = true, startsOpen, dead; public Vector3 handle;
        float now, goal, speed, look, shut; bool byHand; Quaternion rest; Collider body; Spot[] inside; static readonly Collider[] near = new Collider[8];

        void Awake() { rest = transform.localRotation; body = GetComponent<Collider>(); now = goal = startsOpen ? open : 0; byHand = startsOpen; look = Random.value * .2f; Turn(); }
        void Start() { if (place == "") return; var l = new List<Spot>(); foreach (var s in Spot.All) if (s.place == place && (s.transform.position - transform.position).sqrMagnitude < 9) l.Add(s); inside = l.ToArray(); }

        public bool IsOpen => Mathf.Abs(goal) > 5;
        public Vector3 Point => transform.TransformPoint(handle);
        public bool Can => true;
        public string Prompt => dead ? Say.T(en, fr) : Taken() ? Say.T("Somebody is in there", "C'est occupé") : IsOpen ? Say.T("Close", "Fermer") : Say.T("Open", "Ouvrir");
        bool Taken() { if (inside == null || IsOpen) return false; foreach (var s in inside) if (s != null && s.user != null && s.user != Tour.me) return true; return false; }

        public void Use()
        {
            if (dead) { Ev.SoundAt?.Invoke("door_locked", Point); return; }
            if (Taken()) { Ev.SoundAt?.Invoke("door_knock", Point); return; }
            byHand = !IsOpen; Move(IsOpen ? 0 : open);
        }
        void Move(float to) { if (Mathf.Approximately(goal, to)) return; goal = to; Ev.SoundAt?.Invoke(to == 0 ? "door_close" : "door_open", Point); }

        void Update()
        {
            if (auto && !dead && (look -= Time.deltaTime) < 0) { look = .18f; Watch(); }
            if (now == goal) return;
            now = Mathf.SmoothDamp(now, goal, ref speed, .22f); if (Mathf.Abs(now - goal) < .3f) { now = goal; speed = 0; }
            if (body != null) body.isTrigger = now != goal; Turn();                                   // a moving door never jams a body
        }
        void Turn() => transform.localRotation = rest * Quaternion.Euler(0, now, 0);

        void Watch()
        {
            var mid = transform.parent != null ? transform.parent.TransformPoint(transform.localPosition) : transform.position; var c = mid + transform.parent.rotation * rest * new Vector3(handle.x * .55f, .9f, 0);
            int n = Physics.OverlapSphereNonAlloc(c, .95f, near, 1 << Layer.Actor, QueryTriggerInteraction.Collide); bool someone = false;
            for (int i = 0; i < n; i++) if (near[i].GetComponentInParent<Actor>() is Actor a && a.Walking) someone = true;
            if (someone) { shut = Time.time + 1.6f; if (!IsOpen) { byHand = false; Move(open); } } else if (IsOpen && !byHand && Time.time > shut) Move(0);
        }
    }
}
