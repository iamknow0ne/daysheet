using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using TMPro;
using UnityEngine;
using UnityEngine.Rendering;
#if DS_HDRP
using UnityEngine.Rendering.HighDefinition;
#else
using UnityEngine.Rendering.Universal;
#endif
using UnityEngine.UI;

namespace DS
{
    // The tour manager's form for somebody new on the bus, player or crew, and the pass that comes out of it. Ends with Menu.NewTour(person, band).
    public static class Create
    {
        // Portrait on the pass. Cast can take over: gets the person as they are now and draws into Photo. Otherwise Make.Body is used, if it exists.
        public static RenderTexture Photo; public static event Action<Person> Changed;

        static string name, nick, band, city, partner, note; static int age, role, page, going, money, road, worry, morning, body, build, temper, life, they; static bool pair, kids; static HashSet<int> tongues; static Look look; static Person draft; static GameObject studio; static Transform mark; static Actor sitter; static Camera lens; static string wore;
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Photo = null; Changed = null; studio = null; sitter = null; lens = null; name = null; wore = null; }

        static string T(string e, string f) => Say.T(e, f);
        static readonly string[] skins = { "light", "olive", "tan", "brown", "dark" }, hairs = { "buzz", "short", "messy", "curly", "fade", "undercut", "bob", "long", "ponytail", "bun", "braid", "locs", "bald" }, tints = { "black", "brown", "blond", "red", "ginger", "grey", "pink" }, beards = { "none", "stubble", "short", "full", "goatee", "moustache" };
        static readonly string[] tops = { "tee_black", "tee_band", "tee_white", "tank_black", "longsleeve_black", "hoodie_black", "hoodie_grey", "shirt_black", "jacket_denim" }, legs = { "jeans_black", "jeans_blue", "cargo_black", "cargo_olive", "shorts_black", "skirt_black" }, extras = { "", "tattoo_arms", "tattoo_neck", "beanie", "cap", "glasses" };
        static readonly Color[] skinC = { K.Hex("E9C3A6"), K.Hex("C99A74"), K.Hex("B07E57"), K.Hex("7E5236"), K.Hex("4A2F22") }, tintC = { K.Hex("17161A"), K.Hex("4B3323"), K.Hex("C9A662"), K.Hex("8E2F1E"), K.Hex("B5622B"), K.Hex("8D8F92"), K.Hex("D9709B") };
        static readonly Role[] roles = Craft.Band.Concat(Craft.Crew).ToArray(); static Role Trade => roles[role]; static bool Plays => Craft.Plays(Trade);

        public static void Show() { if (name == null) Fresh(); page = 0; Menu.Form(Draw); }
        static void Fresh() { name = ""; nick = ""; band = "Cendre Froide"; city = "Paris"; partner = "Lou"; note = ""; temper = 0; life = 0; they = 2; age = 31; role = 2; going = 1; money = 1; road = 2; worry = 2; morning = 1; body = 0; build = 1; pair = true; kids = false; tongues = new HashSet<int> { Say.french ? 1 : 0, 0 }; if (city == "Paris") tongues.Add(1); look = new Look { seed = 77, skin = "light", hair = "messy", hairColour = "brown", beard = "stubble", top = "tee_black", legs = "jeans_black", extra = "tattoo_arms" }; }
        internal static void Turn(int to) { page = to; Menu.Redraw(); }
        internal static bool Back() { if (page == 0) { Close(); return false; } page--; Menu.Redraw(); return true; }
        internal static void Close() { if (studio != null) UnityEngine.Object.Destroy(studio); studio = null; sitter = null; lens = null; wore = null; }

