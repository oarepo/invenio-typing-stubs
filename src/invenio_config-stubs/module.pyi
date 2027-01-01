# Written by rpte-stubs. Put changes into stubs.toml, not here. de3fe82296a8aa63
from _typeshed import Incomplete
from flask.app import Flask

class InvenioConfigModule(object):
    module: type[Incomplete]

    def __init__(self, app: Flask | None = None, module: type[Incomplete] | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
