#!/usr/bin/env python3
"""Compiles the shared scripts, and ours, the way the browser gets them, outside Unity, in seconds:  check.py"""
import glob, os, subprocess, sys
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); P = os.path.dirname(W); C = '/Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/Resources/Scripting'
csc = sorted(glob.glob(C + '/DotNetSdk/sdk/*/Roslyn/bincore/csc.dll'))[0]; O = W + '/Logs/check'; os.makedirs(O, exist_ok=True); bad = False
refs = glob.glob(C + '/Managed/UnityEngine/*.dll') + [d for d in glob.glob(W + '/Library/ScriptAssemblies/*.dll') if '/DS.' not in d and 'Assembly-CSharp' not in d] + glob.glob(W + '/Library/PackageCache/com.unity.nuget.newtonsoft-json*/Runtime/Newtonsoft.Json.dll') + [d for d in glob.glob(C + '/NetStandard/**/*.dll', recursive=True) if 'Extensions' not in d]
for part in ['Sim', 'Core', 'Set', 'Cast', 'Mind', 'Ui', 'Show', 'Play', 'WebEd']:
    src = glob.glob(W + '/Assets/Editor/**/*.cs', recursive=True) if part == 'WebEd' else glob.glob(P + '/Assets/DS/Scripts/%s/**/*.cs' % part, recursive=True); dll = O + '/DS.%s.dll' % part; rsp = O + '/%s.rsp' % part
    game = 'UNITY_WEBGL;ENABLE_IL2CPP' if part != 'WebEd' else 'UNITY_WEBGL;UNITY_EDITOR'
    open(rsp, 'w').write('\n'.join(['-target:library', '-nologo', '-nostdlib+', '-noconfig', '-langversion:9.0', '-unsafe', '-warn:0', '-define:%s;UNITY_6000_0_OR_NEWER;ENABLE_INPUT_SYSTEM' % game, '-out:"%s"' % dll] + ['-r:"%s"' % r for r in refs] + ['"%s"' % f for f in src]))
    r = subprocess.run([C + '/DotNetSdk/dotnet', csc, '@' + rsp], capture_output=True, text=True).stdout; er = sorted({l.replace(P + '/Assets/DS/', '').replace(W + '/', '') for l in r.split('\n') if ': error ' in l}); print(part, 'ERRORS\n' + '\n'.join(e[:260] for e in er[:25]) if er else 'ok'); bad |= bool(er); refs.append(dll)
sys.exit(bad)
