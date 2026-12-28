#!/usr/bin/env python3
"""Takes ui.zip (already compiled elsewhere) and puts only the changed files into Assets."""
import glob, os, shutil, zipfile
H = os.path.dirname(os.path.realpath(__file__)); P = os.path.realpath(H + '/../..'); T = H + '/in'
shutil.rmtree(T, ignore_errors=True); zipfile.ZipFile(H + '/ui.zip').extractall(T)
for r, _, fs in os.walk(T):
    for f in fs:
        a = os.path.join(r, f); b = os.path.join(P, os.path.relpath(a, T)); os.makedirs(os.path.dirname(b), exist_ok=True)
        if not os.path.exists(b) or open(a, 'rb').read() != open(b, 'rb').read(): shutil.copyfile(a, b); print('+', os.path.relpath(b, P))
shutil.rmtree(T, ignore_errors=True)
