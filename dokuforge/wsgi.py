"""
WSGI entrypoint for production servers such as Gunicorn.

Usage:
    DOKUFORGE_CONF=/path/to/dokuforge.conf gunicorn -w 4 dokuforge.wsgi:application
"""
import os

from dokuforge import buildapp
from dokuforge.paths import PathConfig


def create_app(configfile=None):
    pc = PathConfig()
    if configfile is None:
        configfile = os.environ.get("DOKUFORGE_CONF")
    if configfile is not None:
        pc.read(configfile)
    elif os.path.exists("./dokuforge.conf"):
        pc.read("./dokuforge.conf")
    return buildapp(pc)


application = create_app()
