using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;

namespace DS.Brain
{
    // Every line a model writes passes here before anybody sees or hears it. null: throw it away and use a written one.
    public static class Guard
    {
        static readonly Regex Robot = new Regex(@"(\bi understand\b|here for you|how can i help|help you with|\bas an ai\b|for sharing|language model|appreciate (you|the)|je comprends ce que|là pour toi|comment puis-je|en quoi puis-je|en tant qu'ia|merci (d'avoir|de) partag|n'hésite pas à|feel free|let me know if)", RegexOptions.IgnoreCase | RegexOptions.Compiled);
        static readonly Regex Number = new Regex(@"\d+(?:\s?[:h.,]\s?\d+)*", RegexOptions.Compiled), Acting = new Regex(@"\*[^*]*\*|\([^)]*\)|\[[^\]]*\]|<[^>]*>", RegexOptions.Compiled), Space = new Regex(@"\s+", RegexOptions.Compiled), Label = new Regex(@"^\w{2,12}\s?:\s", RegexOptions.Compiled);
        static readonly Regex Times = new Regex(@"\d{1,2}\s?[:h]\s?\d{2}|\d+(?=\s?(€|euros?|pm\b|am\b))", RegexOptions.Compiled);      /* the clock and the money of this tour are not the model's to make up */
        static readonly Dictionary<string, HashSet<string>> Small = new Dictionary<string, HashSet<string>> {
            ["en"] = Set("the you is it and not to what that of with my your just i'm it's don't"), ["fr"] = Set("le la les de des est pas tu je ça un une et mon ta qui que on c'est j'ai t'as du") };
        static HashSet<string> Set(string s) => new HashSet<string>(s.Split(' '));
        public static string[] never = new string[0];                           // Resources/Mind/never.txt: slurs, and anything about ways to hurt oneself

        // facts: the whole prompt this line was written from. recent: what this person said lately. loose: someone who mixes languages.
        public static string Line(string s, string lang, string facts, IEnumerable<string> recent, bool loose = false)
        {
            if (s == null) return null; s = Label.Replace(Acting.Replace(s, " ").Trim(), ""); var b = new StringBuilder(); foreach (char c in s) if (!char.IsSurrogate(c) && c != '"' && c != '“' && c != '”' && c != '«' && c != '»' && (c < '\u2600' || c > '\u27bf')) b.Append(c == '’' ? '\'' : c == '—' ? ',' : c);
            s = Space.Replace(b.ToString(), " ").Replace(" ,", ",").Trim(' ', ','); if (s.Length == 0 || s.Length > 200 || !s.Any(char.IsLetter)) return null;
            var low = s.ToLowerInvariant(); if (Robot.IsMatch(low) || low.Contains("takes it") || never.Any(low.Contains)) return null;
            if (Times.IsMatch(s)) { var known = Digits(facts); foreach (Match m in Times.Matches(s)) if (!known.Contains(" " + Digits(m.Value).Trim() + " ")) return null; }      // a time or a price nobody gave them
            var bare = Bare(s); if (bare.Length > 6 && recent.Any(r => Bare(r) == bare)) return null;
            if (!loose) { var words = low.Split(' ', ',', '.', '!', '?').Where(x => x != "").ToArray(); if (words.Length >= 4 && Small.TryGetValue(lang, out var mine) && !words.Any(mine.Contains) && Small.Any(k => k.Key != lang && words.Count(k.Value.Contains) >= 2)) return null; }
            return s;
        }
        public static string Bare(string s) => Space.Replace(new string(s.ToLowerInvariant().Select(c => char.IsLetterOrDigit(c) ? c : ' ').ToArray()), " ").Trim();
        static string Digits(string s) => " " + string.Join(" ", Number.Matches(s).Cast<Match>().Select(m => new string(m.Value.Where(char.IsDigit).ToArray()))) + " ";
    }
}
