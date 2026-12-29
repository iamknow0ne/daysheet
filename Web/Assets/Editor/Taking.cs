using UnityEditor;
using UnityEngine;

namespace DS.WebEd
{
    // How copied pictures come in: small. The page of paper in front of your nose may be larger than the wall behind it.
    public class Taking : AssetPostprocessor
    {
        public override uint GetVersion() => 5;
        void OnPreprocessTexture()
        {
            if (!assetPath.StartsWith("Assets/Source/")) return; var t = (TextureImporter)assetImporter; string n = assetPath.ToLowerInvariant(); if (n.Contains("/files/ui/") || n.Contains("/art/ui/")) { t.maxTextureSize = Mathf.Min(t.maxTextureSize, 1024); return; }
            if (n.Contains("/buslight/")) { t.isReadable = true; t.mipmapEnabled = false; t.maxTextureSize = 4096; t.npotScale = TextureImporterNPOTScale.None; t.sRGBTexture = false; var f = t.GetDefaultPlatformTextureSettings(); f.format = TextureImporterFormat.RGBAHalf; f.maxTextureSize = 4096; t.SetPlatformTextureSettings(f); return; }
            bool cards = n.Contains("/cards/"), prop = n.Contains("/prop/"), mask = n.Contains("_m."), relief = n.Contains("_n."); int size = cards ? 1024 : mask ? 256 : 512; if (n.Contains("asphalt") || n.Contains("cobble") || n.Contains("setts") || n.Contains("paving")) size *= 2;
            t.maxTextureSize = size; t.mipmapEnabled = true; t.streamingMipmaps = false; t.isReadable = false; t.crunchedCompression = true; t.compressionQuality = relief ? 70 : 55; t.textureCompression = TextureImporterCompression.Compressed; t.anisoLevel = mask || relief ? 2 : 4; foreach (var p in new[] { "Standalone", "WebGL" }) { var s = t.GetPlatformTextureSettings(p); s.overridden = false; t.SetPlatformTextureSettings(s); }
        }
        void OnPreprocessAudio()
        {
            if (!assetPath.StartsWith("Assets/Source/")) return; var a = (AudioImporter)assetImporter; bool song = assetPath.Contains("/Music/"), bed = assetPath.Contains("/Bed/"); var s = a.defaultSampleSettings; s.loadType = song || bed ? AudioClipLoadType.CompressedInMemory : AudioClipLoadType.DecompressOnLoad; s.compressionFormat = AudioCompressionFormat.AAC; s.quality = song ? .5f : .35f; s.preloadAudioData = true; a.defaultSampleSettings = s; a.forceToMono = !song && !bed; a.ClearSampleSettingOverride("Standalone"); a.ClearSampleSettingOverride("WebGL");
        }
    }
}
