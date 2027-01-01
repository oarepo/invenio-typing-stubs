# Written by rpte-stubs. Put changes into stubs.toml, not here. 55b84433f4fa74fe
from collections.abc import Callable
from importlib.metadata import EntryPoints
from threading import Lock
from typing import Any

from _typeshed import Incomplete

from .schemes import IDUTILS_PID_SCHEMES as IDUTILS_PID_SCHEMES

def _set_default_custom_scheme_config(scheme_config: dict[str, Any]) -> dict[str, Any]: ...

class CustomSchemesRegistry:
    _instance: CustomSchemesRegistry | None
    _lock: Lock

    def __new__(cls) -> CustomSchemesRegistry: ...
    @property
    def custom_schemes(self) -> dict[str, dict[str, Any]]: ...
    def pick_scheme_key(self, key: str) -> list[tuple[str, Callable[..., Incomplete] | list[str]]]: ...
    def _load_entry_points(self, ep_name: str) -> None: ...

def entry_points(group: str) -> EntryPoints: ...
