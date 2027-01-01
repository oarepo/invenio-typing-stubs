# Written by rpte-stubs. Put changes into stubs.toml, not here. 6faf6570a19b0802
from typing import Any

from flask.app import Flask
from flask_menu.ext import Menu as _Menu
from invenio_base.utils import load_or_import_from_config as load_or_import_from_config

from . import config as config
from .icons import ThemeIcons as ThemeIcons
from .views import (
    insufficient_permissions as insufficient_permissions,
    internal_error as internal_error,
    page_not_found as page_not_found,
    too_many_requests as too_many_requests,
    unauthorized as unauthorized,
)

class InvenioTheme(object):
    app: Flask
    menu_ext: _Menu

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def register_error_handlers(self, app: Flask) -> None: ...
    @property
    def icons(self) -> ThemeIcons: ...
