# Written by rpte-stubs. Put changes into stubs.toml, not here. cca7d602e53b4b1a
from typing import Any

from flask_resources.serializers import DumperMixin

class ImprintCSLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...

class ImprintMarcXMLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
