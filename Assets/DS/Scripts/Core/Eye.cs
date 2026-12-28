using System.Collections;
using System.IO;
using UnityEngine;

namespace DS
{
    // Stills of exactly what the player sees, interface included. Set a path and the next frame is written there as JPEG.
    public class Eye : MonoBehaviour
    {
        public static string file; public static int quality = 88;
        [RuntimeInitializeOnLoadMethod] static void Go() { DontDestroyOnLoad(new GameObject("eye").AddComponent<Eye>().gameObject); Application.runInBackground = true; }
        void LateUpdate() { if (file != null) { StartCoroutine(Take(file)); file = null; } }
        IEnumerator Take(string f)
        {
            yield return new WaitForEndOfFrame(); var t = ScreenCapture.CaptureScreenshotAsTexture(); Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(f)));
            File.WriteAllBytes(f, t.EncodeToJPG(quality)); Destroy(t);
        }
    }
}
