# Written by rpte-stubs. Put changes into stubs.toml, not here. 14c39b47728dfcf9
from typing import Any

from flask.app import Flask
from flask_limiter._extension import Limiter
from flask_talisman.talisman import Talisman

_ratelimit_key_func: Any
talisman: Talisman
limiter: Limiter

class InvenioApp(object):
    limiter: Limiter
    talisman: Talisman

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_config(self, app: Flask) -> None: ...
