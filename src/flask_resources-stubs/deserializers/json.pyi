# Written by rpte-stubs. Put changes into stubs.toml, not here. 26dd1a6a9ea08021
from typing import Any

from .base import DeserializerMixin

class JSONDeserializer(DeserializerMixin):
    def deserialize(self, data: bytes | str) -> dict[str, Any] | list[dict[str, Any]] | None: ...
