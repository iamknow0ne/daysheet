#!/bin/zsh
# Garments made by the MakeHuman community under CC BY (credited in docs/CREDITS.md). Keeps only the ones we use.
cd "$(dirname $0)/../.."; D=Tools/dl/Cast/by; mkdir -p $D; cd $D; setopt null_glob
B=https://static.makehumancommunity.org/assets/assetpacks
for p in shirts02 shirts03 pants02 pants03 shoes02 shoes03 hats03; do
  curl -s $B/$p.html -o $p.html; for u in $(grep -oE 'https?://files[^"]*\.zip' $p.html | sort -u); do curl -sL --retry 3 $u -o p.zip; unzip -qo p.zip -d x_$p; rm p.zip; done; echo $p $(du -sh x_$p | cut -f1)
done
for n in elvs_male_logo_tshirt1 elvs_hooded_sweat_jacket1 elvs_male_tankshirt1 elvs_ladies_tank1 mindfront_tank_top_01 elvs_male_shirt_untucked_bd1 mindfront_knitted_sweater_01 punkduck_male_classic_jeans punkduck_female_tight_jeans elvs_jeans_straight_leg elvs_male_trouser_short_1 elvs_male_trouser_short_2 elvs_male_trouser mindfront_male_trousers_1 culturalibre_sneakers punkduck_comfortable_sneakers mindfront_shoes_biker_boots_male mindfront_knitted_hat_01 elvs_slouchy_beanie1 mindfront_patrol_cap punkduck_v_neck_top elvs_male_flat_cap1; do for d in x_*/clothes/$n x_*/*/clothes/$n; do mkdir -p keep; mv $d keep/; done; done
rm -rf x_* *.html; find . -name '*.thumb' -delete; ls keep | wc -l; tar czf ../wear2.tgz -C keep .; ls -la ../wear2.tgz
