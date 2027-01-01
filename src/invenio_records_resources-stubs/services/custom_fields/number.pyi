# Written by rpte-stubs. Put changes into stubs.toml, not here. b9878b7aac9b3dc8
from typing import Any

from .base import BaseListCF as BaseListCF, ensure_no_field_cls as ensure_no_field_cls
from .mappings import DoubleMapping as DoubleMapping, IntegerMapping as IntegerMapping

class IntegerCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...

class DoubleCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...
