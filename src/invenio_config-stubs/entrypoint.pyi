# Written by rpte-stubs. Put changes into stubs.toml, not here. 28a8fd6102d90a7b
from flask.app import Flask
from invenio_base.utils import entry_points as entry_points

class InvenioConfigEntryPointModule(object):
    entry_point_group: str

    def __init__(self, app: Flask | None = None, entry_point_group: str = "invenio_config.module") -> None: ...
    def init_app(self, app: Flask) -> None: ...
