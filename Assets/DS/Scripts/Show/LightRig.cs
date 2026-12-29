using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS
{
    // The lamps over and behind the stage and the person who plays them. (Called LightRig because DS.Rig is the skeleton in Cast.)
    // It hangs what the tour carries on the house's "Rig" bars and stands the floor package around the drums, then follows the song.
    public partial class LightRig : MonoBehaviour       // LightRigWeb.cs: the same for the browser
    {
        public static LightRig It; public static string hand; public static float handAt, bump; public static bool strobing; public static int focus = -1; public static Vector3 focusAt;      /* somebody is at the light desk: their look, since when, their accents. focus: one lamp is being pointed */ public static float haze = 1, dim = 1; public readonly List<Lamp> lamps = new List<Lamp>(); public string look = "";
        struct Beam { public Vector4 a, d, c, g; } readonly Beam[] beams = new Beam[64]; GraphicsBuffer buf; Material mat; Mesh cone; RenderParams rp; static Vector3 O(float x, float y, float z) => Site.Out(new Vector3(x, y, z)); static Vector3 V(float x, float y, float z) => Site.T * new Vector3(x, y, z); readonly Vector3 c = O(1, -3.6f, 36);
        Light keyL, keyR, backL, backR, wash, strobe, blind, sweepA, sweepB, air; float smoke = .25f; Vector3 fb, bb; Color A, B, W = new Color(1, .93f, .84f); int seed;

        void Awake() { It = this; }
        void Start()
        {
            fb = O(1, -.445f, 33.98f); bb = O(1, -.445f, 38.05f); var bars = new List<Transform>(); foreach (var t in FindObjectsByType<Transform>(FindObjectsInactive.Exclude, FindObjectsSortMode.None)) if (t.name == "Rig") bars.Add(t);
            if (bars.Count >= 2) { bars.Sort((x, y) => Site.Local(x.position).z.CompareTo(Site.Local(y.position).z)); fb = bars[0].position; bb = bars[bars.Count - 1].position; } else Trusses();
            for (int i = 0; i < 5; i++) Hang(LampKind.Head, "back", i, Lerp(i, 5), bb); for (int i = 0; i < 4; i++) Hang(LampKind.Head, "front", i, Lerp(i, 4) * .82f, fb); for (int i = 0; i < 4; i++) Hang(LampKind.Par, "key", i, (i < 2 ? -1 : 1) * (i % 2 == 0 ? .96f : .42f), fb + V(0, 0, -.02f)); for (int i = 0; i < 2; i++) Hang(LampKind.Blinder, "blind", i, i == 0 ? -.62f : .62f, fb);
            float[] fx = { -3.6f, -2.75f, -1.55f, 1.55f, 2.75f, 3.6f }; for (int i = 0; i < 6; i++) Stand(LampKind.Head, "floor", i, fx[i] / 3.6f, O(1 + fx[i], -3.6f, i == 0 || i == 5 ? 36.1f : i == 1 || i == 4 ? 38.1f : 38.35f));
            for (int i = 0; i < 4; i++) Stand(LampKind.Bar, "bar", i, new[] { -.8f, -.3f, .3f, .8f }[i], O(1 + new[] { -2.3f, -.52f, .52f, 2.3f }[i], -3.6f, i == 1 || i == 2 ? 36.42f : 37.6f)); for (int i = 0; i < 2; i++) Stand(LampKind.Strobe, "strobe", i, i == 0 ? -.6f : .6f, O(1 + (i == 0 ? -1.95f : 1.95f), -3.6f, 38.0f));
            var hz = Res.Load<GameObject>("Show/Gear/Hazer"); if (hz != null) Instantiate(hz, O(4.6f, -3.6f, 38.2f), Site.T * Quaternion.Euler(0, 200, 0), transform);
            keyL = Real(LightType.Spot, 62, 12, true); keyR = Real(LightType.Spot, 62, 12, false); backL = Real(LightType.Spot, 70, 20, false); backR = Real(LightType.Spot, 70, 20, false); wash = Real(LightType.Point, 0, 7, false); strobe = Real(LightType.Point, 0, 22, false); blind = Real(LightType.Spot, 110, 18, false); sweepA = Real(LightType.Spot, 16, 24, false); sweepB = Real(LightType.Spot, 16, 24, false); air = Real(LightType.Point, 0, 22, false);
            cone = Cone(); mat = new Material(Shader.Find("DS/Beam") ?? Res.Load<Shader>("Show/Beam")); 
#if DS_HDRP
            buf = new GraphicsBuffer(GraphicsBuffer.Target.Structured, beams.Length, 64); mat.SetBuffer("_Beams", buf); rp = new RenderParams(mat) { worldBounds = new Bounds(c, Vector3.one * 80), shadowCastingMode = ShadowCastingMode.Off };
            Air();
#endif
            Gig.Part += Cue;
        }
        void OnDestroy() { Gig.Part -= Cue; buf?.Release(); if (It == this) It = null; }
        static float Lerp(int i, int n) => n < 2 ? 0 : i / (n - 1f) * 2 - 1;

        // A truss of our own until the house has one.
        void Trusses() { var t = Res.Load<GameObject>("Show/Gear/Truss"); if (t == null) return; foreach (var b in new[] { fb, bb }) for (int i = -2; i < 2; i++) Instantiate(t, b + V(i * 2 + 1, .145f, 0), Site.T, transform); }
        Lamp Make_(LampKind k, string g, int i, float s, Vector3 p, Quaternion q) { var pre = Res.Load<GameObject>("Show/Gear/" + (k == LampKind.Head ? "MovingHead" : k == LampKind.Par ? "ParLed" : k == LampKind.Bar ? "LedBar" : k.ToString())); var o = pre != null ? Instantiate(pre, p, q, transform) : new GameObject(k.ToString()); o.transform.SetPositionAndRotation(p, q); o.name = g + i; foreach (var c in o.GetComponentsInChildren<Collider>()) c.enabled = false; foreach (var w in o.GetComponentsInChildren<Renderer>(true)) { w.renderingLayerMask = 1u << 6 | 1u << 7; w.shadowCastingMode = ShadowCastingMode.Off; } var l = new Lamp(k, g, i, s, o); lamps.Add(l); return l; }
        void Hang(LampKind k, string g, int i, float s, Vector3 bar) => Make_(k, g, i, s, bar + V(s * 3.35f, 0, 0), Site.T * Quaternion.Euler(0, 0, 180) * Quaternion.Euler(0, 180, 0));
        void Stand(LampKind k, string g, int i, float s, Vector3 p) => Make_(k, g, i, s, p, Site.T * Quaternion.Euler(0, 180, 0));

        Light Real(LightType t, float angle, float reach, bool shadow)
        {
            var g = new GameObject("light"); g.transform.SetParent(transform); var l = g.AddComponent<Light>(); l.type = t; l.range = reach; l.useColorTemperature = false; l.renderingLayerMask = -1; if (t == LightType.Spot) { l.spotAngle = angle; l.innerSpotAngle = angle * .35f; } l.lightUnit = LightUnit.Candela; l.shapeRadius = .08f;
#if DS_HDRP
            var h = g.AddComponent<HDAdditionalLightData>(); h.fadeDistance = 70; h.shadowFadeDistance = 40; h.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)0xffff; h.affectsVolumetric = false; h.EnableShadows(shadow); if (shadow) { h.shadowUpdateMode = ShadowUpdateMode.OnDemand; h.SetShadowResolutionOverride(true); h.SetShadowResolution(1024); h.shadowNearPlane = .2f; }
#endif
            l.intensity = 0; l.enabled = false; return l;
        }
        static void Set(Light l, Vector3 p, Vector3 to, Color k, float cd) { bool on = cd > 1 && real; if (l.enabled != on) l.enabled = on; if (!on) return; l.transform.position = p; if (l.type == LightType.Spot) l.transform.rotation = Quaternion.LookRotation(to - p); l.color = k; l.intensity = cd; }

        // The room's air while we use it. The house gives each room its own volume (priority 20) with its own eyes and no fog; during a show ours lies on top, in the hall and on the stage only.
        // The haze itself is in the beams; far things fade into a little of the colour that fills the room, which costs nothing. The eyes stand still: a blackout has to be black.
        public static float ev = 3.4f;
#if DS_HDRP
        Volume vol; Fog fog; Exposure eyes; Bloom bloom;
        void Air()
        {
            var g = new GameObject("air") { layer = 0 }; g.transform.SetParent(transform); var room = Site.Now != null && Site.Now.hall.size.x > 1 ? Site.Now.hall : new Bounds(new Vector3(1, -1.9f, 28.9f), new Vector3(24.5f, 5.4f, 20.6f)); g.transform.position = room.center; var b = g.AddComponent<BoxCollider>(); b.isTrigger = true; b.size = room.size; vol = g.AddComponent<Volume>(); vol.isGlobal = false; vol.priority = 45; vol.blendDistance = .6f; var p = ScriptableObject.CreateInstance<VolumeProfile>(); vol.profile = p;
            fog = p.Add<Fog>(); fog.enabled.Override(true); fog.meanFreePath.Override(40); fog.baseHeight.Override(10); fog.maximumHeight.Override(30); fog.enableVolumetricFog.Override(false); fog.colorMode.Override(FogColorMode.ConstantColor); fog.color.Override(Color.black); fog.maxFogDistance.Override(120);
            eyes = p.Add<Exposure>(); eyes.mode.Override(ExposureMode.Fixed); eyes.fixedExposure.Override(ev); bloom = p.Add<Bloom>(); bloom.intensity.Override(.20f); bloom.scatter.Override(.66f); bloom.threshold.Override(0); vol.weight = 0;
            // What a bright room needs and a dark one only pays for: mirrored floors, bounced light, creases, smear.
            p.Add<ScreenSpaceReflection>().enabled.Override(false); p.Add<GlobalIllumination>().enable.Override(false); p.Add<ScreenSpaceAmbientOcclusion>().intensity.Override(0); p.Add<ContactShadows>().enable.Override(false); p.Add<MotionBlur>().intensity.Override(0); p.Add<DepthOfField>().focusMode.Override(DepthOfFieldMode.Off);
        }
#endif
        void Cue(SongPart s) { look = s.kind; seed++; }

        // ---- the show
        void Update()
        {
            var g = Gig.It; float t = Time.time, dt = Time.deltaTime; var ph = Gig.phase; bool song = g != null && g.playing && (ph == Phase.Set || ph == Phase.Support || ph == Phase.Opener || ph == Phase.Soundcheck);
            foreach (var l in lamps) { l.want = 0; l.lobes = 0; l.angle = l.kind == LampKind.Head ? 2.2f : l.angle; l.speed = 230; } float key = 0, blinders = 0, flash = 0, amb = 0; Color keyC = W, ambC = A;
            if (song) Palette(g.song.id); else { A = new Color(.25f, .38f, 1); B = new Color(1, .55f, .2f); }
            if (ph == Phase.Set && song) Headliner(g, t, ref key, ref keyC, ref blinders, ref flash, ref amb, ref ambC); else if ((ph == Phase.Support || ph == Phase.Opener) && song) Small(g, t, ref key, ref keyC, ref flash, ref amb);
            else if (ph == Phase.Soundcheck || ph == Phase.LineCheck || ph == Phase.Build) Work(t, ref key, ref keyC, ref amb, ref ambC); else if (ph == Phase.Change || ph == Phase.Between || ph == Phase.House || ph == Phase.After || (ph == Phase.Set && !song) || ph == Phase.Support || ph == Phase.Opener) Dim(ph, t, ref key, ref keyC, ref amb);
            if (hand != null) { if (strobing) flash = Mathf.Max(flash, Strobe(t, 11)); if (bump > .02f) { blinders = Mathf.Max(blinders, bump * .9f); Each("floor", l => l.want = Mathf.Max(l.want, bump)); } bump = Mathf.MoveTowards(bump, 0, dt * 3.4f); }
            if (focus >= 0) { foreach (var l in lamps) l.want = 0; Each("back", l => { l.speed = 420; l.colour = Color.white; l.angle = 3.2f; l.want = l.index == focus % 5 ? .8f : l.index < focus ? .10f : 0; if (l.index == focus % 5) l.aim = focusAt; }); key = .16f; amb = .15f; }
            float hazy = ph == Phase.Set ? 1 : ph == Phase.Support || ph == Phase.Opener || ph == Phase.Change ? .75f : ph == Phase.House ? .5f : ph == Phase.Soundcheck || ph == Phase.LineCheck ? .4f : .12f; smoke = Mathf.MoveTowards(smoke, hazy, dt * .06f); bool on = ph == Phase.Set || ph == Phase.Support || ph == Phase.Opener || ph == Phase.Between || ph == Phase.Intro; 
#if DS_HDRP
            vol.weight = Mathf.MoveTowards(vol.weight, on ? 1 : 0, dt * .8f); eyes.fixedExposure.value = ph == Phase.Set ? ev : ev - .4f; fog.meanFreePath.value = Mathf.Lerp(160, 34, smoke);
#endif
            var fill = ambC.linear * (amb * dim * .8f) + W.linear * (blinders * 1.5f + flash * 1.3f); 
#if DS_HDRP
            fog.color.value = new Color(fill.r, fill.g, fill.b);
#else
            Air(on, ph == Phase.Set ? ev : ev - .4f, fill, dt);
#endif
            foreach (var l in lamps) { l.want *= dim; l.Tick(dt); } Reals(key * dim, keyC, blinders * dim, flash * dim, amb * dim, ambC); Beams(t);
        }
        void Palette(string id)
        {
            switch (id) { case "cold": A = new Color(.18f, .5f, 1); B = new Color(1, .06f, .03f); break; case "glass": A = new Color(.02f, .85f, .75f); B = new Color(.75f, .08f, 1); break; case "signal": A = new Color(1, .33f, .04f); B = new Color(1, .02f, .01f); break; case "salt": A = new Color(.55f, .35f, 1); B = new Color(1, .5f, .25f); break; default: A = new Color(.95f, .2f, .45f); B = new Color(.2f, .9f, .5f); break; }
        }

        void Headliner(Gig g, float t, ref float key, ref Color keyC, ref float blinders, ref float flash, ref float amb, ref Color ambC)
        {
            var s = g.part; if (s == null) return; float into = g.time - s.start, left = s.end - g.time, u = Mathf.Clamp01(into / (s.end - s.start)), ph = g.beatPhase; int bt = Mathf.Max(0, g.beat), br = Mathf.Max(0, g.bar); float k = g.kick, sn = g.snare, cr = g.crash; Color cool = Color.Lerp(A, Color.white, .35f); int way = g.song.id == "glass" ? 1 : g.song.id == "signal" ? 2 : 0; string kind = s.kind; if (hand != null) { kind = hand; into = t - handAt; left = 99; u = Mathf.Clamp01(into / 9); }       // 0 straight lines that flip, 1 slow water, 2 low and wide, from the floor
            switch (kind)
            {
                case "black": break;
                case "intro":                                                   // black, then blue breathing out of the floor
                    Each("floor", l => { l.colour = A; l.want = Mathf.Clamp01(u * 2.4f - Mathf.Abs(l.side) * .7f) * (.35f + .2f * Mathf.Sin(t * .8f + l.index)); l.aim = l.Home + new Vector3(l.side * 1.2f, 4, -.5f - u * 5); l.speed = 40; }); Each("back", l => { l.colour = Color.Lerp(A, Color.white, .5f); l.want = u > .5f ? (u - .5f) * .5f : 0; l.aim = new Vector3(1 + l.side * 1.5f, -3.6f, 35.2f); l.angle = 1.5f; }); Bars(A, (i, n) => .05f + .2f * u * Mathf.PerlinNoise(t * .7f, i * 3.1f)); amb = .12f + u * .2f; ambC = A;
                    if (left < 1.2f) { flash = left < .9f && left > .12f ? Strobe(t, 6 + (1.2f - left) * 9) * .25f : 0; } break;
                case "riff":                                                    // two positions, flipped on the bar; everything breathes with the kick
                    bool f = br % 2 == 0; Each("floor", l => { l.colour = l.index % 2 == 0 == f ? cool : A; l.want = .30f + .7f * k; l.aim = way == 1 ? l.Home + new Vector3(Mathf.Sin(t * .9f + l.index * .8f) * 2.4f, 3.2f, -2.2f + Mathf.Cos(t * .7f + l.index) * 1.2f) : way == 2 ? new Vector3(1 + l.side * (f ? 9 : 3), -2.4f + (l.index % 2) * .5f, 24) : f ? new Vector3(1 - l.side * 6, 1.5f, 27) : l.Home + new Vector3(l.side * 4.5f, 3.4f, -3.2f); if (way == 2) { l.angle = 3.4f; l.want *= .8f; } if (way == 1) l.speed = 80; }); Each("back", l => { l.colour = Color.white; l.want = way == 2 ? .5f * sn : way == 1 ? .4f + .3f * k : l.index == bt % 5 ? .9f : .12f + .4f * sn; if (way == 1) { l.lobes = 6; l.angle = 5; l.colour = B; } l.aim = new Vector3(1 + l.side * 3.4f, -4.2f, 31 - (bt % 2) * 2); }); Each("front", l => { l.colour = A; l.want = .35f; l.aim = new Vector3(1 + l.side * 2.5f, -3.4f, 36.5f); l.angle = 5; });
                    Bars(cool, (i, n) => (bt * 2 + (ph > .5f ? 1 : 0)) % 4 == i ? 1 : .10f + .5f * k); flash = into < .32f ? Strobe(t, 14) : cr * .25f * Strobe(t, 17); key = .35f; keyC = cool; amb = .35f + .5f * k; ambC = A; break;
                case "verse":                                                   // quiet light: a curtain from the back, faces half in the dark
                    Each("back", l => { l.colour = Color.Lerp(A, Color.white, .15f); l.want = .55f; l.aim = new Vector3(1 + l.side * 3.6f + Mathf.Sin(t * .35f + l.index) * .5f, -3.6f, 34.4f); l.speed = 50; l.angle = 1.7f; }); Each("floor", l => { bool on = (l.index + br) % 3 == 0; l.colour = B; l.want = on ? .10f + .55f * sn : 0; l.aim = l.Home + new Vector3(-l.side * 2, 3, -2.4f); }); Bars(A, (i, n) => .06f + .35f * sn); key = .42f; keyC = W; amb = .22f; ambC = A; break;
                case "pre":                                                     // everything climbs and gets whiter
                    Each("floor", l => { l.colour = Color.Lerp(A, Color.white, u); l.want = .3f + .6f * u * (.5f + .5f * k); l.aim = l.Home + new Vector3(l.side * Mathf.Lerp(4, .4f, u), 3.6f, Mathf.Lerp(-6, -1, u)); l.speed = 70; }); Each("back", l => { l.colour = Color.Lerp(A, Color.white, u); l.want = .3f + .5f * u; l.aim = new Vector3(1 + l.side * 4, -4, Mathf.Lerp(35, 24, u)); l.speed = 60; }); Bars(Color.Lerp(A, Color.white, u), (i, n) => u * (.3f + .7f * k)); if (left < .28f) { Kill("floor", "back", "bar"); key = 0; } else { flash = u > .55f ? Strobe(t, Mathf.Lerp(5, 16, u)) * (u - .5f) : 0; key = .35f; } amb = .2f + .5f * u; ambC = Color.Lerp(A, Color.white, u); break;
                case "chorus":                                                  // open: wide, slow, warm on faces, the room lit for the people in it
                    Each("floor", l => { l.colour = (l.index + br / 4) % 2 == 0 ? Color.Lerp(A, Color.white, .25f) : B; l.want = .72f + .28f * k; l.aim = way == 2 ? new Vector3(1 + l.side * 7, -1.2f + Mathf.Sin(t * .35f) * 1.6f, 22) : way == 1 ? l.Home + new Vector3(l.side * 1.4f + Mathf.Sin(t * .5f) * 2.6f, 3.6f, -2.6f) : new Vector3(1 + l.side * 5.5f + Mathf.Sin(t * .55f + l.index * .7f) * 2.4f, .4f + Mathf.Sin(t * .8f + l.index) * 1.1f, 25); l.speed = 90; if (way == 2) l.angle = 4; }); Each("back", l => { l.colour = Color.Lerp(A, Color.white, .6f); l.want = .75f; l.aim = new Vector3(1 + l.side * 7 + Mathf.Sin(t * .5f) * 2, -3.9f + Mathf.Sin(t * .7f + l.index) * .6f, 26); l.speed = 90; l.lobes = 5; l.angle = 4.5f; }); Each("front", l => { l.colour = B; l.want = .4f; l.aim = new Vector3(1 + l.side * 4, -3.6f, 37.5f); l.angle = 6; });
                    Bars(Color.Lerp(B, Color.white, .3f), (i, n) => .45f + .55f * k); blinders = into < .7f ? 1 - into : bt % 8 == 0 && br % 4 == 0 ? Mathf.Clamp01(1 - ph * 1.6f) * .8f : cr * .08f; key = .75f; amb = .7f; ambC = Color.Lerp(A, B, .5f + .5f * Mathf.Sin(t * .4f)); break;
                case "breakdown":                                               // darkness between hits
                    float h = k * k; Each("floor", l => { l.colour = (br % 4 == 3) ? Color.white : B; l.want = h * 1.1f; l.aim = (Song.Last(g.song.kick, g.time) + l.index) % 3 == 0 ? new Vector3(1 + l.side * 2, -3, 27) : l.Home + new Vector3(l.side * (3 - (bt % 3)), 3.2f, -2 - bt % 4); l.speed = 420; }); Each("back", l => { l.colour = Color.white; l.want = sn * 1.1f; l.aim = new Vector3(1 + l.side * 3, -4, 30); l.angle = 3; }); Bars(B, (i, n) => h); flash = cr > .72f ? Strobe(t, 15) * cr : 0; blinders = sn > .6f && br % 4 == 3 ? sn * .7f : 0; key = .05f + .16f * h; keyC = B; amb = .06f + 1.1f * h; ambC = B; break;
                case "silence":                                                 // nothing at all, and one lamp for the voice
                    Each("back", l => { l.want = l.index == 2 ? g.song.Singing(g.time) ? .8f : .16f : 0; l.colour = Color.white; l.aim = new Vector3(1, -3.6f, 34.5f); l.angle = 2.6f; }); amb = 0; break;
                case "bridge": Each("back", l => { l.colour = Color.Lerp(A, Color.white, .3f); l.want = .35f + .25f * Mathf.Sin(t * .6f + l.index * 1.3f); l.aim = new Vector3(1 + l.side * 4 + Mathf.Sin(t * .3f + l.index), -4, 29 + Mathf.Cos(t * .25f + l.index) * 3); l.speed = 30; l.lobes = 4; l.angle = 6; }); Each("floor", l => { l.colour = B; l.want = .16f + .1f * Mathf.Sin(t + l.index * 2); l.aim = l.Home + new Vector3(l.side, 4, 0); l.speed = 40; }); Bars(A, (i, n) => Mathf.PerlinNoise(t * 1.8f, i * 5) > .62f ? .5f : .03f); key = .2f; keyC = A; amb = .3f; ambC = Color.Lerp(A, B, .5f + .5f * Mathf.Sin(t * .3f)); if (left < 3) flash = Strobe(t, 12) * (3 - left) * .1f; break;
                case "solo": Each("front", l => { l.colour = Color.white; l.want = l.index < 2 ? .75f : 0; l.aim = new Vector3(3.55f, -2.5f, 34.95f); l.angle = 3; }); Each("floor", l => { l.colour = A; l.want = (l.index == (bt * 2 + (ph > .5f ? 1 : 0)) % 6) ? .9f : .14f; l.aim = l.Home + new Vector3(l.side * 2.4f, 3.5f, -3); }); Each("back", l => { l.colour = B; l.want = .3f + .4f * sn; l.aim = new Vector3(1 - l.side * 4, -4, 30); }); Bars(A, (i, n) => .15f + .6f * k); key = .5f; amb = .45f; ambC = A; break;
                default: float o = Mathf.Clamp01(1 - u * 1.1f); Each("floor", l => { l.colour = A; l.want = o * .5f; l.aim = l.Home + new Vector3(l.side * 2, 4, -2); l.speed = 30; }); Each("back", l => { l.colour = W; l.want = o * .4f; l.aim = new Vector3(1 + l.side * 3, -4, 27); l.speed = 25; }); Bars(A, (i, n) => o * .3f); blinders = into < .5f ? 1 : 0; key = o * .4f; amb = .3f * o; ambC = A; break;
            }
        }
        // The support gets what the house has: four lamps, two moving heads, slow colours.
        void Small(Gig g, float t, ref float key, ref Color keyC, ref float flash, ref float amb) { var s = g.part; float e = s != null ? s.energy : .4f; Each("back", l => { l.colour = l.index % 2 == 0 ? A : B; l.want = l.index == 0 || l.index == 4 ? .25f + .4f * e : l.index == 2 && e > .8f ? .3f : 0; l.aim = new Vector3(1 + l.side * 2 + Mathf.Sin(t * .3f + l.index) * 1.2f, -3.9f, 32.5f); l.speed = 40; l.angle = 4; }); Bars(A, (i, n) => e * .2f * (.4f + .6f * g.kick)); key = .28f + .25f * e; keyC = Color.Lerp(W, A, .25f + .25f * Mathf.Sin(t * .25f)); amb = .15f + .3f * e; }
        // Daylight colours and one lamp after another being checked, for as long as somebody is working under it.
        void Work(float t, ref float key, ref Color keyC, ref float amb, ref Color ambC) { int on = (int)(t * .4f) % 15; foreach (var l in lamps) if (l.kind == LampKind.Head && lamps.IndexOf(l) == on) { l.want = .35f; l.colour = Color.white; l.aim = new Vector3(1 + Mathf.Sin(t) * 3, -3.6f, 32 + Mathf.Cos(t * .8f) * 3); } key = .5f; keyC = new Color(1, .95f, .88f); amb = .22f; ambC = W; }
        // Between bands: low blue on the deck so that nobody falls off it.
        void Dim(Phase p, float t, ref float key, ref Color keyC, ref float amb) { Each("back", l => { if (l.index == 1 || l.index == 3) { l.colour = new Color(.25f, .35f, 1); l.want = p == Phase.Set || p == Phase.Between ? .10f : .2f; l.aim = new Vector3(1 + l.side * 2, -3.6f, 36.5f); l.angle = 7; l.speed = 40; } }); amb = p == Phase.House ? .22f : .1f; key = p == Phase.House ? .08f : 0; keyC = W; }

        void Each(string g, System.Action<Lamp> f) { foreach (var l in lamps) if (l.group == g) f(l); }
        void Bars(Color k, System.Func<int, float, float> f) { foreach (var l in lamps) if (l.group == "bar") { l.colour = k; l.want = f(l.index, l.side); l.aim = l.Home + new Vector3(0, 1.4f, -1.2f); } }
        void Kill(params string[] g) { foreach (var l in lamps) if (System.Array.IndexOf(g, l.group) >= 0) l.want = 0; }
        static float Strobe(float t, float hz) => Mathf.Repeat(t * hz, 1) < .32f ? 1 : 0;

        // A dozen real lights stand in for what thirty lamps do to skin, wood and faces in the front rows.
        void Reals(float key, Color kc, float blinders, float flash, float amb, Color ac)
        {
#if DS_HDRP
            if (keyData == null) keyData = keyL.GetComponent<HDAdditionalLightData>(); if (keyL.shadows != (shadow ? LightShadows.Soft : LightShadows.None)) keyData.EnableShadows(shadow); if (shadow && Time.frameCount % 3 == 0 && keyL.enabled) keyData.RequestShadowMapRendering();        // the one shadow on the backdrop is drawn every third frame
#endif
            foreach (var l in lamps) { if (l.group == "key") { l.want = Mathf.Max(l.want, key); l.colour = kc; l.aim = new Vector3(1 + l.side * 2, -2.6f, 35.6f); } if (l.group == "blind") { l.want = blinders; l.colour = new Color(1, .72f, .42f); l.aim = new Vector3(1 + l.side * 2.5f, -2.6f, 27); } if (l.group == "strobe") { l.want = flash; l.colour = new Color(.9f, .95f, 1); l.aim = l.Home + new Vector3(0, .4f, -3); } }
            Color bc = Color.black, sc = Color.black; float bl = 0, a = 0, b = 0; Lamp s1 = null, s2 = null; foreach (var l in lamps) { if (l.group == "back") { bc += l.colour * l.level; bl += l.level; } if (l.kind != LampKind.Head) continue; if (l.aim.z < 33.2f && l.aim.y < -1) { if (l.level > a) { s2 = s1; b = a; s1 = l; a = l.level; } else if (l.level > b) { s2 = l; b = l.level; } } }
            if (bl > .001f) bc /= bl; bl /= 5; Set(keyL, fb + V(-2.9f, 0, -.2f), O(1.6f, -2.9f, 36), kc, key * 2100); Set(keyR, fb + V(2.9f, 0, -.2f), O(.4f, -2.9f, 36), kc, key * 1600); Set(backL, bb + V(-2, 0, -.1f), O(1.6f, -4, 32.4f), bc, bl * 5200); Set(backR, bb + V(2, 0, -.1f), O(.4f, -4, 32.4f), bc, bl * 5200);
            Set(wash, O(1, -2.9f, 38.3f), c, ac, amb * 260); Set(strobe, O(1, -2.6f, 37.9f), c, new Color(.88f, .94f, 1), flash * 5200); Set(blind, fb + V(0, .1f, -.3f), O(1, -4.2f, 26), new Color(1, .72f, .42f), blinders * 5200); Set(air, O(1, -1.2f, 30), c, ac, amb * 52);
            if (s1 != null) Set(sweepA, s1.Eye, s1.Eye + s1.Dir, s1.colour, a * 26000); else sweepA.enabled = false; if (s2 != null) Set(sweepB, s2.Eye, s2.Eye + s2.Dir, s2.colour, b * 26000); else sweepB.enabled = false;
        }
        public static bool draw = true, real = true, shadow = true;
#if DS_HDRP
        HDAdditionalLightData keyData;
#endif
        void Beams(float t)
        {
            int n = 0; foreach (var l in lamps) { if (l.level < .004f || n >= beams.Length || l.kind == LampKind.Strobe) continue; var e = l.Eye; var d = l.Dir; float reach = l.kind == LampKind.Head ? 17 : l.kind == LampKind.Bar ? 2.6f : l.kind == LampKind.Blinder ? 7 : 8; var k = l.colour.linear * (l.level * l.peak); beams[n++] = new Beam { a = new Vector4(e.x, e.y, e.z, reach), d = new Vector4(d.x, d.y, d.z, Mathf.Tan(l.angle * Mathf.Deg2Rad)), c = new Vector4(k.r, k.g, k.b, l.lens), g = new Vector4(l.lobes, t * .6f, 0, 0) }; }
            if (n == 0 || mat == null || !draw) return;
#if DS_HDRP
            buf.SetData(beams, 0, 0, n); mat.SetFloat("_Haze", .055f * smoke * haze); mat.SetFloat("_Clock", t); Graphics.RenderMeshPrimitives(rp, cone, 0, n);
#else
            Draw(n, t);
#endif
        }
        static Mesh Cone()
        {
            const int S = 20; var v = new Vector3[S * 2 + 2]; var f = new List<int>(); for (int i = 0; i < S; i++) { float a = i * Mathf.PI * 2 / S; v[i] = new Vector3(Mathf.Cos(a), Mathf.Sin(a), 0); v[S + i] = new Vector3(Mathf.Cos(a), Mathf.Sin(a), 1); int j = (i + 1) % S; f.AddRange(new[] { i, j, S + i, j, S + j, S + i, 2 * S, j, i, 2 * S + 1, S + i, S + j }); }
            v[2 * S] = Vector3.zero; v[2 * S + 1] = Vector3.forward; var m = new Mesh { name = "beam", vertices = v }; m.SetTriangles(f, 0); m.bounds = new Bounds(Vector3.zero, Vector3.one * 100); return m;
        }
    }
}
