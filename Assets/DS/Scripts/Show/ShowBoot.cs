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
            // the crew
            Jobs.All["mix"] = Job.New<MixJob>; Jobs.All["mixcheck"] = () => { MixJob.check = true; return Job.New<MixJob>(); }; Jobs.All["ears"] = Job.New<EarsJob>; Jobs.All["earcheck"] = () => { EarsJob.check = true; return Job.New<EarsJob>(); };
            Jobs.All["lights"] = Job.New<LightsJob>; Jobs.All["lightcheck"] = () => { LightsJob.mode = 1; return Job.New<LightsJob>(); }; Jobs.All["focus"] = () => { LightsJob.mode = 2; return Job.New<LightsJob>(); }; Jobs.All["side"] = Job.New<SideJob>; Jobs.All["call"] = Job.New<CallJob>; Jobs.All["carry"] = Job.New<CarryJob>; Jobs.All["settle"] = Job.New<SettleJob>; Jobs.All["count"] = Job.New<CountJob>; Jobs.All["doors"] = Job.New<DoorsJob>; Jobs.All["sell"] = Job.New<SellJob>;
            Jobs.All["lunch"] = Job.New<KitchenJob>; Jobs.All["dinner"] = () => { KitchenJob.night = true; return Job.New<KitchenJob>(); }; Jobs.All["drive"] = Job.New<DriveJob>;
            Jobs.All["ring"] = Job.New<RingJob>; Jobs.All["wedges"] = () => { RingJob.wedges = true; return Job.New<RingJob>(); }; Jobs.All["fault"] = Job.New<FaultJob>; Jobs.All["walk"] = Job.New<WalkJob>; Jobs.All["list"] = Job.New<ListJob>; Jobs.All["stock"] = Job.New<StockJob>; Jobs.All["till"] = Job.New<TillJob>;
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
