#!/usr/bin/env python3
"""Runs something that goes on when this shell is gone:  bg.py logfile command ..."""
import os, subprocess, sys
f = open(sys.argv[1], 'w'); p = subprocess.Popen(sys.argv[2:], stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True); print(p.pid)
