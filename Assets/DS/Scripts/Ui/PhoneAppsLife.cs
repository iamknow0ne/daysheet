using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    public class AppCalls : App
    {
        string with; float ring, since; bool live, over; TextMeshProUGUI state; string end;
        public override bool Back() { if (with == null) return false; if (!over) HangUp(); with = null; return true; }
        // Ringing takes as long as it takes. Whether they pick up depends on the hour and on how things are.
        public void Start(string id) { with = id; ring = Time.unscaledTime; live = over = false; end = null; }
        bool PicksUp() { if (!Phone.Online && Phone.Bars == 0) return false; if (with == "bank") return false; if (Tour.world.people.TryGetValue(with, out var p)) return p.here && p.act != "sleep" && p.act != "play" && p.act != "shower"; int h = Phone.Now / 60 % 24; return h >= 8 && (h < 23 || with == "partner") && !(with == "partner" && Me.home.partnerMood < .12f); }

        public override void Tick()
        {
            if (with == null || over) return; float t = Time.unscaledTime - ring; if (live) { int s = (int)(Time.unscaledTime - since); if (state != null) state.text = $"{s / 60}:{s % 60:00}"; if (!DS.Talk.Open) HangUp(); return; }
            if (Phone.Bars == 0 && !Phone.Online) { if (t > 1.2f) Finish(T("No signal", "Pas de réseau")); return; } if (t < 4.5f) return; if (!PicksUp()) { if (t > 13) Finish(T("No answer", "Pas de réponse")); return; }
            live = true; since = Time.unscaledTime; var p = Pocket.Voice(with); DS.Talk.Begin(p, true); ph.Redraw();
        }
        void Finish(string why) { over = true; end = why; Ev.Sound?.Invoke("phone_end"); ph.Redraw(); }
        void HangUp()
        {
            int s = live ? (int)(Time.unscaledTime - since) : 0; float went = DS.Talk.Warmth; if (live && DS.Talk.Open) DS.Talk.End(); var c = Pocket.calls.Count > 0 ? Pocket.calls[0] : default; if (Pocket.calls.Count > 0) Pocket.calls[0] = (c.who, c.t, true, false, s);
            if (live && with == "partner" && Phone.autoStory) { Me.home.lastCall = Phone.Now; Me.home.missing = M.Clamp(Me.home.missing - .12f); Me.home.partnerMood = M.Clamp(Me.home.partnerMood + .1f + went * .15f); } if (live) Phone.Done(with, s, went); live = false; Finish(T("Call ended", "Appel terminé"));
        }

        public override void Draw()
        {
            if (with != null) { Screen(); return; } Ground(S.bg); var c = Body(Head(T("Calls", "Appels")));
            foreach (var k in Pocket.calls.ToList()) { Line(c, 64, () => ph.CallUp(k.who), out var r); Face(r, k.who, Edge, 9, 46); K.Text(r, Pocket.NameOf(k.who), K.OsB, 17.5f, k.missed ? (S.dark ? K.Hex("FF7463") : K.Hex("C2271A")) : S.ink, 80, 9, 180, 24, TextAlignmentOptions.Left, false); string d = k.missed ? T("Missed", "Manqué") : k.mine ? (k.seconds > 0 ? T($"You called, {k.seconds / 60} min {k.seconds % 60:00}", $"Appel émis, {k.seconds / 60} min {k.seconds % 60:00}") : T("You called, no answer", "Appel émis, sans réponse")) : T($"Called you, {k.seconds / 60} min", $"Appel reçu, {k.seconds / 60} min"); K.Text(r, d, K.Os, 14.5f, S.soft, 80, 34, 220, 20, TextAlignmentOptions.Left, false); K.Text(r, When(k.t), K.Os, 13.5f, S.soft, W - 120, 12, 100, 20, TextAlignmentOptions.Right, false); K.Fill(r, S.line, 80, 63, W - 80, 1); }
            c.Gap(18); c.Say(T("People you call", "Tes contacts"), 14.5f, S.soft, false, 4); foreach (var id in new[] { "partner", "mum", "friend", "manager", "nadia" }.Where(i => i != "partner" || Me.home.partner != null)) { Line(c, 56, () => ph.CallUp(id), out var r); Face(r, id, Edge, 8, 40); K.Text(r, Pocket.NameOf(id), K.OsB, 17, S.ink, 74, 0, 220, 56, TextAlignmentOptions.Left, false); K.Icon(r, "calls", 20, S.soft, W - 46, 18); }
            Fit(c);
        }
        void Screen()
        {
            Ground(K.Hex("15191C")); Face(at, with, W / 2 - 60, 170, 120); K.Text(at, Pocket.NameOf(with), K.OsB, 34, Color.white, 20, 312, W - 40, 44, TextAlignmentOptions.Center, false); state = K.Text(at, over ? end : live ? "0:00" : T("Ringing…", "Ça sonne…"), K.Os, 19, Color.white.A(.7f), 20, 360, W - 40, 28, TextAlignmentOptions.Center, false);
            if (Phone.Bars <= 1 && !over) K.Text(at, T("Bad line. Try outside.", "Ça coupe. Essaie dehors."), K.Os, 16, K.Orange, 20, 396, W - 40, 24, TextAlignmentOptions.Center, false); var b = K.Box(at, "end", W / 2 - 38, 640, 76, 76); K.Paint(b, over ? K.Hex("343A3F") : K.Red, 38); if (over) K.Icon(b, "back", 30, Color.white, 21, 23); else { var i = K.Icon(b, "calls", 36, Color.white, 20, 20); i.rectTransform.pivot = new Vector2(.5f, .5f); i.rectTransform.anchoredPosition = new Vector2(38, -38); i.rectTransform.localRotation = Quaternion.Euler(0, 0, -135); }
            K.Press(b, () => { if (over) { with = null; ph.Redraw(true); } else HangUp(); }, Color.white.A(.18f), 38); if (!live && !over) K.Text(at, T("Leave it ringing or hang up", "Laisse sonner ou raccroche"), K.Os, 14, Color.white.A(.45f), 20, 730, W - 40, 20, TextAlignmentOptions.Center, false);
        }
    }

    public class AppBank : App
    {
        public override void Draw()
        {
            Ground(S.bg); var c = Body(Head("Banque Cormier")); string m(float v) => v.ToString("#,0.00", new System.Globalization.CultureInfo("fr-FR")) + " €"; c.Say(T("On the account", "Sur le compte"), 15, S.soft, false, 0); var big = c.Say(m(Pocket.balance), 44, Pocket.balance < 0 ? (S.dark ? K.Hex("FF7463") : K.Hex("C2271A")) : S.ink, true, 2);
            c.Say(Pocket.balance < 150 ? T("Eleven days until the tour pays.", "Onze jours avant la paie de la tournée.") : T("The tour pays at the end of the month, if it pays.", "La tournée paie à la fin du mois, si elle paie."), 15, S.soft, false, 18); c.Rule(S.line); foreach (var x in Pocket.money) { var r = c.Row(60); K.Text(r, T(x.label, x.fr), K.Os, 16.5f, S.ink, 0, 9, 228, 24, TextAlignmentOptions.Left, false); K.Text(r, x.day == 0 ? T("Today", "Aujourd'hui") : T($"{-x.day} days ago", $"Il y a {-x.day} jours"), K.Os, 13.5f, S.soft, 0, 32, 200, 19, TextAlignmentOptions.Left, false); K.Text(r, (x.amount > 0 ? "+" : "") + m(x.amount), K.OsB, 16.5f, x.amount > 0 ? (S.dark ? K.Green : K.Hex("1B7A43")) : S.ink, W - 40 - 130, 9, 130, 24, TextAlignmentOptions.Right, false); K.Fill(r, S.line, 0, 59, W - 40, 1); } Fit(c);
        }
    }

    public class AppPhotos : App
    {
        public bool lens; string big; static readonly Dictionary<string, Texture2D> seen = new Dictionary<string, Texture2D>();
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() => seen.Clear();
        public static Texture2D Load(string f) { if (seen.TryGetValue(f, out var t) && t != null) return t; if (!File.Exists(f)) return null; t = new Texture2D(2, 2, TextureFormat.RGB24, true) { wrapMode = TextureWrapMode.Clamp }; t.LoadImage(File.ReadAllBytes(f)); return seen[f] = t; }
        public override bool Glass => big != null;
        public override bool Back() { if (big != null) { big = null; return true; } return false; }
        public override void Draw()
        {
            if (lens) { lens = false; Hud.Frame(true); Phone.Lower(); }
            if (big != null) { Ground(Color.black); var t = Load(big); if (t != null) { var i = K.Box(at, "photo", 0, 0, W, W * t.height / t.width).gameObject.AddComponent<RawImage>(); i.texture = t; i.rectTransform.anchoredPosition = new Vector2(0, -(H - W * t.height / t.width) / 2); i.raycastTarget = false; } K.Press(K.Full(at, "close"), () => { big = null; ph.Redraw(true); }, Color.clear); return; }
            Ground(S.bg); float top = Head("Photos"); var cb = K.Box(at, "lens", W - 66, 54, 46, 46); K.Paint(cb, S.ink, 23); K.Icon(cb, "camera", 21, S.bg, 12.5f, 12); K.Press(cb, () => { Hud.Frame(true); Phone.Lower(); }, Color.white.A(.2f), 23); var c = Body(top);
            if (Pocket.photos.Count == 0) { c.Gap(40); c.Say(T("No pictures from this tour yet. In ten years you will want one of the van, not one of the stage.", "Pas encore de photo de cette tournée. Dans dix ans, tu voudras celle du parking, pas celle de la scène."), 17, S.soft, false, 0); Fit(c); return; }
            const float g = 3; float d = (W - g * 2) / 3; int n = 0; for (int i = Pocket.photos.Count - 1; i >= 0; i--, n++) { string f = Pocket.photos[i]; var t = Load(f); if (t == null) continue; var r = K.Box(c.at, "photo", n % 3 * (d + g), c.y + n / 3 * (d + g), d, d); var im = r.gameObject.AddComponent<RawImage>(); im.texture = t; float a = (float)t.height / t.width; im.uvRect = a < 1 ? new Rect((1 - a) / 2, 0, a, 1) : new Rect(0, 0, 1, 1); K.Press(r, () => { big = f; ph.Redraw(true); }, Color.white.A(.18f)); } c.Gap((n + 2) / 3 * (d + g)); Fit(c);
        }
    }

    // A placeholder with the right things in it: rough mixes nobody has agreed on.
    public class AppMusic : App
    {
        static int on = -1; public static event Action<string> Played;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { on = -1; Played = null; }
        static readonly (string, string)[] list = { ("Halogen, mix 7 FINAL", "4:03"), ("Halogen, mix 7 FINAL 2", "4:03"), ("Halogen, mix 9, vox up", "4:05"), ("Riff on the stairs, echo", "0:41"), ("Click only, Nord", "5:31"), ("Rain on the bunk, 40 min", "40:12"), ("Demo Yanis (don't tell him)", "3:20") };
        public override void Draw()
        {
            Ground(S.bg); var c = Body(Head(T("Music", "Musique")), on >= 0 ? 120 : 28); for (int i = 0; i < list.Length; i++) { int n = i; Line(c, 58, () => { on = on == n ? -1 : n; Played?.Invoke(on < 0 ? null : list[n].Item1); ph.Redraw(); }, out var r); K.Text(r, list[i].Item1, i == on ? K.OsB : K.Os, 17, S.ink, Edge, 0, 270, 58, TextAlignmentOptions.Left, false); K.Text(r, list[i].Item2, K.Os, 14.5f, S.soft, W - 90, 0, 70, 58, TextAlignmentOptions.Right, false); K.Fill(r, S.line, Edge, 57, W - Edge, 1); } Fit(c);
            if (on < 0) return; var b = K.Box(at, "now", 10, H - 116, W - 20, 80); K.Paint(b, S.dark ? S.lift : S.ink, 18); K.Text(b, list[on].Item1, K.OsB, 17, Color.white, 20, 16, 250, 24, TextAlignmentOptions.Left, false); K.Text(b, T("Headphones, left side only", "Casque, côté gauche seulement"), K.Os, 14.5f, Color.white.A(.7f), 20, 41, 250, 20, TextAlignmentOptions.Left, false); var p = K.Box(b, "pause", W - 20 - 66, 14, 52, 52); K.Icon(p, "pause", 26, Color.white, 13, 13); K.Press(p, () => { on = -1; Played?.Invoke(null); ph.Redraw(); }, Color.white.A(.15f), 26);
        }
    }

    public class AppSettings : App
    {
        bool nets; Net ask; string pass = ""; bool wrong;
        public override bool Back() { if (ask != null) { ask = null; return true; } if (nets) { nets = false; return true; } return false; }
        public override void Draw()
        {
            Ground(S.bg); if (ask != null) { Password(); return; } if (nets) { Networks(); return; } var c = Body(Head(T("Settings", "Réglages")));
            Row(c, "wifi", "Wifi", Phone.Wifi ? Phone.joined.name : T("Not connected", "Non connecté"), () => { nets = true; ph.Redraw(true); }); Flip(c, "sync", T("Mobile data", "Données mobiles"), Phone.data, () => Phone.data = !Phone.data); Flip(c, "plane", T("Plane mode", "Mode avion"), Phone.plane, () => Phone.plane = !Phone.plane); Flip(c, "bell_off", T("Do not disturb", "Ne pas déranger"), Phone.hush, () => Phone.hush = !Phone.hush);
            c.Gap(16); string[] looks = { T("By the hour", "Selon l'heure"), T("Dark", "Sombre"), T("Light", "Clair") }; Row(c, "moon", T("Appearance", "Apparence"), looks[Phone.night], () => { Phone.night = (Phone.night + 1) % 3; ph.Redraw(); }); var r = c.Row(64); K.Text(r, T("Brightness", "Luminosité"), K.Os, 16.5f, S.ink, 38, 6, 200, 24, TextAlignmentOptions.Left, false); for (int i = 0; i < 10; i++) { int n = i; var b = K.Box(r, "step", 38 + i * 31.2f, 34, 29, 22); K.Paint(b, Phone.bright * 10 > i + .5f ? S.ink : S.lift, 4); K.Press(b, () => { Phone.bright = (n + 1) / 10f; ph.Redraw(); }, K.Blue.A(.3f), 4); }
            c.Gap(16); Row(c, null, T("Battery", "Batterie"), Mathf.CeilToInt(Phone.battery * 100) + (Phone.charging ? T("%, charging", " %, en charge") : T("%, not charging", " %, pas branché")), null); Row(c, null, T("Signal here", "Réseau ici"), Phone.Bars == 0 ? T("None", "Aucun") : Phone.Bars + T(" of 4", " sur 4"), null); Row(c, null, T("Phone", "Téléphone"), T("Merle 4, corner cracked", "Merle 4, coin fêlé"), null); Fit(c);
        }
        void Row(Col c, string icon, string name, string value, Action did)
        {
            RectTransform r; if (did != null) Line(c, 54, did, out r); else r = c.Row(54, Edge); if (icon != null) K.Icon(r, icon, 21, S.ink, Edge, 17); K.Text(r, name, K.Os, 16.5f, S.ink, icon != null ? Edge + 38 : Edge, 0, 190, 54, TextAlignmentOptions.Left, false); K.Text(r, value, K.Os, 15.5f, S.soft, W - 230, 0, 210 - (did != null ? 14 : 0), 54, TextAlignmentOptions.Right, false); if (did != null) K.Icon(r, "forward", 14, S.soft, W - 31, 20.5f); K.Fill(r, S.line, icon != null ? Edge + 38 : Edge, 53, W, 1);
        }
        void Flip(Col c, string icon, string name, bool on, Action did) { Line(c, 54, () => { did(); ph.Redraw(); }, out var r); K.Icon(r, icon, 21, S.ink, Edge, 17); K.Text(r, name, K.Os, 16.5f, S.ink, Edge + 38, 0, 230, 54, TextAlignmentOptions.Left, false); var s = K.Box(r, "switch", W - Edge - 50, 12, 50, 30); K.Paint(s, on ? K.Green : S.lift, 15); K.Fill(s, on ? Color.white : S.soft, on ? 23 : 3, 3, 24, 24, 12); K.Fill(r, S.line, Edge + 38, 53, W, 1); }

        void Networks()
        {
            var c = Body(Head("Wifi", true)); c.Gap(6); var here = Wd.places[Me.place]; var l = Pocket.nets.Where(n => here != null && n.reach(here.id, here.zone)).ToList(); if (l.Count == 0) c.Say(T("Nothing in range.", "Rien à portée."), 16.5f, S.soft, false, 8);
            foreach (var n in l) { bool on = Phone.joined == n; Line(c, 60, () => { if (n.known || n.pass == null) { n.known = true; Phone.joined = on ? null : n; ph.Redraw(); } else { ask = n; pass = ""; wrong = false; ph.Redraw(true); } }, out var r); K.Icon(r, "wifi", 21, S.ink, Edge, 19); K.Text(r, n.name, on ? K.OsB : K.Os, 17, S.ink, Edge + 38, 8, 230, 24, TextAlignmentOptions.Left, false); K.Text(r, on ? T("Connected", "Connecté") : n.known ? T("Known", "Connu") : n.pass == null ? T("Open", "Ouvert") : T("Password needed", "Mot de passe demandé"), K.Os, 14, S.soft, Edge + 38, 32, 230, 20, TextAlignmentOptions.Left, false); if (n.pass != null) K.Icon(r, on ? "check" : "lock", 17, S.soft, W - 40, 21); K.Fill(r, S.line, Edge + 38, 59, W, 1); } Fit(c);
        }
        void Password()
        {
            K.Text(at, ask.name, K.OsB, 22, S.ink, Edge, 128, W - 40, 30, TextAlignmentOptions.Left, false); Head("Wifi", true); K.Text(at, wrong ? T("That is not it. It is on the day sheet, under Venue.", "Ce n'est pas ça. Il est sur la day sheet, page Lieu.") : T("It is on the day sheet, or on a bit of tape by the door.", "Il est sur la day sheet, ou sur un bout de scotch près de la porte."), K.Os, 15.5f, wrong ? (S.dark ? K.Orange : K.Hex("B5480A")) : S.soft, Edge, 162, W - 40, 44); var p = K.Box(at, "pen", Edge, 220, W - 40, 50); K.Paint(p, S.dark ? S.lift : Color.white, 12);
            K.Input(p, 16, 8, W - 72, 34, K.Os, 18, S.ink, S.soft, T("Password", "Mot de passe"), pass, Try, v => pass = v); var b = K.Box(at, "join", Edge, 284, W - 40, 48); K.Paint(b, S.ink, 24); K.Text(b, T("Join", "Rejoindre"), K.OsB, 17, S.bg, 0, 0, W - 40, 48, TextAlignmentOptions.Center, false); K.Press(b, () => Try(pass), Color.white.A(.16f), 24);
        }
        void Try(string v) { if (ask == null) return; if (v.Trim().ToLowerInvariant() == ask.pass) { ask.known = true; Phone.joined = ask; ask = null; nets = true; } else wrong = true; ph.Redraw(true); }
    }
}
