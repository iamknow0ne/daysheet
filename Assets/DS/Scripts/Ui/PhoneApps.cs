using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // One page of the phone. Draw builds it from nothing; that happens when something changed, never every frame.
    public abstract class App
    {
        internal Phone ph; internal RectTransform at; internal ScrollRect scroll; internal bool keepScroll = true, typing; protected const float W = Phone.W, H = Phone.H, Edge = 20; protected Skin S => ph.s; protected static World Wd => Tour.world; protected static Person Me => Tour.me; protected static string T(string e, string f) => Say.T(e, f);
        public virtual bool Glass => false; public abstract void Draw(); public virtual void Tick() { } public virtual void Minute() { } public virtual bool Back() => false;

        protected void Ground(Color c) { K.Paint(K.Full(at, "ground"), c); }
        // A page's name, large, with room above it for the clock. Pages inside an app get an arrow back instead.
        protected float Head(string title, bool inner = false, string sub = null)
        {
            if (inner)
            {
                var b = K.Box(at, "back", 6, 52, 44, 44); K.Icon(b, "back", 24, S.ink, 9, 10); K.Press(b, () => ph.Back(), S.lift, 22); K.Text(at, title, K.OsB, 18, S.ink, 52, sub == null ? 62 : 54, W - 110, 24, TextAlignmentOptions.Left, false); if (sub != null) K.Text(at, sub, K.Os, 13, S.soft, 52, 76, W - 110, 18, TextAlignmentOptions.Left, false); return 104;
            }
            K.Text(at, title, K.OsB, 31, S.ink, Edge, 56, W - 90, 40, TextAlignmentOptions.Left, false); return 106;
        }
        protected Col Body(float top, float bottom = 28) { scroll = K.Scroll(at, 0, top, W, H - top - bottom, out var inside); return new Col(inside, Edge, 4, W - Edge * 2) { ink = S.ink, soft = S.soft }; }
        protected void Fit(Col c, float more = 24) => c.at.sizeDelta = new Vector2(W, c.y + more);
        protected Tap Line(Col c, float h, Action did, out RectTransform r) { r = c.Row(h, Edge); return K.Press(r, did, S.lift.A(.8f)); }

        static readonly Color[] tones = { K.Hex("5B6470"), K.Hex("6E5B4C"), K.Hex("4C6457"), K.Hex("6B4E5C"), K.Hex("4B5A7A"), K.Hex("6F653C") };
        protected void Face(Transform p, string id, float x, float y, float d)
        {
            var r = K.Box(p, "face", x, y, d, d); K.Paint(r, tones[Mathf.Abs(id.Aggregate(7, (a, c) => a * 31 + c)) % tones.Length], d / 2); var pic = Phone.Portrait?.Invoke(id);
            if (pic != null) { r.gameObject.AddComponent<Mask>(); var i = K.Full(r, "photo").gameObject.AddComponent<RawImage>(); i.texture = pic; i.raycastTarget = false; return; }
            var t = Pocket.threads.FirstOrDefault(q => q.id == id); if (t != null && t.group) { K.Icon(r, "group", d * .56f, Color.white.A(.92f), d * .22f, d * .2f); return; } if (id == "bank") { K.Icon(r, "bank", d * .5f, Color.white.A(.92f), d * .25f, d * .25f); return; }
            string n = Pocket.NameOf(id); K.Text(r, n.Length > 0 ? n.Substring(0, 1).ToUpper() : "?", K.OsB, d * .42f, Color.white.A(.95f), 0, 0, d, d, TextAlignmentOptions.Center, false);
        }
        protected void Badge(Transform p, int n, float right, float y) { if (n <= 0) return; float w = n > 9 ? 27 : 20; var b = K.Box(p, "count", right - w, y, w, 20); K.Paint(b, K.Red, 10); K.Text(b, n > 99 ? "99" : n.ToString(), K.OsB, 13, Color.white, 0, 0, w, 20, TextAlignmentOptions.Center, false); }

        // "09:12", "Yesterday", "Tuesday": how phones speak about time
        protected static string When(int t) { int d = Phone.Now / 1440 - t / 1440; return d <= 0 ? M.Clock(t) : d == 1 ? T("Yesterday", "Hier") : d < 7 ? T($"{d} days ago", $"Il y a {d} jours") : T("Last week", "La semaine dernière"); }
        internal static string Date(bool longer) { var d = new DateTime(2027, 3, 12); if (Wd?.show != null && DateTime.TryParse(Wd.show.date, System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.None, out var x)) d = x; if (Wd != null && Wd.Minute >= 1440) d = d.AddDays(1); return d.ToString(longer ? "dddd d MMMM" : "ddd d MMM", new System.Globalization.CultureInfo(Say.french ? "fr-FR" : "en-GB")); }
        internal static string Cap(string s) => string.IsNullOrEmpty(s) ? s : char.ToUpper(s[0]) + s.Substring(1);
        internal static string In(int minutes) { if (minutes <= 0) return T("now", "maintenant"); int h = minutes / 60, m = minutes % 60; return h == 0 ? T($"in {m} min", $"dans {m} min") : m == 0 ? T($"in {h} h", $"dans {h} h") : T($"in {h} h {m:00}", $"dans {h} h {m:00}"); }
    }

    // What the night left behind.
    public class AppLock : App
    {
        public override bool Glass => true;
        public override void Draw()
        {
            keepScroll = true; K.Art(at, "night", Color.white, 0, 0, W, H); K.Fill(at, Color.black.A(.12f), 0, 0, W, H); var all = K.Box(at, "open", 0, 0, W, H); K.Press(all, ph.Unlock, Color.clear).quiet = true;
            K.Text(at, M.Clock(Phone.Now), K.OsB, 86, Color.white, 0, 86, W, 96, TextAlignmentOptions.Center, false); K.Text(at, Cap(Date(true)), K.Os, 19, Color.white.A(.9f), 0, 182, W, 26, TextAlignmentOptions.Center, false);
            var l = Pocket.notices.OrderByDescending(n => n.t).ToList(); if (l.Count == 0) { K.Text(at, T("Nothing. Nobody.", "Rien. Personne."), K.Os, 16, Color.white.A(.55f), 0, 300, W, 24, TextAlignmentOptions.Center, false); Foot(); return; }
            // one stack per conversation, newest first
            var stacks = new List<List<Ping>>(); foreach (var n in l) { var s = stacks.FirstOrDefault(q => q[0].app == n.app && q[0].thread == n.thread && (n.thread != null || n.title == q[0].title)); if (s == null) stacks.Add(new List<Ping> { n }); else s.Add(n); }
            scroll = K.Scroll(at, 0, 236, W, H - 236 - 84, out var inside); var c = new Col(inside, 12, 0, W - 24);
            foreach (var s in stacks)
            {
                var n = s[0]; float tw = c.w - 78; var probe = K.Text(c.at, n.text, K.Os, 16, Color.white.A(.9f), 0, 0, tw); float th = Mathf.Min(K.High(probe, tw), 62), h = 34 + th + (s.Count > 1 ? 22 : 0) + 12; var r = c.Row(h); if (s.Count > 1) { K.Fill(r, new Color(.13f, .15f, .19f, .55f), 9, 8, c.w - 18, h, 16); }
                K.Fill(r, new Color(.085f, .10f, .13f, .86f), 0, 0, c.w, h, 17); K.Press(r, () => { if (Phone.battery <= 0) return; if (n.thread != null) ph.OpenThread(n.thread); else ph.Open(n.app); }, Color.white.A(.1f), 17); probe.transform.SetParent(r, false); probe.rectTransform.anchoredPosition = new Vector2(62, -33); probe.rectTransform.sizeDelta = new Vector2(tw, th); probe.overflowMode = TextOverflowModes.Ellipsis;
                if (n.thread != null) Face(r, n.thread, 14, 14, 36); else { K.Icon(r, n.app == "sheet" ? "sheet" : "phone", 24, n.app == "sheet" ? K.Yellow : Color.white, 20, 18); }
                K.Text(r, n.title, K.OsB, 16, Color.white, 62, 11, c.w - 62 - 86, 21, TextAlignmentOptions.Left, false); K.Text(r, When(n.t), K.Os, 13, Color.white.A(.6f), c.w - 90, 12, 76, 19, TextAlignmentOptions.Right, false);
                if (s.Count > 1) K.Text(r, T($"and {s.Count - 1} more before that", $"et {s.Count - 1} avant ça"), K.Os, 13.5f, Color.white.A(.6f), 62, 33 + th + 3, 240, 18, TextAlignmentOptions.Left, false); c.Gap(s.Count > 1 ? 15 : 8);
            }
            c.at.sizeDelta = new Vector2(W, c.y + 10); Foot();
        }
        void Foot() { var b = K.Box(at, "camera", W - 74, H - 80, 50, 50); K.Paint(b, new Color(.085f, .10f, .13f, .7f), 25); K.Icon(b, "camera", 23, Color.white, 13.5f, 13); K.Press(b, () => ph.Open("photos", a => ((AppPhotos)a).lens = true), Color.white.A(.2f), 25); K.Text(at, T("Press to unlock", "Appuie pour déverrouiller"), K.Os, 14, Color.white.A(.55f), 60, H - 52, W - 120, 20, TextAlignmentOptions.Center, false); if (Phone.charging) K.Text(at, T($"Charging, {Mathf.RoundToInt(Phone.battery * 100)}%", $"En charge, {Mathf.RoundToInt(Phone.battery * 100)} %"), K.Os, 14, K.Green, 24, H - 66, 160, 20); }
        internal static string Short(string s, int n) => s.Length <= n ? s : s.Substring(0, n - 1).TrimEnd() + "…";
        public override void Minute() => ph.Redraw();
    }

    public class AppHome : App
    {
        public override bool Glass => true;
        static readonly (string id, string en, string fr, string tone)[] apps = { ("messages", "Messages", "Messages", "2E7D5B"), ("sheet", "Day Sheet", "Day Sheet", "F2E22E"), ("map", "Map", "Plan", "3569B8"), ("calls", "Calls", "Appels", "3E8E41"), ("photos", "Photos", "Photos", "B8487A"), ("music", "Music", "Musique", "7A3F2B"), ("bank", "Bank", "Banque", "26415E"), ("settings", "Settings", "Réglages", "5A6167") };
        public override void Draw()
        {
            K.Art(at, "night", Color.white, 0, 0, W, H); K.Fill(at, Color.black.A(.2f), 0, 0, W, H); K.Text(at, M.Clock(Phone.Now), K.OsB, 58, Color.white, 26, 64, 220, 66, TextAlignmentOptions.Left, false); K.Text(at, Cap(Date(true)), K.Os, 17, Color.white.A(.85f), 28, 130, 260, 24, TextAlignmentOptions.Left, false);
            // the next thing you have to be at, the only widget anybody on tour keeps
            var next = Wd?.sheet?.items.Where(i => i.title != "" && i.Wants(Me) && ph.StartOf(i) + i.dur > Wd.Minute).OrderBy(ph.StartOf).FirstOrDefault(); if (next != null)
            {
                var r = K.Box(at, "next", 16, 176, W - 32, 92); K.Paint(r, new Color(.085f, .10f, .13f, .82f), 18); K.Fill(r, K.Yellow, 16, 18, 5, 56); int st = ph.StartOf(next); K.Text(r, $"{M.Clock(st)}  {Words.Title(next)}", K.OsB, 21, Color.white, 34, 17, W - 90, 28, TextAlignmentOptions.Left, false); K.Text(r, Words.Place(next.place) + ", " + (st <= Wd.Minute ? T("now", "maintenant") : In(st - Wd.Minute)), K.Os, 16, Color.white.A(.78f), 34, 47, W - 90, 24, TextAlignmentOptions.Left, false); K.Press(r, () => ph.Open("sheet"), Color.white.A(.1f), 18);
            }
            const float cw = (W - 32) / 4f; for (int i = 0; i < apps.Length; i++)
            {
                var a = apps[i]; float x = 16 + i % 4 * cw, y = 560 + i / 4 * 112; var r = K.Box(at, a.id, x, y, cw, 104); float px = (cw - 62) / 2; K.Fill(r, K.Hex(a.tone), px, 6, 62, 62, 14); K.Icon(r, a.id, 34, a.id == "sheet" ? K.Hex("14181B") : Color.white, px + 14, 20); K.Text(r, T(a.en, a.fr), K.Os, 13.5f, Color.white, -4, 73, cw + 8, 20, TextAlignmentOptions.Center, false); K.Press(r, () => ph.Open(a.id), Color.white.A(.16f), 18);
                Badge(r, a.id == "messages" ? Pocket.threads.Sum(t => t.Unread) : a.id == "calls" ? Pocket.calls.Count(c => c.missed) : Pocket.notices.Count(n => n.app == a.id), px + 70, 0);
            }
        }
        public override void Minute() => ph.Redraw();
    }

    public class AppMessages : App
    {
        public Thread open; readonly List<Image> dots = new List<Image>(); string draft = "";
        public override bool Back() { if (open == null) return false; open = null; draft = ""; return true; }
        public override void Draw() { dots.Clear(); if (open == null) List(); else Talk(); }

        void List()
        {
            Ground(S.bg); keepScroll = true; int un = Pocket.threads.Sum(t => t.Unread); var c = Body(Head("Messages")); if (!Phone.Online) Offline(c);
            foreach (var t in Pocket.threads.Where(t => t.all.Count > 0).OrderByDescending(t => t.Last.t))
            {
                Line(c, 78, () => { open = t; ph.Redraw(true); }, out var r); bool n = t.Unread > 0; Face(r, t.id, Edge, 13, 52); var m = t.Last; string pre = m.mine ? T("You: ", "Toi : ") : t.group ? Pocket.NameOf(Pocket.Sender(m.from)) + ": " : "";
                K.Text(r, t.name, K.OsB, 17.5f, S.ink, 86, 15, W - 86 - 104, 23, TextAlignmentOptions.Left, false); K.Text(r, When(m.t), K.Os, 13.5f, n ? S.ink : S.soft, W - 114, 16, 94, 20, TextAlignmentOptions.Right, false); if (t.typing) K.Text(r, T("writing…", "écrit…"), K.Os, 15.5f, K.Green, 86, 40, 200, 22, TextAlignmentOptions.Left, false); else K.Text(r, pre + m.text.Replace('\n', ' '), n ? K.OsB : K.Os, 15.5f, n ? S.ink : S.soft, 86, 40, W - 86 - (n ? 60 : 30), 22, TextAlignmentOptions.Left, false); Badge(r, t.Unread, W - Edge, 41); K.Fill(r, S.line, 86, 77, W - 86, 1);
            }
            Fit(c);
        }
        void Offline(Col c) { var r = c.Row(38, 0); K.Text(r, Phone.plane ? T("Plane mode. Nothing comes in.", "Mode avion. Rien n'arrive.") : T("No signal down here. What you send will wait.", "Pas de réseau ici. Tes messages attendront."), K.Os, 14.5f, S.dark ? K.Orange : K.Hex("B5480A"), 0, 6, W - 40, 24, TextAlignmentOptions.Left, false); }

        void Talk()
        {
            Ground(S.bg); keepScroll = false; Phone.Read(open); var rep = open.all.LastOrDefault(); var sug = Phone.Suggest != null ? Phone.Suggest(open) : null; if (sug == null || sug.Count == 0) { var l = rep != null && !rep.mine ? (rep.replies != null && rep.replies.Length > 0 ? rep.replies.ToList() : PhoneStory.Suggest(open.id)) : new List<string>(); if (Phone.Suggest != null) l.Clear(); sug = l.Take(3).Select(q => (q, false, (Action)null)).ToList(); }
            float foot = 28 + 58, y = H - foot; string sub = open.group ? open.about : !Phone.Online ? T("Last seen unknown", "Dernière connexion inconnue") : open.typing ? T("writing…", "écrit…") : null; float top = Head(open.name, true, sub); if (!open.group && open.id != "bank") { var cb = K.Box(at, "call", W - 56, 52, 44, 44); K.Icon(cb, "calls", 21, S.ink, 11, 12); K.Press(cb, () => ph.CallUp(open.id), S.lift, 22); } K.Fill(at, S.line, 0, top - 1, W, 1);
            // what you could say
            for (int i = sug.Count - 1; i >= 0; i--)
            {
                var (txt, call, did) = sug[i]; var t = K.Text(at, txt, K.Os, txt.Length > 90 ? 15 : 16, S.ink, 0, 0, 306, 0); float tw = Mathf.Min(txt.Length > 90 ? 306 : 268, K.Wide(t)), th = Mathf.Min(K.High(t, tw + 2), 130), bh = th + 17; y -= bh + 7; var b = K.Box(at, "say", W - Edge - tw - 30, y, tw + 30, bh); t.transform.SetParent(b, false); t.rectTransform.anchoredPosition = new Vector2(15, -8); t.rectTransform.sizeDelta = new Vector2(tw + 2, th); t.overflowMode = TextOverflowModes.Ellipsis; K.Ring(b, S.dark ? K.Hex("5E666B") : K.Hex("9AA3A8"), 0, 0, tw + 30, bh, Mathf.Min(18, bh / 2), 1.3f); K.Press(b, () => { if (did != null) did(); else ph.Send(open, txt); }, S.lift, Mathf.Min(18, bh / 2));
            }
            if (sug.Count > 0) y -= 6;
            var pen = K.Box(at, "write", 12, H - foot + 6, W - 24, 46); K.Paint(pen, S.dark ? S.lift : Color.white, 23); if (!S.dark) K.Ring(pen, S.line, 0, 0, W - 24, 46, 23, 1.2f); var send = K.Box(pen, "send", W - 24 - 44, 2, 42, 42); var inp = K.Input(pen, 18, 6, W - 24 - 70, 34, K.Os, 16.5f, S.ink, S.soft, Phone.Online ? T("Write…", "Écrire…") : T("Will go when there is signal", "Partira quand il y aura du réseau"), draft, v => { draft = ""; ph.Send(open, v); }, v => draft = v); if (typing) ph.StartCoroutine(Again(inp)); K.Icon(send, "send", 21, S.ink, 11, 10); K.Press(send, () => { var v = inp.text; draft = ""; ph.Send(open, v); }, S.lift, 21);

            scroll = K.Scroll(at, 0, top, W, y - top, out var inside); var c = new Col(inside, 0, 14, W) { ink = S.ink, soft = S.soft }; Sms prev = null; int un = open.all.Count;
            foreach (var m in open.all)
            {
                if (prev == null || m.t - prev.t > 75 || m.t / 1440 != prev.t / 1440) { if (prev != null) c.Gap(10); int d = Phone.Now / 1440 - m.t / 1440; K.Text(c.at, (d > 0 ? When(m.t) + " " : "") + M.Clock(m.t), K.Os, 13, S.soft, 0, c.y, W, 20, TextAlignmentOptions.Center, false); c.Gap(27); prev = null; }
                string who = Pocket.Sender(m.from); bool run = prev != null && prev.mine == m.mine && Pocket.Sender(prev.from) == who; if (prev != null) c.Gap(run ? 3 : 11); if (open.group && !m.mine && !run) { K.Text(c.at, Pocket.NameOf(who), K.OsB, 13.5f, S.soft, Edge + 12, c.y, 260, 19, TextAlignmentOptions.Left, false); c.Gap(20); } Bubble(c, m); prev = m;
            }
            var last = open.all.LastOrDefault(m => m.mine); if (last != null && last == open.Last) { bool gone = last.read; string s = !gone ? T("Waiting for signal", "En attente de réseau") : open.seen >= last.t && !open.group ? T("Seen ", "Vu ") + M.Clock(open.seen) : T("Sent", "Envoyé"); K.Text(c.at, s, K.Os, 13, gone ? S.soft : S.dark ? K.Orange : K.Hex("B5480A"), 0, c.y + 5, W - Edge - 4, 18, TextAlignmentOptions.Right, false); c.Gap(24); if (!gone && Phone.Online) last.read = true; }
            else if (last != open.Last && open.id == "partner" && !open.typing) { K.Text(c.at, T($"Read {M.Clock(Phone.Now)}. {open.name} can see that.", $"Lu à {M.Clock(Phone.Now)}. {open.name} le voit."), K.Os, 13, S.soft, Edge + 4, c.y + 6, W, 18, TextAlignmentOptions.Left, false); c.Gap(25); }
            if (open.typing) { c.Gap(8); var b = K.Box(c.at, "typing", Edge - 4, c.y, 64, 38); K.Paint(b, S.dark ? S.lift : Color.white, 18); for (int i = 0; i < 3; i++) dots.Add(K.Fill(b, S.soft, 17 + i * 11.5f, 15.5f, 7, 7, 3.5f)); c.Gap(40); }
            Fit(c, 14); float room = y - top; if (c.at.sizeDelta.y < room) { /* short talks sit at the bottom, where the thumb is */ foreach (Transform ch in c.at) ((RectTransform)ch).anchoredPosition -= new Vector2(0, room - c.at.sizeDelta.y); c.at.sizeDelta = new Vector2(W, room); } else c.at.anchoredPosition = new Vector2(0, c.at.sizeDelta.y - room);
        }
        // a message came in while the player was writing: keep the place
        static System.Collections.IEnumerator Again(TMP_InputField f) { yield return null; if (f != null) { f.ActivateInputField(); yield return null; if (f != null) f.MoveTextEnd(false); } }
        void Bubble(Col c, Sms m)
        {
            const float max = 272; var t = K.Text(c.at, m.text, K.Os, 16.8f, m.mine ? S.bg : S.ink, 0, 0, max, 0); float w = Mathf.Min(max, K.Wide(t) + 1), h = K.High(t, w); var b = K.Box(c.at, "bubble", m.mine ? W - Edge + 4 - w - 28 : Edge - 4, c.y, w + 28, h + 17); K.Paint(b, m.mine ? S.ink : S.dark ? S.lift : Color.white, 18); t.transform.SetParent(b, false); t.rectTransform.anchoredPosition = new Vector2(14, -8); t.rectTransform.sizeDelta = new Vector2(w, h); c.Gap(h + 17);
        }
        public override void Tick() { for (int i = 0; i < dots.Count; i++) if (dots[i] != null) dots[i].color = S.soft.A(.3f + .7f * Mathf.Clamp01(Mathf.Sin(Time.unscaledTime * 5 - i * .9f))); }
    }
}
