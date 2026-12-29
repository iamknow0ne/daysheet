#!/usr/bin/env python3
"""Writes the shader graph of the water, with the bus builder's graph writer (Tools/Set/Bus/graphs.py). The look itself is in Art/Sites/Grounds/Shader/GSet.hlsl."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/../Set/Bus/graphs.py').read(); s = s[:s.index("open(f'{OUT}/DSSet.hlsl.meta'")]; s = re.sub(r"OUT=os\.path\.join\([^\n;]*;", "OUT=%r;" % os.path.realpath(H + '/../../Assets/DS/Art/Sites/Grounds/Shader'), s, 1).replace('d5a17c0e93b64f21b8e2c47a60d9f315', '7c1e4b0a5d2f4e8896a3f10b2c9d7e41').replace("__file__", "%r" % (H + '/../Set/Bus/graphs.py')); exec(s)
open(OUT + '/GSet.hlsl.meta', 'w').write('fileFormatVersion: 2\nguid: %s\nShaderIncludeImporter:\n  externalObjects: {}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n' % GUID)
build('GWater', [('v4', '_Tint', (.012, .016, .014, 1.)), ('v4', '_Wear', (0., 1., 0., 0.)), ('v4', '_Smo', (.10, .05, .96, 0.))], ['pos', 'nrm', 'vc', '_Tint', '_Wear', '_Smo'], 'SurfWater'); build('GPane', [('v4', '_Tint', (1., 1., 1., 1.)), ('v4', '_Room', (.45, 3.5, 0., 0.))], ['pos', 'nrm', 'uv', 'vc', '_Tint', '_Room'], 'SurfGPane'); print('water and panes written')
