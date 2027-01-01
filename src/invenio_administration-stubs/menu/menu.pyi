# Written by rpte-stubs. Put changes into stubs.toml, not here. 40e47e84e3f70999
from collections.abc import Callable

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from flask_menu.menu import MenuNode
from invenio_administration.permissions import (
    administration_dashboard_permission as administration_dashboard_permission,
)
from invenio_administration.views.base import AdminView
from invenio_i18n import lazy_gettext as _
from invenio_theme.proxies import current_theme_icons as current_theme_icons
from werkzeug.local import LocalProxy

class AdminMenu:
    _menu_items: list[MenuItem]

    def __init__(self) -> None: ...
    @property
    def items(self) -> list[MenuItem]: ...
    def register_menu_entries(
        self, flask_menu_instance: MenuNode | LocalProxy, menu_key: str = "admin_navigation"
    ) -> None: ...
    def register_admin_entry(self, current_menu: Incomplete, endpoint: str) -> None: ...
    def add_menu_item(self, item: MenuItem, index: int | None = None) -> TypeError | None: ...
    def add_view_to_menu(self, view: AdminView, index: int | None = None) -> None: ...
    @staticmethod
    def default_active_when(self: MenuNode) -> bool: ...
    @staticmethod
    def sub_content_active_when(self: MenuNode) -> bool: ...

class MenuItem:
    name: str
    endpoint: str
    category: LazyString | str | None
    order: int
    active_when: Callable[[], bool] | Callable[[MenuNode], bool] | None
    icon_key: str | None
    label: LazyString | str
    disabled: Callable[[], bool]
    visible_when: Callable[[], bool]

    def __init__(
        self,
        name: str = "",
        endpoint: str = "",
        category: LazyString | str | None = "",
        order: int = 0,
        icon_key: str | None = None,
        active_when: Callable[[], bool] | Callable[[MenuNode], bool] | None = None,
        label: LazyString | str = "",
        disabled: Callable[[], bool] = ...,
        visible_when: Callable[[], bool] | None = None,
    ) -> None: ...
    @property
    def icon(self) -> str | None: ...
