using System;
using System.Collections.Generic;
using System.Linq;

namespace DS.Sim
{
    // The running order of one show day. When something slips, everything after it slips, except what cannot move (doors, curfew).
    public class DaySheet
    {
        public Show show; public List<Item> items = new List<Item>(); public int curfew = M.At("23:00"), busCall = M.At("01:00");
        public string wifi, notes, drive;

        public Item Get(string id) => items.FirstOrDefault(i => i.id == id);
        public Item Now(int m, Person p = null) => items.LastOrDefault(i => m >= i.Start && m < i.End && (p == null || i.Wants(p)));
        public Item Next(int m, Person p = null) => items.Where(i => i.Start > m && (p == null || i.Wants(p))).OrderBy(i => i.Start).FirstOrDefault();

        public void Slip(string id, int minutes)
        {
            var from = Get(id); if (from == null) return;
            int carry = minutes;
            foreach (var i in items.Where(x => x.at >= from.at).OrderBy(x => x.at))
            {
                if (i.id == "doors" || i.id == "curfew") break;
                i.late += carry;
            }
        }
    }

    public class Places
    {
        public Dictionary<string, Place> all = new Dictionary<string, Place>();
        readonly Dictionary<(string, string), int> memo = new Dictionary<(string, string), int>();
        readonly Dictionary<(string, string), string> first = new Dictionary<(string, string), string>();

        public Place this[string id] => id != null && all.TryGetValue(id, out var p) ? p : null;
        public Place Add(string id, string name, string zone, int room, bool priv, string tags)
        {
            var p = new Place { id = id, name = name, zone = zone, room = room, priv = priv, tags = tags.Split(' ') }; all[id] = p; return p;
        }
        public void Join(string a, string b, int seconds) { all[a].near[b] = seconds; all[b].near[a] = seconds; memo.Clear(); first.Clear(); }
        public IEnumerable<Place> With(string tag) => all.Values.Where(p => p.Has(tag));

        // Seconds on foot between two places, by the shortest way.
        public int Walk(string a, string b)
        {
            if (a == b || a == null || b == null) return 0; if (!all.ContainsKey(a) || !all.ContainsKey(b)) return 600;
            if (memo.TryGetValue((a, b), out int d)) return d;
            var dist = new Dictionary<string, int> { [a] = 0 }; var hop = new Dictionary<string, string>(); var open = new List<string> { a };
            while (open.Count > 0)
            {
                var c = open.OrderBy(x => dist[x]).First(); open.Remove(c);
                foreach (var n in all[c].near)
                {
                    int nd = dist[c] + n.Value; if (dist.TryGetValue(n.Key, out int o) && o <= nd) continue;
                    dist[n.Key] = nd; hop[n.Key] = c == a ? n.Key : hop[c]; if (!open.Contains(n.Key)) open.Add(n.Key);
                }
            }
            foreach (var k in dist) { memo[(a, k.Key)] = k.Value; if (hop.TryGetValue(k.Key, out var h)) first[(a, k.Key)] = h; }
            return memo.TryGetValue((a, b), out d) ? d : 600;
        }
    }
}
