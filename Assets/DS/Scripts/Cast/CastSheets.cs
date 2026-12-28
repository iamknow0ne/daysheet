using UnityEngine;

namespace DS.Cast
{
    // Textures and materials of the people, packed by CastImport. Binary, or the file would be twice as big.
    [PreferBinarySerialization]
    public class CastSheets : ScriptableObject { public Texture2DArray a, b; public Texture2D[] tex; public Material[] mats; public Object[] other; }
}
