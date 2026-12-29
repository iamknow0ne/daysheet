using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using static DS.Ed.SetKit;

namespace DS.Ed
{
    // Puts the nightliner together. All() rebuilds the bus and the street.
    // Bus axes: x from the nose (-7) to the tail (+7), z towards the pavement, y from the road. Same numbers as Tools/Set/Bus/upper.py and lower.py.
    public static class BusBuild
    {
        const float FL = .36f, CL = 2.14f, FU = 2.22f, CU = 3.90f, W = 1.205f, XB = -3.01f, Pitch = 1.95f, SX = -4.95f, Go = .20f, Rise = (FU - FL) / 8;
        static readonly int[,] Bunks = { { 3, -1, 0 }, { 3, 1, 1 }, { 2, -1, 0 }, { 2, 1, 0 }, { 0, -1, 0 }, { 0, 1, 0 }, { 0, -1, 1 }, { 0, 1, 1 }, { 1, -1, 0 }, { 1, -1, 1 }, { 2, -1, 1 }, { 2, 1, 1 }, { 3, 1, 0 }, { 1, 1, 1 }, { 1, 1, 0 }, { 3, -1, 1 } };
        static readonly float[] Top = { .26f, .995f }, Roof = { .835f, 1.60f };

        public static string All() { Fresh(); return Bus() + "\n" + StreetBuild.Street(); }

        public static string Bus()
        {
            if (made0) Fresh(); made0 = true; var g = new GameObject("Bus"); var t = g.transform; t.position = new Vector3(-16, -.12f, -3.4f); var bl = g.AddComponent<BusLight>(); var ins = Under(t, "Inside"); var shapes = Read("inside.busmesh"); var by = shapes.ToDictionary(s => s.name);
            foreach (var n in new[] { "upper", "lower", "rear" }) Put(by[n], ins, by[n].tag.deck, Daylight.BusWalls);
            bl.bunks = new BusBunk[16]; for (int n = 0; n < 16; n++) bl.bunks[n] = Bunk(t, by, n); bl.inside = new[] { ins.gameObject };
            foreach (var s in shapes.Where(s => !string.IsNullOrEmpty(s.tag.door))) Door(t, s, s.tag.deck, Daylight.BusWalls);
            var ext = Under(t, "Outside"); foreach (var s in Read("outside.busmesh")) if (!string.IsNullOrEmpty(s.tag.door)) Door(ext, s, -1, Daylight.Outside); else Put(s, ext, -1, Daylight.Outside, ShadowCastingMode.On);
            Solids(Under(t, "Solid")); Places(Under(t, "Places")); Lights(t, bl); return Save(g, "Bus");
        }
        static bool made0;

        static BusBunk Bunk(Transform t, Dictionary<string, Shape> by, int n)
        {
            int pair = Bunks[n, 0], side = Bunks[n, 1], level = Bunks[n, 2]; var g = new GameObject("bunk_" + n.ToString("00")); g.transform.SetParent(Under(t, "Bunks"), false); float x0 = XB + pair * Pitch, y = FU + Top[level]; var b = g.AddComponent<BusBunk>(); b.number = n; b.place = pair * 4 + (side > 0 ? 2 : 0) + level; var id = n.ToString("00");
            // shapes are already where they belong in the bus: hang them from a child that undoes the bunk's own place
            g.transform.localPosition = new Vector3(x0 + .975f, y, side * .745f); var h = new GameObject("shapes").transform; h.SetParent(g.transform, false); h.localPosition = -g.transform.localPosition;
            b.slept = Put(by["bed_in_" + id], h, 0, Daylight.BusWalls); b.thrown = Put(by["bed_out_" + id], h, 0, Daylight.BusWalls); b.things = Put(by["things_" + id], h, 0, Daylight.BusWalls); b.thrown.SetActive(false);
            var c = Put(by["curtain_" + id], h, 0, Daylight.BusWalls, ShadowCastingMode.Off, false); var cu = c.AddComponent<BusCurtain>(); cu.bunk = b; cu.cloth = c.GetComponent<MeshFilter>(); cu.shut = by["curtain_" + id].mesh; cu.grip = new Vector3(x0 + .35f, y + .30f, side * .31f); b.curtain = cu; c.layer = Layer.Use; var sp = c.AddComponent<SphereCollider>(); sp.isTrigger = true; sp.center = cu.grip; sp.radius = .16f;
            // head on the pillow, feet towards the front of the bus
            b.spot = Stand(g.transform, "bus_bunks", "lie", .66f, 0, level == 1 ? -side * .11f : 0, -90);      // up there the pillow is nearer the edge, within reach of the alley
            b.lamp = Lamp(g.transform, "reading lamp", new Vector3(.86f, .34f, side * .12f), LightType.Point, 26, 1.6f, Daylight.BusBodies, new Color(1, .80f, .56f)); b.lamp.enabled = false;
            b.gap = Lamp(g.transform, "through the curtain", new Vector3(-.2f, .3f, -side * .42f), LightType.Point, 6, 1.5f, Daylight.BusBodies, new Color(.85f, .92f, 1)); b.gap.enabled = false; return b;
        }

