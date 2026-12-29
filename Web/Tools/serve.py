#!/usr/bin/env python3
"""Serves a folder on this Mac only, the way GitHub Pages does: serve.py folder port"""
import functools, http.server, os, sys
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
print('http://127.0.0.1:' + sys.argv[2], flush=True); http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[2])), functools.partial(H, directory=os.path.realpath(sys.argv[1]))).serve_forever()
