namespace DS
{
    // Two languages, side by side where they are used.
    public static class Say { public static bool french; public static string T(string en, string fr) => french ? fr : en; }
}