        static void Door(Transform t, Shape s, int deck, uint layer)
        {
            var g = Put(s, t, deck, layer, deck < 0 ? ShadowCastingMode.On : ShadowCastingMode.Off, false); g.layer = Layer.Use; var d = g.AddComponent<BusDoor>(); d.kind = s.tag.door; var b = s.mesh.bounds; d.grip = b.center; if (g.name.StartsWith("deck_")) { d.travel = new Vector3(0, 0, -.52f); }
            switch (g.name)
            {
                case "deck_door_front": case "deck_door_back": d.travel = new Vector3(0, 0, .52f); d.en = "bunk door"; d.fr = "la porte des couchettes"; break;      // built open; travel shuts it
                case "wc_door": d.travel = new Vector3(.60f, 0, 0); d.en = "toilet"; d.fr = "les toilettes"; break;
                case "door_front": d.travel = new Vector3(-.92f, 0, .13f); d.en = "front door"; d.fr = "la porte avant"; d.start = 1; break;
                case "door_mid": d.travel = new Vector3(.95f, 0, .13f); d.en = "middle door"; d.fr = "la porte du milieu"; d.start = 1; break;
                default: d.hinge = new Vector3(11.99f, .53f, 0); d.en = "trailer"; d.fr = "la remorque"; d.locked = false; break;
            }
            d.shutAtOne = d.kind == "slide"; var c = g.AddComponent<BoxCollider>(); c.isTrigger = true; c.center = b.center; c.size = new Vector3(Mathf.Max(b.size.x, .1f), .5f, Mathf.Max(b.size.z, .1f));
        }

