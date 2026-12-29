using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // Load-out: the last case of the day goes in the trailer. You stand inside; cases come up the ramp; you say where, turn them, push. Heavy low, tomorrow's first case last, merch by the door.
    public class LoadoutJob : Job
    {
        public override string Title => Say.T("Load-out", "Le chargement"); const float C = .30f, H = .24f; const int W = 8, T = 9, D = 13; readonly bool[,,] full = new bool[W, T, D]; Transform room;
        class Piece { public string name, en, fr; public int w, h, d; public float kg; public int order; } static Piece P(string n, string en, string fr, int w, int h, int d, float kg, int order) => new Piece { name = n, en = en, fr = fr, w = w, h = h, d = d, kg = kg, order = order };
        readonly List<Piece> left = new List<Piece> { P("Case_Trunk", "Backline trunk", "Malle backline", 4, 3, 2, 90, 1), P("Case_Drums", "Drums, one", "Batterie, une", 4, 4, 3, 120, 0), P("Case_Trunk", "Second trunk", "Deuxième malle", 4, 3, 2, 85, 1), P("Case_Vault", "Guitars. Standing up.", "Les guitares. Debout.", 3, 6, 2, 70, 2), P("Case_Drums", "Drums, two", "Batterie, deux", 4, 4, 3, 95, 0), P("Case_Cable", "Cable", "Les câbles", 3, 3, 2, 60, 1), P("Case_Half", "Pedals and spares", "Pédales et pièces", 2, 3, 2, 45, 2), P("Rack", "Rack. Don't tip it.", "Le rack. Tu le penches pas.", 2, 4, 2, 55, 3), P("Case_Lights", "Floor package, still hot", "Les lumières, encore chaudes", 3, 4, 2, 65, 1), P("Case_Guitar", "Spare guitar", "Guitare de secours", 4, 1, 2, 12, 2), P("Case_Merch", "Merch", "Le merch", 3, 4, 2, 40, 3) };
        Piece now; Transform body; int x, y, z; bool turned; Vector3 at; float hold, sum, count; int placed, asked, squeezed; string say; readonly List<int> depths = new List<int>(); AudioSource roll; int lastX; bool pushing;

        protected override void Open()
        {
            room = new GameObject("trailer").transform; room.SetParent(set); room.position = new Vector3(-6.2f, -60, -40); var wood = Res.Load<Material>("Show/Mat/ply"); var alu = Res.Load<Material>("Show/Mat/alu"); float w = W * C + .06f, h = T * H + .1f, d = D * C;
            void Wall(Vector3 p, Vector3 s, Material m) { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.transform.SetParent(room, false); g.transform.localPosition = p; g.transform.localScale = s; if (m != null) g.GetComponent<MeshRenderer>().sharedMaterial = m; Destroy(g.GetComponent<Collider>()); }
            Wall(new Vector3(0, -.02f, d / 2), new Vector3(w, .04f, d + 1.4f), wood); Wall(new Vector3(-w / 2 - .02f, h / 2, d / 2), new Vector3(.04f, h, d), wood); Wall(new Vector3(w / 2 + .02f, h / 2, d / 2), new Vector3(.04f, h, d), wood); Wall(new Vector3(0, h / 2, d + .02f), new Vector3(w, h, .04f), wood); Wall(new Vector3(0, h + .02f, d / 2), new Vector3(w, .04f, d), alu); for (int s = -1; s < 2; s += 2) for (int i = 0; i < 2; i++) Wall(new Vector3(s * (w / 2 - .012f), .5f + i * .8f, d / 2), new Vector3(.02f, .05f, d), alu); for (int s = -1; s < 2; s += 2) Wall(new Vector3(s * w / 2, h / 2, 0), new Vector3(.07f, h, .06f), alu);
            Lamp_(room.TransformPoint(new Vector3(-.5f, 2.6f, -2.3f)), room.TransformPoint(new Vector3(.2f, .6f, 2.4f)), 900, 85, new Color(1, .78f, .5f)); Lamp_(room.TransformPoint(new Vector3(.7f, 2.0f, .4f)), room.TransformPoint(new Vector3(-.2f, .3f, 3)), 160, 120, new Color(.8f, .9f, 1)); cam.fieldOfView = 60; Sounds.duck = .6f; Speak(Role.Backline, "You're in the box? Good. I'll send them up. Ask if you don't know.", "T'es dans la boîte ? Nickel. Je t'envoie ça. Demande si tu sais pas.", 3.5f); Tip("A/D: where    W/S: lift    R: turn    E: push it in    F: ask " + Mate, "A/D : où    W/S : lever    R : tourner    E : pousser    F : demander à " + Mate); Next();
        }
        static string Mate => (Who(Role.Backline) ?? Who(Role.Stagehand))?.Short ?? "Dylan";
        void Next()
        {
            if (left.Count == 0) { Strap(); return; } now = left[0]; left.RemoveAt(0); body = Thing(now.name, room.position, Quaternion.identity).transform; body.SetParent(room, false); turned = false; x = (W - now.w) / 2; y = 0; z = 0; at = Local(x, 0, -4) + Vector3.down * .3f; pushing = false; Speak(Role.Backline, now.en + ".", now.fr + ".", 1.8f); Play("wheel_squeak", .25f);
        }
        int Wd => turned ? now.d : now.w; int Dp => turned ? now.w : now.d; Vector3 Local(int i, int j, int k) => new Vector3((i + Wd / 2f - W / 2f) * C, j * H, (k + Dp / 2f) * C);
        bool Fits(int i, int j, int k) { if (i < 0 || j < 0 || i + Wd > W || j + now.h > T || k + Dp > D) return false; for (int a = i; a < i + Wd; a++) for (int b = j; b < j + now.h; b++) for (int c = Mathf.Max(0, k); c < k + Dp; c++) if (full[a, b, c]) return false; return true; }
        int Slide(int i, int j) { int k = -Dp; if (!Fits(i, j, -Dp + 0) && false) return -99; int best = -99; for (k = 0; k + Dp <= D; k++) { if (!Fits(i, j, k)) break; if (Under(i, j, k)) best = k; } return best; }
        bool Under(int i, int j, int k) { if (j == 0) return true; int n = 0; for (int a = i; a < i + Wd; a++) for (int c = k; c < k + Dp; c++) if (full[a, j - 1, c]) n++; return n >= Wd * Dp * .7f; }

        protected override void Step(float dt)
        {
            if (now == null) return; if (!pushing)
            {
                int s = Paw.Side; if (s != 0) x = Mathf.Clamp(x + s, 0, W - Wd); int u = Paw.Rise; if (u != 0) { y = Mathf.Clamp(y + u, 0, T - now.h); if (u > 0 && y > 0 && now.kg > 80) Play("breath", .5f); } if (Paw.Alt && now.name != "Case_Vault") { turned = !turned; x = Mathf.Clamp(x, 0, W - Wd); Play("wheel_squeak", .2f); }
                var k = UnityEngine.InputSystem.Keyboard.current; var gp = UnityEngine.InputSystem.Gamepad.current; if ((k != null && k.fKey.wasPressedThisFrame) || (gp != null && gp.buttonNorth.wasPressedThisFrame)) Ask(); z = Slide(x, y); if (Paw.Do) { if (z < -50) { Play("case_close", .4f); squeezed++; if (squeezed % 3 == 1) Speak(Role.Backline, y > 0 ? "It has to stand on something." : "It won't go. Turn it, or lift it.", y > 0 ? "Faut qu'elle pose sur quelque chose." : "Ça passe pas. Tourne-la, ou lève-la.", 2.2f); } else { pushing = true; if (roll == null) roll = Sounds.It?.Loop("case_roll", room, .5f); if (roll != null) roll.volume = .55f; } }
                at = Vector3.Lerp(at, Local(x, y, -Dp) + new Vector3(0, y > 0 ? .02f : 0, -.10f), 1 - Mathf.Exp(-dt * 7));
            }
            else { var to = Local(x, y, z); at = Vector3.MoveTowards(at, to, dt * Mathf.Lerp(2.2f, 1.1f, now.kg / 120)); if ((at - to).sqrMagnitude < .0004f) Land(); }
            body.localPosition = at; body.localRotation = Quaternion.Euler(0, turned ? 90 : 0, 0);
        }
        void Land()
        {
            for (int a = x; a < x + Wd; a++) for (int b = y; b < y + now.h; b++) for (int c = z; c < z + Dp; c++) full[a, b, c] = true; if (roll != null) roll.volume = 0; Play(now.kg > 60 ? "case_close" : "latch", .8f); placed++; float low = 1 - y * H * now.kg / 90, deep = now.order >= 3 ? z < 7 ? 1 : .35f : now.order == 0 ? z > 6 ? 1 : .5f : .85f; sum += Mathf.Clamp01(low) * .5f + deep * .5f; count++;
            if (y > 2 && now.kg > 80) Speak(Role.Backline, "That one up there? On your toes, then.", "Celle-là, en haut ? Bah, sur tes pieds alors.", 2.4f); else if (now.name == "Case_Merch" && z > 8) Speak(Role.Backline, "Cléa's going to need that first. You tell her.", "Cléa en a besoin en premier. C'est toi qui lui dis.", 2.6f); body = null; Next();
        }
        // Asking costs nothing and is remembered well.
        void Ask() { asked++; int bx = 0, by = 0; float top = -99; bool t0 = turned; bool bt = turned; foreach (var tr in new[] { false, true }) { if (tr && now.name == "Case_Vault") continue; turned = tr; for (int i = 0; i + Wd <= W; i++) for (int j = 0; j + now.h <= T; j++) { int k = Slide(i, j); if (k < 0) continue; float v = k * (now.order >= 3 ? .3f : 1) - j * now.kg * .05f - (i == 0 || i + Wd == W ? 0 : .6f); if (v > top) { top = v; bx = i; by = j; bt = tr; } } } if (top < -90) { turned = t0; Speak(Role.Backline, "Leave it, that one rides with the driver.", "Laisse, celle-là monte avec le chauffeur.", 2.4f); Destroy(body.gameObject); sum += .3f; count++; Next(); return; } turned = bt; x = bx; y = by; Speak(Role.Backline, by > 0 ? "Up there. On three." : bx == 0 ? "Hard left, all the way." : bx + Wd == W ? "Right-hand wall." : "Middle.", by > 0 ? "Là-haut. À trois." : bx == 0 ? "À gauche toute, au fond." : bx + Wd == W ? "Contre le mur de droite." : "Au milieu.", 2); if (asked == 2) Like(Role.Backline, .04f, .08f, "asked where things go instead of guessing."); }
        void Strap() { Play("ratchet", .8f); Play("ratchet", .7f); Like(Role.Backline, .06f, .16f, "stayed for the whole load-out and packed the trailer."); if (Tour.me != null) Tour.me.body.back -= .05f; Speak(Role.Backline, "That's a pack. Pizza's in the front lounge.", "Ça, c'est rangé. Y a de la pizza dans le salon du bas.", 3); End(Worth); }
        protected override float Worth => count > 0 ? Mathf.Clamp01(sum / Mathf.Max(count, 11) - squeezed * .01f) : 0;
        protected override void View() { float lean = Mathf.Sin(t * .9f) * .012f; var e = room.TransformPoint(new Vector3((x + Wd / 2f - W / 2f) * C * .25f + lean, 1.72f, -2.35f)); cam.transform.SetPositionAndRotation(e, Quaternion.LookRotation(room.TransformPoint(new Vector3(0, .82f, 2.0f)) - e)); }
        protected override void Close() { Sounds.duck = 1; }
    }
}
