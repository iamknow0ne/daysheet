#!/usr/bin/env python3
"""Compiles the Cast scripts and only my editor scripts, outside the editor."""
import sys, os, glob, subprocess, io, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); import ds
ds.WHO = 'Cast'; b = io.StringIO()
with contextlib.redirect_stdout(b): ds.check(['Cast'])
print('\n'.join(l[:260] for l in b.getvalue().split('\n') if l and '/Editor/' not in l and 'Editor' not in l)); C = ds.U.split('/MacOS/')[0] + '/Resources/Scripting'
R = [l if not l.startswith('-out') else '-out:"%s/CastEd.dll"' % ds.OUT for l in open(ds.OUT + '/Editor_Cast.dll.rsp').read().split('\n') if '/Assets/DS/Editor/' not in l or '/Editor/Cast/' in l]; open(ds.OUT + '/ce.rsp', 'w').write('\n'.join(R))
o = subprocess.run([C + '/DotNetSdk/dotnet', sorted(glob.glob(C + '/DotNetSdk/sdk/*/Roslyn/bincore/csc.dll'))[0], '@' + ds.OUT + '/ce.rsp'], capture_output=True, text=True).stdout; bad = sorted(set(l.split('/Cast/')[-1][:260] for l in o.split('\n') if ': error' in l)); print('\n'.join(bad[:20]) or 'my editor code ok'); sys.exit(1 if bad or 'Cast ok' not in b.getvalue() else 0)