        static void Solids(Transform t)
        {
            int G = Layer.Ground; void F(float x0, float x1, float y0, float y1, float z0, float z1) => Solid(t, x0, x1, y0, y1, z0, z1, G); void P(float x0, float x1, float y0, float y1, float z0, float z1) => Solid(t, x0, x1, y0, y1, z0, z1);
            // floors, stairs, the step over the kerb
            F(-6.6f, 1.95f, .22f, FL, -W, W); F(-6.75f, -5.10f, CL, FU, -W, W); F(-5.10f, -3.55f, CL, FU, -W, -.93f); F(-5.10f, -3.55f, CL, FU, -.22f, W);      // the hole and the steps are 7 cm wider on each side than they look, so that a body fits through
             F(-3.55f, 6.9f, CL, FU, -W, W); for (int i = 1; i < 8; i++) F(SX + (i - 1) * Go, SX + i * Go + (i == 7 ? .01f : 0), FL - .02f, FL + i * Rise, -.93f, -.22f);
            foreach (var (a, b) in new[] { (-6.45f, -5.55f), (.42f, 1.30f) }) { F(a, b, .14f, .22f, 1.20f, 1.45f); F(a, b, .22f, FL, 1.20f, 1.24f); }
            // shell, right side with its two doors
            P(-7, -6.47f, .3f, CL, W, 1.275f); P(-5.53f, .40f, .3f, CL, W, 1.275f); P(1.32f, 6.95f, .3f, CL, W, 1.275f); P(-7, 6.95f, .3f, CL, -1.275f, -W); P(-7, 6.95f, CL, 3.98f, W, 1.275f); P(-7, 6.95f, CL, 3.98f, -1.275f, -W); P(-7.0f, -6.72f, .3f, 3.98f, -1.2f, 1.2f); P(6.88f, 6.97f, .3f, 3.98f, -1.2f, 1.2f); P(-6.7f, 6.9f, CU, 3.98f, -W, W); P(1.92f, 6.9f, .3f, CL, -W, W);
            P(-7, 6.97f, 3.98f, 24, -1.27f, 1.27f); P(7.96f, 11.98f, 2.66f, 24, -1.05f, 1.05f);      // nobody walks on the roofs: solid up to beyond the walkable world
            // cab
            P(-6.72f, -6.42f, FL, 1.12f, -1.2f, 1.2f); P(-6.36f, -5.52f, FL, 1.5f, -1.0f, -.30f); P(-5.49f, -5.46f, FL, 1.42f, -1.2f, -.31f);
            // stairs: outer box, side panel, rail above
            P(-4.97f, -3.52f, FL, CL, -W, -.93f); P(-4.75f, -3.52f, FL, CL, -.22f, -.20f); P(-3.55f, -3.52f, FL, CL, -W, -.20f); P(-5.13f, -3.80f, FU, 3.15f, -.27f, -.26f); P(-5.13f, -5.11f, FU, 3.15f, -W, -.26f); P(-5.05f, -3.56f, FU, 2.65f, -W, -.93f); P(-4.88f, -3.32f, FU, 2.85f, .80f, W);
            // downstairs
            P(-5.12f, -3.60f, FL, 1.16f, .79f, W); P(-3.64f, -3.60f, FL, CL, .79f, W); foreach (var s in new[] { -1f, 1f }) { float a = Mathf.Min(s * .345f, s * W), b = Mathf.Max(s * .345f, s * W); P(-3.45f, -2.95f, FL, .80f, a, b); P(-3.45f, -3.32f, FL, 1.24f, a, b); P(-2.01f, -1.51f, FL, .80f, a, b); P(-1.64f, -1.51f, FL, 1.24f, a, b); float c = Mathf.Min(s * .42f, s * W), d = Mathf.Max(s * .42f, s * W); P(-2.79f, -2.17f, 1.04f, 1.10f, c, d); }
            P(-1.45f, .24f, FL, 1.27f, -W, -.59f); P(-1.45f, .30f, FL, 1.27f, .65f, W); P(-1.45f, .24f, 1.68f, CL, -W, -.86f); P(.22f, .50f, FL, 1.0f, .86f, W);
            P(.265f, .295f, FL, CL, -W, -.30f); P(1.345f, 1.375f, FL, CL, -W, -.30f); P(.28f, .40f, FL, CL, -.315f, -.285f); P(1.075f, 1.36f, FL, CL, -.315f, -.285f); P(.72f, 1.12f, FL, .80f, -W, -.62f); P(.295f, .63f, FL, 1.22f, -W, -.90f); P(1.38f, 1.92f, FL, CL, -W, -.63f); P(1.90f, 1.95f, FL, CL, -W, W); P(1.34f, 1.90f, FL, .82f, .86f, W);
            // upstairs: end walls, bunks, nook, back lounge
            foreach (var x in new[] { XB - .02f, 4.81f }) foreach (var s in new[] { -1f, 1f }) P(x - .02f, x + .02f, FU, CU, Mathf.Min(s * .315f, s * W), Mathf.Max(s * .315f, s * W));
            for (int i = 0; i < 4; i++) foreach (var s in new[] { -1f, 1f }) { float x0 = XB + i * Pitch, x1 = x0 + Pitch, a = Mathf.Min(s * .41f, s * W), b = Mathf.Max(s * .41f, s * W); P(x0, x1, FU, FU + .20f, a, b); P(x0, x1, FU, FU + .31f, Mathf.Min(s * .39f, s * .41f), Mathf.Max(s * .39f, s * .41f)); P(x0, x1, FU + .835f, FU + .94f, a, b); P(x0, x1, FU + .835f, FU + 1.045f, Mathf.Min(s * .39f, s * .41f), Mathf.Max(s * .39f, s * .41f)); P(x0 - .015f, x0 + .015f, FU, CU, a, b); }
            foreach (var s in new[] { -1f, 1f }) { P(-5.88f, -5.32f, FU, FU + .42f, Mathf.Min(s * .39f, s * W), Mathf.Max(s * .39f, s * W)); P(-5.46f, -5.32f, FU, FU + .88f, Mathf.Min(s * .39f, s * W), Mathf.Max(s * .39f, s * W)); P(5.32f, 6.88f, FU, FU + .42f, Mathf.Min(s * .66f, s * W), Mathf.Max(s * .66f, s * W)); P(4.83f, 5.13f, FU, FU + .93f, Mathf.Min(s * .34f, s * W), Mathf.Max(s * .34f, s * W)); }
            P(6.32f, 6.88f, FU, FU + .42f, -W, W); P(5.87f, 5.99f, FU, FU + .39f, -.06f, .06f); P(-6.75f, -6.52f, FU, FU + .45f, -W, W);
            // trailer
            P(7.96f, 11.98f, .5f, 2.66f, -1.05f, 1.05f); P(7.0f, 7.96f, .3f, .62f, -.5f, .5f); F(8, 11.96f, .3f, .54f, -1, 1);
        }

