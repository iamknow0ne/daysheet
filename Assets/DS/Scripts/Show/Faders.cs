using System.Collections.Generic;
using DS.Sim;
using UnityEngine;
using UnityEngine.UI;

namespace DS
{
    // A strip of desk along the bottom of the picture: names on tape, faders, a meter each, and the pencil mark where it sat at soundcheck.
    // Keys: A/D which one, W/S up and down. A finger takes the fader itself.
    public abstract partial class Job
    {
        protected class Faders
        {
            public readonly int n; public int at; public readonly float[] v, mark, meter; public readonly float[] alarm; readonly RectTransform[] strip; readonly Image[] back, cap, level, line, tape; readonly Text[] name; public readonly Image slab; readonly float tall = 150; public bool marks = true; public float reach = 1; int held = -1; public bool moved;

            public Faders(Job j, string[] names, float x = 0, float y = 248, float wide = 104)
            {
                n = names.Length; v = new float[n]; mark = new float[n]; meter = new float[n]; alarm = new float[n]; strip = new RectTransform[n]; back = new Image[n]; cap = new Image[n]; level = new Image[n]; line = new Image[n]; tape = new Image[n]; name = new Text[n];
                slab = j.Slab(j.ui, new Vector2(.5f, 0), new Vector2(x, y), new Vector2(n * wide + 26, 262), Dark); Jobs.lift = 330;
                for (int i = 0; i < n; i++)
                {
                    var b = back[i] = j.Slab(slab.transform, new Vector2(0, .5f), new Vector2(13 + wide * (i + .5f), 0), new Vector2(wide - 6, 246), new Color(1, 1, 1, .03f), 1.4f); strip[i] = b.rectTransform; Paw.areas.Add(strip[i]);
                    j.Box(b.transform, new Vector2(.5f, .5f), new Vector2(6, 22), new Vector2(4, tall + 26), new Color(0, 0, 0, .8f)); for (int k = 0; k <= 6; k++) j.Box(b.transform, new Vector2(.5f, .5f), new Vector2(27, 22 - tall / 2 + tall * k / 6), new Vector2(k == 4 ? 12 : 7, 1.5f), new Color(1, 1, 1, k == 4 ? .5f : .2f));
                    j.Box(b.transform, new Vector2(.5f, .5f), new Vector2(-31, 22), new Vector2(9, tall), new Color(0, 0, 0, .7f)); level[i] = j.Box(b.transform, new Vector2(.5f, .5f), new Vector2(-31, 22 - tall / 2), new Vector2(9, 2), Good); level[i].rectTransform.pivot = new Vector2(.5f, 0);
                    line[i] = j.Box(b.transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(24, 3), Warm); cap[i] = j.Slab(b.transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(38, 22), new Color(.80f, .81f, .83f), 3); j.Box(cap[i].transform, new Vector2(.5f, .5f), Vector2.zero, new Vector2(38, 2.5f), new Color(.08f, .08f, .09f));
                    tape[i] = j.Box(b.transform, new Vector2(.5f, 0), new Vector2(0, 21), new Vector2(wide - 12, 28), new Color(.90f, .88f, .80f)); tape[i].rectTransform.localRotation = Quaternion.Euler(0, 0, (i * 37 % 5 - 2) * .35f); name[i] = j.Label(tape[i].transform, 20, new Vector2(.5f, .5f), Vector2.zero, new Color(.09f, .09f, .12f)); name[i].rectTransform.sizeDelta = new Vector2(wide - 12, 28); name[i].text = names[i]; name[i].GetComponent<Shadow>().enabled = false;
                }
            }
            public void Rename(int i, string s) => name[i].text = s;
            public void Show(bool on) { if (slab.gameObject.activeSelf != on) slab.gameObject.SetActive(on); }

            // Moves what the hand moves; returns the change of the chosen one.
            public float Step(float dt, float speed = .55f)
            {
                moved = false; float was = v[at]; int s = Paw.Side; if (s != 0) { at = (at + s + n) % n; was = v[at]; } if (Paw.finger != null) { if (Paw.born) { held = -1; for (int i = 0; i < n; i++) if (Touched(strip[i], out _)) { held = at = i; was = v[i]; Paw.used = true; } } if (held >= 0 && RectTransformUtility.ScreenPointToLocalPointInRectangle(strip[held], Paw.finger.Value, null, out var p)) v[held] = Mathf.Lerp(v[held], Mathf.Clamp01((p.y - 22 + tall / 2) / tall), 1 - Mathf.Exp(-dt * 16)); } else held = -1;
                float up = held < 0 ? Mathf.Abs(Paw.Move.y) > .3f ? Paw.Move.y : 0 : 0; if (UnityEngine.InputSystem.Mouse.current != null && !Paw.glass) v[at] += Mathf.Clamp(UnityEngine.InputSystem.Mouse.current.scroll.ReadValue().y, -3, 3) * .02f; v[at] = Mathf.Clamp(v[at] + up * dt * speed, 0, reach); moved = Mathf.Abs(v[at] - was) > .0005f; return v[at] - was;
            }
            public void Draw(float t)
            {
                for (int i = 0; i < n; i++)
                {
                    float y0 = 22 - tall / 2; back[i].color = i == at ? new Color(1, 1, 1, .12f) : new Color(1, 1, 1, .03f); cap[i].rectTransform.anchoredPosition = new Vector2(6, y0 + v[i] * tall); cap[i].color = i == at ? Color.white : new Color(.72f, .73f, .75f); float m = Mathf.Clamp01(meter[i]); level[i].rectTransform.sizeDelta = new Vector2(9, Mathf.Max(2, m * tall));
                    float off = Mathf.Abs(meter[i] - mark[i]); bool ring = alarm[i] > 0 && Mathf.Repeat(t * 5, 1) < .6f; level[i].color = ring ? Bad : !marks ? new Color(.6f, .8f, .7f) : off < .07f ? Good : off < .15f ? Warm : new Color(1, .6f, .3f); line[i].enabled = marks; line[i].rectTransform.anchoredPosition = new Vector2(-31, y0 + mark[i] * tall); tape[i].color = ring ? new Color(1, .55f, .4f) : new Color(.90f, .88f, .80f);
                }
            }
        }
    }
}
