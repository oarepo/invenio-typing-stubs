# Written by rpte-stubs. Put changes into stubs.toml, not here. 7d498df3b07e57bb
from flask.app import Flask

class InvenioConfigEntryPointModule(object):
    entry_point_group: str

    def __init__(self, app: Flask | None = None, entry_point_group: str = "invenio_config.module") -> None: ...
    def init_app(self, app: Flask) -> None: ...
