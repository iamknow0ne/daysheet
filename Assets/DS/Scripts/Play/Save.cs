using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Runtime.Serialization;
using DS.Sim;
using Newtonsoft.Json;
using Newtonsoft.Json.Serialization;

namespace DS
{
    // The tour as a file: everybody, what they remember, what they think of each other, the phone, the arcs, the road ahead.
    // It writes the engine's own fields, whatever they are, so that nothing has to be listed twice. No Unity in here: it is tested outside the game.
    public static class Pack
    {
        static JsonSerializer Made() => JsonSerializer.Create(new JsonSerializerSettings { ContractResolver = new Fields(), PreserveReferencesHandling = PreserveReferencesHandling.Objects, ReferenceLoopHandling = ReferenceLoopHandling.Serialize, NullValueHandling = NullValueHandling.Ignore, ObjectCreationHandling = ObjectCreationHandling.Replace, MaxDepth = 256 });

        public static string Write(Road r) { var s = new StringWriter(); using (var j = new JsonTextWriter(s)) Made().Serialize(j, r); return s.ToString(); }

        public static Road Read(string text)
        {
            Road r; using (var j = new JsonTextReader(new StringReader(text)) { MaxDepth = 256 }) r = Made().Deserialize<Road>(j);
            if (r.watch == null) r.watch = new Watch(); r.w.rng = new Random(r.w.t); return r;                                 // dice are not part of anybody's past
        }

        class Fields : DefaultContractResolver
        {
            static readonly HashSet<Type> Skip = new HashSet<Type> { typeof(Random), typeof(Sit), typeof(Moment), typeof(Dictionary<(string, string), int>), typeof(Dictionary<(string, string), string>) };
            static bool Ours(Type t) => t.Namespace == "DS.Sim" && !t.IsEnum;

            protected override IList<JsonProperty> CreateProperties(Type type, MemberSerialization m)
            {
                if (!Ours(type)) return base.CreateProperties(type, m); var l = new List<JsonProperty>();
                foreach (var f in type.GetFields(BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic))
                {
                    if (Skip.Contains(f.FieldType) || typeof(Delegate).IsAssignableFrom(f.FieldType)) continue; if (l.Any(x => x.PropertyName == f.Name)) continue;
                    var p = base.CreateProperty(f, MemberSerialization.Fields); p.Readable = p.Writable = true; p.Ignored = false; l.Add(p);
                }
                return l;
            }

            protected override JsonContract CreateContract(Type t)
            {
                var c = base.CreateContract(t); if (!Ours(t) || !(c is JsonObjectContract o) || t.IsValueType) return c;
                // Some parts can only be made around a road that does not exist yet: they are made empty, and their fields follow. Places keep their own lookups.
                o.OverrideCreator = null; o.DefaultCreator = t == typeof(World) ? () => new World(1) : t.GetConstructor(Type.EmptyTypes) != null ? (Func<object>)(() => Activator.CreateInstance(t)) : () => FormatterServices.GetUninitializedObject(t); return c;
            }
        }
    }
}
