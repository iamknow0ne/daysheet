using DS.Sim;
using UnityEngine;

namespace DS
{
    // One tap, four people's worth of hot water, and somebody upstairs who keeps flushing.
    public class ShowerJob : Job
    {
        public override string Title => Say.T("The shower", "La douche"); float tap = .15f, hot = 14, boiler = 1, clean, away, bad; AudioSource water; UnityEngine.UI.Image steam, chill; float next, said; Transform knob;
        protected override void Open() { water = Sounds.It?.Loop("shower", null, .1f); chill = Box(ui, new Vector2(.5f, .5f), Vector2.zero, new Vector2(4000, 3000), new Color(.6f, .8f, 1, 0)); steam = Box(ui, new Vector2(.5f, .5f), Vector2.zero, new Vector2(4000, 3000), new Color(.92f, .92f, .9f, 0)); chill.transform.SetAsFirstSibling(); steam.transform.SetAsFirstSibling(); next = Random.Range(9f, 16f); Tip("Turn the tap: A/D or hold and drag. It answers late. Q held: get out", "Tourne le robinet : A/D ou maintiens et glisse. Il répond en retard. Q maintenu : tu sors"); pitch = 4; }
        protected override void Step(float dt)
        {
            float d = Paw.Move.x * dt * .28f + (Paw.Hold ? Paw.Look.x * .012f : 0); tap = Mathf.Clamp01(tap + d); if (Mathf.Abs(d) > .002f && Time.time > said) { said = Time.time + .5f; Play("tap_turn", .2f); }
            if (away > 0) away -= dt; else if (t > next) { next = t + Random.Range(11f, 24f); away = Random.Range(3f, 5.5f); Play("flush", .22f); }                         // somebody flushed: the cold goes, then comes back
            boiler = Mathf.Max(0, boiler - dt * Mathf.Lerp(.002f, .011f, tap)); float supply = Mathf.Lerp(11, 63, tap) * Mathf.Lerp(.45f, 1, Mathf.Clamp01(boiler * 2.2f)) + (away > 0 ? 13 : 0); hot = Mathf.Lerp(hot, supply, 1 - Mathf.Exp(-dt * .55f)); bool nice = hot > 35.5f && hot < 42.5f; if (nice) clean += dt / 34; else if (hot > 46) { bad += dt; Flinch("breath"); } else if (hot < 24) { bad += dt * .5f; Flinch("sigh"); }
            if (water != null) { water.volume = Mathf.Lerp(water.volume, .55f, dt); water.pitch = .97f + tap * .06f; } steam.color = new Color(.93f, .92f, .9f, Mathf.Clamp01((hot - 34) / 30) * .5f); chill.color = new Color(.45f, .7f, 1, Mathf.Clamp01((22 - hot) / 14) * .22f); if (clean >= 1 || boiler <= 0) { if (Tour.me != null) Tour.me[Need.Wash] -= clean; End(Worth); }
        }
        void Flinch(string s) { if (Time.time < said) return; said = Time.time + 2.6f; Play(s, .7f); shake = 1; } float shake;
        protected override float Worth => Mathf.Clamp01(clean * 1.05f - bad * .02f); protected override void View() { shake = Mathf.MoveTowards(shake, 0, Time.deltaTime * 2); cam.transform.rotation = Quaternion.Euler(4 + Mathf.Sin(t * .5f) * 3 - shake * 5, yaw + Mathf.Sin(t * 31) * shake * 1.2f, 0); }
        protected override void Close() { if (water != null) Destroy(water.gameObject); }
    }
}
