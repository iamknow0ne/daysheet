using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // For testing by hand or by script: be somewhere, at some hour, looking at whoever is there.
    public static class Bench
    {
        public static string Go(string place, string clock = null, bool quiet = true)
        {
            var w = Tour.world; if (w == null) return "no tour"; if (Tour.road.story.now != null) Tour.road.story.Leave(); if (Phone.Up) Phone.Lower(); Jobs.Now?.Cancel(); if (Pilot.It.seat != null) Pilot.It.Rise(); if (Flow.It.waiting) Flow.It.Waiting(false);
            if (clock != null) { int d = M.At(clock) - w.Minute; if (d > 0) { Tour.road.story.hold = true; Lives.It.Skip(d); Tour.road.story.hold = false; } } if (Tour.road.story.now != null) Tour.road.story.Leave(); if (quiet) Tour.road.story.quiet = w.t + 30;
            Tour.me.place = place; Flow.It.Put(place); var near = Lives.It.bodies.Values.Where(a => a.isActiveAndEnabled && a.head != null && (a.transform.position - Pilot.It.transform.position).magnitude < 14).OrderBy(a => (a.transform.position - Pilot.It.transform.position).magnitude).ToList();
            var see = near.Where(a => a.who.place == place && (a.transform.position - Pilot.It.transform.position).magnitude > 1.2f).ToList(); if (see.Count == 0) see = near; if (see.Count > 0) Face(see[0].head.position);
            return w.Clock + " " + place + ": " + string.Join(", ", w.Here.Where(p => p.place == place && !p.isPlayer).Select(p => p.Short + " " + p.act)) + " | house " + House.State + " | near " + near.Count;
        }
        // What the renderer believes about the air around the camera: for finding out why a room looks different in the app.
        public static string Air()
        {
#if !DS_HDRP
            return "";
#else
            var cam = Camera.main; var st = UnityEngine.Rendering.HighDefinition.HDCamera.GetOrCreate(cam).volumeStack; var v = VenueLights.It; string r = "pipeline " + UnityEngine.Rendering.GraphicsSettings.currentRenderPipeline.name + " quality " + QualitySettings.GetQualityLevel() + " light layers " + UnityEngine.Rendering.HighDefinition.HDCamera.GetOrCreate(cam).frameSettings.IsEnabled(UnityEngine.Rendering.HighDefinition.FrameSettingsField.LightLayers) + " | ";
            var i = st.GetComponent<UnityEngine.Rendering.HighDefinition.IndirectLightingController>(); r += "indirect " + i.indirectDiffuseLightingMultiplier.value + " layers " + (uint)i.indirectDiffuseLightingLayers.value + ", mirror " + i.reflectionLightingMultiplier.value + " layers " + (uint)i.reflectionLightingLayers.value + " probes " + i.reflectionProbeIntensityMultiplier.value;
            var e = st.GetComponent<UnityEngine.Rendering.HighDefinition.VisualEnvironment>(); r += " | sky " + e.skyType.value + " ambient " + e.skyAmbientMode.value + " clouds " + e.cloudType.value; var g = st.GetComponent<UnityEngine.Rendering.HighDefinition.GradientSky>(); r += " | gradient " + g.top.value + g.middle.value + g.bottom.value + " x" + g.multiplier.value + " ev" + g.exposure.value + " " + g.skyIntensityMode.value;
            var x = st.GetComponent<UnityEngine.Rendering.HighDefinition.Exposure>(); r += " | exposure " + x.mode.value + " comp " + x.compensation.value + " " + x.limitMin.value + ".." + x.limitMax.value; r += " | street " + VenueLights.Lum(Daylight.Street) + " sky " + VenueLights.Lum(Daylight.Sky) + " minute " + Daylight.minute;
            if (v != null) { r += " | " + v.name + " lamps on " + v.lamps.Count(l => l.light != null && l.light.isActiveAndEnabled) + "/" + v.lamps.Count + " airs"; foreach (var a in v.airs) { var b = a.volume.GetComponent<BoxCollider>(); if (b != null && b.bounds.Contains(cam.transform.position)) { a.volume.profile.TryGet(out UnityEngine.Rendering.HighDefinition.IndirectLightingController c); r += " [" + a.rooms + " nits " + a.nits + " day " + a.day + " shut " + a.shut + " share " + (c != null ? c.indirectDiffuseLightingMultiplier.value.ToString() : "none") + " parts " + a.volume.profile.components.Count + " eyes " + (a.eyes != null) + " volume on " + a.volume.isActiveAndEnabled + " global " + a.volume.isGlobal + " weight " + a.volume.weight + " priority " + a.volume.priority + " layer " + a.volume.gameObject.layer + " box on " + b.enabled + " near " + (b.ClosestPoint(cam.transform.position) - cam.transform.position).magnitude.ToString("G3") + " colliders " + a.volume.colliders.Count + " blend " + a.volume.blendDistance + " rules " + (c != null && c.indirectDiffuseLightingMultiplier.overrideState) + " live " + (c != null && c.active) + " shared " + (a.volume.sharedProfile != null) + "]"; } } }
            var near = Physics.OverlapSphere(cam.transform.position, 6).Select(k => k.GetComponentInParent<Renderer>()).Where(k => k != null).Take(3); foreach (var k in near) r += " | " + k.name + " layer " + k.renderingLayerMask + " " + k.sharedMaterial.name + " " + k.sharedMaterial.shader.name + " " + (k.sharedMaterial.GetTexture("_BaseColorMap") != null); var q = RenderSettings.ambientProbe; { var hd = cam.GetComponent<UnityEngine.Rendering.HighDefinition.HDAdditionalCameraData>(); r += " | camera sees volume layers " + (hd != null ? hd.volumeLayerMask.value : -1) + ", anchor " + (hd != null && hd.volumeAnchorOverride != null ? hd.volumeAnchorOverride.name + " " + hd.volumeAnchorOverride.position : "itself") + ", at " + cam.transform.position; int all = 0, on = 0; foreach (var o in Object.FindObjectsByType<UnityEngine.Rendering.Volume>(FindObjectsInactive.Include, FindObjectsSortMode.None)) { all++; if (o.isActiveAndEnabled) on++; } r += ", volumes " + on + "/" + all; } r += " | probe " + q[0, 0] + " " + q[1, 0]; return r;
#endif
        }
        public static void Face(Vector3 v) { var d = v - Pilot.It.Eye; Pilot.It.yaw = Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg; Pilot.It.pitch = Mathf.Clamp(-Mathf.Atan2(d.y, new Vector2(d.x, d.z).magnitude) * Mathf.Rad2Deg, -50, 50); }
        public static string Look(float yaw, float pitch = 0) { Pilot.It.yaw = yaw; Pilot.It.pitch = pitch; return ""; }
        public static string Meet(string id) { var a = Lives.It.bodies[id]; var f = a.transform.position + a.transform.forward * 1.25f; var c = Pilot.It.GetComponent<CharacterController>(); c.enabled = false; Pilot.It.transform.position = f; c.enabled = true; Face(a.head.position); return a.who.Short + " " + a.who.act + " at " + a.who.place; }
    }
}
