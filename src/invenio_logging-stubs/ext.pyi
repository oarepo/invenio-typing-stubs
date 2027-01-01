# Written by rpte-stubs. Put changes into stubs.toml, not here. 5f9c678ac515ac86
from logging import StreamHandler

from flask.app import Flask

from .utils import add_request_id_filter as add_request_id_filter

class InvenioLoggingBase(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    @staticmethod
    def capture_pywarnings(handler: StreamHandler) -> None: ...
