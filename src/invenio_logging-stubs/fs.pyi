# Written by rpte-stubs. Put changes into stubs.toml, not here. 1b5306aba56fa6da
from flask.app import Flask

from . import config as config
from .ext import InvenioLoggingBase as InvenioLoggingBase

class InvenioLoggingFS(InvenioLoggingBase):
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def install_handler(self, app: Flask) -> None: ...
