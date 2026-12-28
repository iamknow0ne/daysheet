using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Materials from the table in Tools/Venue/mats.py. A name "L.circuit.kelvin" is the glass of a lamp on that circuit.
    public static class VenueMats
    {
        [Serializable] class Row { public string name, tex, alpha; public float[] size, tint, smooth, emit; public float metal, opacity; public bool emit_tex, dbl, k4; }
        [Serializable] class Table { public Row[] mats; }
        public const string Art = "Assets/DS/Art/Venue"; static readonly Dictionary<string, Material> made = new Dictionary<string, Material>(); static Dictionary<string, Row> rows;

        public static void Begin() { made.Clear(); rows = new Dictionary<string, Row>(); foreach (var r in JsonUtility.FromJson<Table>(File.ReadAllText(Art + "/Mesh/mats.json")).mats) rows[r.name] = r; Directory.CreateDirectory(Art + "/Mat"); }

        public static Material Get(string name)
        {
            if (made.TryGetValue(name, out var m)) return m;
            string f = Art + "/Mat/" + name.Replace('.', '_') + ".mat"; m = AssetDatabase.LoadAssetAtPath<Material>(f); bool fresh = m == null; if (fresh) m = new Material(Shader.Find("HDRP/Lit"));
            if (name.StartsWith("L.")) Lamp(m, name.Split('.')); else if (rows.TryGetValue(name, out var r)) Set(m, r); else Debug.LogWarning("no material " + name);
            m.enableInstancing = true; HDMaterial.ValidateMaterial(m); if (fresh) AssetDatabase.CreateAsset(m, f); else EditorUtility.SetDirty(m); return made[name] = m;
        }

        static Texture2D Tex(string t, string end) { foreach (var d in new[] { "/Tex/", "/Prop/", "/Cards/", "/Tex/4k/" }) foreach (var e in new[] { ".jpg", ".png" }) { var x = AssetDatabase.LoadAssetAtPath<Texture2D>(Art + d + t + end + e); if (x != null) return x; } return null; }

        static void Set(Material m, Row r)
        {
            var scale = new Vector2(1 / r.size[0], 1 / r.size[1]); m.SetColor("_BaseColor", new Color(r.tint[0], r.tint[1], r.tint[2], r.alpha == "glass" ? r.opacity : 1)); m.SetFloat("_Metallic", r.metal); m.SetFloat("_Smoothness", r.smooth[0]);
            if (r.tex != "")
            {
                var d = Tex(r.tex, "_d"); var n = Tex(r.tex, "_n"); var k = Tex(r.tex, "_m"); m.SetTexture("_BaseColorMap", d); m.SetTextureScale("_BaseColorMap", scale); m.SetTexture("_NormalMap", n); m.SetTexture("_MaskMap", k); m.SetFloat("_NormalScale", 1);
                if (k != null) { m.SetFloat("_SmoothnessRemapMin", r.smooth[0]); m.SetFloat("_SmoothnessRemapMax", r.smooth[1]); m.SetFloat("_MetallicRemapMin", 0); m.SetFloat("_MetallicRemapMax", 1); m.SetFloat("_AORemapMin", 0); m.SetFloat("_AORemapMax", 1); }
            }
            if (r.alpha == "clip") { m.SetFloat("_AlphaCutoffEnable", 1); m.SetFloat("_AlphaCutoff", .42f); if (r.name.StartsWith("ph_")) Both(m); }
            if (r.alpha == "glass" || r.alpha == "fade") { m.SetFloat("_SurfaceType", 1); m.SetFloat("_BlendMode", 0); m.SetFloat("_EnableBlendModePreserveSpecularLighting", r.alpha == "glass" ? 1 : 0); m.SetFloat("_TransparentZWrite", 0); m.SetFloat("_EnableFogOnTransparent", 1); m.SetFloat("_TransparentCullMode", 2); }
            if (r.dbl) Both(m);
            if (r.emit != null && r.emit.Length == 3) { if (r.emit_tex) m.SetTexture("_EmissiveColorMap", Tex(r.tex, "_d")); Shine(m, new Color(r.emit[0], r.emit[1], r.emit[2]) * (r.emit_tex ? 45 : 900)); }
        }
        static void Both(Material m) { m.SetFloat("_DoubleSidedEnable", 1); m.SetFloat("_DoubleSidedNormalMode", 1); m.doubleSidedGI = true; }
        static void Shine(Material m, Color nits) { m.SetFloat("_UseEmissiveIntensity", 0); m.SetColor("_EmissiveColor", nits); m.SetColor("_EmissiveColorLDR", Color.white); m.SetFloat("_AlbedoAffectEmissive", 0); m.globalIlluminationFlags = MaterialGlobalIlluminationFlags.None; }

        static readonly Color[] Leds = { new Color(.1f, 1, .2f), new Color(1, .1f, .05f), new Color(1, .55f, .05f), new Color(.1f, .35f, 1) };
        public static Color Nits(string circuit, int k)
        {
            if (k < 1000) return Leds[(k - 1) % 4].linear * 70; var c = Mathf.CorrelatedColorTemperatureToRGB(k);
            switch (circuit) { case "fridge": return c * 900; case "aisle": return c * 260; case "foh": return c * 500; case "mirror": return c * 2600; case "hallbar": case "resto": case "bar": case "dressing": return c * 5200; case "running": return new Color(.03f, .10f, 1) * 500; case "hall_house": case "court": case "stairs": return c * 1500; default: return c * 5200; }
        }
        static void Lamp(Material m, string[] p) { m.SetColor("_BaseColor", new Color(.85f, .85f, .82f)); m.SetFloat("_Smoothness", .5f); m.SetFloat("_Metallic", 0); Shine(m, Nits(p[1], int.Parse(p[2]))); }
    }
}
