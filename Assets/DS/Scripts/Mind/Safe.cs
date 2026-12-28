using System;
using System.Linq;
using Newtonsoft.Json.Linq;
using UnityEngine;

namespace DS
{
    // When something the player typed may be about themselves and not about the game. No character speaks. Nothing typed is kept, logged or sent.
    // The words are data (Resources/Mind/safe.json) and must be reviewed by a professional before anybody else plays.
    public static class Safe
    {
        public class Words { public string title, text, copy, game, stop, copied; public (string country, string name, string number)[] lines; public bool reviewed; }
        public static Action<Words, Action<bool>> Screen;                       // Ui may put its own screen here; call back true: go on playing, false: stop for today
        public static Action StopForToday; static bool was;

        public static Words Read()
        {
            var j = JObject.Parse(Resources.Load<TextAsset>("Mind/safe").text); var l = j[Say.french ? "fr" : "en"]; string S(string k) => (string)l[k];
            return new Words { reviewed = (bool)j["reviewed"], title = S("title"), text = S("text"), copy = S("copy"), copied = S("copied"), game = S("game"), stop = S("stop"), lines = j["lines"].Select(x => ((string)x["country"][Say.french ? 1 : 0], (string)x["name"], (string)x["number"])).ToArray() };
        }
        // Also for the pause menu.
        public static void Raise()
        {
            if (!Application.isPlaying) return; was = Tour.paused; Tour.paused = true; var w = Read(); if (Screen != null) Screen(w, End); else { var s = new GameObject("safe").AddComponent<SafeScreen>(); s.words = w; s.done = End; }
        }
        static void End(bool on) { Tour.paused = was; if (on) return; if (StopForToday != null) StopForToday(); else Application.Quit(); }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Screen = null; StopForToday = null; }
    }

    // Plain on purpose. Stands in until the interface has a better one.
    public class SafeScreen : MonoBehaviour
    {
        public Safe.Words words; public Action<bool> done; string note = ""; CursorLockMode mode; bool seen; GUIStyle title, text, button; Texture2D dark;
        void Start() { mode = Cursor.lockState; seen = Cursor.visible; Cursor.lockState = CursorLockMode.None; Cursor.visible = true; dark = new Texture2D(1, 1); dark.SetPixel(0, 0, new Color(.05f, .055f, .06f, .97f)); dark.Apply(); }
        void Close(bool on) { Cursor.lockState = mode; Cursor.visible = seen; Destroy(gameObject); done(on); }
        void OnGUI()
        {
            float k = UnityEngine.Screen.height / 900f; GUI.matrix = Matrix4x4.Scale(new Vector3(k, k, 1)); float w = UnityEngine.Screen.width / k; GUI.depth = -1000; GUI.DrawTexture(new Rect(0, 0, w, 900), dark);
            title ??= new GUIStyle(GUI.skin.label) { fontSize = 34, wordWrap = true, normal = { textColor = new Color(.95f, .94f, .92f) } }; text ??= new GUIStyle(title) { fontSize = 22, normal = { textColor = new Color(.82f, .82f, .8f) } }; button ??= new GUIStyle(GUI.skin.button) { fontSize = 20, padding = new RectOffset(22, 22, 14, 14), wordWrap = true };
            GUILayout.BeginArea(new Rect(w / 2 - 380, 90, 760, 780)); GUILayout.Label(words.title, title); GUILayout.Space(18); GUILayout.Label(words.text, text); GUILayout.Space(20);
            foreach (var l in words.lines) { GUILayout.BeginHorizontal(); GUILayout.Label(l.country, text, GUILayout.Width(190)); GUILayout.Label(l.name + "   " + l.number, text, GUILayout.Width(400)); if (GUILayout.Button(words.copy, button)) { GUIUtility.systemCopyBuffer = l.number; note = words.copied; } GUILayout.EndHorizontal(); }
            GUILayout.Label(note, text); GUILayout.Space(16); GUILayout.BeginHorizontal(); if (GUILayout.Button(words.game, button)) Close(true); GUILayout.Space(20); if (GUILayout.Button(words.stop, button)) Close(false); GUILayout.EndHorizontal(); GUILayout.EndArea();
        }
    }
}
