# Written by rpte-stubs. Put changes into stubs.toml, not here. 507cf6c099e25a8a
from typing import Any

from .base import BaseListCF

class IntegerCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...

class DoubleCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...
