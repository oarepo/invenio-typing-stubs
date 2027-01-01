# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f44f70b4bf725aa
from logging import StreamHandler

from flask.app import Flask

class InvenioLoggingBase(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    @staticmethod
    def capture_pywarnings(handler: StreamHandler) -> None: ...
