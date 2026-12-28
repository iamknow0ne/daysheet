using System;
using UnityEditor;
using UnityEngine;

namespace DS.Ed
{
    // Opens the editor's tool bridge for this project only, so the scene can be built live in the open window.
    [InitializeOnLoad]
    static class Bridge
    {
        static Bridge()
        {
            EditorApplication.delayCall += () =>
            {
                foreach (var a in AppDomain.CurrentDomain.GetAssemblies())
                {
                    var t = a.GetType("MCPForUnity.Editor.Services.Transport.Transports.StdioBridgeHost"); if (t == null) continue;
                    try { t.GetMethod("StartAutoConnect")?.Invoke(null, null); } catch (Exception e) { Debug.LogWarning("bridge: " + e.Message); }
                    return;
                }
            };
        }
    }
}
