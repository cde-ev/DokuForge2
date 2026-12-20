#!/usr/bin/env python
"""
Simple server listening on http://localhost:8800/ with a traceback middleware
and logging requests to stdout.
"""
import sys
from wsgiref.simple_server import make_server

from werkzeug.debug import DebuggedApplication

from dokuforge import buildapp
from dokuforge.paths import PathConfig

def main():
    configfile = "./dokuforge.conf.sample"
    if len(sys.argv) > 1:
        configfile = sys.argv[1]
    pc = PathConfig()
    pc.read(configfile)
    app = buildapp(pc)
    app = DebuggedApplication(app, evalex=False)
    make_server("localhost", 8800, app).serve_forever()

if __name__ == '__main__':
    main()
