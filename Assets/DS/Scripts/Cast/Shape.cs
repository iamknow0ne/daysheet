using System;
using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS.Cast
{
    // A body measured out from a Look: 19158 points, the joints in them, and how the modelled pose differs from the T-pose of the motions.
    public class Shape
    {
        public readonly Look look; public Vector3[] B; public readonly Vector3[] joint = new Vector3[Rig.Count]; public readonly Quaternion[] bind = new Quaternion[Rig.Count]; public readonly Vector3[] offset = new Vector3[Rig.Count];
        public float height, legs, sole, headScale, eye, bodyScale; public Vector3 eyeL, eyeR; readonly Dictionary<string, Vector3> tail = new Dictionary<string, Vector3>();
        static readonly string[] Heads = { "oval", "round", "rectangular", "square", "triangular", "invertedtriangular", "diamond" };

        public Shape(Look l)
        {
            look = l; var s = Sliders(l); B = Maker.Blend(s); float h = Tall(B), want = l.height; string g = l.woman ? "female" : "male"; float old = Mathf.Clamp01((l.age - 25) / 65f);
            // the height slider, so that a tall person has a tall person's proportions; the last bit is plain scale
            string e = want > h ? "max" : "min"; var probe = new Dictionary<string, float>(); probe[$"height/{g}-young-{e}"] = 1 - old; probe[$"height/{g}-old-{e}"] = old; var d = Maker.Blend(probe, false); float dh = Tall(d, B) - h, k = Mathf.Abs(dh) > .001f ? Mathf.Clamp01((want - h) / dh) : 0;
            for (int i = 0; i < B.Length; i++) B[i] += d[i] * k; bodyScale = Mathf.Clamp(want / Tall(B), .93f, 1.07f); for (int i = 0; i < B.Length; i++) B[i] *= bodyScale;
            float low = 9; for (int i = 0; i < 13380; i++) low = Mathf.Min(low, B[i].y); for (int i = 0; i < B.Length; i++) B[i].y -= low; height = Tall(B); headScale = Maker.HeadSize(B) / Maker.refHead; Joints(); Eyes();
        }
        static float Tall(Vector3[] b, Vector3[] plus = null) { float a = 9, z = -9; for (int i = 0; i < 13380; i++) { float y = b[i].y + (plus != null ? plus[i].y : 0); a = Mathf.Min(a, y); z = Mathf.Max(z, y); } return z - a; }

        // ---------- which sliders make this person ----------
        static Dictionary<string, float> Sliders(Look l)
        {
            var t = new Dictionary<string, float>(); void Add(string n, float v) { if (Mathf.Abs(v) > .001f) t[n] = (t.TryGetValue(n, out var o) ? o : 0) + v; } var r = new System.Random(l.seed * 7919 + 17); float U() => (float)r.NextDouble(); float N() { float q = 0; for (int i = 0; i < 4; i++) q += U(); return (q - 2) / .58f; }   // about -2..2
            string g = l.woman ? "female" : "male"; float old = Mathf.Clamp01((l.age - 25) / 65f), young = 1 - old, w = Mathf.Clamp01(l.weight), m = Mathf.Clamp01((l.woman ? .46f : .50f) + N() * .07f - old * .12f + (w - .5f) * .15f); float black = 0, asia = 0;
            switch (l.skin) { case "dark": black = .88f; break; case "brown": black = .22f; asia = .16f; break; case "tan": black = .16f; asia = .08f; break; case "olive": black = .10f; asia = .04f; break; case "asian": asia = .9f; break; }
            foreach (var (a, av) in new[] { ("young", young), ("old", old) })
            {
                Add($"race/caucasian-{g}-{a}", av * (1 - black - asia)); Add($"race/african-{g}-{a}", av * black); Add($"race/asian-{g}-{a}", av * asia); Add($"ideal/{g}-{a}", av * .35f);
                foreach (var (mn, mv) in Three(m)) foreach (var (wn, wv) in Three(w)) Add($"body/{g}-{a}-{mn}-{wn}", av * mv * wv);
            }
            if (l.woman) { float c = N() * .35f + (w - .45f); Add(c > 0 ? "cup/max" : "cup/min", Mathf.Min(Mathf.Abs(c), .8f)); }
            bool bare = l.hair == null || l.hair == "" || l.hair == "bald" || l.hair == "buzz"; Add("shape/" + Heads[r.Next(Heads.Length)], (.25f + .5f * U()) * (bare ? .4f : 1)); if (bare) Add("head-scale-vert-", .32f);      /* without hair one sees every egg */ float amount = l.woman ? .42f : .50f;
            foreach (var f in Maker.Features) { float v = N() * .5f * amount * (Shy(f) ? .5f : 1); Add(f + (v > 0 ? "+" : "-"), Mathf.Min(Mathf.Abs(v), .85f)); }
            Add("head-age+", old * .5f); Add("eye-bag+", old * .5f); Add("neck-double+", Mathf.Max(0, w - .6f) * .9f); Add("head-fat" + (w > .5f ? "+" : "-"), Mathf.Abs(w - .5f) * .55f); Add("mouth-laugh-lines+", old * .4f); Add("eye-height2-", .22f + old * .25f); if (l.woman) { Add("chin-bones-", .22f); Add("chin-width-", .18f); Add("nose-volume-", .15f); Add("mouth-lowerlip-volume+", .15f); }
            for (int i = 0; i < 6; i++) Add(Maker.Asym[r.Next(Maker.Asym.Length)], .12f + .30f * U()); return t;    // nobody is symmetrical
        }
        static bool Shy(string f) => f.StartsWith("eye-") || f.StartsWith("head-angle") || f.StartsWith("mouth-trans") || f.StartsWith("chin-prog") || f.StartsWith("forehead-nub") || f.StartsWith("head-scale") || f.StartsWith("ear-rot") || f.StartsWith("nose-point") || f.StartsWith("head-age") || f.StartsWith("chin-jaw");
        static IEnumerable<(string, float)> Three(float v) { yield return ("min", Mathf.Max(0, 1 - v * 2)); yield return ("average", 1 - Mathf.Abs(v - .5f) * 2); yield return ("max", Mathf.Max(0, v * 2 - 1)); }

        // ---------- bones ----------
        void Joints()
        {
            Maker.Joints(B, joint, tail); for (int i = 0; i < Rig.Count; i++) bind[i] = Quaternion.identity;
            foreach (int o in new[] { Rig.L, Rig.R })
            {
                float sx = o == Rig.L ? -1 : 1; string s = o == Rig.L ? "L" : "R"; var X = new Vector3(sx, 0, 0); Vector3 J(int k) => joint[o + k]; int F(int f, int i) => Rig.Fingers + f * 3 + i;
                var q = Quaternion.FromToRotation(X, J(Rig.Fore) - J(Rig.Arm)); bind[o + Rig.Arm] = bind[o + Rig.ArmT] = q; var q2 = Quaternion.FromToRotation(q * X, J(Rig.Hand) - J(Rig.Fore)) * q; bind[o + Rig.Fore] = bind[o + Rig.ForeT] = q2;
                var x = (J(F(2, 0)) - J(Rig.Hand)).normalized; var z = Vector3.ProjectOnPlane(J(F(1, 0)) - J(F(4, 0)), x).normalized; var H = Quaternion.LookRotation(z, Vector3.Cross(z, x * sx)); bind[o + Rig.Hand] = H;
                for (int f = 0; f < 5; f++) { q = H; var d = f == 0 ? new Vector3(sx * .60f, -.33f, .73f).normalized : X; for (int i = 0; i < 3; i++) { var a = J(F(f, i)); var b = i < 2 ? J(F(f, i + 1)) : tail[(f == 0 ? "thumb" : f == 1 ? "index" : f == 2 ? "mid" : f == 3 ? "ring" : "pinky") + "3" + s]; q = Quaternion.FromToRotation(q * d, b - a) * q; bind[o + F(f, i)] = q; } }
                int th = o == Rig.L ? Rig.ThighL : Rig.ThighR; q = Quaternion.FromToRotation(Vector3.down, joint[th + 1] - joint[th]); bind[th] = q; bind[th + 1] = Quaternion.FromToRotation(q * Vector3.down, joint[th + 2] - joint[th + 1]) * q;
            }
            for (int i = 0; i < Rig.Count; i++) { int p = Rig.Parent[i]; offset[i] = p < 0 ? joint[i] : Quaternion.Inverse(bind[p]) * (joint[i] - joint[p]); } legs = offset[Rig.ShinL].magnitude + offset[Rig.FootL].magnitude; sole = joint[Rig.FootL].y;
        }
        void Eyes() { eyeL = Maker.Eye(B, "R", out float a); eyeR = Maker.Eye(B, "L", out float b); if (eyeL.x > eyeR.x) { var t = eyeL; eyeL = eyeR; eyeR = t; } eye = (a + b) / 2; }
    }
}