        static void Draw(RectTransform r)
        {
            var i = K.Paint(K.Full(r, "door"), new Color(.55f, .55f, .55f)); i.sprite = K.Picture("door"); var f = i.gameObject.AddComponent<AspectRatioFitter>(); f.aspectMode = AspectRatioFitter.AspectMode.EnvelopeParent; f.aspectRatio = 16f / 9; Studio();
            var p = new Paper(r, -270, -4, 820, 1010, -.5f, 62); p.y = 34; p.Say(T("Who are you?", "C'est qui ?"), K.Big, 84, Paper.Ink, 0, -4); p.Say(Trade == Role.TourManager ? T("Judith, management. You're taking over the tour from tonight. Fill this in as if you had to check it yourself. You will.", "Judith, management. Tu reprends la tournée à partir de ce soir. Remplis ça comme si tu devais le vérifier toi-même. Ce sera le cas.") : T("Nadia here, your tour manager from tonight. I need this before the bus leaves. Two minutes, no essays.", "C'est Nadia, ta régisseuse à partir de ce soir. Il me faut ça avant que le bus parte. Deux minutes, pas de roman."), K.Print, 19.5f, Paper.Ink, 14); p.Rule(4, 18); float top = p.y; if (page == 0) You(p); else if (page == 1) Looks(p); else if (page == 2) House(p); else Road(p);
            string[] tabs = { T("You", "Toi"), T("Your pass", "Ton pass"), T("Home", "Chez toi"), T("The road", "La route") }; float x = 48; for (int n = 0; n < 4; n++) { int k = n; var b = K.Box(p.at, "page " + n, x, 938, 122, 44); K.Text(b, tabs[n], n == page ? K.PrintB : K.Print, 20.5f, n == page ? Paper.Ink : Paper.Grey, 0, 0, 122, 44, TextAlignmentOptions.Center, false); if (n == page) K.Fill(b, Paper.Ink, 16, 39, 90, 3); Paper.Mark(b, () => { page = k; Menu.Redraw(); }); x += 124; }
            var next = K.Box(p.at, "next", 820 - 62 - 178, 934, 196, 50); if (page < 3) { K.Text(next, T("Next page", "Page suivante"), K.PrintB, 24, Paper.Ink, 0, 0, 180, 50, TextAlignmentOptions.Right, false); Paper.Mark(next, () => { page++; Menu.Redraw(); }); } else { K.Text(next, T("Sign it", "Signer"), K.PrintB, 27, Paper.Ink, 0, 0, 180, 50, TextAlignmentOptions.Right, false); Paper.Mark(next, Sign); }
            Pass(r, 500, -10); Tell();
        }

        static void You(Paper p)
        {
            float y = p.y; p.Write(T("Name", "Nom"), name, T("first and last", "prénom et nom"), v => { name = v; Tell(); }, 0, 420); p.y = y; p.Write(T("What people call you", "Comment on t'appelle"), nick, T("if it's different", "si c'est différent"), v => { nick = v; Tell(); }, 452, 244); p.y += 4; p.Write(T("The band", "Le groupe"), band, "Cendre Froide", v => { band = v; Tell(); }, 0, 420); p.y += 6;
            p.Choice(T("You play", "Tu joues"), Craft.Band.Select(Trade_).ToArray(), n => n == role, n => { role = n; Menu.Redraw(); }, 0, 0, 20.5f); p.Choice(T("or you make it possible", "ou tu rends la chose possible"), Craft.Crew.Select(Trade_).ToArray(), n => n + Craft.Band.Length == role, n => { role = n + Craft.Band.Length; Menu.Redraw(); }, 0, 0, 20.5f); p.y += 2;
            y = p.y; p.Write(T("Home town", "Ta ville"), city, "", v => city = v, 0, 420); p.y = y; Step(p, T("Age", "Âge"), age.ToString(), d => { age = Mathf.Clamp(age + d, 18, 62); look.age = age; Menu.Redraw(); }, 452); p.y = y + 92;
            string[] t = { "English", "Français", "Deutsch", "Español", "Nederlands", "Português" }; p.Choice(T("You can hold a conversation in", "Tu tiens une conversation en"), t, tongues.Contains, n => { if (!tongues.Remove(n) || tongues.Count == 0) tongues.Add(n); Menu.Redraw(); });
            p.y += 2; p.Choice(T("Before ten in the morning you are", "Avant dix heures du matin, tu es"), new[] { T("a person", "quelqu'un"), T("a rumour", "une rumeur"), T("a threat", "une menace") }, n => n == morning, n => { morning = n; Menu.Redraw(); });
        }
        static string Trade_(Role r) => Craft.Name(r).In(Say.french);
        static void Step(Paper p, string label, string value, Action<int> by, float x) { K.Text(p.at, label, K.Print, 17.5f, Paper.Grey, p.edge + x, p.y, 200, 24, TextAlignmentOptions.Left, false); var a = K.Box(p.at, label + "-", p.edge + x - 8, p.y + 26, 40, 40); K.Text(a, "–", K.PrintB, 26, Paper.Ink, 0, 0, 40, 38, TextAlignmentOptions.Center, false); Paper.Mark(a, () => by(-1)); K.Text(p.at, value, K.Pen, 34, Paper.Ball, p.edge + x + 34, p.y + 24, 100, 44, TextAlignmentOptions.Center, false); var b = K.Box(p.at, label + "+", p.edge + x + 136, p.y + 26, 40, 40); K.Text(b, "+", K.PrintB, 26, Paper.Ink, 0, 0, 40, 38, TextAlignmentOptions.Center, false); Paper.Mark(b, () => by(1)); }

