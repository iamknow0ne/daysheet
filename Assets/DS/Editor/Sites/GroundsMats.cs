using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering.HighDefinition;

namespace DS.Ed
{
    // Materials of the grounds. A name with g_ comes from Tools/Sites/grounds_mats.py; every other name is one of the bus and of rue Boyer and is taken as it is.
    public static class GroundsMats
    {
        [Serializable] class Row { public string name, tex, shader; public float tile = 1, n = 1, metal, wear, drink, dirt; public int kind; public float[] tint, smo, glow, room, wave, flow; }
        [Serializable] class Table { public Row[] mats; }
        public const string Art = "Assets/DS/Art/Sites/Grounds/"; const string Set = "Assets/DS/Art/Set/"; static Dictionary<string, Row> rows; static readonly Dictionary<string, Material> made = new Dictionary<string, Material>();

        public static void Begin() { made.Clear(); rows = JsonUtility.FromJson<Table>(File.ReadAllText(Art + "Mesh/mats.json")).mats.ToDictionary(x => x.name); Directory.CreateDirectory(Art + "Mat"); }
        static readonly string[] Shelves = { Art + "Tex/", Art + "Tex/4k/", Art + "Cards/", Set + "StreetTex/", Set + "StreetTex/4k/", Set + "BusTex/", Set + "BusTex/4k/", "Assets/DS/Art/Venue/Tex/" };
        static Texture2D Tex(string n, string end) { if (string.IsNullOrEmpty(n)) return null; foreach (var d in Shelves) foreach (var e in new[] { ".jpg", ".png" }) { var t = AssetDatabase.LoadAssetAtPath<Texture2D>(d + n + end + e); if (t != null) return t; } return null; }

        public static Material Get(string name)
        {
            if (made.TryGetValue(name, out var m)) return m;
            if (!name.StartsWith("g_")) { m = AssetDatabase.LoadAssetAtPath<Material>(Set + "BusMat/" + name + "_out.mat"); return made[name] = m != null ? m : SetKit.Get(name, -1); }
            if (rows == null || rows.Count == 0) Begin(); if (!rows.TryGetValue(name, out var d)) { Debug.LogError("no material " + name); return null; }
            var shader = Shader.Find(d.shader switch { "road" => "DS/DSRoad", "pane" => "DS/GPane", "cut" => "DS/DSOutCut", "lit" => "HDRP/Lit", "litcut" => "HDRP/Lit", "water" => "DS/GWater", "far" => "HDRP/Unlit", _ => "DS/DSOut" });
            string f = Art + "Mat/" + name + ".mat"; m = AssetDatabase.LoadAssetAtPath<Material>(f); bool fresh = m == null; if (fresh) m = new Material(shader); else if (m.shader != shader) m.shader = shader;
            var tint = new Vector4(d.tint[0], d.tint[1], d.tint[2], d.tint[3]);
            if (d.shader == "pane") { m.SetColor("_Tint", Color.white); m.SetVector("_Room", new Vector4(d.room[0], d.room[1], d.room[2], d.room[3])); }
            else if (d.shader == "lit" || d.shader == "litcut") Lit(m, d, tint);
            else if (d.shader == "water") { m.SetVector("_Tint", tint); m.SetVector("_Wear", new Vector4(d.flow[0], d.flow[1], 0, 0)); m.SetVector("_Smo", new Vector4(d.wave[0], d.wave[1], d.wave[2], 0)); }
            else if (d.shader == "far") m.SetColor("_UnlitColor", new Color(tint.x, tint.y, tint.z));
            else
            {
                m.SetTexture("_Alb", Tex(d.tex, "_d")); m.SetTexture("_Nor", Tex(d.tex, "_n")); m.SetTexture("_Msk", Tex(d.tex, "_m")); m.SetVector("_Tint", tint); m.SetFloat("_Tile", d.tile); m.SetFloat("_NStr", d.n); m.SetFloat("_Kind", d.kind); m.SetVector("_Smo", new Vector4(d.smo[0], d.smo[1], 1, d.shader == "cut" ? .4f : 0));
                if (d.shader != "road") { m.SetVector("_Glow", d.glow.Length == 4 ? new Vector4(d.glow[0], d.glow[1], d.glow[2], d.glow[3]) : Vector4.zero); m.SetVector("_Wear", new Vector4(d.wear, d.dirt, d.drink, d.metal)); m.SetFloat("_Tri", 0); }
            }
            m.enableInstancing = true; HDMaterial.ValidateMaterial(m); if (fresh) AssetDatabase.CreateAsset(m, f); else EditorUtility.SetDirty(m); return made[name] = m;
        }
        static void Lit(Material m, Row d, Vector4 tint)
        {
            var k = Tex(d.tex, "_m"); m.SetTexture("_BaseColorMap", Tex(d.tex, "_d")); m.SetTextureScale("_BaseColorMap", Vector2.one * d.tile); m.SetTexture("_NormalMap", Tex(d.tex, "_n")); m.SetTexture("_MaskMap", k); m.SetFloat("_NormalScale", d.n); m.SetColor("_BaseColor", new Color(Mathf.LinearToGammaSpace(tint.x), Mathf.LinearToGammaSpace(tint.y), Mathf.LinearToGammaSpace(tint.z), 1)); m.SetFloat("_Metallic", 0); m.SetFloat("_Smoothness", d.smo[1]);
            if (k != null) { m.SetFloat("_SmoothnessRemapMin", d.smo[0]); m.SetFloat("_SmoothnessRemapMax", d.smo[1]); m.SetFloat("_MetallicRemapMax", 0); m.SetFloat("_AORemapMin", .2f); }
            if (d.shader == "litcut") { m.SetFloat("_AlphaCutoffEnable", 1); m.SetFloat("_AlphaCutoff", .38f); }
        }
    }
}
