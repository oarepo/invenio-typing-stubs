# Written by rpte-stubs. Put changes into stubs.toml, not here. 7e5a96007c6cbe99
from typing import Any

from flask.app import Flask
from flask_menu.ext import Menu as _Menu

from .icons import ThemeIcons

class InvenioTheme(object):
    app: Flask
    menu_ext: _Menu

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def register_error_handlers(self, app: Flask) -> None: ...
    @property
    def icons(self) -> ThemeIcons: ...