        static void Places(Transform t)
        {
            Room(t, "bus_bunks", "bunk", .9f, XB, 4.80f, FU - .1f, CU, -W, W); Room(t, "bus_bunks", "bunk", .7f, -6.8f, XB, FU - .02f, CU, -W, W); Room(t, "bus_rear", "small", .4f, 4.80f, 6.95f, FU - .1f, CU, -W, W); Room(t, "bus_front", "small", .2f, -5.45f, -1.48f, FL - .1f, CL, -W, W); Room(t, "bus_front", "small", .2f, .28f, 1.95f, FL - .1f, CL, -.30f, W); Room(t, "bus_galley", "small", .2f, -1.48f, .28f, FL - .1f, CL, -W, W); Room(t, "bus_wc", "small", .8f, .29f, 1.35f, FL - .1f, CL, -W, -.30f); Room(t, "bus_cab", "small", .4f, -7, -5.45f, FL - .1f, CL, -W, W);
            foreach (var z in new[] { -.95f, -.52f, .52f, .95f }) Stand(t, "bus_bunks", "sit", -5.60f, FU, z, -90);
            Stand(t, "bus_rear", "sit", 6.58f, FU, -.45f, -90); Stand(t, "bus_rear", "sit", 6.58f, FU, .45f, -90); Stand(t, "bus_rear", "sit", 6.58f, FU, 0, -90); foreach (var x in new[] { 5.60f, 6.08f }) { Stand(t, "bus_rear", "sit", x, FU, -.92f, 0); Stand(t, "bus_rear", "sit", x, FU, .92f, 180); }
            foreach (var z in new[] { -.99f, -.58f, .58f, .99f }) { Stand(t, "bus_front", "sit", -3.18f, FL, z, 90); Stand(t, "bus_front", "sit", -1.78f, FL, z, -90); }
            Stand(t, "bus_front", "stand", 1.64f, FL, .12f, -90); Stand(t, "bus_front", "stand", -4.45f, FL, .58f, 180);      // never in front of a door
            Stand(t, "bus_galley", "stand", -1.05f, FL, -.36f, 180); Stand(t, "bus_galley", "stand", -.45f, FL, -.36f, 180); Stand(t, "bus_galley", "stand", -.55f, FL, .43f, 0);
            Stand(t, "bus_wc", "stand", .74f, FL, -.52f, 180); Stand(t, "bus_cab", "drive", -5.90f, FL, -.62f, -90);
        }

