using UnityEngine;
using UnityEngine.InputSystem;

namespace DS
{
    // Keyboard, mouse and pad. One place to look up what does what.
    public static class Keys
    {
        public static InputAction move, look, stick, use, greet, phone, view, brisk, duck, pause, back, wait, work; static bool made;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Make()
        {
            if (made) { Enable(); return; } made = true;
            move = new InputAction("move", InputActionType.Value); move.AddCompositeBinding("2DVector").With("Up", "<Keyboard>/w").With("Down", "<Keyboard>/s").With("Left", "<Keyboard>/a").With("Right", "<Keyboard>/d"); move.AddBinding("<Gamepad>/leftStick");
            look = new InputAction("look", InputActionType.Value, "<Mouse>/delta"); stick = new InputAction("stick", InputActionType.Value, "<Gamepad>/rightStick");
            use = B("use", "<Keyboard>/e", "<Mouse>/leftButton", "<Gamepad>/buttonSouth"); greet = B("greet", "<Keyboard>/g", "<Gamepad>/buttonNorth"); phone = B("phone", "<Keyboard>/tab", "<Keyboard>/p", "<Gamepad>/dpad/up");
            view = B("view", "<Keyboard>/v", "<Gamepad>/rightStickPress"); brisk = B("brisk", "<Keyboard>/leftShift", "<Gamepad>/leftStickPress"); duck = B("duck", "<Keyboard>/c", "<Keyboard>/leftCtrl", "<Gamepad>/rightShoulder");
            pause = B("pause", "<Keyboard>/escape", "<Gamepad>/start"); back = B("back", "<Keyboard>/q", "<Mouse>/rightButton", "<Gamepad>/buttonEast"); wait = B("wait", "<Keyboard>/t", "<Gamepad>/leftShoulder"); work = B("work", "<Keyboard>/f", "<Gamepad>/buttonWest"); Enable();
        }
        public static bool sprint; public static Vector2 thumb; public static Vector2 Move => Vector2.ClampMagnitude(move.ReadValue<Vector2>() + thumb, 1);       // thumb: the stick under a finger, on glass (Play/Web/Fingers.cs)
        static InputAction B(string name, params string[] paths) { var a = new InputAction(name, InputActionType.Button); foreach (var p in paths) a.AddBinding(p); return a; }
        static void Enable() { foreach (var a in new[] { move, look, stick, use, greet, phone, view, brisk, duck, pause, back, wait, work }) a.Enable(); }
        public static bool Pad => Gamepad.current != null && Gamepad.current.wasUpdatedThisFrame;
    }
}
