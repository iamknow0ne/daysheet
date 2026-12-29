using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#endif

namespace DS.Cast
{
    // Loads the sheets once and dresses each person in their own copies of the few materials there are.
    public static class Wardrobe
    {
        static Dictionary<string, Material> mats; static Dictionary<string, Texture2D> tex; static Volume profile; static Mesh ball; static readonly Dictionary<string, Material> irises = new Dictionary<string, Material>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { mats = null; tex = null; profile = null; irises.Clear(); }

        public static void Ready()
        {
            if (mats != null && mats.Values.All(m => m)) { Profile(); return; } var s = Res.Load<CastSheets>("Cast/small"); mats = s.mats.Where(m => m).ToDictionary(m => m.name); tex = s.tex.Where(t => t).ToDictionary(t => t.name); irises.Clear(); Profile();
        }
        // light only bleeds through skin where a volume names the profile
        static void Profile()
        {
#if DS_HDRP
            if (profile) return; var old = GameObject.Find("cast skin profile"); if (old) { profile = old.GetComponent<Volume>(); return; } var s = Res.Load<CastSheets>("Cast/small"); var g = new GameObject("cast skin profile") { hideFlags = HideFlags.HideAndDontSave }; profile = g.AddComponent<Volume>(); profile.isGlobal = true; profile.priority = 50;
            profile.profile = ScriptableObject.CreateInstance<VolumeProfile>(); var l = profile.profile.Add<DiffusionProfileList>(true); l.diffusionProfiles.Override(s.other.OfType<DiffusionProfileSettings>().ToArray());
#endif
        }
        public static Texture2D Tex(string n) => tex.TryGetValue(n, out var t) ? t : null;
        public static Material Mat(string n) { Ready(); return mats[n]; }

        static Vector4 V(Color c, float a) => new Vector4(c.r, c.g, c.b, a);
        public static Material For(string mat, Look l)
        {
            Ready(); var hair = Closet.HairColour(l.hairColour); var beard = l.hairColour == "pink" || l.hairColour == "blue" || l.hairColour == "green" ? Closet.HairColour("brown") : hair; Material m; var r = new System.Random(l.seed + mat.Length * 13);
            switch (mat)
            {
                case "skin":
                    m = Object.Instantiate(mats["Skin"]); var tone = Closet.Skin(l); m.SetVector("_Tone", tone); m.SetVector("_Sheet", Closet.Sheet(l)); bool shaved = l.hair == "bald"; float scalp = shaved ? .34f : l.hair == "scarf" ? .3f : l.hair == "buzz" || l.hair == "fade" ? .92f : .72f;
                    m.SetVector("_Hair", V(Dark(hair), l.woman ? scalp * .8f : scalp)); float b = l.woman ? 0 : l.beard == "stubble" ? .80f : l.beard == "none" ? (l.age < 24 ? .10f : .24f) : l.beard == "short" || l.beard == "full" ? .75f : .30f; m.SetVector("_Beard", V(Dark(beard), b));
                    m.SetVector("_Life", new Vector4(.35f, 0, (l.hair == "grey_short" ? .012f : 0) + (shaved ? .035f : 0), (l.extra ?? "").Contains("tattoo") ? 1 : 0)); m.SetVector("_Sweat", new Vector4(.05f, l.woman ? .55f : .15f, l.seed % 97, Mathf.Clamp01((l.age - 28) / 32f))); return m;
                case "hair": case "beard": case "brow":
                    m = Object.Instantiate(mats["Hair"]); var c = mat == "hair" ? hair : beard; if (mat == "brow") { c = Color.Lerp(c, Closet.HairColour("brown"), l.hairColour == "blond" ? .45f : .2f); c.a *= .4f; c *= .75f; } var tip = c * (l.hairColour == "blond" ? 1.35f : l.hairColour == "pink" ? 1.2f : 1.5f); if (l.hairColour == "pink" && mat == "hair") c = Color.Lerp(c, Closet.HairColour("brown"), .75f);
                    float grey = Mathf.Clamp01((l.age - 36) / 40f) * .5f; m.SetVector("_Hue", V(c, l.hairColour == "grey" ? .5f : l.hairColour == "white" ? .9f : mat == "beard" ? grey * 1.6f : grey)); m.SetVector("_Tip", V(tip, l.hairColour == "pink" ? .02f : .35f)); m.SetVector("_Style", new Vector4(l.hair == "locs" && mat == "hair" ? .30f : l.hair == "curly" && mat == "hair" ? .40f : mat == "hair" ? .52f : .40f, mat == "hair" ? 1.15f : 1, mat == "hair" ? .02f : .06f, mat == "hair" ? .25f : 0)); if (mat == "hair") m.SetTexture("_Cards", tex["hair2"]); return m;
                case "lash": m = Object.Instantiate(mats["Lash"]); m.SetVector("_Hue", V(Color.Lerp(Color.black, hair, l.hairColour == "ginger" || l.hairColour == "blond" ? .25f : .1f), 0)); return m;
                case "top": m = Cloth(l.top, "black", l, .88f); if ((l.top ?? "").EndsWith("band")) { var pr = Tex("print_" + Mathf.Abs(l.seed) % 4); if (pr) { m.SetTexture("_Print", pr); m.SetVector("_Wear", new Vector4(.5f, .25f, 0, 1)); } } return m;
                case "under": return Cloth("tee_" + (l.seed % 4 == 0 ? "white" : "black"), "black", l, .9f); case "legs": return Cloth(l.legs, "black", l, .84f); case "apron": return Cloth("x_" + (l.seed % 2 == 0 ? "blue" : "white"), "blue", l, .85f);
                case "beanie": return Cloth(l.seed % 3 == 0 ? "x_red" : "x_grey", "grey", l, .95f); case "cap": return Cloth("x_black", "black", l, .9f); case "gloves": return Cloth("x_black", "black", l, .7f);
                case "scarf": m = Cloth("x_red", "red", l, .85f); m.SetVector("_ColA", new Vector4(.19f, .055f, .02f, .85f)); return m;
                case "shoes_skate": return Solid(new Color(.022f, .022f, .024f, .22f), new Color(.50f, .48f, .44f, .30f), new Color(.42f, .41f, .38f, .2f)); case "shoes_boots": return Solid(new Color(.020f, .017f, .015f, .48f), new Color(.012f, .012f, .012f, .3f), new Color(.02f, .02f, .02f, .3f)); case "shoes_shoes": return Solid(new Color(.020f, .016f, .013f, .55f), new Color(.012f, .012f, .012f, .3f), new Color(.02f, .02f, .02f, .3f));
                case "laminate": m = Solid(new Color(.018f, .018f, .02f, .25f), new[] { new Color(.62f, .10f, .05f, .82f), new Color(.10f, .28f, .42f, .82f), new Color(.55f, .42f, .06f, .82f) }[Mathf.Abs(l.seed) % 3], new Color(.35f, .35f, .36f, 1.6f)); return m;
                case "keys": return Solid(Color.black, Color.black, new Color(.42f, .41f, .38f, 1.62f)); case "earpiece": return Solid(Color.black, new Color(.42f, .38f, .33f, .7f), Color.black); case "glasses": return Solid(new Color(.015f, .013f, .012f, .78f), new Color(.02f, .02f, .02f, .8f), new Color(.02f, .02f, .02f, .8f)); case "radio": case "torch": case "camera": return Solid(new Color(.016f, .016f, .018f, .38f), new Color(.018f, .018f, .019f, .42f), new Color(.03f, .03f, .035f, .92f));
                default: return mats.TryGetValue(mat, out m) ? m : mats["Solid"];
            }
        }
        static Color Dark(Color c) => c * .62f;
        static Material Cloth(string what, string other, Look l, float rough)
        {
            var m = Object.Instantiate(mats["Cloth"]); int i = what?.IndexOf('_') ?? -1; var c = Closet.Cloth(i > 0 ? what.Substring(i + 1) : other, l.seed + (what?.Length ?? 0)); m.SetVector("_ColA", V(c, rough)); m.SetVector("_ColB", V(c * .8f, rough)); m.SetVector("_ColC", V(c * .7f, rough)); m.SetVector("_ColD", V(c * 1.3f, rough)); m.SetVector("_Wear", new Vector4(.35f + .3f * Mathf.Abs(Mathf.Sin(l.seed)), .22f, 0, 0)); return m;
        }
        static Material Solid(Color a, Color b, Color c) { var m = Object.Instantiate(mats["Solid"]); m.SetVector("_ColA", a); m.SetVector("_ColB", b); m.SetVector("_ColC", c); m.SetVector("_ColD", c); m.SetVector("_Wear", new Vector4(0, .5f, 0, 0)); return m; }

