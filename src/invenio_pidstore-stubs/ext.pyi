# Written by rpte-stubs. Put changes into stubs.toml, not here. 1f2d6b7886e4bda2
from collections.abc import Callable
from typing import Any
from uuid import UUID

from flask.app import Flask
from invenio_base.utils import entry_points as entry_points
from invenio_pidstore.fetchers import FetchedPID

from . import config as config
from .cli import pid as cmd
from .errors import PIDDoesNotExistError as PIDDoesNotExistError
from .models import PersistentIdentifier as PersistentIdentifier, logger as logger

def pid_exists(value: str, pidtype: str | None = None) -> bool: ...

class _PIDStoreState:
    app: Flask
    minters: dict[str, Callable[[UUID, dict[str, Any]], PersistentIdentifier]]
    fetchers: dict[str, Callable[[UUID | str, dict[str, Any]], FetchedPID]]

    def __init__(
        self, app: Flask, minters_entry_point_group: str | None = None, fetchers_entry_point_group: str | None = None
    ) -> None: ...
    def register_minter(self, name: str, minter: Callable[[UUID, dict[str, Any]], PersistentIdentifier]) -> None: ...
    def register_fetcher(self, name: str, fetcher: Callable[[UUID | str, dict[str, Any]], FetchedPID]) -> None: ...
    def load_minters_entry_point_group(self, entry_point_group: str) -> None: ...
    def load_fetchers_entry_point_group(self, entry_point_group: str) -> None: ...

class InvenioPIDStore:
    _state: _PIDStoreState

    def __init__(
        self,
        app: Flask | None = None,
        minters_entry_point_group: str = "invenio_pidstore.minters",
        fetchers_entry_point_group: str = "invenio_pidstore.fetchers",
    ) -> None: ...
    def init_app(
        self, app: Flask, minters_entry_point_group: str | None = None, fetchers_entry_point_group: str | None = None
    ) -> _PIDStoreState: ...
    def init_config(self, app: Flask) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
