using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Materials of the other houses. What La Maroquinerie already has is used as it is; the rest comes from the two tables Blender wrote.
    // "L.circuit.kelvin" is the glass of a lamp on that circuit; "L.sky.n" is a pane that is as bright as the day outside, n percent of it.
    public static class RoomsMats
    {
        [Serializable] class Row { public string name, tex, alpha; public float[] size, tint, smooth, emit; public float metal, opacity, bump = 1; public bool emit_tex, dbl; }
        [Serializable] class Table { public Row[] mats; }
        public const string Art = "Assets/DS/Art/Sites/Rooms"; static readonly Dictionary<string, Material> made = new Dictionary<string, Material>(); static readonly Dictionary<string, Row> rows = new Dictionary<string, Row>();
        static readonly string[] Places = { Art + "/Tex/", Art + "/Prop/", Art + "/Cards/4k/", "Assets/DS/Art/Set/StreetTex/", VenueMats.Art + "/Tex/", VenueMats.Art + "/Prop/", VenueMats.Art + "/Cards/", VenueMats.Art + "/Tex/4k/" };

        public static void Begin()
        {
            made.Clear(); rows.Clear(); Directory.CreateDirectory(Art + "/Mat");
            foreach (var f in new[] { VenueMats.Art + "/Mesh/mats.json", Art + "/Mesh/mats.json" }) foreach (var r in JsonUtility.FromJson<Table>(File.ReadAllText(f)).mats) rows[r.name] = r;
        }

        public static Material Get(string name)
        {
            if (made.TryGetValue(name, out var m)) return m;
            string file = "/Mat/" + name.Replace('.', '_') + ".mat"; m = AssetDatabase.LoadAssetAtPath<Material>(VenueMats.Art + file); if (m != null) return made[name] = m;       // theirs: never touched
            string f = Art + file; m = AssetDatabase.LoadAssetAtPath<Material>(f); bool fresh = m == null; if (fresh) m = new Material(Shader.Find("HDRP/Lit"));
            if (name.StartsWith("L.")) Lamp(m, name.Split('.')); else if (rows.TryGetValue(name, out var r)) Set(m, r); else Debug.LogWarning("no material " + name);
            m.enableInstancing = true; HDMaterial.ValidateMaterial(m); if (fresh) AssetDatabase.CreateAsset(m, f); else EditorUtility.SetDirty(m); return made[name] = m;
        }

        static Texture2D Tex(string t, string end) { foreach (var d in Places) foreach (var e in new[] { ".jpg", ".png" }) { if (!File.Exists(d + t + end + e)) continue; var x = AssetDatabase.LoadAssetAtPath<Texture2D>(d + t + end + e); if (x != null) return x; } return null; }

        static void Set(Material m, Row r)
        {
            var scale = new Vector2(1 / r.size[0], 1 / r.size[1]); m.SetColor("_BaseColor", new Color(r.tint[0], r.tint[1], r.tint[2], r.alpha == "glass" ? r.opacity : 1)); m.SetFloat("_Metallic", r.metal); m.SetFloat("_Smoothness", r.smooth[0]);
            if (r.tex != "")
            {
                var k = Tex(r.tex, "_m"); m.SetTexture("_BaseColorMap", Tex(r.tex, "_d")); m.SetTextureScale("_BaseColorMap", scale); m.SetTexture("_NormalMap", Tex(r.tex, "_n")); m.SetTexture("_MaskMap", k); m.SetFloat("_NormalScale", r.bump);
                if (k != null) { m.SetFloat("_SmoothnessRemapMin", r.smooth[0]); m.SetFloat("_SmoothnessRemapMax", r.smooth[1]); m.SetFloat("_MetallicRemapMin", 0); m.SetFloat("_MetallicRemapMax", 1); m.SetFloat("_AORemapMin", 0); m.SetFloat("_AORemapMax", 1); }
            }
            if (r.alpha == "clip") { m.SetFloat("_AlphaCutoffEnable", 1); m.SetFloat("_AlphaCutoff", .42f); if (r.name.StartsWith("ph_")) Both(m); }
            if (r.alpha == "glass" || r.alpha == "fade") { m.SetFloat("_SurfaceType", 1); m.SetFloat("_BlendMode", 0); m.SetFloat("_EnableBlendModePreserveSpecularLighting", r.alpha == "glass" ? 1 : 0); m.SetFloat("_TransparentZWrite", 0); m.SetFloat("_EnableFogOnTransparent", 1); m.SetFloat("_TransparentCullMode", 2); }
            if (r.dbl) Both(m);
            if (r.emit != null && r.emit.Length == 3)       // a screen: the picture shines by itself
            {
                m.SetFloat("_UseEmissiveIntensity", 0); m.SetColor("_EmissiveColorLDR", Color.white); m.SetFloat("_AlbedoAffectEmissive", 0); m.globalIlluminationFlags = MaterialGlobalIlluminationFlags.None;
                if (r.emit_tex) m.SetTexture("_EmissiveColorMap", Tex(r.tex, "_d")); m.SetColor("_EmissiveColor", new Color(r.emit[0], r.emit[1], r.emit[2]) * (r.emit_tex ? 45 : 900));
            }
        }
        static void Both(Material m) { m.SetFloat("_DoubleSidedEnable", 1); m.SetFloat("_DoubleSidedNormalMode", 1); m.doubleSidedGI = true; }
        static void Lamp(Material m, string[] p)
        {
            int k = int.Parse(p[2]); m.SetColor("_BaseColor", new Color(.85f, .85f, .82f)); m.SetFloat("_Smoothness", .5f); m.SetFloat("_Metallic", 0); m.SetFloat("_UseEmissiveIntensity", 0); m.SetColor("_EmissiveColorLDR", Color.white); m.SetFloat("_AlbedoAffectEmissive", 0); m.globalIlluminationFlags = MaterialGlobalIlluminationFlags.None;
            m.SetColor("_EmissiveColor", p[1] == "sky" ? Color.white * (k / 100f) : p[1] == "neon" ? Neon[k % Neon.Length].linear * 1400 : p[1] == "windows" ? Mathf.CorrelatedColorTemperatureToRGB(k) * 45 : p[1] == "sign" ? Mathf.CorrelatedColorTemperatureToRGB(k) * 700 : VenueMats.Nits(p[1], k));
        }
        static readonly Color[] Neon = { new Color(1, .12f, .08f), new Color(1, .25f, .55f), new Color(.15f, .55f, 1), new Color(.2f, 1, .45f), new Color(1, .62f, .12f), new Color(.75f, .25f, 1) };       // L.neon.0 to L.neon.5
    }
}
