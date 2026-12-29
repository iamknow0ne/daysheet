using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // What the words in a Look mean: which pieces, which colours.
    public static class Closet
    {
        public static readonly string[] Skins = { "light", "olive", "tan", "brown", "dark", "asian" };
        public static readonly string[] Hairs = { "bald", "buzz", "fade", "short", "grey_short", "messy", "curly", "long", "bob", "undercut", "ponytail", "bun", "braid", "locs", "scarf" };
        public static readonly string[] Colours = { "black", "brown", "blond", "red", "ginger", "grey", "pink", "blue", "green", "white" };
        public static readonly string[] Beards = { "none", "stubble", "short", "full", "goatee", "moustache" };

        public static string Hair(Look l)
        {
            bool alt = (l.seed & 1) == 1;
            switch (l.hair) { case null: case "bald": case "": case "scarf": case "buzz": return null;      /* a buzz cut is only a shadow on the skin */ case "short": return l.woman ? "h_short_f" : "h_short"; case "curly": return l.woman ? "h_curls" : "h_curly"; case "long": return l.woman ? "h_long" : "h_long_m"; case "bob": return l.hairColour == "red" || alt ? "h_bob2" : "h_bob"; default: return "h_" + l.hair; }
        }
        public static string Beard(Look l) { switch (l.beard) { case "short": case "full": case "goatee": case "moustache": return "b_" + l.beard; default: return null; } }

        // the pieces that make an outfit, each with the material it is cut from
        public static List<(Part, string)> For(Look l)
        {
            var r = new List<(Part, string)>(); void Add(string part, string mat) { var p = Maker.Find(part); if (p != null) r.Add((p, mat)); } string t = l.top ?? "tee_black", b = l.legs ?? "jeans_black", x = l.extra ?? ""; string T = t.Split('_')[0], B = b.Split('_')[0]; bool w = l.woman;
            Add(T == "longsleeve" ? "longsleeve" : T == "tank" ? w ? "tank_f" : "tank" : T == "polo" ? "polo" : T == "shirt" ? "shirt" : T == "sweater" ? "sweater" : T == "hoodie" ? "hoodie" : T == "jacket" ? "shirt" : w && (l.seed & 1) == 0 ? "tee_f" : "tee", "top"); if (T == "hoodie") Add(w ? "tee_f" : "tee", "under"); if (T == "apron" || x.Contains("apron")) Add("apron", "apron");
            Add(B == "cargo" ? "cargo" : B == "shorts" ? "shorts" : B == "leggings" ? "leggings" : B == "trousers" ? "trousers" : B == "skirt" ? "leggings" : w ? "jeans_f" : l.seed % 3 == 0 ? "jeans2" : "jeans", "legs");
            string s = l.shoes; if (string.IsNullOrEmpty(s) || s == "skate") s = B == "trousers" ? "shoes" : l.age > 40 || l.seed % 5 == 0 ? "boots" : "skate"; Add(s, "shoes_" + s);
            foreach (var e in x.Split(' ')) switch (e) { case "beanie": case "cap": case "gloves": Add(e, e); break; case "glasses": case "laminate": case "radio": case "torch": case "keys": case "earpiece": case "camera": Add(e, e); break; } if (l.hair == "scarf") Add("scarf", "scarf"); return r;
        }
        public static bool Hat(Look l) => (l.extra ?? "").Contains("beanie") || (l.extra ?? "").Contains("cap");

        // cloth colours by the word after the underscore; nothing on tour is ever really new or really black
        public static Color Cloth(string word, int seed)
        {
            float v = .85f + .3f * Mathf.Abs(Mathf.Sin(seed * 1.7f)); Color c; switch (word) { case "white": c = C(.56f, .55f, .52f); v = 1; break; case "grey": c = C(.17f, .17f, .175f); break; case "navy": c = C(.018f, .026f, .055f); break; case "blue": c = C(.040f, .052f, .078f); break; case "denim": c = C(.034f, .043f, .064f); break; case "olive": c = C(.060f, .062f, .034f); break; case "band": c = C(.019f, .019f, .020f); break; case "security": c = C(.014f, .014f, .016f); break; case "brown": c = C(.075f, .045f, .025f); break; case "red": c = C(.16f, .02f, .02f); break; default: c = C(.021f, .021f, .0225f); break; }
            c *= v; c.a = 1; return c;
        }

        static Color C(float r, float g, float b, float a = 1) => new Color(r, g, b, a);
        public static Color HairColour(string c)
        {
            switch (c) { case "black": return C(.010f, .0085f, .0075f); case "blond": return C(.235f, .150f, .072f); case "red": return C(.098f, .032f, .014f); case "ginger": return C(.185f, .072f, .026f); case "grey": return C(.17f, .165f, .155f, .5f); case "white": return C(.42f, .41f, .39f, .9f); case "pink": return C(.42f, .065f, .17f); case "blue": return C(.02f, .09f, .28f); case "green": return C(.03f, .17f, .09f); default: return C(.042f, .022f, .011f); }
        }
        // linear skin tones; the person's seed moves them a little
        public static Color Skin(Look l)
        {
            Color c; float red = .40f; switch (l.skin) { case "olive": c = C(.47f, .278f, .178f); red = .30f; break; case "tan": c = C(.40f, .222f, .134f); red = .28f; break; case "brown": c = C(.245f, .122f, .066f); red = .2f; break; case "dark": c = C(.088f, .042f, .025f); red = .15f; break; case "asian": c = C(.55f, .342f, .222f); red = .3f; break; default: c = C(.585f, .355f, .255f); break; }
            var r = new System.Random(l.seed * 31 + 5); float v = (float)r.NextDouble() - .5f, w = (float)r.NextDouble() - .5f; c *= 1 + v * .16f; c.g *= 1 + w * .05f; c.b *= 1 + w * .10f; if (l.woman) { c *= 1.05f; red *= .8f; } if (l.hairColour == "ginger" || l.hairColour == "red") { red += .18f; c.g *= 1.03f; } c.a = Mathf.Clamp01(red + v * .2f); return c;
        }
        // which photographs the skin is made of: young or middle-aged, and the older one it grows into
        public static Vector4 Sheet(Look l)
        {
            bool dark = l.skin == "dark" || l.skin == "brown"; int a, b; float t; if (dark && !l.woman) { a = b = 6; t = 0; } else if (dark) { a = b = 7; t = 0; } else { int o = l.woman ? 3 : 0; if (l.skin == "asian" || l.skin == "olive" && (l.seed & 2) == 0) { a = l.woman ? 9 : 8; b = o + 1; t = Mathf.Clamp01((l.age - 28) / 25f); } else if (l.age < 40) { a = o; b = o + 1; t = Mathf.Clamp01((l.age - 18) / 22f); } else { a = o + 1; b = o + 2; t = Mathf.Clamp01((l.age - 40) / 28f); } }
            bool fair = l.hairColour == "ginger" || l.hairColour == "red"; return new Vector4(a, b, t, fair ? .55f : l.skin == "light" && l.seed % 3 == 0 ? .15f : 0);
        }
        public static string Iris(Look l) { if (l.skin == "dark" || l.skin == "brown") return "dark"; if (l.skin != "light") return l.seed % 4 == 0 ? "hazel" : "brown"; return new[] { "blue", "brown", "green", "grey", "hazel", "blue", "brown" }[Mathf.Abs(l.seed) % 7]; }
    }
}
