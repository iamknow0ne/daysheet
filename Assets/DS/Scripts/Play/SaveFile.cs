using System;
using System.IO;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Where the tour is kept. Written at every new room, at most once a minute, and when the game is left.
    public static class SaveFile
    {
        public static string dir; static string At => Path.Combine(dir ?? Application.persistentDataPath, "tour.json"); static float last = -99; public static bool Exists => File.Exists(At);
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() => last = -99;

        public static void Write(bool now = false)
        {
            if (Tour.road == null || Tour.road.story.now != null || !now && Time.unscaledTime - last < 60) return; last = Time.unscaledTime;
            try { var tmp = At + ".new"; File.WriteAllText(tmp, Pack.Write(Tour.road)); File.WriteAllText(At + ".phone", Pocket.Save()); if (File.Exists(At)) File.Replace(tmp, At, At + ".old"); else File.Move(tmp, At); }     // never half a file
            catch (Exception e) { Debug.LogWarning("save: " + e.Message); }
        }

        // What only the phone knows: places found, wifi, battery, photos. Read after the tour has begun.
        public static void ReadPhone() { try { if (File.Exists(At + ".phone")) Pocket.Load(File.ReadAllText(At + ".phone")); } catch (Exception e) { Debug.LogWarning("save, phone: " + e.Message); } }

        public static Road Read()
        {
            foreach (var f in new[] { At, At + ".old" }) { if (!File.Exists(f)) continue; try { return Pack.Read(File.ReadAllText(f)); } catch (Exception e) { Debug.LogWarning("save: " + e.Message); } }
            return null;
        }
    }
}
