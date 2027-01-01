# Written by rpte-stubs. Put changes into stubs.toml, not here. 75f9d6ddc45ff650
from collections.abc import Callable

from flask_babel.speaklater import LazyString
from flask_menu.menu import MenuNode
from invenio_administration.views.base import AdminResourceListView
from invenio_administration.views.dashboard import AdminDashboardView
from werkzeug.local import LocalProxy

class AdminMenu:
    _menu_items: list[MenuItem]

    def __init__(self) -> None: ...
    @property
    def items(self) -> list[MenuItem]: ...
    def register_menu_entries(self, flask_menu_instance: LocalProxy, menu_key: str = "admin_navigation") -> None: ...
    def register_admin_entry(self, current_menu: LocalProxy, endpoint: str) -> None: ...
    def add_menu_item(self, item: MenuItem, index: int | None = None) -> TypeError | None: ...
    def add_view_to_menu(self, view: AdminResourceListView | AdminDashboardView, index: int | None = None) -> None: ...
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
