# Written by rpte-stubs. Put changes into stubs.toml, not here. 6f29f765a189a49e
from typing import Any

from .base import BaseListCF

class BooleanCF(BaseListCF):
    def __init__(self, name: str, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...
