using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;
using Social = DS.Sim.Social;

namespace DS
{
    // The night. Fifteen people asleep above your head, a hundred kilometres an hour, and nothing to do but stay in the lane and stay awake. The bus stands still and the country moves: see RoadRun.
    // Nobody ever dies here. What can happen is that everybody wakes up.
    public partial class DriveJob : Job
    {
        public override string Title => Say.T("The night drive", "La route de nuit"); class Car { public Transform at; public float x, z, kmh; public bool lorry, passed, warned; }
        readonly List<Car> cars = new List<Car>(); readonly Dictionary<string, Material> mats = new Dictionary<string, Material>(); RoadRun run; Transform road; Vector3 home; float kmh = 88, off, slide, wind, windTo, gust, tired, awake, driven, next = 9, comfort = 1, sum, n, lids, blink, woke, fast, blackT = 1, end_ = -1, talk = 34, lane; int coffee = 5, stage = -1, scares; bool moving, stopped, rested, asked45, toilet, company, cold; float coldTill, rest; Image black, top, low, mirror; Text speedT, clockT, noteT; Light l1, l2; Vector3 eye; Person guest; float from, to; Transform wheel; AudioSource hum;

        protected override void Open()
        {
            eye = new Vector3(-21.62f, 1.43f, -4.02f); yaw = 270; pitch = 6; cam.fieldOfView = 52; Dash();
#if !DS_HDRP
            WebEye.fixedEv = 3.1f;      // eyes that are used to the road, not to the cab
#endif
            tired = Tour.me != null ? Mathf.Clamp(Tour.me[Need.Sleep] * .4f + .04f, .05f, .44f) : .2f; var w = Tour.world; from = w != null ? w.t : 0; var r = Tour.road; int arrive = r != null ? (r.Moving && w.Minute < 760 && w.Minute >= 300 ? r.Stop.arrive : ArriveAt(r) + 1440) : 1440 + 315; to = w != null ? w.t - w.Minute + arrive : 240; if (to <= from + 20) to = from + 240; born = from; Speed(210); 
            Color night = new Color(.045f, .047f, .055f, .78f); var c = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 112), new Vector2(620, 84), night, 1.2f); speedT = Label(c.transform, 44, new Vector2(0, .5f), new Vector2(110, 0), Color.white); speedT.rectTransform.sizeDelta = new Vector2(200, 70); clockT = Label(c.transform, 24, new Vector2(1, .5f), new Vector2(-205, 0), Pale); clockT.rectTransform.sizeDelta = new Vector2(390, 70); clockT.lineSpacing = 1.15f; Jobs.lift = 90; noteT = Label(ui, 27, new Vector2(.5f, .5f), new Vector2(0, 250), Warm); mirror = Box(ui, new Vector2(0, .5f), new Vector2(190, 40), new Vector2(380, 210), new Color(1, .95f, .8f, 0)); mirror.sprite = Glow();
            top = Box(ui, new Vector2(.5f, 1), Vector2.zero, new Vector2(4200, 0), Color.black); low = Box(ui, new Vector2(.5f, 0), Vector2.zero, new Vector2(4200, 0), Color.black); top.rectTransform.pivot = new Vector2(.5f, 1); low.rectTransform.pivot = new Vector2(.5f, 0); black = Box(ui, new Vector2(.5f, .5f), Vector2.zero, new Vector2(4200, 2600), Color.black); low.transform.SetAsFirstSibling(); top.transform.SetAsFirstSibling();
            Tip("A/D: keep the lane    W/S: speed    E: coffee    R: window down", "A/D : tenir la file    W/S : vitesse    E : café    R : ouvrir la vitre"); Speak(Role.TourManager, "Fifteen. I counted twice. Wake me if anything.", "Quinze. J'ai compté deux fois. Réveille-moi au moindre truc.", 3.4f);
        }
        // The dials: the bus has a printed screen that says PARK, so while it drives a live one lies on top of it.
        Text dash; void Dash()
        {
            var g = new GameObject("dash", typeof(Canvas)); g.transform.SetParent(set, false); var c = g.GetComponent<Canvas>(); c.renderMode = RenderMode.WorldSpace; var r = (RectTransform)g.transform; r.sizeDelta = new Vector2(420, 140); r.localScale = Vector3.one * .001f; var face = new Vector3(.984f, -.179f, 0); g.transform.SetPositionAndRotation(new Vector3(-22.388f, 1.01f, -4.02f) + face * .006f, Quaternion.LookRotation(-face, Vector3.up));
            Box(r, new Vector2(.5f, .5f), Vector2.zero, new Vector2(420, 140), new Color(.012f, .016f, .022f, 1)); dash = Label(r, 42, new Vector2(.5f, .5f), Vector2.zero, new Color(.62f, .76f, .9f)); dash.rectTransform.sizeDelta = new Vector2(400, 130); dash.lineSpacing = 1.1f;
        }
        static int ArriveAt(Road r) { var s = r.Tonight; if (s.kind == "home") return 330; int there = 75 + s.km * 60 / 78 + (s.km > 330 ? 45 : 0); return s.kind == "off" ? Mathf.Max(480, Mathf.Min(690, there)) : Mathf.Max(315, Mathf.Min(630, there)); }
        void Speed(float seconds) => Tour.speed = Mathf.Max(1, (to - from) * Tour.secondsPerMinute / seconds);

        static Sprite glow; static Sprite Glow() { if (glow != null) return glow; const int N = 96; var t = new Texture2D(N, N, TextureFormat.RGBA32, false) { hideFlags = HideFlags.DontSave }; var p = new Color32[N * N]; for (int y = 0; y < N; y++) for (int x = 0; x < N; x++) { float d = new Vector2(x - N / 2f + .5f, y - N / 2f + .5f).magnitude / (N / 2f), a = Mathf.Clamp01(1 - d), u = (x - N / 2f) / (N / 2f), v = (y - N / 2f) / (N / 4f), lamp = Mathf.Exp(-((u - .24f) * (u - .24f) + v * v * .25f) * 150) + Mathf.Exp(-((u + .24f) * (u + .24f) + v * v * .25f) * 150); p[x + y * N] = new Color32(255, 255, 255, (byte)(Mathf.Clamp01(a * a * a * .34f + lamp) * 255)); } t.SetPixels32(p); t.Apply(false, true); return glow = Sprite.Create(t, new Rect(0, 0, N, N), Vector2.one / 2, 100); }
        // When the town has gone and there is only road.
        void Find()
        {
            run = FindAnyObjectByType<RoadRun>(); if (run == null) return; road = run.transform; home = road.position; foreach (var q in road.GetComponentsInChildren<Renderer>()) foreach (var m in q.sharedMaterials) if (m != null) mats[m.name.Split(' ', '.')[0]] = m; foreach (var l in run.loops) if (l.what != null && (l.what.name == "overtaking" || l.what.name == "ahead")) l.what.gameObject.SetActive(false); foreach (var b in road.GetComponentsInChildren<BoxCollider>()) b.enabled = false;
            l1 = Beam(new Vector3(-23.6f, .85f, -2.6f)); l2 = Beam(new Vector3(-23.6f, .85f, -4.2f)); hum = Sounds.It?.Loop("bus_drive", null, .3f); run.brisk = true; stage = 0;
        }
