# Written by rpte-stubs. Put changes into stubs.toml, not here. 6e3b2c4da231f65c
from typing import Any

from flask_resources.serializers import DumperMixin as DumperMixin

class ImprintCSLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...

class ImprintMarcXMLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
