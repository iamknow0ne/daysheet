# the last step: build, place the set in the scene, check the walkways, measure
cd "$(dirname "$0")/../.."; export DS_WHO=Venue PYTHONDONTWRITEBYTECODE=1
python3 Tools/ds.py hold 10 || exit 3
sed 's/^python3 Tools\/ds.py release.*$//' Tools/Venue/ses.sh > Tools/Venue/ses_in.sh
if zsh Tools/Venue/ses_in.sh stage.cs; then python3 Tools/ds.py play 10 && python3 Tools/Venue/fps.py; python3 Tools/ds.py stop; fi
rm -f Tools/Venue/ses_in.sh; python3 Tools/ds.py release; echo released
