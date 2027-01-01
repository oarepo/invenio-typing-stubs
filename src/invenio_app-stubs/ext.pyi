# Written by rpte-stubs. Put changes into stubs.toml, not here. e937527aea46eb0c
from typing import Any

from flask.app import Flask
from flask_limiter._extension import Limiter
from flask_talisman.talisman import Talisman
from invenio_app.limiter import useragent_and_ip_limit_key as useragent_and_ip_limit_key

from . import config as config
from .helpers import (
    ThemeJinjaLoader as ThemeJinjaLoader,
    obj_or_import_string as obj_or_import_string,
    safe_redirect as safe_redirect,
)

_ratelimit_key_func: Any
talisman: Talisman
limiter: Limiter

class InvenioApp(object):
    limiter: Limiter
    talisman: Talisman

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_config(self, app: Flask) -> None: ...
