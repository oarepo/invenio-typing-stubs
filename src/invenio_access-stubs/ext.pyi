# Written by rpte-stubs. Put changes into stubs.toml, not here. 87b5f08adf8b2a0a
from typing import Any

from flask.app import Flask
from flask_principal import Need, identity_loaded as identity_loaded
from invenio_access.permissions import _P, _Need
from invenio_base.utils import entry_points as entry_points
from werkzeug.local import LocalProxy
from werkzeug.utils import cached_property

from . import config as config
from .loaders import load_permissions_on_identity_loaded as load_permissions_on_identity_loaded

class _AccessState:
    app: Flask
    actions: dict[str, Need | _Need]
    system_roles: dict[str, Need]

    def __init__(
        self,
        app: Flask,
        entry_point_actions: str | None = None,
        entry_point_system_roles: str | None = None,
        cache: str | LocalProxy | None = None,
    ) -> None: ...
    @cached_property
    def cache(self) -> LocalProxy: ...
    def set_action_cache(self, action_key: str, data: _P) -> None: ...
    def get_action_cache(self, action_key: str) -> _P | None: ...
    def delete_action_cache(self, action_key: str) -> None: ...
    @property
    def _request_cache(self) -> dict[str, _P | None] | None: ...
    def register_action(self, action: Need | _Need) -> None: ...
    def load_entry_point_actions(self, entry_point_group: str) -> None: ...
    def register_system_role(self, system_role: Need) -> None: ...
    def load_entry_point_system_roles(self, entry_point_group: str) -> None: ...

class InvenioAccess:
    _state: _AccessState

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(
        self,
        app: Flask,
        entry_point_actions: str = "invenio_access.actions",
        entry_point_system_roles: str = "invenio_access.system_roles",
        **kwargs: Any,
    ) -> _AccessState: ...
    def init_config(self, app: Flask) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
