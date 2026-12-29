using System;
using UnityEngine;

namespace DS
{
    // In a file of its own: Unity only saves components whose class has the name of its file.
    // One place of the tour: a venue with its yard and its street, or a hotel. The bus never moves; the world around it is changed. Sits on the root of Resources/Sites/<id>.prefab.
    public class Site : MonoBehaviour
    {
        // Where the audience stands. Boxes on the floor (y is the floor); pit: close to the stage, jumps and pushes. want: the later it fills, the higher.
        [Serializable] public class Area { public Vector3 min, max; public bool pit; public float want; }
        // From inside this box, the lamps of these rooms can be seen (space separated, as in VenueLights.Lamp.room).
        [Serializable] public class Sight { public Bounds box; public string rooms; }

        public static Site Now; public static event Action<Site> Changed;
        public static readonly Vector3 Home = new Vector3(1, -3.6f, 33.5f);     // La Maroquinerie's stage edge: everything in Show was first placed against it
        public string id, venue, city; public bool show = true;                 // show: it has a stage
        public Vector3 front = Home;                                            // the middle of the stage's edge, at the height of the stage floor
        public float turn;                                                      // 0: the house is towards -Z, as everywhere; 180: the stage has its back to the road (the field)
        public float width = 8.6f, depth = 6, head = 3.15f;                     // of the stage; head: from its floor to the underside of the trusses
        public Area[] crowd; public Vector3 crowdDoor; public Vector3[] queue;  // empty: La Maroquinerie's own. crowdDoor: where people come into the hall. queue: a line on the pavement, the head of it first
        public Bounds hall;                                                     // the hall and the stage together: where the show has its own air
        public Bounds[] indoor; public Sight[] sights;                          // indoor: no rain and no sky light in here
        public string echo = "hall";                                            // hall, big, low, church: how the room answers

        // Everything in the show was written for La Maroquinerie's stage. Out: such a point, on tonight's stage. In: the way back. At: metres to the side, up and back from the middle of the edge.
        public static Quaternion T => Now == null || Now.turn == 0 ? Quaternion.identity : Quaternion.Euler(0, Now.turn, 0); static Vector3 F => Now == null ? Home : Now.front;
        public static Vector3 Out(Vector3 p) => F + T * (p - Home); public static Vector3 In(Vector3 w) => Home + Local(w);
        public static Vector3 At(float x, float y, float z) => F + T * new Vector3(x, y, z); public static Vector3 Local(Vector3 w) => Quaternion.Inverse(T) * (w - F); public static float Turn => Now == null ? 0 : Now.turn;
        void OnEnable() { Now = this; Changed?.Invoke(this); }
        void OnDisable() { if (Now == this) Now = null; }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Now = null; Changed = null; }
    }
}
