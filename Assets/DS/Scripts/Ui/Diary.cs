using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // Two pages of a school notebook, written in the bunk. It tells the day the way it felt. It never counts anything.
    public class Diary
    {
        public string left = "", right = "", title = "", photo; static string T(string e, string f) => Say.T(e, f);

        // What other people kept of you today, and how that looks from where you lie. You were not told; you noticed.
        static readonly (string key, string en, string fr)[] felt =
        {
            ("introduced themselves twice", "Introduced myself to {0}. Again. The face said it all.", "J'ai donné mon prénom à {0}. Pour la deuxième fois. Son visage a tout dit."), ("introduced themselves", "Met {0} properly. A name and a handshake, thirty seconds. Why don't I always do that.", "J'ai fait la connaissance de {0}. Un prénom, une main serrée, trente secondes. Pourquoi je fais pas ça tout le temps."),
            ("snapped at me", "I snapped at {0}. It was about something else. It's always about something else.", "J'ai mal parlé à {0}. C'était pour autre chose. C'est toujours pour autre chose."), ("walked past", "{0} looked through me today like I was part of the wall. I walked past this morning. I know I did.", "Pour {0}, aujourd'hui, je faisais partie des meubles. Ce matin, pas un mot de ma part. Je le sais."),
            ("offered a hand", "Carried something heavy with {0}. We didn't really talk. We nod at each other now.", "Porté un truc lourd avec {0}. On a pas vraiment parlé. Maintenant on se fait un signe de tête."), ("said thank you", "Said thank you to {0}. Saw something move in that face.", "J'ai dit merci à {0}. J'ai vu quelque chose bouger sur son visage."), ("made me laugh", "Made {0} laugh. That one goes in the box of good things.", "J'ai fait rire {0}. Ça, ça va dans la boîte des bons trucs."),
            ("joke", "Tried a joke on {0}. I can still hear the silence.", "J'ai tenté une blague avec {0}. J'entends encore le silence."), ("noticed I wasn't great", "{0} isn't doing well. I asked. I think it was good that I asked.", "{0} va pas fort. J'ai demandé. Je crois que j'ai bien fait de demander."), ("apologised, and meant it", "Said sorry to {0}. It weighed a ton and took ten seconds.", "J'ai demandé pardon à {0}. Ça pesait une tonne et ça a pris dix secondes."), ("apologised too early", "Said sorry to {0} too soon. It's still there.", "J'ai demandé pardon à {0} trop tôt. C'est encore là."),
            ("opened up to me", "Told {0} more than I had planned to. Slept on it already, feels all right.", "J'en ai dit plus à {0} que prévu. Finalement ça va."), ("told me a lot", "Told {0} half my life. We'd known each other for eight minutes.", "J'ai raconté la moitié de ma vie à {0}. On se connaissait depuis huit minutes."), ("complained", "Moaned at {0}, who was working and had been up since eight. Well done me.", "Je me suis plaint à {0}, qui bossait et était debout depuis huit heures. Bravo."), ("kind about my work", "Told {0} the work was good, because it was.", "J'ai dit à {0} que c'était du bon boulot. Parce que c'en était."), ("behind their back", "Said something about someone to {0}. It will come back. It always does.", "J'ai parlé de quelqu'un dans son dos avec {0}. Ça reviendra. Ça revient toujours."), ("asked me along", "Asked {0} to come along.", "J'ai proposé à {0} de venir."),
        };
        static string Felt(Memo m, Person o) { foreach (var (k, e, f) in felt) if (m.what.Contains(k)) return string.Format(T(e, f), o.Short); return null; }

        public static Diary Write(World w, Person me)
        {
            // At five in the morning the tour already stands in the next city; the page is still about the one before.
            var road = Tour.road; bool dawn = road != null && road.Day > 1 && w.Minute >= 300 && w.Minute < 540; var day = dawn ? road.Passed : null; string city = day != null ? day.In(Say.french) : w.show.city, date = day != null ? day.date.ToString("dddd d MMMM", new System.Globalization.CultureInfo(Say.french ? "fr-FR" : "en-GB")) : App.Date(true);
            var d = new Diary { title = city + ". " + App.Cap(date), photo = Pocket.photos.LastOrDefault() }; int from = w.Day * 1440 + 300 - (dawn ? 1440 : 0), n = w.t; var a = new StringBuilder(); var b = new StringBuilder(); var rng = new System.Random(w.t); string P(params string[] s) => s[rng.Next(s.Length)]; string stop = dawn ? road.Stop.In(Say.french) : (Pocket.next != null && Pocket.next.Count > 0 ? Pocket.next[0].city : "Cologne");
            // the morning
            bool carried = me.memory.Any(m => m.t >= from && m.what.Contains("load")) || w.people.Values.Any(o => o.memory.Any(m => m.who == me.id && m.t >= from && m.what.Contains("offered a hand"))); a.Append(carried ? T("Woke up in a street I had to look up. Helped with the stairs. My arms are longer now.", "Réveil dans une rue dont j'ai dû chercher le nom. J'ai aidé dans l'escalier. J'ai les bras plus longs qu'hier.") : P(T("Woke up in a street I had to look up on the phone. Load-in was done without me. Again.", "Réveil dans une rue dont j'ai dû chercher le nom sur le téléphone. Le load-in s'est fait sans moi. Encore."), T($"Curtain, dark, that second where you could be anywhere. {city}, says the phone. Everybody else had been carrying things for an hour.", $"Rideau, noir, cette seconde où tu pourrais être n'importe où. {city}, dit le téléphone. Les autres portaient des trucs depuis une heure.")));
            // people, the ones that stayed with me: the best, then the worst
            var kept = w.people.Values.Where(o => !o.isPlayer).SelectMany(o => o.memory.Where(m => m.who == me.id && m.t >= from && !m.told).Select(m => (o, m))).OrderByDescending(x => x.m.weight).ToList(); var seen = new HashSet<string>(); int good = 0, bad = 0; foreach (var (o, m) in kept) { bool g = m.tone > 0; if (seen.Contains(o.id) || (g ? good : bad) >= 2 || !Words.Knows(me, o) && !g) continue; var s = Felt(m, o); if (s == null) continue; seen.Add(o.id); if (g) good++; else bad++; a.Append("\n\n").Append(s); }
            if (good + bad == 0) a.Append("\n\n").Append(T("Didn't really talk to anybody. Nobody asked why, which is either nice or the opposite.", "J'ai parlé à personne, en fait. Personne a demandé pourquoi. C'est soit sympa, soit l'inverse."));
            // what I heard about the others
            foreach (var l in w.chronicle.Skip(Math.Max(0, w.chronicle.Count - 60)).Where(l => l.Length > 7 && !l.Contains(me.Short + " ")).GroupBy(l => l.Substring(7)).Select(g => g.Last()).OrderBy(_ => rng.Next()).Take(2)) { string s = Words.French(l.Substring(7)); a.Append("\n\n").Append(P(T("I hear ", "Il paraît que "), T("Apparently ", "Apparemment "))).Append(s); }

            // the show, told by the body
            var set = w.sheet.Get("set"); if (set != null && w.Minute > set.End) b.Append(me.mood > .6f ? P(T("The show. Third song, the whole pit went up at the same time and I forgot what my hands were doing, and they did it anyway. That. That's what it is for.", "Le concert. Au troisième morceau, toute la fosse a sauté en même temps, j'ai oublié ce que faisaient mes mains et elles l'ont fait quand même. C'est pour ça. C'est pour ça qu'on est là."), T("Good one tonight. People singing the bit we nearly cut from the record.", "Un bon, ce soir. Les gens chantaient le passage qu'on a failli couper du disque.")) : me.mood > .4f ? T("The show was fine. Four hundred people had a good evening. I counted bars. It happens.", "Le concert, ça allait. Quatre cents personnes ont passé une bonne soirée. Moi j'ai compté les mesures. Ça arrive.") : T("Played like somebody behind glass. Nobody saw. That's almost worse.", "J'ai joué comme derrière une vitre. Personne l'a vu. C'est presque pire.")).Append("\n\n");
            // home
            if (me.home.partner != null) { string p = me.home.partner; bool called = me.home.lastCall >= from; float q = me.home.partnerMood; b.Append(q > .62f ? (called ? T($"Called {p}. We talked about nothing for ten minutes. It was the best nothing of the week.", $"J'ai appelé {p}. On a parlé de rien pendant dix minutes. Le meilleur rien de la semaine.") : T($"{p} is all right with me, I think. I should call when there is no reason to.", $"Avec {p} ça va, je crois. Je devrais appeler quand j'ai aucune raison d'appeler.")) : q > .35f ? T($"{p} says it's fine. It was a short fine.", $"{p} dit que ça va. C'était un « ça va » court.") : T($"{p} is angry, and is right. I keep writing \"tomorrow\".", $"{p} m'en veut, à raison. J'écris « demain » tous les jours.")).Append("\n\n"); }
            var owe = Pocket.threads.Where(t => !t.group && t.id != "partner" && t.id != "bank" && t.Owes).Select(t => t.name).Take(2).ToList(); if (owe.Count > 0) b.Append(T($"Still haven't answered {string.Join(" or ", owe)}.", $"J'ai toujours pas répondu à {string.Join(" ni à ", owe)}.")).Append("\n\n");
            // the body, one line
            string sore = me.body.voice < .6f && me.role == Role.Vocals ? T("The voice is down to a thread.", "La voix ne tient plus qu'à un fil.") : me.body.hands < .6f ? T("Right hand won't close all the way.", "La main droite se ferme plus tout à fait.") : me.body.ears < .75f ? T("The ringing is on time tonight.", "Le sifflement est à l'heure, ce soir.") : me[Need.Food] > .7f ? T("Hungry. The pizza was gone.", "J'ai faim. Y avait plus de pizza.") : me[Need.Wash] < .3f ? T("Had an actual shower with actual hot water.", "J'ai eu une vraie douche, avec de l'eau vraiment chaude.") : null; if (sore != null) b.Append(sore).Append("\n\n"); if (me.mood < .3f) b.Append(T("Heavy day. I'll tell someone tomorrow. Nadia said to come by, no agenda.", "Journée lourde. Demain j'en parle à quelqu'un. Nadia a dit de passer, comme ça.")).Append("\n\n");
            b.Append(T($"The engine is running. {stop} tomorrow. Somebody is eating crisps in the dark.", $"Le moteur tourne. Demain, {stop}. Quelqu'un mange des chips dans le noir.")); d.left = a.ToString(); d.right = b.ToString(); return d;
        }

        // ---- the notebook. Words are 64 pixels apart on a page 1920 high.
        public void Draw(RectTransform r, Action done)
        {
            const float h = 1010, w = h * 1408 / 1920, u = h * 64 / 1920; var book = K.Pin(r, "book", .5f, .5f, 0, 4, w * 2, h); book.localRotation = Quaternion.Euler(0, 0, -.6f); K.Art(book, "soft", Color.black, -190, -120, w * 2 + 380, h + 300); K.Art(book, "seyes_left", Color.white, 0, 0, w, h); K.Art(book, "seyes", Color.white, w, 0, w, h);
            var t = Hand(book, title, 38, 4 * u + 12, 0, w - 5 * u); Sit(t, u, 3); K.Fill(book, Paper.Ball.A(.75f), 4 * u + 12, 3.5f * u + 5, Mathf.Min(K.Wide(t) + 6, w - 5 * u), 2.2f).rectTransform.localRotation = Quaternion.Euler(0, 0, .5f); var a = Hand(book, left, 30, 4 * u + 10, 0, w - 5 * u + 4); Sit(a, u, 5); float px = 0; Texture2D pic = photo != null ? AppPhotos.Load(photo) : null;
            if (pic != null) { float pw = w - 7 * u, ph = pw * pic.height / pic.width; var f = K.Box(book, "photo", w + 4.4f * u, 1.5f * u, pw, ph); f.localRotation = Quaternion.Euler(0, 0, 1.7f); K.Fill(f, K.Hex("F4F5F5"), -9, -9, pw + 18, ph + 18); var im = K.Box(f, "print", 0, 0, pw, ph).gameObject.AddComponent<RawImage>(); im.texture = pic; im.raycastTarget = false; K.Art(f, "tape", Color.white, pw / 2 - 60, -24, 120, 32); px = Mathf.Ceil((ph + 1.8f * u) / u); }
            var b = Hand(book, right, 30, w + 4 * u + 10, 0, w - 5 * u + 4); Sit(b, u, (int)Mathf.Max(3, px + 3)); var go = K.Box(book, "sleep", w * 2 - 270, h - 1.55f * u - 14, 230, 48); var gt = K.Text(go, T("Close it, and sleep", "Refermer, et dormir"), K.Print, 21, Paper.Grey, 0, 0, 230, 48, TextAlignmentOptions.Center, false); Paper.Mark(go, done); if (!shown) { shown = true; Menu.Run(Write(a, b)); }
        }
        bool shown;
        static TextMeshProUGUI Hand(Transform p, string s, float size, float x, float y, float w) { var t = K.Text(p, s, K.Pen, size, Paper.Ball, x, y, w, 900); t.paragraphSpacing = 0; return t; }
        // Handwriting sits on the lines of the page: the line height is set to the ruling, the first baseline to a line.
        static void Sit(TextMeshProUGUI t, float u, int line) { var f = t.font.faceInfo; float s = t.fontSize / f.pointSize * f.scale; t.lineSpacing = (u - f.lineHeight * s) / (t.fontSize * .01f); float baseline = f.ascentLine * s; t.rectTransform.anchoredPosition = new Vector2(t.rectTransform.anchoredPosition.x, -((line - .5f) * u - baseline)); }
        static IEnumerator Write(TMP_Text a, TMP_Text b) { a.maxVisibleCharacters = b.maxVisibleCharacters = 0; foreach (var t in new[] { a, b }) { float n = 0; while (t != null && n < t.text.Length) { n += Time.unscaledDeltaTime * (UnityEngine.InputSystem.Mouse.current != null && UnityEngine.InputSystem.Mouse.current.leftButton.isPressed ? 900 : 95); t.maxVisibleCharacters = (int)n; yield return null; } if (t != null) t.maxVisibleCharacters = 99999; } }
    }
}
