using DS.Brain;
using System.IO;
using Newtonsoft.Json;
using UnityEngine;

namespace DS
{
    public class MindSettings { public bool minds = true, voices = true, modelSaysEverything; public string model = "auto", url = "http://127.0.0.1:11434", file = ""; public bool ownEngine = true; /* file: a model file (gguf) for our own server; empty: look for the one we know */ public bool newVoices; /* the big voices that act more (Ming); the smaller ones sound better to most ears */ public int voiceSteps = 8, voiceThreads = 4; public float voiceVolume = 1; }

    // Starts the minds and the voices with the game and gives them a moment of every frame. Settings live in mind.json beside the saves.
    public class Host : MonoBehaviour
    {
        public static Host It; public static MindSettings set = new MindSettings(); public Living living;
        static string FilePath => Path.Combine(Application.persistentDataPath, "mind.json");

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Go() { Load(); var g = new GameObject("Mind"); DontDestroyOnLoad(g); It = g.AddComponent<Host>(); g.AddComponent<VoiceBox>(); }

        static readonly bool dumb = System.Array.IndexOf(System.Environment.GetCommandLineArgs(), "-ds.dumb") >= 0;      /* tests of everything else */
        static void Load() { if (Res.browser || dumb) { set = new MindSettings { minds = false, voices = false, ownEngine = false }; return; }       /* no models in a browser: they talk from written lines */ try { if (File.Exists(FilePath)) set = JsonConvert.DeserializeObject<MindSettings>(File.ReadAllText(FilePath)) ?? new MindSettings(); else Save(); if (set.voiceSteps == 5 && set.voiceThreads == 2) { set.voiceSteps = 8; set.voiceThreads = 4; Save(); } } catch (System.Exception e) { Debug.LogWarning("mind.json: " + e.Message); set = new MindSettings(); } }
        public static void Save() { if (Res.browser || dumb) return; try { File.WriteAllText(FilePath, JsonConvert.SerializeObject(set, Formatting.Indented)); } catch (IOException e) { Debug.LogWarning("mind.json: " + e.Message); } }

        // For the options menu.
        public static bool Minds { get => set.minds; set { set.minds = value; if (It != null) It.living.on = value; Save(); } }
        public static bool Speech { get => set.voices; set { set.voices = value; Voices.on = value; if (value && It != null) Voices.Begin(It.living.main); Save(); } }
        public static string State => It == null ? "" : (set.minds ? It.living.state : "off") + " / voices: " + (set.voices ? Voices.state + ", ming " + Ming.state : "off");

        public static string File_(string name) => Resources.Load<TextAsset>("Mind/" + name)?.text;
        void Awake() { if (!Application.isEditor && set.minds && set.ownEngine && set.model == "auto") Engine.Start(Engine.File_(set.file, Application.persistentDataPath), Application.persistentDataPath); living = new Living(File_, set.url) { on = set.minds, wanted = set.model, always = set.modelSaysEverything }; Mind.It = living; Voices.on = set.voices; Voices.steps = set.voiceSteps; Voices.threads = set.voiceThreads; VoiceBox.volume = set.voiceVolume; if (!Application.isEditor && set.voices && set.newVoices) Voices.better = Ming.Start(Application.persistentDataPath); Voices.Begin(living.main); }
        void Update() => living.Tick(Time.realtimeSinceStartupAsDouble);
        void OnApplicationQuit() { if (!Application.isEditor) living.Sleep(); }
        void OnDestroy() { Voices.better?.Dispose(); Voices.better = null; Voices.End(); living.Dispose(); if (ReferenceEquals(Mind.It, living)) Mind.It = null; if (It == this) It = null; }
    }
}
