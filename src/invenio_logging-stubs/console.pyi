# Written by rpte-stubs. Put changes into stubs.toml, not here. 8ed87a0fe778e3f7
from flask.app import Flask

from . import config as config
from .ext import InvenioLoggingBase as InvenioLoggingBase

class InvenioLoggingConsole(InvenioLoggingBase):
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def install_handler(self, app: Flask) -> None: ...