#if DS_HDRP
        const float Full = 21000;
#else
        const float Full = 64000;
#endif
        Light Beam(Vector3 p) { var g = new GameObject("beam"); g.transform.SetParent(set); g.transform.SetPositionAndRotation(p, Quaternion.LookRotation(new Vector3(-1, -.030f, 0))); var l = g.AddComponent<Light>(); l.type = LightType.Spot; l.spotAngle = 62; l.innerSpotAngle = 18; l.range = 150; l.color = new Color(1, .95f, .84f); l.shadows = LightShadows.None;
#if DS_HDRP
            var h = g.AddComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalLightData>(); h.fadeDistance = 400; h.affectsVolumetric = true;
#endif
            l.lightUnit = UnityEngine.Rendering.LightUnit.Candela; l.intensity = Full; l.renderingLayerMask = -1; return l; }

        Car Put(bool lorry, float gap, float z, float speed)
        {
            var g = new GameObject(lorry ? "lorry" : "car").transform; g.SetParent(set); Material M_(string a) { foreach (var k in new[] { a, "dark", "mast", "bark", "tarmac" }) if (mats.TryGetValue(k, out var m)) return m; return mats.Values.FirstOrDefault(); } void B(string m, Vector3 p, Vector3 s) { var o = GameObject.CreatePrimitive(PrimitiveType.Cube); Destroy(o.GetComponent<Collider>()); o.transform.SetParent(g, false); o.transform.localPosition = p; o.transform.localScale = s; var q = o.GetComponent<Renderer>(); if (M_(m) != null) q.sharedMaterial = M_(m); q.renderingLayerMask = 0xffff; q.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off; }
            if (lorry) { string skin = Random.value < .5f ? "lorry" : "lorry2"; B(skin, new Vector3(6.7f, 2.15f, 0), new Vector3(13.4f, 2.9f, 2.5f)); B("dark", new Vector3(6.7f, .5f, 0), new Vector3(13, .5f, 2.2f)); B("lorry", new Vector3(-1.4f, 1.8f, 0), new Vector3(2.2f, 3, 2.4f)); foreach (float s in new[] { -.98f, .98f }) { B("tail", new Vector3(13.44f, .82f, s), new Vector3(.05f, .16f, .34f)); B("tail", new Vector3(13.44f, 3.45f, s * 1.1f), new Vector3(.05f, .07f, .12f)); } B("line", new Vector3(13.43f, 1.15f, 0), new Vector3(.03f, .06f, 2.3f)); }
            else { B("dark", new Vector3(2.1f, .58f, 0), new Vector3(4.3f, .72f, 1.78f)); B("dark", new Vector3(2.3f, 1.12f, 0), new Vector3(2.3f, .5f, 1.45f)); foreach (float s in new[] { -.68f, .68f }) { B("tail", new Vector3(4.28f, .72f, s), new Vector3(.04f, .13f, .32f)); B("head", new Vector3(-.06f, .62f, s), new Vector3(.03f, .11f, .24f)); } }
            var c = new Car { at = g, lorry = lorry, x = gap, z = z, kmh = speed }; cars.Add(c); return c;
        }

        protected override void Step(float dt)
        {
            var w = Tour.world; if (Tour.road != null && Tour.road.Moving) moving = true; if (run == null) { Find(); if (run == null) { black.color = Color.black; if (moving && !(Tour.road?.Moving ?? false) && t > 6) { End(Worth); return; } if (Asking) Unask(); return; } }
            if (end_ < 0 && (moving && !Tour.road.Moving || w != null && w.t >= to - 1 || Site.Now != null && Site.Now.id != "road" && t > 8)) { end_ = 0; } if (end_ >= 0) { Arrive(dt); return; }
            blackT = Mathf.MoveTowards(blackT, rest > 0 ? 1 : 0, dt * .7f); black.color = new Color(0, 0, 0, blackT); if (rest > 0) { rest -= dt; run.kmh = 0; if (rest <= 0) { kmh = 60; tired = Mathf.Max(.05f, tired - .5f); rested = true; driven = 0; noteT.text = ""; float all = to - born; from = w.t; Speed(Mathf.Clamp(210 * (to - from) / Mathf.Max(60, all), 30, 210)); } return; }
            Clear(eye, .9f); Drive(dt); Traffic(dt); Tired(dt); Cards(dt); Board();
        }

        void Drive(float dt)
        {
            Head(200, 330, -25, 40); float steer = Asking ? 0 : Paw.Move.x, gas = Asking ? 0 : Paw.Move.y; if (Mathf.Abs(gas) < .3f && kmh < 86 && !cars.Exists(c => c.lorry && c.x > 0 && c.x < 45 && Mathf.Abs(c.z - off + 3.4f) < 2.6f)) kmh += dt * 3.5f; kmh = Mathf.Clamp(kmh + (gas > .3f ? 7 : gas < -.3f ? -20 : 0) * dt, 55, 112); run.kmh = kmh; if (gas < -.3f) comfort -= dt * .05f; if (kmh > 101) fast += dt; driven += dt * Tour.speed / Tour.secondsPerMinute; sum += dt * Mathf.Clamp01(1.1f - Mathf.Abs(kmh - 94) / 34); n += dt;
            // the wind, the camber, the bow wave of whatever goes by, and hands that belong to somebody half asleep
            if (Time.time > gust) { gust = Time.time + Random.Range(2.2f, 5); windTo = Random.Range(-.17f, .17f) * (1 + tired * 1.6f); } wind = Mathf.MoveTowards(wind, windTo, dt * .3f); float hold = Asking ? .25f : 1; slide += (steer * 1.05f + wind * hold + Mathf.Clamp((Nearest(off) - off) * .10f, -.07f, .07f) - slide * 1.7f) * dt; float was = off; off += slide * dt * 1.9f * (kmh / 95); if (Asking) off = Mathf.MoveTowards(off, Nearest(off), dt * .5f); if (Mathf.Abs(slide) > .62f) comfort -= dt * .10f;
            if (off > 1.05f) { slide -= dt * 3; rumble += dt; if (rumble > .11f) { rumble = 0; Play("step_concrete_1", .55f); } comfort -= dt * .12f; if (off > 1.9f) { off = 1.9f; Scare(null); slide = -.5f; } } if (off < -8.9f) { off = -8.9f; slide = .3f; } lane = Nearest(off); if (lane < -5) sum -= dt * .2f;
            float yawW = -slide * 2.2f; road.position = home + new Vector3(0, 0, -off); road.rotation = Quaternion.Euler(0, yawW * .6f, 0); var pivot = new Vector3(-20, 0, -3.4f); road.position = pivot + road.rotation * (home + new Vector3(0, 0, -off) - pivot); if (hum != null) { hum.volume = .28f + (coldTill > t ? .25f : 0); hum.pitch = .8f + kmh / 420; } if (coldTill > t) tired -= dt * .02f;
        }
        float rumble; static float Nearest(float o) => o > -1.9f ? 0 : o > -5.6f ? -3.75f : -7.5f;      // our own lane, the middle one, the fast one

        void Traffic(float dt)
        {
            next -= dt; if (next < 0) { next = Random.Range(7f, 13f); float r = Random.value; if (r < .55f && !cars.Exists(c => c.lorry && c.x > 0)) Put(true, 210, -3.4f, Random.Range(78f, 86f)); else if (r < .9f) { var c = Put(false, -70, Random.value < .7f ? -7.15f : -10.9f, Random.Range(122f, 138f)); } }
            float glow = 0; for (int i = cars.Count - 1; i >= 0; i--)
            {
                var c = cars[i]; c.x += (c.kmh - kmh) / 3.6f * dt; float z = c.z - off, mine = -3.4f, side = Mathf.Abs(z - mine);      // x: metres from our nose to theirs, forwards
                if (!c.lorry && c.x < -4 && c.x > -60) { glow = Mathf.Max(glow, Mathf.InverseLerp(-60, -12, c.x)); if (side < 2.5f && c.x > -26) { c.kmh = Mathf.Min(c.kmh, kmh); if (!c.warned) { c.warned = true; Play("horn", .5f); Scare(Say.T("Headlights, very close. A horn that lasts.", "Des phares, tout près. Un klaxon qui dure.")); } } else c.kmh = Mathf.MoveTowards(c.kmh, 132, dt * 12); }
                if (c.lorry && c.x > 0 && side < 2.6f) { float gap = c.x; if (gap < 34) { if (gap < 11) { kmh = Mathf.Min(kmh, c.kmh - 6); c.x = Mathf.Max(c.x, 6); Scare(Say.T("Brake lights. All of it, all at once.", "Des feux stop. Tout, d'un coup.")); } else if (!c.warned) { c.warned = true; noteT.text = Say.T("A lorry. Slower than you", "Un camion. Plus lent que toi"); note = t + 3; } } }
                if (c.lorry && !c.passed && c.x < -22) { c.passed = true; sum += 3; if (Random.value < .5f) { noteT.text = Say.T("He flashes you back in. You thank him with your lights", "Il te fait signe que c'est bon. Tu remercies aux warnings"); note = t + 3; } } if (c.lorry && c.x > -20 && c.x < 14 && side < 4.6f && side > 2.6f) windTo = c.x > 0 ? .14f : -.10f;
                c.at.position = road.position + road.rotation * (new Vector3(-23.4f - c.x, 0, c.z) - home); c.at.rotation = road.rotation; if (c.x > 260 || c.x < -110) { Destroy(c.at.gameObject); cars.RemoveAt(i); }
            }
            mirror.color = new Color(1, .95f, .82f, glow * .85f); if (t > note) noteT.text = "";
        }
        float note, scared = -99, born; void Scare(string line) { if (t - scared < 6) return; scared = t; scares++; comfort -= .22f; awake = Mathf.Min(15, awake + Random.Range(2, 6)); slide *= .3f; Play("case_close", .7f); Play("breath", .8f); if (line != null) { noteT.text = line; note = t + 3.4f; } Speak(Role.Drums, "WHAT WAS THAT", "C'ÉTAIT QUOI ÇA", 2); tired = Mathf.Max(.1f, tired - .25f); }

        void Tired(float dt)
        {
            tired += dt * (.0052f + (kmh < 80 ? .001f : 0)) * (company ? .4f : 1); tired = Mathf.Clamp01(tired); if (comfort < .75f && t - woke > 25) { woke = t; awake = Mathf.Min(15, awake + 1); noteT.text = Say.T("Something falls over upstairs. Somebody swears, softly", "Un truc tombe en haut. Quelqu'un jure, tout bas"); note = t + 3.2f; } comfort = Mathf.MoveTowards(comfort, 1, dt * .02f);
            if (!Asking && Paw.Do && !Paw.used && coffee > 0 && t - sip > 4) { sip = t; coffee--; tired = Mathf.Max(.04f, tired - .17f); Play("sip", .8f); if (Tour.me != null) Tour.me[Need.Toilet] += .12f; } if (!Asking && Paw.Alt && t > coldTill) { coldTill = t + 9; tired = Mathf.Max(.04f, tired - .07f); Play("wash", .25f); if (!cold) { cold = true; Speak(Role.Vocals, "...Is there a window open?", "...Y a une fenêtre ouverte ?", 2.2f); } }
            if (tired > .66f && Time.time > blink) { blink = Time.time + Mathf.Lerp(7, 2.4f, (tired - .66f) / .34f); lidsT = Mathf.Lerp(.35f, 1.5f, (tired - .66f) / .34f); windTo = Mathf.Sign(windTo) * .38f; } lidsT -= dt; float want = lidsT > 0 ? 1 : Mathf.InverseLerp(.55f, 1, tired) * .42f; lids = Mathf.MoveTowards(lids, want, dt * (want > lids ? 2.2f : 7)); float h = 640 * lids; top.rectTransform.sizeDelta = new Vector2(4200, h); low.rectTransform.sizeDelta = new Vector2(4200, h); top.color = low.color = new Color(0, 0, 0, Mathf.Clamp01(lids * 1.6f));
        }
        float sip = -9, lidsT;

        // The things that happen at the wheel. Never while you are overtaking.
        void Cards(float dt)
        {
            if (Asking) { int a = Answer(); if (a >= 0) Picked(a); return; } if (Mathf.Abs(off) > 1 || cars.Exists(c => c.lorry && c.x > 0 && c.x < 60)) return; float hours = driven / 60;
            if (!asked45 && !rested && to - Tour.world.t > 45 && hours > 4.25f) { asked45 = true; card = 0; Ask(Say.T("4 hours 20 at the wheel. After four and a half you stand for three quarters of an hour: that is the law. A sign: rest area, 2 km.", "4 h 20 de conduite. Après quatre heures et demie, on s'arrête trois quarts d'heure : c'est la loi. Un panneau : aire de repos, 2 km."), Say.T("Pull in. Forty-five minutes and a coffee from a machine.", "S'arrêter. Quarante-cinq minutes et un café de machine."), Say.T("The one after. It's eleven kilometres.", "La suivante. C'est onze kilomètres."), Say.T("Push on. Nobody checks at this hour.", "Continuer. Personne contrôle à cette heure-ci.")); return; }
            if (t < talk) return; talk = t + Random.Range(38f, 60f); var up = Tour.world.people.Values.Where(p => p.sleepsOnBus && p.here && !p.isPlayer).OrderBy(p => p.party == Party.Band ? Random.value * .8f : Random.value + .3f).FirstOrDefault(); if (up == null) return; guest = up;
            if (!company) { company = true; card = 1; Ask(up.Short + Say.T(" comes down the stairs in a blanket and sits on the step next to you. “Can't sleep. Is that weird?”", " descend l'escalier dans une couverture et s'assoit sur la marche à côté de toi. « J'arrive pas à dormir. C'est bizarre ? »"), Say.T("“Best seat in the house. Tell me something.”", "« Meilleure place de la maison. Raconte-moi un truc. »"), Say.T("“Seat belt.”", "« Ceinture. »"), Say.T("“Upstairs. I need the road, not a radio.”", "« En haut. J'ai besoin de la route, pas d'une radio. »")); }
            else if (!toilet) { toilet = true; card = 2; Ask(up.Short + Say.T(", behind you, very quietly: “How far is the next stop? I can't be up there. Not tonight.”", ", derrière toi, tout bas : « C'est loin, le prochain arrêt ? J'arrive pas à rester là-haut. Pas cette nuit. »"), Say.T("“Nine kilometres. Sit in front till then.” And stop there.", "« Neuf kilomètres. Assieds-toi devant, en attendant. » Et s'y arrêter."), Say.T("“Next planned stop's in two hours.”", "« Le prochain arrêt prévu est dans deux heures. »"), Say.T("“Hard shoulder. Two minutes of air. Never tell Nadia.”", "« Bande d'arrêt d'urgence. Deux minutes d'air. Tu le dis pas à Nadia. »")); }
        }
        int card; void Picked(int a)
        {
            Tour.speed = Tour.speed; void Like_(float l, float r, string m) { if (guest == null || Tour.me == null) return; Social.Leave(Tour.world, guest, Tour.me, l, r, Mathf.Max(0, l) * .5f, 0, l); if (m != "") Social.Remember(Tour.world, guest, Tour.me.id, Tour.me.Short + " " + m, .5f, l >= 0 ? .6f : -.4f); }
            if (card == 0) { if (a == 0) Rest(5, Say.T("Forty-five minutes. The machine says “cappuccino”. The machine is lying.", "Quarante-cinq minutes. La machine dit « cappuccino ». La machine ment."), 45); else if (a == 1) { Rest(5, Say.T("The next one is closed for works. The one after that is not. Eleven minutes over.", "La suivante est fermée pour travaux. Celle d'après, non. Onze minutes de trop."), 45); sum -= n * .04f; } else { fast += 14; tired += .1f; scares++; noteT.text = Say.T("The card in the machine writes everything down. It always has", "La carte dans l'appareil note tout. Depuis toujours"); note = t + 4; } }
            else if (card == 1) { if (a == 0) { Like_(.10f, .06f, "let me sit up front one night when I couldn't sleep. We saw the sun come."); tired = Mathf.Max(.05f, tired - .16f); Ev.Said?.Invoke(guest, Lines_(guest), 4.5f); } else if (a == 1) { Like_(.05f, .08f, "makes you put the belt on, and then lets you stay."); tired = Mathf.Max(.05f, tired - .08f); } else { Like_(-.04f, .05f, ""); company = true; } }
            else { if (a == 0) { Like_(.09f, .08f, "stopped for me in the middle of the night and never mentioned it."); Rest(3, Say.T("Eight minutes. Nobody says anything. That is friendship.", "Huit minutes. Personne ne dit rien. C'est ça, l'amitié."), 8); } else if (a == 1) { Like_(-.10f, -.02f, "made me wait two hours. TWO hours."); } else { Like_(.05f, -.04f, "stopped on the hard shoulder for me, which you must never do."); sum -= n * .05f; Rest(2, Say.T("Lorries go by like walls. You both know that was stupid.", "Les camions passent comme des murs. Vous savez tous les deux que c'était idiot."), 3); } }
        }
        static string Lines_(Person p) => p.traits.wit > .7f ? Say.T("When I was nine I wanted to be a lighthouse keeper. ...It's this, isn't it. You're one.", "À neuf ans je voulais être gardien de phare. ...C'est ça, en fait. T'en es un.") : p.traits.warmth > .7f ? Say.T("My mother drove at night too. A bakery van. She sang the whole way.", "Ma mère aussi elle conduisait la nuit. Un camion de boulanger. Elle chantait tout le trajet.") : Say.T("I like it when nobody has to be anything.", "J'aime bien quand personne a besoin d'être quelqu'un.");
        void Rest(float seconds, string line, float minutes) { rest = seconds; noteT.text = line; note = t + 99; Tour.speed = minutes * Tour.secondsPerMinute / seconds; foreach (var c in cars) Destroy(c.at.gameObject); cars.Clear(); off = slide = 0; to = Mathf.Max(to, to); }

        void Board()
        {
            if (dash != null) dash.text = Mathf.Round(kmh) + "<size=20> km/h</size>\n<size=20>" + (482911 + Mathf.RoundToInt(driven * 1.3f)) + " km</size>";
            speedT.text = Mathf.Round(kmh) + "<size=22><color=#ffffff90> km/h</color></size>"; speedT.color = kmh > 101 ? Bad : Color.white; int d = Mathf.RoundToInt(driven); float left = Mathf.Max(0, to - Tour.world.t); clockT.text = Tour.world.Clock + "    " + Say.T("driving ", "conduite ") + d / 60 + ":" + (d % 60).ToString("00") + "\n" + Say.T("still ", "encore ") + Mathf.Round(left * 1.3f) + " km    " + Say.T("coffee ", "café ") + new string('•', coffee) + new string('·', 5 - coffee);
        }
        void Arrive(float dt)
        {
            if (Asking) Unask(); end_ += dt; blackT = Mathf.MoveTowards(blackT, 1, dt * .9f); black.color = new Color(0, 0, 0, blackT); foreach (var x in new[] { speedT, clockT }) x.text = ""; string city = Tour.road != null ? Tour.road.Stop.In(Say.french) : ""; if (blackT >= 1 && noteT.text == "" || end_ - dt < 1.2f && end_ >= 1.2f) { noteT.transform.SetAsLastSibling(); noteT.text = Tour.world.Clock + ". " + city + ".\n" + (scares == 0 ? Say.T("You turn the key. The silence has fifteen people asleep in it.", "Tu coupes le contact. Dans le silence, il y a quinze personnes qui dorment.") : Say.T("You turn the key. Upstairs, somebody says “finally”.", "Tu coupes le contact. En haut, quelqu'un dit « enfin ».")); note = t + 99; Play("air_brake", .6f); } if (end_ > 5.5f) End(Worth);
        }
        protected override float Worth => n < 5 ? .3f : Mathf.Clamp01(sum / n * .95f - scares * .09f - awake * .012f - Mathf.Min(.2f, fast * .006f) + .04f);
        protected override void View() { float b = Mathf.PerlinNoise(t * 5, 2) - .5f; cam.transform.SetPositionAndRotation(eye + new Vector3(0, b * .012f, -slide * .03f), Quaternion.Euler(pitch + b * .3f + lids * 5, yaw, slide * -1.2f)); }
        protected override void Close()
        {
#if !DS_HDRP
            WebEye.fixedEv = float.NaN;
#endif
            if (hum != null) Destroy(hum.gameObject); if (run != null) { run.brisk = false; run.kmh = 92; road.SetPositionAndRotation(home, Quaternion.identity); foreach (var l in run.loops) if (l.what != null) l.what.gameObject.SetActive(true); foreach (var b in road.GetComponentsInChildren<BoxCollider>()) b.enabled = true; } if (Tour.me != null) { Tour.me[Need.Sleep] = Mathf.Max(Tour.me[Need.Sleep], .75f); }
        }
    }
}
