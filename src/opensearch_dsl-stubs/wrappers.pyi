# Written by rpte-stubs. Put changes into stubs.toml, not here. 330ce59b94c2a04e
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete

from .utils import AttrDict as AttrDict

__all__ = ["Range"]

class Range(AttrDict):
    OPS: dict[str, Callable[..., Incomplete]]

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def __repr__(self) -> str: ...
    def __contains__(self, item: Incomplete) -> bool: ...
    @property
    def upper(self) -> tuple[Incomplete | None, bool]: ...
    @property
    def lower(self) -> tuple[Incomplete | None, bool]: ...
