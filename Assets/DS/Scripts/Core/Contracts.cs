using System;
using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

// The seam between the parts of the game. Each part fills in its own side of this file and never reaches into another part directly.
namespace DS
{
    // The tour that is running. Play fills it in; everyone reads it.
    public static class Tour
    {
        public static World world; public static Road road; public static Person me; public static float secondsPerMinute = 2.4f; public static bool paused; public static float speed = 1;
        public static event Action Ready; public static void Begin(World w, Person p) { world = w; me = p; Ready?.Invoke(); }
        public static string Place => me?.place;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { world = null; road = null; me = null; Ready = null; paused = false; speed = 1; }
    }

    // A body in the world. Cast makes them.
    public abstract class Actor : MonoBehaviour
    {
        public Person who; public Transform head, handR, handL;
        public abstract bool Walking { get; }
        public abstract void Go(Vector3 to, Quaternion face, Action arrived);   // walks there on the nav mesh, then turns
        public abstract void Pose(string pose, string act);                     // settles: "sit","scroll"
        public abstract void Look(Transform at);                                // null: nowhere in particular
        public abstract void Speak(float seconds, AudioSource voice);           // moves the mouth; voice may be null
        public abstract void Feel(string face);                                 // neutral, smile, laugh, tired, annoyed, sad, focus, surprised
        public abstract void Show(bool visible);
        public virtual void Aside(Vector3 by) { }                               // makes room for somebody for a moment
        public virtual void Bump(Vector3 push, float how) { }                   // somebody ran into them; how: 0 to 1
        // the player's body: how it moves now, what is wanted of it, which way it faces and should face (degrees); hv, hf: how fast it answers; loose: how far the picture may stray
        public virtual void Drive(Vector3 v, Vector3 a, Vector3 want, float face, float spin, float to, float hv, float hf, float loose) { }
    }

    public static class Make
    {
        public static Func<Person, Transform, Actor> Body;                      // Cast
        public static Func<int, Transform, GameObject> Fan;                     // Cast: cheap bodies for the crowd, by seed
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Body = null; Fan = null; }
    }

    // What someone answers. Always valid, whoever wrote it.
    public class Reply { public string text, face = "neutral"; public bool ends; public Intent heard = Intent.Ask; public List<string> offers = new List<string>(); public string feel = "calm"; public List<(string text, Intent intent)> you = new List<(string, Intent)>(); /* what the player could say next, when a mind has thought of it */ public bool said; /* already heard: they called it out */ }

    public interface IMind
    {
        bool Awake { get; }                                                     // is a model answering, or the written lines?
        // said: the conversation so far, "me: ..." / "them: ...". partial gets the text as it grows.
        void Talk(Person who, Person to, IReadOnlyList<string> said, string words, Intent? intent, Action<string> partial, Action<Reply> done);
        bool Open(Person who, Person to, Action<string> partial, Action<Reply> done);     // the player has walked up and they speak first. false: nobody is thinking; done(null): it took too long
        void Ready(Person who, Person to);                                      // they are about to talk: get to know them
        void Overhear(Person a, Person b, Chat chat, Action<string[]> lines);   // two to four lines between two others
        void Text(string from, string about, Action<string> done);              // a message on the phone
        void Reflect(Person p, Action done);                                    // end of day
        void Stop();
    }
    public static class Mind { public static IMind It; public static bool voiced; /* people can be heard: words wait a moment for the voice */ public static Action<Person> Began, /* a voice has started */ Hush; /* they stop talking: somebody else has the word */ public static Person OnPhone, With; /* who the player is talking to: close to the ear */ }

    // Something the player can use: look at it, read the prompt, press the key.
    public interface IUse { string Prompt { get; } bool Can { get; } void Use(); Vector3 Point { get; } }

    // A thing to do with your hands or your ears, that takes over for a while.
    public interface IJob { string Title { get; } void Begin(Action<float> done); void Cancel(); }   // done: 0 to 1, how well it went
    public static class Jobs { public static bool apart;      /* the eyes have left the player's own body: do not draw it */ public static Action<UnityEngine.Transform> shade;      /* lights a thing by the room it is in, not by the open sky */ public static float lift;       /* how far a job's own things push the spoken lines up the picture */ public static readonly Dictionary<string, Func<IJob>> All = new Dictionary<string, Func<IJob>>(); public static IJob Now; }

    public class Sms { public string from, text; public int t; public bool mine, read; public string[] replies; }

    public static class Ev
    {
        public static Action<Sms> Message;                                      // phone
        public static Action<string, float> Hint;                               // a line on screen, seconds
        public static Action<Person> TalkTo;                                    // open a conversation
        public static Action TalkEnded;
        public static Action<Person, string, float> Said;                       // who, words, seconds: subtitles, mouths and voices
        public static Action<string> Sound;                                     // named one-shots
        public static Action<string, Vector3> SoundAt;
        public static Action<string> Entered;                                   // the player's place changed
        public static Action<Item> Cue;                                         // a line of the day sheet starts
        public static Action<float> Fade;                                       // 0 clear, 1 black
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Clear() { Message = null; Hint = null; TalkTo = null; TalkEnded = null; Said = null; Sound = null; SoundAt = null; Entered = null; Cue = null; Fade = null; Mind.It = null; Jobs.All.Clear(); Jobs.Now = null; }
    }

    public static class Layer { public const int Ground = 6, Prop = 7, Actor = 8, Use = 9, Zone = 10; }
}
