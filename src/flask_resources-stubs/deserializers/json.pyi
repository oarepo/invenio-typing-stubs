# Written by rpte-stubs. Put changes into stubs.toml, not here. d20b6288236947c6
from typing import Any

from .base import DeserializerMixin as DeserializerMixin

class JSONDeserializer(DeserializerMixin):
    def deserialize(self, data: bytes | str) -> dict[str, Any] | list[dict[str, Any]] | None: ...
