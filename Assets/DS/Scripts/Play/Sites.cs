using System.Collections.Generic;
using System.Linq;
using DS.Sim;
using UnityEngine;
using UnityEngine.AI;

namespace DS
{
    // The world outside the bus. The bus stands still; at five in the morning the town around it is taken away, for some hours there is only road, and then there is another town.
    public static partial class Sites        // Web/SitesWeb.cs: the browser holds only one town at a time
    {
        public static string Id { get; private set; } = ""; static GameObject world, street, venue; static NavMeshDataInstance nav;

        // Which place in our workshop stands for which stop. Those without a building of their own borrow the one that comes closest.
        static readonly Dictionary<string, string> Of = new Dictionary<string, string>
        {
            ["La Maroquinerie"] = "paris", ["La Bulle Café"] = "lille", ["Chinastraat"] = "ghent", ["Willemeen"] = "arnhem", ["Kulttempel"] = "oberhausen", ["EXIL live. music. club."] = "goettingen", ["SO36"] = "berlin", ["Felsenkeller"] = "leipzig", ["Halle at Backstage"] = "munich", ["Kulturfabrik Kofmehl"] = "solothurn",
            ["Gruenspan"] = "hamburg leipzig", ["Essigfabrik"] = "cologne oberhausen", ["Club Puschkin"] = "dresden goettingen", ["Futurum"] = "prague oberhausen", ["Arena"] = "vienna ghent", ["Instant-Fogas komplexum"] = "budapest goettingen", ["Club Vaudeville"] = "lindau arnhem", ["Legend Club"] = "milan oberhausen", ["Espace Julien"] = "marseille leipzig", ["Connexion Live"] = "toulouse lille", ["L'Heretic Club"] = "bordeaux goettingen",
            ["The Loft"] = "southampton lille", ["Mama Roux's"] = "birmingham oberhausen", ["Rebellion Rock Bar"] = "manchester goettingen", ["Kulturfabrik"] = "esch solothurn", ["Die Stadtmitte"] = "karlsruhe arnhem", ["clubCANN"] = "stuttgart munich", ["Le Hublot"] = "nancy lille"
        };
        static bool Built(string id)
        {
#if !DS_HDRP
            return WebBoot.Known(id);
#else
            return id == "paris" || Res.Load<GameObject>("Sites/" + id) != null;
#endif
        }
        public static System.Func<string, System.Collections.IEnumerator> Coming; public static bool Between;      // set where a town has to be fetched first (the browser): wait for it, then Load. Between: one town is gone and the next is not there yet, the clock stands still

        public static string For(Road road) => For(road.Stop, road.Moving);
        public static string For(Stop s, bool moving)
        {
            if (moving && Built("road")) return "road"; if (s.kind == "off") { string h = s.city.ToLowerInvariant() + "_hotel"; return Built(h) ? h : Built("arnhem_hotel") ? "arnhem_hotel" : "paris"; } if (s.kind == "festival") return Built("field") ? "field" : "paris"; if (s.kind == "home") return Built("home") ? "home" : "paris";
            if (Of.TryGetValue(s.venue, out var l)) foreach (var id in l.Split(' ')) if (Built(id)) return id;
#if !DS_HDRP
            // the browser does not have every town yet: a club of the north for the others, never the street of La Maroquinerie
            foreach (var id in (s.country == "Germany" || s.country == "Switzerland" || s.country == "Austria" ? "arnhem ghent lille" : s.cap % 2 == 0 ? "ghent lille arnhem" : "lille arnhem ghent").Split(' ')) if (Built(id)) return id;
#endif
            return "paris";
        }

        // The scene comes with Paris in it. Its sky belongs to every town.
        public static void Begin()
        {
#if !DS_HDRP
            if (Res.browser) { BeginWeb(); return; }
#endif
            street = GameObject.Find("/Street"); venue = GameObject.Find("/Venue"); if (street != null) { var d = street.GetComponentInChildren<Daylight>(); if (d != null) d.transform.SetParent(null, true); }
            Id = ""; Load("paris");
        }
        static GameObject bus; static void Bus(bool on) { if (bus == null) bus = GameObject.Find("/Bus"); if (bus != null && bus.activeSelf != on) bus.SetActive(on); }      /* in your own street there is no bus */

        public static bool Load(string id)
        {
#if !DS_HDRP
            if (Res.browser) return LoadWeb(id);
#endif
            if (id == Id) return false; var pre = id == "paris" ? null : Res.Load<GameObject>("Sites/" + id); if (id != "paris" && pre == null) return false; bool home = id == "paris"; Id = id; Bus(id != "home");
            if (world != null) { world.SetActive(false); Object.Destroy(world); world = null; } if (street != null) street.SetActive(home); if (venue != null) venue.SetActive(home); if (nav.valid) NavMesh.RemoveNavMeshData(nav);
            var map = Res.Load<NavMeshData>(home ? "Play/Nav" : "Sites/" + id + "_nav"); if (map != null) nav = NavMesh.AddNavMeshData(map);
            if (home) { world = new GameObject("Paris"); world.SetActive(false); Paris(world.AddComponent<Site>()); world.SetActive(true); } else { world = Object.Instantiate(pre); world.name = id; } Physics.SyncTransforms(); if (!home) Resources.UnloadUnusedAssets(); return true;
        }

        static void Paris(Site s)
        {
            s.id = "paris"; s.venue = "La Maroquinerie"; s.city = "Paris"; Bounds B(float x0, float x1, float y0, float y1, float z0, float z1) { var b = new Bounds(); b.SetMinMax(new Vector3(x0, y0, z0), new Vector3(x1, y1, z1)); return b; }
            s.indoor = new[] { B(-3.2f, 8.1f, -.2f, 7, -.05f, 4.1f), B(8, 27, -.5f, 7, 0, 18.2f), B(-14, 27, -8, -.5f, 0, 44), B(-14, 27, -8, 7, 16, 44) };
        }
    }
}
