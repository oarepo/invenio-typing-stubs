# Written by rpte-stubs. Put changes into stubs.toml, not here. 552fd72cea60685d
from typing import Any

from flask_resources.serializers import DumperMixin

class CodemetaDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
