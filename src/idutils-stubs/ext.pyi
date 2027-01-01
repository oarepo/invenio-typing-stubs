# Written by rpte-stubs. Put changes into stubs.toml, not here. df74f97e17c8e7a9
from _thread import lock
from collections.abc import Callable
from importlib.metadata import EntryPoints
from typing import Any

from _typeshed import Incomplete

def _set_default_custom_scheme_config(scheme_config: dict[str, Any]) -> dict[str, Any]: ...

class CustomSchemesRegistry:
    _instance: CustomSchemesRegistry | None
    _lock: lock

    def __new__(cls) -> CustomSchemesRegistry: ...
    @property
    def custom_schemes(self) -> dict[str, dict[str, Any]]: ...
    def pick_scheme_key(self, key: str) -> list[tuple[str, Callable[..., Incomplete] | list[str]]]: ...
    def _load_entry_points(self, ep_name: str) -> None: ...

def entry_points(group: str) -> EntryPoints: ...
