using System;
using System.Runtime.InteropServices;
using UnityEditor;

namespace DS.Ed
{
    // macOS puts a window that is hidden behind others to sleep ("App Nap"), and the build stops with it. This asks to stay awake, for this editor only, while it is open.
    [InitializeOnLoad]
    static class Awake
    {
        const string O = "/usr/lib/libobjc.A.dylib";
        [DllImport(O)] static extern IntPtr objc_getClass(string name); [DllImport(O)] static extern IntPtr sel_registerName(string name);
        [DllImport(O, EntryPoint = "objc_msgSend")] static extern IntPtr Send(IntPtr to, IntPtr what); [DllImport(O, EntryPoint = "objc_msgSend")] static extern IntPtr SendText(IntPtr to, IntPtr what, string s); [DllImport(O, EntryPoint = "objc_msgSend")] static extern IntPtr SendActivity(IntPtr to, IntPtr what, ulong options, IntPtr reason);

        static Awake()
        {
            if (SessionState.GetBool("ds.awake", false)) return; SessionState.SetBool("ds.awake", true);
            try { var why = SendText(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "building the game"); var token = SendActivity(Send(objc_getClass("NSProcessInfo"), sel_registerName("processInfo")), sel_registerName("beginActivityWithOptions:reason:"), 0x00EFFFFFUL | 0xFF00000000UL, why); Send(token, sel_registerName("retain")); }
            catch (Exception e) { UnityEngine.Debug.LogWarning("awake: " + e.Message); }
        }
    }
}
