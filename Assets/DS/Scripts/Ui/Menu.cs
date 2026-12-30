using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace DS
{
    // The pages around the game: title, pause, settings, the form for a new musician, the diary. One on top of another; back closes the top one.
    public class Menu : MonoBehaviour
    {
        public static bool Open => pages.Count > 0; static readonly List<Action<RectTransform>> pages = new List<Action<RectTransform>>(); static readonly List<string> names = new List<string>(); static Menu it; RectTransform root; static bool held;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { pages.Clear(); names.Clear(); it = null; held = false; }
        internal static void Make(RectTransform menu) { it = menu.gameObject.AddComponent<Menu>(); it.root = menu; }

        // ---- the stack
        static void Push(string name, Action<RectTransform> draw) { if (names.Contains(name)) return; if (pages.Count == 0) { held = Tour.paused; if (Tour.world != null) Tour.paused = true; if (Phone.Up) Phone.Lower(); if (Talk.Open) Talk.End(); } pages.Add(draw); names.Add(name); Redraw(true); }
        public static void Back() { if (pages.Count == 0) return; string n = names[names.Count - 1]; if (n == "title" || n == "later") return; if (n == "create" && Create.Back()) return; if (n == "diary") { CloseDiary(); return; } Pop(); }
        static void Pop() { if (pages.Count == 0) return; pages.RemoveAt(pages.Count - 1); names.RemoveAt(names.Count - 1); if (pages.Count == 0) { K.Empty(it.root); Tour.paused = held; } else Redraw(true); Ev.Sound?.Invoke("paper"); }
        public static void CloseAll() { pages.Clear(); names.Clear(); Create.Close(); K.Empty(it.root); Tour.paused = false; }
        internal static void Redraw(bool fresh = false)
        {
            if (pages.Count == 0) return; string sel = EventSystem.current != null && EventSystem.current.currentSelectedGameObject != null ? EventSystem.current.currentSelectedGameObject.name : null; K.Empty(it.root); var page = K.Full(it.root, names[names.Count - 1]); pages[pages.Count - 1](page); if (fresh) it.StartCoroutine(In(K.Group(page))); if (Ui.pad) it.StartCoroutine(Pick(page, fresh ? null : sel));
        }
        static IEnumerator In(CanvasGroup g) { g.alpha = 0; for (float t = 0; t < 1 && g != null; t += Time.unscaledDeltaTime / .22f) { g.alpha = t; yield return null; } if (g != null) g.alpha = 1; }
        static IEnumerator Pick(RectTransform page, string name) { yield return null; if (page == null) yield break; var l = page.GetComponentsInChildren<Tap>().Where(t => t.interactable).ToList(); var s = l.FirstOrDefault(t => t.name == name) ?? l.FirstOrDefault(); if (s != null) EventSystem.current?.SetSelectedGameObject(s.gameObject); }
        static string T(string e, string f) => Say.T(e, f);
        static void Door(RectTransform r) { var i = K.Paint(K.Full(r, "door"), Color.white); i.sprite = K.Picture("door"); var f = i.gameObject.AddComponent<AspectRatioFitter>(); f.aspectMode = AspectRatioFitter.AspectMode.EnvelopeParent; f.aspectRatio = 16f / 9; }
        static void Dim(RectTransform r, float a) => K.Paint(K.Full(r, "dim"), Color.black.A(a)).raycastTarget = true;

        // ---- the day sheet on the dressing-room door is the menu
        public static void Title() => Push("title", r =>
        {
            Door(r); var p = new Paper(r, -r.rect.width * .10f, -6, 716, 1002, -1.1f); p.y = 40; p.Say("Day Sheet", K.Big, 132, Paper.Ink, -6, -4); p.Say(T("A tour, from the bunk to the bus call", "Une tournée, de la couchette au départ du bus"), K.PrintB, 23, Paper.Ink, 3); p.Say(T("Friday 12 March 2027. Paris, La Maroquinerie", "Vendredi 12 mars 2027. Paris, La Maroquinerie"), K.Print, 20, Paper.Grey, 16); p.Rule(4, 14);
            string saved = Ui.Saved?.Invoke(); if (saved != null) p.Entry("06:30", T("Carry on", "Reprendre"), saved, () => { Ev.Sound?.Invoke("paper"); CloseAll(); Hud.Black(); Ui.Fire(Ui.Said_.Continue); }); p.Entry(saved != null ? "06:45" : "06:30", T("New tour", "Nouvelle tournée"), T("Fill in the form, find your bunk", "Remplir la fiche, trouver sa couchette"), () => Create.Show()); p.Entry("07:00", T("Settings", "Réglages"), T("View, sound, language, how fast a day goes", "Vue, son, langue, vitesse de la journée"), Settings); p.Entry("07:15", T("Leave", "Partir"), T("Back to normal life", "Retour à la vie normale"), Leave);
            p.y += 12; p.Rule(1.5f, 16); p.Say("Notes", K.PrintB, 21, Paper.Ink, 5); foreach (var s in new[] { T("Everybody here has a life of their own. They will remember what you did today.", "Tout le monde ici a sa propre vie. On se souviendra de ce que tu as fait aujourd'hui."), T("Nobody expects you to be brilliant. You are expected at bus call.", "Personne ne te demande de briller. On t'attend au départ du bus."), T("Shoes off on the bus. This has not changed.", "Dans le bus, on enlève ses chaussures. Ça n'a pas changé.") }) p.Say(s, K.Print, 19.5f, Paper.Ink, 9);
            var n = K.Text(p.at, T("please READ this. N.", "à LIRE, svp. N."), K.Marker, 46, K.Hex("16181B"), 290, 890, 400, 60, TextAlignmentOptions.Right, false); n.overflowMode = TextOverflowModes.Overflow; n.rectTransform.localRotation = Quaternion.Euler(0, 0, 5); var l = K.Box(p.at, "language", 44, 926, 190, 44); K.Text(l, Say.french ? "English" : "Français", K.Print, 20, Paper.Grey, 14, 0, 170, 44, TextAlignmentOptions.Left, false); Paper.Mark(l, () => { Opt.french = !Opt.french; Opt.Save(); Redraw(); });
        });
        static void Leave() => Ui.Fire(Ui.Said_.Quit);

        public static void Pause() => Push("pause", r =>
        {
            Dim(r, .62f); var w = Tour.world; var p = new Paper(r, -r.rect.width * .20f, -4, 620, 868, -.8f); p.y = 42; p.Say(w != null ? M.Clock(w.t) : "00:00", K.Big, 124, Paper.Ink, -8, -3); p.Say(w != null ? $"{Words.Place(Tour.me.place)}, {w.show.venue}" : "", K.PrintB, 23, Paper.Ink, 3); var now = w?.sheet.Now(w.Minute, Tour.me); var next = w?.sheet.items.Where(i => i.title != "" && i.Start > w.Minute && i.Wants(Tour.me)).OrderBy(i => i.Start).FirstOrDefault(); if (now != null && now.title == "") now = null;
            p.Say(now != null ? T($"You should be at: {Words.Title(now)}, {Words.Place(now.place)}", $"Tu devrais être à : {Words.Title(now)}, {Words.Place(now.place)}") : next != null ? T($"Next for you: {Words.Title(next)}, {M.Clock(next.Start)}", $"Prochain rendez-vous : {Words.Title(next)}, {M.Clock(next.Start)}") : T("Nothing left but the bus", "Plus rien que le bus"), K.Print, 20, Paper.Grey, 16); p.Rule(4, 14); int m = w?.Minute ?? 0; string At(int d) => M.Clock(m + d);
            p.Entry(At(1), T("Back to it", "On y retourne"), null, Pop, 60); p.Entry(At(5), T("Settings", "Réglages"), null, Settings, 60); p.Entry(At(20), T("Save, and leave it there for today", "Sauvegarder et s'arrêter là"), null, () => { CloseAll(); Ui.Fire(Ui.Said_.SaveAndLeave); }, 60); p.Entry(At(60), T("Leave without saving", "Partir sans sauvegarder"), null, Leave, 60);
            p.y += 14; p.Rule(1.5f, 14); string Pad(string a, string b) => Ui.pad ? a : b; foreach (var (k, v) in new[] { (Pad("Up", "Tab"), T("your phone", "ton téléphone")), (Pad("A", "E"), T("use, sit, talk", "utiliser, s'asseoir, parler")), (Pad("Y", "G"), T("say hello on the way past", "dire bonjour en passant")), (Pad("R3", "V"), T("first person or shoulder", "vue subjective ou épaule")), (Pad("LB", "T"), T("let time pass", "laisser passer le temps")) }) { K.Text(p.at, k, K.PrintB, 19.5f, Paper.Ink, p.edge, p.y, 70, 28, TextAlignmentOptions.Left, false); K.Text(p.at, v, K.Print, 19.5f, Paper.Ink, p.edge + 76, p.y, 420, 28, TextAlignmentOptions.Left, false); p.y += 30; }
        });

        public static void Settings() => Push("settings", r =>
        {
            if (Tour.world == null) Door(r); else Dim(r, .62f); var p = new Paper(r, 0, 0, 980, 1010, .5f, 62); p.y = 36; p.Say(T("Settings", "Réglages"), K.Big, 78, Paper.Ink, 2, -3); p.Rule(4, 17);
            void Pick(string label, string[] o, int on, Action<int> set) { K.Text(p.at, label, K.Print, 21, Paper.Ink, p.edge, p.y, 306, 34, TextAlignmentOptions.Left, false); p.Choice(null, o, i => i == on, i => { set(i); Opt.Save(); Redraw(); }, 312, 0, 21); p.y -= 7; } string[] yes = { T("yes", "oui"), T("no", "non") };
            void Bar(string label, float v, Action<float> set, string read) { float y = p.y; p.Scale(label, v, x => { set(x); Opt.Save(); Redraw(); }); K.Text(p.at, read, K.Print, 19, Paper.Grey, p.edge + 656, y, 220, 34, TextAlignmentOptions.Left, false); }
            Pick(T("I see through", "Je vois par"), new[] { T("my own eyes", "mes yeux"), T("over the shoulder", "par-dessus l'épaule") }, Opt.first ? 0 : 1, i => Opt.first = i == 0); Bar(T("Field of view", "Champ de vision"), (Opt.fov - 45) / 50, v => Opt.fov = Mathf.Round(45 + v * 50), Opt.fov + "°"); Pick(T("Head moves when walking", "La tête bouge en marchant"), yes, Opt.headMove ? 0 : 1, i => Opt.headMove = i == 0); Pick(T("Language", "Langue"), new[] { "English", "Français" }, Opt.french ? 1 : 0, i => Opt.french = i == 1);
            Pick(T("Subtitles", "Sous-titres"), new[] { T("no", "non"), T("yes", "oui"), T("yes, and larger", "oui, plus grands") }, !Opt.subtitles ? 0 : Opt.textSize > 1.1f ? 2 : 1, i => { Opt.subtitles = i > 0; Opt.textSize = i == 2 ? 1.3f : 1; }); Pick(T("Translate what I don't speak", "Traduire ce que je ne parle pas"), yes, Opt.translate ? 0 : 1, i => Opt.translate = i == 0); Pick(T("In a conversation", "Dans une conversation"), new[] { T("silence is an answer", "le silence répond"), T("take all the time you need", "prendre son temps") }, Opt.patient ? 1 : 0, i => Opt.patient = i == 1);
            Pick(T("A day goes by", "La journée passe"), new[] { T("slowly", "lentement"), T("normally", "normalement"), T("quickly", "vite") }, Opt.speed < .8f ? 0 : Opt.speed > 1.3f ? 2 : 1, i => Opt.speed = i == 0 ? .6f : i == 1 ? 1 : 1.6f); if (!Res.browser) Pick(T("What people say comes from", "Ce que disent les gens vient"), new[] { T("a mind on this Mac", "d'un modèle sur ce Mac"), T("written lines", "de textes écrits") }, Opt.model ? 0 : 1, i => Opt.model = i == 0); if (!Res.browser) Pick(T("Picture", "Image"), new[] { T("light", "légère"), T("balanced", "équilibrée"), T("everything", "complète") }, Opt.picture, i => Opt.picture = i);
            p.y += 4; p.Rule(1.5f, 13); Bar(T("Volume", "Volume"), Opt.all, v => Opt.all = v, ""); if (!Res.browser) Bar(T("Voices", "Voix"), Opt.voices, v => Opt.voices = v, ""); Bar(T("Music", "Musique"), Opt.music, v => Opt.music = v, ""); Bar(T("The room", "La salle"), Opt.room, v => Opt.room = v, ""); Bar(T("Phone", "Téléphone"), Opt.phone, v => Opt.phone = v, "");
            var b = K.Box(p.at, "back", p.w - 62 - 190, 934, 200, 48); K.Text(b, T("Done", "Terminé"), K.PrintB, 25, Paper.Ink, 0, 0, 186, 48, TextAlignmentOptions.Right, false); Paper.Mark(b, Back);
        });

        internal static void Form(Action<RectTransform> draw) => Push("create", draw);
        internal static void Finish(Person p, string band) { CloseAll(); Hud.Black(); Ui.Fire(p, band, Create.Love); }

        // ---- the end of the day
        public static void Diary(World w, Person me) { var d = DS.Diary.Write(w, me); Push("diary", r => { Dim(r, .82f); d.Draw(r, CloseDiary); }); }
        // ---- October. A last sheet on a last door.
        public static void Later(Road road, bool stay = true) => Push("later", r =>
        {
            Dim(r, .9f); var l = Endings.Of(road); string P(Duo d) => d.In(Say.french); float w = 1560, col = (w - 130 - 60) / 2; var p = new Paper(r, 0, 0, w, 1030, -.35f, 65); p.y = 30; p.Say(T("October", "Octobre"), K.Big, 96, Paper.Ink, -10, -4); p.Say(T("Where everybody is now", "Où en est tout le monde"), K.PrintB, 22, Paper.Grey, 10); p.Rule(4, 14); float top = p.y; int half = (l.Count + 1) / 2;
            for (int c = 0; c < 2; c++)
            {
                float y = top; foreach (var x in l.Skip(c * half).Take(half))
                {
                    float left = p.edge + c * (col + 60); var n = K.Text(p.at, x.who.Short, K.PrintB, 22, Paper.Ink, left, y, 130, 30, TextAlignmentOptions.Left, false); var t = K.Text(p.at, P(x.line), K.Print, 20.5f, Paper.Ink, left + 112, y + 1, col - 112, 0); y += Mathf.Max(30, t.rectTransform.sizeDelta.y) + 3;
                    if (x.close != 1 && x.close != 0) { var h = K.Text(p.at, x.close > 1 ? T("You two still write. Mostly at three in the morning.", "Vous vous écrivez encore. Surtout à trois heures du matin.") : T("You'd both cross the road.", "Vous changeriez de trottoir, tous les deux."), K.Pen, 26, Paper.Ball, left + 112, y - 4, col - 112, 0); y += h.rectTransform.sizeDelta.y; } y += 13;
                }
                p.y = Mathf.Max(p.y, y);
            }
            p.y = Mathf.Max(p.y + 4, 800); p.Rule(1.5f, 12); p.Say(P(Endings.You(road)), K.Pen, 32, Paper.Ball, 4); p.Say(P(Endings.Next(road)), K.Print, 21, Paper.Ink, 0);
            void B(string s, float x, Action did) { var b = K.Box(p.at, s, x, p.h - 62, 250, 44); K.Text(b, s, K.PrintB, 21, Paper.Ink, 0, 0, 250, 44, TextAlignmentOptions.Center, false); Paper.Mark(b, did); } if (stay) B(T("Stay at home a while", "Rester un peu à la maison"), w - 65 - 520, Pop); B(T("Back to the door", "Retour à la porte"), w - 65 - 250, () => { CloseAll(); Title(); });
        });
        static void CloseDiary() { if (pages.Count == 0) return; Pop(); Ui.Fire(Ui.Said_.DiaryClosed); }
        internal static Coroutine Run(IEnumerator e) => it.StartCoroutine(e);
    }
}
