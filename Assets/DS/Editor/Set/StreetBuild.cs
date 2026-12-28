using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using static DS.Ed.SetKit;

namespace DS.Ed
{
    // Puts rue Boyer together from Tools/Set/Bus/street.py. World axes: venue front at z = 0, road z -8..-2, far fronts at z = -10.
    public static class StreetBuild
    {
        [Serializable] class Row { public float[] v; } [Serializable] class Rows { public Row[] rows; }

        public static string Street()
        {
            var g = new GameObject("Street"); var t = g.transform; var home = Under(t, "Fronts"); Material lit = Get("sodium_lit", -1), dark = Get("sodium", -1);
            foreach (var s in Read("street.busmesh"))
            {
                var o = Put(s, home, -1, Daylight.Outside, s.name == "ground" ? ShadowCastingMode.Off : ShadowCastingMode.On); if (s.name == "ground") o.layer = Layer.Ground; if (s.tag.kind != "lamp") continue;
                var l = o.AddComponent<StreetLamp>(); l.bulb = o.GetComponent<Renderer>(); l.slot = Array.IndexOf(s.mats, "sodium"); l.lit = lit; l.dark = dark; var at = new Vector3(s.tag.at[0], s.tag.at[1], s.tag.at[2]); bool near = Mathf.Abs(at.x + 8) < 12; l.lamp = Lamp(o.transform, "light", at, LightType.Spot, 7500, 24, Daylight.Outside, new Color(1, .54f, .20f), near); l.lamp.transform.localRotation = Quaternion.Euler(78, at.z < -5 ? 0 : 180, 0); l.lamp.spotAngle = 152; l.lamp.innerSpotAngle = 90; var h = l.lamp.GetComponent<HDAdditionalLightData>(); l.lamp.shapeRadius = .12f; h.volumetricDimmer = .8f; h.shadowNearPlane = .4f; if (near) { h.SetShadowResolutionOverride(true); h.SetShadowResolution(1024); h.shadowUpdateMode = ShadowUpdateMode.EveryFrame; } l.lamp.enabled = false;
            }
            var warm = new Color(1, .74f, .46f); foreach (var x in new[] { 29.0f, 31.4f }) Lamp(home, "bakery", new Vector3(x, 2.2f, 1.3f), LightType.Point, 620, 6, Daylight.Outside, warm); Lamp(home, "board", new Vector3(-1.55f, 2.35f, -.45f), LightType.Point, 90, 3, Daylight.Outside, warm); foreach (var x in new[] { .4f, 2.6f }) { var l = Lamp(home, "swan neck", new Vector3(x, 4.1f, -.5f), LightType.Spot, 420, 6, Daylight.Outside, warm); l.transform.localRotation = Quaternion.Euler(72, 0, 0); l.spotAngle = 120; l.innerSpotAngle = 50; }
            var solid = Under(t, "Solid"); foreach (var r in JsonUtility.FromJson<Rows>(File.ReadAllText(Art + "BusMesh/street_solid.json")).rows) Solid(solid, r.v[0], r.v[1], r.v[2], r.v[3] > 3.9f ? 24 : r.v[3] /* fronts go up beyond the walkable world */, r.v[4], r.v[5], r.v[6] > .5f ? Layer.Ground : Layer.Prop);
            Places(Under(t, "Places")); Mirror(t); new GameObject("Daylight").AddComponent<Daylight>().transform.SetParent(t, false); return Save(g, "Street");
        }

        static void Places(Transform t)
        {
            Room(t, "street", "street", 0, -46, 46, -.4f, 9, -10, 0); Room(t, "queue", "street", 0, 3.3f, 26, -.3f, 6, -1.35f, 0); Room(t, "corner", "street", .2f, -62, -38, -.4f, 8, -10, 0); Room(t, "bakery", "small", .1f, 27.4f, 33.6f, -.2f, 3.2f, -1.1f, 3.1f);
            // round the gate, by the trailer, along the bus: where people smoke, wait for a call and carry cases
            foreach (var p in new[] { (-1.0f, -1.2f, 60f), (-2.0f, -.9f, 100), (-2.6f, -1.5f, 40), (1.0f, -1.55f, 0), (2.4f, -1.5f, -20), (-4.6f, -1.3f, 90), (-3.2f, -2.9f, -90), (-3.0f, -4.2f, -90), (-9.2f, -1.1f, 180), (-11.5f, -.95f, 160), (-14.2f, -1.0f, 200), (-18.8f, -.9f, 180) }) Stand(t, "street", "stand", p.Item1, p.Item2 < -2.1f ? -.1f : 0, p.Item2, p.Item3);
            Stand(t, "street", "lean", -3.2f, 0, -.28f, 180); Stand(t, "street", "lean", -10.4f, 0, -.28f, 180); Stand(t, "street", "lean", 3.35f, 0, -.28f, 180); Stand(t, "street", "lean", -13.0f, 0, -.28f, 170);
            // two by two along the wall, all looking at the door
            for (int i = 0; i < 60; i++) { int k = i / 2; Stand(t, "queue", "stand", 3.9f + k * .72f + (i % 2) * .12f, 0, i % 2 == 0 ? -.46f : -.98f, -90 + (i * 37 % 50 - 25)); }
            for (int i = 0; i < 20; i++) { bool far = i % 3 == 0; Stand(t, "corner", "stand", -38.8f - i % 7 * .95f, 0, far ? -8.9f + i % 2 * .5f : -1.3f + i % 4 * .28f, i * 77 % 360); }
            Stand(t, "bakery", "stand", 29.6f, .01f, .72f, 0); Stand(t, "bakery", "stand", 30.5f, .01f, .70f, 0); Stand(t, "bakery", "stand", 28.4f, 0, -.75f, 0); Stand(t, "bakery", "stand", 31.5f, .01f, .72f, 0);
        }

        static void Mirror(Transform t)
        {
            var g = new GameObject("street mirror"); g.transform.SetParent(t, false); g.transform.localPosition = new Vector3(-1, 2.2f, -5); g.AddComponent<ReflectionProbe>(); var h = g.GetComponent<HDAdditionalReflectionData>(); if (h == null) h = g.AddComponent<HDAdditionalReflectionData>(); h.mode = ProbeSettings.Mode.Realtime; h.realtimeMode = ProbeSettings.RealtimeMode.OnDemand; h.influenceVolume.shape = InfluenceShape.Box; h.influenceVolume.boxSize = new Vector3(92, 24, 10.2f); h.settingsRaw.proxySettings.useInfluenceVolumeAsProxyVolume = true; g.AddComponent<StreetMirror>().probe = h;
        }
    }
}
