using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS
{
    // Sky, sun, cloud, rain, wet ground, street lamps, exposure and the film look, from the minute of the day.
    // Call Daylight.Set(minute, rain) every frame: it does next to nothing unless something has moved.
    // Paris, 12 March: sun up 07:07, down 18:52. The street is 10 m wide between 15 m fronts, so the sun itself mostly touches the top floors.
    [ExecuteAlways]
    public partial class Daylight : MonoBehaviour       // DaylightWeb.cs is the other half, for the browser
    {
        // Rendering layers. Sky light and sun only reach layer 0. Whatever has bit 4..7 lives indoors and gets no light from the sky.
        public const uint Outside = 1, BusWalls = 1 << 4, BusBodies = 1 << 5, HallWalls = 1 << 6, HallBodies = 1 << 7;
        const uint Indoors = BusWalls | BusBodies | HallWalls | HallBodies;

        public static Daylight It; public static float minute = 690, rain;
        public static float Night { get; private set; }                        // 0 day .. 1 night
        public static float Wet { get; private set; } = .75f;                  // how soaked the ground is; dries slowly
        public static Color Sky { get; private set; }                          // light of the open sky, nits
        public static Color Street { get; private set; }                       // what comes in through a window: sky by day, sodium by night, nits
        public static Vector2 soft = new Vector2(0, 0);                         // traced light inside the bus: x bumps off, y softening
        public static float clock = -1, tilt = -3.6f;                         // what the watch says, for shops (the sky has its own time); how high the sun gets, by the date
        public static float Clock => clock < 0 ? minute : clock; public static float summer;                                           // 0 a grey March, 1 a day in June: higher sun, less cloud
        public static float compensation;                                      // for the options screen, in stops
        [Range(0, 1440)] public float editMinute = 690; [Range(0, 1)] public float editRain;

        // One line per moment. sky: above, at the horizon, below. sun: lux and colour. haze: how far one sees, metres.
        struct Key { public float t; public Color top, mid, low, sun; public float lux, haze, cloud; public Key(float t, Color top, Color mid, Color low, float lux, Color sun, float haze, float cloud) { this.t = t; this.top = top; this.mid = mid; this.low = low; this.lux = lux; this.sun = sun; this.haze = haze; this.cloud = cloud; } }
        static Color C(float r, float g, float b) => new Color(r, g, b);
        static readonly Key[] keys =
        {
            new Key(0, C(.030f, .034f, .048f), C(.085f, .060f, .042f), C(.02f, .015f, .01f), .12f, C(.6f, .75f, 1), 160, .6f),
            new Key(375, C(.05f, .06f, .09f), C(.11f, .08f, .06f), C(.02f, .015f, .01f), .12f, C(.6f, .75f, 1), 140, .6f),
            new Key(400, C(3f, 4.4f, 8f), C(9, 9, 11), C(1, 1, 1), 0, C(1, .8f, .6f), 140, .5f),
            new Key(430, C(150, 185, 240), C(330, 340, 370), C(50, 50, 50), 20, C(1, .8f, .65f), 150, .4f),
            new Key(540, C(1300, 1450, 1650), C(1900, 1980, 2100), C(330, 325, 315), 900, C(1, .95f, .88f), 220, .4f),
            new Key(690, C(2700, 2880, 3150), C(3600, 3720, 3850), C(700, 690, 665), 2600, C(1, .97f, .92f), 260, .45f),
            new Key(840, C(2900, 3250, 3850), C(4300, 4500, 4700), C(800, 780, 740), 9000, C(1, .96f, .89f), 400, .5f),
            new Key(1020, C(1500, 1950, 2750), C(3400, 3150, 2750), C(520, 480, 420), 17000, C(1, .77f, .52f), 420, .5f),
            new Key(1095, C(330, 460, 760), C(1250, 860, 560), C(120, 100, 85), 2600, C(1, .55f, .28f), 330, .55f),
            new Key(1132, C(75, 115, 230), C(330, 205, 140), C(28, 24, 22), 60, C(1, .45f, .22f), 280, .55f),
            new Key(1155, C(12, 21, 50), C(48, 36, 36), C(4, 3.4f, 3), 0, C(1, .5f, .3f), 240, .55f),
            new Key(1170, C(2.6f, 4.8f, 12f), C(7.5f, 6.6f, 7.4f), C(.7f, .55f, .45f), 0, C(.6f, .75f, 1), 220, .55f),
            new Key(1205, C(.12f, .17f, .32f), C(.30f, .22f, .18f), C(.05f, .04f, .03f), .12f, C(.6f, .75f, 1), 180, .6f),
            new Key(1440, C(.030f, .034f, .048f), C(.085f, .060f, .042f), C(.02f, .015f, .01f), .12f, C(.6f, .75f, 1), 160, .6f),
        };

        Light sun; MeshRenderer fall; Material fallMat; float lastMinute = -99, lastRain = -99, lastWet = -99; bool lampsOn;
#if DS_HDRP
        Volume volume; VolumeProfile look; GradientSky sky; CloudLayer clouds; Fog fog; Exposure exposure; ColorAdjustments grade; WhiteBalance white; Bloom bloom; IndirectLightingController ambient; ScreenSpaceReflection ssr; HDShadowSettings shadows;
        HDAdditionalLightData sunData;
#endif
        static readonly int WeatherId = Shader.PropertyToID("_DSWeather"), NightId = Shader.PropertyToID("_DSNight"), SkyId = Shader.PropertyToID("_DSSkyLight"), LampP = Shader.PropertyToID("_DSLampP"), LampC = Shader.PropertyToID("_DSLampC"), RoofA = Shader.PropertyToID("_DSRoofA"), RoofB = Shader.PropertyToID("_DSRoofB");
        static readonly Vector4[] lampP = new Vector4[8], lampC = new Vector4[8], roofA = new Vector4[4], roofB = new Vector4[4];

        public static void Set(float minuteOfDay, float rainNow)
        {
            minute = Mathf.Repeat(minuteOfDay, 1440); rain = Mathf.Clamp01(rainNow); if (It == null) { It = FindAnyObjectByType<Daylight>(); if (It == null) It = new GameObject("Daylight").AddComponent<Daylight>(); }
        }

        // Boxes no rain falls in: the bus, the hall, the restaurant. Up to four.
        public static void Roof(int i, Bounds b) { roofA[i] = b.min; roofB[i] = b.max; Shader.SetGlobalVectorArray(RoofA, roofA); Shader.SetGlobalVectorArray(RoofB, roofB); }

        // Puts a body, or anything carried, in or out of the bus's own light.
        public static void Dress(Transform root, uint layer) { root.GetComponentsInChildren(true, dressed); foreach (var r in dressed) r.renderingLayerMask = layer; dressed.Clear(); }
        static readonly List<Renderer> dressed = new List<Renderer>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { It = null; minute = 690; rain = 0; Wet = .75f; compensation = summer = 0; clock = -1; tilt = -3.6f; }

        void OnEnable() { It = this; Build(); lastMinute = -99; }
#if DS_HDRP
        void OnDisable() { if (volume != null) Kill(volume.gameObject); if (sun != null) Kill(sun.gameObject); if (fall != null) Kill(fall.gameObject); if (look != null) Kill(look); volume = null; look = null; if (It == this) It = null; }
#endif
        static void Kill(Object o) { if (Application.isPlaying) Destroy(o); else DestroyImmediate(o); }

        void Update()
        {
            if (!Application.isPlaying) { minute = editMinute; rain = editRain; Wet = Mathf.Max(.75f, rain); }
            else { float to = rain > .02f ? 1 : .72f; if (summer > .5f && rain <= .02f) to = .12f; Wet = Mathf.MoveTowards(Wet, to, Time.deltaTime * (to > Wet ? .03f : .002f)); }
            Shader.SetGlobalVector(WeatherId, new Vector4(Wet, rain, Time.time, .22f + .3f * rain));
            if (Mathf.Abs(minute - lastMinute) > .4f || Mathf.Abs(rain - lastRain) > .01f || Mathf.Abs(Wet - lastWet) > .02f) Apply();
            if (fall != null) { bool on = rain > .01f; if (fall.enabled != on) fall.enabled = on; var c = Camera.main; if (on && c != null) fall.transform.position = c.transform.position; }
        }

        public void Refresh(float m, float r) { editMinute = m; editRain = r; lastMinute = -99; Update(); }

        GameObject Child(string n) { var g = new GameObject(n) { hideFlags = HideFlags.DontSave | HideFlags.NotEditable }; g.transform.SetParent(transform, false); return g; }
#if DS_HDRP
        static T Over<T>(VolumeProfile p) where T : VolumeComponent => p.Add<T>(false);

        void Build()
        {
            foreach (var n in new[] { "look", "sun", "rain" }) { var old = transform.Find(n); if (old != null) Kill(old.gameObject); }
            look = ScriptableObject.CreateInstance<VolumeProfile>(); look.hideFlags = HideFlags.DontSave; volume = Child("look").AddComponent<Volume>(); volume.isGlobal = true; volume.priority = 0; volume.sharedProfile = look;
            var env = Over<VisualEnvironment>(look); env.skyType.Override((int)SkyType.Gradient); env.cloudType.Override((int)CloudType.CloudLayer); env.skyAmbientMode.Override(SkyAmbientMode.Dynamic);
            sky = Over<GradientSky>(look); sky.gradientDiffusion.Override(1.6f); sky.skyIntensityMode.Override(SkyIntensityMode.Multiplier); sky.multiplier.Override(1); sky.updateMode.Override(EnvironmentUpdateMode.OnChanged);
            clouds = Over<CloudLayer>(look); clouds.layers.Override(CloudMapMode.Single); clouds.resolution.Override(CloudResolution.CloudResolution1024); clouds.shadowMultiplier.Override(0); clouds.layerA.opacityR.Override(1); clouds.layerA.opacityG.Override(.5f); clouds.layerA.opacityB.Override(.35f); clouds.layerA.altitude.Override(1400); clouds.layerA.scrollSpeed.Override(new WindParameter.WindParamaterValue { mode = WindParameter.WindOverrideMode.Custom, customValue = 18 }); clouds.layerA.lighting.Override(true); clouds.layerA.steps.Override(4); clouds.layerA.thickness.Override(.5f);
            fog = Over<Fog>(look); fog.enabled.Override(true); fog.enableVolumetricFog.Override(true); fog.baseHeight.Override(0); fog.maximumHeight.Override(38); fog.maxFogDistance.Override(600); fog.albedo.Override(new Color(.86f, .90f, .95f)); fog.anisotropy.Override(.45f); fog.depthExtent.Override(48); fog.fogControlMode = FogControl.Manual; fog.screenResolutionPercentage.Override(12.5f); fog.volumeSliceCount.Override(56); fog.denoisingMode.Override(FogDenoisingMode.Reprojection); fog.globalLightProbeDimmer.Override(.6f);
            exposure = Over<Exposure>(look); exposure.mode.Override(ExposureMode.AutomaticHistogram); exposure.meteringMode.Override(MeteringMode.CenterWeighted); exposure.limitMin.Override(.2f); exposure.limitMax.Override(14.5f); exposure.adaptationMode.Override(AdaptationMode.Progressive); exposure.adaptationSpeedDarkToLight.Override(2.6f); exposure.adaptationSpeedLightToDark.Override(1.1f); exposure.histogramPercentages.Override(new Vector2(30, 94)); exposure.histogramUseCurveRemapping.Override(true); exposure.curveMap.Override(Eyes()); exposure.limitMinCurveMap.Override(Line(-6, -2.2f, 16, 15)); exposure.limitMaxCurveMap.Override(Line(-6, 15, 16, 15));
            ssr = Over<ScreenSpaceReflection>(look); ssr.enabled.Override(true); ssr.usedAlgorithm.Override(ScreenSpaceReflectionAlgorithm.PBRAccumulation); ssr.quality.Override(1); ssr.minSmoothness = .50f; ssr.smoothnessFadeStart = .62f;
            var ao = Over<ScreenSpaceAmbientOcclusion>(look); ao.intensity.Override(1.25f); ao.radius.Override(1.6f); ao.directLightingStrength.Override(.15f); ao.quality.Override(1);
            var contact = Over<ContactShadows>(look); contact.enable.Override(true); contact.length.Override(.12f); contact.maxDistance.Override(24); var micro = Over<MicroShadowing>(look); micro.enable.Override(true); micro.opacity.Override(.8f);
            shadows = Over<HDShadowSettings>(look); shadows.maxShadowDistance.Override(75); shadows.cascadeShadowSplitCount.Override(3); shadows.cascadeShadowSplit0.Override(.10f); shadows.cascadeShadowSplit1.Override(.35f);
            var gi = Over<GlobalIllumination>(look); gi.enable.Override(false);
            ambient = Over<IndirectLightingController>(look); ambient.indirectDiffuseLightingMultiplier.Override(0); ambient.indirectDiffuseLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)Indoors); ambient.reflectionLightingMultiplier.Override(0); ambient.reflectionLightingLayers.Override((UnityEngine.Rendering.HighDefinition.RenderingLayerMask)(BusWalls | BusBodies));      // the bus brings its own reflections
            bloom = Over<Bloom>(look); bloom.intensity.Override(.16f); bloom.scatter.Override(.66f); bloom.threshold.Override(0); bloom.quality.Override(1); var tone = Over<Tonemapping>(look); tone.mode.Override(TonemappingMode.ACES);
            grade = Over<ColorAdjustments>(look); grade.contrast.Override(-4); grade.saturation.Override(-4); white = Over<WhiteBalance>(look); white.temperature.Override(-2);
            var vig = Over<Vignette>(look); vig.intensity.Override(.20f); vig.smoothness.Override(.5f); var grain = Over<FilmGrain>(look); grain.type.Override(FilmGrainLookup.Thin1); grain.intensity.Override(.14f); var mb = Over<MotionBlur>(look); mb.intensity.Override(.22f); mb.maximumVelocity.Override(60);
            var g = Child("sun"); sun = g.AddComponent<Light>(); sun.type = LightType.Directional; sun.shadows = LightShadows.Soft; sun.lightUnit = LightUnit.Lux; sun.useColorTemperature = false; sunData = g.AddComponent<HDAdditionalLightData>(); sunData.SetShadowResolutionOverride(true); sunData.SetShadowResolution(2048); sunData.interactsWithSky = false; sunData.lightlayersMask = (UnityEngine.Rendering.HighDefinition.RenderingLayerMask)Outside; sunData.useContactShadow.useOverride = true; sunData.useContactShadow.@override = true;
            Rain();
        }
