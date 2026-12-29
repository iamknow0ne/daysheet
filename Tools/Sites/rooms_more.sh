cd "$(dirname "$0")/../.."; python3 Tools/bl.py do "SPEC_ID='lille'; SITES='$PWD/Tools/Sites'; import os, json; SPEC=json.load(open(SITES+'/specs/lille.json'))
for f_ in ('rooms_kit','rooms_mats'): __file__=SITES+'/%s.py'%f_; exec(compile(open(__file__).read(),__file__,'exec'),globals())
MORE_BUILD=True; __file__=SITES+'/rooms_more.py'; exec(compile(open(__file__).read(),__file__,'exec'),globals()); MORE_BUILD=False" 9891 | grep -v "Draw window"
