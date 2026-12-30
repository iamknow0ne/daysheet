namespace DS
{
    // The five sliders in the menu, where everybody who makes a sound can read them.
    public static class Level { public static float all = .86f, voices = 1, music = 1, room = 1, phone = .8f; public static bool Phone(string n) => n.StartsWith("phone") || n.StartsWith("alarm"); }
}
