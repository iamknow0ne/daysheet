using System.Collections;
using System.Linq;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // Walks the player's real body from place to place along the nav mesh, opening doors on the way, and says where it got stuck. A test, not a feature.
    public class BenchWalk : MonoBehaviour
    {
        public static string log = ""; public static bool busy;
        public static string Go(string places) { if (Pilot.It.seat != null) Pilot.It.Rise(); log = ""; busy = true; var b = Pilot.It.gameObject.GetComponent<BenchWalk>(); if (b != null) Destroy(b); Pilot.It.gameObject.AddComponent<BenchWalk>().StartCoroutine("Run", places); return "walking"; }

        IEnumerator Run(string places)
        {
            var cc = GetComponent<CharacterController>(); Tour.road.story.hold = true;
            foreach (var id in places.Split(' '))
            {
                if (Tour.road.story.now != null) Tour.road.story.Leave(); var s = Spot.All.Where(x => x.place == id && x.user == null && x.pose != "lie").OrderBy(x => (x.transform.position - transform.position).sqrMagnitude).FirstOrDefault(); if (s == null) { log += id + ": no spot. "; continue; }
                if (!NavMesh.SamplePosition(transform.position, out var a, 1.2f, -1) || !NavMesh.SamplePosition(s.transform.position, out var b, 1.2f, -1)) { log += id + ": off the mesh at " + transform.position.ToString("0.0") + ". "; continue; }
                var path = new NavMeshPath(); NavMesh.CalculatePath(a.position, b.position, -1, path); if (path.status != NavMeshPathStatus.PathComplete) { log += id + ": no way. "; continue; }
                float t0 = Time.time; bool stuck = false; int doors = 0;
                for (int i = 1; i < path.corners.Length && !stuck; i++)
                {
                    float still = 0; var last = transform.position;
                    while (true)
                    {
                        var d = path.corners[i] - transform.position; d.y = 0; if (d.magnitude < .16f) break; Pilot.It.yaw = Mathf.LerpAngle(Pilot.It.yaw, Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg, Time.deltaTime * 8); cc.Move((d.normalized * 2.4f + Vector3.down * 3) * Time.deltaTime);
                        if ((transform.position - last).magnitude < .25f * Time.deltaTime) still += Time.deltaTime; else still = Mathf.Max(0, still - Time.deltaTime); last = transform.position;
                        if (still > .5f && doors < 12) { var h = Physics.OverlapSphere(transform.position + Vector3.up, 1.3f, 1 << Layer.Use, QueryTriggerInteraction.Collide).Select(c => c.GetComponentInParent<IUse>()).FirstOrDefault(u => u != null && u.Can); if (h != null) { h.Use(); doors++; still = 0; yield return new WaitForSeconds(.9f); last = transform.position; continue; } }
                        if (still > 2.5f) { stuck = true; var hit = Physics.CapsuleCast(transform.position + Vector3.up * .3f, transform.position + Vector3.up * 1.5f, .2f, d.normalized, out var w, .8f, ~0, QueryTriggerInteraction.Ignore) ? w.collider.name : "?"; log += id + ": STUCK at " + transform.position.ToString("0.0") + " against " + hit + ". "; break; }
                        yield return null;
                    }
                }
                if (!stuck) log += id + " " + (Time.time - t0).ToString("0") + "s" + (doors > 0 ? " (" + doors + " doors)" : "") + ". "; yield return new WaitForSeconds(.3f);
            }
            Tour.road.story.hold = false; busy = false; log += "END"; Destroy(this);
        }
    }
}
