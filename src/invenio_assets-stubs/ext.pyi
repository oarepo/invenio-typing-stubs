# Written by rpte-stubs. Put changes into stubs.toml, not here. 68075876a639989a
from typing import Any

from flask.app import Flask
from flask_collect.collect import Collect as _Collect
from flask_webpackext.ext import FlaskWebpackExt as _FlaskWebpackExt

__all__ = ("InvenioAssets",)

class InvenioAssets(object):
    collect: _Collect
    webpack: _FlaskWebpackExt

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_config(self, app: Flask) -> None: ...
