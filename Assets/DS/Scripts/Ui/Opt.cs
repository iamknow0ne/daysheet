using System;
using UnityEngine;

namespace DS
{
    // What the player has chosen. Kept between games. Read the fields; call Save after changing one.
    public static class Opt
    {
        public static bool first = true, french, model = true, subtitles = true, translate = true, patient, headMove = true, motionBlur;
        public static float fov = 68, speed = 1, all = .9f, voices = 1, music = 1, room = 1, phone = .8f, textSize = 1; public static int picture = 2;       // picture: 0 light, 1 balanced, 2 full
        public static event Action Changed;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Load()
        {
            Changed = null; bool B(string k, bool d) => PlayerPrefs.GetInt("ds." + k, d ? 1 : 0) == 1; float N(string k, float d) => PlayerPrefs.GetFloat("ds." + k, d);
            first = B("first", true); french = B("french", Application.systemLanguage == SystemLanguage.French); model = B("model", true); subtitles = B("subtitles", true); translate = B("translate", true); patient = B("patient", false); headMove = B("headMove", true); motionBlur = B("motionBlur", false);
            fov = N("fov", 68); speed = N("speed", 1); all = N("all", .9f); voices = N("voices", 1); music = N("music", 1); room = N("room", 1); phone = N("phone", .8f); textSize = N("textSize", 1); picture = PlayerPrefs.GetInt("ds.picture", 2); Say.french = french; Tour.secondsPerMinute = 2.4f / speed;
            Heard();
        }
        public static void Save()
        {
            void B(string k, bool v) => PlayerPrefs.SetInt("ds." + k, v ? 1 : 0); void N(string k, float v) => PlayerPrefs.SetFloat("ds." + k, v);
            B("first", first); B("french", french); B("model", model); B("subtitles", subtitles); B("translate", translate); B("patient", patient); B("headMove", headMove); B("motionBlur", motionBlur);
            N("fov", fov); N("speed", speed); N("all", all); N("voices", voices); N("music", music); N("room", room); N("phone", phone); N("textSize", textSize); PlayerPrefs.SetInt("ds.picture", picture); PlayerPrefs.Save();
            Say.french = french; Tour.secondsPerMinute = 2.4f / speed; Heard(); Changed?.Invoke();
        }
        // a slider at half is heard as half
        static void Heard()
        {
            float H(float v) => Mathf.Pow(Mathf.Clamp01(v), 1.4f); Level.all = H(all); Level.voices = H(voices); Level.music = H(music); Level.room = H(room); Level.phone = H(phone) * 1.2f; AudioListener.volume = Level.all;
        }
    }
}
