# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ef05e970ed1c97e
from flask.app import Flask

from . import config as config
from .views import create_api_errorhandler as create_api_errorhandler

class InvenioREST(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
