# Written by rpte-stubs. Put changes into stubs.toml, not here. 66bfde6da9abbd4d
from typing import Any

from flask.app import Flask
from invenio_records_files import config as config

class InvenioRecordsFiles(object):
    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
