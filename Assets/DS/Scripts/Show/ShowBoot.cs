using UnityEngine;

namespace DS
{
    // Puts the show part in the scene and offers the jobs. Needs nothing from anyone; uses the venue's marks when they are there.
    public static class ShowBoot
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Offer()
        {
            Jobs.All["set"] = Job.New<SetJob>; Jobs.All["soundcheck"] = Job.New<SoundcheckJob>; Jobs.All["strings"] = Job.New<StringsJob>; Jobs.All["loadout"] = Job.New<LoadoutJob>;
            Jobs.All["changeover"] = Job.New<ChangeoverJob>; Jobs.All["merch"] = Job.New<MerchJob>; Jobs.All["shower"] = Job.New<ShowerJob>; Jobs.All["coffee"] = Job.New<CoffeeJob>; Jobs.All["warmup"] = Job.New<WarmupJob>;
        }
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        public static void Go()
        {
            if (Res.held) return; var n = UnityEngine.SceneManagement.SceneManager.GetActiveScene().name; if (n != "Game" && n != "ShowTest") return;
            Site.Changed -= Again; Site.Changed += Again; Build();
        }
        static GameObject show;
        static void Build() { if (show != null) Object.Destroy(show); show = new GameObject("Show"); show.AddComponent<Sounds>(); show.AddComponent<Gig>(); if (Site.Now != null && !Site.Now.show) return; show.AddComponent<Backline>(); show.AddComponent<LightRig>(); show.AddComponent<Crowd>(); }
        // Another town, another stage: ours is taken down and put up again there.
        static void Again(Site s) { if (Application.isPlaying) Build(); }
    }
}
