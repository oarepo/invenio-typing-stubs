# Written by rpte-stubs. Put changes into stubs.toml, not here. 3a42f6ebd1142e6f
from flask.app import Flask

ALLOWED_HTML_TAGS: list[str]
ALLOWED_HTML_ATTRS: dict[str, list[str]]

class InvenioConfigDefault(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
