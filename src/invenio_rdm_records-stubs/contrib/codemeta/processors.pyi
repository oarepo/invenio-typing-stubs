# Written by rpte-stubs. Put changes into stubs.toml, not here. cf5d30b26e0f9fea
from typing import Any

from flask_resources.serializers import DumperMixin as DumperMixin

class CodemetaDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
