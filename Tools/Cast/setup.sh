#!/bin/zsh
# My own Python and the CC0 MakeHuman data I need, copied (never written back) from the other project.
cd "$(dirname $0)/../.." || exit 1
mkdir -p Tools/Cast Tools/dl/Cast/x Assets/DS/Art/Cast Assets/DS/Editor/Cast Assets/DS/Resources/Cast
V=Tools/dl/Cast/venv; test -d $V || /opt/homebrew/bin/python3 -m venv $V
$V/bin/pip -q install numpy scipy pillow trimesh embreex; $V/bin/pip -q install --pre meshoptimizer
Z=~/vibecoding/ZombieBagarre-work/Cast/Tools; D=Tools/dl/Cast
mkdir -p $D/data; rsync -a $Z/dl/mh/makehuman/makehuman/data/{3dobjs,rigs,targets,uvs} $D/data/; test -f Tools/Cast/mh.py || cp $Z/Cast/mh.py Tools/Cast/mh.py
rsync -a --exclude '*special_suit*' --exclude proxymeshes $Z/dl/mh/x/makehuman_system_assets_cc0 $D/x/
for p in skins02_cc0/skins/mindfront_aksel_skin skins02_cc0/skins/mindfront_skin_male_african_middleage skins01_cc0/skins/cutoff3d_indian_female_enhanced skins01_cc0/skins/callharvey3d_midtoned_female skins01_cc0/skins/bobby_03_young_female_hairless skins01_cc0/skins/onlytheghosts_middle_aged_eurasian_female eyebrows01_cc0/eyebrows; do mkdir -p $D/x/$(dirname $p); rsync -a $Z/dl/mh/x/$p $D/x/$(dirname $p)/; done
du -sh $D; echo DONE
