#if !DS_HDRP
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // The interface was drawn for a desk. On a phone the words on the world get larger, and a sheet of paper is brought up to where it can be read: held upright it fills the width, held sideways it is moved with a finger.
    public class Fit : MonoBehaviour
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)] static void Go() { var g = new GameObject("Fit"); DontDestroyOnLoad(g); g.AddComponent<Fit>(); }
        CanvasScaler hud, menu; Canvas over; RectTransform page; Vector2 size; float pull, slide, side, wide; Vector2 was; int finger = -1; Transform held;
        public static bool Small { get { float css = Mathf.Min(Screen.width, Screen.height) / Mathf.Max(1, Dpr); return css < 620; } }      // the shorter side, in the page's own pixels
        public static float Dpr = 1; public void Ratio(string s) { if (float.TryParse(s, System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out var v)) Dpr = v; }

        void LateUpdate()
        {
            if (hud == null) { var u = GameObject.Find("Ui"); if (u == null) return; foreach (var c in u.GetComponentsInChildren<CanvasScaler>(true)) if (c.name == "Hud") hud = c; else if (c.name == "Menu") menu = c; if (hud == null) return; }
            var now = new Vector2(Screen.width, Screen.height); bool tall = now.y > now.x; if (now != size) { size = now; page = null; Words(tall); } Sheet(tall); WebEye.hold = Phone.Up; if (tall || Small) { if (over == null) over = hud.GetComponent<Canvas>(); bool words = !Phone.Up || Talk.Open || Happening.Open; if (over != null && over.enabled != words) over.enabled = words; }      /* a phone in front of a phone: the words of the world wait behind it */ if (Phone.body != null) { float wide = now.x / now.y; Phone.body.aside = tall ? 0 : .17f; Phone.body.fill = tall ? Mathf.Min(.86f, wide * 1.85f) : .93f; }
        }
        void Words(bool tall)
        {
            hud.referenceResolution = tall ? new Vector2(Small ? 900 : 1200, 1080) : Small ? new Vector2(1250, 700) : new Vector2(1920, 1080); hud.matchWidthOrHeight = tall ? 0 : 1; menu.referenceResolution = new Vector2(tall ? 760 : 1920, 1080); menu.matchWidthOrHeight = tall ? 0 : 1;
        }

        // The sheet that lies on top, whatever page it is.
        void Sheet(bool tall)
        {
            if (!tall && !Small) return; var root = (RectTransform)menu.transform; RectTransform s = null, pass = null; for (int i = root.childCount - 1; i >= 0 && s == null; i--) { var p = root.GetChild(i); if (!p.gameObject.activeSelf) continue; foreach (Transform c in p) if (c.gameObject.activeSelf) { if (c.name == "sheet") s = (RectTransform)c; else if (c.name == "pass") pass = (RectTransform)c; } }
            if (s == null) { page = null; return; } var room = root.rect.size; float k = tall ? Mathf.Min(1, (room.x - 24) / s.sizeDelta.x) : Mathf.Min(1.62f, (room.x - 60) / s.sizeDelta.x); if (tall && k < .62f) k = Mathf.Min(k * 1.95f, (room.y - 60) / s.sizeDelta.y); wide = Mathf.Max(0, s.sizeDelta.x * k - (room.x - 24));      /* two pages side by side: one at a time, and a finger moves on to the other */ float over = Mathf.Max(0, s.sizeDelta.y * k - (room.y - 40)); if (page == null || s.name != "sheet" || held != s) { bool same = held != null && page != null; held = s; page = s; if (!same) slide = side = 0; }
            Drag(root, over); s.localScale = Vector3.one * k; s.anchoredPosition = new Vector2(wide > 0 ? wide / 2 - side : pass != null && !tall ? -room.x * .12f : 0, -over / 2 + slide); if (pass != null) { pass.gameObject.SetActive(!tall); }
        }
        void Drag(RectTransform root, float over)
        {
            var all = UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches; bool any = false; foreach (var f in all) { if (finger < 0) { finger = f.touchId; was = f.screenPosition; } if (f.touchId != finger) continue; any = true; float d = (f.screenPosition.y - was.y) / root.lossyScale.y; side = Mathf.Clamp(side - (f.screenPosition.x - was.x) / root.lossyScale.x, 0, wide); was = f.screenPosition; slide += d; pull = d / Mathf.Max(.001f, Time.unscaledDeltaTime); }
            if (!any) { finger = -1; slide += pull * Time.unscaledDeltaTime; pull = Mathf.Lerp(pull, 0, 1 - Mathf.Exp(-6 * Time.unscaledDeltaTime)); } slide = Mathf.Clamp(slide, 0, over);
        }
    }
}
#endif
