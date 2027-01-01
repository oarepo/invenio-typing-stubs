# Written by rpte-stubs. Put changes into stubs.toml, not here. 5ed6bf27d474de62
from typing import Any

from flask.app import Flask

ENCODING_MIMETYPES: dict[str, str]

def obj_or_import_string(value: Any, default: Any | None = None) -> Any: ...
def load_or_import_from_config(key: str, app: Flask | None = None, default: Any | None = None) -> Any: ...
def guess_mimetype(filename: str) -> str: ...
