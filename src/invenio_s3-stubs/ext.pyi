# Written by rpte-stubs. Put changes into stubs.toml, not here. 48c86a42e5870ce4
from typing import Any

from flask.app import Flask
from werkzeug.utils import cached_property

from . import config as config

class InvenioS3(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    @cached_property
    def init_s3fs_info(self) -> dict[str, Any]: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