        static void Looks(Paper p)
        {
            void Pick(string label, string[] ids, string[] words, string on, Action<string> set) => p.Choice(label, words, n => ids[n] == on, n => { set(ids[n]); Menu.Redraw(); }, 0, 0, 20.5f); float y = p.y;
            p.Chips(T("Skin", "Peau"), skinC, Array.IndexOf(skins, look.skin), n => { look.skin = skins[n]; Menu.Redraw(); }); p.y = y; p.Chips(T("Hair colour", "Couleur de cheveux"), tintC, Array.IndexOf(tints, look.hairColour), n => { look.hairColour = tints[n]; Menu.Redraw(); }, 330); p.y += 4;
            Pick(T("Hair", "Cheveux"), hairs, Say.french ? new[] { "tondeuse", "courts", "en bataille", "bouclés", "dégradé", "undercut", "carré", "longs", "queue de cheval", "chignon", "tresse", "locks", "aucun" } : new[] { "buzz cut", "short", "messy", "curly", "fade", "undercut", "bob", "long", "ponytail", "bun", "braid", "locs", "none" }, look.hair, v => look.hair = v); Pick(T("Beard", "Barbe"), beards, Say.french ? new[] { "aucune", "trois jours", "courte", "pleine", "bouc", "moustache" } : new[] { "none", "stubble", "short", "full", "goatee", "moustache" }, look.beard, v => look.beard = v);
            y = p.y; p.Choice(T("Body", "Corps"), new[] { "1", "2" }, n => n == body, n => { body = n; look.woman = n == 1; Menu.Redraw(); }, 0, 140, 20.5f); p.y = y; p.Choice(T("Build", "Carrure"), new[] { T("light", "fine"), T("medium", "moyenne"), T("solid", "solide") }, n => n == build, n => { build = n; look.weight = n == 0 ? .3f : n == 1 ? .5f : .72f; Menu.Redraw(); }, 150, 330, 20.5f); p.y = y; Step(p, T("Height", "Taille"), look.height.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture), d => { look.height = Mathf.Clamp(look.height + d * .02f, 1.5f, 2.02f); Menu.Redraw(); }, 516); p.y = y + 78;
            Pick(T("What you wear every day of your life", "Ce que tu portes tous les jours de ta vie"), tops, Say.french ? new[] { "t-shirt noir", "t-shirt de groupe", "t-shirt blanc", "débardeur", "manches longues", "hoodie noir", "hoodie gris", "chemise noire", "veste en jean" } : new[] { "black tee", "band tee", "white tee", "tank top", "long sleeves", "black hoodie", "grey hoodie", "black shirt", "denim jacket" }, look.top, v => look.top = v);
            Pick(T("And below", "Et en bas"), legs, Say.french ? new[] { "jean noir", "jean bleu", "cargo noir", "cargo kaki", "short", "jupe" } : new[] { "black jeans", "blue jeans", "black cargos", "olive cargos", "shorts", "skirt" }, look.legs, v => look.legs = v); Pick(T("Plus", "Avec"), extras, Say.french ? new[] { "rien", "bras tatoués", "cou tatoué", "bonnet", "casquette", "lunettes" } : new[] { "nothing", "tattooed arms", "tattooed neck", "beanie", "cap", "glasses" }, look.extra, v => look.extra = v);
        }

        static void House(Paper p)
        {
            p.Choice(T("Is somebody waiting for you at home?", "Est-ce que quelqu'un t'attend à la maison ?"), new[] { T("yes", "oui"), T("no", "non") }, n => n == (pair ? 0 : 1), n => { pair = n == 0; Menu.Redraw(); }); p.y += 4;
            if (pair) { p.Write(T("Their name, and I'll need the number too", "Son prénom, et il me faudra aussi le numéro"), partner, "", v => partner = v, 0, 420); p.y += 6; p.Choice(T("How is that going?", "Ça se passe comment, vous deux ?"), new[] { T("good", "bien"), T("we're trying", "on essaie"), T("badly", "mal"), T("next question", "question suivante") }, n => n == going, n => { going = n; Menu.Redraw(); }); p.Choice(T("The two of you", "Vous deux"), new[] { T("live together", "sous le même toit"), T("only just met", "tout nouveau"), T("have a child", "un enfant"), T("live far apart", "loin l'un de l'autre"), T("both on the road", "tous les deux sur la route") }, n => n == life, n => { life = n; Menu.Redraw(); }, 0, 0, 20.5f);
                p.Choice(T("When they are hurt, they", "Quand ça fait mal"), new[] { T("say so", "ça se dit"), T("get very dry", "ça devient très sec"), T("worry", "ça s'inquiète"), T("never write twice", "ça n'écrit pas deux fois") }, n => n == temper, n => { temper = n; Menu.Redraw(); }); p.Choice(T("I should say", "Je dois dire"), new[] { T("he", "il"), T("she", "elle"), T("they", "iel") }, n => n == they, n => { they = n; Menu.Redraw(); }); p.y += 2; }
            if (!pair) p.Choice(T("Children?", "Des enfants ?"), new[] { T("yes", "oui"), T("no", "non") }, n => n == (kids ? 0 : 1), n => { kids = n == 0; Menu.Redraw(); }); p.y += 4; p.Choice(T("Money, honestly", "L'argent, franchement"), new[] { T("fine", "ça va"), T("tight", "juste"), T("please pay me on time", "payez-moi à l'heure svp") }, n => n == money, n => { money = n; Menu.Redraw(); });
            p.y += 6; p.Say(T("This stays between us. In week three somebody's phone always rings at the wrong moment. I would rather know whose.", "Ça reste entre nous. En troisième semaine, un téléphone sonne toujours au mauvais moment. Je préfère savoir lequel."), K.Print, 19.5f, Paper.Grey, 0, 0, 600);
        }

        static void Road(Paper p)
        {
            p.Choice(T("How long have you been doing this?", "Tu fais ça depuis combien de temps ?"), new[] { T("first real tour", "première vraie tournée"), T("a few years", "quelques années"), T("ten years", "dix ans"), T("I stopped counting", "je ne compte plus") }, n => n == road, n => { road = n; Menu.Redraw(); }); p.y += 8;
            p.Choice(T("What keeps you awake, when it isn't Kéké?", "Qu'est-ce qui t'empêche de dormir, quand c'est pas Kéké ?"), Worries().ToArray(), n => n == worry, n => { worry = n; Menu.Redraw(); }); p.y += 8; p.Write(T("Anything I should know?", "Quelque chose que je devrais savoir ?"), note, T("one line, or nothing", "une ligne, ou rien"), v => note = v, 0, 0, 30); p.y += 16;
            p.Say(Morning(), K.Print, 19.5f, Paper.Ink, 8, 0, 620); p.Say(T("Bus call is bus call.", "L'heure du bus, c'est l'heure du bus."), K.Print, 19.5f, Paper.Ink, 26); p.Say(T("Signature", "Signature"), K.Print, 17.5f, Paper.Grey, 0); var s = K.Text(p.at, Short(), K.Pen, 52, Paper.Ball.A(.35f), p.edge + 8, p.y + 6, 420, 70, TextAlignmentOptions.Left, false); s.rectTransform.localRotation = Quaternion.Euler(0, 0, 3); K.Fill(p.at, Paper.Line, p.edge, p.y + 74, 420, 1.5f);
        }
        static string Morning()
        {
            switch (Trade)
            {
                case Role.Driver: return T("You drive from a quarter past one. The rest of the day you sleep, in your bunk, and I kill whoever slams a door.", "Tu conduis à partir d'une heure et quart. Le reste de la journée tu dors, dans ta bannette, et je tue celui qui claque une porte.");
                case Role.Cook: return T("Nineteen people, twice a day, in somebody else's kitchen. The list of who can't eat what is on the wall. Read it twice.", "Dix-neuf personnes, deux fois par jour, dans la cuisine de quelqu'un d'autre. La liste de qui ne mange pas quoi est au mur. Lis-la deux fois.");
                case Role.TourManager: return T("Load-in is at ten. You are the one who says so.", "Le load-in est à dix heures. C'est toi qui le dis."); case Role.PromoterRep: return T("Load-in is at ten. Your agency's name is on the door, so be next to it.", "Le load-in est à dix heures. Le nom de ton agence est sur la porte, alors mets-toi à côté.");
                default: return Plays ? T("Load-in is at ten. You don't have to be there. People notice who is.", "Le load-in est à dix heures. Rien ne t'oblige à y être. On remarque qui y est.") : T("Load-in is at ten. You're in it.", "Le load-in est à dix heures. T'en es.");
            }
        }
        static List<string> Worries() => !Plays ? new List<string> { T("my back", "mon dos"), T("my ears", "mes oreilles"), T("missing a cue in front of everybody", "rater un top devant tout le monde"), T("what I'm missing at home", "ce que je rate à la maison"), T("money", "l'argent"), T("that they'd manage without me", "qu'ils s'en sortent très bien sans moi"), T("what I'd be without this", "ce que je serais sans ça") } : new List<string> { T("my hands", "mes mains"), T("my voice", "ma voix"), T("that I'm not good enough", "ne pas être à la hauteur"), T("what I'm missing at home", "ce que je rate à la maison"), T("money", "l'argent"), T("the band falling apart", "que le groupe explose"), T("what I'd be without this", "ce que je serais sans ça") };
        static string Short() => !string.IsNullOrWhiteSpace(nick) ? nick.Trim() : string.IsNullOrWhiteSpace(name) ? T("Your name", "Ton nom") : name.Trim().Split(' ')[0];

        // ---- the pass
        static TextMeshProUGUI passName, passBand; static RectTransform figure;
        static void Pass(RectTransform r, float cx, float cy)
        {
            const float w = 460, h = 720; var ribbon = K.Pin(r, "lanyard", .5f, 1, cx, 40, 30, 200); K.Paint(ribbon, K.Hex("101113")); ribbon.localRotation = Quaternion.Euler(0, 0, 1.5f); var c = K.Pin(r, "pass", .5f, .5f, cx, cy - 26, w, h); c.localRotation = Quaternion.Euler(0, 0, 1.8f); K.Art(c, "soft", Color.black.A(.8f), -90, -70, w + 180, h + 160); K.Fill(c, K.Hex("DDE2E4"), 0, 0, w, h, 22); K.Fill(c, K.Hex("18191C"), 9, 9, w - 18, h - 18, 15); K.Fill(c, K.Hex("0B0C0D"), w / 2 - 34, 20, 68, 13, 6.5f);
            passBand = K.Text(c, "", K.Big, 66, K.Hex("ECEDEB"), 30, 44, w - 60, 76, TextAlignmentOptions.Left, false); passBand.enableAutoSizing = true; passBand.fontSizeMax = 72; passBand.fontSizeMin = 26; K.Text(c, T("Europe, spring 2027", "Europe, printemps 2027"), K.Print, 21, K.Hex("ECEDEB", .72f), 32, 118, w - 60, 28, TextAlignmentOptions.Left, false); var ph = K.Box(c, "photo", 30, 160, w - 60, w - 60); K.Paint(ph, K.Hex("8F979B")); figure = ph; Stand(ph, w - 60); if (Photo != null && lens != null) { var im = K.Full(ph, "picture").gameObject.AddComponent<RawImage>(); im.texture = Photo; im.raycastTarget = false; im.enabled = false; Menu.Run(Develop(im)); }
            K.Fill(c, K.Yellow, 9, 574, w - 18, 12); passName = K.Text(c, "", K.PrintB, 36, K.Hex("ECEDEB"), 32, 598, w - 64, 46, TextAlignmentOptions.Left, false); K.Text(c, (Plays ? T("Band, all areas", "Groupe, accès total") : T("Crew, all areas", "Équipe, accès total")) + ". " + Cap(Trade_(Trade)), K.Print, 21, K.Hex("ECEDEB", .72f), 32, 644, w - 64, 30, TextAlignmentOptions.Left, false); K.Art(c, "gloss", Color.white, 0, 0, w, h);
        }
        // The drawn figure stands in until the real body has been made.
        static System.Collections.IEnumerator Develop(RawImage im) { while (im != null) { bool there = sitter != null && sitter.GetComponentInChildren<Renderer>() != null; if (there != im.enabled) { if (there) yield return new WaitForSecondsRealtime(.25f); if (im != null) im.enabled = there; } yield return new WaitForSecondsRealtime(.15f); } }
        static string Cap(string s) => char.ToUpper(s[0]) + s.Substring(1);
        // No bodies yet: a cut-out of a person in the right colours.
        static void Stand(RectTransform ph, float d)
        {
            var m = ph.gameObject.AddComponent<RectMask2D>(); Color skin = skinC[Mathf.Max(0, Array.IndexOf(skins, look.skin))], hair = tintC[Mathf.Max(0, Array.IndexOf(tints, look.hairColour))], top = look.top.Contains("white") ? K.Hex("D9DBDB") : look.top.Contains("grey") ? K.Hex("7B8084") : look.top.Contains("denim") ? K.Hex("40587A") : K.Hex("1A1B1E"); float cx = d / 2, wide = build == 0 ? .84f : build == 1 ? 1 : 1.18f; bool big = look.hair == "long" || look.hair == "locs" || look.hair == "curly" || look.hair == "bob";
            if (big) K.Fill(ph, hair, cx - 76, 78, 152, look.hair == "bob" ? 150 : look.hair == "curly" ? 128 : 230, 70); K.Fill(ph, top, cx - 142 * wide, 286, 284 * wide, 220, 64); K.Fill(ph, skin * new Color(.88f, .88f, .88f, 1), cx - 34, 220, 68, 96, 30); K.Fill(ph, skin, cx - 58, 88, 116, 156, 57); if (look.beard != "none") K.Fill(ph, hair.A(look.beard == "stubble" ? .35f : 1), cx - (look.beard == "goatee" ? 24 : 54), look.beard == "moustache" ? 184 : 190, look.beard == "goatee" ? 48 : 108, look.beard == "moustache" ? 12 : 58, look.beard == "moustache" ? 6 : 27); if (look.hair != "bald") K.Fill(ph, hair, cx - 62, 78, 124, look.hair == "buzz" || look.hair == "fade" ? 40 : 58, look.hair == "buzz" ? 20 : 29); if (look.hair == "bun") K.Fill(ph, hair, cx - 26, 46, 52, 52, 26); if (look.extra == "beanie" || look.extra == "cap") K.Fill(ph, K.Hex("26282C"), cx - 66, 66, 132, 70, 34);
        }

        // ---- a corner with a grey sheet and two lamps, far from everything, for the real body
        static void Studio()
        {
            if (Make.Body == null || studio != null) return; Photo = Photo != null ? Photo : new RenderTexture(800, 800, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB) { name = "Pass photo" }; studio = new GameObject("Pass studio"); studio.transform.position = new Vector3(0, -2000, 0); mark = new GameObject("mark").transform; mark.SetParent(studio.transform, false);
            var c = new GameObject("lens"); c.transform.SetParent(studio.transform, false); lens = c.AddComponent<Camera>(); lens.targetTexture = Photo; lens.fieldOfView = 20; lens.nearClipPlane = .1f; lens.farClipPlane = 12; lens.depth = -40; 
#if DS_HDRP
            var hd = c.AddComponent<HDAdditionalCameraData>(); hd.clearColorMode = HDAdditionalCameraData.ClearColorMode.Color; hd.backgroundColorHDR = K.Hex("8F979B"); hd.volumeLayerMask = 1 << 31; hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.SubpixelMorphologicalAntiAliasing;
#else
            lens.clearFlags = CameraClearFlags.SolidColor; lens.backgroundColor = K.Hex("8F979B"); var ud = c.AddComponent<UniversalAdditionalCameraData>(); ud.renderPostProcessing = true; ud.volumeLayerMask = 1 << 31; ud.renderShadows = false;
#endif
            var v = new GameObject("exposure") { layer = 31 }; v.transform.SetParent(studio.transform, false); var vo = v.AddComponent<Volume>(); vo.isGlobal = true; vo.priority = 100; var pr = ScriptableObject.CreateInstance<VolumeProfile>(); vo.sharedProfile = pr; 
#if DS_HDRP
            var ex = pr.Add<Exposure>(); ex.mode.Override(ExposureMode.Fixed); ex.fixedExposure.Override(8.6f);
#endif
            var tm = pr.Add<Tonemapping>(); tm.mode.Override(TonemappingMode.ACES);
            Lamp(new Vector3(-1.1f, 2.3f, 1.7f), 5200, 1.1f); Lamp(new Vector3(1.6f, 1.6f, 1.2f), 1500, .8f); void Lamp(Vector3 at, float lm, float warm) { var g = new GameObject("lamp"); g.transform.SetParent(studio.transform, false); g.transform.localPosition = at; g.transform.LookAt(studio.transform.position + Vector3.up * 1.5f); var l = g.AddComponent<Light>(); l.type = LightType.Spot; l.spotAngle = 60; l.range = 8; 
#if DS_HDRP
                g.AddComponent<HDAdditionalLightData>();
#endif
                l.lightUnit = LightUnit.Lumen; l.intensity = lm; l.color = warm > 1 ? new Color(1, .93f, .85f) : new Color(.85f, .92f, 1); }
        }

        // Something changed: the pass, the photograph, and whoever listens.
        static void Tell()
        {
            if (passBand != null) passBand.text = string.IsNullOrWhiteSpace(band) ? " " : band.Trim(); if (passName != null) passName.text = Short(); draft = Person(); Changed?.Invoke(draft); if (Make.Body == null || studio == null) return; string now = string.Join(",", look.skin, look.hair, look.hairColour, look.beard, look.top, look.legs, look.extra, look.woman, look.weight, look.height, look.age); if (now == wore && sitter != null) return; wore = now;
            if (sitter != null) UnityEngine.Object.Destroy(sitter.gameObject); sitter = Make.Body(draft, mark); if (sitter == null) return; sitter.transform.localPosition = Vector3.zero; sitter.transform.localRotation = Quaternion.identity; sitter.who = draft; sitter.Show(true); sitter.Pose("stand", "idle"); var nav = sitter.GetComponent<UnityEngine.AI.NavMeshAgent>(); if (nav != null) nav.enabled = false; float eye = look.height - .10f; lens.transform.localPosition = new Vector3(.12f, eye - .03f, 1.75f); lens.transform.LookAt(studio.transform.position + new Vector3(0, eye - .10f, 0));
        }

        // ---- from the form to a person
        static Person Person()
        {
            string full = string.IsNullOrWhiteSpace(name) ? "Alex Moreau" : name.Trim(); string[] code = { "en", "fr", "de", "es", "nl", "pt" }; var w = Worries(); string[] fears = !Plays ? new[] { "Their back hurts more than they admit.", "There is a ringing in their ears that does not go away any more.", "They are afraid of missing a cue in front of four hundred people.", "They keep a list of what they have missed at home.", "They cannot pay next month's rent.", "They think the tour would manage very well without them.", "They do not know who they would be without this." } : new[] { "Their hands hurt more than they admit.", "Their voice is not what it was, and they know it.", "They are sure that one day somebody will notice they are not good enough.", "They keep a list of what they have missed at home.", "They cannot pay next month's rent.", "They think the band is coming apart and nobody says it.", "They do not know who they would be without this." };
            var p = new Person { id = "me", name = full, nick = string.IsNullOrWhiteSpace(nick) ? "" : nick.Trim(), from = city, age = age, role = roles[role], party = Party.Band, band = Band(), speaks = tongues.Select(t => code[t]).ToArray(), isPlayer = true, onTour = true, sleepsOnBus = true, look = new Look { seed = look.seed + full.Sum(c => c), woman = look.woman, height = look.height, weight = look.weight, age = age, skin = look.skin, hair = look.hair, hairColour = look.hairColour, beard = look.beard, top = look.top, legs = look.legs, shoes = look.shoes, extra = look.extra }, manner = morning == 0 ? "Easy company from the first minute of the day." : morning == 1 ? "Barely there before noon, good company after." : "Best left alone before coffee." };
            p.home = new Home { city = city, partner = pair ? (string.IsNullOrWhiteSpace(partner) ? "Lou" : partner.Trim()) : null, kids = pair ? life == 2 : kids, partnerMood = pair ? new[] { .8f, .55f, .28f, .2f }[going] : .7f, money = new[] { .7f, .38f, .12f }[money], missing = road == 0 ? .3f : .2f, note = fears[worry] + (string.IsNullOrWhiteSpace(note) ? "" : " " + note.Trim()) }; p.strainInside = .2f + (going > 1 && pair ? .15f : 0) + (money == 2 ? .1f : 0);
            p.traits = new Traits { warmth = morning == 0 ? .7f : .5f, temper = morning == 2 ? .6f : .35f, drive = .6f, wit = .6f, nerve = .4f + road * .13f, pride = .3f + road * .08f }; p.body = new Body { hands = Plays && worry == 0 ? .7f : 1, voice = Plays && worry == 1 ? .65f : 1, ears = (1 - road * .09f) * (!Plays && worry == 1 ? .78f : 1), back = (1 - road * .07f) * (!Plays && worry == 0 ? .74f : 1) }; Craft.Fit(p, Band()); return p;
        }
        // The same answers, the way Story wants them: Road.Start(seed, person, band, Create.Love).
        public static Love Love => name == null || !pair ? null : new DS.Sim.Love { temper = DS.Sim.Love.Tempers[temper], life = DS.Sim.Love.Lives[life], gender = they, kid = "Zoé" };
        static string Band() => string.IsNullOrWhiteSpace(band) ? "Cendre Froide" : band.Trim();
        static void Sign() { var p = Person(); Ev.Sound?.Invoke("pen"); Menu.Finish(p, Band()); }
    }
}
