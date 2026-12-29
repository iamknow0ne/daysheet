#!/bin/bash
# grounds_home_look.sh a|b|c   stills of home at the hours the brief asks for, by Tools/look.sh, and one sheet Captures/zz_home_<k>.jpg out of them
cd "$(dirname $0)/../.."; export DS_WHO=Grounds
case $1 in
a) V="h_hall 690 0 work 3.45 5.2 4.25 1.0 4.5 4.75 78; h_kit 570 0 off 1.15 5.15 3.45 2.9 4.55 1.0 78; h_fridge 570 0 off 2.75 5.05 1.45 0.9 4.75 2.15 66; h_sofa 960 0 off 0.35 5.15 3.75 -3.0 4.35 1.4 78; h_sit 960 0 off -1.45 4.72 4.35 -1.5 4.75 0.2 78; h_books 960 0 off -3.2 5.15 2.6 0.7 4.7 2.9 78" ;;
b) V="h_bed 180 0 off -6.1 4.42 3.2 -5.3 5.75 0.9 80; h_bed2 1290 0 work -4.4 5.15 1.2 -6.6 4.4 3.6 78; h_bath 1290 0 work 2.2 5.15 5.55 3.2 4.6 7.2 80; h_shop 1080 0 work 12.4 1.65 1.5 18.5 1.1 9 78; h_butter 1080 0 work 15.0 1.6 8.7 15.0 1.2 10.2 62; h_veg 1080 0 work 13.4 1.65 3.2 10.6 1.0 6.4 74" ;;
c) V="h_str1 620 0 off -9 1.65 -9.4 4.5 3.0 0 74; h_str2 1260 0 work -5.5 1.65 -9.8 0.5 4.0 0 74; h_str3 620 0 off 22 1.65 -1.2 -10 2.4 -7 70; h_door 620 0 off 5.2 1.65 -1.75 5.2 1.6 3 74; h_entry 1100 0 work 5.4 1.65 1.0 5.3 2.0 8 80; h_cafe 780 0 work 2.9 1.65 6.6 -5 1.2 2.4 78" ;;
esac
D="python3 -u Tools/ds.py"; $D hold 6 > /dev/null; trap "$D release > /dev/null" EXIT
BUS='foreach (var g in UnityEngine.SceneManagement.SceneManager.GetActiveScene().GetRootGameObjects()) if (g.name.ToLower().StartsWith("bus") || g.name.ToLower().Contains("trailer")) { g.SetActive(HOW); n += g.name + " "; }'
$D cs 'return DS.Ed.Sites.Open("home");' 120 | cut -c1-200; $D cs "string n = \"\"; ${BUS/HOW/false} return \"hidden: \" + n;" 30 | cut -c1-200; sleep 1
echo $V | tr ';' '\n' | while read -r one; do [ -n "$one" ] && ON=$(echo $one | awk '{print ($4=="off") ? "false" : "true"}') && $D cs "int k = 0; foreach (var v in UnityEngine.Object.FindObjectsByType<DS.VenueLights>(UnityEngine.FindObjectsSortMode.None)) { foreach (var l in v.lamps) if (l.circuit != \"fridge\") { l.light.enabled = $ON; k++; } foreach (var g in v.glows) foreach (var r in g.on) if (r != null) { var b = new UnityEngine.MaterialPropertyBlock(); if (!$ON) b.SetColor(\"_EmissiveColor\", UnityEngine.Color.black); r.SetPropertyBlock($ON ? null : b); } } return k;" 30 > /dev/null; [ -n "$one" ] && $D cs "return DS.Ed.Sites.Stills(\"$one\");" 60 | cut -c1-120; done
$D cs "string n = \"\"; ${BUS/HOW/true} return \"back: \" + n;" 30 | cut -c1-200; $D cs 'return DS.Ed.Sites.Shut();' 30 | cut -c1-80; echo "$1 $(echo $V | tr ';' '\n' | awk '{print $1}' | tr '\n' ' ')" > Tools/Sites/tmp/look_names.txt; echo FIN
