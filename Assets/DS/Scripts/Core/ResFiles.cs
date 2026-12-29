using System;
using UnityEngine;
using Object = UnityEngine.Object;

namespace DS
{
    // Where the files of the game come from (one door for all of them). On the Mac they lie in the Resources folders; in the browser some of them have come in a packet of their own (see Web/), which is asked first.
    public static class Res
    {
#if DS_HDRP
        public const bool browser = false;
#else
        public const bool browser = true;                                       // the light version: no HDRP, no threads, no models
#endif
        public static bool held = browser;                                     // the browser builds the world later than the first picture: WebBoot lets go
        public static Func<string, Type, Object> from; public static Func<string, Type, Object[]> all;
        public static T Load<T>(string path) where T : Object { var o = from?.Invoke(path, typeof(T)) as T; return o != null ? o : Resources.Load<T>(path); }
        public static T[] LoadAll<T>(string folder) where T : Object { var o = all?.Invoke(folder, typeof(T)); if (o == null || o.Length == 0) return Resources.LoadAll<T>(folder); var r = new T[o.Length]; Array.Copy(o, r, r.Length); return r; }

        // The shader of plain things that are made in code.
        static Shader lit; public static Shader Lit => lit != null ? lit : lit = Shader.Find(browser ? "DS/Lit" : "HDRP/Lit");
    }
}