        // ---------- eyes ----------
        public static Material Eye(Look l)
        {
            Ready(); string k = Closet.Iris(l); if (irises.TryGetValue(k, out var m) && m) return m; m = Object.Instantiate(mats["Eye"]); m.name = "eye " + k; m.SetTexture("_Iris", tex["iris_" + k]); return irises[k] = m;
        }
        // HDRP's eye shader wants the flat of the iris at z = 0, a ball one unit wide behind it, and a cornea that swells in front
        public static Mesh Ball()
        {
            if (ball) return ball; const int N = 40, M = 30; const float R = .5f, I = .22f, Z = -.449f, RC = .325f; var v = new List<Vector3>(); var n = new List<Vector3>(); var t = new List<int>(); var u = new List<Vector2>(); float zc = -Mathf.Sqrt(RC * RC - I * I);
            for (int i = 0; i <= M; i++) for (int k = 0; k <= N; k++)
            {
                float a = k * Mathf.PI * 2 / N, q = i / (float)M, r, z; Vector3 nn; float c = Mathf.Cos(a), s = Mathf.Sin(a); if (i <= 12) { r = I * 1.06f * i / 12f; float s2 = Mathf.Sqrt(Mathf.Max(0, RC * RC - r * r)); z = zc + s2; nn = new Vector3(r * c, r * s, s2).normalized; } else { float th = Mathf.Lerp(Mathf.Asin(I * 1.10f / R), Mathf.PI * .80f, (i - 13) / (float)(M - 13)); r = R * Mathf.Sin(th); z = Z + R * Mathf.Cos(th); nn = new Vector3(r * c, r * s, z - Z).normalized; }
                float bl = Mathf.Clamp01(1 - Mathf.Abs(r - I * 1.07f) / .03f) * .5f; if (i > 8 && i < 16) nn = Vector3.Slerp(nn, new Vector3(r * c, r * s, z - Z).normalized, bl); v.Add(new Vector3(r * c, r * s, z)); n.Add(nn); u.Add(new Vector2(r * c + .5f, r * s + .5f));
            }
            for (int i = 0; i < M; i++) for (int k = 0; k < N; k++) { int a = i * (N + 1) + k, b = a + 1, c = a + N + 1, d = c + 1; t.AddRange(new[] { a, c, b, b, c, d }); }
            ball = new Mesh { name = "eyeball", hideFlags = HideFlags.DontSave }; ball.SetVertices(v); ball.SetNormals(n); ball.SetUVs(0, u); ball.SetUVs(1, v); ball.SetUVs(2, n); ball.SetTriangles(t, 0); ball.RecalculateTangents(); ball.RecalculateBounds(); return ball;
        }
        public const float BallSize = 1 / .5f, BallMiddle = -.449f;
    }
}
