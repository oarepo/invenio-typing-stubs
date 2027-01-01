# Written by rpte-stubs. Put changes into stubs.toml, not here. f5df8a28b0f656c1
from typing import Any

from .base import BaseListCF as BaseListCF, ensure_no_field_cls as ensure_no_field_cls
from .mappings import BooleanMapping as BooleanMapping

class BooleanCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...
