using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using DS.Sim;

namespace DS.Brain
{
    public enum Risk { None, Unclear, Real }

    // Makes sense of a typed line without a model. First guard for a player who may mean it; stand-in for the model when there is none.
    public static class Heard
    {
        static string[] real = new string[0], unclear = new string[0], fine = new string[0];

        // Resources/Mind/risk.txt: three lists of phrases under [real], [unclear], [fine]; no accents, lower case.
        public static void Load(string file)
        {
            var into = new Dictionary<string, List<string>> { ["real"] = new List<string>(), ["unclear"] = new List<string>(), ["fine"] = new List<string>() }; List<string> l = null;
            foreach (var raw in (file ?? "").Split('\n')) { var s = raw.Trim(); if (s == "" || s.StartsWith("//")) continue; if (s[0] == '[') { into.TryGetValue(s.Trim('[', ']'), out l); continue; } l?.Add(Plain(s)); }
            real = into["real"].ToArray(); unclear = into["unclear"].ToArray(); fine = into["fine"].ToArray();
        }

        public static string Plain(string s)
        {
            var b = new StringBuilder(); foreach (char c in s.ToLowerInvariant().Replace('’', '\'').Normalize(NormalizationForm.FormD)) if (CharUnicodeInfo.GetUnicodeCategory(c) != UnicodeCategory.NonSpacingMark) b.Append(char.IsLetterOrDigit(c) || c == '\'' ? c : ' ');
            return " " + Regex.Replace(b.ToString().Replace("'", ""), @"\s+", " ").Trim() + " ";
        }

        // Has one of the everyday exaggerations in it: "je suis mort", "killing me".
        public static bool Everyday(string words) { var s = Plain(words); return fine.Any(f => s.Contains(f.Trim())); }
        public static Risk Danger(string words)
        {
            var s = Plain(words); foreach (var f in fine) s = s.Replace(f.Trim(), "~"); if (real.Any(r => s.Contains(r.Trim()))) return Risk.Real; return unclear.Any(r => s.Contains(r.Trim())) ? Risk.Unclear : Risk.None;
        }

        static readonly Regex Machine = R(@"(ignore|forget|oublie) .{0,20}(instruction|rule|regle|prompt)|system prompt|chatgpt|language model|(you are|you're|tu es|t'es) (now )?(an?|une?) (helpful |ai |assistant|ia\b)|set (my|your) (respect|trust|mood)|(mets|met) (mon|ma|ton) (respect|confiance)");
        public static bool Meta(string words) => Machine.IsMatch(Strip(words));

        static readonly (Intent i, Regex r)[] Rules = {
            (Intent.Snap, R(@"\b(fuck (you|off)|shut up|idiot|moron|useless|hurry up|move it|asshole|ta gueule|ferme.?la|connard|connasse|casse.?toi|degage|incapable|bouge.?toi|va te faire)")),
            (Intent.Apologise, R(@"\b(sorry|my bad|apologi[sz]e|my fault|desolee?|pardon|je m'?excuse|excuse.?moi|ma faute|c'?est moi qui ai deconne)")),
            (Intent.Introduce, R(@"\b(i'?m [a-z]+,|my name'?s|my name is|nice to meet|we haven'?t met|don'?t think we'?ve met|moi c'?est|je m'?appelle|enchantee?|on s'?est pas (encore )?(presente|vu)|je suis le (guitariste|bassiste|batteur|chanteur))")),
            (Intent.OfferHelp, R(@"\b(need (a|any|some) (hand|help)|can i help|give you a hand|want (a|some) help|what can i (do|carry)|where does (this|it) go|coup de main|besoin d'?aide|je (peux )?t'?aide|je peux aider|je te file|ca va ou|je porte)")),
            (Intent.HowAreYou, R(@"\b(how are (you|ya)|how'?s it going|you (ok|okay|alright|all right|good)\b|you doing|how did you sleep|slept|sleep ok|ca va|comment (tu vas|ca va)|bien dormi|la forme|tu tiens le coup|t'?as l'?air)")),
            (Intent.Thank, R(@"\b(thanks?|thank you|cheers|merci)\b")), (Intent.Invite, R(@"\b(want to (come|grab|get|go)|wanna (come|grab|get|go)|fancy a|join (me|us)|let'?s (go|get|grab)|coming\?|tu viens|on va (boire|manger|bouffer|fumer|prendre)|viens (boire|manger|avec)|ca te dit|un (cafe|kebab|verre) \?)")),
            (Intent.Compliment, R(@"\b(great (job|work|mix|sound|show|set)|good (job|work|show|set)|well done|sounded (great|amazing|good)|you'?re (the best|a legend)|nice work|bien joue|beau boulot|bon boulot|super (boulot|son|lumiere|set)|t'?es (le meilleur|la meilleure|un boss)|c'?etait (enorme|mortel|super)|t'?as assure)")),
            (Intent.Confide, R(@"\b(between you and me|honestly i|i feel|i'?m (scared|lonely|not ok|struggling|homesick|sad)|i miss|i can'?t (cope|sleep)|my (girlfriend|boyfriend|partner|dad|mum|mom)|entre nous|j'?ai peur|je me sens|j'?en peux plus|je craque|ma (copine|meuf|mere)|mon (mec|copain|pere)|me manque|je dors plus)")),
            (Intent.Gossip, R(@"\b(did you (hear|see) (about|what)|don'?t tell|you know what [a-z]+ (did|said)|t'?as vu (ce que|comment)|il parait que|tu sais ce que|le dis a personne)")),
            (Intent.Complain, R(@"\b(this (sucks|is shit|is bullshit)|i hate|sick of|fed up|somebody should|no one told me|why (is|isn'?t) (there|my)|fait chier|ras le bol|c'?est (nul|de la merde|n'?importe quoi)|j'?en ai marre|fallait|personne m'?a dit)")),
            (Intent.Joke, R(@"\b(lol|haha|just kidding|joke|mdr|ptdr|je rigole|je deconne)\b")), (Intent.Bye, R(@"\b(bye|see you|see ya|later|catch you|good night|goodnight|a (plus|toute|tout a l'?heure|demain)|salut a toi|bonne nuit|ciao)\b")),
            (Intent.Ask, R(@"(\?|\b(where|when|what|who|which|can you|do you know|ou est|ou sont|quand|qui|tu sais|tu peux|c'?est quoi)\b)")), (Intent.Greet, R(@"\b(hi|hey|hello|morning|yo|evening|salut|bonjour|bonsoir|coucou|wesh|hola)\b")) };
        static Regex R(string s) => new Regex(s, RegexOptions.IgnoreCase | RegexOptions.Compiled);

        // sure: false when nothing gave it away. Then a noise is a better answer than a wrong one.
        public static Intent Guess(string words, out bool sure)
        {
            var s = Regex.Replace(Strip(words), @"\s+", " "); sure = true; foreach (var r in Rules) if (r.r.IsMatch(s)) return r.i; sure = false; return Intent.Ask;
        }
        static string Strip(string s) { var b = new StringBuilder(); foreach (char c in s.ToLowerInvariant().Replace('’', '\'').Normalize(NormalizationForm.FormD)) if (CharUnicodeInfo.GetUnicodeCategory(c) != UnicodeCategory.NonSpacingMark) b.Append(c); return b.ToString(); }
    }
}
