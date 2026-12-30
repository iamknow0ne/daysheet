using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    public abstract partial class Job
    {
        // A sheet of paper lying on the picture, with something written on it.
        protected Text Cream(Vector2 anchor, Vector2 at, Vector2 size, float turn, string s, int font = 25)
        {
            var p = Slab(ui, anchor, at, size, new Color(.955f, .945f, .91f), 5); p.rectTransform.localRotation = Quaternion.Euler(0, 0, turn); var x = Label(p.transform, font, new Vector2(.5f, .5f), Vector2.zero, new Color(.10f, .10f, .13f)); x.alignment = TextAnchor.UpperLeft; x.rectTransform.sizeDelta = size - new Vector2(60, 52); x.GetComponent<Shadow>().enabled = false; x.lineSpacing = 1.14f; x.horizontalOverflow = HorizontalWrapMode.Wrap; x.text = s; for (float y = -66; y > -size.y + 40; y -= font * 1.32f) { var r = Box(p.transform, new Vector2(.5f, 1), new Vector2(0, y - font * .62f), new Vector2(size.x - 44, Paw.glass || Res.browser ? 2.2f : 1.5f), new Color(.45f, .55f, .70f, .30f)); r.transform.SetAsFirstSibling(); } return x;
        }
        protected void Dim(float a) { var b = Box(ui, new Vector2(.5f, .5f), Vector2.zero, new Vector2(4000, 2400), new Color(.02f, .02f, .03f, a)); b.transform.SetAsFirstSibling(); }
    }

    // The guest list. Twelve places, and everybody on this tour knows somebody. You will say no to people you have to sleep next to.
    public partial class ListJob : Job
    {
        public override string Title => Say.T("The guest list", "La guest list"); class Wish { public string who, e, f, name; public int n; public float worth, some; public Role role; public string thank, sore; }
        static Wish W(Role r, string name, int n, float worth, float some, string e, string f, string thank, string sore) => new Wish { role = r, name = name, n = n, worth = worth, some = some, e = e, f = f, thank = thank, sore = sore };
        const int Places = 12; readonly List<Wish> deck = new List<Wish>(); readonly List<string> on = new List<string>(); Wish now; int used, at; float got, gap = 2.6f, best; Text sheet, count; int shown;

        protected override void Open()
        {
            string N(Role r, string or) => Who(r)?.Short ?? or; string g = N(Role.LeadGuitar, "Malik"), v = N(Role.Vocals, "Théo"), r_ = N(Role.RhythmGuitar, "Sacha"), foh = N(Role.FrontOfHouse, "Gaz"), sup = N(Role.SupportMusician, "Ffion"), d = N(Role.Drums, "Kéké"), mon = N(Role.Monitors, "Ilse");
            deck.Add(W(Role.LeadGuitar, g + ", family", 2, 1.0f, .35f, g + ": “My aunt and my uncle. They're driving three hours. They're bringing food.”", g + " : « Ma tante et mon oncle. Ils font trois heures de route. Ils apportent à manger. »", "put my aunt on the list without one question.", "told my uncle to stay in the car park."));
            deck.Add(W(Role.Vocals, "Someone, Julie", 1, .25f, 0, v + ": “Julie. I don't have a last name. She knows who she is.”", v + " : « Julie. J'ai pas de nom de famille. Elle sait qui c'est. »", "wrote “Julie” on a list for me and kept a straight face.", "wanted a last name for Julie."));
            deck.Add(W(Role.TourManager, "Rousseau (label)", 4, 1.05f, .85f, "The label: “Four for tonight please. We'll keep it short.” They have never kept it short.", "Le label : « Quatre pour ce soir, s'il te plaît. On fera court. » Ils ont jamais fait court.", "looked after the label.", "left the label at the door."));
            deck.Add(W(Role.PromoterRep, "T. Okafor, radio", 1, .95f, 0, "The radio woman. She played the song at eight this morning, twice, and nobody asked her to.", "La dame de la radio. Elle a passé la chanson à huit heures ce matin, deux fois, et personne lui avait demandé.", "remembers who plays the song at eight in the morning.", "forgot the radio."));
            deck.Add(W(Role.FrontOfHouse, foh + "'s landlord", 2, .35f, .22f, foh + ": “My landlord. Don't ask. Two. It's this or the boiler.”", foh + " : « Mon propriétaire. Demande pas. Deux. C'est ça ou la chaudière. »", "saved my boiler.", "cost me a boiler."));
            deck.Add(W(Role.RhythmGuitar, "Camille Ferrand", 2, .85f, .5f, r_ + ": “Camille. We were at school together. She stood in the rain at our first concert. With a friend.”", r_ + " : « Camille. On était au lycée ensemble. Elle était sous la pluie à notre premier concert. Avec une amie. »", "got Camille in. She was at the first one.", "said no to the only person who came to our first concert."));
            deck.Add(W(Role.PromoterRep, "“A very big festival”", 3, .05f, .02f, "An e-mail: “I book a VERY big festival. Three names. You'll thank me.” It comes from a hotmail address.", "Un mail : « Je programme un TRÈS gros festival. Trois noms. Vous me remercierez. » Ça vient d'une adresse hotmail.", "got in three people who left before the first song.", ""));
            deck.Add(W(Role.SupportMusician, sup + "'s mum, and the other mum", 2, .9f, .3f, sup + ": “Our mums. Both of them. They've made a banner. I'm so sorry about the banner.”", sup + " : « Nos mères. Les deux. Elles ont fait une banderole. Je suis vraiment désolée pour la banderole. »", "let our mums in. And the banner.", "sent our mums home with their banner."));
            deck.Add(W(Role.Bar, "Rock & Fromage", 5, .22f, .12f, "A website: “Rock & Fromage. We are five, we review the concert and the cheese.”", "Un site : « Rock & Fromage. On est cinq, on chronique le concert et le fromage. »", "", ""));
            deck.Add(W(Role.Backline, "J. Lindqvist", 2, .95f, .7f, "Nobody asked. But you remember her: she drove you to the hospital on the last tour, at four in the morning, and waited.", "Personne a demandé. Mais toi tu te souviens d'elle : elle t'a conduit à l'hôpital sur la dernière tournée, à quatre heures du matin, et elle a attendu.", "remembers people.", ""));
            deck.Add(W(Role.Drums, d + "'s cousin, five friends", 6, .55f, .30f, d + ": “My cousin. And five friends. He's already told them it's fine.”", d + " : « Mon cousin. Et cinq potes. Il leur a déjà dit que c'était bon. »", "got my cousin in with half his village.", "made me ring my cousin back. All six of them were in the car."));
            deck.Add(W(Role.Monitors, mon + "'s neighbour", 1, .5f, 0, mon + ", without looking at you: “If there's one left. My neighbour. She waters my plants. If not, not.”", mon + ", sans te regarder : « S'il en reste une. Ma voisine. Elle arrose mes plantes. Sinon, tant pis. »", "noticed that I never ask.", "said no. I never ask, so I'll stop now."));
            for (int i = deck.Count - 1; i > 0; i--) { int j = Random.Range(0, i + 1); (deck[i], deck[j]) = (deck[j], deck[i]); }
            var most = new float[Places + 1]; foreach (var w in deck) for (int c = Places; c > 0; c--) { float x = most[c]; if (w.n <= c) x = Mathf.Max(x, most[c - w.n] + w.worth); if (w.n > 1) x = Mathf.Max(x, most[c - 1] + w.some); most[c] = x; } best = most[Places];
            Dim(.42f); sheet = Paw.glass ? Cream(new Vector2(0, 1), new Vector2(212, -152), new Vector2(380, 284), -1.3f, "", 17) : Cream(new Vector2(0, .5f), new Vector2(290, 40), new Vector2(430, 640), -1.3f, ""); count = Label(ui, 27, new Vector2(Paw.glass ? .5f : 1, 1), new Vector2(Paw.glass ? 60 : -190, Paw.glass ? -44 : -62), Warm); count.rectTransform.sizeDelta = new Vector2(340, 40); Tour.speed = 20 * Tour.secondsPerMinute / 100f; Jobs.lift = 330; Speak(Role.PromoterRep, "Twelve. Not thirteen. Last time it was thirteen and the thirteenth was the fire inspector.", "Douze. Pas treize. La dernière fois c'était treize, et le treizième, c'était la commission de sécurité.", 4); Tip("Twelve places for twelve wishes, and they all come with friends", "Douze places pour douze demandes, et elles viennent toutes accompagnées"); Draw();
        }
        protected override void Step(float dt)
        {
            Head(-9999, 9999, -30, 40); if (now == null) { gap -= dt; if (gap > 0) return; if (at >= deck.Count) { Over(); return; } now = deck[at++]; int left = Places - used; string a = now.n > 1 ? now.n <= left ? Say.T("Yes. " + now.n + " places.", "Oui. " + now.n + " places.") : Say.T("(" + now.n + " places. There are " + left + ".)", "(" + now.n + " places. Il en reste " + left + ".)") : left > 0 ? Say.T("Yes.", "Oui.") : Say.T("(There is no place left.)", "(Il n'y a plus de place.)"); Play("phone_vibe", .3f); if (now.n > 1) Ask(Say.T(now.e, now.f), a, left > 0 ? Say.T("One place. Not " + now.n + ".", "Une place. Pas " + now.n + ".") : Say.T("(There is no place left.)", "(Il n'y a plus de place.)"), Say.T("No.", "Non.")); else Ask(Say.T(now.e, now.f), a, Say.T("No.", "Non.")); Draw(); return; }
            int k = Answer(); if (k < 0) return; bool pair = now.n > 1; int give = k == 0 ? now.n : pair && k == 1 ? 1 : 0; if (give > Places - used) give = 0; used += give; float v = give == now.n ? now.worth : give > 0 ? now.some : 0; got += v; if (give > 0) { on.Add(now.name + (give > 1 ? "  +" + (give - 1) : "")); Play("marker", .5f); }
            if (give == now.n && now.thank != "") Like(now.role, .05f, .05f, now.thank); else if (give == 0 && now.sore != "") Like(now.role, -.05f * (.4f + now.worth), -.02f, now.sore); now = null; gap = .7f; Draw();
        }
        void Draw() { sheet.text = Say.T("GUEST LIST\n\n", "GUEST LIST\n\n") + string.Join("\n", on); count.text = Say.T("Places left: ", "Places : ") + (Places - used) + Say.T("     to come: ", "     à venir : ") + (deck.Count - at); }
        void Over() { float q = Worth; Speak(Role.PromoterRep, q > .85f ? "That's a list. People will be nice to you for a whole day." : used < Places - 1 ? "There's room on this. You know that, yes?" : "All right. Who's telling the cousin?", q > .85f ? "Ça, c'est une liste. Les gens vont être gentils avec toi pendant une journée entière." : used < Places - 1 ? "Y a encore de la place, là-dessus. Tu le sais, hein ?" : "D'accord. Et qui prévient le cousin ?", 3.4f); End(q); }
        protected override float Limit => 260; protected override float Worth => best > 0 ? Mathf.Clamp01((got / best - .25f) / .72f) : .5f; protected override void Close() { Jobs.lift = 0; }

        protected override void Hands(Auto b, float dt)
        {
            if (now == null) { b.Seen("w", false); return; } if (!b.Seen("w", true, 2.4f) || !b.Ready("w", 1)) return; int left = Places - used, no = now.n > 1 ? 2 : 1; float per = now.worth / now.n, bar = Mathf.Lerp(.05f, .34f, b.skill); if (b.Slips) { b.pick = Random.Range(0, no + 1); return; } if (per >= bar && now.n <= left) b.pick = 0; else if (now.n > 1 && left > 0 && now.some >= bar) b.pick = 1; else b.pick = no;
        }
    }

    // Half past five. Five piles of cloth, folded in fives, and a sheet from yesterday that never agrees with the pile.
    public partial class StockJob : Job
    {
        public override string Title => Say.T("Counting in", "Le comptage du stand"); static readonly (string e, string f, string mat, float thick)[] What = { ("Black shirt, S", "T-shirt noir, S", "felt", .0145f), ("Black shirt, M", "T-shirt noir, M", "felt", .0145f), ("Black shirt, L", "T-shirt noir, L", "felt", .0145f), ("Hoodie, M", "Hoodie, M", "felt", .027f), ("White shirt, L", "T-shirt blanc, L", "white", .0145f), ("Tote bag", "Tote bag", "white", .010f) };
        const int All = 5; readonly List<int> order = new List<int>(); int k = -1, real, say_, miss; float gap = 2.4f, came, sum, runs, held; Transform table, pile; Text name, num, sheet; string done = ""; Image plus, minus; Vector3 home = new Vector3(0, -90, 40);

        protected override void Open()
        {
            table = new GameObject("table").transform; table.SetParent(set); table.position = home; void B(Vector3 p, Vector3 s, string m) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); Destroy(g.GetComponent<Collider>()); g.transform.SetParent(table, false); g.transform.localPosition = p; g.transform.localScale = s; var x = Res.Load<Material>("Show/Mat/" + m); if (x != null) g.GetComponent<Renderer>().sharedMaterial = x; } for (int i = 0; i < 8; i++) B(new Vector3(0, -.05f, -.86f + i * .2f), new Vector3(2.6f, .1f, .197f), "wood"); for (int i = 0; i < 9; i++) B(new Vector3(-1.6f + i * .4f, .6f, 1.5f), new Vector3(.396f, 2.4f, .05f), "ply"); B(new Vector3(.60f, .13f, .22f), new Vector3(.42f, .26f, .32f), "card"); B(new Vector3(.60f, .262f, .22f), new Vector3(.06f, .004f, .325f), "tape"); B(new Vector3(-.58f, .05f, .16f), new Vector3(.26f, .10f, .19f), "steel"); B(new Vector3(-.58f, .104f, .16f), new Vector3(.10f, .012f, .02f), "chrome"); B(new Vector3(.30f, .003f, -.24f), new Vector3(.21f, .004f, .15f), "paper"); B(new Vector3(.33f, .010f, -.25f), new Vector3(.012f, .012f, .14f), "red");
            Lamp_(home + new Vector3(-.55f, 1.15f, -.75f), home + new Vector3(0, .12f, 0), 5200, 64, new Color(1, .86f, .70f)); Lamp_(home + new Vector3(.9f, .8f, -.9f), home + new Vector3(0, .15f, 0), 700, 80, new Color(.75f, .85f, 1)); for (int i = 0; i < What.Length; i++) order.Add(i); for (int i = order.Count - 1; i > 0; i--) { int j = Random.Range(0, i + 1); (order[i], order[j]) = (order[j], order[i]); }
            sheet = Paw.glass ? Cream(new Vector2(0, 1), new Vector2(178, -160), new Vector2(320, 290), -1.4f, "", 18) : Cream(new Vector2(0, .5f), new Vector2(270, 60), new Vector2(400, 460), -1.4f, "", 24); var s_ = Slab(ui, new Vector2(.5f, 0), new Vector2(0, 170), new Vector2(560, 110), Dark, 1.2f); name = Label(s_.transform, 25, new Vector2(.5f, 1), new Vector2(0, -24), Warm); num = Label(s_.transform, 50, new Vector2(.5f, 0), new Vector2(0, 38), Color.white); minus = Slab(s_.transform, new Vector2(0, .5f), new Vector2(56, 0), new Vector2(84, 84), new Color(1, 1, 1, .08f), 1.4f); plus = Slab(s_.transform, new Vector2(1, .5f), new Vector2(-56, 0), new Vector2(84, 84), new Color(1, 1, 1, .08f), 1.4f); Label(minus.transform, 44, new Vector2(.5f, .5f), Vector2.zero, Color.white).text = "−"; Label(plus.transform, 40, new Vector2(.5f, .5f), Vector2.zero, Color.white).text = "+"; Paw.areas.Add(minus.rectTransform); Paw.areas.Add(plus.rectTransform);
            Jobs.lift = 200; Tour.speed = 50 * Tour.secondsPerMinute / 90f; Speak(Role.Merch, "They're folded in fives. One five this way, one five that way. Whoever folds in sixes dies.", "C'est plié par cinq. Un paquet de cinq dans un sens, un dans l'autre. Celui qui plie par six meurt.", 4); Tip("How many? W/S: the number    E: write it down", "Combien ? W/S : le nombre    E : le noter"); Draw();
        }
        void Lay()
        {
            if (pile != null) Destroy(pile.gameObject); pile = new GameObject("pile").transform; pile.SetParent(table, false); var w = What[order[k]]; var m = Res.Load<Material>("Show/Mat/" + w.mat); real = w.thick > .02f ? Random.Range(5, 13) : Random.Range(7, 24); var tint = new MaterialPropertyBlock(); tint.SetColor("_BaseColor", w.mat == "white" ? w.thick < .012f ? new Color(.70f, .62f, .46f) : new Color(.80f, .80f, .79f) : w.thick > .02f ? new Color(.16f, .17f, .20f) : new Color(.085f, .085f, .095f)); say_ = Mathf.Max(3, real + Random.Range(-4, 5)); came = t; float y = 0; for (int i = 0; i < real; i++) { bool turn = i / 5 % 2 == 1; var g = GameObject.CreatePrimitive(PrimitiveType.Cube); Destroy(g.GetComponent<Collider>()); g.transform.SetParent(pile, false); float h = w.thick; g.transform.localPosition = new Vector3((turn ? .045f : -.045f) + Random.Range(-.004f, .004f), y + h / 2, Random.Range(-.004f, .004f)); g.transform.localScale = new Vector3(.27f, h * .74f, .30f); g.transform.localRotation = Quaternion.Euler(0, Random.Range(-1.6f, 1.6f), 0); var q = g.GetComponent<Renderer>(); if (m != null) q.sharedMaterial = m; q.SetPropertyBlock(tint); var e = GameObject.CreatePrimitive(PrimitiveType.Cylinder); Destroy(e.GetComponent<Collider>()); e.transform.SetParent(pile, false); e.transform.localPosition = g.transform.localPosition + g.transform.localRotation * new Vector3(0, 0, -.15f); e.transform.localRotation = g.transform.localRotation * Quaternion.Euler(0, 0, 90); e.transform.localScale = new Vector3(h * .92f, .135f, h * 1.1f); q = e.GetComponent<Renderer>(); if (m != null) q.sharedMaterial = m; q.SetPropertyBlock(tint); y += h; } Play("cloth", .5f);
        }
        protected override void Step(float dt)
        {
            if (gap > 0) { gap -= dt; if (gap > 0) return; k++; if (k >= All) { Over(); return; } Lay(); Draw(); } float u = Paw.Move.y; int d = Paw.Rise; if (Paw.born) { if (Touched(plus.rectTransform, out _)) { d = 1; Paw.used = true; } if (Touched(minus.rectTransform, out _)) { d = -1; Paw.used = true; } } held = Mathf.Abs(u) > .4f ? held + dt : 0; if (d == 0 && held > .45f) { runs += dt * 9; if (runs > 1) { runs = 0; d = u > 0 ? 1 : -1; } } if (d != 0) { say_ = Mathf.Clamp(say_ + d, 0, 60); Play("switch", .06f); Draw(); }
            if (!Paw.Do || Paw.used || t - came < .6f) return; int e = Mathf.Abs(say_ - real); float took = t - came, q = (e == 0 ? 1 : e == 1 ? .55f : e == 2 ? .25f : 0) * (took < 13 ? 1 : took < 22 ? .85f : .7f); sum += q; if (e > 0) miss++; var w = What[order[k]]; done += Say.T(w.e, w.f) + ":  <b>" + say_ + "</b>" + (e == 0 ? "" : Say.T("   (it was " + real + ")", "   (y en avait " + real + ")")) + "\n"; Play("marker", .4f); if (e > 2) Speak(Role.Merch, "Count it again tonight. With somebody who can count.", "Recompte ce soir. Avec quelqu'un qui sait compter.", 2.2f); gap = 1.0f; Draw();
        }
        void Draw() { var w = What[order[Mathf.Clamp(k, 0, order.Count - 1)]]; name.text = k < 0 || k >= All ? "" : Say.T(w.e, w.f); num.text = k < 0 || k >= All ? "" : say_.ToString(); sheet.text = Say.T("STOCK, TONIGHT\n\n", "STOCK, CE SOIR\n\n") + done; }
        void Over() { float q = Worth; Speak(Role.HouseManager, q > .85f ? "It agrees with yesterday. That has never happened. I'm framing it." : "It's off by a bit. It's always off by a bit. Sign here.", q > .85f ? "Ça correspond à hier. C'est jamais arrivé. J'encadre." : "Y a un petit écart. Y a toujours un petit écart. Signe là.", 3.2f); End(q); }
        protected override float Lens => Paw.glass ? 33 : 30; protected override float Limit => 200; protected override float Worth => k >= 0 ? Mathf.Clamp01(sum / All) : .1f;
        protected override void View() { cam.transform.SetPositionAndRotation(home + new Vector3(Mathf.Sin(t * .5f) * .012f, .30f, -1.08f), Quaternion.Euler(Paw.glass ? 13.3f : 10.4f, 0, 0)); }
        protected override void Close() { Jobs.lift = 0; }

        int think = -1, thinkFor = -1;
        protected override void Hands(Auto b, float dt)
        {
            if (gap > 0) return; if (thinkFor != k) { thinkFor = k; int off = Random.value < Mathf.Lerp(.65f, .10f, b.skill) ? Random.value < .5f ? 1 : -1 : 0; if (b.skill < .3f && Random.value < .4f) off *= 2; think = real + off; b.Seen("n", false); } if (!b.Seen("n", true, 1.5f + real * .22f)) return; if (say_ != think) { if (b.Ready("n", .2f)) b.rise = think > say_ ? 1 : -1; } else if (b.Ready("ok", .8f)) b.act = true;
        }
    }

    // Twenty-five past eleven. What is in the box, what should be in the box, and the eleven euros between the two.
    public partial class TillJob : Job
    {
        public override string Title => Say.T("The cash box", "La caisse"); int step = -1; float gap = 2.8f, came, sum; int right; readonly List<GameObject> lay = new List<GameObject>(); Text foot; int cash, coins, float_ = 150, card, sold; const int All = 5; readonly int[] order = new int[3]; string kept = "";
        static readonly (int v, Color k)[] Notes = { (50, new Color(.86f, .62f, .42f)), (20, new Color(.56f, .68f, .84f)), (10, new Color(.86f, .56f, .54f)), (5, new Color(.72f, .74f, .70f)) };

        protected override void Open() { Dim(.55f); foot = Paw.glass ? Cream(new Vector2(0, 1), new Vector2(212, -152), new Vector2(380, 284), -1.2f, "", 20) : Cream(new Vector2(0, .5f), new Vector2(270, 60), new Vector2(410, 430), -1.2f, "", 25); Tour.speed = 26 * Tour.secondsPerMinute / 80f; Jobs.lift = 330; Speak(Role.HouseManager, "I'll wait. Everybody says two minutes. It's never two minutes.", "J'attends. Tout le monde dit deux minutes. C'est jamais deux minutes.", 3.2f); Tip("Add it up. Take the number you believe", "Fais le total. Prends le nombre auquel tu crois"); Draw(); }
        void Wipe() { foreach (var g in lay) if (g != null) Destroy(g); lay.Clear(); }
        // One note or coin on the table.
        void Put(int v, Color k, Vector2 at, bool round) { var s = Slab(ui, new Vector2(.5f, .5f), at, round ? new Vector2(58, 58) : new Vector2(132, 66), k, round ? .58f : 3); s.rectTransform.localRotation = Quaternion.Euler(0, 0, Random.Range(-2.5f, 2.5f)); var l = Label(s.transform, round ? 23 : 27, round ? new Vector2(.5f, .5f) : new Vector2(0, 1), round ? Vector2.zero : new Vector2(30, -20), new Color(.10f, .10f, .13f)); l.text = v.ToString(); l.GetComponent<Shadow>().enabled = false; lay.Add(s.gameObject); }
        void Row(int v, Color k, int n, float y, bool round) { float w = round ? 46 : 44, x0 = 150 - (n - 1) * w / 2; for (int i = 0; i < n; i++) Put(v, k, new Vector2(x0 + i * w + (i / 5) * 22, y), round); }
        void Sum(string e, string f, int answer, params int[] off) { var o = new[] { answer, answer + off[0], answer + off[1] }; order[0] = 0; order[1] = 1; order[2] = 2; for (int i = 2; i > 0; i--) { int j = Random.Range(0, i + 1); (order[i], order[j]) = (order[j], order[i]); } Ask(Say.T(e, f), o[order[0]] + " €", o[order[1]] + " €", o[order[2]] + " €"); came = t; }
        void Next()
        {
            Wipe(); switch (step)
            {
                case 0: { int a = Random.Range(3, 8), b = Random.Range(5, 12), c = Random.Range(4, 11), d = Random.Range(2, 8); cash = a * 50 + b * 20 + c * 10 + d * 5; Row(50, Notes[0].k, a, 330, false); Row(20, Notes[1].k, b, 255, false); Row(10, Notes[2].k, c, 180, false); Row(5, Notes[3].k, d, 105, false); Sum("The notes. Together?", "Les billets. Ça fait combien ?", cash, 20, -50 + 10 * Random.Range(0, 3)); break; }
                case 1: { int a = Random.Range(5, 13), b = Random.Range(4, 14); coins = a * 2 + b; Row(2, new Color(.86f, .78f, .52f), a, 260, true); Row(1, new Color(.80f, .80f, .82f), b, 180, true); Sum("The coins?", "Les pièces ?", coins, 2, -3); break; }
                case 2: Sum("A hundred and fifty was in there this morning, for change. So what did you take in cash?", "Y avait cent cinquante de fond de caisse ce matin. Donc t'as fait combien en liquide ?", cash + coins - float_, 100, -50); break;
                case 3: { card = Random.Range(38, 96) * 10 + 5; Sum("The card reader says " + card + ". With the cash?", "Le terminal dit " + card + ". Avec le liquide ?", card + cash + coins - float_, -100, 90); break; }
                case 4: { int off = Random.value < .5f ? -50 : -25; sold = card + cash + coins - float_ - off; bool hood = off == -50; came = t; order[0] = hood ? 0 : 1; order[1] = hood ? 1 : 0; order[2] = 2; var o = new[] { Say.T("One hoodie went out without being paid for.", "Un hoodie est sorti sans être payé."), Say.T("One shirt went out without being paid for.", "Un t-shirt est sorti sans être payé."), Say.T("Somebody counted the float twice.", "Quelqu'un a compté le fond de caisse deux fois.") }; Ask(Say.T("The stock says you sold for " + sold + ". The box says " + (sold + off) + ". Shirt 25, hoodie 50. What happened?", "D'après le stock, t'as vendu pour " + sold + ". La caisse dit " + (sold + off) + ". T-shirt 25, hoodie 50. Qu'est-ce qui s'est passé ?"), o[0], o[1], o[2]); order[0] = hood ? 0 : 1; order[1] = hood ? 1 : 0; order[2] = 2; break; }
            }
        }
        protected override void Step(float dt)
        {
            if (gap > 0) { gap -= dt; if (gap > 0) return; step++; if (step >= All) { Over(); return; } Next(); return; } int k = Answer(); if (k < 0) return; bool ok = order[k] == 0; float took = t - came; if (ok) { right++; sum += took < 24 ? 1 : took < 40 ? .85f : .7f; Play("coins_0", .5f); } else Play("reader_no", .4f); string line = step == 0 ? Say.T("Notes  ", "Billets  ") + cash : step == 1 ? Say.T("Coins  ", "Pièces  ") + coins : step == 2 ? Say.T("Cash taken  ", "Liquide  ") + (cash + coins - float_) : step == 3 ? "Total  " + (card + cash + coins - float_) : ""; if (line != "") kept += line + " €" + (ok ? "" : Say.T("   (second try)", "   (au deuxième essai)")) + "\n"; gap = .9f; Draw();
        }
        void Draw() => foot.text = Say.T("TONIGHT\n\nIn the box this morning: 150 €\n\n", "CE SOIR\n\nFond de caisse : 150 €\n\n") + kept;
        void Over() { float q = Worth; Wipe(); Speak(Role.HouseManager, q > .85f ? "To the euro. I've got people with diplomas who can't do that." : q > .5f ? "Close enough. Put the difference in the book." : "We'll count it again tomorrow. In daylight.", q > .85f ? "À l'euro près. J'ai des gens avec des diplômes qui savent pas faire ça." : q > .5f ? "C'est bon à peu près. Note l'écart dans le cahier." : "On recomptera demain. À la lumière du jour.", 3); Like(Role.TourManager, .02f, q * .10f, "hands me a cash box that is right the first time."); End(q); }
        protected override float Limit => 260; protected override float Worth => step >= 0 ? Mathf.Clamp01(sum / All) : .1f; protected override void View() { } protected override void Close() { Wipe(); Jobs.lift = 0; }

        protected override void Hands(Auto b, float dt) { if (!Asking) { b.Seen("q", false); return; } if (!b.Seen("q", true, step == 0 ? 11 : 6) || !b.Ready("q", 1)) return; bool ok = Random.value > Mathf.Lerp(.45f, .04f, b.skill); b.pick = System.Array.IndexOf(order, ok ? 0 : Random.Range(1, 3)); }
    }
}
