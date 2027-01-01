# Written by rpte-stubs. Put changes into stubs.toml, not here. ce9bfcb3bfb88564
from flask.app import Flask

class InvenioConfigEnvironment(object):
    prefix: str

    def __init__(self, app: Flask | None = None, prefix: str = "INVENIO_") -> None: ...
    def init_app(self, app: Flask) -> None: ...