#endif

        // In the dark the eye never opens all the way: a night stays a night, a bunk stays a cave.
        static AnimationCurve Eyes() => new AnimationCurve(new Keyframe(-6, -1.0f, 0, .3f), new Keyframe(0, 1.1f, .5f, .5f), new Keyframe(3, 3.1f, .72f, .72f), new Keyframe(7, 6.7f, .92f, .92f), new Keyframe(12, 11.7f, .97f, .97f), new Keyframe(16, 15.6f, 1, 1));
        static AnimationCurve Line(float x0, float y0, float x1, float y1) => AnimationCurve.Linear(x0, y0, x1, y1);
        static float Smooth(float a, float b, float x) { x = Mathf.Clamp01((x - a) / (b - a)); return x * x * (3 - 2 * x); }

        void Apply()
        {
            lastMinute = minute; lastRain = rain; lastWet = Wet; int i = 1; while (i < keys.Length - 1 && keys[i].t < minute) i++; Key a = keys[i - 1], b = keys[i]; float k = Mathf.InverseLerp(a.t, b.t, minute);
            // brightness runs over six orders of magnitude, so it is blended in stops
            Color top = Mix(a.top, b.top, k), mid = Mix(a.mid, b.mid, k), low = Mix(a.low, b.low, k); float dim = 1 - .45f * rain; float grey = rain * .75f; top = Grey(top, grey) * dim; mid = Grey(mid, grey) * dim * (1 - .15f * rain); low *= dim;
#if DS_HDRP
            sky.top.Override(top); sky.middle.Override(mid); sky.bottom.Override(low);
#endif
            Sky = (top + mid) * .5f; Night = 1 - Smooth(-.3f, 2.4f, Mathf.Log10(Mathf.Max(Lum(Sky), 1e-3f)));
            float lux = Mathf.Lerp(a.lux, b.lux, k) * Mathf.Pow(1 - rain, 2) * (1 + 3.2f * summer); sun.color = Color.Lerp(a.sun, b.sun, k); sun.intensity = Mathf.Max(lux, .001f); sun.enabled = lux > .05f; Aim();
#if DS_HDRP
            sunData.angularDiameter = Mathf.Lerp(9, 1.2f, Smooth(3000, 12000, lux)); sunData.volumetricDimmer = .6f;
            clouds.opacity.Override(Mathf.Lerp(a.cloud, b.cloud, k) * (1 - .4f * rain) * (1 - .45f * summer)); clouds.layerA.tint.Override(Color.white); clouds.layerA.exposure.Override(0); clouds.layerA.ambientProbeDimmer.Override(1);
            fog.meanFreePath.Override(Mathf.Lerp(a.haze, b.haze, k) / (1 + 1.6f * rain)); grade.postExposure.Override(compensation + .45f * (1 - Night));      /* a grey day is grey, not dusk */  grade.saturation.Override(Mathf.Lerp(-6, -1, Night) - 4 * rain);
#else
            Air(top, mid, low, Mathf.Lerp(a.haze, b.haze, k) / (1 + 1.6f * rain), Mathf.Lerp(a.cloud, b.cloud, k) * (1 - .4f * rain));
#endif
            float glow = Smooth(.35f, .8f, Night); Street = Sky + new Color(2.6f, 1.25f, .42f) * glow; Lamps(glow > .02f);
            Shader.SetGlobalVector(NightId, new Vector4(Night, minute / 60, soft.x, soft.y)); Shader.SetGlobalVector(SkyId, new Vector4(Sky.r, Sky.g, Sky.b, 0) * .30f); BusLight.Mark();
        }
        static float Lum(Color c) => .2126f * c.r + .7152f * c.g + .0722f * c.b;
        static Color Grey(Color c, float k) { float l = Lum(c); return Color.Lerp(c, new Color(l * .95f, l, l * 1.05f), k); }
        static Color Mix(Color a, Color b, float k) => new Color(Stops(a.r, b.r, k), Stops(a.g, b.g, k), Stops(a.b, b.b, k));
        static float Stops(float a, float b, float k) => Mathf.Exp(Mathf.Lerp(Mathf.Log(a), Mathf.Log(b), k));

        // Where the sun is over Paris; the moon stands in for it at night. North lies up the street (-X) and a little towards the far side.
        void Aim()
        {
            float lat = 48.87f * Mathf.Deg2Rad, dec = tilt * Mathf.Deg2Rad, h = (minute / 60 - 13.0f) * 15 * Mathf.Deg2Rad, el = Mathf.Asin(Mathf.Sin(lat) * Mathf.Sin(dec) + Mathf.Cos(lat) * Mathf.Cos(dec) * Mathf.Cos(h)), az = Mathf.PI + Mathf.Atan2(Mathf.Sin(h), Mathf.Cos(h) * Mathf.Sin(lat) - Mathf.Tan(dec) * Mathf.Cos(lat));
            if (el < .035f) { if (Night > .5f) { el = .75f; az = 2.2f; } else el = .035f; } float q = az - 35 * Mathf.Deg2Rad; var d = new Vector3(-Mathf.Cos(q) * Mathf.Cos(el), Mathf.Sin(el), Mathf.Sin(q) * Mathf.Cos(el)); sun.transform.rotation = Quaternion.LookRotation(-d);
        }

        void Lamps(bool on)
        {
            if (on == lampsOn && StreetLamp.Fresh) return; lampsOn = on; StreetLamp.Fresh = true; int n = 0; for (int i = 0; i < 8; i++) lampC[i] = Vector4.zero;
            foreach (var l in StreetLamp.All) { l.Light(on); if (on && n < 8) { var p = l.Head; lampP[n] = new Vector4(p.x, p.y, p.z, 16); lampC[n++] = new Vector4(300, 165, 62, 0); } } Shader.SetGlobalVectorArray(LampP, lampP); Shader.SetGlobalVectorArray(LampC, lampC);
        }

        // One mesh of streaks that the shader wraps round the camera.
        void Rain()
        {
            var sh = Res.Load<Shader>("Set/StreetRain"); if (sh == null) return; const int n = 12000; var v = new Vector3[n * 4]; var u = new Vector2[n * 4]; var c = new Color[n * 4]; var t = new int[n * 6]; var r = new System.Random(5); float F() => (float)r.NextDouble();
            for (int i = 0; i < n; i++) { var p = new Vector3(F(), F(), F()); var k = new Color(F(), F(), F(), (i + .5f) / n); for (int j = 0; j < 4; j++) { v[i * 4 + j] = p; c[i * 4 + j] = k; u[i * 4 + j] = new Vector2(j == 1 || j == 2 ? 1 : -1, j > 1 ? 1 : -1); } int q = i * 4, w = i * 6; t[w] = q; t[w + 1] = q + 1; t[w + 2] = q + 2; t[w + 3] = q; t[w + 4] = q + 2; t[w + 5] = q + 3; }
            var m = new Mesh { name = "rain", hideFlags = HideFlags.DontSave, indexFormat = IndexFormat.UInt32, vertices = v, uv = u, colors = c, triangles = t, bounds = new Bounds(Vector3.zero, Vector3.one * 60) }; var g = Child("rain"); g.AddComponent<MeshFilter>().sharedMesh = m; fall = g.AddComponent<MeshRenderer>(); fallMat = new Material(sh) { hideFlags = HideFlags.DontSave }; fall.sharedMaterial = fallMat; fall.shadowCastingMode = ShadowCastingMode.Off; fall.motionVectorGenerationMode = MotionVectorGenerationMode.ForceNoMotion; fall.enabled = false;
        }
    }
}
