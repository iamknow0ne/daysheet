using UnityEngine;

namespace DS
{
    // In a file of its own: Unity only saves components whose class has the name of its file.
    // A volume that says which place you are in.
    public class Zone : MonoBehaviour { public string place; public string room = "small"; /* echo: bunk, small, corridor, hall, street, court */ public float quiet; }
}
