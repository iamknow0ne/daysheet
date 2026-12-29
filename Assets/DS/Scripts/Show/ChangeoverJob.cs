using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Twenty-five minutes, one torch, six things to do and everybody else in the way.
    public class ChangeoverJob : Job
    {
        public override string Title => Say.T("Changeover", "Le changement de plateau"); class Task { public string en, fr, sound, hint; public Vector3 at; public float need, got; public bool done; }
        readonly List<Task> tasks = new List<Task>(); Vector3 me = new Vector3(4.6f, -3.6f, 35.4f) + Site.D; Light torch; int order; float score, limit = 100, said; bool tuned; Task hot;
        static Task K(string en, string fr, float x, float y, float z, float need, string sound) => new Task { en = en, fr = fr, at = Backline.Front + new Vector3(x, y, z), need = need, sound = sound };
        protected override void Open()
        {
            tasks.Add(K("Guitars on their stands", "Les guitares sur les stands", 3.6f, .9f, 3.5f, 2.2f, "latch")); tasks.Add(K("Plug the rack in", "Brancher le rack", 3.75f, .35f, 4.5f, 2.6f, "jack_in")); tasks.Add(K("Battery in your pack, pack on", "Pile neuve dans le boîtier, boîtier sur toi", 3.75f, .8f, 4.3f, 2, "switch")); tasks.Add(K("Tape the set list down", "Scotcher la setlist", -.22f, .02f, .55f, 2.2f, "gaffer")); tasks.Add(K("Check the tuning", "Vérifier l'accordage", 3.62f, 1.4f, 3.55f, 2.4f, "shot_dry")); tasks.Add(K("Water and towel by the riser", "L'eau et la serviette au pied du prat", 1.25f, .2f, 2.75f, 1.6f, "bottles"));
            Gig.held = true; Gig.It?.Go(Phase.Change); Gig.It?.Play("tape", 0, true); if (Sounds.Where != Room.Stage) Ev.Entered?.Invoke("stage"); var g = new GameObject("torch"); g.transform.SetParent(set); torch = g.AddComponent<Light>(); torch.type = LightType.Spot; torch.spotAngle = 34; torch.innerSpotAngle = 12; torch.range = 9; torch.color = new Color(1, .95f, .85f); 
#if DS_HDRP
            g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>();
#endif
            torch.lightUnit = UnityEngine.Rendering.LightUnit.Candela; torch.intensity = 260; yaw = 270; pitch = 14; cam.fieldOfView = 68; Speak(Role.TourManager, "Twenty-five minutes. Clear the deck if you're not working.", "Vingt-cinq minutes. On dégage le plateau si on bosse pas.", 3); Tip("Your list is short. Walk, point the torch, hold E", "Ta liste est courte. Marche, éclaire, maintiens E");
        }
        protected override void Step(float dt)
        {
            Head(-9999, 9999, -40, 75); var m = Quaternion.Euler(0, yaw, 0) * new Vector3(Paw.Move.x, 0, Paw.Move.y) * (dt * 2.1f); var was = me; me += m; var D = Site.D; me.x = Mathf.Clamp(me.x, -2.9f + D.x, 5.0f + D.x); me.z = Mathf.Clamp(me.z, 33.75f + D.z, 38.5f + D.z); if (Mathf.Abs(me.x - 1 - D.x) < 1.2f && me.z > 36.5f + D.z) me = was; walked += (me - was).magnitude; if (walked > .72f) { walked = 0; Ev.SoundAt?.Invoke("step", me); }
            hot = null; float best = 24; var eye = me + Vector3.up * 1.64f; foreach (var k in tasks) { if (k.done || (k.at - eye).magnitude > 2.5f) continue; float a = Vector3.Angle(cam.transform.forward, k.at - eye); if (a < best) { best = a; hot = k; } }
            string l = ""; foreach (var k in tasks) l += (k.done ? "<color=#ffffff40>" : k == hot ? "<color=#ffe0a0ff>" : "<color=#ffffffb0>") + Say.T(k.en, k.fr) + "</color>\n"; if (list == null) { list = Label(ui, 24, new Vector2(1, .5f), new Vector2(-250, 60), Color.white); list.alignment = TextAnchor.MiddleLeft; list.rectTransform.sizeDelta = new Vector2(420, 300); list.lineSpacing = 1.35f; } list.text = l;
            if (hot != null && Paw.Hold) { if (hot.got <= 0) Play(hot.sound, .7f); hot.got += dt; if (hot.got >= hot.need) Finish_(hot); } else if (hot != null) hot.got = Mathf.Max(0, hot.got - dt); if (t > limit * .55f && said < 1) { said = 1; Speak(Role.TourManager, "Ten minutes. Ears in.", "Dix minutes. Ears.", 2); } if (t > limit * .82f && said < 2) { said = 2; Speak(Role.TourManager, "Five.", "Cinq.", 1.5f); } if (t > limit) { Speak(Role.TourManager, "That's it. Off.", "C'est bon. On sort.", 2); End(Worth); }
        }
        float walked; UnityEngine.UI.Text list;
        void Finish_(Task k) { k.done = true; order++; float v = 1; if (k.sound == "shot_dry" && !tasks[0].done) v = .4f; if (k.sound == "switch" && !tasks[1].done) v = .8f; score += v; Play("latch", .4f); foreach (var q in tasks) if (!q.done) return; Speak(Role.Backline, "Look at you. We'll make a tech of you.", "Regarde-moi ça. On va faire de toi un tech.", 2.5f); Like(Role.Backline, .04f, .12f, "did their own changeover, on time, and got off the stage."); End(Worth); }
        protected override float Worth => Mathf.Clamp01(score / tasks.Count * (t > limit * .85f ? .85f : 1)); protected override void View() { cam.transform.SetPositionAndRotation(me + Vector3.up * 1.64f, Quaternion.Euler(pitch, yaw, 0)); torch.transform.SetPositionAndRotation(cam.transform.position + cam.transform.right * .16f - cam.transform.up * .12f, Quaternion.Slerp(torch.transform.rotation, cam.transform.rotation, Time.deltaTime * 11)); }
        protected override void Close() { Gig.held = false; }
    }
}
