using System.Collections.Generic;

namespace DS.Cast
{
    // The one skeleton everybody shares. In its T-pose every bone is unrotated, so a motion means the same thing on everybody.
    // Names and order must match BONES in Tools/Cast/mh.py. (The scheme comes from the owner's Zombie Bagarre project.)
    public static class Rig
    {
        public const int Hips = 0, Spine = 1, Chest = 2, Upper = 3, Neck = 4, Head = 5, Jaw = 6, EyeL = 7, EyeR = 8;
        // each arm: clavicle, arm, upper-arm twist, forearm, forearm twist, hand, then 5 fingers of 3
        public const int ArmBlock = 21, L = 9, R = 30, Clav = 0, Arm = 1, ArmT = 2, Fore = 3, ForeT = 4, Hand = 5, Fingers = 6;
        public const int ThighL = 51, ShinL = 52, FootL = 53, ToeL = 54, ThighR = 55, ShinR = 56, FootR = 57, ToeR = 58, Count = 59;
        public static readonly string[] Names; public static readonly int[] Parent; public static readonly Dictionary<string, int> Id = new Dictionary<string, int>();
        static readonly string[] Finger = { "thumb", "index", "mid", "ring", "pinky" };

        static Rig()
        {
            var n = new List<string> { "hips", "spine", "chest", "upper", "neck", "head", "jaw", "eyeL", "eyeR" }; var p = new List<int> { -1, 0, 1, 2, 3, 4, 5, 5, 5 };
            foreach (var s in new[] { "L", "R" })
            {
                int b = n.Count; n.AddRange(new[] { "clav" + s, "arm" + s, "armT" + s, "fore" + s, "foreT" + s, "hand" + s }); p.AddRange(new[] { Upper, b, b, b + Arm, b + Fore, b + Fore });
                foreach (var f in Finger) for (int i = 1; i <= 3; i++) { p.Add(i == 1 ? b + Hand : n.Count - 1); n.Add(f + i + s); }
            }
            foreach (var s in new[] { "L", "R" }) { int b = n.Count; n.AddRange(new[] { "thigh" + s, "shin" + s, "foot" + s, "toe" + s }); p.AddRange(new[] { Hips, b, b + 1, b + 2 }); }
            Names = n.ToArray(); Parent = p.ToArray(); for (int i = 0; i < Count; i++) Id[Names[i]] = i;
        }
    }
}
