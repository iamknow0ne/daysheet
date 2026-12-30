using System;
using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // What the player is busy with. Any spot in the world offers what its place is for: a bunk sleeps, a toilet is a toilet, a buffet feeds.
    // While it lasts the day runs faster; it can be broken off at any time.
    public static class Doings
    {
        public static Act Now; public static Item duty;      /* the line of the day sheet the player is working on */ public static event Action<Act> Started; public static event Action<Act, bool> Ended; static int end;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Clear() { Now = null; Started = null; Ended = null; }

        // The things this spot is good for, for this person, at this hour, best first.
        public static List<Act> At(Spot s)
        {
            var w = Tour.world; var me = Tour.me; var place = w.places[s.place]; var l = new List<Act>(); if (place == null) return l;
            foreach (var a in Acts.All.Values)
            {
                if (a.work || !a.For(me.role) || !place.Has(a.tag) || w.Minute < a.from || w.Minute > a.to) continue;
                if (a.pose == "lie" && s.pose != "lie") continue;      // nobody sleeps on a table bench at eleven in the morning
                if (s.only != "" && Array.IndexOf(s.only.Split(' '), a.id) < 0) continue;
                l.Add(a);
            }
            l = l.OrderByDescending(a => a.gives.Sum(g => g.Value * me[g.Key]) + a.pull * .5f).ToList(); if (Mine(s) is Item i) l.Insert(0, Acts.All[i.act]); return l;
        }

        // Your own work comes first, where it is done and when it is time for it.
        public static Item Mine(Spot s)
        {
            var i = Craft.Now(Tour.world, Tour.me, 8); if (i == null || i.place != s.place || s.pose == "lie" || s.only != "" && Array.IndexOf(s.only.Split(' '), i.act) < 0) return null; if (Tour.road.watch.Did(i.id) && i.id != "sell" && i.id != "box" && i.id != "loadin") return null; return i;
        }

        public static Act Here(Vector3 from, out Spot at)
        {
            at = null; var i = Craft.Now(Tour.world, Tour.me, 8); if (i == null || i.place != Tour.me.place || Tour.road.watch.Did(i.id) && i.id != "sell" && i.id != "box" && i.id != "loadin" || !Acts.All.TryGetValue(i.act, out var a)) return null;
            float best = 1e9f; foreach (var s in Spot.All) { if (s.place != i.place || s.user != null || s.pose == "lie" || s.pose == "play" || s.only != "" && Array.IndexOf(s.only.Split(' '), i.act) < 0) continue; float d = (s.transform.position - from).sqrMagnitude; if (d < best) { best = d; at = s; } } return a;
        }

        public static void Begin(Act a, Spot s)
        {
            if (a == null) return; var w = Tour.world; var me = Tour.me; Now = a; me.act = a.id; me.pose = a.pose; if (s != null) { me.place = s.place; Pilot.It.Take(s, a.pose == "work" ? "stand" : a.pose == "stand" && (s.pose == "sit" || s.pose == "stool") ? s.pose : a.pose); }
            duty = Craft.Now(w, me, 8); if (duty != null && duty.act != a.id) duty = null; int len = a.id == "sleep" ? 480 : a.work || duty != null ? duty != null ? Mathf.Clamp(duty.End - w.Minute, 4, 95) : 20 : Mathf.RoundToInt((a.min + a.max) * .5f); end = w.t + len; Tour.speed = a.id == "sleep" ? 60 : a.id == "toilet" || a.id == "water" ? 4 : Mathf.Clamp(len / 4f, 4, 14); Started?.Invoke(a); Ev.Sound?.Invoke("do_" + a.id);
        }

        // Sleep that lasts until morning is really there, not eight hours by the clock.
        public static void SleepTill(int t, Spot bunk) { if (Now == null || Now.id != "sleep") { Stop(); Begin(Acts.All["sleep"], bunk); } end = t; }
        public static void Tick() { if (Now != null && Tour.world.t >= end) { bool lie = Now.id == "sleep"; Stop(true); if (Pilot.It.seat != null && !lie && Pilot.It.pose == "stand") Pilot.It.Rise(); } }
        public static void Stop(bool whole = false) { if (Now == null) return; var a = Now; Now = null; Tour.speed = 1; if (duty != null && !Tour.road.watch.Did(duty.id)) Tour.road.watch.Finish(Tour.road, duty, whole ? .62f : .45f); duty = null; Tour.me.last[a.id] = Tour.world.t; Tour.me.act = "idle"; if (Pilot.It.seat != null && Pilot.It.pose == "lie" && Pilot.It.body != null) Pilot.It.body.Pose("lie", "idle"); Ended?.Invoke(a, whole); }

        // Put down again at once: something else takes over from here.
        public static void Drop() { Now = null; duty = null; Tour.speed = 1; }

        // What the player reads when looking at it.
        public static string Words(Act a)
        {
            var i = duty ?? Craft.Now(Tour.world, Tour.me, 8); if (i != null && i.act != a.id) i = null; if (a.work || i != null) { return i != null ? Craft.Offer(i, Tour.me.role).In(Say.french) : a.id; }
            switch (a.id)
            {
                case "sleep": return Say.T("Sleep", "Dormir"); case "nap": return Say.T("Lie down for a bit", "S'allonger un peu"); case "toilet": return Say.T("Use the toilet", "Aller aux toilettes"); case "shower": return Say.T("Take a shower", "Prendre une douche");
                case "wash_face": return Say.T("Brush your teeth", "Se brosser les dents"); case "breakfast": return Say.T("Have breakfast", "Prendre le petit-déj"); case "coffee": return Say.T("Get a coffee", "Prendre un café"); case "lunch": case "dinner": return Say.T("Eat something", "Manger");
                case "snack": return Say.T("Go through the rider", "Piocher dans le rider"); case "water": return Say.T("Take some water", "Prendre de l'eau"); case "beer": return Say.T("Have a beer", "Prendre une bière"); case "hang": return Say.T("Sit down", "S'asseoir"); case "smoke": return Say.T("Have a smoke", "Fumer une clope");
                case "air": return Say.T("Get some air", "Prendre l'air"); case "walk": return Say.T("Go for a walk", "Aller marcher"); case "scroll": return Say.T("Sit with your phone", "Traîner sur le téléphone"); case "alone": return Say.T("Be alone for a minute", "Être seul une minute"); case "call_home": return Say.T("Call home", "Appeler à la maison");
                case "game": return Say.T("Play a game", "Jouer à la console"); case "film": return Say.T("Watch something", "Regarder un film"); case "strings": return Say.T("Change your strings", "Changer tes cordes"); case "practise": return Say.T("Run through your parts", "Répéter tes parties"); case "pad": return Say.T("Practice pad", "Pad d'entraînement");
                case "steam": return Say.T("Steam your voice", "Faire une inhalation"); case "stretch": return Say.T("Stretch", "S'étirer"); case "check_rig": return Say.T("Go over the gear", "Vérifier le matos"); case "laptop": return Say.T("Answer e-mails", "Répondre aux mails"); case "count_merch": return Say.T("Count shirts", "Compter les t-shirts"); case "sweep": return Say.T("Coil some cable", "Rouler des câbles"); default: return a.id;
            }
        }
    }
}