        static void Lights(Transform t, BusLight b)
        {
            var home = Under(t, "Lights"); var white = Color.white; UnityEngine.Light D(string n, float x, float y, float z, float r) => Lamp(home, n, new Vector3(x, y, z), LightType.Point, 1, r, Daylight.BusBodies, white);
            b.daylight = new[] { D("day hatch", .89f, 3.72f, 0, 4), D("day nook", -6.2f, 3.2f, 0, 3.6f), D("day alley front", -2.4f, 3.5f, 0, 2.5f), D("day lounge left", -2.4f, 1.5f, -.95f, 3), D("day lounge right", -2.4f, 1.5f, .95f, 3), D("day cab", -6.2f, 1.7f, 0, 3.2f), D("day door", .9f, 1.5f, .9f, 2.8f), D("day rear", 5.8f, 3.2f, 0, 2.6f) }; b.daylightDeck = new int[8]; b.daylightLumen = new[] { .16f, .9f, .05f, .22f, .22f, .9f, .35f, .015f };
            b.lampLight = new[] { D("lamp lounge", -2.5f, 2.0f, 0, 3.4f), D("lamp galley", -.5f, 2.0f, -.1f, 3), D("lamp door", 1.2f, 2.0f, .3f, 2.6f), D("lamp cab", -4.8f, 2.0f, .35f, 3), D("lamp rear a", 5.6f, 3.75f, -.6f, 2.8f), D("lamp rear b", 6.1f, 3.75f, .6f, 2.8f), D("lamp alley", -1.5f, 3.75f, 0, 4), D("lamp alley back", 2.8f, 3.75f, 0, 4) }; b.lampDeck = new[] { 1, 1, 1, 1, 2, 2, 0, 0 }; b.lampLumen = new[] { 260f, 220, 120, 120, 90, 90, 60, 60 };
            b.mirrors = new[] { Mirror(home, new Vector3(.9f, 3.1f, 0), new Vector3(7.9f, 1.75f, 2.46f)), Mirror(home, new Vector3(-4.9f, 3.1f, .2f), new Vector3(3.7f, 1.75f, 2.46f)), Mirror(home, new Vector3(5.85f, 3.2f, 0), new Vector3(2.1f, 1.75f, 2.46f)), Mirror(home, new Vector3(-2.4f, 1.35f, 0), new Vector3(8.8f, 1.85f, 2.46f)) };
        }
        static HDAdditionalReflectionData Mirror(Transform t, Vector3 at, Vector3 size)
        {
            var g = new GameObject("mirror"); g.transform.SetParent(t, false); g.transform.localPosition = at; var p = g.AddComponent<ReflectionProbe>(); p.size = size; var h = g.GetComponent<HDAdditionalReflectionData>(); if (h == null) h = g.AddComponent<HDAdditionalReflectionData>(); h.mode = ProbeSettings.Mode.Realtime; h.realtimeMode = ProbeSettings.RealtimeMode.OnDemand; h.influenceVolume.shape = InfluenceShape.Box; h.influenceVolume.boxSize = size; h.influenceVolume.boxBlendDistancePositive = h.influenceVolume.boxBlendDistanceNegative = Vector3.one * .05f; h.settingsRaw.cameraSettings.volumes.layerMask = 1; h.settingsRaw.cubeResolution.useOverride = true; h.settingsRaw.cubeResolution.@override = CubeReflectionResolution.CubeReflectionResolution256; return h;
        }
    }
}
