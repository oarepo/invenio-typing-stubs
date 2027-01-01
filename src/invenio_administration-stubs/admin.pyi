# Written by rpte-stubs. Put changes into stubs.toml, not here. a0e493f9869bf883
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.typing import ResponseReturnValue
from invenio_administration.menu import AdminMenu as AdminMenu
from invenio_administration.views.dashboard import AdminDashboardView
from invenio_files_rest.app import Flask as _Flask
from invenio_i18n import lazy_gettext as _

from .error_handlers import register_blueprint_error_handlers as register_blueprint_error_handlers
from .views.base import (
    AdminFormView as AdminFormView,
    AdminResourceDetailView as AdminResourceDetailView,
    AdminView as AdminView,
)

class Administration:
    app: _Flask
    _views: list[Callable[..., ResponseReturnValue]]
    _menu: AdminMenu
    _menu_key: str
    blueprint: _Blueprint
    name: str
    dashboard_view_class: type[AdminDashboardView]
    endpoint: str
    url: str
    base_template: str

    def __init__(
        self,
        app: Flask | None = None,
        name: str | None = None,
        url: str | None = None,
        ui_endpoint: str | None = None,
        base_template: str | None = None,
    ) -> None: ...
    def init_menu(self) -> None: ...
    def load_admin_dashboard(self, app: Flask) -> type[AdminDashboardView]: ...
    def create_blueprint(self) -> None: ...
    @property
    def views(self) -> list[Callable[..., ResponseReturnValue]]: ...
    def add_view(
        self, view: Callable[..., ResponseReturnValue], view_instance: AdminView, *args: Any, **kwargs: Any
    ) -> None: ...
    def _add_dashboard_view(self) -> None: ...
